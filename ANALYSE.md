# AI Workspace 1.1 – Projektanalyse und Verbesserungsplan

Stand der Prüfung am 22. Dezember 2026 · Git-Commit `7caf91280d390a55f3290a0d088a2ebaf6400ce0`

**Der Streamlit-Prototyp funktioniert im geprüften Umfang.** Alle fünf Tests bestanden unter beiden Python-Versionen. Die größte Einschränkung für die tägliche Arbeit ist der mögliche Verlust sämtlicher Inhalte beim Ende einer Sitzung. Vor der Nutzung mit wichtigen Daten haben dauerhafte Speicherung, Wiederherstellung und Schutz vor versehentlichem Löschen Vorrang.

Dieser Bericht dokumentiert die bereits ausgeführten Prüfungen. Die Empfehlungen sind offen. Die vorgeschlagenen Versionen sind Planungshilfen. Es wurden keine Programmänderungen umgesetzt.

## Prüfergebnisse

### Versionsstand und Projektaufbau

[config/settings.py](config/settings.py) definiert `VERSION = "1.1"`. README, Seitenleiste, Fußzeile und Einstellungen stimmen überein. Letzter Commit war der Merge von `refactor/workspace-1.1` über Pull Request #1. Vor dem Bericht war der Arbeitsbereich sauber. Lokale Git-Tags fehlten.

Der geprüfte Stand umfasst 27 von Git verwaltete Dateien, darunter 23 Python-Dateien. Der folgende Baum enthält alle Projektdateien vor Erstellung dieses Berichts.

```text
AI-Workspace/
├── app.py                     Seitenrahmen, Navigation und Aufruf der Ansichten
├── README.md                  Installation, Funktionsumfang und Tests
├── requirements.txt           Streamlit
├── requirements-dev.txt       Laufzeitpakete, pytest und Ruff
├── .gitignore                 Caches, lokale Umgebung und Zugangsdaten ausschließen
├── components/
│   ├── __init__.py
│   ├── common.py              Überschriften und Hinweise bei leeren Listen
│   └── sidebar.py             Navigation, neuer Chat und letzte Projekte
├── config/
│   ├── __init__.py
│   ├── settings.py            Versionsnummer
│   └── theme.py               Helles und dunkles Design, CSS
├── services/
│   ├── __init__.py
│   ├── session.py             Anfangswerte für jede Sitzung
│   └── workspace.py           Projekte, Chats, Wissen, Recherche und Aktivitäten
├── views/
│   ├── __init__.py
│   ├── assistant.py           Chats und Nachrichteneingabe
│   ├── dashboard.py           Kennzahlen, Schnellzugriff und Aktivitäten
│   ├── favorites.py           Favorisierte Projekte und gespeichertes Wissen
│   ├── history.py             Gespräche suchen, öffnen und löschen
│   ├── knowledge.py           Wissen erfassen, zuordnen und durchsuchen
│   ├── projects.py            Projekte, Favoriten und Archiv
│   ├── research.py            Aufträge erstellen und Status verwalten
│   ├── settings.py            Benutzername, Design und Sitzungsverwaltung
│   └── templates.py           Fünf vordefinierte Gesprächsvorlagen
└── tests/
    ├── __init__.py
    ├── test_app.py            Automatisierte Bedienung mit Streamlit AppTest
    └── test_workspace.py      Tests der Geschäftslogik
```

Die fünf `__init__.py` kennzeichnen Python-Pakete. [app.py](app.py) initialisiert die Sitzung, übergibt sie an [Workspace](services/workspace.py) und ruft die gewählte Seite über `render(workspace)` auf. Die Fachlogik lässt sich getrennt von Streamlit testen. Diese Aufteilung ist tragfähig. Ein vollständiger Neubau wäre unnötig.

### Python, Abhängigkeiten und Codeprüfung

| Prüfung | Ergebnis |
|---|---|
| Syntax | Alle 23 Python-Dateien unter Python 3.14.2 erfolgreich kompiliert |
| Standardumgebung | Python 3.14.2 und Streamlit 1.69.0. pytest separat installiert, im Standardinterpreter zunächst nicht importierbar. Ruff fehlte dort. |
| Isolierte Umgebung unter `/tmp` | Python 3.12.3 entsprechend der README-Empfehlung, Streamlit 1.69.0, pytest 9.2.0 und Ruff 0.17.8 |
| Paketkonsistenz | `pip check` meldete in beiden Umgebungen `No broken requirements found.` |
| Statische Prüfung | `ruff check .` meldete `All checks passed!` |
| Formatierung | `ruff format --check .` meldete `24 files already formatted`. Diese Zählung bezeichnet den Prüfumfang von Ruff. 23 Dateien waren Python-Dateien. |
| Importe und Laufzeit | Keine Importfehler oder unbehandelten Ausnahmen in den erfolgreich ausgeführten Anwendungsabläufen |

