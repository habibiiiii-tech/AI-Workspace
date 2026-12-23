import streamlit as st

from components.feedback import attempt


def section_title(title, subtitle=None):
    st.title(title)

    if subtitle:
        st.caption(subtitle)


def empty_state(title, description):
    st.markdown(
        f"""
    <div class="workspace-card">
        <h3>{title}</h3>
        <p class="workspace-muted">{description}</p>
    </div>
    """,
        unsafe_allow_html=True,
    )


def submit(action, notice, *args):
    ok, _ = attempt(action, *args)
    if not ok:
        return
    if notice:
        st.session_state.notice = notice
    st.rerun()
