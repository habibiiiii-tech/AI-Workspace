import streamlit as st

from components.common import section_title


def render(workspace):
    section_title(
        "Recherche & Analyse",
        "Plane und organisiere komplexe Recherche- und Analyseaufgaben.",
    )

    st.info(
        "Webrecherche, externe Datenquellen und KI-Analysen werden "
        "in späteren Entwicklungsstufen angebunden."
    )

    with st.form("research_form"):
        topic = st.text_input(
            "Thema", placeholder="z. B. Entwicklung des Halbleitermarktes"
        )

        objective = st.text_area("Fragestellung und Ziel", height=130)

        research_type = st.selectbox(
            "Analyseart",
            [
                "Allgemeine Recherche",
                "Unternehmensanalyse",
                "Marktanalyse",
                "Datenanalyse",
                "Dokumentenanalyse",
                "Vergleichsanalyse",
            ],
        )

        submit = st.form_submit_button("Rechercheauftrag erstellen", type="primary")

        if submit:
            if topic.strip():
                workspace.create_research(topic, objective, research_type)

                st.session_state.notice = "Rechercheauftrag erstellt."
                st.rerun()

            else:
                st.error("Bitte gib ein Thema ein.")

    st.divider()

    st.subheader("Deine Rechercheaufträge")

    for task in reversed(workspace.research):
        with st.container(border=True):
            st.markdown("### " + task["topic"])

            st.caption(task["type"] + " · " + task["created"])

            st.write(task["objective"])

            status = st.selectbox(
                "Status",
                ["Geplant", "In Bearbeitung", "Abgeschlossen"],
                index=["Geplant", "In Bearbeitung", "Abgeschlossen"].index(
                    task["status"]
                ),
                key="research_status_" + task["id"],
            )

            workspace.set_status(task, status)

            if st.button("Auftrag löschen", key="research_delete_" + task["id"]):
                workspace.delete_research(task)
                st.rerun()
