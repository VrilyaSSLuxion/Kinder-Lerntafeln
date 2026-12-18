# -*- coding: utf-8 -*-
"""Übungsblätter im Stil der Schul-Leseblätter (schwarz/weiß zum Markieren).

Nur Buchstaben, die die Kinder schon kennen: M L S W + A E I O U
(dazu die Merkwörter "ich", "ist", "ein", wie in der Schule).
Aufruf:  python generator/build_schule.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build import run, ROOT  # noqa: E402

OUT_HTML = ROOT / "ausgabe" / "html"
OUT_PDF = ROOT / "ausgabe" / "pdf"
OUT_PNG = ROOT / "ausgabe" / "vorschau_schule"

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Comic Sans MS', sans-serif; color: #222;
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; padding: 10mm 12mm; position: relative; overflow: hidden;
        page-break-after: always; display: flex; flex-direction: column; }
.hdr { display: flex; justify-content: space-between; align-items: center; background: #eee;
       border-radius: 3mm; padding: 2mm 5mm; font-size: 6mm; }
.hdr .big { font-size: 10mm; font-weight: 700; background: #fff; border-radius: 2mm; padding: 0 5mm; }
.hdr .line { display: inline-block; width: 50mm; border-bottom: .4mm solid #444; height: 6mm; vertical-align: bottom; }
/* Leseliste */
.houses { display: grid; grid-template-columns: 22mm repeat(4, 1fr); }
.houses svg { width: 100%; height: 26mm; display: block; }
table.list { width: 100%; border-collapse: collapse; font-size: 9.2mm; }
table.list td { border: .35mm solid #999; text-align: center; height: 14.2mm; }
table.list td:first-child { width: 22mm; }
table.list tr:first-child td { border-top: 1.2mm double #444; }
/* Leseblatt */
.syl { border-collapse: collapse; margin-top: 4mm; }
.syl td { border: .4mm solid #444; width: 17mm; height: 10mm; text-align: center; font-size: 7mm; }
.row { display: flex; gap: 6mm; margin-top: 5mm; }
.cols { display: flex; gap: 4mm; flex: 1; }
.col { border: .6mm solid #333; flex: 1; padding: 2mm 3mm; font-size: 7mm; line-height: 1.55; }
.col span { margin-right: 2.5mm; }
.rocket { width: 34mm; height: 88mm; }
.row { align-items: flex-start; }
.cols { align-items: flex-start; }
.sent { margin-top: 3mm; display: grid; grid-template-columns: 1fr 1fr; column-gap: 10mm;
        row-gap: 2mm; font-size: 7.2mm; }
.ladder { margin-top: auto; }
.ladder .t { font-size: 4.5mm; border: .4mm solid #444; border-bottom: none; display: inline-block;
             padding: 0 3mm; border-radius: 1.5mm 1.5mm 0 0; }
.stars { text-align: center; color: #bbb; font-size: 5mm; letter-spacing: 1mm; margin-top: 4mm; }
"""


def house(n_stars):
    # Haus mit Dach und n Sternen (gelb), eigene Zeichnung
    star = "M0,-6 L1.8,-1.9 6.2,-1.9 2.7,0.8 4,5.2 0,2.6 -4,5.2 -2.7,0.8 -6.2,-1.9 -1.8,-1.9Z"
    pos = {1: [(50, 70)], 2: [(38, 72), (62, 72)], 3: [(30, 74), (50, 66), (70, 74)],
           4: [(36, 62), (64, 62), (36, 80), (64, 80)],
           5: [(50, 52), (32, 68), (68, 68), (40, 84), (60, 84)]}[n_stars]
    stars = "".join(f'<path d="{star}" transform="translate({x} {y}) scale(1.25)" fill="#f2c200" stroke="#b38f00" stroke-width=".6"/>'
                    for x, y in pos)
    return (f'<svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M2 98 L2 45 L50 4 L98 45 L98 98" '
            f'fill="#fff" stroke="#333" stroke-width="1.6"/>{stars}</svg>')


def leseliste(title, cols):
    rows = "".join("<tr>" + "".join(f"<td>{c[r]}</td>" for c in cols) + "</tr>" for r in range(len(cols[0])))
    houses = "".join(f"<div>{house(n)}</div>" for n in range(1, 6))
    return (f'<section class="page"><div class="hdr"><span>{title}</span>'
            f'<span>Name: <span class="line"></span></span></div>'
            f'<div style="margin-top:4mm" class="houses">{houses}</div>'
            f'<table class="list">{rows}</table></section>')


def rocket_svg(words):
    ovals = "".join(
        f'<ellipse cx="50" cy="{70 + i * 34}" rx="30" ry="13" fill="#fff" stroke="#333" stroke-width="1.4"/>'
        f'<text x="50" y="{78 + i * 34}" text-anchor="middle" font-size="20" font-family="Comic Sans MS">{w}</text>'
        for i, w in enumerate(words))
    return f'''<svg class="rocket" viewBox="0 0 100 260">
  <path d="M50 4 C74 30 82 60 82 110 L82 200 L18 200 L18 110 C18 60 26 30 50 4Z" fill="#fff" stroke="#333" stroke-width="2"/>
  <path d="M18 150 L2 215 L18 205Z M82 150 L98 215 L82 205Z" fill="#fff" stroke="#333" stroke-width="2"/>
  <path d="M40 200 L50 250 L60 200Z" fill="#fff" stroke="#333" stroke-width="1.6"/>
  <path d="M50 14 L50 40" stroke="#333" stroke-width="1.4"/>
  {ovals}
</svg>'''


