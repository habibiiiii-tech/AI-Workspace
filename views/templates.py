import streamlit as st

from components.common import section_title


def render(workspace):
    section_title(
        "Vorlagen & Workflows", "Wiederverwendbare Arbeitsabläufe für deine Projekte."
    )

    templates = [
        {
            "name": "Aktienanalyse",
            "category": "Investment",
            "description": "Geschäftsmodell, Markt, Wettbewerb, Kennzahlen, Risiken und Bewertung untersuchen.",
        },
        {
            "name": "Unternehmensanalyse",
            "category": "Business",
            "description": "Unternehmen, Geschäftsmodell, Strategie und wirtschaftliche Entwicklung analysieren.",
        },
        {
            "name": "Dokumentenprüfung",
            "category": "Dokumente",
            "description": "Dokumente prüfen, Informationen extrahieren und Auffälligkeiten identifizieren.",
        },
        {
            "name": "Lernassistent",
            "category": "Lernen",
            "description": "Lernstoff erklären, zusammenfassen und mit Verständnisfragen überprüfen.",
        },
        {
            "name": "Marktrecherche",
            "category": "Recherche",
            "description": "Markt, Zielgruppen, Wettbewerber und Chancen untersuchen.",
        },
    ]

    for template in templates:
        with st.container(border=True):
            st.markdown("### " + template["name"])

            st.caption(template["category"])

            st.write(template["description"])

            if st.button("Vorlage verwenden", key="template_" + template["name"]):
                workspace.start_template(template)

                st.session_state.next_page = "KI-Assistent"
                st.rerun()