Das Projekt deklariert Streamlit als einzige direkte Laufzeitabhängigkeit. Die Entwicklungsdatei bindet diese Liste ein und ergänzt pytest und Ruff. Alle Versionsangaben fehlen in den Paketlisten. Die separate Testumgebung ermöglichte die vollständige Prüfung ohne Änderung der Projektkonfiguration.

### Automatisierte Tests

| Python | Bestanden | Fehlgeschlagen | Übersprungen | Dauer |
|---|---:|---:|---:|---:|
| 3.12.3 | 5/5 | 0 | 0 | 1,19 s |
| 3.14.2 | 5/5 | 0 | 0 | 3,56 s |

Unter Python 3.14 wurde das separat installierte pytest für den Testlauf über den Python-Suchpfad eingebunden. Die Laufzeiten einzelner Durchläufe erlauben keinen belastbaren Geschwindigkeitsvergleich.

| Test | Geprüftes Verhalten |
|---|---|
| `test_sessions_are_independent` | Getrennte Daten zweier Sitzungen und Erhalt der Daten bei erneuter Initialisierung |
| `test_project_lifecycle` | Projekt erstellen, favorisieren, archivieren und mit Favoritenmarkierung wiederherstellen |
| `test_chat_title_and_selection` | Automatischer Titel aus den ersten 50 Zeichen und Auswahl beim Löschen eines anderen oder des aktiven Chats |
| `test_workspace_flow` | Dashboard-Navigation, Projekt erstellen, Chat zuordnen, Nachricht senden, Chat wechseln, aus Verlauf öffnen und löschen, Vorlage starten, Wissen speichern, Favoritenseite öffnen, Projekt löschen, Verknüpfungen lösen, Wissen erhalten und Sitzung zurücksetzen |
| `test_research` | Auftrag anlegen, Status auf „Abgeschlossen“ setzen und Auftrag löschen |

Alle neun Ansichten wurden mit AppTest aufgerufen. Zusätzliche Bedienversuche bestätigten die Unterschiede bei Archivierung und Zurücksetzen aus Abschnitt 1. Die fünf bestandenen Tests entsprechen einer Erfolgsquote von 100 %. Der Anteil des tatsächlich ausgeführten Programmcodes wurde nicht gemessen.

### Streamlit-Start und Grenzen der Prüfung

Der erste Serverstart scheiterte am Socket-Verbot der Sandbox. Nach Freigabe startete Streamlit lokal auf `127.0.0.1:18561`. Die Startseite `/` antwortete mit HTTP 200, der Statuspfad `/_stcore/health` mit HTTP 200 und `ok`. Der Server wurde anschließend beendet. Die HTTP-Prüfung belegt die Erreichbarkeit, AppTest ergänzt die Prüfung der Bedienabläufe.

Chatverwaltung, lokale Nachrichten, Projektzuordnung und Vorlagen funktionieren. Eine Vorlage erzeugt einen Chat mit einer vorbereiteten Nutzernachricht. Es gibt noch keine KI-Antworten, externe Recherche oder angebundene Datenbank. Die Anzeige eines abgeschlossenen Rechercheauftrags entspricht einer manuellen Statusänderung.

Offen bleiben eine visuelle Browserprüfung auf unterschiedlichen Geräten, Lasttests, eine vollständige Sicherheitsprüfung, eine Prüfung auf bekannte Paketlücken und die Messung der Codeabdeckung. Erfolgreiche Tests schließen Fehler in anderen Abläufen nicht aus.

Für eine Wiederholung in einer eingerichteten Entwicklungsumgebung nennt das Projekt folgende Werkzeuge. Der letzte Befehl startet einen lokalen Server.

```sh
python -m pip check
python -m pytest -q
ruff check .
ruff format --check .
python -m streamlit run app.py --server.address=127.0.0.1
```

## Prioritäten lesen

| Stufe | Bedeutung |
|---|---|
| **P1 – Kritisch** | Vor der jeweils genannten Nutzung absichern, besonders bei Datenverlust oder unberechtigtem Zugriff |
| **P2 – Hoch** | In einer der nächsten Versionen oder vor Einführung der betroffenen Funktion einplanen |
| **P3 – Mittel** | Mittelfristig bei wachsendem Umfang oder regelmäßigem Bedarf umsetzen |
| **P4 – Niedrig** | Komfort oder langfristige Option, sobald sich der Nutzen zeigt |

Die folgenden acht Bereiche unterscheiden beobachtetes Verhalten, mögliche Risiken und Funktionswünsche. Eine hohe Priorität für eine zukünftige Funktion bedeutet keinen aktuellen Programmabsturz.

## 1. Kritische Fehler und Risiken für Arbeitsdaten

Es gab keinen reproduzierbaren kritischen Absturz. Die höchste Dringlichkeit ergibt sich aus dem Umgang mit gespeicherten Inhalten.

