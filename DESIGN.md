# Finance Workspace – Designregeln

Die persönliche Finanzübersicht soll schnelle Vergleiche von Aktien, ETFs und Kryptowährungen ermöglichen. Portfolioverwaltung, Vermögensaufbau und Investmentanalysen sind die weitere Richtung. KI soll bei der Analyse unterstützen. Die Vorschau ist vollständig fiktiv.

## Farben

Verbindliche Ausgangswerte in `config/theme.py`. Die Streamlit-Grundkonfiguration verwendet Orange als primäre Farbe.

| Rolle | Hell | Dunkel |
|---|---|---|
| Hintergrund | #F7F7F5 | #131416 |
| Flächen | #FFFFFF | #1B1D20 |
| Navigation | #F0F0EE | #17191C |
| Text | #202124 | #E8E9EB |
| Sekundärtext | #646970 | #A1A6AE |
| Trennlinien | #E2E3E5 | #303338 |
| Akzent | #A95120 | #D98B50 |
| Positive Bewegung | #18734A | #49B882 |
| Negative Bewegung | #B53636 | #E16B6B |

Orange kennzeichnet Auswahl und Fokus. Grün und Rot sind Kursbewegungen vorbehalten. Vorzeichen zusätzlich anzeigen. Hinweise müssen auch ohne Farbe eindeutig sein. Kontrast und Tastaturfokus bei Änderungen in beiden Modi prüfen.

## Typografie und Abstände

Lokale Systemschrift, keine externen Fonts. Seitenüberschriften 26–30 px, Zwischenüberschriften 17–18 px, Tabellen 14 px, Spaltenbeschriftungen 13 px. Bei wenig Platz 13 px in Tabellen. Zahlen rechtsbündig und mit tabellarischen Ziffern, Dezimalkomma und zwei Nachkommastellen. Einheit direkt am Wert.

Außenabstand 16–40 px, mobil 12 px. Zwischen den Tabellen 20 px. Zellen 8 px vertikal und 12 px horizontal, schmal 4 px horizontal. Dünne Linien, kleine Radien, dezente Hoverflächen und sichtbarer Fokus. Keine Verläufe, Neonfarben, Glaseffekte, großen Schatten, Kachelwände oder dekorativen Animationen.

## Navigation und Komponenten

Links Finance Workspace, darunter Marktübersicht, Screener, Depot, Watchlist und Research. Einstellungen mit eigener Trennlinie. Textnavigation mit sechs lokal eingebetteten, einfarbigen SVG-Linienicons ohne Emoji oder externe Ressourcen. Aktive Auswahl durch Fläche, Schriftgewicht und orange Markierung anzeigen. Die Seitenleiste bleibt einklappbar.

Jede Seite hat eine kurze Überschrift. Leerzustände erklären fehlende Funktionen ohne inaktive Versprechen. Die Marktübersicht kombiniert Demohinweis, native Auswahlfelder, zwei semantische Tabellen mit Spalten- und Zeilenüberschriften sowie eine Liste mit Uhrzeit und Beispieltitel. HTML nur aus kontrollierten, maskierten Daten aufbauen.

## Responsive Verhalten

Über 860 px verfügbarer Tabellenbreite stehen beide Ranglisten nebeneinander, darunter in Lesereihenfolge untereinander. Auf schmalen Geräten dürfen Auswahlgruppen umbrechen und Namen mehrzeilig werden. Beträge und Prozentangaben zusammenhalten. Nach Streamlit-Aktualisierungen die wenigen strukturellen CSS-Selektoren für native Auswahlfelder, Seitenleiste und Tabs erneut im Browser prüfen.

## Nachoptimierung für Chromebooks

Seitenleiste 252 CSS-Pixel, bei schmalen Fenstern maximal 85 % der Fensterbreite. Aktiver Eintrag über die innere Breite, mit 3 px Akzentlinie links. Produktname 1 rem. Abstand zum oberen Rand am Desktop 2,6 rem, mobil 3,8 rem für die einklappbare Navigation. Einstellungen auf 720 px begrenzen. Die Ranglisten nutzen die verfügbare Breite.

Für normalen Text gilt mindestens 4,5:1. Hinweise einschließlich Status- und Fehlermeldungen mit gemeinsamem Flächen- und Textfarbpaar gestalten. Keine zusätzliche Abdunklung von Beschreibungen durch Deckkraft. Ausgewählte Menüoptionen erhalten eine Akzentlinie bei unveränderter Textfarbe. Die Einklappsteuerung verwendet die Haupttextfarbe. Tastaturfokus hervorheben. Nach Änderungen Vordergrund, Deckkraft und effektive Hintergrundfarbe in beiden Darstellungen kontrollieren. Die gemessenen Kontraste stehen im Bericht 1.2.6ab.
