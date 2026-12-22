import streamlit as st

from components.common import section_title, submit
from components.confirmation import confirm
from services.validation import KNOWLEDGE_CATEGORIES


def render(workspace):
    section_title(
        "Wissensbibliothek",
        "Sammle und organisiere Informationen, Dokumente und Notizen.",
    )

    tab1, tab2 = st.tabs(["Wissenseinträge", "Neuer Eintrag"])

    with tab2, st.form("knowledge_form"):
        title = st.text_input("Titel")

        category = st.selectbox(
            "Kategorie",
            KNOWLEDGE_CATEGORIES,
        )

        content = st.text_area("Inhalt", height=180)

        project_names = {None: "Keinem Projekt zugeordnet"}
        project_names.update({p["id"]: p["name"] for p in workspace.active_projects})
        project_id = st.selectbox(
            "Projektzuordnung",
            list(project_names),
            format_func=project_names.get,
        )

        submitted = st.form_submit_button("Wissen speichern", type="primary")

        if submitted:
            submit(
                workspace.save_knowledge,
                "Eintrag gespeichert.",
                title,
                category,
                content,
                project_id,
            )

    with tab1:
        search_knowledge = st.text_input(
            "Wissen durchsuchen", placeholder="Nach Titel oder Inhalt suchen ..."
        )

        for item in reversed(workspace.knowledge):
            if (
                search_knowledge.lower()
                not in (item["title"] + item["content"]).lower()
            ):
                continue

            with st.expander(item["title"]):
                st.caption(item["category"] + " · " + item["created"])

                st.write(item["content"])

                st.caption("Projekt: " + item["project"])

                confirm(
                    "knowledge_delete_" + item["id"],
                    "Eintrag löschen",
                    "Wissenseintrag: " + item["title"],
                    "Der Eintrag samt Inhalt wird unwiderruflich aus der Bibliothek und den gespeicherten Inhalten entfernt.",
                    lambda item=item: workspace.delete_knowledge(item),
                )