def ladder_svg(rungs=8):
    r = "".join(f'<rect x="{30 + i * 76}" y="22" width="12" height="46" rx="5" fill="#fff" stroke="#333" stroke-width="1.4"/>'
                for i in range(rungs))
    return (f'<svg viewBox="0 0 640 90" style="width:100%;height:24mm">'
            f'<rect x="4" y="8" width="632" height="16" rx="8" fill="#fff" stroke="#333" stroke-width="1.6"/>'
            f'{r}<rect x="4" y="66" width="632" height="16" rx="8" fill="#fff" stroke="#333" stroke-width="1.6"/></svg>')


def leseblatt(nr, letter, syl_rows, col_words, rocket_words, sentences):
    syl = "".join("<tr>" + "".join(f"<td>{s}</td>" for s in row) + "</tr>" for row in syl_rows)
    cols = "".join('<div class="col">' + "".join(
        "<div>" + "".join(f"<span>{p}</span>" for p in w.split("-")) + "</div>" for w in ws) + "</div>"
        for ws in col_words)
    sents = "".join(f"<div>{s}</div>" for s in sentences)
    return (f'<section class="page"><div class="hdr"><span>Leseblatt Nr. {nr}</span>'
            f'<span class="big">{letter} {letter.lower()}</span>'
            f'<span>Name: <span class="line"></span></span></div>'
            f'<table class="syl">{syl}</table>'
            f'<div class="row"><div class="cols">{cols}</div>{rocket_svg(rocket_words)}</div>'
            f'<div class="stars">☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆</div>'
            f'<div class="sent">{sents}</div>'
            f'<div class="ladder"><span class="t">Deine Leseleiter</span>{ladder_svg()}</div></section>')


LISTE_1 = [
    ["M", "a", "W", "s", "L", "e", "O", "i", "U", "m", "S", "w", "l", "o", "A", "u"],
    ["ma", "we", "si", "lo", "mu", "wa", "le", "so", "mi", "wu", "la", "se", "mo", "wi", "lu", "sa"],
    ["mal", "wes", "sim", "lom", "wus", "mel", "sal", "wol", "lim", "mos", "wem", "lus", "sam", "wil", "mes", "los"],
    ["Malu", "Wesi", "Simo", "Lowa", "Musa", "Wemi", "Salo", "Wolu", "Lemi", "Mosa", "Wila", "Sume", "Lamo", "Wesu", "Misa", "Olme"],
    ["Mama", "Oma", "Lama", "lila", "Limo", "Wal", "Wolle", "Esel", "Salami", "Maus", "Wiese", "Sessel", "Amsel", "Welle", "Eis", "leise"],
]

BLATT_1 = dict(
    nr=5, letter="W",
    syl_rows=[["Wa", "Mi", "Lo", "Se", "Wu", "La", "Mo", "Si", "We", "Lu"],
              ["Ol", "Am", "Is", "Ul", "Em", "Os", "Il", "As", "Um", "El"],
              ["wa", "mu", "li", "so", "we", "ma", "lo", "si", "wo", "le"],
              ["al", "um", "es", "ol", "im", "us", "el", "am", "is", "ow"]],
    col_words=[["Ma-ma", "O-ma", "La-ma", "Li-mo", "Wa-le", "Mau-si", "Lo-la", "E-sel"],
               ["Wol-le", "Wel-le", "Wie-se", "Ses-sel", "Am-sel", "Mei-se", "Lu-lu", "Mo-le"],
               ["Sa-la-mi", "Wie-sel", "Mu-mi-e", "Lu-i-se", "Mu-se-um", "La-mel-le", "Mi-mo-sa", "Al-le-e"]],
    rocket_words=["alle", "Eis", "leise", "Maus"],
    sentences=["Mama will Salami.", "Ich lese im Sessel.", "Willi will Wolle.", "Wo ist ein Wal?",
               "Ich esse Mais.", "Oma will Limo.", "Lisa ist leise.", "Ein Esel ist am See.",
               "Ich male ein Lama.", "Eine Maus ist im Moos."],
)


def main():
    for d in (OUT_HTML, OUT_PDF, OUT_PNG):
        d.mkdir(parents=True, exist_ok=True)
    pages = {
        "Leseliste_M_L_S_W": leseliste("Leseliste: M L S W", LISTE_1),
        "Leseblatt_W": leseblatt(**BLATT_1),
    }
    for name, pg in pages.items():
        f = OUT_HTML / f"schule_{name}.html"
        f.write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{CSS}</style></head>'
                     f'<body>{pg}</body></html>', encoding="utf-8")
        run([f"--screenshot={OUT_PNG / (name + '.png')}", "--window-size=794,1123",
             "--force-device-scale-factor=1", f.as_uri()])
        print("Vorschau:", name, flush=True)
    allf = OUT_HTML / "schule_alle.html"
    allf.write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{CSS}</style></head>'
                    f'<body>{"".join(pages.values())}</body></html>', encoding="utf-8")
    run([f"--print-to-pdf={OUT_PDF / '6_Schul-Leseblaetter.pdf'}", allf.as_uri()])
    print("PDF fertig", flush=True)


if __name__ == "__main__":
    main()
