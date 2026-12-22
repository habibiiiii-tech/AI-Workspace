from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_workspace_flow():
    a = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py")).run()
    s = a.session_state

    def run(x):
        x.run()
        assert not a.exception, a.exception

    def go(p):
        run(a.radio[0].set_value(p))
        assert s.nav == p

    def click(label):
        run(next(b for b in a.button if b.label == label).click())

    for key, p in zip(
        ["chat", "research", "projects"],
        ["KI-Assistent", "Recherche & Analyse", "Meine Projekte"],
    ):
        go("Dashboard")
        run(a.button(key="dash_" + key).click())
        assert s.nav == p
    next(t for t in a.text_input if t.label == "Projektname").input("Test")
    click("Projekt erstellen")
    assert a.success
    go("KI-Assistent")
    a.selectbox[0].set_value(s.projects[0]["id"])
    click("＋ Neuen Chat starten")
    assert s.chats[0]["project_id"] == s.projects[0]["id"]
    run(a.chat_input[0].set_value("Hallo"))
    click("＋ Neuer Chat")
    assert s.current_chat == s.chats[-1]["id"]
    run(a.selectbox[-1].set_value(s.chats[0]["id"]))
    assert s.current_chat == s.chats[0]["id"]
    go("Verlauf")
    click("Gespräch öffnen")
    assert s.current_chat == s.chats[-1]["id"]
    click("Chat löschen")
    assert s.current_chat == s.chats[0]["id"]
    go("Vorlagen & Workflows")
    click("Vorlage verwenden")
    assert s.nav == "KI-Assistent" and s.current_chat == s.chats[-1]["id"]
    go("Wissensbibliothek")
    next(t for t in a.text_input if t.label == "Titel").input("Notiz")
    a.text_area[0].input("Inhalt")
    a.selectbox[-1].set_value(s.projects[0]["id"])
    click("Wissen speichern")
    assert s.knowledge[0]["project"] == "Test" and a.success
    go("Gespeicherte Inhalte")
    go("Meine Projekte")
    click("Löschen")
    assert s.chats[0]["project_id"] is None
    assert (
        s.knowledge[0]["project"] == "Keinem Projekt zugeordnet"
        and s.knowledge[0]["content"] == "Inhalt"
    )
    go("Einstellungen")
    click("Sitzungsdaten zurücksetzen")
    assert not s.chats and a.success


def test_research():
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py")).run()
    app.radio[0].set_value("Recherche & Analyse").run()
    app.text_input[0].input("Test")
    next(b for b in app.button if b.label == "Rechercheauftrag erstellen").click().run()
    app.selectbox[-1].set_value("Abgeschlossen").run()
    assert app.session_state.research[0]["status"] == "Abgeschlossen"
    next(b for b in app.button if b.label == "Auftrag löschen").click().run()
    assert not app.exception and not app.session_state.research
