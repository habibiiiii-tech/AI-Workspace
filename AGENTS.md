# Projektregeln für AI Workspace

Diese Regeln gelten für das gesamte Repository. Lies zu Beginn die [README](README.md), den [Änderungsverlauf](CHANGELOG.md) und die relevanten Abschnitte der [Analyse](ANALYSE.md). Die Analyse beschreibt den Stand 1.1 und enthält Vorschläge für spätere Etappen. Der jeweilige Auftrag bestimmt den Umfang.

## Zusammenarbeit

- Kommuniziere auf Deutsch. Erkläre Fachbegriffe beim ersten Gebrauch und beschreibe für Programmieranfänger, wie sich eine Änderung bei der Bedienung bemerkbar macht.
- Prüfe mit `git status -sb` den Branch und offene Änderungen. Erhalte bestehende Arbeit. Überschreibe keine fremden Änderungen und fasse nur auftragsrelevante Dateien an.
- Entwickle die Finanzoberfläche ab 1.2.6a ausschließlich auf `feature/finance-ui-1.2`. Bewahre `feature/workspace-1.2` und `main`. Die Versionsanzeige in `config/settings.py` bleibt bis zur freigegebenen Versionsumstellung auf 1.1. Etappennummern wie 1.2.1 bezeichnen Arbeitsschritte.
- Erstelle Commits und pushe nur im vereinbarten Umfang. Veröffentliche nichts eigenmächtig auf `main`. Zeige vor einer angeforderten Freigabe den Umfang und die Prüfergebnisse und warte auf die Entscheidung.
- Erhalte bestehende Funktionen und Bedienabläufe. Ändere das Design einschließlich Farben, CSS, Anordnung und Navigation nur auf ausdrücklichen Wunsch. Vermeide nebenbei durchgeführte Umbauten.

## Architektur und Zuständigkeiten

| Ort | Aufgabe und Grenze |
|---|---|
| `app.py` | Streamlit konfigurieren, Sitzung vorbereiten, Seiten zuordnen und gewählte Ansicht aufrufen. Hier keine fachlichen Regeln ergänzen. |
| `views/` | Finanzansichten und Einstellungen sowie die erhaltenen allgemeinen Ansichten. Eingaben erfassen, Aktionen auslösen und Ergebnisse anzeigen. |
| `components/` | Gemeinsame Navigation, Überschriften und Hinweise für leere Bereiche. Vor neuen UI-Bausteinen vorhandene Komponenten prüfen. |
| `config/` | `settings.py` führt die angezeigte Version, `theme.py` das Design. Gemeinsame Einstellungen zentral pflegen. |
| `services/` | `session.py` setzt fehlende Anfangswerte. `workspace.py` verwaltet Fachobjekte und ihre Beziehungen unabhängig von Streamlit. |
| `tests/` | `test_workspace.py` prüft Regeln mit isolierten Daten. `test_app.py` prüft Navigation und Aktionen mit Streamlit AppTest. |

Halte die Architektur modular. Verwende vorhandene Komponenten und Funktionen wieder. Eine Regel wie die Zulässigkeit einer Projektzuordnung gehört in die Geschäftslogik, damit alle Seiten sie gleich anwenden können. Die Ansicht zeigt die Rückmeldung an. Prüfe bei Änderungen an Projekten auch verknüpfte Chats und Wissenseinträge.

## Daten und Zugangsschutz

- Lösche bestehende Nutzerdaten nie ohne ausdrückliche Zustimmung. Verwende für Tests eigene Beispieldaten und getrennte Sitzungen. Setze keine echten Arbeitsbereiche zu Testzwecken zurück.
- Beachte, dass die aktuelle Sitzung beim Neuladen verloren gehen kann. Informiere vor Eingriffen über mögliche Datenverluste. Plane für spätere Datenänderungen Sicherung und geprüfte Wiederherstellung ein.
- Speichere keine Schlüssel, Tokens, Passwörter oder privaten Inhalte im Quellcode, in Beispielen, Testdaten, Protokollen oder Commits. Nutze eine Secret-Verwaltung. Prüfe vor dem Teilen die tatsächlichen Änderungen, auch bei vorhandener `.gitignore`.

## Entwicklung und Qualität

1. Verwende Python 3.12 in einer isolierten Umgebung gemäß README. Installiere nur benötigte Pakete. Prüfe zuerst, ob Standardbibliothek und vorhandene Pakete ausreichen.
2. Trenne Laufzeitpakete in `requirements.txt` von Entwicklungswerkzeugen in `requirements-dev.txt`. Begründe neue Pakete und Versionswechsel und teste die Kombination unter Python 3.12.
3. Halte die Änderung klein. Ergänze bei Verhaltensänderungen einen Test für den gewünschten Ablauf und relevante Grenzfälle.
4. Führe nach Änderungen die relevanten Tests aus. Für eine vollständige Prüfung gelten die vier Befehle der README. Prüfe bei Änderungen an Streamlit oder Paketen zusätzlich den Serverstart. Kontrolliere bei ausdrücklich beauftragten Designänderungen auch die Darstellung im Browser.
5. Prüfe `git diff --check`, `git diff` und `git status -sb`. Lies neu angelegte Dateien separat, da sie vor dem Hinzufügen in der normalen Differenz fehlen.
6. Dokumentiere umgesetzte Änderungen nachvollziehbar im CHANGELOG. Aktualisiere die README bei geänderter Installation, Bedienung oder Architektur. Trenne Planung von Umsetzung und erfinde keine Veröffentlichungsdaten.
7. Nenne im Abschlussbericht Dateien, Gründe, Testergebnisse, offene Risiken und ausgelassene Prüfungen. Weise auf notwendige Entscheidungen hin.

## Langfristige Ziele

- **Dauerhafte Speicherung.** Künftig Datenzugriffe hinter eigenen Funktionen bündeln. Navigation und Auswahl bleiben in der Sitzung. Vor gemeinsamer Speicherung Benutzerzuordnung, Zugriffsrechte, Sicherungen und Wiederherstellung klären.
- **Mehrere KI-Anbieter.** Einen gemeinsamen Dienst zwischen Oberfläche und Anbietern vorsehen. Vor externen Anfragen Datenfreigabe, Schlüsselverwaltung, Kostenlimits und Fehlerfälle klären.
- **Weitere Etappen.** Dokumente mit Quellen, Recherche und wiederverwendbare Arbeitsabläufe schrittweise ergänzen. Neue Module und Pakete erst mit der zugehörigen Aufgabe einführen.

## Finance Workspace

Die persönliche Finanzplattform konzentriert sich auf Finanzen, Aktien, ETFs, Kryptowährungen, Vermögensaufbau, Investmentanalysen und Portfolioverwaltung. KI soll später bei Analysen unterstützen. Beachte [DESIGN.md](DESIGN.md). Die Marktübersicht ist der Einstieg. Erhalte die ausgeblendeten allgemeinen Module, Geschäftsregeln und Sicherungskompatibilität. Nutze für die Vorschau ausschließlich eindeutig gekennzeichnete lokale Fantasiedaten. Keine Anbieter, Handelsfunktionen oder Livekurse ohne gesonderten Auftrag.
