# Übergabe: Recruiting-Landingpage Maler Willenborg · Version 5

Stand: 26.11.2026 · Frühere Stände: `version-1/` (mit Videos), `version-2/` (erste cleane Version), `version-3/` (Team-Karte im Hero), `version-4/` (illustrierte Hero-Szene).

## Hauptidee in einem Satz

Im Hero kommt dir das echte Team lachend entgegen, und beim Scrollen wird aus einem Rohbau in fotorealistischem 3D ein Lieblingsraum mit grafischer Akzentwand, Designtapete, Vinylboden und Möbeln.

## Was sich in Version 5 geändert hat

- **Hero:** Video statt Illustration. Ausschnitt aus dem Reel „Goldener Boden“ (Downloads/Reels_November) ab dem Moment, in dem man lachende Gesichter sieht, 1,5-fach schneller, als 4:5-Ausschnitt ohne Logo-Einblendung. Datei: `assets/video/team-lacht.mp4` (1,4 MB). Mit Pause-Knopf, bei „Bewegung reduzieren“ kein Autoplay.
- **Raum in 3D:** Szene in Blender gebaut und mit Cycles gerendert (Tageslicht durchs Fenster, echte Materialien). Sieben Zustände, jeweils für Desktop (1920 × 1080) und Handy (1080 × 1350), über die volle Breite, beim Scrollen überblendet. Dateien: `assets/room/`. Die Blender-Szene liegt in `3d-szene/` und lässt sich jederzeit öffnen oder neu rendern (siehe „3D-Szene neu rendern“).
- **Unser Team:** Bento-Raster mit echten Fotos (Kartenspiel, Chef mit Besen und Bürohund, Großbaustelle) und einer großen pinken Kachel „seit 1999“.
- **Deine Bewerbung:** drei große Schritt-Karten und ein Handy, auf dem die Bewerbung automatisch vorgespielt wird (Tippen, Stoppuhr, Erfolg).
- **Fragen und Antworten:** große, nummerierte Karten, daneben eine Kontaktkarte für Fragen, die nicht dabei sind.
- **Abschluss:** Die vier Sätze leuchten nacheinander auf, während man scrollt. Daneben steht eine weiße Bewerbungs-Karte mit drei Sicherheiten, dem Button und Beate Lamping mit Foto als direktem Kontakt.

## Was sich in Version 4 geändert hat

- **Hero-Szene:** illustriertes Team mit lächelnden Gesichtern, einer winkt, in der Mitte ein freier Platz mit „Du?“ und dem Schild „Reserviert für dich“, daneben der Bürohund mit pinkem Halstuch. Der Hund wedelt (schneller, wenn man mit der Maus darüberfährt) und legt ab und zu den Kopf schief, die Leute blinzeln. Dazu kommen ein frisch gerollter Farbstreifen und die Chips „Wir stellen ein“, „Start ab sofort“ und „Bürohund inklusive“. Auf dem Handy steht die Szene ganz oben, der Button ist trotzdem im ersten Bildschirm.
- **Das Wichtigste vorab:** acht Kacheln mit Symbol, großem Wert und kurzer Erklärung. „Ab sofort“ und „20 Sekunden“ sind farbig hervorgehoben. Die Kachel mit Beate Lamping ruft direkt an.
- **Wen wir suchen:** vier große Karten mit eigener Farbe und Illustration, Etikett („Mit Ausbildung“, „Ohne Vorkenntnisse“, „Nach der Schule“, „Nach einer Pause“) und Button „Das bin ich“. Desktop zwei mal zwei, Handy untereinander.

## Was sich in Version 3 geändert hat (gegenüber Version 2)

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
| `version-1/` bis `version-4/` | Frühere Stände zum Vergleich |
| `assets/room/` | 3D-Renderings des Raums (7 Zustände × Desktop/Handy) |
| `assets/video/team-lacht.mp4`, `assets/poster/team-lacht.jpg` | Hero-Video und Standbild |
| `assets/poster/beate-lamping.jpg` | Kontaktfoto (aus dem Hero-Video) |

## Was geprüft wurde

