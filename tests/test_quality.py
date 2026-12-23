import json

import pytest

from services.backup import export_backup, read_backup
from services.errors import DataError
from tests.test_app import click, page
from tests.test_backup import full


def test_favorite_survives_archive_and_restore():
    app = page("Meine Projekte")
    next(t for t in app.text_input if t.label == "Projektname").input("Reise")
    click(app, "Projekt erstellen")
    click(app, "☆ Favorit")
    click(app, "Archivieren")
    assert app.session_state.projects[0]["archived"]
    click(app, "Wiederherstellen")
    assert not app.session_state.projects[0]["archived"]
    for title in ("Dashboard", "Gespeicherte Inhalte"):
        app.radio[0].set_value(title).run()
        assert not app.exception
        assert any(
            "Reise" in m.value and ("★" in m.value or "☆" in m.value)
            for m in app.markdown
        )


def test_invalid_upload_keeps_session_and_allows_cancel():
    app = page("Einstellungen")
    app.text_input[0].input("Test").run()
    app.file_uploader[0].set_value(("test.json", b"{", "application/json")).run()
    assert app.error and not app.exception
    assert not any(
        b.label == "Alle Daten und Einstellungen ersetzen" for b in app.button
    )
    click(app, "Abbrechen")
    assert app.session_state.username == "Test" and not app.error


@pytest.mark.parametrize(
    "field,value",
    [
        ("created", "31.02.2026 10:00"),
        ("id", "z" * 36),
        ("created_at", "2026-02-31T12:00:00+00:00"),
    ],
)
def test_invalid_backup_metadata(field, value):
    doc = json.loads(export_backup(full())[1])
    target = doc if field == "created_at" else doc["data"]["projects"][0]
    target[field] = value
    with pytest.raises(DataError):
        read_backup(json.dumps(doc).encode())


def test_incomplete_project_prevents_misleading_export():
    state = full()
    del state["projects"][0]["id"]
    with pytest.raises(DataError):
        export_backup(state)
    assert len(state["projects"]) == 2
