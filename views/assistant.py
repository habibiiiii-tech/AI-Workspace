import streamlit as st

from components.common import empty_state, section_title


def select_chat():
    st.session_state.current_chat = st.session_state.chat_selector


def render(workspace):
    section_title(
        "KI-Assistent",
        "Dein zentraler KI-Arbeitsbereich für Fragen, Aufgaben und Ideen.",
    )

    col1, col2 = st.columns([3, 1])

    with col1:
        workspaces = {None: "Allgemeiner Chat"}
        workspaces.update(
            {p["id"]: p["name"] for p in workspace.projects if not p["archived"]}
        )
        selected_project = st.selectbox(
            "Arbeitsbereich für neue Chats",
            list(workspaces),
            format_func=workspaces.get,
        )

    with col2:
        st.selectbox("KI-Modell", ["Noch kein Modell verbunden"], key="chat_model")

    st.info(
        "Die technische KI-Anbindung ist noch nicht eingerichtet. "
        "Du kannst die Chatverwaltung und Oberfläche bereits testen."
    )

    col1, col2 = st.columns([1, 3])

    with col1:
        if st.button("＋ Neuen Chat starten", use_container_width=True):
            workspace.create_chat("Neuer Chat", selected_project)
            st.rerun()

    chats = workspace.chats

    if chats:
        chat_options = {
            c["id"]: f"{i}. {c['title']}"
            for i, c in reversed(list(enumerate(chats, start=1)))
        }

        current_id = st.session_state.current_chat

        if current_id not in chat_options:
            current_id = next(iter(chat_options))

        if st.session_state.get("chat_selector") != current_id:
            st.session_state.chat_selector = current_id

        selected_chat_id = st.selectbox(
            "Gespräch auswählen",
            list(chat_options.keys()),
            format_func=lambda x: chat_options[x],
            key="chat_selector",
            on_change=select_chat,
        )

        st.session_state.current_chat = selected_chat_id

        chat = workspace.get_chat(selected_chat_id)

        if chat:
            project_name = next(
                (
                    p["name"]
                    for p in workspace.projects
                    if p["id"] == chat["project_id"]
                ),
                "Allgemeiner Chat",
            )
            st.caption("Arbeitsbereich: " + project_name)
            st.divider()

            for message in chat["messages"]:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            prompt = st.chat_input("Schreibe deine Nachricht ...")

            if prompt and prompt.strip():
                workspace.send_message(chat, prompt)

                st.rerun()

            if chat["messages"]:
                st.caption(
                    "Nachrichten werden lokal in der aktuellen Sitzung "
                    "gespeichert. Noch keine KI-Antworten."
                )

            if st.button("Chat löschen", key="delete_current_chat"):
                workspace.delete_chat(chat)

                st.rerun()

    else:
        empty_state(
            "Noch keine Gespräche",
            "Starte einen neuen Chat, um deine Unterhaltungen zu verwalten.",
        )