| Priorität | Befund | Auswirkung und Empfehlung |
|---|---|---|
| P1 | 1.1 Flüchtige Speicherung | [session.py](services/session.py) und [workspace.py](services/workspace.py) halten Projekte, Chats, Nachrichten, Wissen, Aufträge, Favoriten, Aktivitäten und Einstellungen nur in der Sitzung. Neuladen, Verbindungsabbruch mit neuer Sitzung oder Neustart können Inhalte kosten. Arbeitsdaten und persönliche Einstellungen dauerhaft speichern. Navigation und aktuelle Auswahl können in der Sitzung bleiben. |
| P1 | 1.2 Sofortiges Löschen | Ein Klick löscht Projekte, Chats, Wissen, Aufträge oder alle Arbeitsinhalte. Vorher Objektname und Folgen anzeigen, Abbrechen ermöglichen und später Papierkorb oder Rückgängig-Funktion ergänzen. Beim Projektlöschen bleiben Chats und Wissen ohne Zuordnung erhalten. |
| P1 | 1.3 Keine Sicherung | Für wichtige Daten manuelle und regelmäßige automatische Sicherungen, vollständigen Export und Import vorsehen. Eine Sicherung probeweise in einer getrennten Umgebung wiederherstellen und Inhalte vergleichen. |
| P2 | 1.4 Umfang des Zurücksetzens unklar | Im Zusatztest verschwanden Projekte, während „Testname“ und „Dunkel“ erhalten blieben. Auch Modell, Suche und Workflows stehen nicht in der Löschliste von `reset()`. Zwei bestätigungspflichtige Optionen anbieten und erläutern, was „Arbeitsdaten löschen“ und „Gesamten Workspace zurücksetzen“ jeweils entfernen. |
| P2 | 1.5 Archiv uneinheitlich | Das Testprojekt „Archivtest“ war für neue Chats ausgeblendet und für neue Wissenseinträge auswählbar. Dashboard und Seitenleiste filtern aktive Projekte, Favoriten können archivierte Projekte weiter anzeigen. Bestehende Inhalte lesbar halten, neue Zuordnungen zentral verhindern und archivierte Favoriten kennzeichnen oder ausblenden. |

**Datenbankwahl.** SQLite ist für eine lokale Einzelplatzanwendung mit dauerhaftem Dateispeicher ein einfacher Einstieg. PostgreSQL eignet sich für einen gemeinsam genutzten Server. Supabase ist eine mögliche verwaltete PostgreSQL-Lösung mit Benutzerverwaltung. Entscheidend sind Betriebsort, dauerhafter Speicher, Sicherungen und Benutzerzahl.

## 2. Sicherheitsprobleme und Vorsorge

Im gelesenen Code fielen keine fest eingebetteten API-Schlüssel auf. Die [.gitignore](.gitignore) schließt unter anderem `.env`, `.env.*` und `.streamlit/secrets.toml` aus. Die folgenden Punkte sind abgesicherte Beobachtungen zum Aufbau oder vorbeugende Empfehlungen, keine Nachweise erfolgreicher Angriffe.

| Priorität | Thema | Erklärung und Maßnahme |
|---|---|---|
| P1 vor öffentlicher Nutzung privater Daten | 2.1 Anmeldung | Der frei einstellbare Benutzername weist keine Identität nach. Anmeldung, Abmeldung, persönliche Bereiche, Sitzungsablauf und optional einen zweiten Anmeldefaktor vorsehen. Bei rein lokaler Nutzung ist die Dringlichkeit geringer. |
| P1 vor gemeinsamer Datenbank | 2.2 Zugriffsrechte | Der Test getrennter Sitzungen deckt keine Datenbankrechte ab. Jedem Inhalt einen Eigentümer zuordnen und bei jedem Lesen, Ändern und Löschen die Berechtigung prüfen. Mit zwei Konten testen, dass kein fremder Zugriff möglich ist. |
| P2 vor KI-Anbindung | 2.3 API-Schlüssel | Schlüssel ermöglichen kostenpflichtige Anfragen. In einer Secret-Verwaltung hinterlegen, aus Code, Git, Protokollen und Fehlermeldungen fernhalten und beim Anbieter Limits setzen. |
| P3 | 2.4 HTML-Ausgabe | [common.py](components/common.py), [sidebar.py](components/sidebar.py) und [theme.py](config/theme.py) erlauben HTML. Derzeit wurde kein ausnutzbarer Fehler festgestellt. Freigabe auf benötigte Gestaltung beschränken, fremde Texte getrennt darstellen oder HTML-Sonderzeichen sicher kodieren. |
| P2 vor öffentlichem Betrieb | 2.5 Eingabegrößen | Große Texte belegen Speicher und können KI-Kosten erhöhen. Konfigurierbare Grenzen in Oberfläche und Fachlogik prüfen und verständlich melden. Beispielwerte in Zeichen sind 150 für Projektnamen und bearbeitbare Chattitel, 5.000 für Beschreibungen, 500 für Recherchethemen und 100.000 für Wissen. Nachrichten zusätzlich am Modelllimit ausrichten. |
| P2 vor bezahlten Anfragen | 2.6 Ausgabenschutz | Monatsbudget, Warnschwellen, Verbrauch pro Modell, Antwortlänge und Zahl automatischer Anfragen begrenzen oder anzeigen. Beim Erreichen des Limits weitere kostenpflichtige Aufträge stoppen. |
| P2 vor externer Übertragung | 2.7 Datenschutz | Anbieter und übermittelte Inhalte sichtbar machen. Projektwissen gezielt freigeben, lokale Modelle ermöglichen, Löschwege anbieten und persönliche Inhalte aus technischen Protokollen heraushalten. |
| P3 | 2.8 Paketsicherheit | `pip check` prüft Abhängigkeitskonflikte. Zusätzlich bekannte Sicherheitsmeldungen automatisiert überwachen, etwa mit GitHub Dependabot, und Updates vor Übernahme testen. |

