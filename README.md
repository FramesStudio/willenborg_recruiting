# Recruiting-Landingpage Maler Willenborg

Stellenseite für die Maler Willenborg GmbH in Dinklage, mit Schnellbewerbung in unter 20 Sekunden. Gebaut von Frames Studio.

Statische Seite (HTML, CSS, JavaScript) ohne externe Dienste. Die Bewerbungen schickt `bewerbung.php` per E-Mail an Beate Lamping.

## Ansehen

- Ohne Server: `index.html` im Browser öffnen. Der Versand wird dabei nur simuliert.
- Mit PHP (wie später auf dem Server): `php -S 127.0.0.1:8766` im Projektordner starten und http://127.0.0.1:8766/index.html öffnen. Mit `?echt` am Ende der Adresse wird auch lokal wirklich an `bewerbung.php` geschickt.

## Wichtige Dateien

| Datei / Ordner | Inhalt |
|---|---|
| `index.html`, `styles.css`, `main.js` | Die Stellenseite |
| `bewerbung.php` | Versand der Bewerbungen per E-Mail (Empfängerin und Einstellungen oben in der Datei) |
| `danke.html` | Dankeseite für Bewerbungen ohne JavaScript |
| `impressum.html`, `datenschutz.html` | Rechtliche Seiten |
| `assets/` | Schriften, Logo, Fotos, 3D-Renderings des Raums |
| `3d-szene/` | Blender-Szene und Skripte für die Raum-Renderings |
| `werkzeuge/karte.py` | Erzeugt die SVG-Karte „Zusammen zur Baustelle“ aus echten Koordinaten |
| `UEBERGABE.md` | Stand, Livegang bei STRATO, offene Punkte |
| `Copydeck.md`, `Zielgruppenanalyse.md`, `BRIEFING.md` | Texte mit Begründung, Analyse, ursprüngliches Briefing |
| `version-1/` bis `version-5/` | Frühere Stände zum Vergleich (nur lokal, nicht im Repo) |

## Livegang

Schritt für Schritt in `UEBERGABE.md` unter „So geht die Seite bei STRATO online“.

**Achtung:** Falls in `bewerbung.php` ein SMTP-Passwort eingetragen wird, diese Änderung nicht hier einchecken.
