import uuid
from datetime import datetime


def new_id():
    return str(uuid.uuid4())


def timestamp():
    return datetime.now().strftime("%d.%m.%Y %H:%M")


class Workspace:
    """Fachlogik für die Daten einer einzelnen Sitzung."""

    def __init__(self, state):
        self.state = state

    def delete_chat(self, chat):
        self.state["chats"].remove(chat)
        if self.state["current_chat"] == chat["id"]:
            self.state["current_chat"] = None

    def delete_knowledge(self, item):
        self.state["knowledge"].remove(item)

    def delete_research(self, task):
        self.state["research"].remove(task)

    def set_status(self, task, status):
        task["status"] = status

    def start_template(self, template):
        chat = self.create_chat(template["name"])
        chat["messages"].append(
            {
                "role": "user",
                "content": (
                    "Bitte unterstütze mich nach dieser Vorlage: "
                    + template["description"]
                ),
            }
        )

    def create_project(self, name, description, category):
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

    def create_chat(self, title, project_id=None):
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

    def send_message(self, chat, prompt):
        chat["messages"].append({"role": "user", "content": prompt})

        chat["updated"] = timestamp()

        if chat["title"] == "Neuer Chat":
            chat["title"] = prompt[:50]

        self.add_activity("Nachricht im Chat: " + chat["title"])

    def delete_project(self, project):
        self.state["projects"].remove(project)
        for chat in self.state["chats"]:
            if chat["project_id"] == project["id"]:
                chat["project_id"] = None
        for item in self.state["knowledge"]:
            if item.get("project_id") == project["id"]:
                item["project_id"] = None
                item["project"] = "Keinem Projekt zugeordnet"

    def toggle_favorite(self, project):
        project["favorite"] = not project["favorite"]

    def archive(self, project):
        project["archived"] = True
        self.add_activity("Projekt archiviert: " + project["name"])

    def restore(self, project):
        project["archived"] = False

    def save_knowledge(self, title, category, content, project_id, project_name):
        self.state["knowledge"].append(
            {
                "id": new_id(),
                "title": title,
                "category": category,
                "content": content,
                "project": project_name,
                "project_id": project_id,
                "created": timestamp(),
            }
        )

        self.add_activity("Wissen gespeichert: " + title)

    def create_research(self, topic, objective, research_type):
        self.state["research"].append(
            {
                "id": new_id(),
                "topic": topic,
                "objective": objective,
                "type": research_type,
                "created": timestamp(),
                "status": "Geplant",
            }
        )

        self.add_activity("Recherche geplant: " + topic)

    def reset(self):
        for key in [
            "projects",
            "chats",
            "knowledge",
            "research",
            "activities",
            "favorites",
        ]:
            self.state[key] = []

        self.state["current_chat"] = None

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
