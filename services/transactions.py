"""Änderungen an bestehenden Objekten bei Fehlern rückgängig machen."""

from functools import wraps

from services.errors import StateError
from services.session import PERSONAL_DEFAULTS, work_defaults


def replace_values(state, changes):
    old = {key: state[key] for key in changes}
    try:
        state.update(changes)
    except Exception:
        for key, value in old.items():
            state[key] = value
        raise


def atomic(method):
    @wraps(method)
    def write(self, *args, **kwargs):
        # Flache Kopien genügen: Nur Datensätze, Listen und Nachrichtenlisten
        # werden verändert. Vorhandene Nachrichten selbst bleiben unverändert.
        old = {k: self.state[k] for k in (*work_defaults(), *PERSONAL_DEFAULTS)}
        snapshots = []
        for value in old.values():
            if isinstance(value, list):
                snapshots.append((value, value.copy()))
                for row in value:
                    if isinstance(row, dict):
                        snapshots.append((row, row.copy()))
                        messages = row.get("messages")
                        if isinstance(messages, list):
                            snapshots.append((messages, messages.copy()))
        try:
            return method(self, *args, **kwargs)
        except Exception:
            for obj, saved in snapshots:
                if isinstance(obj, list):
                    obj[:] = saved
                else:
                    obj.clear()
                    obj.update(saved)
            for key, value in old.items():
                if self.state.get(key) is not value:
                    self.state[key] = value
            raise

    return write


def require_member(items, item):
    if not any(row is item for row in items):
        raise StateError()
