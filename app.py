
import streamlit as st

# ==========================================
# AI WORKSPACE - VERSION 0.2
# ==========================================

st.set_page_config(
    page_title="AI Workspace",
    page_icon="🧠",
    layout="wide"
)

# Design
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        max-width: 1200px;
    }
    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128,128,128,0.2);
    }
    .welcome-box {
        padding: 28px;
        border-radius: 14px;
        background: linear-gradient(120deg, #172554, #312e81);
        color: white;
        margin-bottom: 25px;
    }
    .welcome-box p {
        color: #dbeafe;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# SITZUNGSSPEICHER
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "projects" not in st.session_state:
    st.session_state.projects = [
        "Investmentanalyse",
        "Lernen & Wissen",
        "Beruf & Business"
    ]


# ==========================================
# SEITENLEISTE
# ==========================================

with st.sidebar:

    st.title("🧠 AI Workspace")
    st.caption("Your personal AI platform")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "KI-Assistent",
            "Meine Projekte",
            "Verlauf",
            "Einstellungen"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("VERSION 0.2")
    st.caption("Deine persönliche KI-Plattform")


# ==========================================
# SEITE 1: KI-ASSISTENT
# ==========================================

if page == "KI-Assistent":

    st.markdown("""
    <div class="welcome-box">
        <h1>Willkommen in deinem AI Workspace</h1>
        <p>Dein zentraler Ort für Recherche, Analyse und Wissen.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])

    with col1:
        st.subheader("Was möchtest du herausfinden?")

    with col2:
        model = st.selectbox(
            "KI-Modell",
            ["Noch nicht verbunden", "Gemini", "OpenAI", "Claude"]
        )

    st.caption(
        "Stelle eine Frage oder beschreibe eine Aufgabe. "
        "Die KI-Anbindung folgt im nächsten Entwicklungsschritt."
    )

    # Bisherige Nachrichten anzeigen
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Neue Nachricht
    prompt = st.chat_input(
        "Schreibe deine Frage oder Aufgabe..."
    )

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        antwort = (
            "Deine Anfrage wurde aufgenommen. "
            "Ein KI-Modell ist noch nicht angeschlossen. "
            "Das richten wir als Nächstes ein."
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": antwort
        })

        with st.chat_message("assistant"):
            st.markdown(antwort)


# ==========================================
# SEITE 2: PROJEKTE
# ==========================================

elif page == "Meine Projekte":

    # Speicher für die einzelnen Projekt-Chats
    if "project_chats" not in st.session_state:
        st.session_state.project_chats = {}

    if "active_project" not in st.session_state:
        st.session_state.active_project = None

    # ------------------------------------------
    # EINZELNES PROJEKT
    # ------------------------------------------

    if st.session_state.active_project:

        project = st.session_state.active_project

        if project not in st.session_state.project_chats:
            st.session_state.project_chats[project] = []

        if st.button("← Zurück zu meinen Projekten"):
            st.session_state.active_project = None
            st.rerun()

        st.title(project)
        st.caption("Dein persönlicher KI-Arbeitsbereich")

        st.divider()

        tab1, tab2, tab3 = st.tabs(
            ["KI-Chat", "Dokumente", "Gespeicherte Analysen"]
        )

        # PROJEKT-CHAT
        with tab1:

            st.subheader("Projekt-Chat")

            st.caption(
                "Hier kannst du Fragen und Aufgaben zu diesem Projekt bearbeiten."
            )

            for message in st.session_state.project_chats[project]:

                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            prompt = st.chat_input(
                f"Frage zu {project} stellen...",
                key=f"project_chat_{project}"
            )

            if prompt:

                st.session_state.project_chats[project].append({
                    "role": "user",
                    "content": prompt
                })

                antwort = (
                    f"Deine Nachricht wurde im Projekt **{project}** "
                    "gespeichert. Eine echte KI-Antwort folgt, sobald wir "
                    "ein KI-Modell angeschlossen haben."
                )

                st.session_state.project_chats[project].append({
                    "role": "assistant",
                    "content": antwort
                })

                st.rerun()

        # DOKUMENTE
        with tab2:

            st.subheader("Projekt-Dokumente")

            st.info(
                "Hier bauen wir später den Upload von PDFs, "
                "Excel-Dateien und weiteren Dokumenten ein."
            )

        # GESPEICHERTE ANALYSEN
        with tab3:

            st.subheader("Gespeicherte Analysen")

            st.info(
                "Hier kannst du später wichtige KI-Ergebnisse "
                "und Analysen dauerhaft ablegen."
            )

    # ------------------------------------------
    # PROJEKTÜBERSICHT
    # ------------------------------------------

    else:

        st.title("Meine Projekte")
        st.write("Hier verwaltest du deine eigenen KI-Arbeitsbereiche.")

        for nummer, project in enumerate(st.session_state.projects):

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:
                    st.subheader(project)
                    st.caption("Eigener Chat und Wissensbereich")

                with col2:
                    if st.button("Öffnen", key=f"open_{nummer}"):
                        st.session_state.active_project = project
                        st.rerun()

        st.divider()

        st.subheader("Neues Projekt erstellen")

        new_project = st.text_input(
            "Projektname",
            placeholder="Zum Beispiel: Ernährungsanalyse"
        )

        if st.button("Projekt hinzufügen"):

            if new_project.strip():

                if new_project not in st.session_state.projects:
                    st.session_state.projects.append(new_project)
                    st.success("Projekt wurde hinzugefügt!")
                    st.rerun()

                else:
                    st.warning("Dieses Projekt existiert bereits.")

            else:
                st.warning("Bitte gib einen Projektnamen ein.")

# ==========================================
# SEITE 3: VERLAUF
# ==========================================

elif page == "Verlauf":

    st.title("Gesprächsverlauf")
    st.write("Hier findest du deine bisherigen Gespräche.")

    if st.session_state.messages:

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if st.button("Gesprächsverlauf löschen"):
            st.session_state.messages = []
            st.rerun()

    else:
        st.info("Bisher gibt es noch keine Gespräche.")


# ==========================================
# SEITE 4: EINSTELLUNGEN
# ==========================================

elif page == "Einstellungen":

    st.title("Einstellungen")

    st.subheader("KI-Modelle")

    st.write(
        "Hier werden später deine verschiedenen "
        "KI-Anbieter und deren Verbindungen verwaltet."
    )

    st.info("Noch keine KI-Modelle verbunden.")

    st.subheader("Anwendung")

    st.write("AI Workspace – Version 0.2")

    st.caption(
        "Weitere Einstellungen für Datenschutz, "
        "Speicherung und Benutzeroberfläche folgen."
    )