## 3. Architektur und Projektstruktur

| Priorität | Thema | Erklärung und Maßnahme |
|---|---|---|
| P2 | 3.1 Umfang der Klasse Workspace | Bei Wachstum Chats, Projekte, Wissen, Recherche und Aktivitäten in eigene Dienste aufteilen. `Workspace` kann der gemeinsame Einstieg bleiben, damit Ansichten übersichtlich bleiben. |
| P2 | 3.2 Datenmodelle | Wörterbücher wie `project["name"]` sind flexibel, aber anfällig für Schreibfehler und fehlende Werte. Für Benutzer, Projekte, Chats, Nachrichten, Wissen und Aufträge definieren, welche Felder und Datentypen erforderlich sind. |
| P2 | 3.3 Datenzugriff | Speichern und Laden hinter eigenen Funktionen bündeln. Der Weg „Oberfläche → Fachlogik → Datenzugriff → Datenbank“ erlaubt einen Wechsel der Speicherung mit wenigen Anpassungen an den Seiten. |
| P2 | 3.4 Gemeinsame Regeln | Projektfilter, erlaubte Namen, Sichtbarkeit und Suchregeln werden teilweise in Ansichten entschieden. Zentral prüfen, damit jede Seite etwa archivierte Projekte gleich behandelt. |
| P3 | 3.5 Vorlagen | Aktienanalyse, Unternehmensanalyse, Dokumentenprüfung, Lernassistent und Marktrecherche stehen in [templates.py](views/templates.py). In Konfiguration oder Datenbank auslagern, damit Änderungen über die Oberfläche möglich werden. |
| P3 | 3.6 Konfiguration | Kategorien für Projekte und Wissen, Recherchearten, Statuswerte, Standardname, Anbieter und Designfarben nach Aufgaben in `config/` bündeln. |
| P2 | 3.7 Fehlerbehandlung | Bei fehlender Verbindung, Datenbankausfall, ungültigem Schlüssel, Anbieterausfall oder Zeitüberschreitung verständlich erklären, ob gespeichert wurde und wie man fortfährt. Technische Details kontrolliert protokollieren. |

## 4. Performance und Skalierbarkeit

Die kleinen Testfälle liefen unauffällig. Die folgenden Punkte sind mögliche Engpässe bei größeren Datenmengen. Zuerst messen, dann die aufwendigsten Vorgänge verbessern.

| Priorität | Thema | Erklärung und Maßnahme |
|---|---|---|
| P2 | 4.1 Lange Chats | Der Assistent stellt alle Nachrichten dar. Zuerst die jüngsten anzeigen und ältere bei Bedarf nachladen. |
| P3 | 4.2 Projektlisten | Projekte seitenweise anzeigen, damit große Bestände die Oberfläche weniger belasten. |
| P3 | 4.3 Suche | Derzeit werden Einträge einzeln durchsucht. Datenbankindizes helfen, passende Datensätze schneller zu finden. |
| P3 | 4.4 Aktivitäten | Das Dashboard zeigt acht Einträge, die Sitzung sammelt weiter. Aufbewahrungsregeln und ein durchsuchbares Archiv vorsehen. |
| P2 | 4.5 Speicherverbrauch | Nur benötigte Inhalte pro Sitzung laden. Große Datenmengen in der Datenbank oder einem Dateispeicher halten. |
| P3 | 4.6 Neuausführungen | Viele Streamlit-Aktionen führen das Skript erneut aus. Teure Arbeit messen und nur ausführen, wenn sich die relevanten Eingaben ändern. |
| P3 | 4.7 Zwischenspeicher | Oft benötigte Ergebnisse wiederverwenden, bei Änderungen erneuern und private Daten strikt nach Berechtigung trennen. |
| P2 | 4.8 Lange Aufgaben | KI-Aufträge und Recherche im Hintergrund bearbeiten. Fortschritt, Ergebnis und Abbruch sichtbar machen. |
| P3 | 4.9 Lasttests | Beispielszenarien mit 100 Projekten, 1.000 Chats, 10.000 Nachrichten, 1.000 Wissenseinträgen und mehreren Benutzern aufbauen. Ladezeiten, Suche, Speicher, Serverlast und Sitzungstrennung messen. |
| P3 | 4.10 Gesprächsverlauf | [history.py](views/history.py) durchläuft alle Chats. Vor dem Anzeigen filtern und Treffer schrittweise laden. |

