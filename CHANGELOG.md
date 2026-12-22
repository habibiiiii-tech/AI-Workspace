# Versionshistorie von AI Workspace

Der jüngste Entwicklungsstand steht oben. Die Historie unterscheidet Änderungen im Entwicklungszweig von veröffentlichten Funktionen. Für frühere Versionen werden keine unbestätigten Veröffentlichungstermine angegeben.

## 1.2 – In Entwicklung

### Im Entwicklungszweig umgesetzt · Etappe 1.2.1

- [Projektregeln](AGENTS.md) für Zusammenarbeit, Architektur, Daten und Qualität ergänzt.
- [README](README.md) um Installation, Codespaces, Funktionsumfang, Grenzen, Prüfungen und Entwicklungsablauf erweitert.
- Direkte Paketversionen für Python 3.12 festgelegt. Streamlit 1.69.0 bleibt das einzige direkte Laufzeitpaket. pytest 9.2.0 und Ruff 0.17.8 dienen der Entwicklung.
- Versionshistorie angelegt. Anwendung, Design und Versionsanzeige bleiben auf dem Stand 1.1.

### Geplant und noch offen

- Löschaktionen absichern, Archivregeln vereinheitlichen und den Umfang des Zurücksetzens verständlich machen.
- Dauerhafte Speicherung, Sicherung, Wiederherstellung sowie Datenimport und -export vorbereiten. Die Wahl der Datenbank hängt vom Betriebsort ab.
- Benutzerzuordnung und Rechte vor gemeinsamem Betrieb klären. KI-Anbieter, Dokumentensuche und automatische Recherche sind längerfristige Ziele ohne zugesagten Veröffentlichungstermin.

## 1.1 – Modularisierung und Architektur

- Den bisherigen Anwendungscode in neun Ansichten, gemeinsame Komponenten, Konfiguration und Dienste gegliedert. `app.py` bleibt der Einstiegspunkt.
- Sitzungsinitialisierung und Geschäftslogik getrennt. Versionsnummer und Design zentral verwaltet.
- Automatisierte Tests für die Geschäftslogik und die Oberfläche mit Streamlit AppTest sowie Entwicklungsanweisungen ergänzt.

Nachweis im Git-Verlauf über `68a7063` und den Merge `7caf912`. Die [Analyse zu 1.1](ANALYSE.md) wurde anschließend in `9a1815a` dokumentiert.

## 1.0 – Ursprünglicher Prototyp

- Persönlicher Streamlit-Arbeitsbereich mit Oberfläche, Sitzungsverwaltung, Projekten und Gesprächen in einer zentralen `app.py`.
- Im gesicherten Stand sind Korrekturen an Navigation, Chatauswahl, Projektzuordnung und Rückmeldungen nach erneuter Ausführung enthalten.

Nachweis im Git-Verlauf über `5852607` auf `origin/backup/workspace-1.0`.
