PERSONAL_DEFAULTS = {
    "theme": "Hell",
    "username": "Jost",
    "model": "Noch kein Modell verbunden",
}


def work_defaults():
    return {
        "projects": [],
        "activities": [],
        "chats": [],
        "knowledge": [],
        "research": [],
        "workflows": [],
        "favorites": [],
        "current_chat": None,
        "search": "",
    }


def initialize_state(state):
    for key, value in {
        **work_defaults(),
        **PERSONAL_DEFAULTS,
        "nav": "Dashboard",
    }.items():
        if key not in state:
            state[key] = value
