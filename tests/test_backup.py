import json
from copy import deepcopy
from datetime import datetime

import pytest

from services.backup import (
    MAX_BYTES,
    export_backup,
    fingerprint,
    read_backup,
    restore_backup,
)
from services.validation import ValidationError
from tests.test_app import click, page
from tests.test_workspace import session

WORD = "WIEDERHERSTELLEN"
BUTTON = "Alle Daten und Einstellungen ersetzen"


def full():
    w = session()
    w.create_project("Öl", "", "Allgemein")
    w.create_project("Zwei", "", "Privat")
    p = w.projects[0]
    w.toggle_favorite(p)
    c = w.create_chat("Gespräch", p["id"])
    w.send_message(c, "Grüße 🙂\nZeile zwei")
    w.save_knowledge("Titel", "Allgemein", "Ä\nB", p["id"])
    w.archive(p)
    w.create_research("Thema", "", "Datenanalyse")
    w.set_status(w.research[0], "Abgeschlossen")
    w.state.update(username="Demo", theme="Dunkel", workflows=["A"], favorites=["B"])
    return w.state


@pytest.mark.parametrize("filled", [False, True])
def test_roundtrip(filled):
    source = full() if filled else session().state
    name, raw = export_backup(source)
    doc = read_backup(raw)
    assert name.endswith(".json") and datetime.fromisoformat(doc["created_at"]).tzinfo
    assert doc["counts"]["messages"] == int(filled)
    target = full()
    restore_backup(target, raw, fingerprint(raw), WORD)
    assert read_backup(export_backup(target)[1])["data"] == doc["data"]
    if filled:
        assert "Grüße 🙂" in raw.decode()
        assert target["projects"][0]["archived"] and target["projects"][0]["favorite"]
        assert (
            target["chats"][0]["project_id"]
            == target["knowledge"][0]["project_id"]
            == target["projects"][0]["id"]
        )
    target["projects"].clear()
    assert len(source["projects"]) == 2 * filled


def test_private_state():
    s = full()
    s.update(api_key="excluded", pending_action="excluded", search="excluded")
    s["chats"][0]["messages"][0]["password"] = "excluded"
    s["projects"][0]["token"] = "excluded"
    assert b"excluded" not in export_backup(s)[1]


def reject(raw, word=WORD, preview=None):
    target = full()
    before = deepcopy(target)
    with pytest.raises(ValidationError):
        restore_backup(target, raw, preview or fingerprint(raw), word)
    assert target == before


@pytest.mark.parametrize(
    "raw", [b"", b"{", b"\xff", b'{"x":1,"x":2}', b"[]", b"NaN", b"[" * 2000]
)
def test_invalid_bytes(raw):
    reject(raw)


def test_limits_and_confirmation():
    reject(b" " * (MAX_BYTES + 1))
    raw = export_backup(full())[1]
    reject(raw, "wiederherstellen")
    reject(raw, preview=fingerprint(export_backup(session().state)[1]))


@pytest.mark.parametrize(
    "mutate",
    [
        lambda d: d.pop("created_at"),
        lambda d: d.update(format="other"),
        lambda d: d.update(format_version=2),
        lambda d: d.update(format_version=True),
        lambda d: d.update(extra=1),
        lambda d: d["counts"].update(messages=9),
        lambda d: d["counts"].update(messages=True),
        lambda d: d["data"]["settings"].update(username="x" * 81),
        lambda d: d["data"]["settings"].update(theme="unknown"),
        lambda d: d["data"]["projects"][0].update(archived=1),
        lambda d: d["data"]["projects"][1].update(name="ÖL"),
        lambda d: d["data"]["chats"][0].update(id=d["data"]["projects"][0]["id"]),
        lambda d: d["data"]["chats"][0].update(project_id="unknown"),
        lambda d: d["data"]["knowledge"][0].update(project="unknown"),
        lambda d: d["data"]["research"][0].update(status="unknown"),
        lambda d: d["data"]["activities"][0].update(date="today"),
        lambda d: d["data"]["chats"][0]["messages"][0].update(extra=True),
        lambda d: d["data"]["chats"][0]["messages"][0].pop("content"),
    ],
)
def test_invalid_schema(mutate):
    d = read_backup(export_backup(full())[1])
    mutate(d)
    reject(json.dumps(d).encode())


def test_rollback():
    class Broken(dict):
        def update(self, values):
            self["projects"] = values["projects"]
            raise RuntimeError

    s = Broken(full())
    before = deepcopy(s)
    raw = export_backup(session().state)[1]
    with pytest.raises(RuntimeError):
        restore_backup(s, raw, fingerprint(raw), WORD)
    assert s == before


def test_upload_replace_and_cancel():
    a = page("Einstellungen")

    def upload(state):
        a.file_uploader[0].set_value(
            ("test.json", export_backup(state)[1], "application/json")
        ).run(timeout=15)
        assert not a.exception and a.table

    upload(full())
    a.text_input[-1].input(WORD).run()
    upload(session().state)
    assert a.text_input[-1].value == ""
    click(a, "Abbrechen")
    assert a.file_uploader[0].value is None and not a.session_state.projects
    upload(full())
    a.text_input[-1].input("falsch")
    click(a, BUTTON)
    assert a.error and not a.session_state.projects
    a.text_input[-1].input(WORD)
    click(a, BUTTON)
    assert len(a.session_state.projects) == 2 and a.text_input[0].value == "Demo"
    assert a.file_uploader[0].value is None and a.session_state.current_chat is None
