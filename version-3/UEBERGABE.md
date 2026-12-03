# Übergabe: Recruiting-Landingpage Maler Willenborg · Version 3

Stand: 26.11.2026 · Frühere Stände: `version-1/` (mit Videos), `version-2/` (erste cleane Version).

## Hauptidee in einem Satz

Im Hero wartet ein Team mit einem freien Platz auf dich, und beim Scrollen wird aus einem Rohbau ein Lieblingsraum mit grafischer Akzentwand, Designtapete, Vinylboden und Möbeln.

## Was sich gegenüber Version 2 geändert hat

- **Hero rechts:** statt Farbfächer eine Team-Karte: „Wir stellen ein“, vier Teammitglieder in Arbeitskleidung mit MW-Logo, ein freier Platz mit Plus („Hier fehlt noch jemand. Dein Platz im Team ist frei.“), dazu „Start ab sofort“ und „Meisterbetrieb seit 1999“. Ein Klick auf die Karte öffnet die Bewerbung.
- **Raum-Animation:** neues, exklusiveres Projekt. Linien werden abgeklebt, eine Art-déco-Designtapete in Tannengrün und Messing kommt an die Wand, die Farbrolle malt Bahn für Bahn eine geometrische Akzentwand in Pink, Grün, Sand und Anthrazit, das Klebeband kommt ab (mit Glanzlicht über die Kanten), Vinylboden in Holzoptik wird Reihe für Reihe verlegt, am Ende kommen Sofa, Couchtisch, Teppich, Pflanze und Pendelleuchte, und das Licht geht an. Auf dem Desktop beschriften kleine Etiketten die Gewerke.
- **Fakten:** Einsatzgebiet 25 bis 30 km, Start ab sofort, Rückmeldung in 48 Stunden, Firmenfahrzeuge, Arbeitskleidung und Werkzeug, Meisterbetrieb seit 1999, Ansprechpartnerin Beate Lamping. Gehalt, Arbeitszeit, Urlaub und Vertrag sind raus.
- **Team:** „Gemischtes Team“ ist raus, neu ist „Seit 1999 in Dinklage“.
- **FAQ:** eine Liste mit zehn Fragen, ohne Reiter. Probearbeiten, Geld und Zeit, Führerschein, Einarbeitung, Weiterbildung und Ausbildung sind raus.
- **Abschlusstext** in ganzen Sätzen, nah und persönlich, mit Direktkontakt zu Beate Lamping (Anruf und WhatsApp).
- **Footer, Impressum, Datenschutz** mit den Angaben von maler-willenborg.de. Es gibt jetzt eigene Seiten `impressum.html` und `datenschutz.html`.
- Es gibt keine Platzhalter mehr auf der Stellenseite. Nur die Datenschutzerklärung hat noch drei markierte Stellen (siehe unten).

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html`, `styles.css`, `main.js` | Stellenseite Version 3 |
| `impressum.html`, `datenschutz.html` | Rechtliche Seiten im gleichen Design |
| `Copydeck.md` | Alle Texte mit Begründung |
| `Zielgruppenanalyse.md` | Analyse, Personas, Quellen |
| `version-1/`, `version-2/` | Frühere Stände zum Vergleich |

## Was geprüft wurde

- Handy (390 × 844) und Desktop (1440 × 900) komplett durchgescrollt und jeden Schritt der Raum-Animation im Screenshot angesehen.
- Bewerbung mit Zeitmessung auf dem Handy: **6,4 Sekunden** vom Tap auf „In 20 Sekunden bewerben“ bis zur Erfolgsmeldung (Stoppuhr in der Karte: 5,4 Sekunden, Tippen mit 180 ms pro Zeichen).
- Weg-Karten wählen den Job vor, Esc und „Schließen“ schließen das Fenster, die Seite ist danach wieder scrollbar.
- Ohne JavaScript und mit „Bewegung reduzieren“: alle Inhalte sichtbar, der Raum steht fertig da, die Bewerbung funktioniert als normales Formular am Seitenende.
- Konsole fehlerfrei auf allen Seiten.
- Alle Texte Korrektur gelesen (u. a. „Bei uns warten ein Team … und eine Arbeit“, zwei Subjekte).

## So öffnest du die Seite

Doppelklick auf `index.html`. Falls der Mac sie in einem anderen Programm öffnet: Rechtsklick → Öffnen mit → Safari oder Chrome.

## Konstanten (`main.js`, ganz oben)

- `ENDPOINT`: echte Empfänger-URL (POST, JSON). Ohne http(s)-Adresse wird der Versand nur simuliert.
- `ROOM_END`: wann der Raum fertig ist. `LANE`: Rollbahnen der Farbrolle (passend zum SVG). `TILT_X`, `TILT_Y`: Neigung der Team-Karte bei Mausbewegung.
- Scrolllänge der Raum-Animation: `--step-h` in `styles.css` (Handy 46vh, Desktop 60vh pro Schritt).

## Noch offen

1. **WhatsApp:** Ist 0160 7849685 auf WhatsApp erreichbar? Der Button „WhatsApp schreiben“ setzt das voraus.
2. **Datenschutzerklärung (Entwurf):** Hoster, Speicherdauer der Server-Logs und Formular-Dienstleister eintragen, danach rechtlich prüfen lassen. Der gelbe Entwurfshinweis oben auf der Seite muss vor dem Livegang raus.
3. **Impressum:** Die Angaben stammen von maler-willenborg.de. Dort fehlen Angaben, die für Handwerksbetriebe häufig gemacht werden (zuständige Handwerkskammer, Berufsbezeichnung und Staat der Verleihung). Bitte mit dem Kunden bzw. seiner Rechtsberatung klären, ob sie ergänzt werden sollen.
4. **Vom Kunden bestätigen:** Werden alle vier Wege gesucht, auch Ausbildung? Gilt „Chefin und Chef packen selbst mit an“, „Mein Deutsch ist nicht perfekt? Kein Problem“ und „Dein jetziger Chef erfährt davon nichts“? Fahren alle gemeinsam im Firmenfahrzeug zur Baustelle?
5. **Formular-Backend:** Endpunkt, Benachrichtigung an Beate Lamping (z. B. E-Mail oder SMS), Spam-Schutz.
6. **Hosting**, dann `og:image` mit absoluter URL und eigenem Vorschaubild (1200 × 630).
7. **Test auf echten Geräten:** iPhone (Safari) und Android, einmal mit echter Tastatur bewerben.
