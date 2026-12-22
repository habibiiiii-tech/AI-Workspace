# AI Workspace 1.1

Persönlicher Streamlit-Arbeitsbereich für Chats, Projekte, Wissen, Vorlagen und Rechercheaufträge. Die Daten bleiben nur in der aktuellen Sitzung verfügbar. Ein Neuladen kann sie löschen. KI-Antworten und automatische Recherchen sind noch nicht angebunden.

## Lokal starten

Mit Python 3.12 in einer virtuellen Umgebung im Projektordner ausführen.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Der Einstiegspunkt für Streamlit Cloud bleibt `app.py`.

## Aufbau

- `app.py` steckt den Seitenrahmen ab und ordnet jedem Menüpunkt eine Ansicht zu.
- `views/` enthält die neun Seiten. Jede Seite stellt eine Funktion `render(workspace)` bereit.
- `components/` enthält die Navigation, Überschriften und Hinweise für leere Bereiche.
- `config/` bündelt Design und Versionsnummer.
- `services/session.py` initialisiert die Sitzung. `services/workspace.py` verwaltet die Inhalte unabhängig von Streamlit.

Für dauerhafte Speicherung künftig die Lese- und Schreibzugriffe in Workspace an eine Datenbank mit Benutzerzuordnung anbinden. Navigation und Widget-Auswahl bleiben in der Sitzung. Für KI-Antworten kann ein Anbieter nach dem Speichern der Nutzernachricht in den Chatablauf eingebunden werden. Zugangsdaten gehören ausschließlich in die Secret-Verwaltung.

## Änderungen prüfen

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
ruff check .
ruff format --check .
```

Die Tests verwenden isolierte Sitzungen. Sie prüfen die Fachlogik und bedienen die Oberfläche mit Streamlit AppTest.
