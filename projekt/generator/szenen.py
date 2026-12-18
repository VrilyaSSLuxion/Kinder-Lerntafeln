# -*- coding: utf-8 -*-
"""Gezeichnete Hintergründe (SVG) für die Bilderbuch-Geschichten.

Jeder Hintergrund ist ein SVG mit viewBox 0 0 1000 880 (passt auf die Szene 170 x 150 mm).
Figuren (Emoji oder eigene Zeichnungen) werden in build_geschichten.py darübergelegt.
"""
import random

DEFS = """<defs>
<linearGradient id="tag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4f5"/><stop offset="1" stop-color="#d9f0ff"/></linearGradient>
<linearGradient id="abend" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a7fd6"/><stop offset=".55" stop-color="#f6a37a"/><stop offset="1" stop-color="#ffd59a"/></linearGradient>
<linearGradient id="nacht" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1640"/><stop offset="1" stop-color="#2d3f86"/></linearGradient>
<linearGradient id="rasen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd16a"/><stop offset="1" stop-color="#4f9f3a"/></linearGradient>
<linearGradient id="wasser" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fb6e8"/><stop offset="1" stop-color="#2a7fc0"/></linearGradient>
<linearGradient id="holz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9a56a"/><stop offset="1" stop-color="#b47a43"/></linearGradient>
<radialGradient id="sonne"><stop offset="0" stop-color="#fff6b0"/><stop offset=".55" stop-color="#ffd23f"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient>
<radialGradient id="licht"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
</defs>"""


def _svg(inner):
    return (f'<svg class="hg" viewBox="0 0 1000 880" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg">{DEFS}{inner}</svg>')


def wolke(x, y, s=1.0, farbe="#fff", op=.95):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{farbe}" opacity="{op}">'
            '<ellipse cx="0" cy="0" rx="70" ry="34"/><ellipse cx="50" cy="-22" rx="52" ry="40"/>'
            '<ellipse cx="105" cy="2" rx="62" ry="30"/><ellipse cx="40" cy="14" rx="90" ry="24"/></g>')


def sonne(x, y, r=60):
    return f'<circle cx="{x}" cy="{y}" r="{r * 2.2}" fill="url(#sonne)"/><circle cx="{x}" cy="{y}" r="{r * .8}" fill="#ffe04d"/>'


def himmel(art="tag", sonne_an=True, wolken=True):
    s = f'<rect width="1000" height="880" fill="url(#{art})"/>'
    if art == "nacht":
        rnd = random.Random(7)
        s += "".join(f'<circle cx="{rnd.randint(0, 1000)}" cy="{rnd.randint(0, 420)}" r="{rnd.choice([2, 2, 3, 4])}" fill="#fff" opacity="{rnd.choice([.6, .8, 1])}"/>'
                     for _ in range(70))
        s += '<circle cx="820" cy="120" r="58" fill="#fff6c8"/><circle cx="845" cy="105" r="52" fill="url(#nacht)"/>'
        return s
    if sonne_an:
        s += sonne(860, 110) if art == "tag" else sonne(500, 470, 80)
    if wolken:
        s += wolke(120, 110, 1.0) + wolke(470, 70, .75) + wolke(690, 190, .6, op=.8)
    return s


def huegel(y=470, farbe1="#a8d98a", farbe2="#7fc062"):
    return (f'<path d="M0 {y} C180 {y - 90} 330 {y - 70} 480 {y - 20} C640 {y - 110} 820 {y - 90} 1000 {y - 30} V880 H0Z" fill="{farbe1}"/>'
            f'<path d="M0 {y + 40} C220 {y - 20} 420 {y + 10} 600 {y + 30} C760 {y - 10} 900 {y + 10} 1000 {y + 20} V880 H0Z" fill="{farbe2}"/>')


