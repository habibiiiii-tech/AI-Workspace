# Finance Workspace

Persönlicher Arbeitsbereich für Finanzen und Investments. Die Vorschau der Etappen 1.2.6a und 1.2.6b liegt auf `feature/finance-ui-1.2`. Die Versionsanzeige bleibt 1.1.

## Finanzvorschau

Die Marktübersicht zeigt ausschließlich erfundene Instrumente, Kurse und Beispielnachrichten. Wähle Aktien, ETFs oder Krypto sowie Top 5 oder Top 10. Die Ranglisten zeigen jeweils die stärksten positiven und negativen Bewegungen der gewählten Klasse. Kursangaben sind in Euro. Es gibt keine externen Datenabrufe. Screener, Depot, Watchlist und Research zeigen ihren Entwicklungsstand ohne aktive Scheinaktionen.

Unter Einstellungen bleiben Darstellung, persönliche Werte, Datensicherung und Löschschutz verfügbar. **Arbeitsdaten löschen betrifft auch die ausgeblendeten Inhalte.** Lade vorher eine Sicherung herunter. Alte Navigationsziele führen zurück zur Marktübersicht. Die Vorschauwerte gelangen nicht in die Sicherung.

[Designregeln](DESIGN.md) · [Prüfbericht](BERICHT_1.2.6ab.md)

**Daten bleiben nur in der aktuellen Sitzung.** Beim Neuladen, bei einem Sitzungswechsel oder Serverneustart können alle Inhalte verloren gehen. Verwende für Tests Beispieldaten und sichere wichtige Texte separat. Es gibt keine Datenbank, automatische Sicherung oder dauerhafte Benutzerkonten. Der einstellbare Benutzername dient keiner Anmeldung.

## Erhaltene allgemeine Funktionen

Die nachfolgende Tabelle dokumentiert den bisherigen Funktionsumfang. Nur die Einstellungen sind weiterhin im Finanzmenü sichtbar. Die alten Ansichten werden über einen separaten Testeinstieg geprüft.

| Bereich | Möglichkeiten |
|---|---|
| Dashboard | Kennzahlen, Aktivitäten, Favoriten und Schnellzugriffe anzeigen |
| KI-Assistent | Chats anlegen, Projekten zuordnen und eigene Nachrichten eingeben |
| Meine Projekte | Projekte erstellen, suchen, favorisieren, archivieren, wiederherstellen und löschen |
| Wissensbibliothek | Notizen speichern, Projekten zuordnen und nach Titel oder Inhalt suchen |
| Recherche & Analyse | Aufträge planen und den Bearbeitungsstatus manuell setzen |
| Verlauf | Chattitel durchsuchen, Gespräche öffnen oder löschen |
| Gespeicherte Inhalte | Favorisierte Projekte und gespeichertes Wissen ansehen |
| Vorlagen & Workflows | Mit einer von fünf Vorlagen einen Chat beginnen |
| Einstellungen | Benutzername und Design wählen, Systeminformationen lesen, Arbeitsdaten löschen, Einstellungen zurücksetzen und Sicherungen verwalten |

KI-Antworten und automatische Internetrecherche sind noch nicht angebunden.

## Umgang mit Fehlern

- **Eingabe:** Korrigiere das angegebene Feld und sende das Formular erneut ab. Abgewiesene Chatnachrichten erscheinen wieder im Eingabefeld.
- **Sicherungsdaten:** Bei einer abgewiesenen Datei prüfe die Dateiauswahl und verwende eine gültige Sicherung. Die bisherigen Arbeitsdaten bleiben erhalten.
- **Sitzung:** Fehlende Schlüssel werden ergänzt. Veraltete Auswahlen und unbekannte Navigationsziele können zurückgesetzt werden. Sind gespeicherte Inhalte oder Verknüpfungen beschädigt, unterbricht die Anwendung den Seitenaufbau. Lass den Tab offen. „Ansicht erneut prüfen“ startet eine neue Prüfung ohne Wiederholung der letzten Schreibaktion. Falls der Fehler bleibt, öffne für die Wiederherstellung einer bekannten Sicherung eine separate Sitzung. Neuladen kann ungesicherte Inhalte kosten.
- **Technik:** Prüfe den sichtbaren Stand vor einem weiteren Klick. Die Anwendung wiederholt Schreibvorgänge nicht selbstständig. Bei wiederholten Fehlern teile nur den betroffenen Bereich und die Schritte zur Reproduktion mit.

