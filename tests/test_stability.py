import logging
from copy import deepcopy

import pytest
from streamlit.runtime.scriptrunner import RerunData, RerunException, StopException

from components.feedback import attempt
from services.errors import StateError, describe
from services.session import prepare_session
from services.workspace import Workspace
from tests.test_app import click, page
from tests.test_backup import full


def test_recover_controls():
    state = {
        "nav": [],
        "next_page": "fehlt",
        "edit_theme": "?",
        "current_chat": "alt",
        "chat_selector": [],
        "pending_action": 42,
        "rejected_message": 1,
        "search": None,
    }
    prepare_session(state, ["Marktübersicht"])
    assert state["nav"] == state["next_page"] == "Marktübersicht"
    assert state["projects"] == [] and state["current_chat"] is None
    assert "chat_selector" not in state and "pending_action" not in state
    assert "edit_theme" not in state and "rejected_message" not in state


@pytest.mark.parametrize(
    "key",
    [
        "projects",
        "knowledge",
        "research",
        "activities",
        "chats",
        "username",
        "theme",
        "favorites",
        "workflows",
    ],
)
def test_damage_preserved(key):
    state = full()
    state[key] = 42
    before = deepcopy(state)
    with pytest.raises(StateError):
        prepare_session(state, ["Marktübersicht"])
    assert state == before


def test_orphan_and_stale():
    state = full()
    state["projects"] = []
    before = deepcopy(state)
    with pytest.raises(StateError):
        prepare_session(state, ["Marktübersicht"])
    assert state == before
    ws = Workspace(state)
    for operation in (
        ws.delete_chat,
        ws.delete_project,
        ws.restore,
        ws.delete_research,
        ws.delete_knowledge,
    ):
        with pytest.raises(StateError):
            operation({})
    assert state == before


@pytest.mark.parametrize("op", ["create", "message", "archive", "template"])
def test_failed_activity(monkeypatch, op):
    ws = Workspace(full())
    before = deepcopy(ws.state)
    chat = ws.chats[0]

    def broken(_):
        raise RuntimeError("private")

    monkeypatch.setattr(ws, "add_activity", broken)
    with pytest.raises(RuntimeError):
        if op == "create":
            ws.create_project("Test", "", "Privat")
        elif op == "message":
            ws.send_message(chat, "private")
        elif op == "archive":
            ws.archive(ws.projects[1])
        else:
            ws.start_template({"name": "Test", "description": "Text"})
    assert ws.state == before and ws.chats[0] is chat


def test_no_repeat_archive():
    w = Workspace(full())
    before = deepcopy(w.state)
    w.archive(w.projects[0])
    assert w.state == before


def test_log_privacy_and_sessions(caplog):
    first = {}
    with caplog.at_level(logging.WARNING, logger="ai_workspace"):
        for state in (first, first, {}):
            assert "privater Text" not in describe(RuntimeError("privater Text"), state)
    records = [r for r in caplog.records if r.name == "ai_workspace"]
    assert len(records) == 2 and all(
        r.levelno == logging.ERROR and not r.exc_info for r in records
    )
    assert "privater Text" not in caplog.text


@pytest.mark.parametrize("signal", [StopException(), RerunException(RerunData())])
def test_control_signals(signal):
    def control():
        raise signal

    with pytest.raises(type(signal)):
        attempt(control)


def test_failed_form_recovery(monkeypatch):
    a = page("Meine Projekte")

    def fail(*args):
        raise RuntimeError("vertraulicher Inhalt")

    def field():
        return next(t for t in a.text_input if t.label == "Projektname")

    field().input("Probe")
    with monkeypatch.context() as m:
        m.setattr(Workspace, "add_activity", fail)
        click(a, "Projekt erstellen")
    assert a.error and "vertraulicher Inhalt" not in a.error[0].value
    assert not a.session_state.projects and field().value == "Probe"
    click(a, "Projekt erstellen")
    a.run()
    assert len(a.session_state.projects) == 1
    a.radio[0].set_value("Dashboard").run()
    assert not a.exception and not a.error


def test_repair_after_invalid_data():
    a = page("Dashboard")
    a.session_state.projects = "beschädigt"
    a.run()
    assert a.error and not a.exception and a.session_state.projects == "beschädigt"
    a.session_state.projects = []
    click(a, "Ansicht erneut prüfen")
    assert not a.error and a.radio


def test_warning_dedup_across_runs(caplog):
    state = {}
    for _ in range(3):
        describe(StateError(), state)
        state["_previous_faults"] = state.pop("_faults_seen")
    assert (
        len(
            [
                r
                for r in caplog.records
                if r.name == "ai_workspace" and r.levelno == logging.WARNING
            ]
        )
        == 1
    )


def test_failed_reset_restores_values():
    class Broken(dict):
        def update(self, values):
            self["projects"] = []
            raise RuntimeError

    state = Broken(full())
    before = deepcopy(state)
    with pytest.raises(RuntimeError):
        Workspace(state).clear_work("LÖSCHEN")
    assert state == before
