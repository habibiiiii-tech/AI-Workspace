import streamlit as st

from components.common import empty_state, section_title


def render(workspace):
    section_title(
        "Willkommen zurück!",
        "Dein zentraler Arbeitsbereich für KI, Wissen und Projekte.",
    )

    st.markdown("")

    active_projects = [p for p in workspace.projects if not p["archived"]]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Aktive Projekte", len(active_projects))
    col2.metric("Gesamte Chats", len(workspace.chats))
    col3.metric("Wissenseinträge", len(workspace.knowledge))
    col4.metric("Rechercheaufträge", len(workspace.research))

    st.divider()

    st.subheader("Schnellzugriff")

    col1, col2, col3 = st.columns(3)

    with col1, st.container(border=True):
        st.markdown("### ✳ KI-Assistent")
        st.caption("Neue Gespräche und Aufgaben starten.")

        if st.button("Chat öffnen", key="dash_chat", use_container_width=True):
            st.session_state.next_page = "KI-Assistent"
            st.rerun()

    with col2, st.container(border=True):
        st.markdown("### ▦ Projekte")
        st.caption("Eigene Arbeitsbereiche organisieren.")

        if st.button("Projekte öffnen", key="dash_projects", use_container_width=True):
            st.session_state.next_page = "Meine Projekte"
            st.rerun()

    with col3, st.container(border=True):
        st.markdown("### ⌕ Recherche")
        st.caption("Neue Analysen vorbereiten.")

        if st.button("Recherche öffnen", key="dash_research", use_container_width=True):
            st.session_state.next_page = "Recherche & Analyse"
            st.rerun()

    st.divider()

    left, right = st.columns([1.5, 1])

    with left:
        st.subheader("Deine Projekte")

        if active_projects:
            for project in active_projects[-5:]:
                with st.container(border=True):
                    st.markdown(f"**▦ {project['name']}**")
                    st.caption(project["description"] or "Keine Beschreibung")
                    st.caption(f"Erstellt: {project['created']}")
        else:
            empty_state(
                "Noch keine Projekte",
                "Erstelle dein erstes Projekt, um deine Arbeit zu organisieren.",
            )

    with right:
        st.subheader("Letzte Aktivitäten")

        activities = workspace.activities

        if activities:
            for activity in activities[:8]:
                st.write("• " + activity["description"])
                st.caption(activity["date"])
        else:
            st.caption("Noch keine Aktivitäten vorhanden.")

        st.divider()

        st.subheader("Favoriten")

        favorites = [p for p in workspace.projects if p["favorite"]]

        if favorites:
            for project in favorites:
                st.write("☆ " + project["name"])
        else:
            st.caption("Noch keine Favoriten.")
