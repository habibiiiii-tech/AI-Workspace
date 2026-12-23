# Versionshistorie von AI Workspace

Der jüngste Entwicklungsstand steht oben. Die Historie unterscheidet Änderungen im Entwicklungszweig von veröffentlichten Funktionen. Für frühere Versionen werden keine unbestätigten Veröffentlichungstermine angegeben.

## 1.2 – In Entwicklung

### Lokale Finanzvorschau · 1.2.6a und 1.2.6b

- Neuer lokaler Branch `feature/finance-ui-1.2` und zusätzlicher CI-Auslöser. Vorläufiger Name Finance Workspace, kompakte Navigation, zentrale Farbmodi und responsive Ranglisten.
- Marktübersicht mit lokaler Auswahl für Aktien, ETFs und Krypto, Top 5/10 und Beispielnachrichten. Screener, Depot, Watchlist und Research bleiben Leerzustände.
- Alte Arbeitsbereiche ausgeblendet und für Regressionstests erhalten. Sicherungsformat und Versionsnummer unverändert. [Prüfbericht](BERICHT_1.2.6ab.md)

### Im Entwicklungszweig umgesetzt · Etappe 1.2.5

- GitHub Actions für Python 3.12 bis 3.14 vorbereitet. Syntax, Abhängigkeiten, Tests und Zeilenabdeckung werden je Version geprüft, Ruff und Streamlit-Start unter 3.12.
- Sechs Fach- und Bedienfälle ergänzt und Wartezeit für die Importvorschau im Test angepasst. Die bisherigen 76 Testfälle bleiben bestehen.
- coverage 7.13.4 als Entwicklungswerkzeug aufgenommen. Lokale Zeilenabdeckung 99,15 %, Mindestwert 98 %. [Bericht und noch offene GitHub-Prüfungen](BERICHT_1.2.5.md).

### Im Entwicklungszweig umgesetzt · Etappe 1.2.4

- Deutsche Hinweise für Eingabe-, Daten-, Sitzungs- und technische Fehler vereinheitlicht. Technische Diagnosen ohne Ausnahmeinhalt und mit Wiederholungsschutz ergänzt.
- Sitzung vor der Darstellung prüfen, ungültige Auswahlwerte abfangen und veraltete Verweise beim Schreiben ablehnen.
- Mehrstufige Änderungen bei Fehlern zurücknehmen und dieselbe Rücknahme für Wiederherstellung und Zurücksetzen verwenden.
- [Stabilitätstests](tests/test_stability.py) und [Abschlussbericht](BERICHT_1.2.4.md) ergänzt.

### Im Entwicklungszweig umgesetzt · Etappe 1.2.3

- Manueller UTF-8-JSON-Download mit Formatversion, Zeitstempel, Anwendungsversion und Zählwerten in den Einstellungen.
- Vollständige Wiederherstellung mit Vergleich, Abbruch, Warnung und dateigebundenem Bestätigungswort. Gemeinsame Prüfung für Export und Import bis 10 MiB.
- Rundlauf, Fehlerfälle und Sitzungswechsel mit isolierten Daten geprüft. Siehe [Abschlussbericht](BERICHT_1.2.3.md).

### Im Entwicklungszweig umgesetzt · Etappe 1.2.2

- Gemeinsame Bestätigung mit Zielname, Folgen und Abbruch für Projekte, Chats im Assistenten und Verlauf, Wissen und Recherche. Die Anfrage ist an den konkreten Eintrag gebunden.
- Arbeitsdaten und persönliche Einstellungen getrennt. Das Löschen aller Arbeitsdaten erfordert zusätzlich die exakte Eingabe `LÖSCHEN`.
- Pflichtfelder, Längen, eindeutige Projektnamen, Auswahllisten, Status und Projektzuordnungen in der Geschäftslogik geprüft. Bei Fehlern bleiben die Eingaben zur Korrektur verfügbar.
- Archivierte Projekte sind für neue Wissenseinträge ebenso wie für neue Chats ausgeschlossen. Bestehende Verknüpfungen bleiben beim Archivieren erhalten.
- Automatisierte Tests erweitert und [Bedienung](README.md) sowie [Prüfergebnisse](BERICHT_1.2.2.md) dokumentiert.

### Im Entwicklungszweig umgesetzt · Etappe 1.2.1

- [Projektregeln](AGENTS.md) für Zusammenarbeit, Architektur, Daten und Qualität ergänzt.
- [README](README.md) um Installation, Codespaces, Funktionsumfang, Grenzen, Prüfungen und Entwicklungsablauf erweitert.
- Direkte Paketversionen für Python 3.12 festgelegt. Streamlit 1.69.0 bleibt das einzige direkte Laufzeitpaket. pytest 9.2.0 und Ruff 0.17.8 dienen der Entwicklung.
- Versionshistorie angelegt. Anwendung, Design und Versionsanzeige bleiben auf dem Stand 1.1.

### Geplant und noch offen

- Dauerhafte Speicherung und automatische Sicherungen vorbereiten. Die Wahl der Datenbank hängt vom Betriebsort ab.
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