Die Anwendungsdiagnose verwendet den Python-Logger `ai_workspace`. Warnungen betreffen Daten und Sitzung, Fehler technische Ausnahmen. Protokolliert werden Kategorie und Programmstelle. Die Anwendung schreibt keine Logdateien. Gleiche Meldungen an derselben Stelle werden bei direkt aufeinanderfolgenden Seitenläufen unterdrückt. Eine Sicherung bleibt auch mit diesen Schutzmaßnahmen wichtig.

## Datensicherung

1. Öffne **Einstellungen → Datensicherung → Sicherung erstellen** und klicke auf **Aktuelle Sicherung herunterladen**. Bewahre die Datei außerhalb des Projektordners auf. Der Dateiname folgt dem Muster `AI-Workspace-JJJJMMTT-HHMMSSZ.json` in UTC.
2. Lade vor einer Wiederherstellung zuerst den aktuellen Stand herunter. Wähle unter **Sicherung wiederherstellen** eine vertrauenswürdige JSON-Datei. Vergleiche Datum, Anwendungsversion und Datensatzanzahlen mit der aktuellen Sitzung. Gleiche Anzahlen bedeuten nicht automatisch gleiche Inhalte.
3. **Abbrechen** verwirft die Auswahl. Ein Dateiwechsel erfordert eine neue Bestätigung. Für die vollständige Ersetzung gib exakt `WIEDERHERSTELLEN` ein und klicke auf **Alle Daten und Einstellungen ersetzen**. Auch eine leere Sicherung ersetzt alle bisherigen Inhalte. Eine Zusammenführung oder automatische Rücknahme gibt es nicht.

**Datenschutz.** Der Download ist manuell. JSON ist unverschlüsselt und kann persönliche Daten enthalten. Bewahre Dateien zugriffsgeschützt auf und teile sie nicht über Git. Schlüssel aus Konfiguration, fremde Sitzungsfelder, Widget-Zustände, Suchtext und aktuelle Chatauswahl werden nicht exportiert. In Nachrichten oder Notizen eingetragene Geheimnisse bleiben als Freitext enthalten. Der Upload wird vom Streamlit-Server verarbeitet. Die Anwendung legt keine dauerhafte Datenbank an.

### JSON-Format 1

[services/backup.py](services/backup.py) verarbeitet höchstens **10 MiB (10.485.760 Byte)** pro Datei, einschließlich Metadaten, in UTF-8. Die Obergrenze gilt in beide Richtungen. Ist der aktuelle Stand nicht sicher exportierbar, bleibt die Wiederherstellung in dieser Sitzung gesperrt. Sichere in diesem Fall wichtige Inhalte separat, bevor du die Sitzung verlässt.

| Pflichtfeld | Inhalt |
|---|---|
| `format` | `ai-workspace-backup` |
| `format_version` | Ganzzahl 1. Andere Versionen erfordern eine eigene Prüfung oder Migration. |
| `app_version` | Angezeigte Anwendungsversion, derzeit 1.1 |
| `created_at` | ISO-8601-Zeitpunkt mit Sekunden und Zeitzonenoffset |
| `data` | Listen `projects`, `chats` mit `messages`, `knowledge`, `research`, `activities`, `workflows`, `favorites` und Objekt `settings` mit `username`, `theme`, `model` |
| `counts` | Anzahl je Liste, Nachrichten und drei Einstellungswerte. `total` summiert diese Werte. `archived` und `project_favorites` sind Teilmengen der Projekte und zählen nicht doppelt. |

Die Feldlisten in `FIELDS` beschreiben die einzelnen Datensätze. Projekt- und Chatfavoriten sind Wahrheitswerte im jeweiligen Objekt. Bestehende UUIDs, Archivverknüpfungen, Reihenfolge und lokale Zeitstempel im Format TT.MM.JJJJ HH:MM bleiben erhalten. Aktivitäten erlauben bis zu 1.000 Zeichen. Die vorbereiteten separaten Listen für Workflows und Favoriten unterstützen bisher nur Textbezeichnungen bis 150 Zeichen. Feste Vorlagen gehören zum Programm. Nachrichten enthalten Rolle (`user` oder `assistant`) und Inhalt. Als Modell gilt der bisherige Platzhalter.

