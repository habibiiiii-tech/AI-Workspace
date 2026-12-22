import streamlit as st

from components.common import section_title


def render(workspace):
    section_title("Verlauf", "Finde und verwalte deine bisherigen Gespräche.")

    search_chat = st.text_input("Chats suchen", placeholder="Gespräche durchsuchen ...")

    for chat in reversed(workspace.chats):
        if search_chat.lower() not in chat["title"].lower():
            continue

        with st.container(border=True):
            st.markdown("### " + chat["title"])

            st.caption(
                f"Erstellt: {chat['created']} · Nachrichten: {len(chat['messages'])}"
            )

            col1, col2 = st.columns([3, 1])

            with col1:
                if st.button("Gespräch öffnen", key="open_chat_" + chat["id"]):
                    st.session_state.current_chat = chat["id"]
                    st.session_state.next_page = "KI-Assistent"
                    st.rerun()

            with col2:
                if st.button("Löschen", key="history_delete_" + chat["id"]):
                    workspace.delete_chat(chat)

                    st.rerun()
