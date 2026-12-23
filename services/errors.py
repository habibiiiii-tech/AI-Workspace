"""Fehlerklassen und inhaltsfreie Diagnose für die Anwendung."""

import logging
from pathlib import Path

from services.validation import ValidationError

LOG = logging.getLogger("ai_workspace")


class DataError(ValidationError):
    """Sicherung oder Datensatz ist ungültig."""


class StateError(Exception):
    """Der Sitzungszustand erlaubt die Aktion nicht."""


def describe(error, state):
    if isinstance(error, DataError):
        message = f"{error} Prüfe die Sicherung oder wähle eine andere Datei."
        level, category = logging.WARNING, "Daten"
    elif isinstance(error, ValidationError):
        return f"{error} Bitte korrigiere die Eingabe."
    elif isinstance(error, StateError):
        message = "Der Sitzungszustand ist inkonsistent. Prüfe die Auswahl erneut. Bei beschädigten Daten lass diesen Tab offen und nutze eine geprüfte Sicherung in einem neuen Tab."
        level, category = logging.WARNING, "Sitzung"
    else:
        message = "Ein technischer Fehler ist aufgetreten. Prüfe zuerst, ob die Aktion bereits ausgeführt wurde. Versuche es erst dann erneut."
        level, category = logging.ERROR, "Technik"
    # Keine Ausnahmeinhalte, Quellzeilen, Dateipfade oder lokalen Variablen ausgeben.
    tb = error.__traceback__
    location = "unbekannt"
    root = Path(__file__).resolve().parents[1]
    while tb:
        path = Path(tb.tb_frame.f_code.co_filename)
        if path.parent in (
            root,
            root / "services",
            root / "components",
            root / "views",
        ):
            location = f"{path.name}:{tb.tb_lineno}"
        tb = tb.tb_next
    event = (category, location)
    seen = state.setdefault("_faults_seen", set())
    if event not in seen and event not in state.get("_previous_faults", set()):
        LOG.log(level, "AI Workspace %s in %s", category, location)
    seen.add(event)
    return message
