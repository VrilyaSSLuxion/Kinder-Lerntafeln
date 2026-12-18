# -*- coding: utf-8 -*-
"""Mathe-Tafeln (DIN A4, bunt) für die 1. Klasse, im gleichen Stil wie die ABC-Tafeln.

Pakete: Zahlen-Poster 0–20, Zahlen 0–10 (je eine Tafel), Zahlenhäuser 2–10 + Verliebte Zahlen,
Plus und Minus bis 10 (Übungsblätter, Lösungen klein auf dem Kopf), Größer/kleiner mit dem Krokodil.
Aufruf:    python generator/build_mathe.py          (alles)
           python generator/build_mathe.py M2_03    (nur Vorschau dieser Blätter)
Ergebnis:  ausgabe/pdf/M*.pdf  und  ausgabe/vorschau_mathe/*.png
"""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as b  # noqa: E402

OUT_PDF = b.ROOT / "ausgabe" / "pdf"
OUT_PNG = b.ROOT / "ausgabe" / "vorschau_mathe"
OUT_HTML = b.ROOT / "ausgabe" / "html" / "mathe"

WORT = ["null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",
        "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn",
        "neunzehn", "zwanzig"]
ZAHLWORT_SATZ = ["null", "ein", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn"]

# Zahl -> (Emoji, Einzahl, Mehrzahl)
DINGE = {
    0: ("🍪", "Keks", "Kekse"), 1: ("🌙", "Mond", "Monde"), 2: ("👟", "Schuh", "Schuhe"),
    3: ("🍎", "Apfel", "Äpfel"), 4: ("🍓", "Erdbeere", "Erdbeeren"), 5: ("⭐", "Stern", "Sterne"),
    6: ("🥚", "Ei", "Eier"), 7: ("🐞", "Marienkäfer", "Marienkäfer"), 8: ("🍌", "Banane", "Bananen"),
    9: ("🎈", "Luftballon", "Luftballons"), 10: ("🐟", "Fisch", "Fische"),
}
POOL = ["🍎", "🍓", "⭐", "🐞", "🎈", "🐟", "🍌", "🌸", "🧁", "🚗", "🐥", "🍒"]
# Emoji -> (Einzahl, Mehrzahl) für die Wörter unter den Bildern
NAME = {"🍎": ("Apfel", "Äpfel"), "🍓": ("Erdbeere", "Erdbeeren"), "⭐": ("Stern", "Sterne"),
        "🐞": ("Marienkäfer", "Marienkäfer"), "🎈": ("Luftballon", "Luftballons"), "🐟": ("Fisch", "Fische"),
        "🍌": ("Banane", "Bananen"), "🌸": ("Blume", "Blumen"), "🧁": ("Muffin", "Muffins"),
        "🚗": ("Auto", "Autos"), "🐥": ("Küken", "Küken"), "🍒": ("Kirsche", "Kirschen")}
ROT, BLAU = "#e63946", "#3a7bd5"

M_CSS = """
.mz .frame { justify-content: space-between; padding: 5mm 7mm 4mm; }
.zkopf { display: flex; align-items: center; gap: 9mm; line-height: 1; }
.zkopf .z { font-size: 62mm; font-weight: 700; color: var(--c); }
.zkopf .w { font-size: 17mm; font-weight: 700; color: #555; }
.zkopf .w small { display: block; font-size: 6.5mm; color: #888; font-weight: 400; margin-top: 2mm; }
.dinge { width: 100%; height: 74mm; background: #fff; border-radius: 7mm; border: 1mm solid var(--c);
         display: flex; align-items: center; justify-content: center; }
.dinge .reihe { display: flex; flex-wrap: wrap; justify-content: center; line-height: 1.1; }
.satz { font-size: 10mm; font-weight: 700; }
.satz b { color: var(--c); }
.drei { display: flex; gap: 4mm; width: 100%; }
.karte { flex: 1; background: #fff; border-radius: 5mm; border: .9mm solid var(--c); display: flex;
         flex-direction: column; align-items: center; justify-content: center; padding: 2mm; height: 40mm; }
.karte .t { font-size: 4.8mm; color: #777; margin-bottom: 1.5mm; }
.spur { width: 100%; background: #fff; border-radius: 5mm; padding: 1mm 3mm; }
.spur .t { font-size: 4.8mm; color: #777; }
.strip21 { width: 100%; display: grid; grid-template-columns: repeat(21, 1fr); border: .4mm solid #bbb;
           border-radius: 2mm; overflow: hidden; background: #fff; }
.strip21 span { text-align: center; font-size: 4.8mm; font-weight: 700; color: #888; padding: 1mm 0;
                border-left: .3mm solid #ddd; }
.strip21 span:first-child { border-left: none; }
.strip21 span.on { background: var(--c); color: #fff; }
/* Poster */
.zgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; width: 100%; flex: 1; margin-top: 4mm; }
.ztile { border-radius: 5mm; border: 1.2mm solid; background: #fff; display: flex; align-items: center;
         justify-content: space-between; padding: 0 4mm; }
.ztile b { font-size: 15mm; line-height: 1; }
.dots { display: grid; grid-template-columns: repeat(5, 4.2mm); gap: 1mm; }
.dots i { width: 4.2mm; height: 4.2mm; border-radius: 50%; display: block; }
.wtab { display: grid; grid-template-columns: 1fr 1fr; gap: 1.8mm 8mm; width: 100%; margin-top: 3mm; }
.wtab > div { display: flex; align-items: center; gap: 4mm; background: #fff; border-radius: 3mm; padding: .6mm 3mm; }
.wtab b { width: 15mm; text-align: center; font-size: 10mm; color: #fff; border-radius: 2.5mm; line-height: 1.3; }
.wtab span { font-size: 9mm; font-weight: 700; color: #444; }
/* Übungsblätter */
.ub .frame { justify-content: flex-start; gap: 3mm; padding: 5mm 7mm 3mm; }
.ukopf { width: 100%; display: flex; flex-direction: column; }
.ukopf .name { align-self: flex-end; margin-top: -1mm; }
.ukopf h1 { font-size: 10mm; white-space: nowrap; }
.ukopf .name { font-size: 5.5mm; color: #666; }
.ukopf .name i { display: inline-block; width: 42mm; border-bottom: .4mm solid #666; }
.hinweis { width: 100%; font-size: 6mm; color: #555; text-align: center; }
.aufg { width: 100%; flex: 1; display: flex; flex-direction: column; gap: 3mm; }
.task { flex: 1; background: #fff; border-radius: 5mm; border: .8mm solid var(--c); display: flex;
        align-items: center; justify-content: space-between; padding: 1mm 3mm; }
.task .bild { display: flex; align-items: center; gap: 3mm; }
.gw { display: flex; flex-direction: column; align-items: center; gap: .6mm; }
.gw small { font-size: 4.6mm; font-weight: 700; color: var(--c); white-space: nowrap; line-height: 1; }
.gruppe { display: grid; gap: .6mm .6mm; font-size: 8.5mm; line-height: 1.15;
          justify-items: center; }
.op { font-size: 11mm; font-weight: 700; color: #555; }
.gl { font-size: 9.5mm; font-weight: 700; white-space: nowrap; }
.kasten { display: inline-block; width: 13mm; height: 13mm; border: .8mm solid #555; border-radius: 2.5mm;
          vertical-align: middle; background: #fff; margin-left: 2mm; }
.x { position: relative; opacity: .6; }
.x::before, .x::after { content: ''; position: absolute; left: -8%; right: -8%; top: 48%;
          border-top: .9mm solid #e63946; transform: rotate(40deg); }
.x::after { transform: rotate(-40deg); }
.loes { width: 100%; text-align: center; font-size: 4mm; color: #aaa; transform: rotate(180deg); }
.kreis { display: inline-block; width: 13mm; height: 13mm; border: .8mm solid #555; border-radius: 50%;
         vertical-align: middle; margin: 0 3mm; background: #fff; }
.paare { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; width: 100%; flex: 1; }
.paare > div { background: #fff; border-radius: 4mm; border: .8mm solid var(--c); display: flex;
             align-items: center; justify-content: center; font-size: 11mm; font-weight: 700; }
/* Zahlenhaus */
.zh .frame { justify-content: flex-start; padding: 5mm 7mm 4mm; }
.haus { width: 150mm; display: flex; flex-direction: column; flex: 1; margin-top: 2mm; }
.haus svg { width: 100%; height: 34mm; display: block; }
.zimmer { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr; border: 1.2mm solid var(--c); border-top: none;
          background: #fff; }
.zimmer > div { display: flex; align-items: center; gap: 3mm; padding: 0 4mm; border-top: .5mm solid #ccc; }
.zimmer > div:nth-child(odd) { border-right: 1mm solid var(--c); justify-content: flex-end; }
.zimmer b { font-size: 9mm; width: 11mm; text-align: center; }
.pkt { display: grid; grid-template-columns: repeat(5, 4.6mm); gap: .8mm; }
.pkt i { width: 4.6mm; height: 4.6mm; border-radius: 50%; display: block; }
.zimmer > div:nth-child(odd) .pkt { direction: rtl; }
.lieb { width: 100%; flex: 1; display: flex; flex-direction: column; gap: 2.5mm; margin-top: 3mm; }
.lieb > div { flex: 1; background: #fff; border-radius: 4mm; display: flex; align-items: center;
            justify-content: space-between; padding: 0 6mm; font-size: 10mm; font-weight: 700; }
.zf { display: grid; grid-template-columns: repeat(5, 6mm); grid-template-rows: repeat(2, 6mm); border: .5mm solid #555; }
.zf i { border: .25mm solid #999; display: flex; align-items: center; justify-content: center; }
.zf i::after { content: ''; width: 4.4mm; height: 4.4mm; border-radius: 50%; background: var(--f, transparent); }
"""


def items(emo, n, size, per=None):
    per = per or (n if n <= 5 else -(-n // 2))
    gap = size * .18
    reihe = "".join(f'<span class="emoji" style="font-size:{size}mm">{emo}</span>' for _ in range(n))
    return f'<div class="reihe" style="gap:{gap:.1f}mm {gap * 1.5:.1f}mm;max-width:{per * size * 1.45 + per * gap:.1f}mm">{reihe}</div>'


def zehnerfeld(n, gross=8, farbe="var(--c)", farben=None):
    zellen = ""
    for k in range(10):
        f = (farben[k] if farben else farbe) if k < n else "transparent"
        zellen += f'<i style="--f:{f}"></i>'
    s = gross
    return (f'<div class="zf" style="grid-template-columns:repeat(5,{s}mm);grid-template-rows:repeat(2,{s}mm)">'
            f'<style>.zf i::after{{width:{s * .72:.1f}mm;height:{s * .72:.1f}mm}}</style>{zellen}</div>')


def wuerfel(n, mm=24):
    pos = {1: [(50, 50)], 2: [(27, 27), (73, 73)], 3: [(27, 27), (50, 50), (73, 73)],
           4: [(27, 27), (73, 27), (27, 73), (73, 73)], 5: [(27, 27), (73, 27), (50, 50), (27, 73), (73, 73)],
           6: [(27, 25), (73, 25), (27, 50), (73, 50), (27, 75), (73, 75)]}[n]
    p = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#2b2b2b"/>' for x, y in pos)
    return (f'<svg viewBox="0 0 100 100" style="width:{mm}mm;height:{mm}mm"><rect x="4" y="4" width="92" height="92" rx="16" '
            f'fill="#fff" stroke="#2b2b2b" stroke-width="5"/>{p}</svg>')


def striche(n):
    if n == 0:
        return '<span style="font-size:9mm;color:#aaa">–</span>'
    out, x = "", 6
    for g in range(-(-n // 5)):
        k = min(5, n - g * 5)
        x0 = x
        for i in range(min(k, 4)):
            out += f'<line x1="{x}" y1="10" x2="{x}" y2="70" stroke="#2b2b2b" stroke-width="5" stroke-linecap="round"/>'
            x += 14
        if k == 5:
            out += f'<line x1="{x0 - 6}" y1="58" x2="{x - 2}" y2="20" stroke="{ROT}" stroke-width="5" stroke-linecap="round"/>'
        x += 14
    return f'<svg viewBox="0 0 {x} 80" style="height:20mm;width:{x * 20 / 80:.1f}mm">{out}</svg>'


def nachspuren(n, c):
    txt = str(n)
    w = 22 if len(txt) == 1 else 34
    def one(solid):
        st = (f'fill="{c}"' if solid else 'fill="none" stroke="#9a9a9a" stroke-width="1.6" stroke-dasharray="4 3"')
        return (f'<svg viewBox="0 0 {w * 4} 100" style="height:24mm;width:{w}mm"><text x="50%" y="84" text-anchor="middle" '
                f'font-size="96" font-weight="700" font-family="Comic Sans MS" {st}>{txt}</text></svg>')
    k = 7 if len(txt) == 1 else 5
    return '<div style="display:flex;justify-content:space-between;align-items:center">' + one(True) + "".join(one(False) for _ in range(k)) + "</div>"


def strip21(on):
    return '<div class="strip21">' + "".join(f'<span class="{"on" if k == on else ""}">{k}</span>' for k in range(21)) + "</div>"


def zahl_tafel(n):
    c, bg = b.color(n), b.pastel(n)
    emo, ein, mehr = DINGE[n]
    if n == 0:
        bild = '<div style="text-align:center"><span class="emoji" style="font-size:42mm">🍽️</span></div>'
        satz = "Hier sind <b>null</b> Kekse. Alle aufgegessen!"
    else:
        size = 32 if n <= 3 else 25 if n <= 6 else 20
        bild = items(emo, n, size)
        satz = f"Hier ist <b>ein</b> {ein}." if n == 1 else f"Hier sind <b>{ZAHLWORT_SATZ[n]}</b> {mehr}."
    wf = ""
    if n:
        wf = "".join(wuerfel(x, 22 if n > 6 else 26) for x in ([n] if n <= 6 else [6, n - 6]))
        wf = f'<div style="display:flex;gap:3mm">{wf}</div>'
    else:
        wf = '<span style="font-size:9mm;color:#aaa">–</span>'
    inner = (f'<div class="zkopf"><span class="z">{n}</span><span class="w">{WORT[n]}<small>Die Zahl {n}</small></span></div>'
             f'<div class="dinge">{bild}</div>'
             f'<div class="satz">{satz}</div>'
             f'<div class="drei"><div class="karte"><span class="t">Zehnerfeld</span>{zehnerfeld(n, 9.5)}</div>'
             f'<div class="karte"><span class="t">Würfel</span>{wf}</div>'
             f'<div class="karte"><span class="t">Striche</span>{striche(n)}</div></div>'
             f'<div class="spur"><span class="t">Nachspuren:</span>{nachspuren(n, c)}</div>'
             + strip21(n))
    return b.page(inner, c, bg, "mz")


def dots(n, c):
    return '<div class="dots">' + "".join(f'<i style="background:{c if k < n else "#eee"}"></i>' for k in range(20 if n > 10 else 10)) + "</div>"


def poster_zahlen():
    tiles = "".join(f'<div class="ztile" style="border-color:{b.color(n)}"><b style="color:{b.color(n)}">{n}</b>{dots(n, b.color(n))}</div>'
                    for n in range(21))
    inner = f'<h1>Zahlen 0 bis 20</h1><div class="sub">Jeder Punkt ist eins. Fünf Punkte sind eine Reihe.</div><div class="zgrid">{tiles}</div>'
    return b.page(inner, "#3a7bd5", "#eef4fd")


def poster_woerter():
    links = "".join(f'<div><b style="background:{b.color(n)}">{n}</b><span>{WORT[n]}</span></div>' for n in range(21))
    strahl = ""
    for k in range(21):
        x = 10 + k * 29
        h = 26 if k % 5 == 0 else 16
        strahl += (f'<line x1="{x}" y1="{40 - h / 2}" x2="{x}" y2="{40 + h / 2}" stroke="#333" stroke-width="{3 if k % 5 == 0 else 2}"/>'
                   f'<text x="{x}" y="78" text-anchor="middle" font-size="{19 if k % 5 == 0 else 15}" font-weight="700" '
                   f'font-family="Comic Sans MS" fill="{b.color(k)}">{k}</text>')
    strahl = (f'<svg viewBox="0 0 620 90" style="width:172mm;height:26mm;flex:none;display:block;margin-top:3mm;background:#fff;border-radius:4mm">'
              f'<line x1="6" y1="40" x2="608" y2="40" stroke="#333" stroke-width="3"/><path d="M606 32 L618 40 L606 48Z" fill="#333"/>{strahl}</svg>')
    inner = (f'<h1>Zahlwörter</h1><div class="sub">So schreibt man die Zahlen als Wort</div>'
             f'<div class="wtab" style="grid-auto-flow:column;grid-template-rows:repeat(11,auto)">{links}</div>'
             f'<div class="sub" style="margin-top:4mm">Der Zahlenstrahl</div>{strahl}')
    return b.page(inner, "#2a9d8f", "#ecf8f6")


def kopf(titel):
    return f'<div class="ukopf"><h1>{titel}</h1><span class="name">Name: <i></i></span></div>'


def aufgaben(rnd, art, grenze, anzahl=6):
    paare, seen = [], set()
    while len(paare) < anzahl:
        if art == "+":
            a = rnd.randint(1, grenze - 1)
            bb = rnd.randint(1, grenze - a)
        else:
            a = rnd.randint(2, grenze)
            bb = rnd.randint(1, a - 1)
        if (a, bb) in seen:
            continue
        seen.add((a, bb))
        paare.append((a, bb))
    return paare


def gruppe(emo, n, kreuz=0):
    sp = min(n, 5)
    ein, mehr = NAME[emo]
    wort = f"{n} {ein if n == 1 else mehr}" + (f", {kreuz} weg" if kreuz else "")
    bilder = "".join(f'<span class="emoji{" x" if k >= n - kreuz else ""}">{emo}</span>' for k in range(n))
    return (f'<div class="gw"><div class="gruppe" style="grid-template-columns:repeat({sp},9mm)">{bilder}</div>'
            f'<small>{wort}</small></div>')


def rechenblatt(nr, art, grenze, rnd):
    c = ROT if art == "+" else BLAU
    bg = "#fff1f2" if art == "+" else "#eef4fd"
    paare = aufgaben(rnd, art, grenze)
    zeilen, loes = "", []
    for i, (a, bb) in enumerate(paare):
        emo = POOL[(nr * 3 + i) % len(POOL)]
        if art == "+":
            bild = f'{gruppe(emo, a)}<span class="op">+</span>{gruppe(emo, bb)}'
            erg = a + bb
        else:
            bild = gruppe(emo, a, bb)
            erg = a - bb
        zeichen = "+" if art == "+" else "−"
        zeilen += f'<div class="task"><div class="bild">{bild}</div><span class="gl">{a} {zeichen} {bb} =<span class="kasten"></span></span></div>'
        loes.append(f"{a} {zeichen} {bb} = {erg}")
    titel = f"Plus bis {grenze}" if art == "+" else f"Minus bis {grenze}"
    hinweis = ("Zähle alle Bilder zusammen und schreibe die Zahl in das Kästchen."
               if art == "+" else "Die durchgestrichenen Bilder sind weg. Wie viele bleiben übrig?")
    inner = (kopf(f"{titel} · Blatt {nr}") + f'<div class="hinweis">{hinweis}</div><div class="aufg">{zeilen}</div>'
             f'<div class="loes">Lösungen: {" · ".join(loes)}</div>')
    return b.page(inner, c, bg, "ub")


def krokodil_bilder(rnd):
    zeilen, loes = "", []
    paare = [(3, 5), (7, 2), (4, 4), (6, 9), (8, 3), (5, 5)]
    for i, (a, bb) in enumerate(paare):
        emo = POOL[(i * 5) % len(POOL)]
        z = "<" if a < bb else ">" if a > bb else "="
        loes.append(f"{a} {z} {bb}")
        zeilen += (f'<div class="task"><div class="bild">{gruppe(emo, a)}</div>'
                   f'<span class="gl">{a}<span class="kreis"></span>{bb}</span><div class="bild">{gruppe(emo, bb)}</div></div>')
    inner = (kopf("Größer, kleiner, gleich") +
             '<div class="hinweis"><span class="emoji" style="font-size:12mm">🐊</span> Das Krokodil frisst immer die <b>größere</b> Zahl. '
             'Schreibe <b>&gt;</b>, <b>&lt;</b> oder <b>=</b> in den Kreis.<br>Beispiele: 5 &gt; 2 · 1 &lt; 4 · 3 = 3</div>'
             f'<div class="aufg">{zeilen}</div><div class="loes">Lösungen: {" · ".join(loes)}</div>')
    return b.page(inner, "#27ae60", "#f0faf3", "ub")


def krokodil_zahlen(rnd):
    zellen, loes = "", []
    for _ in range(24):
        a, bb = rnd.randint(0, 20), rnd.randint(0, 20)
        if rnd.random() < .12:
            bb = a
        z = "<" if a < bb else ">" if a > bb else "="
        loes.append(f"{a} {z} {bb}")
        zellen += f'<div>{a}<span class="kreis"></span>{bb}</div>'
    inner = (kopf("Größer, kleiner, gleich bis 20") +
             '<div class="hinweis"><span class="emoji" style="font-size:12mm">🐊</span> Schreibe <b>&gt;</b>, <b>&lt;</b> oder <b>=</b> in den Kreis.</div>'
             f'<div class="paare">{zellen}</div><div class="loes">Lösungen: {" · ".join(loes)}</div>')
    return b.page(inner, "#27ae60", "#f0faf3", "ub")


def punkte(n, farbe):
    return '<div class="pkt">' + "".join(f'<i style="background:{farbe}"></i>' for _ in range(n)) + "</div>"


def zahlenhaus(n):
    c, bg = b.color(n), b.pastel(n)
    dach = (f'<svg viewBox="0 0 300 70" preserveAspectRatio="none"><path d="M2 68 L150 3 L298 68Z" fill="{c}"/></svg>')
    zimmer = ""
    for k in range(n + 1):
        zimmer += (f'<div>{punkte(k, ROT)}<b style="color:{ROT}">{k}</b></div>'
                   f'<div><b style="color:{BLAU}">{n - k}</b>{punkte(n - k, BLAU)}</div>')
    inner = (f'<h1>Zahlenhaus {n}</h1><div class="sub">In jedem Stockwerk sind zusammen <b>{n}</b> Punkte.</div>'
             f'<div class="haus"><div style="position:relative">{dach}<span style="position:absolute;left:0;right:0;top:9mm;'
             f'text-align:center;font-size:20mm;font-weight:700;color:#fff;line-height:1">{n}</span></div>'
             f'<div class="zimmer" style="grid-template-rows:repeat({n + 1},1fr)">{zimmer}</div></div>')
    return b.page(inner, c, bg, "zh")


def verliebte_zahlen():
    zeilen = ""
    for k in range(1, 10):
        farben = [ROT] * k + [BLAU] * (10 - k)
        zeilen += (f'<div><span><span style="color:{ROT}">{k}</span> <span class="emoji" style="font-size:8mm">❤️</span> '
                   f'<span style="color:{BLAU}">{10 - k}</span></span>{zehnerfeld(10, 7.5, farben=farben)}'
                   f'<span>{k} + {10 - k} = 10</span></div>')
    inner = f'<h1>Verliebte Zahlen</h1><div class="sub">Zwei verliebte Zahlen ergeben zusammen immer <b>10</b>.</div><div class="lieb">{zeilen}</div>'
    return b.page(inner, "#e84393", "#fdf0f6")


def blaetter():
    rnd = random.Random(2026)
    return {
        "M1_Zahlen-Poster": {"M1_01_Zahlen_0-20": poster_zahlen(), "M1_02_Zahlwoerter": poster_woerter()},
        "M2_Zahlen_0-10": {f"M2_{n:02d}_Zahl_{n}": zahl_tafel(n) for n in range(11)},
        "M3_Zahlenhaeuser": {**{f"M3_{n:02d}_Zahlenhaus_{n}": zahlenhaus(n) for n in range(2, 11)},
                             "M3_11_Verliebte_Zahlen": verliebte_zahlen()},
        "M4_Plus_Minus_bis_10": {**{f"M4_{i}_Plus_{g}": rechenblatt(i, "+", g, rnd) for i, g in enumerate([5, 6, 7, 8, 10], 1)},
                                 **{f"M4_{i + 5}_Minus_{g}": rechenblatt(i, "-", g, rnd) for i, g in enumerate([5, 6, 7, 8, 10], 1)}},
        "M5_Groesser_Kleiner": {"M5_1_Krokodil_Bilder": krokodil_bilder(rnd), "M5_2_Krokodil_bis_20": krokodil_zahlen(rnd)},
    }


def doc(title, pages):
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{b.CSS}{M_CSS}</style></head><body>{"".join(pages)}</body></html>')


def main():
    only = sys.argv[1:]
    for d in (OUT_PNG, OUT_HTML, OUT_PDF):
        d.mkdir(parents=True, exist_ok=True)
    if not only:
        for f in list(OUT_PNG.glob("*.png")) + list(OUT_PDF.glob("M*.pdf")):
            f.unlink()
    gruppen = blaetter()
    alle = {k: v for g in gruppen.values() for k, v in g.items()}
    for name, pg in alle.items():
        if only and not any(name.startswith(o) for o in only):
            continue
        f = OUT_HTML / f"{name}.html"
        f.write_text(doc(name, [pg]), encoding="utf-8")
        b.run([f"--screenshot={OUT_PNG / (name + '.png')}", "--window-size=794,1123", "--force-device-scale-factor=1", f.as_uri()])
        print("Vorschau:", name, flush=True)
    if only:
        return
    jobs = list(gruppen.items()) + [("M0_ALLE_Mathe", alle)]
    for g, sheets in jobs:
        f = OUT_HTML / f"{g}.html"
        f.write_text(doc(g.replace("_", " "), list(sheets.values())), encoding="utf-8")
        b.run([f"--print-to-pdf={OUT_PDF / (g + '.pdf')}", f.as_uri()])
        print("PDF:", g, len(sheets), flush=True)


if __name__ == "__main__":
    main()
