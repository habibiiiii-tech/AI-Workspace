import uuid
from datetime import datetime

from services.session import PERSONAL_DEFAULTS, work_defaults
from services.transactions import atomic, replace_values, require_member
from services.validation import (
    KNOWLEDGE_CATEGORIES,
    PROJECT_CATEGORIES,
    RESEARCH_TYPES,
    STATUSES,
    THEMES,
    ValidationError,
    choice,
    text,
)


def new_id():
    return str(uuid.uuid4())


def timestamp():
    return datetime.now().strftime("%d.%m.%Y %H:%M")


class Workspace:
    """Fachlogik für die Daten einer einzelnen Sitzung."""

    def __init__(self, state):
        self.state = state

    @atomic
    def delete_chat(self, chat):
        require_member(self.chats, chat)
        self.state["chats"].remove(chat)
        if self.state["current_chat"] == chat["id"]:
            self.state["current_chat"] = None

    def delete_knowledge(self, item):
        require_member(self.knowledge, item)
        self.state["knowledge"].remove(item)

    def delete_research(self, task):
        require_member(self.research, task)
        self.state["research"].remove(task)

    def set_status(self, task, status):
        require_member(self.research, task)
        task["status"] = choice("Status", status, STATUSES)

    @atomic
    def start_template(self, template):
        prompt = text(
            "Nachricht",
            "Bitte unterstütze mich nach dieser Vorlage: " + template["description"],
        )
        chat = self.create_chat(template["name"])
        chat["messages"].append({"role": "user", "content": prompt})

    @property
    def active_projects(self):
        return [p for p in self.projects if not p["archived"]]

    def project_name(self, project_id):
        if project_id is None:
            return "Keinem Projekt zugeordnet"
        for project in self.active_projects:
            if project["id"] == project_id:
                return project["name"]
        raise ValidationError(
            "Das Projekt fehlt oder ist archiviert. Bitte wähle ein aktives Projekt."
        )

    @atomic
    def create_project(self, name, description, category):
        name = text("Projektname", name, trim=True)
        text("Projektbeschreibung", description, optional=True)
        choice("Kategorie", category, PROJECT_CATEGORIES)
        if any(p["name"].strip().casefold() == name.casefold() for p in self.projects):
            raise ValidationError("Dieser Projektname ist bereits vergeben.")
        project = {
            "id": new_id(),
            "name": name,
            "description": description,
            "category": category,
            "created": timestamp(),
            "favorite": False,
            "archived": False,
        }

        self.state["projects"].append(project)
        self.add_activity(f"Projekt erstellt: {name}")

    @atomic
    def create_chat(self, title, project_id=None):
        title = text("Chattitel", title, trim=True)
        self.project_name(project_id)
        chat = {
            "id": new_id(),
            "title": title,
            "project_id": project_id,
            "created": timestamp(),
            "updated": timestamp(),
            "messages": [],
            "favorite": False,
        }

        self.state["chats"].append(chat)
        self.state["current_chat"] = chat["id"]

        self.add_activity(f"Chat erstellt: {title}")
        return chat

    def get_chat(self, chat_id):
        for chat in self.state["chats"]:
            if chat["id"] == chat_id:
                return chat
        return None

    def add_activity(self, description):
        self.state["activities"].insert(
            0, {"description": description, "date": timestamp()}
        )

    @atomic
    def send_message(self, chat, prompt):
        require_member(self.chats, chat)
        text("Nachricht", prompt)
        chat["messages"].append({"role": "user", "content": prompt})

        chat["updated"] = timestamp()

        if chat["title"] == "Neuer Chat":
            chat["title"] = prompt.strip()[:50].rstrip()

        self.add_activity("Nachricht im Chat: " + chat["title"])

    @atomic
    def delete_project(self, project):
        require_member(self.projects, project)
        self.state["projects"].remove(project)
        for chat in self.state["chats"]:
            if chat["project_id"] == project["id"]:
                chat["project_id"] = None
        for item in self.state["knowledge"]:
            if item.get("project_id") == project["id"]:
                item["project_id"] = None
                item["project"] = "Keinem Projekt zugeordnet"

    def toggle_favorite(self, project):
        require_member(self.projects, project)
        project["favorite"] = not project["favorite"]

    @atomic
    def archive(self, project):
        require_member(self.projects, project)
        if project["archived"]:
            return
        project["archived"] = True
        self.add_activity("Projekt archiviert: " + project["name"])

    def restore(self, project):
        require_member(self.projects, project)
        project["archived"] = False

    @atomic
    def save_knowledge(self, title, category, content, project_id, project_name=None):
        title = text("Titel", title, trim=True)
        text("Inhalt", content)
        choice("Kategorie", category, KNOWLEDGE_CATEGORIES)
        actual_name = self.project_name(project_id)
        if project_name is not None and actual_name != project_name:
            raise ValidationError(
                "Projektname und Projektzuordnung stimmen nicht überein."
            )
        self.state["knowledge"].append(
            {
                "id": new_id(),
                "title": title,
                "category": category,
                "content": content,
                "project": actual_name,
                "project_id": project_id,
                "created": timestamp(),
            }
        )

        self.add_activity("Wissen gespeichert: " + title)

    @atomic
    def create_research(self, topic, objective, research_type):
        topic = text("Thema", topic, trim=True)
        text("Fragestellung und Ziel", objective, optional=True)
        choice("Analyseart", research_type, RESEARCH_TYPES)
        self.state["research"].append(
            {
                "id": new_id(),
                "topic": topic,
                "objective": objective,
                "type": research_type,
                "created": timestamp(),
                "status": STATUSES[0],
            }
        )

        self.add_activity("Recherche geplant: " + topic)

    def set_username(self, name):
        self.state["username"] = text("Benutzername", name, trim=True)

    def set_theme(self, theme):
        self.state["theme"] = choice("Darstellung", theme, THEMES)

    def reset_settings(self):
        replace_values(self.state, PERSONAL_DEFAULTS)

    def clear_work(self, word):
        if word != "LÖSCHEN":
            raise ValidationError("Bitte gib exakt LÖSCHEN ein.")
        replace_values(self.state, work_defaults())

    @property
    def projects(self):
        return self.state["projects"]

    @property
    def chats(self):
        return self.state["chats"]

    @property
    def knowledge(self):
        return self.state["knowledge"]

    @property
    def research(self):
        return self.state["research"]

    @property
    def activities(self):
        return self.state["activities"]
