# Webseite Ahnfolio

Seite für Lesepult und Hausgeschichte, Deutsch und Englisch.

- Texte ändern: `inhalt/de/` und `inhalt/en/`
- Neue Fassung eines Programms: Nummer in `seite.json` ändern
- Impressum: Angaben in `impressum.txt`. Solange dort „HIER EINTRAGEN“ steht, wird nichts veröffentlicht
- Veröffentlichen: geschieht bei jeder Änderung auf `main` von selbst (`.github/workflows/veroeffentlichen.yml`)
- Bauen: `python3 bauen.py` schreibt die fertige Seite nach `ausgabe/`
- Ansehen vor dem Veröffentlichen: `python3 bauen.py --vorschau` legt dazu alle Seiten in eine Datei unter `vorschau/`

Die Bilder zeigen erfundene Daten: Lesepult 0.9.0 mit dem Beispiel Haselbronn (deutsch und englisch, `-en`), Hausgeschichte aus der README des Programms. Schrift: IBM Plex Sans (SIL Open Font License, `statisch/schriften/OFL.txt`).
