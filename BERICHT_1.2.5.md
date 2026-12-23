# Abschlussbericht 1.2.5 – Automatisierte Qualitätskontrolle

Lokaler Entwicklungsstand auf `feature/workspace-1.2`, ausgehend von `e9cd119`. Die Versionsanzeige bleibt 1.1. Keine Anwendungsänderung, kein Commit, Push, Merge, Deployment oder Eingriff in Repository-Einstellungen.

## Ablauf und Sicherheit

[ci.yml](.github/workflows/ci.yml) prüft Pushes auf main und feature/workspace-1.2, Pull Requests gegen main und manuell ausgelöste Läufe. Gleichzeitige Läufe desselben Quellbranches werden zusammengefasst, ältere abgebrochen. Forks verwenden eigene Gruppen, manuelle Läufe eine eigene Lauf-ID. Zeitlich getrennte Ereignisse können weiterhin mehrere Läufe erzeugen.

Ubuntu 24.04 führt die Python-Reihen 3.12, 3.13 und 3.14 getrennt aus. Jeder Job hat 15 Minuten Zeit. Ein Fehlschlag beendet die übrigen Jobs nicht. Nach Installation von requirements-dev.txt folgen Syntax, Paketprüfung, Tests und Abdeckung. coverage startet pytest direkt, dadurch ist je Version nur ein Testlauf nötig. Versionsunabhängige Ruff-Prüfungen und der lokale Streamlit-Test laufen einmal unter 3.12. Der Starttest fragt den Statuspfad bis zu 30-mal und anschließend die Startseite ab. Er beendet den Prozess auch bei Fehlern und ist auf zwei Minuten begrenzt. AppTest prüft zusätzlich die eigentlichen Bedienabläufe. Die Jobübersicht zeigt Ergebnisse und Modulabdeckung.

Nur zwei offizielle Actions werden verwendet. Die vollständigen Commit-IDs wurden über die Git-Tags der jeweiligen Originalrepositorys geprüft.

