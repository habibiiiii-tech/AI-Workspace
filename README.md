# AI Workspace

AI Workspace ist ein persönlicher Arbeitsbereich für Projekte, Gespräche, Notizen und Rechercheaufträge. Die Oberfläche läuft mit Streamlit im Browser.

**Produktivstand 1.1 · Version 1.2 in Entwicklung** auf `feature/workspace-1.2`. Etappe 1.2.1 regelt Zusammenarbeit, Dokumentation und Paketversionen. Die Anwendung zeigt weiterhin 1.1 an.

**Daten bleiben nur in der aktuellen Sitzung.** Beim Neuladen, bei einem Sitzungswechsel oder Serverneustart können alle Inhalte verloren gehen. Verwende für Tests Beispieldaten und sichere wichtige Texte separat. Es gibt keine Datenbank, automatische Sicherung oder dauerhafte Benutzerkonten. Der einstellbare Benutzername dient keiner Anmeldung.

## Was heute funktioniert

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
| Einstellungen | Benutzername und Design wählen, Systeminformationen lesen und Arbeitsdaten zurücksetzen |

KI-Antworten und automatische Internetrecherche sind noch nicht angebunden. Löschen und Zurücksetzen wirken unmittelbar. Beim Löschen eines Projekts bleiben zugehörige Chats und Notizen ohne Projektverknüpfung erhalten. Das Zurücksetzen behält unter anderem Name und Design bei.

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

`app.py` verknüpft die neun Menüpunkte mit ihren Ansichten. Nach der Initialisierung erhält jede Seite über `render(workspace)` Zugriff auf die Daten der aktuellen Sitzung.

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

- **pytest** prüft in isolierten Sitzungen die Fachlogik und bedient die Oberfläche mit Streamlit AppTest. Für 1.1 sind fünf Tests vorhanden.
- **pip check** prüft, ob die installierten Pakete ihre jeweiligen Abhängigkeiten erfüllen.
- **Ruff** sucht nach typischen Codefehlern und kontrolliert danach die Formatierung. Beide Prüfungen lassen den Quellcode unverändert.
- **Startprüfung** ergänzend den Server starten, das Dashboard öffnen und die Navigation mit Beispieldaten prüfen. Ein erreichbarer Server allein bestätigt die Bedienabläufe noch nicht.

| Direktes Paket | Version | Grund |
|---|---|---|
| Streamlit | 1.69.0 | Oberfläche und AppTest der bestehenden Anwendung |
| pytest | 9.2.0 | Ausführung der vorhandenen Tests |
| Ruff | 0.17.8 | Code- und Formatprüfung mit einem Werkzeug |

Diese Kombination wurde unter Python 3.12.3 geprüft. Die festen direkten Versionen verringern unerwartete Änderungen bei der Installation. Indirekte Pakete können weiterhin variieren. Prüfe nach Aktualisierungen alle vier Befehle und den Serverstart erneut.

## Entwicklungsablauf

1. Lies die [Projektregeln](AGENTS.md) und prüfe mit `git status -sb` den aktuellen Branch und vorhandene Änderungen.
2. Arbeite für Version 1.2 auf `feature/workspace-1.2`. Wechsle bei sauberem Arbeitsbereich mit `git switch feature/workspace-1.2` auf den bereits vorhandenen Branch.
3. Beschränke Änderungen auf die vereinbarte Etappe. Bewahre Funktionen und Design. Verwende für Zugangsdaten ausschließlich eine Secret-Verwaltung.
4. Ergänze bei Verhaltensänderungen passende Tests, führe die Prüfungen aus und dokumentiere die Änderung im [Changelog](CHANGELOG.md).
5. Kontrolliere `git diff --check`, `git diff` und `git status -sb` sowie neue Dateien. Stelle die Ergebnisse zur Prüfung vor. Für Etappe 1.2.1 bleiben Commit und Push bis zur Freigabe offen. Veröffentliche nichts eigenmächtig auf `main`.

## Geplante Erweiterungen

Zunächst sollen Löschaktionen, Archivregeln und das Zurücksetzen verständlicher und sicherer werden. Für dauerhafte Daten sind getrennte Lese- und Schreibzugriffe, Sicherung und Wiederherstellung vorgesehen. Vor einer gemeinsamen Datenbank müssen Eigentümer und Berechtigungen feststehen. Navigation und aktuelle Auswahl können in der Sitzung bleiben.

Langfristig soll ein gemeinsamer Dienst verschiedene KI-Anbieter einbinden. Nach dem Speichern einer Nachricht könnte er freigegebenen Kontext an das gewählte Modell senden. Dokumentensuche mit Quellen, automatische Recherche und eigene Workflows sind weitere Ziele. Die [Analyse zu Version 1.1](ANALYSE.md) beschreibt Risiken, Prioritäten und einen möglichen Ausbauplan.
