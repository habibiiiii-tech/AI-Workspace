import streamlit as st

from components.common import section_title
from config.settings import VERSION


def render(workspace):
    section_title(
        "Einstellungen", "Verwalte die grundlegende Konfiguration deiner Plattform."
    )

    tab1, tab2, tab3 = st.tabs(["Allgemein", "KI-Modelle", "System"])

    with tab1:
        st.subheader("Persönliche Einstellungen")

        username = st.text_input("Benutzername", value=st.session_state.username)

        if username != st.session_state.username:
            st.session_state.username = username

        theme = st.selectbox(
            "Darstellung",
            ["Hell", "Dunkel"],
            index=["Hell", "Dunkel"].index(st.session_state.theme),
        )

        if theme != st.session_state.theme:
            st.session_state.theme = theme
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

        if st.button("Sitzungsdaten zurücksetzen"):
            workspace.reset()

            st.session_state.notice = "Sitzungsdaten zurückgesetzt."
            st.rerun()
