# -*- coding: utf-8 -*-
"""Schwarz-Weiß-Fassung aller Tafeln (spart Druckerfarbe).

Nimmt die fertigen Sammel-HTML-Dateien aus ausgabe/html und baut daraus PDFs in ausgabe/pdf_sw/.
Die Schrift bleibt scharf (Text bleibt Text): Alle Farbwerte werden in Grautöne umgerechnet,
bunte Hintergründe werden weiß, Emoji-Bilder grau. Silbenfarben und Rot/Blau bei Mathe:
Blau wird schwarz, Rot hellgrau, damit man sie weiter unterscheiden kann.
Aufruf:  python generator/build_sw.py      (vorher build.py, build_saetze.py, build_schule.py, build_mathe.py)
"""
import colorsys
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as b  # noqa: E402

HTML = b.ROOT / "ausgabe" / "html"
OUT = b.ROOT / "ausgabe" / "pdf_sw"
QUELLEN = {  # Ziel-PDF: HTML-Datei
    "0_ALLE_Tafeln": "0_ALLE_Tafeln.html", "1_ABC_Poster": "1_ABC_Poster.html",
    "2_Buchstaben_A-Z": "2_Buchstaben_A-Z.html", "3_Woerter": "3_Woerter.html", "4_Namen": "4_Namen.html",
    "5_Saetze_1-100": "5_Saetze_1-100.html", "6_Schul-Leseblaetter": "schule_alle.html",
    "7_Satz-Blaetter": "7_Satz-Blaetter.html", "8_Geschichten": "8_Geschichten.html",
    "M0_ALLE_Mathe": "mathe/M0_ALLE_Mathe.html", "M1_Zahlen-Poster": "mathe/M1_Zahlen-Poster.html",
    "M2_Zahlen_0-10": "mathe/M2_Zahlen_0-10.html", "M3_Zahlenhaeuser": "mathe/M3_Zahlenhaeuser.html",
    "M4_Plus_Minus_bis_10": "mathe/M4_Plus_Minus_bis_10.html", "M5_Groesser_Kleiner": "mathe/M5_Groesser_Kleiner.html",
}
FEST = {"1d4ed8": "111111", "dc2626": "8c8c8c",   # Silben blau/rot
        "3a7bd5": "111111", "e63946": "8c8c8c"}   # Mathe blau/rot (auch Rahmenfarben)
EXTRA = """
.emoji { filter: grayscale(1); }
.page[style] { --bg: #ffffff !important; }
.szene .hg { filter: grayscale(1) brightness(1.12); }
.szene .ding .emoji, .szene .ding svg { filter: grayscale(1) !important; }
"""


def grau(m):
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    h = h.lower()
    if h in FEST:
        return "#" + FEST[h]
    r, g, bb = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, light, sat = colorsys.rgb_to_hls(r, g, bb)
    lum = .299 * r + .587 * g + .114 * bb
    if sat > .15 and light > .8:       # Pastell-Hintergrund -> weiß
        v = 1.0
    elif sat > .3:                     # kräftige Farbe -> dunkelgrau, damit es gut lesbar bleibt
        v = .18 + .25 * lum
    else:                              # Grau/Schwarz/Weiß: Helligkeit behalten
        v = lum
    x = round(v * 255)
    return f"#{x:02x}{x:02x}{x:02x}"


def schwarzweiss(html):
    # Szenen-Hintergründe (Geschichten) nicht umfärben, nur per Filter grau machen
    teile = re.split(r'(<svg class="hg".*?</svg>)', html, flags=re.S)
    html = "".join(t if t.startswith('<svg class="hg"') else
                   re.sub(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F])", grau, t) for t in teile)
    return html.replace("</style>", EXTRA + "</style>", 1)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.pdf"):
        f.unlink()
    tmp = HTML / "sw"
    tmp.mkdir(exist_ok=True)
    for ziel, quelle in QUELLEN.items():
        src = HTML / quelle
        f = tmp / f"{ziel}_SW.html"
        f.write_text(schwarzweiss(src.read_text(encoding="utf-8")), encoding="utf-8")
        b.run([f"--print-to-pdf={OUT / (ziel + '_SW.pdf')}", f.as_uri()])
        print("PDF:", ziel, flush=True)


if __name__ == "__main__":
    main()