- Handy (390 × 844) und Desktop (1440 × 900) komplett durchgescrollt und jeden Schritt der Raum-Animation im Screenshot angesehen.
- Hero-Auftritt Bild für Bild geprüft (Farbstreifen, Team, reservierter Platz, Hund, Chips). Der winkende Arm ist von allen Gesichtern weg.
- Bewerbung mit Zeitmessung auf dem Handy: **6,4 Sekunden** vom Tap auf „In 20 Sekunden bewerben“ bis zur Erfolgsmeldung (Stoppuhr in der Karte: 5,4 Sekunden, Tippen mit 180 ms pro Zeichen).
- Weg-Karten wählen den Job vor, Esc und „Schließen“ schließen das Fenster, die Seite ist danach wieder scrollbar.
- Ohne JavaScript und mit „Bewegung reduzieren“: alle Inhalte sichtbar, der Raum steht fertig da, die Bewerbung funktioniert als normales Formular am Seitenende.
- Konsole fehlerfrei auf allen Seiten.
- Alle Texte Korrektur gelesen (u. a. „Bei uns warten ein Team … und eine Arbeit“, zwei Subjekte).

## So öffnest du die Seite

Doppelklick auf `index.html`. Falls der Mac sie in einem anderen Programm öffnet: Rechtsklick → Öffnen mit → Safari oder Chrome.

## Konstanten (`main.js`, ganz oben)

- `ENDPOINT`: echte Empfänger-URL (POST, JSON). Ohne http(s)-Adresse wird der Versand nur simuliert.
- `ROOM_END`: wann der Raum fertig ist. `FADE_AT`, `FADE_LEN`: wann und wie lange jeder Raum-Zustand überblendet.
- Scrolllänge der 3D-Szene: `--step-h` in `styles.css` (Handy 55vh, Desktop 65vh pro Schritt).
- Scrolllänge der Raum-Animation: `--step-h` in `styles.css` (Handy 46vh, Desktop 60vh pro Schritt).

## 3D-Szene neu rendern

- `3d-szene/raum_willenborg.blend`: fertiger Raum zum Öffnen in Blender (Texturen eingebettet).
- `3d-szene/build_room.py` baut die komplette Szene per Skript und rendert alle Zustände. Aufruf im Terminal:

  `/Applications/Blender.app/Contents/MacOS/Blender -b -P 3d-szene/build_room.py -- 3d-szene/texturen assets/room-png 0,1,2,3,4,5,6 desk,mob final`

  Danach die PNGs als JPEG (Qualität ca. 84) unter `assets/room/` ablegen, Namen `desk_s0.jpg` … `mob_s6.jpg`.
- `3d-szene/make_textures.py` erzeugt Akzentwand, Tapete, Vinylboden und Teppich neu (z. B. andere Farben in `FIXED`).
- Renderzeit auf dem MacBook Pro M3 Pro: etwa 20 Minuten für alle 14 Bilder.

## Noch offen

1. **WhatsApp:** Ist 0160 7849685 auf WhatsApp erreichbar? Der Button „WhatsApp schreiben“ setzt das voraus.
2. **Datenschutzerklärung (Entwurf):** Hoster, Speicherdauer der Server-Logs und Formular-Dienstleister eintragen, danach rechtlich prüfen lassen. Der gelbe Entwurfshinweis oben auf der Seite muss vor dem Livegang raus.
3. **Impressum:** Die Angaben stammen von maler-willenborg.de. Dort fehlen Angaben, die für Handwerksbetriebe häufig gemacht werden (zuständige Handwerkskammer, Berufsbezeichnung und Staat der Verleihung). Bitte mit dem Kunden bzw. seiner Rechtsberatung klären, ob sie ergänzt werden sollen.
4. **Fotos und Video:** Einverständnis aller gezeigten Personen für die Stellenseite einholen (Hero-Video, Team-Fotos, Kontaktfoto von Beate Lamping).
5. **Vom Kunden bestätigen:** Werden alle vier Wege gesucht, auch Ausbildung? Gilt „Chefin und Chef packen selbst mit an“, „Mein Deutsch ist nicht perfekt? Kein Problem“ und „Dein jetziger Chef erfährt davon nichts“? Fahren alle gemeinsam im Firmenfahrzeug zur Baustelle?
6. **Formular-Backend:** Endpunkt, Benachrichtigung an Beate Lamping (z. B. E-Mail oder SMS), Spam-Schutz.
7. **Hosting**, dann `og:image` mit absoluter URL und eigenem Vorschaubild (1200 × 630).
8. **Test auf echten Geräten:** iPhone (Safari) und Android, einmal mit echter Tastatur bewerben.
