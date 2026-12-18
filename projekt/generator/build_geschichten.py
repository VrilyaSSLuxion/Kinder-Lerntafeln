# -*- coding: utf-8 -*-
"""Bilder-Satz-Blätter (10 Sätze mit Lina und Isabella) und Bilderbuch-Geschichten mit Kapiteln.

Aufruf:  python generator/build_geschichten.py            (alles)
         python generator/build_geschichten.py saetze     (nur Satz-Blätter)
         python generator/build_geschichten.py geschichten
Ergebnis: ausgabe/pdf/7_Satz-Blaetter.pdf, ausgabe/pdf/8_Geschichten.pdf
          Vorschaubilder in ausgabe/vorschau_geschichten/
Daten: satz_daten.py (Satz-Blätter), geschichten_daten.py (Geschichten), Hintergründe: szenen.py
Silben werden mit "-" markiert (I-sa-bel-la), der Bindestrich wird nicht gedruckt.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as b  # noqa: E402
import szenen  # noqa: E402
from geschichten_daten import GESCHICHTEN  # noqa: E402
from satz_daten import BLAETTER  # noqa: E402

OUT_HTML = b.ROOT / "ausgabe" / "html"
OUT_PDF = b.ROOT / "ausgabe" / "pdf"
OUT_PNG = b.ROOT / "ausgabe" / "vorschau_geschichten"

CSS = """
.kopf { width: 100%; min-height: 25mm; display: flex; flex-direction: column; justify-content: center;
        padding-left: 27mm; padding-right: 4mm; flex: none; }
