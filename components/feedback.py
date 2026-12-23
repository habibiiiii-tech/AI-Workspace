import streamlit as st

from services.errors import describe


def show_error(error):
    st.error(describe(error, st.session_state))


def run_page(render):
    st.session_state["_faults_seen"] = set()
    try:
        render()
    except Exception as error:  # noqa: BLE001 - sichere Diagnose ohne Ausnahmeinhalt
        # Streamlit stop und rerun sind Steuerungssignale außerhalb von Exception.
        show_error(error)
        st.button("Ansicht erneut prüfen", key="retry_view")
    finally:
        st.session_state["_previous_faults"] = st.session_state.pop(
            "_faults_seen", set()
        )


def attempt(action, *args):
    """Ergebnis und Erfolg trennen, auch wenn eine Aktion None zurückgibt."""
    try:
        return True, action(*args)
    except Exception as error:  # noqa: BLE001 - zentrale Grenze mit sicherer Diagnose
        show_error(error)
        return False, None