## 5. Benutzerfreundlichkeit und Design

Die Auswirkungen auf Lesbarkeit und kleine Bildschirme müssen im Browser geprüft werden. Die folgenden Erweiterungen sind Vorschläge für den täglichen Gebrauch.

| Bereich | Priorität | Vorschläge und Nutzen |
|---|---|---|
| Navigation | P2 | Letzte Chats in der Seitenleiste zum Fortsetzen anbieten. Eine globale Suche über Projekte, Gespräche, Wissen und Recherche einführen. |
| Navigation | P3 | Projekte auf Dashboard und Seitenleiste anklickbar machen. Schnellzugriffe auf Wissen, Vorlagen und neue Inhalte ergänzen. |
| Navigation | P4 | Gespeicherten Namen zur Begrüßung verwenden, Symbole vereinheitlichen und deutsche und englische Beschriftungen sprachlich abstimmen. |
| Projekte | P2 | Name, Beschreibung und Kategorie nachträglich bearbeiten. Eine Detailseite mit zugehörigen Chats, Dokumenten und Wissen anbieten. Bei Umbenennung auch gespeicherte Projektbezeichnungen im Wissen aktuell halten. |
| Projekte | P3 | Eigene Kategorien erlauben und nach Name, Datum oder letzter Aktivität sortieren. |
| Projekte | P4 | Farben und Symbole zur Unterscheidung sowie Statistiken zu Chats, Dokumenten und Aufgaben ergänzen. |
| Chats | P2 | Automatische Titel ändern, Gespräche in andere Projekte verschieben und Nachrichteninhalte durchsuchen. Aktuell prüft die Verlaufssuche nur Titel. |
| Chats | P3 | Gespräche favorisieren und archivieren, Nachrichten kopieren und bearbeiten sowie Zeitangaben je Nachricht anzeigen. |
| Geräte | P2 | Smartphone-Ansicht im Browser prüfen. Besonders Spalten, Formulare und Schaltflächen bei wenig Platz gut erreichbar halten. |
| Geräte | P3 | Tablet-Ansicht, Hell- und Dunkelmodus, Kontraste, Tastaturbedienung und sichtbaren Fokus prüfen. Einheitliche Schaltflächen, Ladeanzeigen und kurze Hilfetexte erleichtern die Bedienung. |

## 6. Codequalität und Wartbarkeit

| Priorität | Thema | Erklärung und Maßnahme |
|---|---|---|
| P2 | 6.1 Paketversionen | Als getesteten Ausgangspunkt `streamlit==1.69.0`, `pytest==9.2.0` und `ruff==0.17.8` festlegen. Die Entwicklungsdatei sollte weiterhin `-r requirements.txt` einbinden. Eine Lockdatei hält zusätzlich die Versionen indirekter Abhängigkeiten fest. Updates bewusst prüfen und einspielen. |
| P3 | 6.2 Typangaben | Beispielsweise erklärt `def create_project(self, name: str, description: str, category: str) -> None`, dass drei Texte erwartet werden und die Funktion keinen Ergebniswert liefert. Entwicklungswerkzeuge erkennen damit manche Fehler früher. |
| P3 | 6.3 Sitzungsvariablen | `workflows` wird trotz fester Vorlagen initialisiert. `favorites` ist neben Projektmarkierungen vorhanden. `model` und `chat_model` sind getrennt. `search` wirkt nicht auf die lokalen Suchfelder. `username` ist kaum sichtbar. Das Chatfeld `favorite` hat keine Bedienfunktion. Felder verbinden, vervollständigen oder ungenutzte Werte entfernen. |
| P3 | 6.4 Wiederholungen | Textsuche, Projektfilter, Projektkarten, Löschdialoge und Formulare als gemeinsame Funktionen oder Komponenten pflegen. So genügt eine Änderung pro Regel. |
| P3 | 6.5 Zeitstempel | [workspace.py](services/workspace.py) speichert Texte im Format `TT.MM.JJJJ HH:MM`. Echte Zeitwerte mit Zeitzone erleichtern Sortierung und internationale Nutzung. Erst für die Anzeige formatieren. |
| P2 | 6.6 Eingaben und Protokolle | Eingaben zentral prüfen, Leerzeichen und doppelte Namen konsistent behandeln. Fehler nachvollziehbar und ohne sensible Inhalte protokollieren. |
| P3 | Dokumentation und Umgebung | Wichtige Funktionen erklären, Statuswerte zentral definieren, Python-Version für Entwicklung und Betrieb abstimmen sowie Installation, virtuelle Umgebung und Testbefehle dokumentieren. |
| P3 | Versionierung und CSS | Änderungen in `CHANGELOG.md` festhalten, geprüfte Stände per Git-Tag markieren und Abhängigkeit von internen Streamlit-Selektoren wie `data-testid` reduzieren. Nach Updates Darstellung kontrollieren. |
| P4 | CSS aufräumen | Ungenutzte Regeln wie `.workspace-label` und `.workspace-number` vor Entfernung auf Verwendung prüfen. |