def rasen(y=520, blumen=True):
    s = f'<rect y="{y}" width="1000" height="{880 - y}" fill="url(#rasen)"/>'
    if blumen:
        rnd = random.Random(3)
        farben = ["#ff6b9a", "#ffd23f", "#ffffff", "#b88cff", "#ff8c42"]
        for _ in range(38):
            x, yy = rnd.randint(10, 990), rnd.randint(y + 30, 870)
            f = rnd.choice(farben)
            s += (f'<g transform="translate({x} {yy})"><path d="M0 0 V-14" stroke="#3c8a2e" stroke-width="3"/>'
                  + "".join(f'<circle cx="{dx}" cy="{dy - 18}" r="5" fill="{f}"/>' for dx, dy in ((-5, 0), (5, 0), (0, -5), (0, 5)))
                  + '<circle cx="0" cy="-18" r="3.5" fill="#ffcf33"/></g>')
        s += "".join(f'<path d="M{x} {yy} l6 -16 l5 16 l6 -12 l3 12" stroke="#3f8f30" stroke-width="3" fill="none"/>'
                     for x, yy in ((rnd.randint(0, 990), rnd.randint(y + 20, 870)) for _ in range(30)))
    return s


def zaun(y=430, farbe="#ffffff", h=100):
    s = f'<rect y="{y + 25}" width="1000" height="14" fill="{farbe}" stroke="#c9c2b5" stroke-width="2"/>'
    s += f'<rect y="{y + 65}" width="1000" height="14" fill="{farbe}" stroke="#c9c2b5" stroke-width="2"/>'
    for x in range(10, 1000, 52):
        s += f'<path d="M{x} {y + h} V{y + 12} L{x + 15} {y} L{x + 30} {y + 12} V{y + h}Z" fill="{farbe}" stroke="#c9c2b5" stroke-width="2"/>'
    return s


def baum(x, y, s=1.0, farbe="#4caf50"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-16" y="-10" width="32" height="120" rx="8" fill="#8d5a34"/>'
            f'<circle cx="0" cy="-90" r="85" fill="{farbe}"/><circle cx="-62" cy="-40" r="60" fill="{farbe}"/>'
            f'<circle cx="64" cy="-44" r="62" fill="{farbe}"/><circle cx="-20" cy="-120" r="50" fill="#fff" opacity=".12"/>'
            f'<ellipse cx="0" cy="112" rx="80" ry="14" fill="#000" opacity=".12"/></g>')


def tanne(x, y, s=1.0, farbe="#2e7d4f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="0" width="24" height="50" fill="#6d4426"/>'
            f'<path d="M0 -230 L70 -120 H40 L95 -40 H55 L110 20 H-110 L-55 -40 H-95 L-40 -120 H-70Z" fill="{farbe}"/>'
            f'<path d="M0 -230 L70 -120 H40 L95 -40 H55 L110 20 H0Z" fill="#000" opacity=".1"/></g>')


def haus(x, y, s=1.0, licht=False):
    fen = "#ffe082" if licht else "#bfe6ff"
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="-150" y="-150" width="300" height="200" fill="#f6e1c3" stroke="#d9b98f" stroke-width="4"/>'
            '<path d="M-180 -140 L0 -290 L180 -140Z" fill="#d9534f"/><path d="M0 -290 L180 -140 H120 L0 -250Z" fill="#000" opacity=".1"/>'
            '<rect x="60" y="-275" width="36" height="70" fill="#b0544f"/>'
            '<rect x="-35" y="-60" width="70" height="110" rx="8" fill="#8d5a34"/><circle cx="22" cy="0" r="5" fill="#ffd23f"/>'
            f'<rect x="-125" y="-115" width="70" height="60" fill="{fen}" stroke="#fff" stroke-width="6"/>'
            f'<rect x="55" y="-115" width="70" height="60" fill="{fen}" stroke="#fff" stroke-width="6"/>'
            '<path d="M-90 -115 V-55 M-125 -85 H-55 M90 -115 V-55 M55 -85 H125" stroke="#fff" stroke-width="5"/>'
            '<ellipse cx="0" cy="55" rx="190" ry="14" fill="#000" opacity=".1"/></g>')


