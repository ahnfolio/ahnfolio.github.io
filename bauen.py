#!/usr/bin/env python3
"""Baut die Webseite aus inhalt/, vorlage/ und statisch/ nach ausgabe/.

    python3 bauen.py              fertige Seite
    python3 bauen.py --vorschau   dazu vorschau/: alle Seiten in einer Datei zum Ansehen

Fassungen und Adresse stehen in seite.json, die Angaben zum Impressum in impressum.txt. Jede Datei in inhalt/ beginnt mit
Zeilen „titel:“ und „beschreibung:“, dann folgt nach einer Leerzeile der Inhalt.
Braucht nur Python, keine weiteren Pakete.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

HIER = Path(__file__).parent
SEITE = json.loads((HIER / "seite.json").read_text("utf-8"))
SEITEN = ["index", "lesepult", "hausgeschichte", "impressum"]
LUECKE = "HIER EINTRAGEN"
GITHUB = "https://github.com/ahnfolio"
WORTE = {
    "de": dict(impressum="Impressum", laden="Herunterladen", andere="English", start="Startseite", quelle="Quelltext bei GitHub", fehler="Fehler oder Wunsch melden",
               programme="Programme", mitmachen="Quelltext und Rückmeldung", fassungen="Alle Fassungen", zweck="Freie Programme für Ahnen-, Haus- und Ortsforschung.",
               lizenz="GNU General Public License, Version 3. Entstanden mit Hilfe von KI.",
               daten="Diese Seite setzt keine Cookies und zählt keine Besuche. Sie liegt bei GitHub Pages; GitHub verarbeitet beim Aufruf technische Daten wie die IP-Adresse.",
               rechner="Rechner", datei="Datei", mac="Mac, ab macOS 11", windows="Windows 10 oder 11, 64 Bit", linux="Linux, 64 Bit, Intel/AMD"),
    "en": dict(impressum="Legal notice (Impressum)", laden="Download", andere="Deutsch", start="Home", quelle="Source code on GitHub", fehler="Report a bug or an idea",
               programme="Programs", mitmachen="Source and feedback", fassungen="All versions", zweck="Free software for family, house and local history.",
               lizenz="GNU General Public License, version 3. Made with the help of AI.",
               daten="This site sets no cookies and does not count visits. It is hosted on GitHub Pages; GitHub processes technical data such as your IP address when you open it.",
               rechner="Computer", datei="File", mac="Mac, macOS 11 or later", windows="Windows 10 or 11, 64-bit", linux="Linux, 64-bit, Intel/AMD"),
}
NAMEN = {"lesepult": "Lesepult", "hausgeschichte": "Hausgeschichte"}
DATEIEN = {"mac": "-macos.dmg", "windows": "-Setup.exe", "linux": "-x86_64.AppImage"}


def adresse(sprache, seite):
    """Pfad einer Seite ab der Wurzel, ohne Schrägstrich am Anfang."""
    return ("en/" if sprache == "en" else "") + ("" if seite == "index" else seite + "/")


def datei_link(programm, system):
    return f"{GITHUB}/{programm}/releases/download/v{SEITE[programm]}/{NAMEN[programm]}{DATEIEN[system]}"


def tabelle(sprache, programme):
    w = WORTE[sprache]
    kopf = "".join(f'<th scope="col">{NAMEN[p]} {SEITE[p]}</th>' for p in programme)
    zeilen = "".join(
        f'<tr><th scope="row">{w[s]}</th>'
        + "".join(f'<td><a href="{datei_link(p, s)}">{NAMEN[p]}{DATEIEN[s]}</a></td>' for p in programme) + "</tr>"
        for s in DATEIEN)
    return f'<table class="stapel"><thead><tr><th scope="col">{w["rechner"]}</th>{kopf}</tr></thead><tbody>{zeilen}</tbody></table>'


def foto(name, breite, hoehe, alt, wurzel, eilig=False):
    return (f'<picture class="foto"><source media="(max-width:600px)" srcset="{wurzel}bilder/{name}-schmal.webp">'
            f'<img src="{wurzel}bilder/{name}.webp" width="{breite}" height="{hoehe}" alt="{html.escape(alt)}"{"" if eilig else " loading=\"lazy\""}></picture>')


def impressum():
    """Angaben aus impressum.txt als Anschrift."""
    angaben = dict(z.split(":", 1) for z in (HIER / "impressum.txt").read_text("utf-8").splitlines() if ":" in z)
    zeilen = [html.escape(angaben[f].strip()) for f in ("Name", "Straße", "Ort")]
    mail = html.escape(angaben["E-Mail"].strip())
    return f'<address>{"<br>".join(zeilen)}<br><a href="mailto:{mail}">{mail}</a></address>'


def lesen(sprache, seite):
    kopf, inhalt = (HIER / "inhalt" / sprache / f"{seite}.html").read_text("utf-8").split("\n\n", 1)
    return dict(z.split(": ", 1) for z in kopf.splitlines()), inhalt


def fuellen(text, sprache, wurzel):
    text = re.sub(r"\{\{foto (\S+) (\d+) (\d+)( eilig)? \| (.+?)\}\}",
                  lambda m: foto(m[1], m[2], m[3], m[5], wurzel, bool(m[4])), text)
    text = re.sub(r"\{\{dateien (.+?)\}\}", lambda m: tabelle(sprache, m[1].split()), text)
    text = text.replace("{{titelbild}}", (HIER / "vorlage" / f"titelbild.{sprache}.svg").read_text("utf-8"))
    text = text.replace("{{impressum}}", impressum())
    text = re.sub(r"\{\{fassung (\w+)\}\}", lambda m: SEITE[m[1]], text)
    # Verweise auf eigene Seiten: href="seite:lesepult#laden"
    return re.sub(r'href="seite:(\w+)', lambda m: f'href="{wurzel}{adresse(sprache, m[1])}', text)


def rumpf(sprache, seite, inhalt, wurzel):
    w, andere = WORTE[sprache], "en" if sprache == "de" else "de"
    farbe = " blau" if seite == "hausgeschichte" else ""
    nav = "".join(f'<a href="{wurzel}{adresse(sprache, p)}"{" aria-current=\"page\"" if p == seite else ""}>{NAMEN[p]}</a>' for p in NAMEN)
    repos = "".join(f'<li><a href="{GITHUB}/{p}">{NAMEN[p]}: {w["quelle"]}</a></li><li><a href="{GITHUB}/{p}/issues">{NAMEN[p]}: {w["fehler"]}</a></li>' for p in NAMEN)
    fassungen = "".join(f'<li><a href="{GITHUB}/{p}/releases">{NAMEN[p]}: {w["fassungen"]}</a></li>' for p in NAMEN)
    start = wurzel + adresse(sprache, "index") or "./"
    return f"""<header class="kopf{farbe}"><nav><a class="marke" href="{start}">Ahnfolio</a>{nav}<a href="{start if seite == 'impressum' else ''}#{'download' if sprache == 'en' else 'laden'}">{w['laden']}</a><a href="{(wurzel + adresse(andere, seite)) or './'}" hreflang="{andere}" lang="{andere}">{w['andere']}</a></nav></header>
