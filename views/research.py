import streamlit as st

from components.common import section_title, submit
from components.confirmation import confirm
from services.validation import RESEARCH_TYPES, STATUSES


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
            RESEARCH_TYPES,
        )

        submitted = st.form_submit_button("Rechercheauftrag erstellen", type="primary")

        if submitted:
            submit(
                workspace.create_research,
                "Rechercheauftrag erstellt.",
                topic,
                objective,
                research_type,
            )

    st.divider()

    st.subheader("Deine Rechercheaufträge")

    for task in reversed(workspace.research):
        with st.container(border=True):
            st.markdown("### " + task["topic"])

            st.caption(task["type"] + " · " + task["created"])

            st.write(task["objective"])

            key = "research_status_" + task["id"]
            if key in st.session_state and st.session_state[key] not in STATUSES:
                st.session_state.pop(key)
            status = st.selectbox(
                "Status",
                STATUSES,
                index=STATUSES.index(task["status"]),
                key=key,
            )

            if status != task["status"]:
                workspace.set_status(task, status)

            confirm(
                "research_delete_" + task["id"],
                "Auftrag löschen",
                "Rechercheauftrag: " + task["topic"],
                "Der Auftrag mit Fragestellung, Analyseart und Status wird unwiderruflich gelöscht.",
                lambda task=task: workspace.delete_research(task),
            )
