def initialize_state(state):
    defaults = {
        "projects": [],
        "activities": [],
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
        if key not in state:
            state[key] = value