Der Import akzeptiert nur vollständige, bekannte Felder und überprüft auch Typen, Längen, Status, Projektbezüge und Zählwerte. Doppelte JSON-Schlüssel, doppelte IDs und doppelte Projektnamen sind unzulässig. Diese Prüfungen belegen nicht die Herkunft einer Datei. Die [Oberfläche](components/backup.py) zeigt die Vorschau und bindet die Bestätigung an den konkreten Upload.

## Löschen und Zurücksetzen im Entwicklungszweig

Der erste Klick öffnet eine Rückfrage beim gewählten Eintrag. Prüfe den Namen und die Folgen. Mit **Abbrechen** bleibt alles erhalten. Erst **Endgültig löschen** entfernt das angezeigte Element. Für ein anderes Ziel wird eine eigene Bestätigung benötigt, auch bei gleichem Titel. Verschwindet der Eintrag durch Navigation, Filter oder Chatwechsel, verfällt die Rückfrage.

- **Projekt** – Chats und Wissenseinträge bleiben erhalten und verlieren nur ihre Zuordnung.
- **Chat im Assistenten oder Verlauf** – Das Gespräch und seine Nachrichten werden entfernt.
- **Wissenseintrag** – Der Inhalt verschwindet auch aus den gespeicherten Inhalten.
- **Rechercheauftrag** – Thema, Fragestellung, Analyseart und Status werden entfernt.

Unter **Einstellungen → System** stehen zwei getrennte Aktionen bereit.

| Aktion | Betroffen | Bleibt erhalten |
|---|---|---|
| Arbeitsdaten löschen | Projekte, Chats samt Nachrichten, Wissen, Aufträge, Aktivitäten, Favoriten, gespeicherte Workflows, Chatauswahl und Suche | Benutzername, Darstellung, Modell und feste Vorlagen |
| Persönliche Einstellungen zurücksetzen | Benutzername auf „Jost“, Darstellung auf „Hell“ und Modell auf „Noch kein Modell verbunden“ | Alle Arbeitsdaten |

Für die Arbeitsdaten zusätzlich exakt `LÖSCHEN` in Großbuchstaben ohne Leerzeichen eingeben und **Endgültig löschen** anklicken. Zum Zurücksetzen der Einstellungen ist der zweite Klick auf **Einstellungen zurücksetzen** erforderlich. Es gibt keinen Papierkorb. Einzelne Löschungen bereinigen frühere Aktivitätsmeldungen nicht.

## Eingaberegeln

Die [zentralen Regeln](services/validation.py) gelten auch beim direkten Aufruf der Geschäftslogik. Pflichtfelder dürfen weder leer sein noch nur aus Leerzeichen bestehen. Optionale Felder können leer bleiben. Reine Leerzeichen sind auch dort ungültig. Bei einem Fehler bleiben die Eingaben zur Korrektur im aktuellen Formular oder Nachrichtenfeld. Längere Texte werden abgelehnt und nicht abgeschnitten.

| Feld | Höchstens so viele Zeichen | Erforderlich |
|---|---:|---|
| Projektname | 150 | Ja |
| Projektbeschreibung | 5.000 | Nein |
| Chattitel | 150 | Ja, automatisch vergeben |
| Nachricht | 20.000 | Ja |
| Titel eines Wissenseintrags | 150 | Ja |
| Wissensinhalt | 100.000 | Ja |
| Recherchethema | 500 | Ja |
| Fragestellung und Ziel | 5.000 | Nein |
| Benutzername | 80 | Ja |

Namen, Titel und Recherchethemen werden vor der Längenprüfung am Rand von Leerraum befreit. Nachrichtentexte und Inhalte bleiben vollständig erhalten. Die ersten bis zu 50 Zeichen der ersten Nachricht liefern wie bisher nur die automatische Titelvorschau eines neuen Chats.

Projektnamen müssen auch gegenüber archivierten Projekten eindeutig sein. Groß- und Kleinschreibung spielen keine Rolle. Neue Zuordnungen sind freiwillig und nur zu vorhandenen aktiven Projekten möglich. Archivieren erhält bestehende Verknüpfungen. Kategorien, Darstellung und Analysearten müssen den angebotenen Optionen entsprechen. Gültige Auftragsstatus sind „Geplant“, „In Bearbeitung“ und „Abgeschlossen“.

