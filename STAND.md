# Stand: Hausaufgaben-Coach (ohne Schummeln)
Zuletzt bearbeitet: 03.12.2026

## Fertig
- App gebaut (eine HTML-Datei, Kompass Dark, Hell/Dunkel/Auto): 20 Aufgabentypen
  - Mathe (9): schriftlich addieren, subtrahieren (Übertrag oder Entbündeln), multiplizieren, dividieren, Einmaleins, Brüche, Prozent, Gleichungen, Sachaufgaben
  - Rechtschreibung (7): das/dass, groß/klein, doppelter Mitlaut, i/ie, Verlängern, Ableiten, s/ss/ß
  - Grammatik (4): Wortarten, Satzglieder, Zeitformen, Fälle
- Je Aufgabe: eigene Aufgabe eintippen oder Übungsaufgabe, Rückfragen Schritt für Schritt, Tipp 1/2/3, nie die Lösung
- Elternbereich (PIN oder 2 s gedrückt halten): Stolperstellen mit Hilfe-Hinweis, 14-Tage-Aktivität, Tabelle je Typ, Beispieldaten, Einstellungen, Daten löschen
- Test: alle 20 Typen je 25 Durchgänge automatisch gelöst, keine Fehler; Sonderfälle (Nullen beim Minus, negative Zahlen, Brüche kürzen) geprüft; Handy 390 px und PC, Hell und Dunkel angesehen
- Als Artefakt veröffentlicht
- Webseiten-Dateien vorbereitet: index.html, manifest.json, Symbole, sw.js, CNAME

## Entschieden (mit Grund)
- Kein KI-Dienst im Hintergrund: die App versteht nur Aufgaben in festen Formen (z. B. „347 + 586“). Grund: läuft offline, kostenlos, nichts verlässt das Gerät.
- Deutsch über Proben (Ersatzprobe, Artikelprobe, Schwingen …): Bei eigenen Sätzen prüft die App, ob die Entscheidung zur eigenen Probe passt; bei Übungen prüft sie richtig/falsch.
- Speicher nur localStorage auf dem Gerät, kein Konto.
- Statt Lektions-Videos: „Dein Heft“ zeigt die Rechnung, die sich Schritt für Schritt füllt.

## Offen / als Nächstes
1. Hochladen auf hausaufgaben.kompassapps.de, sobald Tekin „erledigt“ meldet (Repo + DNS)
2. Danach GitHub Pages prüfen, HTTPS erzwingen
3. Ideen für später: Brüche multiplizieren/dividieren, Dezimalzahlen, Kommasetzung, mehrere Kinder-Profile
4. Shorts/Reels: von Tekin zurückgestellt (in der Cloud-Sitzung ohnehin nicht möglich)

## Warten auf Tekin
- GitHub-Repo „hausaufgaben“ anlegen (BayTek1982, öffentlich, leer)
- DNS bei INWX: CNAME hausaufgaben → baytek1982.github.io
- Dann „erledigt“ sagen

## Verbrauch bisher
- 03.12.2026 · Konzept, App, Test, Webseiten-Dateien · Opus 5.5, hoch · geschätzt 15–25 % eines 5-Stunden-Fensters (nicht gemessen)

## Wo liegt was
- App-Ordner: hausaufgaben/ (app.html = Quelle, index.html wird mit `python3 build.py` daraus gebaut)
- Artefakt: https://claude.ai/artifact/PXkNJwrAjHXLoFQKQUusXe
- Ziel-Adresse: https://hausaufgaben.kompassapps.de (noch nicht online)
