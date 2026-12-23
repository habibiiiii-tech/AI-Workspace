from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_workspace_flow():
    a = AppTest.from_file(str(Path(__file__).resolve().parent / "legacy_app.py")).run()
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
    assert len(s.chats) == 2
    click("Endgültig löschen")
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
    assert s.projects
    click("Endgültig löschen")
    assert s.chats[0]["project_id"] is None
    assert (
        s.knowledge[0]["project"] == "Keinem Projekt zugeordnet"
        and s.knowledge[0]["content"] == "Inhalt"
    )
    go("Einstellungen")
    click("Arbeitsdaten löschen")
    a.text_input[-1].input("LÖSCHEN")
    click("Endgültig löschen")
    assert not s.chats and a.success


def test_research():
    app = AppTest.from_file(
        str(Path(__file__).resolve().parent / "legacy_app.py")
    ).run()
    app.radio[0].set_value("Recherche & Analyse").run()
    app.text_input[0].input("Test")
    next(b for b in app.button if b.label == "Rechercheauftrag erstellen").click().run()
    app.selectbox[-1].set_value("Abgeschlossen").run()
    assert app.session_state.research[0]["status"] == "Abgeschlossen"
    next(b for b in app.button if b.label == "Auftrag löschen").click().run()
    assert app.session_state.research
    click(app, "Endgültig löschen")
    assert not app.exception and not app.session_state.research


def page(title):
    a = AppTest.from_file(str(Path(__file__).resolve().parent / "legacy_app.py")).run()
    a.radio[0].set_value(title).run()
    assert not a.exception
    return a


def click(a, label):
    next(b for b in a.button if b.label == label).click().run()
    assert not a.exception


def test_target_binding_and_cancel():
    a = page("KI-Assistent")
    click(a, "＋ Neuer Chat")
    click(a, "＋ Neuer Chat")
    first, second = a.session_state.chats
    click(a, "Chat löschen")
    a.selectbox[-1].set_value(first["id"]).run()
    assert not any(b.label == "Endgültig löschen" for b in a.button)
    assert len(a.session_state.chats) == 2
    a.radio[0].set_value("Verlauf").run()
    click(a, "Löschen")
    old = next(b.key for b in a.button if b.label == "Endgültig löschen")
    a.button(key="history_delete_" + first["id"]).click().run()
    assert all(b.key != old for b in a.button)
    click(a, "Abbrechen")
    assert len(a.session_state.chats) == 2
    a.button(key="history_delete_" + first["id"]).click().run()
    click(a, "Endgültig löschen")
    assert a.session_state.chats == [second]


def test_knowledge_cancel_and_confirm():
    a = page("Wissensbibliothek")
    title = next(t for t in a.text_input if t.label == "Titel")
    title.input("  Beispiel ")
    a.text_area[0].input("   ")
    click(a, "Wissen speichern")
    assert a.error and not a.session_state.knowledge
    assert next(t.value for t in a.text_input if t.label == "Titel") == "  Beispiel "
    a.text_area[0].input("Text")
    click(a, "Wissen speichern")
    click(a, "Eintrag löschen")
    assert a.text[-1].value == "Wissenseintrag: Beispiel"
    click(a, "Abbrechen")
    assert a.session_state.knowledge
    click(a, "Eintrag löschen")
    click(a, "Endgültig löschen")
    assert not a.session_state.knowledge


def test_settings_and_work_are_separate():
    a = page("KI-Assistent")
    click(a, "＋ Neuer Chat")
    a.radio[0].set_value("Einstellungen").run()
    a.text_input[0].input("Alex").run()
    a.selectbox[0].set_value("Dunkel").run()
    click(a, "Arbeitsdaten löschen")
    a.text_input[-1].input("löschen")
    click(a, "Endgültig löschen")
    assert a.error and a.session_state.chats
    a.text_input[-1].input("LÖSCHEN").run()
    click(a, "Abbrechen")
    click(a, "Arbeitsdaten löschen")
    assert a.text_input[-1].value == ""
    click(a, "Persönliche Einstellungen zurücksetzen")
    assert a.session_state.username == "Alex"
    click(a, "Einstellungen zurücksetzen")
    assert a.session_state.username == "Jost" and a.session_state.theme == "Hell"
    assert a.text_input[0].value == "Jost" and a.selectbox[0].value == "Hell"
    assert a.session_state.chats
    a.text_input[0].input("Chris").run()
    click(a, "Arbeitsdaten löschen")
    a.text_input[-1].input("LÖSCHEN")
    click(a, "Endgültig löschen")
    assert not a.session_state.chats and a.session_state.username == "Chris"


def test_invalid_message_retained():
    a = page("KI-Assistent")
    click(a, "＋ Neuer Chat")
    prompt = "x" * 20001
    a.chat_input[0].set_value(prompt).run()
    assert a.error and not a.session_state.chats[0]["messages"]
    assert a.chat_input[0].proto.value == prompt
    a.chat_input[0].set_value("ok").run()
    assert a.session_state.chats[0]["messages"][0]["content"] == "ok"


def test_project_duplicate_and_navigation_cancel():
    a = page("Meine Projekte")
    next(t for t in a.text_input if t.label == "Projektname").input("Reise")
    click(a, "Projekt erstellen")
    next(t for t in a.text_input if t.label == "Projektname").input(" REISE ")
    a.text_area[0].input("Erhalten")
    click(a, "Projekt erstellen")
    assert (
        a.error
        and next(t for t in a.text_input if t.label == "Projektname").value == " REISE "
    )
    assert a.text_area[0].value == "Erhalten" and len(a.session_state.projects) == 1
    click(a, "Löschen")
    assert "Reise" in a.text[-1].value
    a.radio[0].set_value("Dashboard").run()
    a.radio[0].set_value("Meine Projekte").run()
    assert not any(b.label == "Endgültig löschen" for b in a.button)
    assert a.session_state.projects
    click(a, "Archivieren")
    a.radio[0].set_value("Wissensbibliothek").run()
    assert "Reise" not in a.selectbox[-1].options
