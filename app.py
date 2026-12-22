
import streamlit as st
from datetime import datetime
import uuid

# ============================================================
# AI WORKSPACE 1.0
# UNIVERSAL AI PLATFORM
# ============================================================

st.set_page_config(
    page_title="AI Workspace",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 1. DATEN UND SITZUNGSVERWALTUNG
# ============================================================

def initialize_state():
    defaults = {
        "projects": [],
        "chats": [],
        "knowledge": [],
        "research": [],
        "workflows": [],
        "favorites": [],
        "current_chat": None,
        "nav": "Dashboard",
        "theme": "Hell",
        "username": "Jost",
        "model": "Noch kein Modell verbunden",
        "search": "",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

initialize_state()


def new_id():
    return str(uuid.uuid4())[:8]


def timestamp():
    return datetime.now().strftime("%d.%m.%Y %H:%M")


def add_activity(description):
    if "activities" not in st.session_state:
        st.session_state.activities = []

    st.session_state.activities.insert(0, {
        "description": description,
        "date": timestamp()
    })


# ============================================================
# 2. DESIGN UND STYLING
# ============================================================

def apply_design():

    if st.session_state.theme == "Dunkel":
        bg = "#10141d"
        sidebar = "#171d29"
        card = "#1c2432"
        text = "#edf2fa"
        muted = "#9ca9bb"
        border = "#303b4d"
        accent = "#829cff"
    else:
        bg = "#f4f6fa"
        sidebar = "#ffffff"
        card = "#ffffff"
        text = "#192338"
        muted = "#758197"
        border = "#e3e8f0"
        accent = "#4769dc"

    st.markdown(f"""
    <style>

    .stApp {{
        background-color: {bg};
        color: {text};
    }}

    [data-testid="stSidebar"] {{
        background-color: {sidebar};
        border-right: 1px solid {border};
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 4rem;
        max-width: 1500px;
    }}

    h1, h2, h3, h4, p, label {{
        color: {text};
    }}

    .workspace-card {{
        background: {card};
        border: 1px solid {border};
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 12px;
        min-height: 120px;
    }}

    .workspace-card h3 {{
        font-size: 19px;
        margin-bottom: 8px;
    }}

    .workspace-muted {{
        color: {muted};
        font-size: 13px;
    }}

    .workspace-label {{
        color: {muted};
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}

    .workspace-number {{
        font-size: 29px;
        font-weight: 700;
        margin-top: 8px;
    }}

    .workspace-logo {{
        font-size: 24px;
        font-weight: 800;
        letter-spacing: -1px;
    }}

    div.stButton > button {{
        border-radius: 9px;
        min-height: 40px;
        font-weight: 500;
    }}

    div[data-testid="stMetric"] {{
        background: {card};
        border: 1px solid {border};
        border-radius: 12px;
        padding: 16px;
    }}

    [data-testid="stExpander"] {{
        border: 1px solid {border};
        border-radius: 10px;
    }}

    .stTextInput input,
    .stTextArea textarea {{
        border-radius: 9px;
    }}

    </style>
    """, unsafe_allow_html=True)


apply_design()


# ============================================================
# 3. HILFSFUNKTIONEN
# ============================================================

def section_title(title, subtitle=None):
    st.title(title)

    if subtitle:
        st.caption(subtitle)


def empty_state(title, description):
    st.markdown(f"""
    <div class="workspace-card">
        <h3>{title}</h3>
        <p class="workspace-muted">{description}</p>
    </div>
    """, unsafe_allow_html=True)


def create_project(name, description, category):
    project = {
        "id": new_id(),
        "name": name,
        "description": description,
        "category": category,
        "created": timestamp(),
        "favorite": False,
        "archived": False,
    }

    st.session_state.projects.append(project)
    add_activity(f"Projekt erstellt: {name}")


def create_chat(title, project_id=None):
    chat = {
        "id": new_id(),
        "title": title,
        "project_id": project_id,
        "created": timestamp(),
        "updated": timestamp(),
        "messages": [],
        "favorite": False,
    }

    st.session_state.chats.append(chat)
    st.session_state.current_chat = chat["id"]

    add_activity(f"Chat erstellt: {title}")


def select_chat():
    st.session_state.current_chat = st.session_state.chat_selector


def get_chat(chat_id):
    for chat in st.session_state.chats:
        if chat["id"] == chat_id:
            return chat
    return None


# ============================================================
# 4. SIDEBAR UND NAVIGATION
# ============================================================

# Streamlit erlaubt Änderungen am Widget-Zustand nur vor dem Rendern.
if "next_page" in st.session_state:
    st.session_state.nav = st.session_state.pop("next_page")

if "notice" in st.session_state:
    st.success(st.session_state.pop("notice"))

with st.sidebar:

    st.markdown(
        '<div class="workspace-logo">✳ AI Workspace</div>',
        unsafe_allow_html=True
    )

    st.caption("YOUR PERSONAL AI PLATFORM")

    st.divider()

    navigation = {
        "Dashboard": "⌂ Dashboard",
        "KI-Assistent": "✳ KI-Assistent",
        "Meine Projekte": "▦ Meine Projekte",
        "Wissensbibliothek": "▤ Wissensbibliothek",
        "Recherche & Analyse": "⌕ Recherche & Analyse",
        "Verlauf": "◷ Verlauf",
        "Gespeicherte Inhalte": "☆ Gespeicherte Inhalte",
        "Vorlagen & Workflows": "⟳ Vorlagen & Workflows",
        "Einstellungen": "⚙ Einstellungen",
    }

    selected = st.radio(
        "Navigation",
        list(navigation.keys()),
        format_func=lambda x: navigation[x],
        key="nav",
        label_visibility="collapsed",
    )

    st.divider()

    if st.button("＋ Neuer Chat", use_container_width=True):
        create_chat("Neuer Chat")
        st.session_state.next_page = "KI-Assistent"
        st.rerun()

    st.divider()

    st.caption("LETZTE PROJEKTE")

    active_projects = [
        p for p in st.session_state.projects
        if not p["archived"]
    ]

    if active_projects:
        for project in active_projects[-4:]:
            st.caption("▦ " + project["name"])
    else:
        st.caption("Noch keine Projekte")

    st.divider()

    st.caption("SYSTEM")

    st.caption("Version 1.0")
    st.caption("Prototyp · Lokale Sitzung")


# ============================================================
# 5. DASHBOARD
# ============================================================

if selected == "Dashboard":

    section_title(
        "Willkommen zurück!",
        "Dein zentraler Arbeitsbereich für KI, Wissen und Projekte."
    )

    st.markdown("")

    active_projects = [
        p for p in st.session_state.projects
        if not p["archived"]
    ]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Aktive Projekte", len(active_projects))
    col2.metric("Gesamte Chats", len(st.session_state.chats))
    col3.metric("Wissenseinträge", len(st.session_state.knowledge))
    col4.metric("Rechercheaufträge", len(st.session_state.research))

    st.divider()

    st.subheader("Schnellzugriff")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### ✳ KI-Assistent")
            st.caption("Neue Gespräche und Aufgaben starten.")

            if st.button("Chat öffnen", key="dash_chat", use_container_width=True):
                st.session_state.next_page = "KI-Assistent"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.markdown("### ▦ Projekte")
            st.caption("Eigene Arbeitsbereiche organisieren.")

            if st.button("Projekte öffnen", key="dash_projects", use_container_width=True):
                st.session_state.next_page = "Meine Projekte"
                st.rerun()

    with col3:
        with st.container(border=True):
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
                "Erstelle dein erstes Projekt, um deine Arbeit zu organisieren."
            )

    with right:
        st.subheader("Letzte Aktivitäten")

        activities = st.session_state.get("activities", [])

        if activities:
            for activity in activities[:8]:
                st.write("• " + activity["description"])
                st.caption(activity["date"])
        else:
            st.caption("Noch keine Aktivitäten vorhanden.")

        st.divider()

        st.subheader("Favoriten")

        favorites = [
            p for p in st.session_state.projects
            if p["favorite"]
        ]

        if favorites:
            for project in favorites:
                st.write("☆ " + project["name"])
        else:
            st.caption("Noch keine Favoriten.")


# ============================================================
# 6. KI-ASSISTENT
# ============================================================

elif selected == "KI-Assistent":

    section_title(
        "KI-Assistent",
        "Dein zentraler KI-Arbeitsbereich für Fragen, Aufgaben und Ideen."
    )

    col1, col2 = st.columns([3, 1])

    with col1:
        workspaces = {None: "Allgemeiner Chat"}
        workspaces.update({
            p["id"]: p["name"] for p in st.session_state.projects
            if not p["archived"]
        })
        selected_project = st.selectbox(
            "Arbeitsbereich für neue Chats",
            list(workspaces),
            format_func=workspaces.get,
        )

    with col2:
        st.selectbox(
            "KI-Modell",
            ["Noch kein Modell verbunden"],
            key="chat_model"
        )

    st.info(
        "Die technische KI-Anbindung ist noch nicht eingerichtet. "
        "Du kannst die Chatverwaltung und Oberfläche bereits testen."
    )

    col1, col2 = st.columns([1, 3])

    with col1:
        if st.button("＋ Neuen Chat starten", use_container_width=True):
            create_chat("Neuer Chat", selected_project)
            st.rerun()

    chats = st.session_state.chats

    if chats:

        chat_options = {
            c["id"]: f'{i}. {c["title"]}'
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

        chat = get_chat(selected_chat_id)

        if chat:
            project_name = next(
                (p["name"] for p in st.session_state.projects
                 if p["id"] == chat["project_id"]), "Allgemeiner Chat"
            )
            st.caption("Arbeitsbereich: " + project_name)
            st.divider()

            for message in chat["messages"]:

                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            prompt = st.chat_input("Schreibe deine Nachricht ...")

            if prompt and prompt.strip():

                chat["messages"].append({
                    "role": "user",
                    "content": prompt
                })

                chat["updated"] = timestamp()

                if chat["title"] == "Neuer Chat":
                    chat["title"] = prompt[:50]

                add_activity("Nachricht im Chat: " + chat["title"])

                st.rerun()

            if chat["messages"]:
                st.caption(
                    "Nachrichten werden lokal in der aktuellen Sitzung "
                    "gespeichert. Noch keine KI-Antworten."
                )

            if st.button("Chat löschen", key="delete_current_chat"):
                st.session_state.chats = [
                    c for c in st.session_state.chats
                    if c["id"] != selected_chat_id
                ]
                st.session_state.current_chat = None
                st.rerun()

    else:
        empty_state(
            "Noch keine Gespräche",
            "Starte einen neuen Chat, um deine Unterhaltungen zu verwalten."
        )


# ============================================================
# 7. PROJEKTVERWALTUNG
# ============================================================

elif selected == "Meine Projekte":

    section_title(
        "Meine Projekte",
        "Organisiere deine Themen in eigenen Arbeitsbereichen."
    )

    tab1, tab2 = st.tabs(["Alle Projekte", "Neues Projekt"])

    with tab2:

        with st.form("create_project_form"):

            name = st.text_input("Projektname")

            description = st.text_area(
                "Projektbeschreibung",
                placeholder="Was möchtest du in diesem Projekt erreichen?"
            )

            category = st.selectbox(
                "Kategorie",
                [
                    "Allgemein",
                    "Investment",
                    "Beruf & Business",
                    "Lernen & Wissen",
                    "Technologie",
                    "Privat",
                    "Sonstiges"
                ]
            )

            submit = st.form_submit_button(
                "Projekt erstellen",
                type="primary"
            )

            if submit:

                if any(p["name"].casefold() == name.strip().casefold()
                       for p in st.session_state.projects):
                    st.error("Dieser Projektname ist bereits vergeben.")
                elif name.strip():
                    create_project(name.strip(), description, category)
                    st.session_state.notice = "Projekt erfolgreich erstellt."
                    st.rerun()
                else:
                    st.error("Bitte gib einen Projektnamen ein.")

    with tab1:

        search_project = st.text_input(
            "Projekte durchsuchen",
            placeholder="Projektname suchen ..."
        )

        for project in st.session_state.projects:

            if project["archived"]:
                continue

            if search_project.lower() not in project["name"].lower():
                continue

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(
                        f"### {'☆ ' if not project['favorite'] else '★ '}"
                        f"{project['name']}"
                    )

                    st.caption(project["category"])

                    st.write(
                        project["description"]
                        or "Keine Beschreibung hinterlegt."
                    )

                    st.caption("Erstellt: " + project["created"])

                with col2:

                    if st.button(
                        "☆ Favorit" if not project["favorite"] else "★ Favorit",
                        key="fav_" + project["id"]
                    ):
                        project["favorite"] = not project["favorite"]
                        st.rerun()

                    if st.button(
                        "Archivieren",
                        key="archive_" + project["id"]
                    ):
                        project["archived"] = True
                        add_activity("Projekt archiviert: " + project["name"])
                        st.rerun()

                    if st.button(
                        "Löschen",
                        key="delete_" + project["id"]
                    ):
                        st.session_state.projects.remove(project)
                        for chat in st.session_state.chats:
                            if chat["project_id"] == project["id"]:
                                chat["project_id"] = None
                        for item in st.session_state.knowledge:
                            if item.get("project_id") == project["id"]:
                                item["project_id"] = None
                                item["project"] = "Keinem Projekt zugeordnet"
                        st.rerun()

        st.divider()
        st.subheader("Archivierte Projekte")

        for project in st.session_state.projects:

            if project["archived"]:

                with st.expander(project["name"]):

                    if st.button(
                        "Wiederherstellen",
                        key="restore_" + project["id"]
                    ):
                        project["archived"] = False
                        st.rerun()


# ============================================================
# 8. WISSENSBIBLIOTHEK
# ============================================================

elif selected == "Wissensbibliothek":

    section_title(
        "Wissensbibliothek",
        "Sammle und organisiere Informationen, Dokumente und Notizen."
    )

    tab1, tab2 = st.tabs(["Wissenseinträge", "Neuer Eintrag"])

    with tab2:

        with st.form("knowledge_form"):

            title = st.text_input("Titel")

            category = st.selectbox(
                "Kategorie",
                [
                    "Allgemein",
                    "Investment",
                    "Beruf",
                    "Technologie",
                    "Lernen",
                    "Sonstiges"
                ]
            )

            content = st.text_area(
                "Inhalt",
                height=180
            )

            project_names = {None: "Keinem Projekt zugeordnet"}
            project_names.update({
                p["id"]: p["name"] for p in st.session_state.projects
            })
            project_id = st.selectbox(
                "Projektzuordnung",
                list(project_names),
                format_func=project_names.get,
            )

            submit = st.form_submit_button(
                "Wissen speichern",
                type="primary"
            )

            if submit:

                if title.strip() and content.strip():

                    st.session_state.knowledge.append({
                        "id": new_id(),
                        "title": title,
                        "category": category,
                        "content": content,
                        "project": project_names[project_id],
                        "project_id": project_id,
                        "created": timestamp(),
                    })

                    add_activity("Wissen gespeichert: " + title)

                    st.session_state.notice = "Eintrag gespeichert."
                    st.rerun()

                else:
                    st.error("Titel und Inhalt sind erforderlich.")

    with tab1:

        search_knowledge = st.text_input(
            "Wissen durchsuchen",
            placeholder="Nach Titel oder Inhalt suchen ..."
        )

        for item in reversed(st.session_state.knowledge):

            if search_knowledge.lower() not in (
                item["title"] + item["content"]
            ).lower():
                continue

            with st.expander(item["title"]):

                st.caption(
                    item["category"] + " · " + item["created"]
                )

                st.write(item["content"])

                st.caption("Projekt: " + item["project"])

                if st.button(
                    "Eintrag löschen",
                    key="knowledge_delete_" + item["id"]
                ):
                    st.session_state.knowledge.remove(item)
                    st.rerun()


# ============================================================
# 9. RECHERCHE UND ANALYSE
# ============================================================

elif selected == "Recherche & Analyse":

    section_title(
        "Recherche & Analyse",
        "Plane und organisiere komplexe Recherche- und Analyseaufgaben."
    )

    st.info(
        "Webrecherche, externe Datenquellen und KI-Analysen werden "
        "in späteren Entwicklungsstufen angebunden."
    )

    with st.form("research_form"):

        topic = st.text_input(
            "Thema",
            placeholder="z. B. Entwicklung des Halbleitermarktes"
        )

        objective = st.text_area(
            "Fragestellung und Ziel",
            height=130
        )

        research_type = st.selectbox(
            "Analyseart",
            [
                "Allgemeine Recherche",
                "Unternehmensanalyse",
                "Marktanalyse",
                "Datenanalyse",
                "Dokumentenanalyse",
                "Vergleichsanalyse"
            ]
        )

        submit = st.form_submit_button(
            "Rechercheauftrag erstellen",
            type="primary"
        )

        if submit:

            if topic.strip():

                st.session_state.research.append({
                    "id": new_id(),
                    "topic": topic,
                    "objective": objective,
                    "type": research_type,
                    "created": timestamp(),
                    "status": "Geplant"
                })

                add_activity("Recherche geplant: " + topic)

                st.session_state.notice = "Rechercheauftrag erstellt."
                st.rerun()

            else:
                st.error("Bitte gib ein Thema ein.")

    st.divider()

    st.subheader("Deine Rechercheaufträge")

    for task in reversed(st.session_state.research):

        with st.container(border=True):

            st.markdown("### " + task["topic"])

            st.caption(
                task["type"] + " · " + task["created"]
            )

            st.write(task["objective"])

            status = st.selectbox(
                "Status",
                ["Geplant", "In Bearbeitung", "Abgeschlossen"],
                index=[
                    "Geplant",
                    "In Bearbeitung",
                    "Abgeschlossen"
                ].index(task["status"]),
                key="research_status_" + task["id"]
            )

            task["status"] = status

            if st.button(
                "Auftrag löschen",
                key="research_delete_" + task["id"]
            ):
                st.session_state.research.remove(task)
                st.rerun()


# ============================================================
# 10. CHATVERLAUF
# ============================================================

elif selected == "Verlauf":

    section_title(
        "Verlauf",
        "Finde und verwalte deine bisherigen Gespräche."
    )

    search_chat = st.text_input(
        "Chats suchen",
        placeholder="Gespräche durchsuchen ..."
    )

    for chat in reversed(st.session_state.chats):

        if search_chat.lower() not in chat["title"].lower():
            continue

        with st.container(border=True):

            st.markdown("### " + chat["title"])

            st.caption(
                f"Erstellt: {chat['created']} · "
                f"Nachrichten: {len(chat['messages'])}"
            )

            col1, col2 = st.columns([3, 1])

            with col1:

                if st.button(
                    "Gespräch öffnen",
                    key="open_chat_" + chat["id"]
                ):
                    st.session_state.current_chat = chat["id"]
                    st.session_state.next_page = "KI-Assistent"
                    st.rerun()

            with col2:

                if st.button(
                    "Löschen",
                    key="history_delete_" + chat["id"]
                ):
                    st.session_state.chats.remove(chat)
                    if st.session_state.current_chat == chat["id"]:
                        st.session_state.current_chat = None
                    st.rerun()


# ============================================================
# 11. GESPEICHERTE INHALTE
# ============================================================

elif selected == "Gespeicherte Inhalte":

    section_title(
        "Gespeicherte Inhalte",
        "Deine Favoriten und wichtigen Informationen an einem Ort."
    )

    st.subheader("Favorisierte Projekte")

    favorites = [
        p for p in st.session_state.projects
        if p["favorite"]
    ]

    if favorites:

        for project in favorites:
            st.write("★ " + project["name"])

    else:
        st.caption("Noch keine favorisierten Projekte.")

    st.divider()

    st.subheader("Gespeichertes Wissen")

    for item in st.session_state.knowledge:

        with st.expander(item["title"]):
            st.write(item["content"])


# ============================================================
# 12. VORLAGEN UND WORKFLOWS
# ============================================================

elif selected == "Vorlagen & Workflows":

    section_title(
        "Vorlagen & Workflows",
        "Wiederverwendbare Arbeitsabläufe für deine Projekte."
    )

    templates = [
        {
            "name": "Aktienanalyse",
            "category": "Investment",
            "description": "Geschäftsmodell, Markt, Wettbewerb, Kennzahlen, Risiken und Bewertung untersuchen."
        },
        {
            "name": "Unternehmensanalyse",
            "category": "Business",
            "description": "Unternehmen, Geschäftsmodell, Strategie und wirtschaftliche Entwicklung analysieren."
        },
        {
            "name": "Dokumentenprüfung",
            "category": "Dokumente",
            "description": "Dokumente prüfen, Informationen extrahieren und Auffälligkeiten identifizieren."
        },
        {
            "name": "Lernassistent",
            "category": "Lernen",
            "description": "Lernstoff erklären, zusammenfassen und mit Verständnisfragen überprüfen."
        },
        {
            "name": "Marktrecherche",
            "category": "Recherche",
            "description": "Markt, Zielgruppen, Wettbewerber und Chancen untersuchen."
        }
    ]

    for template in templates:

        with st.container(border=True):

            st.markdown("### " + template["name"])

            st.caption(template["category"])

            st.write(template["description"])

            if st.button(
                "Vorlage verwenden",
                key="template_" + template["name"]
            ):

                create_chat(template["name"])

                chat = get_chat(st.session_state.current_chat)

                chat["messages"].append({
                    "role": "user",
                    "content": (
                        "Bitte unterstütze mich nach dieser Vorlage: "
                        + template["description"]
                    )
                })

                st.session_state.next_page = "KI-Assistent"
                st.rerun()


# ============================================================
# 13. EINSTELLUNGEN
# ============================================================

elif selected == "Einstellungen":

    section_title(
        "Einstellungen",
        "Verwalte die grundlegende Konfiguration deiner Plattform."
    )

    tab1, tab2, tab3 = st.tabs([
        "Allgemein",
        "KI-Modelle",
        "System"
    ])

    with tab1:

        st.subheader("Persönliche Einstellungen")

        username = st.text_input(
            "Benutzername",
            value=st.session_state.username
        )

        if username != st.session_state.username:
            st.session_state.username = username

        theme = st.selectbox(
            "Darstellung",
            ["Hell", "Dunkel"],
            index=["Hell", "Dunkel"].index(
                st.session_state.theme
            )
        )

        if theme != st.session_state.theme:
            st.session_state.theme = theme
            st.rerun()

    with tab2:

        st.subheader("KI-Anbieter")

        st.info(
            "Die Plattform ist noch nicht mit externen KI-Anbietern verbunden."
        )

        providers = [
            "OpenAI",
            "Google Gemini",
            "Anthropic Claude",
            "Lokale KI-Modelle"
        ]

        for provider in providers:
            st.write("○ " + provider + " – noch nicht verbunden")

    with tab3:

        st.subheader("Systeminformationen")

        st.write("Plattform: AI Workspace")
        st.write("Version: 1.0")
        st.write("Framework: Streamlit")
        st.write("Programmiersprache: Python")
        st.write("Datenbank: Noch nicht verbunden")
        st.write("KI-Anbindung: Noch nicht verbunden")
        st.write("Speicherung: Aktuelle Sitzung")

        st.warning(
            "Achtung: Deine Daten werden momentan nur in der "
            "Streamlit-Sitzung gehalten. Sie sind noch nicht dauerhaft gespeichert."
        )

        if st.button("Sitzungsdaten zurücksetzen"):

            for key in [
                "projects",
                "chats",
                "knowledge",
                "research",
                "activities",
                "favorites",
            ]:
                st.session_state[key] = []

            st.session_state.current_chat = None

            st.session_state.notice = "Sitzungsdaten zurückgesetzt."
            st.rerun()


# ============================================================
# 14. FOOTER
# ============================================================

st.divider()

left, right = st.columns([3, 1])

with left:
    st.caption("AI WORKSPACE · UNIVERSAL AI PLATFORM")

with right:
    st.caption("Version 1.0 · Entwicklungsstand")