## Lokal installieren und starten

Voraussetzung ist Python 3.12 mit `venv` und `pip`. Öffne ein Terminal im Projektordner mit `app.py`. Eine virtuelle Umgebung trennt die Pakete dieses Projekts von anderen Python-Installationen.

Unter Linux, macOS oder in einem Codespace mit dem Befehl `python3.12` gelten diese Schritte.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
```

Unter Windows mit PowerShell stattdessen die Umgebung so erstellen und aktivieren.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Prüfe mit `python --version`, dass Python 3.12 aktiv ist. Installiere zum reinen Start die Laufzeitpakete. Für die Entwicklung kannst du direkt die Entwicklerinstallation im Abschnitt „Tests“ verwenden.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Öffne die im Terminal angezeigte Adresse, normalerweise `http://localhost:8501`. Mit Strg+C beendest du den Server. In einem neuen Terminal genügt es, die vorhandene Umgebung erneut zu aktivieren. Für Streamlit Cloud bleibt `app.py` der Einstiegspunkt.

## In GitHub Codespaces starten

1. Öffne einen Codespace auf dem gewünschten GitHub-Branch. Ein nur lokal angelegter Branch steht in einem neuen Codespace erst nach seiner Veröffentlichung zur Verfügung. In einem bereits geöffneten Arbeitsbereich kannst du lokal weiterarbeiten.
2. Prüfe im Terminal mit `git status -sb` den Branch und mit `python3.12 --version` die Python-Version. Falls nur `python` verfügbar ist und bereits 3.12 meldet, verwende diesen Befehl zum Erstellen der Umgebung.
3. Erstelle und aktiviere die Umgebung wie unter Linux beschrieben. Falls `ensurepip` fehlt, benötigt das verwendete Python eine passende venv-Unterstützung, unter Ubuntu beispielsweise `python3.12-venv`. Prüfe vor dem Fortfahren, ob `python -m pip --version` auf die virtuelle Umgebung zeigt.
4. Führe im aktivierten Terminal folgende Befehle aus.

```sh
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py --server.address=127.0.0.1 --server.port=8501 --server.headless=true
```

5. Öffne in der Ansicht **Ports** den Port 8501 im Browser. Falls er fehlt, leite diesen Port im Codespace weiter. Halte die Sichtbarkeit privat, da die App keine eigene Anmeldung hat.

## Technische Architektur

`app.py` verbindet die sechs Menüpunkte mit `views/finance.py` und den bisherigen Einstellungen. `services/demo_market.py` liefert die lokalen Beispieldaten. `tests/legacy_app.py` bindet die bisherigen Ansichten ausschließlich für Regressionstests ein.

- [views/](views/) stellt Seiten dar und nimmt Benutzereingaben entgegen.
- [components/](components/) enthält die Seitenleiste, Überschriften und Hinweise für leere Bereiche.
- [config/](config/) bündelt die angezeigte Version in `settings.py` und das Design in `theme.py`.
- [services/session.py](services/session.py) setzt Anfangswerte in Streamlits Sitzungsspeicher. [services/workspace.py](services/workspace.py) verwaltet die Inhalte unabhängig von der Oberfläche. Beispielsweise löst dieser Dienst beim Löschen eines Projekts die Zuordnungen zu Chats und Wissen.
- [tests/](tests/) prüft die Geschäftslogik und die Bedienabläufe getrennt.

## Tests und Paketversionen

