import streamlit as st

from components.confirmation import finish_page
from components.feedback import run_page
from components.sidebar import finance_navigation
from config.theme import apply_design
from services.session import prepare_session
from services.workspace import Workspace
from views import finance, settings

st.set_page_config(
    page_title="Finance Workspace", layout="wide", initial_sidebar_state="auto"
)


def render_app():
    prepare_session(st.session_state, finance.PAGES)
    apply_design()
    selected = finance_navigation(finance.PAGES)
    st.session_state.confirmation_visible = False
    if selected == "Einstellungen":
        with st.container(width=720):
            settings.render(Workspace(st.session_state))
    else:
        finance.render(selected)
    finish_page()


run_page(render_app)
