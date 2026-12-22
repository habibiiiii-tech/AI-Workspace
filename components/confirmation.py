"""Pro Sitzung ist genau eine Bestätigung für genau ein Ziel offen."""

from uuid import uuid4

import streamlit as st

from services.validation import ValidationError


def _open(target):
    st.session_state.pending_action = (target, uuid4().hex)


def finish_page():
    # Verschwindet das Ziel durch Navigation, Suche oder Chatwechsel, verfällt die Anfrage.
    if not st.session_state.pop("confirmation_visible", False):
        st.session_state.pop("pending_action", None)


def confirm(
    target,
    label,
    name,
    consequences,
    action,
    *,
    final="Endgültig löschen",
    require_word=False,
    notice="Löschung abgeschlossen.",
):
    st.button(label, key=target, on_click=_open, args=(target,))
    pending = st.session_state.get("pending_action")
    if not pending or pending[0] != target:
        return
    st.session_state.confirmation_visible = True
    token = pending[1]
    with st.container(border=True):
        st.text(name)
        st.warning(consequences)
        if require_word:
            word = st.text_input(
                "Gib zur Bestätigung LÖSCHEN ein.", key="word_" + token
            )
        if st.button("Abbrechen", key="cancel_" + token):
            st.session_state.pop("pending_action")
            st.rerun()
        if st.button(final, key="confirm_" + token, type="primary"):
            try:
                if require_word:
                    action(word)
                else:
                    action()
            except ValidationError as error:
                st.error(str(error))
                return
            st.session_state.pop("pending_action")
            st.session_state.notice = notice
            st.rerun()


def confirm_chat(workspace, chat, *, history=False):
    confirm(
        ("history_delete_" if history else "delete_current_chat_") + chat["id"],
        "Löschen" if history else "Chat löschen",
        "Chat: " + chat["title"],
        "Dieses Gespräch und alle seine Nachrichten werden unwiderruflich gelöscht.",
        lambda: workspace.delete_chat(chat),
    )
