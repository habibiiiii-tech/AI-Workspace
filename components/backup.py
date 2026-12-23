"""Manuelle Datensicherung in den Einstellungen."""

import streamlit as st

from components.feedback import attempt
from services.backup import (
    MAX_BYTES,
    export_backup,
    fingerprint,
    read_backup,
    restore_backup,
)

LABELS = {
    "projects": "Projekte",
    "archived": "Davon archiviert",
    "project_favorites": "Davon favorisiert",
    "chats": "Chats",
    "messages": "Nachrichten",
    "knowledge": "Wissenseinträge",
    "research": "Rechercheaufträge",
    "activities": "Aktivitäten",
    "workflows": "Gespeicherte Workflows",
    "favorites": "Separate Favoriten",
    "settings": "Einstellungswerte",
    "total": "Gesamt (ohne Doppelzählung)",
}


def _close_upload():
    st.session_state.backup_generation = (
        st.session_state.get("backup_generation", 0) + 1
    )
    st.rerun()


def _restore(current):
    generation = st.session_state.get("backup_generation", 0)
    upload = st.file_uploader(
        "JSON-Sicherung auswählen (maximal 10 MiB)",
        type=["json"],
        key=f"backup_file_{generation}",
        max_upload_size=MAX_BYTES // (1024**2),
    )
    if upload is None:
        return
    if st.button("Abbrechen", key="cancel_backup"):
        _close_upload()
    raw = upload.getvalue()
    ok, doc = attempt(read_backup, raw)
    if not ok:
        return
    digest = fingerprint(raw)
    st.text(f"Erstellt am {doc['created_at']} · Anwendungsversion {doc['app_version']}")
    st.table(
        [
            {"Bereich": label, "Aktuell": current[key], "Sicherung": doc["counts"][key]}
            for key, label in LABELS.items()
        ]
    )
    st.warning(
        "Die Wiederherstellung ersetzt alle Arbeitsdaten und persönlichen Einstellungen dieser Sitzung. Es wird nichts zusammengeführt. Lade zuerst oben die aktuelle Sicherung herunter."
    )
    token = f"{generation}_{upload.file_id}_{digest}"
    word = st.text_input(
        "Gib zur Bestätigung WIEDERHERSTELLEN ein.", key="restore_word_" + token
    )
    if st.button(
        "Alle Daten und Einstellungen ersetzen", key="restore_" + token, type="primary"
    ):
        ok, _ = attempt(restore_backup, st.session_state, raw, digest, word)
        if not ok:
            return
        st.session_state.refresh_preferences = True
        for key in ("pending_action", "rejected_message", "chat_selector"):
            st.session_state.pop(key, None)
        st.session_state.notice = "Sicherung vollständig wiederhergestellt."
        _close_upload()


def render_backup():
    st.subheader("Sicherung erstellen")
    st.caption(
        "Lade die aktuelle Sitzung manuell herunter. Beim Neuladen können Daten verloren gehen."
    )
    ok, result = attempt(export_backup, st.session_state)
    if not ok:
        st.warning("Die Wiederherstellung bleibt zum Schutz deiner Daten gesperrt.")
    else:
        filename, raw = result
        st.download_button(
            "Aktuelle Sicherung herunterladen",
            raw,
            file_name=filename,
            mime="application/json",
            on_click="ignore",
        )
        st.subheader("Sicherung wiederherstellen")
        _restore(read_backup(raw)["counts"])
    st.subheader("Informationen zur Datensicherheit")
    st.info(
        "Es gibt weiterhin keine dauerhafte Datenbank. JSON-Dateien sind unverschlüsselt und können persönliche Inhalte enthalten. Bewahre sie sicher und außerhalb des Projektordners auf. Verwende nur vertrauenswürdige Sicherungen. Freitext wird vollständig übernommen – trage dort keine Zugangsdaten ein."
    )
