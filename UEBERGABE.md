# Übergabe: Recruiting-Landingpage Maler Willenborg · Version 6

Stand: 10.12.2026 · Frühere Stände: `version-1/` (mit Videos), `version-2/` (erste cleane Version), `version-3/` (Team-Karte im Hero), `version-4/` (illustrierte Hero-Szene), `version-5/` (Hero-Video mit lachendem Team).

## Hauptidee in einem Satz

Im Hero kannst du dich sofort bewerben, direkt auf der Seite in drei Klicks, und beim Scrollen wird aus einem Rohbau in fotorealistischem 3D ein Lieblingsraum mit grafischer Akzentwand, Designtapete, Vinylboden und Möbeln.

## Livegang-Vorbereitung (01.12.2026)

- **Versand an Beate:** `bewerbung.php` schickt jede Bewerbung als E-Mail an beate-maler.willenborg@gmx.de. Die Mail enthält Vorname, Handynummer, Wunsch-Kontaktweg, Job, Erfahrung sowie einen fertigen WhatsApp-Link und die Nummer im internationalen Format. Auf dem Server wird nichts gespeichert.
- **Spam-Schutz:** ein unsichtbares Feld (Bots füllen es aus), eine Mindestdauer von 1,2 Sekunden und die Prüfung, dass die Anfrage von der eigenen Seite kommt. Abgefangene Spam-Anfragen bekommen „ok“, es wird aber keine Mail verschickt.
- **Ohne JavaScript:** Die Formulare schicken direkt an `bewerbung.php`, danach erscheint `danke.html`.
- **Instagram, TikTok, Google:** Unter „Unser Team“ stehen drei Karten (Instagram @malerwillenborg, TikTok @maler_willenborg, Google 4,8 Sterne bei 50 Rezensionen). Die Social-Links stehen außerdem im Dank nach der Bewerbung und als Symbole im Footer aller Seiten. Das Google-Profil heißt „Farben Willenborg“ (gleiche Adresse und Nummer). Die Rezensionen beziehen sich vor allem auf den Farbenhandel, deshalb steht auf der Seite bewusst nur „4,8 / 50 Rezensionen bei Google“ ohne Zitate. Stand der Bewertung: 01.12.2026, bei Bedarf anpassen.
- **Datenschutzerklärung:** STRATO als Hoster (IP-Adressen höchstens 7 Tage), Versand per E-Mail an das GMX-Postfach, Spam-Schutz, Abschnitt zu den Links auf Instagram, TikTok und Google. Der gelbe Entwurfshinweis ist raus.
- **Impressum:** Die Angaben auf maler-willenborg.de und farben-willenborg.de sind identisch mit unserem Impressum. Eine Handwerkskammer oder Berufsbezeichnung steht dort nicht, deshalb ist auch hier nichts ergänzt.

## Team-Bereich überarbeitet (01.12.2026)

- **Große Kachel links:** Statt des Fotos mit den Kollegen auf den Eimern steht dort jetzt eine animierte Karte „Zusammen zur Baustelle“. Dinklage mit Logo in der Mitte, Ringe bei 10, 20 und 30 km, die Orte aus dem Einsatzgebiet (Vechta, Bakum, Lohne, Steinfeld, Holdorf, Damme, Essen (Oldb.)). Beim Reinscrollen zeichnen sich die Wege, die Orte erscheinen, und ein pinker Firmenwagen fährt nach Essen, Vechta und Damme und zurück. Die Richtungen stimmen, die Abstände sind leicht schematisch (innen gestreckt), damit die Orte lesbar sind. Erzeugt mit einem kleinen Skript aus echten Koordinaten. Der Wagen fährt nur, wenn die Karte zu sehen ist, und steht bei „Bewegung reduzieren“.
- **Chefs packen mit an:** Statt des unscharfen Besen-Fotos jetzt Dieter Willenborg mit der Trichterpistole an der Akustikdecke. Das Bild ist das schärfste Einzelbild aus `~/Downloads/MALWI_Akustikdecke.mov` (4K, bei 8,12 s), Datei `assets/poster/chef-akustikdecke.jpg`.
- `assets/poster/team-pause.jpg` und `assets/poster/chef-besen.jpg` liegen noch im Ordner, werden aber nicht mehr geladen.

## Kundenänderungen vom 07.12.2026 (erste Fassung)

