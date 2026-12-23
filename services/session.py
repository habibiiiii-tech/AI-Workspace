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
        "nav": "Marktübersicht",
    }.items():
        if key not in state:
            state[key] = value


def prepare_session(state, pages):
    """Nur kurzlebige Auswahlwerte korrigieren, Nutzdaten niemals ersetzen."""
    from services.backup import LISTS, SETTINGS, validate_data
    from services.errors import StateError
    from services.validation import THEMES, ValidationError

    initialize_state(state)
    if not isinstance(state.get("notice"), str):
        state.pop("notice", None)
    if not isinstance(state.get("search"), str):
        state["search"] = ""
    for key in ("nav", "next_page"):
        if key in state and (
            not isinstance(state[key], str) or state[key] not in pages
        ):
            state[key] = next(iter(pages))
    if state.get("edit_theme") not in THEMES:
        state.pop("edit_theme", None)
    if not isinstance(state.get("edit_username"), str):
        state.pop("edit_username", None)
    pending = state.get("pending_action")
    if (
        not isinstance(pending, tuple)
        or len(pending) != 2
        or not all(isinstance(v, str) for v in pending)
    ):
        state.pop("pending_action", None)
    draft = state.get("rejected_message")
    if (
        not isinstance(draft, tuple)
        or len(draft) != 3
        or not all(isinstance(v, str) for v in draft)
    ):
        state.pop("rejected_message", None)
    if type(state.get("backup_generation", 0)) is not int:
        state.pop("backup_generation", None)
    try:
        validate_data(
            {
                **{k: state[k] for k in LISTS},
                "settings": {k: state[k] for k in SETTINGS},
            }
        )
    except ValidationError as error:
        raise StateError() from error
    ids = {chat["id"] for chat in state["chats"]}
    for key in ("current_chat", "chat_selector"):
        if not isinstance(state.get(key), str) or state[key] not in ids:
            if key == "current_chat":
                state[key] = None
            else:
                state.pop(key, None)