<main>
{fuellen(inhalt, sprache, wurzel)}
</main>
<footer class="band fuss{farbe}"><div class="spalten"><div><h2 style="font-size:24px">Ahnfolio</h2><p>{w['zweck']}</p><p>© 2026 Joberndo. {w['lizenz']}</p></div>
<div><h3>{w['programme']}</h3><ul>{"".join(f'<li><a href="{wurzel}{adresse(sprache, p)}">{NAMEN[p]}</a></li>' for p in NAMEN)}{fassungen}</ul></div>
<div><h3>{w['mitmachen']}</h3><ul>{repos}</ul></div></div><p style="margin-top:32px"><a href="{wurzel}{adresse(sprache, "impressum")}">{w['impressum']}</a></p><p style="font-size:15px">{w['daten']}</p></footer>"""


def seite_bauen(sprache, seite):
    kopf, inhalt = lesen(sprache, seite)
    pfad = adresse(sprache, seite)
    wurzel = "../" * pfad.count("/")
    basis = SEITE["adresse"].rstrip("/") + "/"
    sprachen = "".join(f'<link rel="alternate" hreflang="{s}" href="{basis}{adresse(s, seite)}">\n' for s in WORTE)
    if seite not in NAMEN:
        daten = {"@type": "WebSite", "name": "Ahnfolio", "url": basis + pfad, "inLanguage": sprache, "description": kopf["beschreibung"]}
    else:
        daten = {"@type": "SoftwareApplication", "name": NAMEN[seite], "description": kopf["beschreibung"], "url": basis + pfad,
                 "applicationCategory": "UtilitiesApplication", "operatingSystem": "macOS 11+, Windows 10+, Linux", "softwareVersion": SEITE[seite],
                 "downloadUrl": f"{GITHUB}/{seite}/releases", "license": "https://www.gnu.org/licenses/gpl-3.0.html",
                 "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}
    bild = basis + "bilder/vorschau.png"
    titel, text = html.escape(kopf["titel"]), html.escape(kopf["beschreibung"])
    return f"""<!DOCTYPE html>
