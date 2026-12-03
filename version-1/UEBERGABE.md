# Übergabe: Recruiting-Landingpage Maler Willenborg

Stand: 24.11.2026

## Hauptidee in einem Satz

Eine Farbrolle in Pink und Grün streicht die Seite Szene für Szene ein: Die echten Baustellen-Clips werden beim Scrollen frisch aufgerollt, typische Job-Ärgernisse kleben als Abklebeband über den Antworten und werden abgezogen, die Farbtonkarte fächert die Fakten auf, und nach dem Absenden rollen Pink und Grün über die Bewerbung.

## Dateien

| Datei | Inhalt |
|---|---|
| `Zielgruppenanalyse.md` | 4 Segmente, 4 Personas, Region, Mediennutzung, Einwände, Trigger, Quellen |
| `Copydeck.md` | Alle Texte der Seite mit Begründung aus der Analyse |
| `index.html` | Seite (öffnet per Doppelklick, ohne Server, ohne CDN) |
| `styles.css` | Gestaltung, Tokens oben (Farben, Easing) |
| `main.js` | Scroll-Effekte, Videos, Schnellbewerbung; Konstanten oben |
| `assets/` | Clips, Poster, Logo, Poppins (lokal) |

## Was geprüft wurde

- **Handy (390 × 844) und Desktop (1440 × 900)** komplett durchgescrollt, Screenshots angesehen, auch mit „Bewegung reduzieren“: Alles ist sichtbar, Videos starten dann nicht automatisch und haben einen Play-Knopf.
- **Bewerbung mit Zeitmessung** (Handy, Touch): Tap auf „In 20 Sekunden bewerben“ → Malerin / Maler → Ein paar Jahre → Vorname und Handynummer tippen (180 ms pro Zeichen) → Abschicken. **7,2 Sekunden** vom ersten Tap bis zur Erfolgsmeldung, die Stoppuhr in der Karte zeigte 5,4 Sekunden. Nach Schritt 2 springt der Cursor direkt in das Vornamenfeld.
- Weg-Karten wählen den Job vor und springen zu Schritt 2. Tastaturbedienung mit „Weiter“, Fehlermeldungen bei leeren Feldern und der Erfolgszustand funktionieren.
- **Konsole fehlerfrei** in allen Läufen (Handy, Desktop, reduzierte Bewegung, Formular). Schriften laden lokal auch per Doppelklick (file://).
- Eine h1, Touch-Ziele mindestens 44 px, sichtbarer Fokus, Sprunglink zur Bewerbung, Kontraste mindestens 4,5:1 für Text (Weiß auf CI-Pink 5,5:1; für kleine Schrift auf Grün wird ein abgedunkeltes CI-Grün `#01804F` genutzt, 5,0:1).
- Alle Texte Korrektur gelesen. Seite und Copydeck sind auf demselben Stand.

## Konstanten zum Anpassen

- `main.js` → `ENDPOINT`: echte Empfänger-URL (POST, JSON mit job, erfahrung, vorname, telefon, whatsapp, quelle, zeitpunkt). Solange dort keine http(s)-Adresse steht, wird der Versand nur simuliert.
- `main.js` → `RANGE`: wann die Rolle, das Klebeband und der Farbfächer fertig sind (Anteil der Fensterhöhe).
- `main.js` → `LERP` (Glättung), `AUTO_ADVANCE_MS` (Pause nach Tap auf eine Kachel).
- `styles.css` → `:root`: Farben, Easing `--ease`.

## Offene Platzhalter (alle auf der Seite gelb markiert)

1. Arbeitszeiten (im Abschnitt „Kennst du das?“ und in der Farbtonkarte)
2. Rückmeldefrist, z. B. „innerhalb von 48 Stunden“ (Abklebeband, Erfolgsmeldung, FAQ)
3. Zitat der Chefin und ihr Name
4. Einsatzgebiet (Baustellen-Abschnitt und FAQ)
5. Farbtonkarte: Gehalt, Arbeitszeit, Urlaub, Vertrag, Anfahrt, Kleidung und Werkzeug, Weiterbildung
6. Teilzeit (FAQ)
7. WhatsApp-Nummer und Telefonnummer (unter dem Formular)
8. Adresse (Straße, Hausnummer, PLZ), Telefon, E-Mail (Footer)
9. Links zu Impressum und Datenschutzerklärung (Footer und Datenschutzhinweis am Formular)

## Vom Kunden zu bestätigen (keine Platzhalter, aber Aussagen über den Betrieb)

- Werden wirklich alle vier Wege gesucht: Gesellen, Quereinsteiger/Helfer, Azubis, Wiedereinstieg?
- „Bei uns wird erklärt, nicht gebrüllt.“ und „Mein Deutsch ist nicht perfekt. Ist das ein Problem? Nein.“
- „Dein jetziger Chef erfährt davon nichts.“
- Ablauf nach der Bewerbung: Anruf, kurzes Telefonat, Kennenlernen im Betrieb oder auf der Baustelle.
- Namensnennung von Tina im Text und Zeigen aller Personen in den Clips (Einverständnis).
- Website-Adresse malerwillenborg.de (aus dem Reel, nicht verifiziert).

## Was für den Livegang fehlt

1. **Platzhalter füllen** (Liste oben) und die Zeile „Diese Angaben ergänzen wir gerade. Frag uns gern direkt.“ in der Farbtonkarte entfernen.
2. **Formular-Backend:** Endpunkt (z. B. eigenes Skript, Formular-Dienst mit Server in der EU oder Bewerbermanagement), Benachrichtigung an den Betrieb per E-Mail oder WhatsApp, Spam-Schutz (Honeypot oder serverseitige Prüfung). Ohne Backend ist die Seite nur ein Prototyp.
3. **Rechtliches:** Impressum und Datenschutzerklärung verlinken. Die Datenschutzerklärung muss die Verarbeitung von Bewerberdaten abdecken (Zweck, Speicherdauer, Empfänger, ggf. Auftragsverarbeiter). Bei WhatsApp-Kontakt auf die Datenübermittlung hinweisen. Rechtliche Prüfung durch den Kunden bzw. seine Beratung.
4. **Tracking und Consent:** Die Seite setzt aktuell keine Cookies und lädt nichts von Dritten. Wer Meta-Pixel oder TikTok-Pixel für Anzeigen nutzen will, braucht ein Consent-Banner.
5. **Hosting:** Alle Dateien liegen relativ. Für schnellere Videos auf einem Server mit HTTP/2 und Caching ausliefern. Optional: Clips zusätzlich als WebM/AV1 anbieten.
6. **Vorschaubild für WhatsApp/Facebook:** `og:image` mit absoluter URL nach dem Hosting eintragen (derzeit relativ) und am besten ein eigenes 1200 × 630-Bild mit Logo gestalten.
7. **Erfolgsmessung:** Klicks auf den Bewerben-Button, Schritt-Abbrüche und abgeschickte Bewerbungen auswerten (datenschutzfreundliches Analyse-Tool), um die Analyse aus `Zielgruppenanalyse.md` mit echten Zahlen zu prüfen.
8. **Test auf echten Geräten:** iPhone (Safari) und ein Android-Gerät, einmal mit echter Tastatur bewerben.