### 6.7 Zusätzliche automatisierte Tests

| Priorität | Testfälle |
|---|---|
| P1 bei Einführung | Sicherung vollständig wiederherstellen, Benutzerrechte über Kontogrenzen prüfen und unberechtigtes Lesen, Schreiben und Löschen ausschließen. |
| P2 | Leere Eingaben und doppelte Namen einschließlich Leerzeichen und Großschreibung, Löschen und Wiederherstellen, Archivfilter, vollständiger Reset, beschädigte gespeicherte Daten und später fehlgeschlagene KI-Anfragen prüfen. |
| P3 | Sonderzeichen, sehr lange Eingaben, Suche, Designwechsel und große Datenbestände testen. Codeabdeckung messen, um ungetestete Programmteile zu finden. |

## 7. Fehlende Funktionen

Diese Liste beschreibt mögliche Erweiterungen. Die Priorität gilt jeweils für die genannten Funktionen innerhalb des Bereichs.

### 7.1 KI-Assistent

- **P2** – Zunächst einen Anbieter wie OpenAI vollständig integrieren. Modell je Gespräch wählen, echte Antworten erzeugen, vorherige Nachrichten berücksichtigen und das Verhalten über eigene Systemanweisungen steuern.
- **P2** – Antworten während der Erstellung anzeigen (Streaming), Generierung abbrechen, Fehler verständlich melden und Kosten sowie Verbrauch ausweisen.
- **P3** – Gemini, Claude und lokale Modelle ergänzen. Eine alternative Antwort erneut erzeugen lassen.
- **P4** – Ergebnisse mehrerer Modelle nebeneinander vergleichen.

### 7.2 Wissen und Dokumente

- **P2** – Einträge bearbeiten, Dokumente hochladen, PDFs auslesen, Herkunft der Inhalte anzeigen und Fragen zu eigenen Dokumenten ermöglichen. Dokumente gezielt einem Projekt zuordnen.
- **P2** – KI-gestützte Wissenssuche mit Quellen aufbauen. Das Verfahren RAG („Retrieval-Augmented Generation“) sucht zuerst passende, freigegebene Textstellen. Die KI erhält die Frage zusammen mit diesen Ausschnitten. Die Antwort verweist auf die verwendeten Dokumentstellen, damit Nutzer sie prüfen können.
- **P3** – Word-Dokumente, Excel- und CSV-Tabellen, Bilder und Screenshots verarbeiten. Schlagwörter, Dokumentenversionen und automatische Zusammenfassungen ergänzen.

### 7.3 Recherche und Analyse

- **P2** – Internetrecherche tatsächlich ausführen, Quellen speichern und verlinken, Ergebnisse sichern und automatisch zusammenfassen. Dadurch erhält ein Auftrag einen nachvollziehbaren Inhalt über den Status hinaus.
- **P3** – Quellen vergleichen, Unternehmens- und Marktanalysen sowie eigene Berichte erstellen, PDF-Export anbieten und bei wiederkehrenden Aufträgen über neue Ergebnisse informieren.

### 7.4 Vorlagen und Workflows

- **P2** – Eigene Vorlagen erstellen und bestehende bearbeiten.
- **P3** – Vorlagen duplizieren und löschen, Platzhalter für wechselnde Werte ergänzen, mehrere Schritte verbinden, zeitgesteuert ausführen und Ergebnisse oder Fehler im Verlauf protokollieren.
- **P4** – Häufig verwendete Vorlagen favorisieren.

Ein denkbarer Ablauf beginnt mit dem Unternehmensnamen. Die Anwendung recherchiert öffentliche Informationen, beschreibt das Geschäftsmodell, stellt Kennzahlen zusammen, untersucht Chancen und Risiken und speichert einen Bericht mit Quellen im Projekt.

### 7.5 Datenverwaltung und Export

- **P1** – Dauerhaft speichern, vollständig sichern und die Wiederherstellung testen.
- **P2** – Papierkorb, vollständigen JSON-Export und -Import sowie Export einzelner Projekte bereitstellen. JSON ist ein strukturiertes Textformat für den Austausch von Daten.
- **P3** – Gespräche als Markdown oder PDF und einzelne Wissenseinträge exportieren.
- **P4** – Belegten Speicher anzeigen.

### 7.6 Dashboard

