"""Versionierte JSON-Sicherungen. Kein Zugriff auf Streamlit oder Dateien."""

import json
import re
from datetime import UTC, datetime
from hashlib import sha256
from uuid import UUID

from config.settings import VERSION
from services.errors import DataError
from services.session import PERSONAL_DEFAULTS, work_defaults
from services.transactions import replace_values
from services.validation import (
    KNOWLEDGE_CATEGORIES,
    PROJECT_CATEGORIES,
    RESEARCH_TYPES,
    STATUSES,
    THEMES,
    ValidationError,
    choice,
    text,
)

FORMAT = "ai-workspace-backup"
FORMAT_VERSION = 1
MAX_BYTES = 10 * 1024 * 1024
FIELDS = {
    "projects": "id name description category created favorite archived",
    "chats": "id title project_id created updated messages favorite",
    "knowledge": "id title category content project project_id created",
    "research": "id topic objective type created status",
    "activities": "description date",
}
LISTS = (*FIELDS, "workflows", "favorites")
SETTINGS = ("username", "theme", "model")


def _require(ok, message):
    if not ok:
        raise DataError(message)


def _fields(obj, keys):
    _require(
        isinstance(obj, dict) and obj.keys() == set(keys),
        "Das Sicherungsformat enthält fehlende oder unbekannte Felder.",
    )


def _unique(pairs):
    result = {}
    for key, value in pairs:
        _require(key not in result, "Ein JSON-Feld kommt mehrfach vor.")
        result[key] = value
    return result


def _date(value):
    fmt = "%d.%m.%Y %H:%M"
    _require(isinstance(value, str) and len(value) == 16, "Ungültiger Zeitstempel.")
    try:
        date = datetime.strptime(value, fmt)
    except ValueError:
        raise DataError("Ungültiger Zeitstempel.") from None
    _require(date.strftime(fmt) == value, "Ungültiger Zeitstempel.")
    return date


def _title(field, value):
    _require(
        text(field, value, trim=True) == value,
        "Namen und Titel dürfen keinen äußeren Leerraum enthalten.",
    )


def validate_data(data):
    _fields(data, (*LISTS, "settings"))
    prefs = data["settings"]
    _fields(prefs, SETTINGS)
    _title("Benutzername", prefs["username"])
    choice("Darstellung", prefs["theme"], THEMES)
    choice("Modell", prefs["model"], (PERSONAL_DEFAULTS["model"],))
    ids = set()
    for name in LISTS:
        _require(isinstance(data[name], list), "Eine erwartete Liste fehlt.")
        for item in data[name]:
            if name not in FIELDS:
                _title("Titel", item)
                continue
            _fields(item, FIELDS[name].split())
            if name == "activities":
                _date(item["date"])
                text("Inhalt", item["description"])
                _require(
                    len(item["description"]) <= 1000, "Eine Aktivität ist zu lang."
                )
                continue
            uid = item["id"]
            _require(isinstance(uid, str) and len(uid) == 36, "Ungültige ID.")
            try:
                parsed = UUID(uid)
            except ValueError:
                raise DataError("Ungültige ID.") from None
            _require(
                str(parsed) == uid and parsed.version == 4 and uid not in ids,
                "Ungültige oder doppelte ID.",
            )
            ids.add(uid)
            _date(item["created"])
            for key in ("favorite", "archived"):
                if key in item:
                    _require(
                        type(item[key]) is bool,
                        "Ungültige Favoriten- oder Archivmarkierung.",
                    )

    projects = {None: "Keinem Projekt zugeordnet"}
    names = set()
    for p in data["projects"]:
        _title("Projektname", p["name"])
        key = p["name"].casefold()
        _require(key not in names, "Doppelter Projektname.")
        names.add(key)
        projects[p["id"]] = p["name"]
        text("Projektbeschreibung", p["description"], optional=True)
        choice("Kategorie", p["category"], PROJECT_CATEGORIES)

    for group in ("chats", "knowledge"):
        for record in data[group]:
            ref = record["project_id"]
            _require(
                ref is None or (isinstance(ref, str) and ref in projects),
                "Ungültige Projektzuordnung.",
            )
            if group == "knowledge":
                _require(
                    record["project"] == projects[ref],
                    "Projektname und ID stimmen nicht überein.",
                )
                _title("Titel", record["title"])
                choice("Kategorie", record["category"], KNOWLEDGE_CATEGORIES)
                text("Inhalt", record["content"])
            else:
                _title("Chattitel", record["title"])
                _require(
                    _date(record["updated"]) >= _date(record["created"]),
                    "Chat wurde vor seiner Erstellung geändert.",
                )
                _require(
                    isinstance(record["messages"], list),
                    "Nachrichten müssen eine Liste sein.",
                )
                for message in record["messages"]:
                    _fields(message, ("role", "content"))
                    choice("Nachrichtenrolle", message["role"], ("user", "assistant"))
                    text("Nachricht", message["content"])
    for task in data["research"]:
        _title("Thema", task["topic"])
        text("Fragestellung und Ziel", task["objective"], optional=True)
        choice("Analyseart", task["type"], RESEARCH_TYPES)
        choice("Status", task["status"], STATUSES)