def innen(wand="#fbe7c6", boden="url(#holz)", fenster=True, bild=True, nacht=False):
    s = f'<rect width="1000" height="880" fill="{wand}"/>'
    s += ''.join(f'<path d="M{x} 0 V610" stroke="#000" stroke-opacity=".035" stroke-width="22"/>' for x in range(40, 1000, 80))
    s += f'<rect y="610" width="1000" height="270" fill="{boden}"/>'
    s += ''.join(f'<path d="M0 {y} H1000" stroke="#7a4b22" stroke-opacity=".35" stroke-width="3"/>' for y in (660, 720, 790, 870))
    s += '<rect y="596" width="1000" height="18" fill="#fff" opacity=".85"/>'
    if fenster:
        himm = "url(#nacht)" if nacht else "url(#tag)"
        s += (f'<rect x="90" y="110" width="250" height="260" rx="10" fill="{himm}" stroke="#fff" stroke-width="16"/>'
              + ('<circle cx="270" cy="170" r="26" fill="#fff6c8"/>' if nacht else wolke(150, 220, .5) + sonne(290, 160, 26))
              + '<path d="M215 110 V370 M90 240 H340" stroke="#fff" stroke-width="12"/>'
              '<path d="M60 96 Q120 200 70 390 H40 V96Z M370 96 Q310 200 360 390 H390 V96Z" fill="#e57373"/>')
    if bild:
        s += ('<rect x="620" y="140" width="190" height="140" fill="#fff" stroke="#c48a4a" stroke-width="12"/>'
              '<path d="M635 265 L690 200 L730 240 L760 210 L795 265Z" fill="#7fc062"/>'
              '<circle cx="760" cy="180" r="16" fill="#ffd23f"/>')
    if nacht:
        s += '<rect width="1000" height="880" fill="#0d1640" opacity=".35"/>'
    return s


def bett(x=560, y=470, farbe="#7e9cf0"):
    return (f'<g transform="translate({x} {y})"><rect x="0" y="0" width="380" height="40" rx="10" fill="#8d5a34"/>'
            f'<rect x="-10" y="-120" width="40" height="250" rx="10" fill="#8d5a34"/>'
            f'<rect x="20" y="-40" width="350" height="70" rx="20" fill="{farbe}"/>'
            f'<rect x="30" y="-70" width="110" height="50" rx="22" fill="#fff"/>'
            f'<path d="M160 -40 Q260 -70 370 -40 V30 H160Z" fill="#fff" opacity=".35"/>'
            f'<rect x="0" y="40" width="20" height="100" fill="#6d4426"/><rect x="350" y="40" width="20" height="100" fill="#6d4426"/></g>')


def katzenkorb(x=230, y=700):
    return (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="20" rx="150" ry="42" fill="#c98b4a"/>'
            '<ellipse cx="0" cy="8" rx="128" ry="30" fill="#f3b7c8"/>'
            '<path d="M-150 20 Q0 90 150 20" stroke="#9c6331" stroke-width="10" fill="none"/></g>')


def tuer_innen(x=700):
    return (f'<rect x="{x}" y="200" width="220" height="410" rx="6" fill="#a8693a" stroke="#7a4b22" stroke-width="10"/>'
            f'<rect x="{x + 30}" y="235" width="160" height="150" rx="6" fill="#000" opacity=".1"/>'
            f'<rect x="{x + 30}" y="420" width="160" height="150" rx="6" fill="#000" opacity=".1"/>'
            f'<circle cx="{x + 190}" cy="420" r="11" fill="#ffd23f"/>'
            f'<rect x="{x - 10}" y="600" width="240" height="22" rx="6" fill="#4caf50" opacity=".8"/>')


def kueche():
    s = innen(wand="#e8f4f0", bild=False)
    s += ('<rect x="430" y="360" width="570" height="250" fill="#fafafa" stroke="#cfd8dc" stroke-width="4"/>'
          '<rect x="420" y="340" width="590" height="30" rx="6" fill="#90a4ae"/>'
          + ''.join(f'<rect x="{x}" y="395" width="120" height="190" rx="6" fill="#fff" stroke="#cfd8dc" stroke-width="4"/>'
                    f'<rect x="{x + 50}" y="410" width="20" height="8" rx="4" fill="#90a4ae"/>' for x in (450, 585, 720, 855))
          + '<rect x="450" y="120" width="500" height="150" rx="8" fill="#fff" stroke="#cfd8dc" stroke-width="4"/>'
          '<path d="M617 120 V270 M783 120 V270" stroke="#cfd8dc" stroke-width="4"/>'
          '<rect x="200" y="560" width="260" height="22" rx="6" fill="#a8693a"/><rect x="220" y="580" width="18" height="120" fill="#8d5a34"/>'
          '<rect x="420" y="580" width="18" height="120" fill="#8d5a34"/>')
    return s


