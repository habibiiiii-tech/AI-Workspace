from services.session import initialize_state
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
