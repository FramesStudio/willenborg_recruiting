# Übergabe: Recruiting-Landingpage Maler Willenborg · Version 2

Stand: 26.11.2026 · Version 1 (mit Videos) liegt unverändert in `version-1/`.

## Hauptidee in einem Satz

Beim Scrollen entsteht ein Raum: Er wird abgeklebt, gespachtelt, in Willenborg-Pink gestrichen, tapeziert, mit Boden ausgelegt und am Ende ist das Klebeband ab und das Licht an. Dazu kommt im Hero ein Farbfächer in den CI-Farben, der sich beim Laden öffnet.

## Was sich gegenüber Version 1 geändert hat

- Alle Videos sind raus, die Chefin ist nicht mehr das Gesicht der Seite.
- Aufgeräumter Aufbau mit acht klaren Abschnitten: Hero, Das Wichtigste vorab, Wen wir suchen, Arbeitsalltag (Raum-Animation), Team, Ablauf, Fragen und Antworten, Abschluss.
- Die Bewerbung öffnet sich mit einem Tap als Fenster über der Seite (auf dem Handy von unten), ohne Scrollen. Die Weg-Karten wählen den Job direkt vor.
- 24 Fragen in vier Themen (Bewerbung, Geld und Zeit, Arbeitsalltag, Ausbildung) beantworten alles, was ein Bewerber wissen will. Unbekannte Antworten sind Platzhalter.
- Platzhalter sind kürzer und ruhiger gestaltet, aber weiterhin gelb markiert.

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html`, `styles.css`, `main.js` | Version 2 der Seite |
| `Copydeck.md` | Alle Texte von Version 2 mit Begründung |
| `Zielgruppenanalyse.md` | Analyse, Personas, Quellen; Nachtrag 10a zu Version 2 |
| `version-1/` | Erste Version mit Videos (zum Vergleich) |
| `assets/` | Logo und Schriften (die Videos werden in Version 2 nicht mehr genutzt) |

## So öffnest du die Seite

Doppelklick auf `index.html` öffnet sie im Standardbrowser. Falls der Mac sie stattdessen in einem anderen Programm öffnet: Rechtsklick auf `index.html` → Öffnen mit → Safari oder Chrome.

## Was geprüft wurde

- Handy (390 × 844) und Desktop (1440 × 900) komplett durchgescrollt und Screenshots angesehen.
- Bewerbung mit Zeitmessung auf dem Handy: Tap auf „In 20 Sekunden bewerben“, Malerin / Maler, Ein paar Jahre, Vorname und Handynummer tippen (180 ms pro Zeichen), Abschicken. **6,3 Sekunden** bis zur Erfolgsmeldung, die Stoppuhr zeigte 5,4 Sekunden. Nach Schritt 2 springt der Cursor direkt ins Vornamenfeld.
- Weg-Karten wählen den Job vor, Esc und „Schließen“ schließen das Fenster, danach ist die Seite wieder scrollbar.
- Ohne JavaScript: Die Bewerbung steht als normaler Abschnitt am Seitenende, der Raum ist fertig gezeichnet, alle Texte und alle FAQ-Antworten sind sichtbar.
- Mit „Bewegung reduzieren“: keine Animationen, der fertige Raum und alle sechs Schritte stehen als Liste da.
- Konsole fehlerfrei in allen Läufen. Schriften laden lokal.
- Eine h1, Touch-Ziele mindestens 44 px, sichtbarer Fokus, FAQ-Reiter per Pfeiltasten bedienbar, Kontraste mindestens 4,5:1 für Text.

## Konstanten zum Anpassen (`main.js`, ganz oben)

- `ENDPOINT`: echte Empfänger-URL (POST, JSON mit job, erfahrung, vorname, telefon, whatsapp, quelle, zeitpunkt). Ohne http(s)-Adresse wird der Versand nur simuliert.
- `ROOM_END`, `ROLLER_WAVES`, `ROLLER_AMP`: Tempo der Raum-Animation und Bewegung der Farbrolle.
- `LERP`, `AUTO_ADVANCE_MS`: Glättung beim Scrollen, Pause nach Tap auf eine Kachel.
- Scrolllänge der Raum-Animation: `--step-h` in `styles.css` (Handy 46vh, Desktop 60vh pro Schritt).

## Offene Platzhalter

Alle stehen im Code als `<span class="ph">[…]</span>`. Suche nach `class="ph"` findet jeden.

1. Einsatzgebiet (Fakten, FAQ)
2. Gehalt bzw. Stundenlohn je Job (Fakten, FAQ)
3. Arbeitszeiten (Fakten, FAQ)
4. Urlaubstage (Fakten, FAQ)
5. Vertrag: befristet oder unbefristet, Voll- oder Teilzeit (Fakten, FAQ)
6. Start, z. B. ab sofort (Fakten)
7. Rückmeldefrist (Fakten, Ablauf, FAQ, Erfolgsmeldung)
8. Ort des Kennenlernens (Ablauf, FAQ, Erfolgsmeldung)
9. FAQ: Probearbeiten, Überstunden, Teilzeit, Anfahrt, Führerschein, Arbeitskleidung und Werkzeug, Einarbeitung, Weiterbildung
10. FAQ Ausbildung: Anforderungen, Vergütung je Lehrjahr, Berufsschule, Praktikum, Ausbildungsbeginn
11. WhatsApp-Nummer und Telefonnummer (Abschluss)
12. Adresse, Telefon, E-Mail, Links zu Impressum und Datenschutz (Footer und Datenschutzhinweis im Formular)

## Vom Kunden zu bestätigen

- Werden alle vier Wege gesucht (Gesellen, Quereinsteiger/Helfer, Azubis, Wiedereinstieg)?
- „Wir arbeiten dich ein.“ (Quereinstieg)
- „Mein Deutsch ist nicht perfekt. Ist das ein Problem? Nein.“
- „Dein jetziger Chef erfährt davon nichts.“
- „Chefin und Chef packen selbst mit an.“
- Ablauf nach der Bewerbung: Anruf, Telefonat, Kennenlernen.
- Website-Adresse malerwillenborg.de (aus dem Reel, nicht verifiziert).

## Was für den Livegang fehlt

1. Platzhalter füllen (Liste oben).
2. Formular-Backend: Endpunkt, Benachrichtigung an den Betrieb, Spam-Schutz. Ohne Backend ist die Seite nur ein Prototyp.
3. Impressum und Datenschutzerklärung verlinken, Datenschutzerklärung für Bewerberdaten (und ggf. WhatsApp) ergänzen, rechtlich prüfen lassen.
4. Für Meta- oder TikTok-Pixel ein Consent-Banner. Die Seite setzt derzeit keine Cookies und lädt nichts von Dritten.
5. Hosting, dann `og:image` mit absoluter URL und einem eigenen Vorschaubild (1200 × 630) ergänzen.
6. Test auf echten Geräten (iPhone mit Safari, ein Android-Gerät), einmal mit echter Tastatur bewerben.
