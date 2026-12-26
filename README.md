# Webseite Ahnfolio

Seite für Lesepult und Hausgeschichte, Deutsch und Englisch.

- Texte ändern: `inhalt/de/` und `inhalt/en/`
- Neue Fassung eines Programms: Nummer in `seite.json` ändern
- Impressum: Angaben in `impressum.txt`. Solange dort „HIER EINTRAGEN“ steht, wird nichts veröffentlicht
- Veröffentlichen: geschieht bei jeder Änderung auf `main` von selbst (`.github/workflows/veroeffentlichen.yml`)
- Bauen: `python3 bauen.py` schreibt die fertige Seite nach `ausgabe/`
- Ansehen vor dem Veröffentlichen: `python3 bauen.py --vorschau` legt dazu alle Seiten in eine Datei unter `vorschau/`

Die Bilder stammen aus den README beider Programme und zeigen erfundene Daten. Schrift: IBM Plex Sans (SIL Open Font License, `statisch/schriften/OFL.txt`).