1. **Stelle direkt oben:** „Maler und Lackierer oder erfahrene Malerhelfer (m/w/d) für Tapezier- und Streicharbeiten in Dinklage gesucht.“ steht als Teil der Überschrift im Hero. Darunter separat: „Außerdem: Ausbildung und Quereinstieg“ (Link zu „Wen wir suchen“). Formular, Fenster und Stellen-Karten bieten vier Stellen an: Maler und Lackierer (`maler`), Erfahrener Malerhelfer (`helfer`), Quereinstieg (`quereinstieg`), Ausbildung (`ausbildung`). Wiedereinstieg ist raus. Erfahrung: „Noch keine · Unter 2 Jahre · 2 bis 5 Jahre · Über 5 Jahre“.
2. **Vorteile direkt darunter:** „Gute Bezahlung · Eigene Baustellen · Kurze Wege rund um Dinklage“, auch auf dem Handy. Die 48-Stunden-Zusage ist überall raus (Wunsch des Kunden: „erstmal raus“). Stattdessen: „Wir melden uns persönlich bei dir.“
3. **Telefon und E-Mail:** Beates Handynummer steht nirgends mehr, auch nicht mehr in der Versionsgeschichte auf GitHub. Als Telefonnummer gibt es nur noch das Festnetz in Dinklage (04443 514472): in der Fragen-Karte, in der Abschluss-Karte, in der Fehlermeldung, auf der Danke-Seite, im Footer und im Impressum. Bewerbungen per E-Mail gehen an beate-maler.willenborg@gmx.de. Wer sich über das Formular bewirbt, wird von Beate zurückgerufen.
4. **Foto von Beate:** neues Foto vom Kunden (`assets/poster/beate-lamping.jpg`, quadratisch 480 × 480), im Hero-Formular und in der Abschluss-Karte.
5. **Bestätigung nur nach Versand:** Der Dank erscheint erst, wenn `bewerbung.php` den Versand bestätigt hat. Scheitert der Versand, erscheint ein Hinweis mit der Festnetznummer. Lokal geprüft (PHP-Server, einmal mit funktionierendem und einmal mit absichtlich kaputtem Mailversand) am PC und im iPhone-Modus von Chrome. `bewerbung.php` schreibt keine technischen Warnungen mehr in die Antwort.

### Testbewerbung vor dem Start (auf der echten Domain bei STRATO)

Auf der GitHub-Vorschau wird nicht wirklich verschickt, dieser Test geht nur auf dem echten Server.

1. Am PC die Seite öffnen, Schnellbewerbung mit dem Vornamen „Test PC“ abschicken.
2. Auf einem iPhone (Safari) dasselbe mit „Test iPhone“, einmal oben auf der Seite und einmal über einen „Bewerben“-Button weiter unten (Fenster).
3. In beate-maler.willenborg@gmx.de prüfen, ob beide Mails ankommen (auch im Spam-Ordner). Betreff: „Neue Bewerbung: Test PC (…)“.
4. Prüfen, dass der Dank erst nach kurzer Wartezeit („Wird verschickt …“) erscheint. Zum Gegentest kurz das WLAN ausschalten und abschicken: Dann muss der Hinweis „Das hat leider nicht geklappt …“ kommen und kein Dank.

## Vorschau auf GitHub

- Repo: https://github.com/FramesStudio/willenborg_recruiting (öffentlich)
- Vorschau zum Weiterschicken: https://framesstudio.github.io/willenborg_recruiting/
- Auf der Vorschau wird der Versand nur simuliert (GitHub kann kein PHP), und sie wird nicht von Suchmaschinen aufgenommen. Beides gilt nur für github.io, auf der echten Domain läuft alles normal.

## Live seit 10.12.2026: https://jobs-willenborg.de

**STRATO (Paket „Hosting Plus“, Auftrag 10279580):**
- Domain jobs-willenborg.de: Umleitung „Intern“ auf den Webspace-Ordner `/jobs-willenborg` (vorher Platzhalter).
- SSL: inklusives, kostenfreies Zertifikat (Sectigo, gilt für jobs-willenborg.de und www, bis Juni 2027), „SSL erzwingen“ mit 301-Weiterleitung auf https aktiv.
- E-Mail-DNS: SPF „Standard STRATO Mailserver“ (`v=spf1 redirect=_spf.strato.com`), DKIM-CNAMEs `strato-dkim-0002._domainkey` und `strato-dkim-0003._domainkey` → `….rzone.de`, DMARC von STRATO (`p=reject`) unverändert. Ohne SPF/DKIM hätte GMX die Bewerbungs-Mails wegen `p=reject` abgelehnt.
- Absender der Bewerbungs-Mails: vorhandenes Postfach `webmaster@jobs-willenborg.de` (in `bewerbung.php`, `ABSENDER`).
- Erste echte Testbewerbung „Test Livegang“ am 10.12. über die Live-Seite verschickt, Server hat den Versand bestätigt. Ankunft im GMX-Postfach bitte prüfen (auch Spam).

