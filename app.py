import streamlit as st

from components.confirmation import finish_page
from components.feedback import run_page
from components.sidebar import render_sidebar
from config.settings import VERSION
from config.theme import apply_design
from services.session import prepare_session
from services.workspace import Workspace
from views import (
    assistant,
    dashboard,
    favorites,
    history,
    knowledge,
    projects,
    research,
    settings,
    templates,
)

st.set_page_config(
    page_title="AI Workspace",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="expanded",
)

PAGES = {
    "Dashboard": ("⌂ Dashboard", dashboard.render),
    "KI-Assistent": ("✳ KI-Assistent", assistant.render),
    "Meine Projekte": ("▦ Meine Projekte", projects.render),
    "Wissensbibliothek": ("▤ Wissensbibliothek", knowledge.render),
    "Recherche & Analyse": ("⌕ Recherche & Analyse", research.render),
    "Verlauf": ("◷ Verlauf", history.render),
    "Gespeicherte Inhalte": ("☆ Gespeicherte Inhalte", favorites.render),
    "Vorlagen & Workflows": ("⟳ Vorlagen & Workflows", templates.render),
    "Einstellungen": ("⚙ Einstellungen", settings.render),
}


def render_app():
    prepare_session(st.session_state, PAGES)
    workspace = Workspace(st.session_state)
    apply_design()
    selected = render_sidebar(
        workspace, {name: label for name, (label, _) in PAGES.items()}
    )
    st.session_state.confirmation_visible = False
    PAGES[selected][1](workspace)
    finish_page()
    st.divider()

    left, right = st.columns([3, 1])

    with left:
        st.caption("AI WORKSPACE · UNIVERSAL AI PLATFORM")

    with right:
        st.caption(f"Version {VERSION} · Entwicklungsstand")


run_page(render_app)
