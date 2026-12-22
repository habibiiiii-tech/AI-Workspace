import streamlit as st

from components.common import section_title, submit
from components.confirmation import confirm
from services.validation import PROJECT_CATEGORIES


def render(workspace):
    section_title(
        "Meine Projekte", "Organisiere deine Themen in eigenen Arbeitsbereichen."
    )

    tab1, tab2 = st.tabs(["Alle Projekte", "Neues Projekt"])

    with tab2, st.form("create_project_form"):
        name = st.text_input("Projektname")

        description = st.text_area(
            "Projektbeschreibung",
            placeholder="Was möchtest du in diesem Projekt erreichen?",
        )

        category = st.selectbox(
            "Kategorie",
            PROJECT_CATEGORIES,
        )

        submitted = st.form_submit_button("Projekt erstellen", type="primary")

        if submitted:
            submit(
                workspace.create_project,
                "Projekt erfolgreich erstellt.",
                name,
                description,
                category,
            )

    with tab1:
        search_project = st.text_input(
            "Projekte durchsuchen", placeholder="Projektname suchen ..."
        )

        for project in workspace.projects:
            if project["archived"]:
                continue

            if search_project.lower() not in project["name"].lower():
                continue

            with st.container(border=True):
                col1, col2 = st.columns([4, 1])

                with col1:
                    st.markdown(
                        f"### {'☆ ' if not project['favorite'] else '★ '}"
                        f"{project['name']}"
                    )

                    st.caption(project["category"])

                    st.write(project["description"] or "Keine Beschreibung hinterlegt.")

                    st.caption("Erstellt: " + project["created"])

                with col2:
                    if st.button(
                        "☆ Favorit" if not project["favorite"] else "★ Favorit",
                        key="fav_" + project["id"],
                    ):
                        workspace.toggle_favorite(project)
                        st.rerun()

                    if st.button("Archivieren", key="archive_" + project["id"]):
                        workspace.archive(project)

                        st.rerun()

                    confirm(
                        "delete_" + project["id"],
                        "Löschen",
                        "Projekt: " + project["name"],
                        "Das Projekt wird unwiderruflich gelöscht. Chats und Wissenseinträge bleiben ohne Projektzuordnung erhalten.",
                        lambda project=project: workspace.delete_project(project),
                    )

        st.divider()
        st.subheader("Archivierte Projekte")

        for project in workspace.projects:
            if project["archived"]:
                with st.expander(project["name"]):
                    if st.button("Wiederherstellen", key="restore_" + project["id"]):
                        workspace.restore(project)
                        st.rerun()
