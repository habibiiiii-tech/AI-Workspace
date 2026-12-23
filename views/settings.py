import streamlit as st

from components.backup import render_backup
from components.common import section_title
from components.confirmation import confirm
from config.settings import VERSION
from services.validation import THEMES, ValidationError


def render(workspace):
    section_title(
        "Einstellungen", "Verwalte die grundlegende Konfiguration deiner Plattform."
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Allgemein", "KI-Modelle", "System", "Datensicherung"]
    )

    if st.session_state.pop("refresh_preferences", False):
        st.session_state.pop("edit_username", None)
        st.session_state.pop("edit_theme", None)

    with tab1:
        st.subheader("Persönliche Einstellungen")

        username = st.text_input(
            "Benutzername", value=st.session_state.username, key="edit_username"
        )

        if username != st.session_state.username:
            try:
                workspace.set_username(username)
            except ValidationError as error:
                st.error(str(error))

        theme = st.selectbox(
            "Darstellung",
            THEMES,
            key="edit_theme",
            index=THEMES.index(st.session_state.theme),
        )

        if theme != st.session_state.theme:
            workspace.set_theme(theme)
            st.rerun()

    with tab2:
        st.subheader("KI-Anbieter")

        st.info("Die Plattform ist noch nicht mit externen KI-Anbietern verbunden.")

        providers = ["OpenAI", "Google Gemini", "Anthropic Claude", "Lokale KI-Modelle"]

        for provider in providers:
            st.write("○ " + provider + " – noch nicht verbunden")

    with tab3:
        st.subheader("Systeminformationen")

        st.write("Plattform: AI Workspace")
        st.write(f"Version: {VERSION}")
        st.write("Framework: Streamlit")
        st.write("Programmiersprache: Python")
        st.write("Datenbank: Noch nicht verbunden")
        st.write("KI-Anbindung: Noch nicht verbunden")
        st.write("Speicherung: Aktuelle Sitzung")

        st.warning(
            "Achtung: Deine Daten werden momentan nur in der "
            "Streamlit-Sitzung gehalten. Sie sind noch nicht dauerhaft gespeichert."
        )

        def reset_preferences():
            workspace.reset_settings()
            st.session_state.refresh_preferences = True

        confirm(
            "clear_work",
            "Arbeitsdaten löschen",
            "Alle Arbeitsdaten dieser Sitzung",
            "Projekte, Chats mit Nachrichten, Wissenseinträge, Rechercheaufträge, Aktivitäten, Favoriten, gespeicherte Workflows, aktuelle Chatauswahl und Suche werden unwiderruflich gelöscht. Persönliche Einstellungen und feste Vorlagen bleiben erhalten.",
            workspace.clear_work,
            require_word=True,
        )
        confirm(
            "reset_settings",
            "Persönliche Einstellungen zurücksetzen",
            "Persönliche Einstellungen dieser Sitzung",
            "Benutzername, Darstellung und Modell werden auf Jost, Hell und Noch kein Modell verbunden zurückgesetzt. Alle Arbeitsdaten bleiben erhalten.",
            reset_preferences,
            final="Einstellungen zurücksetzen",
            notice="Persönliche Einstellungen zurückgesetzt.",
        )

    with tab4:
        render_backup()