def haustuer_aussen():
    s = himmel("tag", wolken=True)
    s += '<rect x="0" y="80" width="1000" height="560" fill="#f3dcc0"/>'
    s += ''.join(f'<path d="M0 {y} H1000" stroke="#d9b98f" stroke-width="3"/>' for y in range(120, 640, 40))
    s += '<path d="M-20 90 H1020 L1000 60 H0Z" fill="#c0504d"/>'
    s += ('<rect x="380" y="220" width="240" height="420" rx="10" fill="#2e7d6b" stroke="#fff" stroke-width="14"/>'
          '<rect x="420" y="260" width="160" height="110" rx="8" fill="#bfe6ff" stroke="#fff" stroke-width="6"/>'
          '<circle cx="585" cy="450" r="13" fill="#ffd23f"/><rect x="470" y="400" width="60" height="14" rx="5" fill="#ffd23f"/>'
          '<rect x="120" y="240" width="160" height="150" fill="#bfe6ff" stroke="#fff" stroke-width="10"/>'
          '<rect x="720" y="240" width="160" height="150" fill="#bfe6ff" stroke="#fff" stroke-width="10"/>'
          '<rect x="0" y="640" width="1000" height="240" fill="#bdbdbd"/>'
          '<rect x="340" y="640" width="320" height="40" fill="#9e9e9e"/><rect x="310" y="680" width="380" height="40" fill="#8d8d8d"/>'
          '<rect x="400" y="690" width="200" height="24" rx="6" fill="#a1683a"/>'
          '<g transform="translate(260 600)"><path d="M-40 0 H40 L30 60 H-30Z" fill="#d9774a"/><circle cx="0" cy="-30" r="45" fill="#4caf50"/><circle cx="-18" cy="-40" r="10" fill="#ff6b9a"/><circle cx="16" cy="-25" r="10" fill="#ffd23f"/></g>'
          '<g transform="translate(740 600)"><path d="M-40 0 H40 L30 60 H-30Z" fill="#d9774a"/><circle cx="0" cy="-30" r="45" fill="#4caf50"/><circle cx="14" cy="-42" r="10" fill="#ff6b9a"/></g>')
    return s


def garten(art="tag", mit_haus=False, mit_baum=True, mit_zaun=True):
    s = himmel(art) + huegel(470)
    if mit_haus:
        s += haus(250, 470, .85, licht=(art != "tag"))
    if mit_zaun:
        s += zaun(430)
    s += rasen(520)
    if mit_baum:
        s += baum(860, 470, 1.0)
    return s


def wald(art="tag"):
    s = himmel(art, sonne_an=False) + huegel(420, "#7cb87a", "#5f9e5c")
    s += ''.join(tanne(x, 470, .75, "#3f7f5a") for x in range(40, 1000, 120))
    s += f'<rect y="500" width="1000" height="380" fill="#5e9b4b"/>'
    s += '<path d="M380 880 C430 720 560 640 520 500 H600 C640 640 560 760 640 880Z" fill="#c9a26b"/>'
    s += tanne(90, 600, 1.15) + tanne(930, 610, 1.2, "#2a6b47") + tanne(260, 540, .9, "#357a52") + tanne(780, 540, .85)
    s += rasen(880, False)
    return s


def see():
    s = himmel("tag") + huegel(400, "#9ccf86", "#7dbb6a")
    s += '<rect y="430" width="1000" height="260" fill="url(#wasser)"/>'
    s += ''.join(f'<path d="M{x} {y} q20 -10 40 0" stroke="#fff" stroke-opacity=".6" stroke-width="4" fill="none"/>'
                 for x, y in ((80, 480), (300, 520), (560, 470), (760, 560), (200, 610), (880, 500), (450, 640)))
    s += '<path d="M0 660 C250 630 500 700 1000 650 V880 H0Z" fill="url(#rasen)"/>'
    s += ''.join(f'<path d="M{x} 700 V{600 + (x % 40)}" stroke="#5a7d2a" stroke-width="7"/><ellipse cx="{x}" cy="{595 + (x % 40)}" rx="8" ry="24" fill="#7b4a2a"/>'
                 for x in (40, 70, 940, 965))
    return s