<html lang="{sprache}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{text}">
{'<meta name="robots" content="noindex">' if seite == "impressum" else ""}
<link rel="canonical" href="{basis}{pfad}">
{sprachen}<link rel="alternate" hreflang="x-default" href="{basis}{adresse('en', seite)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Ahnfolio">
<meta property="og:title" content="{titel}"><meta property="og:description" content="{text}">
<meta property="og:url" content="{basis}{pfad}"><meta property="og:image" content="{bild}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{wurzel}symbol.svg" type="image/svg+xml">
<link rel="stylesheet" href="{wurzel}stil.css">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", **daten}, ensure_ascii=False)}</script>
</head>
<body>
{rumpf(sprache, seite, inhalt, wurzel)}
</body>
</html>
"""


def vorschau():
    """Alle Seiten in einer Datei, umgeschaltet über den Anker, für die Ansicht vor der Veröffentlichung."""
    ziel = HIER / "vorschau"
    shutil.rmtree(ziel, ignore_errors=True)
    shutil.copytree(HIER / "statisch", ziel)
    teile = []
    for sprache in WORTE:
        for seite in SEITEN:
            kennung = f"{sprache}-{seite}"
            text = rumpf(sprache, seite, lesen(sprache, seite)[1], "")
            def verweis(m):
                ziel_pfad, _, anker = m[1].partition("#")
                if ziel_pfad.startswith(("http", "mailto:")):
                    return m[0]
                k = kennung
                if ziel_pfad:
                    s = "en" if ziel_pfad.startswith("en/") else "de"
                    k = f"{s}-{ziel_pfad.removeprefix('en/').strip('./') or 'index'}"
                return f'href="#{k}{"-" + anker if anker else ""}"'
            text = re.sub(r'href="([^"]*)"', verweis, text)
            text = re.sub(r' id="(?!pg")([^"]+)"', rf' id="{kennung}-\1"', text)
            teile.append(f'<div class="ansicht" id="{kennung}" lang="{sprache}"{"" if kennung == "de-index" else " hidden"}>{text}</div>')
    (ziel / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Webseite Ahnfolio</title>
<meta name="claude:search" content="Entwurf einer zweisprachigen Webseite für die Programme Lesepult und Hausgeschichte: Startseite und je eine Seite pro Programm, mit Links zum Herunterladen. Draft website, landing page, German and English.">
<meta name="viewport" content="width=device-width, initial-scale=1"><link rel="stylesheet" href="stil.css"><style>[hidden]{{display:none}}</style></head><body>
{"".join(teile)}
<script>{{
const zeigen = () => {{
  const ziel = document.getElementById(location.hash.slice(1) || 'de-index') || document.getElementById('de-index');
  const ansicht = ziel.closest('.ansicht');
  for (const a of document.querySelectorAll('.ansicht')) a.hidden = a !== ansicht;
  document.documentElement.lang = ansicht.lang;
  if (ziel === ansicht) scrollTo(0, 0); else ziel.scrollIntoView();
}};
addEventListener('hashchange', zeigen); zeigen();
}}</script></body></html>
""", "utf-8")


def main():
    if LUECKE in (HIER / "impressum.txt").read_text("utf-8") and "--vorschau" not in sys.argv:
        sys.exit("impressum.txt ist noch nicht ausgefüllt.")
    ziel = HIER / "ausgabe"
    shutil.rmtree(ziel, ignore_errors=True)
    shutil.copytree(HIER / "statisch", ziel)
    basis = SEITE["adresse"].rstrip("/") + "/"
    orte = []
    for sprache in WORTE:
        for seite in SEITEN:
            datei = ziel / adresse(sprache, seite) / "index.html"
            datei.parent.mkdir(parents=True, exist_ok=True)
            datei.write_text(seite_bauen(sprache, seite), "utf-8")
            if seite != "impressum":
                orte.append(f"<url><loc>{basis}{adresse(sprache, seite)}</loc></url>")
    (ziel / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(orte) + "\n</urlset>\n", "utf-8")
    (ziel / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {basis}sitemap.xml\n", "utf-8")
    (ziel / ".nojekyll").touch()
    if "--vorschau" in sys.argv:
        vorschau()


main()
