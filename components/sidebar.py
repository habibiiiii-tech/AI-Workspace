import streamlit as st

from config.settings import VERSION


def render_sidebar(workspace, navigation):
    # Streamlit erlaubt Änderungen am Widget-Zustand nur vor dem Rendern.
    if "next_page" in st.session_state:
        st.session_state.nav = st.session_state.pop("next_page")

    if "notice" in st.session_state:
        st.success(st.session_state.pop("notice"))

    with st.sidebar:
        st.markdown(
            '<div class="workspace-logo">✳ AI Workspace</div>', unsafe_allow_html=True
        )

        st.caption("YOUR PERSONAL AI PLATFORM")

        st.divider()
        selected = st.radio(
            "Navigation",
            list(navigation.keys()),
            format_func=lambda x: navigation[x],
            key="nav",
            label_visibility="collapsed",
        )

        st.divider()

        if st.button("＋ Neuer Chat", use_container_width=True):
            workspace.create_chat("Neuer Chat")
            st.session_state.next_page = "KI-Assistent"
            st.rerun()

        st.divider()

        st.caption("LETZTE PROJEKTE")

        active_projects = workspace.active_projects

        if active_projects:
            for project in active_projects[-4:]:
                st.caption("▦ " + project["name"])
        else:
            st.caption("Noch keine Projekte")

        st.divider()

        st.caption("SYSTEM")

        st.caption(f"Version {VERSION}")
        st.caption("Prototyp · Lokale Sitzung")
    return selected


def finance_navigation(pages):
    if "next_page" in st.session_state:
        st.session_state.nav = st.session_state.pop("next_page")
    if "notice" in st.session_state:
        st.success(st.session_state.pop("notice"))
    with st.sidebar:
        st.html('<div class="brand">Finance Workspace</div>')
        selected = st.radio(
            "Navigation", pages, key="nav", label_visibility="collapsed"
        )
    return selected