- **P2** – Zuletzt geöffnete Chats und zuletzt bearbeitete Projekte nach tatsächlicher Aktivität anzeigen. Mit der KI-Anbindung Verbrauch und Kosten ergänzen.
- **P3** – Offene Rechercheaufträge, persönliche Favoriten über Projekte hinaus, schnelle Notizen, Aufgabenliste, Erinnerungen und Termine anbieten.
- **P4** – Tagesübersicht, Speicherverbrauch und individuell anpassbare Bereiche ergänzen.

## 8. Vorbereitung auf zukünftige Erweiterungen

| Priorität | Thema | Nutzen und Vorgehen |
|---|---|---|
| P2 | 8.1 Gemeinsame KI-Schnittstelle | Die Oberfläche ruft einen KI-Dienst auf. Dieser übersetzt Anfragen für OpenAI, Gemini, Claude oder ein lokales Modell. Neue Anbieter lassen sich so unabhängig von den Seiten ergänzen. |
| P2 ab Datenbankeinführung | 8.2 Datenbankmigrationen | Eine Migration ändert die gespeicherte Struktur kontrolliert. Neue Felder wie Eigentümer, Farbe, Symbol, Priorität, Änderungsdatum oder Projekteinstellungen schrittweise hinzufügen und prüfen, dass alte Inhalte erhalten bleiben. |
| P2 | 8.3 GitHub Actions | Bei relevanten Änderungen automatisch Python einrichten, Pakete installieren, Syntax, Ruff, Formatierung und Tests prüfen und das Ergebnis vor der Veröffentlichung anzeigen. |
| P2 | 8.4 Betrieb | Entwicklung und produktive Daten trennen. Dateien unabhängig von der Oberfläche speichern. Hintergrundaufträge auch bei geschlossenem Browser fortführen und Ergebnisse später abrufbar machen. |
| P3 | Veröffentlichungen | Versionsschema für Korrekturen und Funktionen festlegen. Docker für einheitliche Serverumgebungen prüfen, Bereitstellung automatisieren und Ausfälle sowie Leistung überwachen. |
| P3 | Schnittstellen und Rollen | Eine eigene Programmierschnittstelle für mobile Apps und externe Anwendungen erwägen. Verwaltungsrollen von normalen Benutzerrechten trennen und Architekturentscheidungen dokumentieren. |
| P4 | Sprachen und Erweiterungen | Texte für weitere Sprachen vorbereiten. Ein Plugin-System erst bei konkretem Bedarf an unabhängig ergänzbaren Funktionen planen. |

### 8.5 Mögliches langfristiges Zielbild (P3)

Die bestehende Struktur kann schrittweise wachsen. Die folgende Auswahl zeigt mögliche Zuständigkeiten. Leere Ordner vorab anzulegen bringt keinen Vorteil.

```text
AI-Workspace/
├── app.py, README.md, CHANGELOG.md, pyproject.toml, .gitignore
├── requirements.txt, requirements-dev.txt
├── config/        settings.py, theme.py, constants.py, providers.py
├── components/    common.py, sidebar.py, dialogs.py, forms.py, cards.py
├── models/        user.py, project.py, chat.py, message.py, knowledge.py, research.py
├── database/      connection.py, repositories/, migrations/
├── services/      workspace.py, session.py, chat_service.py, project_service.py,
│                  knowledge_service.py, research_service.py, activity_service.py,
│                  search_service.py, backup_service.py, export_service.py, ai_service.py
├── providers/     base.py, openai_provider.py, gemini_provider.py,
│                  claude_provider.py, local_provider.py
├── views/         die neun bestehenden Ansichten
├── utils/         validators.py, formatting.py, dates.py, logging_config.py
├── tests/         unit/, integration/, ui/
├── docs/          installation.md, architecture.md, development.md
└── .github/       workflows/tests.yml
```

Die drei Testgruppen prüfen einzelne Funktionen, das Zusammenwirken mehrerer Teile und die Bedienoberfläche. Unter `database/repositories/` lägen die Funktionen zum Laden und Speichern, unter `database/migrations/` die Änderungen der Datenstruktur.

## Die 20 wichtigsten Maßnahmen

Rang und Aufwand sind grobe Planungshilfen. Abhängigkeiten haben Vorrang. Beispielsweise sollten Zugriffsrechte bereits beim Datenbankentwurf berücksichtigt werden, Schlüsselverwaltung und Kostenlimits vor der ersten kostenpflichtigen Nutzung.