**Seite aktualisieren:** Dateien ändern, dann `upload/jobs-willenborg-upload.zip` neu bauen (nur die Dateien aus der Seite, alle mit Rechten 644, siehe unten), im STRATO-Webspace im Ordner `/jobs-willenborg` hochladen, dort „Mehr → Entpacken“ (überschreibt), danach das ZIP wieder löschen. Wichtig: Dateien mit Rechten `-rw-------` liefert der Server nicht aus (403). Vor dem Packen `chmod 644` auf alle Dateien.

## So geht die Seite bei STRATO online

1. Domain und ein Hosting-Paket **mit PHP** buchen (die reinen Domain-Pakete können kein PHP).
2. Im STRATO-Kundenbereich den **Vertrag zur Auftragsverarbeitung** abschließen (unter Verträge / AV-Vertrag).
3. Ein Postfach **bewerbung@&lt;neue-domain&gt;** anlegen. Das ist die Absenderadresse der Bewerbungs-Mails. Ohne passendes Postfach landen Mails eher im Spam.
4. Alle Dateien aus diesem Ordner per SFTP oder im Webspace-Explorer hochladen, außer `version-*`, `3d-szene/`, den `.md`-Dateien und `Vorschau-*.jpg` / `Hero-Ideen-Vergleich.jpg`.
5. Auf der echten Seite eine **Testbewerbung** abschicken und prüfen, ob die Mail bei Beate ankommt (auch im Spam-Ordner nachsehen).
6. Kommt nichts an: In `bewerbung.php` oben `SMTP_USER` (komplette Adresse des Postfachs aus Schritt 3) und `SMTP_PASS` eintragen. Dann läuft der Versand über `smtp.strato.de` mit Anmeldung, das ist bei STRATO am zuverlässigsten.
7. `og:image` mit absoluter URL der neuen Domain ergänzen.

## Was sich in Version 6 geändert hat

- **Hero rechts:** Statt des Videos steht dort jetzt die Schnellbewerbung direkt auf der Seite. Eine weiße Karte mit pinkem Kopf („Bewirb dich jetzt. Drei Klicks, kein Lebenslauf.“), laufender Stoppuhr, Farbtropfen, grünem Sticker „Start ab sofort“ und einer Fortschrittsleiste Job · Erfahrung · Kontakt. Schritt 1 und 2 sind große Kacheln mit Symbolen, ein Tipp springt automatisch weiter. Schritt 3 fragt nur Vorname und Handynummer ab. Unten auf der Karte steht Beate Lamping mit Foto („meldet sich innerhalb von 48 Stunden bei dir“). Nach dem Abschicken zeigt die Karte den Dank mit der gebrauchten Zeit.
- **Gleiche Logik wie das Fenster:** Beide Formulare (Hero und Fenster `#bewerben`) laufen über denselben Code in `main.js` („form“). Wer in einem abschickt, sieht in beiden den Dank. Die Daten tragen das Feld `formular` („hero“ oder „fenster“), damit man sieht, woher die Bewerbung kam.
- **Buttons „Bewerben“:** Ist das Hero-Formular gut sichtbar (z. B. oben auf der Seite), führt der Button dort weiter und die Karte leuchtet kurz pink auf. Weiter unten öffnet sich wie bisher das Fenster, bei den Rollen-Karten mit vorausgewähltem Job.
- **Handy:** Das Formular steht direkt unter der Überschrift. Die Häkchen-Liste ist auf dem Handy ausgeblendet, weil die Karte das schon sagt. Der Sticky-Button unten erscheint erst, wenn man an der Karte vorbeigescrollt ist.
- **Video:** nicht mehr auf der Seite. Die Dateien `assets/video/team-lacht.mp4` und `assets/poster/team-lacht.jpg` liegen noch im Ordner, werden aber nicht mehr geladen.

## Was sich in Version 5 geändert hat

