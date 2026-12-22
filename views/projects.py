import streamlit as st

from components.common import section_title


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
            [
                "Allgemein",
                "Investment",
                "Beruf & Business",
                "Lernen & Wissen",
                "Technologie",
                "Privat",
                "Sonstiges",
            ],
        )

        submit = st.form_submit_button("Projekt erstellen", type="primary")

        if submit:
            if any(
                p["name"].casefold() == name.strip().casefold()
                for p in workspace.projects
            ):
                st.error("Dieser Projektname ist bereits vergeben.")
            elif name.strip():
                workspace.create_project(name.strip(), description, category)
                st.session_state.notice = "Projekt erfolgreich erstellt."
                st.rerun()
            else:
                st.error("Bitte gib einen Projektnamen ein.")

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

                    if st.button("Löschen", key="delete_" + project["id"]):
                        workspace.delete_project(project)

                        st.rerun()

        st.divider()
        st.subheader("Archivierte Projekte")

        for project in workspace.projects:
            if project["archived"]:
                with st.expander(project["name"]):
                    if st.button("Wiederherstellen", key="restore_" + project["id"]):
                        workspace.restore(project)
                        st.rerun()