| Rang | Maßnahme | Priorität | Aufwand |
|---:|---|---|---|
| 1 | Dauerhafte Datenspeicherung | P1 | Hoch |
| 2 | Löschbestätigungen | P1 | Gering |
| 3 | Sicherung und Wiederherstellung | P1 | Mittel |
| 4 | Benutzeranmeldung bei Online-Nutzung privater Daten | P1 | Hoch |
| 5 | Sichere Zuordnung in gemeinsamer Datenbank | P1 | Hoch |
| 6 | Archivregeln vereinheitlichen | P2 | Gering |
| 7 | Zurücksetzen klar unterscheiden | P2 | Gering |
| 8 | Abhängigkeiten versionieren | P2 | Gering |
| 9 | Tests erweitern | P2 | Mittel |
| 10 | Fehlerbehandlung vereinheitlichen | P2 | Mittel |
| 11 | Datenmodelle einführen | P2 | Mittel |
| 12 | Datenbankzugriffe trennen | P2 | Mittel |
| 13 | Projekte bearbeiten | P2 | Mittel |
| 14 | Chats umbenennen und verschieben | P2 | Gering |
| 15 | Ersten KI-Dienst anbinden | P2 | Hoch |
| 16 | API-Schlüssel schützen | P2 | Mittel |
| 17 | KI-Kosten kontrollieren | P2 | Mittel |
| 18 | Dokumente hochladen | P2 | Hoch |
| 19 | Globale Suche | P2 | Mittel |
| 20 | Automatisierte GitHub-Prüfungen | P2 | Mittel |

## Empfohlener Versionsplan

| Version | Ziel und überprüfbares Ergebnis | Aufwand |
|---|---|---|
| 1.1.1 | Löschen absichern, Archiv und Reset vereinheitlichen, Sitzungswerte prüfen, Eingaben validieren, Paketversionen und Tests ergänzen, Änderungsprotokoll und Versionsmarkierung vorbereiten. | Gering bis mittel |
| 1.2 | Datenmodelle und Datenbank einführen. Projekte, Chats, Nachrichten, Wissen, Aufträge, Favoriten und Einstellungen überstehen einen Neustart. Import, Export, Papierkorb und Wiederherstellung sind getestet. Benutzerzuordnung je nach Betriebsart einführen. | Hoch |
| 1.3 | Projekte, Chats und Wissen bearbeiten, Detailansicht und Suche ergänzen, Dashboard personalisieren und mobile Darstellung prüfen. | Mittel |
| 1.4 | Ersten KI-Anbieter über gemeinsame Schnittstelle anbinden. Kontext, Modellwahl, sichere Schlüssel, laufende Antwortanzeige, Abbruch, Fehlerfälle und Kostenlimits prüfen. | Hoch |
| 1.5 | Dokumente hochladen, PDFs analysieren und projektbezogene Fragen mit Quellen und Zusammenfassungen beantworten. | Hoch |
| 1.6 | Webrecherche im Hintergrund ausführen, Quellen verwalten, Markt- und Unternehmensberichte erstellen und exportieren. | Hoch |
| 1.7 | Eigene Vorlagen, mehrstufige und zeitgesteuerte Aufgaben, wiederkehrende Analysen und Benachrichtigungen ergänzen. | Hoch |
| 2.0 | Mehrbenutzerbetrieb, Rollen, mehrere KI-Anbieter, lokale Modelle, Cloud-Speicher, Überwachung, Erweiterungsschnittstellen und Dokumentation ausbauen. | Sehr hoch |

Der erste Grobplan sah KI bereits in 1.3, Wissen in 1.4, Recherche in 1.5 und Automatisierung in 1.6 vor. Die ausführlichere Planung oben reserviert 1.3 für Bedienkomfort. Bei öffentlichem Betrieb mit privaten Daten müssen Anmeldung und Rechte unabhängig von der Versionsnummer vorher bereitstehen.

## Gesamtbewertung

Die folgenden Werte sind die qualitative Einschätzung der Erstanalyse. Sie sind keine gemessenen Qualitätskennzahlen.

| Bereich | Einschätzung | Begründung |
|---|---:|---|
| Projektstruktur | 9/10 | Klare Trennung der Ansichten und Dienste |
| Codequalität | 9/10 | Syntax, Ruff und Formatierung bestanden |
| Wartbarkeit | 8/10 | Modularer Aufbau, einzelne Regeln noch verteilt |
| Erweiterbarkeit | 9/10 | Fachlogik separat testbar, gemeinsame Schnittstellen gut ergänzbar |
| Dokumentation | 8/10 | Installation und Tests beschrieben, Versionshistorie fehlt |
| Automatisierte Tests | 7/10 | Gute Kernabläufe, zusätzliche Fehler- und Grenzfälle offen |
| Datenbeständigkeit | 2/10 | Inhalte an die Sitzung gebunden |
| KI-Funktionsumfang | 2/10 | Chatverwaltung vorhanden, Modellanbindung fehlt |
| Produktionsreife | 4/10 | Speicherung, Wiederherstellung und betriebsabhängiger Zugriffsschutz fehlen |

**Fazit.** Die geprüften Abläufe sind stabil. Aufbau und Bedienkonzept eignen sich für die Weiterentwicklung. Für den nächsten kleinen Schritt bieten sich Löschbestätigungen und Tests für Archiv und Reset an. Der wichtigste größere Meilenstein ist eine Speicherung, die einen Neustart und eine geprüfte Wiederherstellung übersteht.