- **Hero:** Video statt Illustration. Ausschnitt aus dem Reel „Goldener Boden“ (Downloads/Reels_November) ab dem Moment, in dem man lachende Gesichter sieht, 1,5-fach schneller, als 4:5-Ausschnitt ohne Logo-Einblendung. Datei: `assets/video/team-lacht.mp4` (1,4 MB). Mit Pause-Knopf, bei „Bewegung reduzieren“ kein Autoplay.
- **Raum in 3D:** Szene in Blender gebaut und mit Cycles gerendert (Tageslicht durchs Fenster, echte Materialien). Sieben Zustände, jeweils für Desktop (1920 × 1080) und Handy (1080 × 1350), über die volle Breite, beim Scrollen überblendet. Dateien: `assets/room/`. Die Blender-Szene liegt in `3d-szene/` und lässt sich jederzeit öffnen oder neu rendern (siehe „3D-Szene neu rendern“).
- **Unser Team:** Bento-Raster mit echten Fotos und einer großen pinken Kachel „seit 1999“ (seit 01.12.: Karte statt Kartenspiel-Foto, Dieter an der Akustikdecke statt Besen-Foto).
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
| `index.html`, `styles.css`, `main.js` | Stellenseite (Version 6) |
| `bewerbung.php` | Versand der Bewerbungen per E-Mail an Beate (Empfängerin, Absender, optional SMTP ganz oben einstellbar) |
| `danke.html` | Dankeseite, falls jemand ohne JavaScript abschickt |
| `impressum.html`, `datenschutz.html` | Rechtliche Seiten im gleichen Design |
| `Copydeck.md` | Alle Texte mit Begründung |
| `Zielgruppenanalyse.md` | Analyse, Personas, Quellen |
| `version-1/` bis `version-5/` | Frühere Stände zum Vergleich |
| `assets/room/` | 3D-Renderings des Raums (7 Zustände × Desktop/Handy) |
| `assets/video/team-lacht.mp4`, `assets/poster/team-lacht.jpg` | Hero-Video aus Version 5 (wird nicht mehr geladen) |
| `assets/poster/beate-lamping.jpg` | Kontaktfoto von Beate (ohne Sonnenbrille, aus dem Reel „Kartenspielen“), im Hero-Formular und im Abschluss |

## Was geprüft wurde

- Handy (390 × 844) und Desktop (1440 × 900) komplett durchgescrollt und jeden Schritt der Raum-Animation im Screenshot angesehen.
- Hero-Auftritt Bild für Bild geprüft (Farbstreifen, Team, reservierter Platz, Hund, Chips). Der winkende Arm ist von allen Gesichtern weg.
- Bewerbung mit Zeitmessung auf dem Handy: **6,4 Sekunden** vom Tap auf „In 20 Sekunden bewerben“ bis zur Erfolgsmeldung (Stoppuhr in der Karte: 5,4 Sekunden, Tippen mit 180 ms pro Zeichen).
- Weg-Karten wählen den Job vor, Esc und „Schließen“ schließen das Fenster, die Seite ist danach wieder scrollbar.
- Ohne JavaScript und mit „Bewegung reduzieren“: alle Inhalte sichtbar, der Raum steht fertig da, die Bewerbung funktioniert als normales Formular am Seitenende.
- Konsole fehlerfrei auf allen Seiten.
- Alle Texte Korrektur gelesen (u. a. „Bei uns warten ein Team … und eine Arbeit“, zwei Subjekte).

## So öffnest du die Seite

Doppelklick auf `index.html`. Falls der Mac sie in einem anderen Programm öffnet: Rechtsklick → Öffnen mit → Safari oder Chrome. Lokal (Datei, localhost, 127.0.0.1) wird der Versand nur simuliert. Mit `?echt` am Ende der Adresse wird auch lokal wirklich an `bewerbung.php` geschickt (dafür braucht es einen PHP-Server, z. B. `php -S 127.0.0.1:8766`).

## Konstanten (`main.js`, ganz oben)

- `ENDPOINT`: Adresse des Versandskripts, standardmäßig `bewerbung.php`. `SIMULATE` schaltet in der lokalen Vorschau auf simulierten Versand.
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


1. **GMX-Postfach prüfen:** Die Bewerbungen gehen an eine GMX-Adresse. Für Bewerberdaten braucht der Betrieb eigentlich einen Vertrag zur Auftragsverarbeitung mit dem Mail-Anbieter, und kostenlose Postfächer sind oft nur für private Nutzung gedacht. Bitte mit dem Kunden klären. Sauberer wäre ein Postfach auf der neuen Domain bei STRATO (dort gibt es den AV-Vertrag). Umstellen ist eine Zeile in `bewerbung.php` (`EMPFAENGER`), danach die Datenschutzerklärung (Abschnitt „Wie kommt die Bewerbung zu uns?“) anpassen.
2. **Hoster bestätigen:** Die Datenschutzerklärung nennt STRATO. Falls die Domain woanders landet, Abschnitt 3 und 4 anpassen.
3. **Rechtliche Prüfung:** Datenschutzerklärung und Impressum sind sorgfältig erstellt, aber keine Rechtsberatung. Eine kurze Prüfung durch Rechtsberatung oder Handwerkskammer vor dem Livegang ist empfehlenswert.
4. **Test auf echten Geräten:** iPhone (Safari) und Android, einmal mit echter Tastatur bewerben, Mail bei Beate prüfen.
