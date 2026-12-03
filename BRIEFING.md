# Briefing: Recruiting-Landingpage Maler Willenborg

Auftraggeber: Nils (Frames Studio), Kunde: Malerbetrieb Willenborg („Maler Willenborg“), Dinklage (Oldenburger Münsterland).
Sprache aller Texte: Deutsch, Du-Ansprache.

## Wunsch von Nils (Originalton, sinngemäß)
- Extrem starke, hoch konvertierende Recruiting-Landingpage mit thematisch passendem Motion Design, Grafiken, Animationen und Übergängen.
- In den Farben von Maler Willenborg, Branding und CI überall.
- Für Bewerber extrem einfach, UX ein Meisterwerk, immersiv, sehr hoher WOW-Faktor. Gefühl: „Da muss ich mich unbedingt bewerben!“
- **Bewerbung in unter 20 Sekunden abschickbar.**
- **Reihenfolge:** 1) Ausführliche Zielgruppenanalyse als eigenes Dokument (wer, Alter, was wollen sie, worauf haben sie keinen Bock, was nervt sie, was wünschen sie sich insgeheim, Visionen, welche Art Job), 2) daraus die Copies ableiten, 3) Seite bauen.
- Vor Abgabe alles genau prüfen: korrekte Grammatik und Zeichensetzung, nichts Comicartiges.

## Marke / CI
- Pink `#CF0162`, Grün `#029961`, dazu Weiß und ein dunkles Anthrazit (Arbeitskleidung ist weiß/grau mit dunkelgrauen Einsätzen).
- Schrift: Poppins (500–900), Headlines Poppins ExtraBold/Black. TTFs liegen in `assets/fonts/` (lokal einbinden, kein Google-Fonts-CDN).
- Logo: `assets/logo.png` (MW-Monogramm, Pink + Grün, freigestellt).
- Bewährter Look aus den Reels: Schlüsselwort weiß auf pinkem Balken, weiße Boxen pro Zeile mit dunkler Schrift, Pill-Labels in Pink/Grün, dünne pinke Unterstreichung. Kein Comic-Look (keine dicken Outlines, kein Bounce/Pop-Kitsch).
- Tonalität aus den eigenen Reels: bodenständig, humorvoll, ehrlich, Team-Gefühl („Handwerk hat immer noch goldenen Boden“, Handwerkersprüche, Kartenspielen in der Pause, „Wenn um 16 Uhr Feierabend ist …“, Bürohund im Körbchen). Die Chefin (blond, Brille) erklärt auf Baustellen selbst.

## Bekannte Fakten (nur diese als Fakten verwenden)
- Standort Dinklage; Großbaustelle Neubau Altenheim in Essen (Oldenburg); auch Privatkunden (Renovierung, Streichen).
- Leistungen aus dem Material: Streichen, Abkleben/Abdecken, Spachteln, Schleifen, Tapezieren, Farbe spritzen (Airless), Akustikdecke/Akustikputz, Bodenbelagsarbeiten.
- Team: Chefin, Chef, Kollegin Tina, weitere Kolleginnen und Kollegen; gemischtes Team, viele Frauen im Team.
- Website laut Reel: malerwillenborg.de (nicht verifiziert).
- Alles andere (Gehalt, Urlaubstage, Arbeitszeiten, Firmenwagen, Telefonnummer, Adresse, Gründungsjahr, Anzahl Mitarbeiter, Kundenstimmen) ist NICHT bekannt: als sichtbaren, leicht ersetzbaren `[PLATZHALTER]` markieren und in der Übergabe auflisten. Nichts erfinden.

## Material in `assets/`
Alle Clips 720 px breit, Hochformat 9:16, ohne Ton, H.264, je < 1,4 MB, mit Poster-JPG gleichen Namens in `assets/poster/`.
| Datei | Inhalt |
|---|---|
| team-kommt.mp4 | Team läuft mit Eimern, Leiter, Material auf die Kamera zu (stark für Hero) |
| chefin-bus.mp4 | Chefin vor dem Firmenbus mit MW-Logo, Hände in den Hüften |
| baustelle.mp4 | Großbaustelle Neubau Altenheim, Totale |
| farbe-spritzen.mp4 | Kollege spritzt Wand mit Airless-Gerät |
| mw-ruecken.mp4 | Rückenansicht Arbeitsshirt „Maler Willenborg Dinklage“ mit Logo |
| akustikdecke.mp4 | Chefin auf der Leiter, Decke, gelbes Abklebeband, Folie |
| anruehren.mp4 | Chefin rührt Material im gelben Eimer an |
| streichen-leiter.mp4 | Tina auf der Leiter beim Abkleben/Streichen, Raum unter Folie |
| tapezieren.mp4 | Chefin tapeziert im Neubau |
| team-pause.mp4 | Drei aus dem Team sitzen auf Eimern und spielen Karten (Pause) |
| chef-besen.mp4 | Chef mit Besen, Bürohund im Körbchen (Humor) |

## Anforderungen Seite
- Mobile first (die Zielgruppe kommt fast nur übers Handy, z. B. aus Instagram/TikTok/Facebook-Ads), Desktop trotzdem stark.
- Eine Hauptidee, die alles trägt (z. B. Farbe/Pinselstrich in Pink und Grün, der durch die Seite führt und Szenen „einstreicht“, Abklebeband als Gestaltungselement, Farbrolle als Scroll-Indikator). Die Welt bewegt sich, die Typo steht.
- Echtes Videomaterial aus `assets/` nutzen, keine Stockbilder.
- Bewerbung: Schnellbewerbung ohne Anschreiben, ohne Lebenslauf. Max. 3–4 Tap-Schritte (z. B. Job wählen → Erfahrung wählen → Vorname + Handynummer → Absenden), große Touch-Ziele, Fortschrittsanzeige, Stoppuhr/„unter 20 Sekunden“-Versprechen sichtbar, Erfolgsanimation in Markenfarben. Sticky Bewerben-Button auf Mobile. Alternativ WhatsApp-Kontakt als `[PLATZHALTER]`-Link.
- Formular-Versand: im Prototyp clientseitig simulieren, Endpunkt als Konstante `[PLATZHALTER]`; Datenschutzhinweis am Formular, Impressum/Datenschutz im Footer als Platzhalter-Links.
- `prefers-reduced-motion` respektieren, Inhalte nie unsichtbar lassen, Kontrast ≥ 4,5:1, Touch-Ziele ≥ 44 px, eine h1, Fokus sichtbar.
- Vor Abgabe im Browser auf Handybreite (390 px) und Desktop komplett durchscrollen, Bewerbung einmal mit Stoppuhr durchklicken, Konsole fehlerfrei, alle Texte auf Rechtschreibung, Grammatik und Zeichensetzung prüfen.

## Abgabe (alles in diesem Ordner)
- `Zielgruppenanalyse.md` (ausführlich, mit Personas)
- `Copydeck.md` (alle Texte der Seite, jeweils mit Begründung aus der Analyse)
- `index.html` (+ ggf. `styles.css`, `main.js`), öffnet lokal per Doppelklick
- `UEBERGABE.md`: Hauptidee in einem Satz, offene Platzhalter, was für den Livegang fehlt