- [actions/checkout v6.1.0](https://github.com/actions/checkout/commit/d23441a48e516b6c34aea4fa41551a30e30af803) – `d23441a48e516b6c34aea4fa41551a30e30af803`, ohne gespeicherte Anmeldedaten.
- [actions/setup-python v6.3.0](https://github.com/actions/setup-python/commit/ece7cb06caefa5fff74198d8649806c4678c61a1) – `ece7cb06caefa5fff74198d8649806c4678c61a1`, pip-Cache mit beiden Paketlisten als Grundlage. Keine Sitzung, Arbeitsdaten oder virtuelle Umgebung im Cache.

Nur `contents: read`, keine eigenen Secrets, keine Uploads von Testdateien, kein privilegiertes pull_request_target und keine selbst gehosteten Runner. Der Workflow formatiert keine Quelldateien. Tests verwenden künstliche Daten. Die automatische Installation erfordert Zugriff auf Paketquellen. Die Funktionstests nutzen keine externen Dienste.

## Lokale Ergebnisse

Python 3.12.3, 3.13.8 und 3.14.2 waren mit allen festgelegten Paketen kompatibel. Einzige neue Entwicklungsabhängigkeit ist coverage 7.13.4. Sie misst ausführbare Zeilen ohne zusätzliches pytest-Plugin. Die Laufzeitpakete bleiben unverändert.

Unter 3.12 ergaben die bisherigen 76 Tests 908 von 936 Zeilen (97,01 %). Sechs zusätzliche Fälle prüfen Favoriten nach Archivierung und Wiederherstellung, ungültigen Upload samt Abbruch, unmögliches Datensatzdatum, ungültige UUID, unmögliches Sicherungsdatum und einen unvollständigen Export. Die ursprünglichen Prüfungen bleiben erhalten. Die drei Messläufe mit 82 Tests ergaben jeweils 928 von 936 Zeilen (99,15 %).

Bei einem parallelen Zusatzlauf auf demselben Rechner überschritt die Importvorschau auf allen drei Versionen das AppTest-Standardlimit von drei Sekunden. Für diesen Upload sind nun 15 Sekunden erlaubt. Die fachlichen Prüfungen blieben unverändert. Im parallelen Wiederholungslauf bestanden alle 82 Tests in 10,97 s (3.12), 11,00 s (3.13) und 10,59 s (3.14).

**Mindestwert 98 %** über den gesamten Anwendungscode. Bei 936 Zeilen müssen mindestens 918 erreicht werden. Damit bleiben mindestens zehn der 20 zusätzlich erreichten Zeilen gegenüber der Ausgangslage abgesichert. Zehn Zeilen Spielraum gegenüber dem neuen Stand vermeiden eine starre 100-Prozent-Vorgabe. Die Grenze gilt je Python-Version. Es wurden keine Anwendungsbereiche ausgeblendet.

## Zeilenabdeckung pro Modul

Ausgangswert unter 3.12 und neuer Messwert. Die vier leeren Paketdateien in components, config, services und views enthalten keine ausführbaren Zeilen. Tests selbst sind nicht Teil des Anwendungscodes.

| Modul | Vorher | Jetzt | Offene Zeilen |
|---|---:|---:|---|
| app.py | 100 % | 100 % | – |
| components/backup.py | 95,56 % | 97,78 % | 88 |
| components/common.py | 100 % | 100 % | – |
| components/confirmation.py | 100 % | 100 % | – |
| components/feedback.py | 100 % | 100 % | – |
| components/sidebar.py | 100 % | 100 % | – |
| config/settings.py | 100 % | 100 % | – |
| config/theme.py | 100 % | 100 % | – |
| services/backup.py | 94,05 % | 99,40 % | 256 |
| services/errors.py | 93,55 % | 100 % | – |
| services/session.py | 97,56 % | 97,56 % | 67 |
| services/transactions.py | 100 % | 100 % | – |
| services/validation.py | 100 % | 100 % | – |
| services/workspace.py | 99,30 % | 99,30 % | 118 |
| views/assistant.py | 100 % | 100 % | – |
| views/dashboard.py | 96,55 % | 100 % | – |
| views/favorites.py | 86,67 % | 100 % | – |
| views/history.py | 95 % | 95 % | 14 |
| views/knowledge.py | 96,30 % | 96,30 % | 56 |
| views/projects.py | 88,64 % | 97,73 % | 49 |
| views/research.py | 96,43 % | 96,43 % | 56 |
| views/settings.py | 100 % | 100 % | – |
| views/templates.py | 100 % | 100 % | – |

Weitere sinnvolle Tests betreffen Suchfilter ohne Treffer, veraltete Auswahlwerte und die Fehlermeldung bei gesperrtem Export. Zeilenabdeckung misst keine vollständige Abdeckung aller Verzweigungen oder visuelle Qualität.

## Prüfgrenzen und nächste Schritte

Lokal wurden Syntax, pip check, pytest, coverage, beide Ruff-Prüfungen und der Streamlit-Start auf der lokalen Schnittstelle geprüft. actionlint 1.7.9 wurde als separates temporäres Prüfwerkzeug verwendet. Es ist keine Projektabhängigkeit.

**Erst auf GitHub prüfbar** sind die tatsächlichen Ereignisse, das Abbrechen konkurrierender Läufe, Action-Ausführung, Cache-Treffer, Token-Rechte, Jobübersichten und Statusmeldungen. Ein manueller Start setzt die Workflow-Datei auf dem Standardbranch voraus. Siehe [GitHub-Anleitung](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow). Nutzung der Actions-Minuten vor dem Push anhand der Kontoeinstellungen prüfen. Keine kostenpflichtigen Dienste aktiviert.

Nach erfolgreichen echten PR-Läufen die drei stabilen Jobnamen als Pflichtprüfungen für main erwägen. Vorher insbesondere prüfen, ob bei gleichzeitigen Push- und PR-Ereignissen der PR-Lauf bestehen bleibt. Direkte und erzwungene Pushes auf main beschränken, Änderungen an Workflows prüfen lassen und neue Action-Versionen separat verifizieren. Indirekte Paketversionen sind weiterhin nicht vollständig fixiert.

## Dateien

Neu sind der Workflow, `tests/test_quality.py` und dieser Bericht. Geändert wurden `tests/test_backup.py` für die Wartezeit, `requirements-dev.txt` für coverage, `.gitignore` für lokale Messergebnisse sowie README und CHANGELOG.