.kopf .t { font-size: 10mm; font-weight: 700; color: var(--c); line-height: 1.1; }
.kopf .u { font-size: 5.4mm; color: #555; font-weight: 700; line-height: 1.3; }
.w { display: inline-block; white-space: nowrap; }

.ln .frame { padding: 6mm 8mm; justify-content: flex-start; gap: 3.5mm; }
.ln .kopf .u { font-weight: 400; color: #666; font-size: 4.8mm; }
.bilder { display: grid; grid-template-columns: repeat(6, 1fr); gap: 2.5mm; width: 100%; flex: none; }
.bk { background: #fff; border: .9mm solid var(--c); border-radius: 4mm; display: flex; flex-direction: column;
      align-items: center; padding: 1.5mm .5mm 2mm; overflow: hidden; }
.bk .emoji { font-size: 15mm; line-height: 1.1; }
.bk .bw { font-size: 4.6mm; font-weight: 700; line-height: 1.1; white-space: nowrap; }
.bk .bw.lang { font-size: 3.5mm; }
.saetze { width: 100%; flex: 1; display: flex; flex-direction: column; gap: 1.6mm; min-height: 0; }
.sz { background: #fff; border-radius: 4mm; display: flex; align-items: center; gap: 3mm; padding: 1mm 3mm;
      font-size: 7.4mm; font-weight: 700; line-height: 1.22; flex: 1; min-height: 0; }
.sz .nr { flex: none; width: 9mm; height: 9mm; border-radius: 50%; background: var(--c); color: #fff;
          font-size: 5mm; display: flex; align-items: center; justify-content: center; }
.sz .tx { flex: 1; }
.sz .emoji { font-size: 9mm; flex: none; }
.sz .hk { flex: none; width: 7mm; height: 7mm; border: .7mm solid #999; border-radius: 1.5mm; }
.fuss { width: 100%; display: flex; justify-content: space-between; font-size: 5mm; color: #666; flex: none; }
.fuss .box { display: inline-block; width: 6mm; height: 6mm; border: .7mm solid #555; border-radius: 1.3mm;
             vertical-align: middle; margin: 0 1.5mm 0 4mm; background: #fff; }

.bb .frame { padding: 6mm 8mm; justify-content: flex-start; gap: 4mm; }
.szene { position: relative; width: 100%; height: 150mm; border-radius: 7mm; overflow: hidden; flex: none;
         border: .9mm solid var(--c); background: #fff; }
.szene .hg { position: absolute; inset: 0; width: 100%; height: 100%; }
.szene .ding { position: absolute; transform: translate(-50%, -100%); display: flex; justify-content: center; line-height: 1; }
.szene .ding .emoji, .szene .ding svg { display: block; filter: drop-shadow(0 1.2mm 1mm rgba(0,0,0,.25)); }
.szene .ding small { position: absolute; top: 100%; left: 50%; transform: translateX(-50%); margin-top: .6mm;
                     font-size: 5.6mm; font-weight: 700; background: #fff; border-radius: 3mm; padding: .3mm 2.4mm;
                     white-space: nowrap; box-shadow: 0 .4mm 1mm rgba(0,0,0,.25); }
.btext { width: 100%; flex: 1; background: #fff; border-radius: 7mm; display: flex; flex-direction: column;
         justify-content: center; align-items: center; gap: 3mm; padding: 4mm 6mm; text-align: center;
         font-size: 10.5mm; font-weight: 700; line-height: 1.28; min-height: 0; }
.btext .ende { font-size: 9mm; color: var(--c); letter-spacing: 1mm; }
.btext .weiter { font-size: 5.6mm; color: #777; font-weight: 400; }
.cover .kopf .t { font-size: 17mm; }
.cover .btext { font-size: 8.5mm; }
"""

PUNKT = re.compile(r"^([„“\"(]*)(.*?)([.,!?:;“\")]*)$")


def wort(token):
    vor, kern, nach = PUNKT.match(token).groups()
    sil = kern.split("-") if kern else []
    inner = "".join(f'<span style="color:{b.SYL[k % 2]}">{s}</span>' for k, s in enumerate(sil))
    return f'<span class="w">{vor}{inner}<span style="color:#333">{nach}</span></span>'


def satz(text):
    return " ".join(wort(t) for t in text.split())


def ohne(text):
    return text.replace("-", "")


def badge(nr):
    return f'<div class="badge"><small>Nr.</small><b style="font-size:{9 if nr >= 100 else 11}mm">{nr}</b></div>'


# ------------------------------------------------------------------ Satz-Blätter
def satzblatt(nr, titel, bilder, saetze):
    c, bg = b.color(nr - 1), b.pastel(nr - 1)
    karten = "".join(f'<div class="bk"><span class="emoji">{e}</span>'
                     f'<span class="bw{" lang" if len(ohne(w)) > 8 else ""}">{satz(w)}</span></div>' for e, w in bilder)
    zeilen = "".join(f'<div class="sz"><span class="nr">{i + 1}</span><span class="tx">{satz(s)}</span>'
                     f'<span class="emoji">{e}</span><span class="hk"></span></div>' for i, (s, e) in enumerate(saetze))
    inner = (badge(nr) + f'<div class="kopf"><div class="t">{satz(titel)}</div>'
             '<div class="u">Lies jeden Satz. Gelesen? Dann mach ein Kreuz ins Kästchen.</div></div>'
             f'<div class="bilder">{karten}</div><div class="saetze">{zeilen}</div>'
             f'<div class="fuss"><span>Ganz gelesen von:<span class="box"></span>Lina<span class="box"></span>Isabella</span>'
             f'<span>Silben: <b style="color:{b.SYL[0]}">blau</b> – <b style="color:{b.SYL[1]}">rot</b></span></div>')
    return b.page(inner, c, bg, "ln")


# ------------------------------------------------------------------ Geschichten
def figur(zeichen, x, y, g, name):
    if zeichen == "PIA":
        bild = b.svg_schwein("").replace('class="pic"', f'style="width:{g}mm;height:{g}mm"')
    else:
        bild = f'<span class="emoji" style="font-size:{g}mm">{zeichen}</span>'
    schild = f"<small>{satz(name)}</small>" if name else ""
    return f'<div class="ding" style="left:{x}%;top:{y - (5 if name else 0)}%">{bild}{schild}</div>'


def szene(s):
    return f'<div class="szene">{szenen.hintergrund(s["bg"])}{"".join(figur(*dd) for dd in s["dinge"])}</div>'


def textfeld(zeilen, weiter=""):
    out = ""
    for t in zeilen:
        if t.endswith("En-de"):
            vor = t[:-len("En-de")].strip()
            out += (f"<div>{satz(vor)}</div>" if vor else "") + f'<div class="ende">{satz("En-de")}</div>'
        else:
            out += f"<div>{satz(t)}</div>"
    if weiter:
        out += f'<div class="weiter">{satz(weiter)}</div>'
    return f'<div class="btext">{out}</div>'


def geschichte(start_nr, g, farbe):
    c, bg = b.color(farbe), b.pastel(farbe)
    seiten = [(k, i, s) for k, (_, ss) in enumerate(g["kapitel"]) for i, s in enumerate(ss)]
    n = len(seiten)
    kap_txt = " · ".join(f"{k + 1}. {ohne(t)}" for k, (t, _) in enumerate(g["kapitel"]))
    pages = [b.page(badge(start_nr) + f'<div class="kopf"><div class="t">{satz(g["titel"])}</div>'
                    f'<div class="u">{len(g["kapitel"])} Kapitel: {kap_txt}</div></div>'
                    + szene(g["cover"]) + textfeld(g["cover"]["text"]), c, bg, "bb cover")]
    for j, (k, i, s) in enumerate(seiten):
        ktitel = g["kapitel"][k][0]
        letzte_im_kap = i == len(g["kapitel"][k][1]) - 1
        weiter = ""
        if letzte_im_kap and k < len(g["kapitel"]) - 1:
            weiter = f"Wie geht es wei-ter? Lies im {k + 2}. Ka-pi-tel!"
        kopf = (f'<div class="kopf"><div class="t">{satz(g["titel"])}</div>'
                f'<div class="u">{k + 1}. Kapitel: {ohne(ktitel)} · Seite {j + 1} von {n}</div></div>')
        pages.append(b.page(badge(start_nr + j + 1) + kopf + szene(s) + textfeld(s["text"], weiter), c, bg, "bb"))
    return pages


def pruefen():
    for t, bilder, saetze in BLAETTER:
        assert len(bilder) == 6 and len(saetze) == 10, t
        for s, e in saetze:
            assert "Li-na" in s or "I-sa-bel-la" in s, (t, s)
    for g in GESCHICHTEN:
        for _, ss in g["kapitel"]:
            for s in ss:
                assert s["bg"] in szenen.HINTERGRUND, s["bg"]


def bauen(name, pages):
    f = OUT_HTML / f"{name}.html"
    f.write_text(b.html_doc(name, pages).replace("</style>", CSS + "</style>", 1), encoding="utf-8")
    pdf = OUT_PDF / f"{name}.pdf"
    b.run([f"--print-to-pdf={pdf}", f.as_uri()])
    import pypdfium2
    d = pypdfium2.PdfDocument(str(pdf))
    for i in range(len(d)):
        d[i].render(scale=1000 / 595).to_pil().save(OUT_PNG / f"{name}_{i + 1:03d}.png")
    print(name, len(d), "Seiten", flush=True)


def main():
    pruefen()
    was = sys.argv[1:] or ["saetze", "geschichten"]
    for d in (OUT_HTML, OUT_PDF, OUT_PNG):
        d.mkdir(parents=True, exist_ok=True)
    for alt in (OUT_PDF / "7_Vorlagen_Geschichten.pdf", OUT_HTML / "7_Vorlagen_Geschichten.html"):
        if alt.exists():
            alt.unlink()
    for f in OUT_PNG.glob("vorlage_*.png"):
        f.unlink()
    if "saetze" in was:
        for f in OUT_PNG.glob("7_*.png"):
            f.unlink()
        bauen("7_Satz-Blaetter", [satzblatt(i + 1, t, bi, sa) for i, (t, bi, sa) in enumerate(BLAETTER)])
    if "geschichten" in was:
        for f in OUT_PNG.glob("8_*.png"):
            f.unlink()
        pages, nr = [], 1
        for k, g in enumerate(GESCHICHTEN):
            neu = geschichte(nr, g, [4, 6, 0][k % 3])
            pages += neu
            nr += len(neu)
        bauen("8_Geschichten", pages)


if __name__ == "__main__":
    main()