def weide():
    s = himmel("tag") + huegel(450)
    s += ('<g transform="translate(150 470)"><rect x="-120" y="-180" width="240" height="180" fill="#c0392b"/>'
          '<path d="M-140 -170 L0 -270 L140 -170Z" fill="#8e2a20"/><rect x="-45" y="-110" width="90" height="110" fill="#f5e6c8"/>'
          '<path d="M-45 -110 L45 0 M45 -110 L-45 0" stroke="#c0392b" stroke-width="8"/></g>')
    s += rasen(500)
    for x in range(0, 1000, 110):
        s += f'<rect x="{x}" y="430" width="18" height="120" fill="#8d5a34"/>'
    s += '<rect y="455" width="1000" height="14" fill="#a1683a"/><rect y="500" width="1000" height="14" fill="#a1683a"/>'
    s += '<g transform="translate(880 640)"><ellipse cx="0" cy="0" rx="80" ry="55" fill="#e8c35a"/><path d="M-70 -10 H70 M-75 15 H75" stroke="#c9a23a" stroke-width="6"/></g>'
    return s


def tanzsaal():
    s = '<rect width="1000" height="880" fill="#efe1f7"/>'
    for x in range(60, 960, 300):
        s += (f'<rect x="{x}" y="120" width="260" height="420" rx="8" fill="#dff1fb" stroke="#c9b3d9" stroke-width="10"/>'
              f'<path d="M{x + 40} 160 L{x + 120} 160 L{x + 40} 300Z M{x + 150} 180 L{x + 200} 180 L{x + 100} 360Z" fill="#fff" opacity=".6"/>')
    s += '<rect y="380" width="1000" height="14" rx="7" fill="#c48a4a"/>'
    s += ''.join(f'<rect x="{x}" y="380" width="10" height="230" fill="#a8693a"/>' for x in (100, 500, 900))
    s += '<rect y="600" width="1000" height="280" fill="url(#holz)"/>'
    s += ''.join(f'<path d="M{x} 600 L{x - 60 + x // 10} 880" stroke="#7a4b22" stroke-opacity=".3" stroke-width="3"/>' for x in range(0, 1100, 90))
    s += ''.join(f'<path d="M{x} 0 V50" stroke="#999" stroke-width="3"/><circle cx="{x}" cy="62" r="18" fill="#fff3b0"/><circle cx="{x}" cy="62" r="60" fill="url(#licht)"/>'
                 for x in (150, 500, 850))
    return s


def fest():
    s = himmel("abend", wolken=False) + huegel(470, "#8cbf6c", "#6aa456") + rasen(520)
    s += baum(90, 470, .9) + baum(920, 470, .95)
    farben = ["#e63946", "#ffd23f", "#3a7bd5", "#27ae60", "#8e44ad", "#f08a24"]
    s += '<path d="M90 300 Q500 420 920 300" stroke="#555" stroke-width="3" fill="none"/>'
    for i in range(14):
        t = (i + .5) / 14
        x = 90 + 830 * t
        y = 300 + 4 * 120 * t * (1 - t) * .5 + 60 * 4 * t * (1 - t) * .5
        s += f'<path d="M{x - 18} {y} L{x + 18} {y} L{x} {y + 40}Z" fill="{farben[i % 6]}"/>'
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="#fff3b0"/><circle cx="{x}" cy="{y}" r="44" fill="url(#licht)"/>'
                 for x, y in ((250, 350), (500, 380), (750, 350)))
    s += '<rect x="380" y="640" width="260" height="20" rx="6" fill="#fff"/><rect x="400" y="660" width="14" height="90" fill="#8d5a34"/><rect x="606" y="660" width="14" height="90" fill="#8d5a34"/>'
    return s


def nacht_draussen(mit_haus=True):
    s = himmel("nacht") + huegel(500, "#24405e", "#1b3350")
    if mit_haus:
        s += haus(300, 520, .8, licht=True)
    s += '<rect y="560" width="1000" height="320" fill="#1f4a3a"/>'
    return s


HINTERGRUND = {
    "garten": lambda: garten(), "garten_haus": lambda: garten(mit_haus=True), "garten_abend": lambda: garten("abend", mit_haus=True),
    "wiese": lambda: garten(mit_zaun=False), "wald": wald, "see": see, "weide": weide, "tanzsaal": tanzsaal, "fest": fest,
    "nacht": nacht_draussen, "schlafzimmer": lambda: innen() + bett() + katzenkorb(),
    "schlafzimmer_nacht": lambda: innen(nacht=True) + bett() + katzenkorb() + '<rect width="1000" height="880" fill="#0d1640" opacity=".25"/>',
    "flur": lambda: innen(wand="#e3f0fb", fenster=True, bild=True) + tuer_innen(), "kueche": kueche,
    "haustuer": haustuer_aussen,
}


def hintergrund(name):
    return _svg(HINTERGRUND[name]())
