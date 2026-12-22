from copy import deepcopy

import pytest

from services.session import initialize_state, work_defaults
from services.validation import LIMITS, ValidationError
from services.workspace import Workspace


def session():
    state = {}
    initialize_state(state)
    return Workspace(state)


def test_sessions_are_independent():
    first, second = session(), session()
    first.create_chat("Privat")
    initialize_state(first.state)
    assert len(first.chats) == 1
    assert not second.chats and not second.activities


def test_project_lifecycle():
    ws = session()
    ws.create_project("Test", "", "Allgemein")
    project = ws.projects[0]
    ws.toggle_favorite(project)
    ws.archive(project)
    assert project["favorite"] and project["archived"]
    ws.restore(project)
    assert not project["archived"] and project["favorite"]


def test_chat_title_and_selection():
    ws = session()
    old = ws.create_chat("Alt")
    chat = ws.create_chat("Neuer Chat")
    ws.send_message(chat, "x" * 60)
    ws.send_message(chat, "Antwort")
    ws.delete_chat(old)
    assert chat["title"] == "x" * 50
    assert ws.state["current_chat"] == chat["id"]
    ws.delete_chat(chat)
    assert ws.state["current_chat"] is None


@pytest.mark.parametrize(
    ("field", "save"),
    [
        ("Projektname", lambda ws, v: ws.create_project(v, "", "Allgemein")),
        (
            "Projektbeschreibung",
            lambda ws, v: ws.create_project("Test", v, "Allgemein"),
        ),
        ("Titel", lambda ws, v: ws.save_knowledge(v, "Allgemein", "Text", None)),
        ("Inhalt", lambda ws, v: ws.save_knowledge("Titel", "Allgemein", v, None)),
        ("Chattitel", lambda ws, v: ws.create_chat(v)),
        ("Nachricht", lambda ws, v: ws.send_message(ws.chats[0], v)),
        ("Thema", lambda ws, v: ws.create_research(v, "", "Datenanalyse")),
        (
            "Fragestellung und Ziel",
            lambda ws, v: ws.create_research("Test", v, "Datenanalyse"),
        ),
        ("Benutzername", lambda ws, v: ws.set_username(v)),
    ],
)
def test_limits_and_atomic_validation(field, save):
    ws = session()
    ws.create_chat("Neuer Chat")
    before = deepcopy(ws.state)
    limit = LIMITS[field]
    invalid = [" \t\n", "x" * (limit + 1), None]
    if field not in ("Projektbeschreibung", "Fragestellung und Ziel"):
        invalid.append("")
    for value in invalid:
        with pytest.raises(ValidationError, match=field):
            save(ws, value)
        assert ws.state == before
    save(ws, "x" * limit)
    if field == "Nachricht":
        assert ws.chats[0]["messages"][0]["content"] == "x" * limit


def test_project_references_and_uniqueness():
    ws = session()
    ws.create_project(" Straße ", "", "Allgemein")
    p = ws.projects[0]
    assert p["name"] == "Straße"
    chat = ws.create_chat(" Neu ", p["id"])
    ws.save_knowledge(" Titel ", "Allgemein", " Text ", p["id"])
    assert chat["title"] == "Neu" and ws.knowledge[0]["title"] == "Titel"
    assert ws.knowledge[0]["content"] == " Text "
    with pytest.raises(ValidationError):
        ws.save_knowledge("N", "Allgemein", "X", p["id"], "Anderes Projekt")
    ws.archive(p)
    before = deepcopy(ws.state)
    with pytest.raises(ValidationError, match="vergeben"):
        ws.create_project(" STRASSE ", "", "Allgemein")
    for key in (p["id"], "fehlend", ""):
        with pytest.raises(ValidationError):
            ws.create_chat("Titel", key)
        with pytest.raises(ValidationError):
            ws.save_knowledge("N", "Allgemein", "X", key)
    assert ws.state == before
    ws.delete_project(p)
    assert chat in ws.chats and chat["project_id"] is None
    assert ws.knowledge[0]["project_id"] is None


def test_reject_invalid_options():
    ws = session()
    ws.create_research(" Test ", "", "Datenanalyse")
    assert ws.research[0]["topic"] == "Test"
    before = deepcopy(ws.state)
    with pytest.raises(ValidationError):
        ws.set_status(ws.research[0], "Fertig")
    with pytest.raises(ValidationError):
        ws.create_project("Test", "", "")
    with pytest.raises(ValidationError):
        ws.create_research("Test", "", "?")
    with pytest.raises(ValidationError):
        ws.save_knowledge("Titel", "?", "Inhalt", None)
    with pytest.raises(ValidationError):
        ws.set_theme("Unbekannt")
    assert ws.state == before


def test_clear_work_exact_word_and_scope():
    ws = session()
    ws.set_username(" Alex ")
    ws.set_theme("Dunkel")
    ws.state["model"] = "Testmodell"
    ws.create_project("P", "", "Allgemein")
    ws.create_chat("Titel")
    ws.save_knowledge("Titel", "Allgemein", "Inhalt", None)
    ws.create_research("Test", "", "Datenanalyse")
    ws.state.update(favorites=["P"], workflows=["W"], search="abc")
    before = deepcopy(ws.state)
    for wrong in ("", "löschen", "LÖSCHEN ", "LOESCHEN", None):
        with pytest.raises(ValidationError):
            ws.clear_work(wrong)
        assert ws.state == before
    ws.clear_work("LÖSCHEN")
    assert all(ws.state[k] == v for k, v in work_defaults().items())
    assert ws.state["username"] == "Alex" and ws.state["theme"] == "Dunkel"
    assert ws.state["model"] == "Testmodell"