def counts(data):
    result = {name: len(data[name]) for name in LISTS}
    result["messages"] = sum(len(c["messages"]) for c in data["chats"])
    result["settings"] = len(data["settings"])
    result["total"] = sum(result.values())
    result["archived"] = sum(p["archived"] for p in data["projects"])
    result["project_favorites"] = sum(p["favorite"] for p in data["projects"])
    return result


def read_backup(raw):
    _require(
        isinstance(raw, bytes) and 0 < len(raw) <= MAX_BYTES,
        "Die Datei muss zwischen 1 Byte und 10 MiB groß sein.",
    )
    try:
        doc = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique)
        # Auch per JSON-Escape eingeschleuste einzelne Surrogate ausschließen.
        json.dumps(doc, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except ValidationError:
        raise
    except (ValueError, RecursionError, OverflowError):
        raise DataError("Die Datei enthält kein gültiges UTF-8-JSON.") from None
    _fields(
        doc, ("format", "format_version", "app_version", "created_at", "counts", "data")
    )
    _require(doc["format"] == FORMAT, "Unbekannte Formatkennung.")
    version = doc["format_version"]
    _require(
        type(version) is int and version == FORMAT_VERSION,
        "Diese Sicherungsversion wird nicht unterstützt.",
    )
    app = doc["app_version"]
    _require(
        isinstance(app, str) and re.fullmatch(r"[0-9]{1,5}(?:\.[0-9]{1,5}){1,2}", app),
        "Ungültige Anwendungsversion.",
    )
    stamp = doc["created_at"]
    _require(
        isinstance(stamp, str)
        and re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}[+-][0-9]{2}:[0-5][0-9]",
            stamp,
        ),
        "Erstellungszeit mit Zeitzone fehlt.",
    )
    try:
        datetime.fromisoformat(stamp)
    except ValueError:
        raise DataError("Ungültige Erstellungszeit.") from None
    try:
        validate_data(doc["data"])
    except ValidationError as error:
        raise DataError(str(error)) from error
    expected = counts(doc["data"])
    _fields(doc["counts"], expected)
    _require(
        all(type(n) is int for n in doc["counts"].values())
        and doc["counts"] == expected,
        "Die Datensatzanzahlen stimmen nicht überein.",
    )
    return doc


def _select(record, fields):
    return {key: record[key] for key in fields.split()}


def export_backup(state):
    """Nur bekannte Nutzdaten übernehmen, auch innerhalb verschachtelter Einträge."""
    now = datetime.now(UTC)
    try:
        data = {
            name: [_select(item, fields) for item in state[name]]
            for name, fields in FIELDS.items()
        }
        for chat in data["chats"]:
            chat["messages"] = [_select(m, "role content") for m in chat["messages"]]
        for name in ("workflows", "favorites"):
            data[name] = state[name]
        data["settings"] = {key: state[key] for key in SETTINGS}
        validate_data(data)
        doc = {
            "format": FORMAT,
            "format_version": FORMAT_VERSION,
            "app_version": VERSION,
            "created_at": now.isoformat(timespec="seconds"),
            "counts": counts(data),
            "data": data,
        }
        raw = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    except ValidationError:
        raise
    except (KeyError, TypeError, ValueError, RecursionError):
        raise DataError(
            "Die aktuellen Arbeitsdaten sind unvollständig oder ungültig."
        ) from None
    read_backup(raw)
    return now.strftime("AI-Workspace-%Y%m%d-%H%M%SZ.json"), raw


def fingerprint(raw):
    return sha256(raw).hexdigest()


def restore_backup(state, raw, preview_id, word):
    """Erst vollständig prüfen, danach vorbereitete Werte gemeinsam anwenden."""
    if word != "WIEDERHERSTELLEN":
        raise ValidationError("Bitte gib exakt WIEDERHERSTELLEN ein.")
    data = read_backup(raw)["data"]
    _require(
        fingerprint(raw) == preview_id,
        "Die Datei hat sich geändert. Bitte prüfe die Vorschau erneut.",
    )
    settings = data.pop("settings")
    replacement = {**work_defaults(), **data, **settings}
    replace_values(state, replacement)