Installiere in der aktivierten Umgebung die Entwicklungswerkzeuge. Die Liste enthält über `-r requirements.txt` bereits alle Laufzeitpakete.

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m pip check
ruff check .
ruff format --check .
```

- **pytest** prüft in isolierten Sitzungen die Fachlogik und bedient die Oberfläche mit Streamlit AppTest. Der Entwicklungszweig prüft zusätzlich Bestätigungen, Zuordnungen, Grenzwerte und beide Rücksetzfunktionen.
- **pip check** prüft, ob die installierten Pakete ihre jeweiligen Abhängigkeiten erfüllen.
- **Ruff** sucht nach typischen Codefehlern und kontrolliert danach die Formatierung. Beide Prüfungen lassen den Quellcode unverändert.
- **Startprüfung** ergänzend den Server starten, das Dashboard öffnen und die Navigation mit Beispieldaten prüfen. Ein erreichbarer Server allein bestätigt die Bedienabläufe noch nicht.

| Direktes Paket | Version | Grund |
|---|---|---|
| Streamlit | 1.69.0 | Oberfläche und AppTest der bestehenden Anwendung |
| pytest | 9.2.0 | Ausführung der vorhandenen Tests |
| Ruff | 0.17.8 | Code- und Formatprüfung mit einem Werkzeug |
| coverage | 7.13.4 | Messung der ausgeführten Anwendungszeilen in der Entwicklung |

Diese Kombination wurde unter Python 3.12.3, 3.13.8 und 3.14.2 geprüft. Die festen direkten Versionen verringern unerwartete Änderungen bei der Installation. Indirekte Pakete können weiterhin variieren. Prüfe nach Aktualisierungen alle vier Befehle und den Serverstart erneut.

## Automatische Qualitätskontrolle

Der [Workflow](.github/workflows/ci.yml) prüft Pushes auf `main`, `feature/workspace-1.2` und `feature/finance-ui-1.2` sowie Pull Requests gegen `main`. Manuell ist er über **Actions → Qualitätskontrolle → Run workflow** verfügbar, sobald er auf dem Standardbranch liegt und Actions aktiviert ist. Die drei Jobs verwenden Python 3.12, 3.13 und 3.14. Ruff und der zusätzliche lokale Serverstart laufen einmal unter 3.12.

Bei einem Fehler öffne den fehlgeschlagenen Schritt, prüfe die Python-Version im Job und aktiviere lokal eine separate virtuelle Umgebung derselben Version. Führe im Projektordner folgende Befehle aus.

```sh
python -m pip install -r requirements-dev.txt
python -m compileall -q app.py components config services views tests
python -m pip check
ruff check .
ruff format --check .
python -m coverage run --source=app,components,config,services,views -m pytest -q
python -m coverage report -m --precision=2 --fail-under=98
```

Der vorletzte Befehl führt die Tests mit Messung der Zeilenabdeckung aus. Für einen isolierten Fehler verwende beispielsweise `python -m pytest -q tests/test_backup.py::test_upload_replace_and_cancel`. Die Spalte „Missing“ zeigt ungetestete Zeilen. Unter 98 % schlägt die Gesamtprüfung fehl. Bei einem Startfehler starte Streamlit wie oben beschrieben und prüfe im Browser zusätzlich `http://localhost:8501/_stcore/health` auf die Antwort `ok`.

[Messwerte pro Modul und Sicherheitsentscheidungen](BERICHT_1.2.5.md)

## Entwicklungsablauf

1. Lies die [Projektregeln](AGENTS.md) und prüfe mit `git status -sb` den aktuellen Branch und vorhandene Änderungen.
2. Arbeite für die Finanzvorschau auf `feature/finance-ui-1.2`. Wechsle bei sauberem Arbeitsbereich mit `git switch feature/finance-ui-1.2` auf den bereits vorhandenen Branch.
3. Beschränke Änderungen auf die vereinbarte Etappe. Bewahre Funktionen und Design. Verwende für Zugangsdaten ausschließlich eine Secret-Verwaltung.
4. Ergänze bei Verhaltensänderungen passende Tests, führe die Prüfungen aus und dokumentiere die Änderung im [Changelog](CHANGELOG.md).
5. Kontrolliere `git diff --check`, `git diff` und `git status -sb` sowie neue Dateien. Stelle die Ergebnisse zur Prüfung vor. Veröffentliche nichts eigenmächtig auf `main`.

## Geplante Erweiterungen

Eine dauerhafte Datenbank bleibt ein späteres Ziel. Vor einer gemeinsamen Datenbank müssen Eigentümer und Berechtigungen feststehen. Navigation und aktuelle Auswahl können in der Sitzung bleiben.

Künftig stehen Vermögensaufbau, Portfolioverwaltung und Investmentanalysen im Mittelpunkt. KI ist als unterstützende Analysefunktion vorgesehen. Die frühere [Analyse](ANALYSE.md) bleibt als historische Referenz erhalten.
