# -*- coding: utf-8 -*-
"""Erzeugt die ABC-Lerntafeln (DIN A4) als HTML, PDF und PNG-Vorschau.

Aufruf:  python generator/build.py
Ergebnis: ausgabe/pdf/*.pdf  und  ausgabe/vorschau/*.png
"""
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML_DIR = ROOT / "ausgabe" / "html"
PDF_DIR = ROOT / "ausgabe" / "pdf"
PNG_DIR = ROOT / "ausgabe" / "vorschau"
for d in (HTML_DIR, PDF_DIR, PNG_DIR):
    d.mkdir(parents=True, exist_ok=True)

EDGE_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
BROWSER = next(p for p in EDGE_CANDIDATES if pathlib.Path(p).exists())

ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
COLORS = ["#e63946", "#f08a24", "#d4a000", "#2a9d8f", "#3a7bd5", "#8e44ad", "#e84393", "#27ae60"]
PASTEL = ["#fde2e4", "#fde8d4", "#fff4c2", "#d6f2ee", "#dbe8fb", "#eadcf3", "#fbdcec", "#d7f3e1"]
SYL = ["#1d4ed8", "#dc2626"]  # Silbenfarben blau / rot


def color(i):
    return COLORS[i % len(COLORS)]


def pastel(i):
    return PASTEL[i % len(PASTEL)]


CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #fff; }
body { font-family: 'Comic Sans MS', 'Segoe UI', sans-serif; color: #2b2b2b;
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; overflow: hidden; position: relative;
        page-break-after: always; break-after: page; padding: 9mm; }
.frame { width: 100%; height: 100%; border: 3mm solid var(--c); border-radius: 10mm;
         position: relative; display: flex; flex-direction: column; align-items: center;
         background: var(--bg); padding: 6mm 7mm; }
h1 { font-size: 15mm; font-weight: 700; color: var(--c); letter-spacing: 1mm; }
.emoji { font-family: 'Segoe UI Emoji', 'Noto Color Emoji', sans-serif; }

/* --- Buchstaben-Tafel --- */
.badge { position: absolute; top: 5mm; left: 5mm; width: 24mm; height: 24mm; border-radius: 50%;
         background: var(--c); color: #fff; display: flex; flex-direction: column;
         align-items: center; justify-content: center; line-height: 1; }
.badge small { font-size: 3.6mm; }
.badge b { font-size: 11mm; }
.lc .frame { justify-content: space-between; padding: 4mm 7mm 4mm; }
.letters { display: flex; align-items: baseline; gap: 8mm; line-height: .95; }
.letters .up { font-size: 46mm; font-weight: 700; color: var(--c); }
.letters .lo { font-size: 31mm; font-weight: 700; color: var(--c); opacity: .75; }
.hero { position: relative; width: 110mm; height: 92mm; display: flex; align-items: center; justify-content: center; }
.hero .pic { width: 100%; height: 100%; }
.hero .emoji { font-size: 74mm; line-height: 1; }
.hero .over { position: absolute; left: 0; right: 0; top: 56%; text-align: center; font-size: 17mm;
              font-weight: 700; color: #fff; line-height: 1;
              -webkit-text-stroke: 1.6mm var(--c); paint-order: stroke fill; }
.hl { color: var(--c); font-weight: 700; }
.word { font-size: 19mm; font-weight: 700; line-height: 1; }
.word .wie { font-size: 7.5mm; color: #666; font-weight: 400; margin-left: 5mm; }
.extras { display: flex; gap: 5mm; width: 100%; }
.xcard { flex: 1; background: #fff; border-radius: 5mm; border: .9mm solid var(--c); display: flex;
         flex-direction: column; align-items: center; padding: 1.5mm 1mm 2mm; }
.xcard .emoji { font-size: 17mm; line-height: 1.15; }
.xcard .xw { font-size: 8.5mm; font-weight: 700; line-height: 1.1; }
.sent { width: 100%; background: #fff; border-radius: 5mm; padding: 2.5mm 6mm; font-size: 8mm; line-height: 1.45; }
.letters .up { font-size: 40mm; } .letters .lo { font-size: 27mm; }
.herorow { width: 100%; height: 96mm; display: flex; align-items: stretch; justify-content: space-between; }
.herorow .hero { width: 84mm; height: 96mm; }
.herorow .hero .emoji { font-size: 64mm; }
.side { width: 42mm; display: flex; flex-direction: column; gap: 3mm; }
.xcard.sc { flex: 1; justify-content: center; padding: 1mm; }
.xcard.sc .emoji { font-size: 16mm; line-height: 1.1; }
.lc .sent { font-size: 7.5mm; line-height: 1.4; }
.table { width: 100%; display: grid; grid-template-columns: repeat(26, 1fr); border: .4mm solid #bbb;
         border-radius: 2mm; overflow: hidden; background: #fff; }
.tc { display: flex; flex-direction: column; align-items: center; border-left: .3mm solid #ddd; line-height: 1.15; }
.tc:first-child { border-left: none; }
.tc .tn { font-size: 3.3mm; color: #888; width: 100%; text-align: center; border-bottom: .3mm solid #ddd; padding: .4mm 0; }
.tc .tl { font-size: 4.8mm; font-weight: 700; color: #777; padding: .5mm 0; }
.tc.on { background: var(--c); }
.tc.on .tn, .tc.on .tl { color: #fff; font-weight: 700; }
.strip { width: 100%; display: flex;
         justify-content: space-between; font-size: 5.2mm; font-weight: 700; color: #999; }
.strip span { width: 6.2mm; height: 6.2mm; display: flex; align-items: center; justify-content: center; }
.strip .on { background: var(--c); color: #fff; border-radius: 50%; }

/* --- ABC-Poster --- */
.grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 3mm; width: 100%;
        flex: 1; margin-top: 4mm; }
.tile { border-radius: 5mm; border: 1.2mm solid; position: relative; display: flex;
        align-items: center; justify-content: center; gap: 1.5mm; line-height: 1; }
.tile .n { position: absolute; top: 1.5mm; left: 1.5mm; width: 8mm; height: 8mm; border-radius: 50%;
           color: #fff; font-size: 4.6mm; font-weight: 700; display: flex;
           align-items: center; justify-content: center; }
.tile .U { font-size: 21mm; font-weight: 700; }
.tile .L { font-size: 13mm; font-weight: 700; opacity: .75; }
.tile.only .U { font-size: 25mm; }
.sub { font-size: 6mm; color: #666; margin-top: 2mm; }

/* --- Wörter --- */
.words { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; width: 100%; flex: 1; margin-top: 4mm; }
.wcard { background: #fff; border-radius: 6mm; border: 1mm solid #e5e5e5; display: flex;
         align-items: center; gap: 4mm; padding: 2mm 4mm; }
.wcard .emoji { font-size: 17mm; line-height: 1; }
.wcard .w { font-size: 12mm; font-weight: 700; letter-spacing: .6mm; line-height: 1.1; }
.wcard .s { font-size: 5.5mm; color: #777; }
.legend { font-size: 5.5mm; color: #555; margin-top: 2mm; }

/* --- Namen --- */
.nameblock { width: 100%; background: #fff; border-radius: 7mm; padding: 4mm 4mm; margin-top: 4mm;
             display: flex; flex-direction: column; align-items: center; }
.nameblock .who { font-size: 9mm; font-weight: 700; margin-bottom: 4mm; }
.nrow { display: flex; gap: 2.5mm; justify-content: center; }
.ntile { display: flex; flex-direction: column; align-items: center; gap: 1.5mm; }
.ntile .box { border-radius: 4mm; color: #fff; font-weight: 700; display: flex;
              align-items: center; justify-content: center; line-height: 1; }
.ntile .num { border-radius: 50%; border: .8mm solid; font-weight: 700; display: flex;
              align-items: center; justify-content: center; }
.quiz { font-size: 6.5mm; margin-top: 4mm; text-align: center; color: #444; line-height: 1.5; }
"""


def page(inner, c, bg, extra_cls=""):
    return f'<section class="page {extra_cls}" style="--c:{c};--bg:{bg}"><div class="frame">{inner}</div></section>'


def html_doc(title, pages):
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{CSS}</style></head><body>{"".join(pages)}</body></html>')


# ---------------------------------------------------------------- Bilder (eigene SVG-Zeichnungen)
def svg_apfel(word):
    return f'''<svg class="pic" viewBox="0 0 400 400">
  <ellipse cx="200" cy="372" rx="120" ry="14" fill="#000" opacity=".08"/>
  <path d="M200 112 C150 72 58 92 58 196 C58 300 132 362 200 340 C268 362 342 300 342 196 C342 92 250 72 200 112Z" fill="#e63946"/>
  <path d="M200 112 C150 72 58 92 58 196 C58 300 132 362 200 340" fill="none" stroke="#c1121f" stroke-width="6" opacity=".35"/>
  <ellipse cx="115" cy="170" rx="22" ry="40" fill="#fff" opacity=".35" transform="rotate(20 115 170)"/>
  <path d="M200 115 C198 90 204 66 214 46" stroke="#6b3e1f" stroke-width="12" stroke-linecap="round" fill="none"/>
  <path d="M212 70 C240 30 300 40 310 62 C280 92 236 92 212 70Z" fill="#2fbf71"/>
  <path d="M214 69 C250 62 280 60 306 62" stroke="#1e8a4f" stroke-width="3" fill="none"/>
  <text x="200" y="248" text-anchor="middle" font-size="76" font-weight="700" fill="#fff"
        font-family="Comic Sans MS" stroke="#9d0208" stroke-width="3" paint-order="stroke">{word}</text>
</svg>'''


def svg_baum(word):
    return f'''<svg class="pic" viewBox="0 0 400 400">
  <ellipse cx="200" cy="372" rx="150" ry="18" fill="#7cc26b"/>
  <path d="M170 380 L178 240 L222 240 L230 380Z" fill="#8b5a2b"/>
  <path d="M200 270 L160 230 M205 290 L245 250" stroke="#8b5a2b" stroke-width="14" stroke-linecap="round"/>
  <circle cx="120" cy="185" r="72" fill="#3fa34d"/>
  <circle cx="280" cy="185" r="72" fill="#3fa34d"/>
  <circle cx="200" cy="120" r="95" fill="#4cb85c"/>
  <circle cx="200" cy="205" r="85" fill="#4cb85c"/>
  <circle cx="150" cy="105" r="11" fill="#e63946"/><circle cx="270" cy="140" r="11" fill="#e63946"/>
  <circle cx="110" cy="220" r="11" fill="#e63946"/><circle cx="290" cy="225" r="11" fill="#e63946"/>
  <circle cx="235" cy="70" r="11" fill="#e63946"/>
  <text x="200" y="195" text-anchor="middle" font-size="84" font-weight="700" fill="#fff"
        font-family="Comic Sans MS" stroke="#1f6b2a" stroke-width="4" paint-order="stroke">{word}</text>
</svg>'''


def svg_hund(word):
    return f'''<svg class="pic" viewBox="0 0 400 400">
  <ellipse cx="210" cy="372" rx="150" ry="14" fill="#000" opacity=".08"/>
  <path d="M330 230 C370 210 380 170 360 150" stroke="#c8873e" stroke-width="18" stroke-linecap="round" fill="none"/>
  <rect x="115" y="280" width="34" height="85" rx="16" fill="#c8873e"/>
  <rect x="285" y="280" width="34" height="85" rx="16" fill="#c8873e"/>
  <ellipse cx="225" cy="255" rx="135" ry="78" fill="#e0a458"/>
  <rect x="160" y="290" width="34" height="80" rx="16" fill="#e0a458"/>
  <rect x="250" y="290" width="34" height="80" rx="16" fill="#e0a458"/>
  <ellipse cx="112" cy="170" rx="30" ry="58" fill="#8b5a2b" transform="rotate(25 112 170)"/>
  <circle cx="125" cy="150" r="68" fill="#e0a458"/>
  <ellipse cx="182" cy="150" rx="24" ry="52" fill="#8b5a2b" transform="rotate(-25 182 150)"/>
  <ellipse cx="88" cy="178" rx="40" ry="30" fill="#f6d7a7"/>
  <ellipse cx="66" cy="166" rx="15" ry="11" fill="#2b2b2b"/>
  <circle cx="118" cy="128" r="10" fill="#2b2b2b"/><circle cx="121" cy="125" r="3.5" fill="#fff"/>
  <path d="M75 195 C88 210 104 208 112 196" stroke="#2b2b2b" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M92 204 C92 222 106 226 108 206" fill="#ff7b9c"/>
  <text x="240" y="282" text-anchor="middle" font-size="80" font-weight="700" fill="#fff"
        font-family="Comic Sans MS" stroke="#8b5a2b" stroke-width="4" paint-order="stroke">{word}</text>
</svg>'''


def svg_schwein(word):
    """Eigene Figur: Schweinchen 'Pia' (frontal, rund) - bewusst keine Kopie einer Serienfigur."""
    return f'''<svg class="pic" viewBox="0 0 400 400">
  <ellipse cx="200" cy="378" rx="120" ry="12" fill="#000" opacity=".08"/>
  <rect x="150" y="330" width="40" height="42" rx="14" fill="#f48fb1"/>
  <rect x="210" y="330" width="40" height="42" rx="14" fill="#f48fb1"/>
  <ellipse cx="170" cy="372" rx="24" ry="9" fill="#6d4c41"/><ellipse cx="230" cy="372" rx="24" ry="9" fill="#6d4c41"/>
  <path d="M112 300 C112 230 150 205 200 205 C250 205 288 230 288 300 C288 340 250 348 200 348 C150 348 112 340 112 300Z" fill="#ffd166"/>
  <path d="M120 270 H280 M114 305 H286" stroke="#f4a261" stroke-width="10"/>
  <circle cx="104" cy="270" r="22" fill="#f8a5c2"/><circle cx="296" cy="270" r="22" fill="#f8a5c2"/>
  <path d="M110 70 L132 20 L168 64Z" fill="#f48fb1"/><path d="M290 70 L268 20 L232 64Z" fill="#f48fb1"/>
  <circle cx="200" cy="130" r="98" fill="#f8a5c2"/>
  <circle cx="140" cy="160" r="17" fill="#f06292" opacity=".55"/><circle cx="260" cy="160" r="17" fill="#f06292" opacity=".55"/>
  <ellipse cx="200" cy="150" rx="44" ry="32" fill="#f48fb1"/>
  <ellipse cx="185" cy="150" rx="8" ry="12" fill="#c2185b"/><ellipse cx="215" cy="150" rx="8" ry="12" fill="#c2185b"/>
  <circle cx="160" cy="105" r="12" fill="#2b2b2b"/><circle cx="240" cy="105" r="12" fill="#2b2b2b"/>
  <circle cx="164" cy="101" r="4" fill="#fff"/><circle cx="244" cy="101" r="4" fill="#fff"/>
  <path d="M172 196 C188 212 212 212 228 196" stroke="#c2185b" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M170 40 C180 20 200 22 200 36 C204 20 226 22 228 42" fill="#e84393"/>
  <text x="200" y="300" text-anchor="middle" font-size="64" font-weight="700" fill="#e84393"
        font-family="Comic Sans MS" stroke="#fff" stroke-width="5" paint-order="stroke">{word}</text>
</svg>'''


def svg_qualle(word):
    return f'''<svg class="pic" viewBox="0 0 400 400">
  <g stroke="#b388eb" stroke-width="12" fill="none" stroke-linecap="round">
    <path d="M110 230 C95 270 125 300 105 340 C95 360 110 375 115 385"/>
    <path d="M160 235 C150 280 180 310 160 350 C152 368 165 380 170 388"/>
    <path d="M240 235 C250 280 220 310 240 350 C248 368 235 380 230 388"/>
    <path d="M290 230 C305 270 275 300 295 340 C305 360 290 375 285 385"/>
  </g>
  <path d="M60 230 C60 120 130 60 200 60 C270 60 340 120 340 230 C300 250 260 225 230 245 C210 255 190 255 170 245 C140 225 100 250 60 230Z" fill="#c9a7f5"/>
  <ellipse cx="140" cy="115" rx="30" ry="16" fill="#fff" opacity=".45" transform="rotate(-25 140 115)"/>
  <circle cx="165" cy="200" r="10" fill="#2b2b2b"/><circle cx="235" cy="200" r="10" fill="#2b2b2b"/>
  <path d="M185 220 C195 230 205 230 215 220" stroke="#2b2b2b" stroke-width="4" fill="none" stroke-linecap="round"/>
  <text x="200" y="165" text-anchor="middle" font-size="64" font-weight="700" fill="#fff"
        font-family="Comic Sans MS" stroke="#7b3fc4" stroke-width="4" paint-order="stroke">{word}</text>
</svg>'''


def svg_xylofon(word):
    bars = ""
    cols = ["#e63946", "#f08a24", "#f2c200", "#27ae60", "#2a9d8f", "#3a7bd5", "#8e44ad"]
    for k, cl in enumerate(cols):
        x = 70 + k * 40
        h = 210 - k * 18
        y = 200 - h / 2
        bars += f'<rect x="{x}" y="{y}" width="32" height="{h}" rx="8" fill="{cl}"/>'
        bars += f'<circle cx="{x + 16}" cy="{y + 14}" r="4" fill="#fff" opacity=".8"/><circle cx="{x + 16}" cy="{y + h - 14}" r="4" fill="#fff" opacity=".8"/>'
    return f'''<svg class="pic" viewBox="0 0 400 400">
  <ellipse cx="200" cy="360" rx="150" ry="14" fill="#000" opacity=".08"/>
  <path d="M60 110 L345 150 M60 290 L345 250" stroke="#8b5a2b" stroke-width="14" stroke-linecap="round"/>
  {bars}
  <path d="M110 330 L250 300" stroke="#8b5a2b" stroke-width="8" stroke-linecap="round"/><circle cx="255" cy="299" r="15" fill="#e63946"/>
  <path d="M150 350 L300 330" stroke="#8b5a2b" stroke-width="8" stroke-linecap="round"/><circle cx="305" cy="329" r="15" fill="#3a7bd5"/>
  <text x="200" y="222" text-anchor="middle" font-size="62" font-weight="700" fill="#fff"
        font-family="Comic Sans MS" stroke="#333" stroke-width="5" paint-order="stroke">{word}</text>
</svg>'''


SVGS = {"Apfel": svg_apfel, "Baum": svg_baum, "Hund": svg_hund, "Pia": svg_schwein,
        "Qualle": svg_qualle, "Xylofon": svg_xylofon}

# Buchstabe: (Hauptwort, Emoji falls kein eigenes Bild, [(Wort, Emoji) x3], [3 Sätze])
LETTERS = {
    "A": ("Apfel", "", [("Affe", "🐒"), ("Ameise", "🐜"), ("Auto", "🚗")],
          ["Der Apfel ist rot und lecker.", "Der Affe isst eine Banane.", "Mama fährt mit dem Auto."]),
    "B": ("Baum", "", [("Ball", "⚽"), ("Banane", "🍌"), ("Bär", "🐻")],
          ["Der Baum ist eine Pflanze.", "Am Baum wachsen Äpfel.", "Der Bär spielt mit dem Ball."]),
    "C": ("Chamäleon", "🦎", [("Clown", "🤡"), ("Computer", "💻"), ("Cowboy", "🤠")],
          ["Das Chamäleon kann die Farbe wechseln.", "Der Clown ist lustig.", "Papa hat einen Computer."]),
    "D": ("Dino", "🦕", [("Delfin", "🐬"), ("Drache", "🐉"), ("Dose", "🥫")],
          ["Der Dino ist sehr groß.", "Der Delfin schwimmt im Meer.", "Der Drache kann fliegen."]),
    "E": ("Elefant", "🐘", [("Ente", "🦆"), ("Eis", "🍦"), ("Ei", "🥚")],
          ["Der Elefant hat einen langen Rüssel.", "Die Ente sagt quak.", "Ein Eis ist lecker."]),
    "F": ("Fisch", "🐟", [("Frosch", "🐸"), ("Fuchs", "🦊"), ("Fahrrad", "🚲")],
          ["Der Fisch kann schwimmen.", "Der Frosch hüpft ins Wasser.", "Papa fährt Fahrrad."]),
    "G": ("Giraffe", "🦒", [("Geschenk", "🎁"), ("Gurke", "🥒"), ("Gabel", "🍴")],
          ["Die Giraffe hat einen langen Hals.", "Lina bekommt ein Geschenk.", "Die Gurke ist grün."]),
    "H": ("Hund", "", [("Handy", "📱"), ("Herz", "❤️"), ("Hut", "🎩")],
          ["Der Hund mag gerne Knochen.", "Der Hund wedelt mit dem Schwanz.", "Hallo Hund, hast du Hunger?"]),
    "I": ("Igel", "🦔", [("Isabella", "👧"), ("Insel", "🏝️"), ("Insekt", "🐞")],
          ["Der Igel hat viele Stacheln.", "Isabella mag den Igel.", "Die Insel ist im Meer."]),
    "J": ("Jacke", "🧥", [("Junge", "👦"), ("Jeans", "👖"), ("Joghurt", "🥛")],
          ["Die Jacke ist warm.", "Der Junge trägt eine Jeans.", "Ja, ich mag Joghurt!"]),
    "K": ("Katze", "🐱", [("Kuh", "🐄"), ("Käse", "🧀"), ("Krone", "👑")],
          ["Die Katze sagt miau.", "Die Kuh gibt Milch.", "Der König hat eine Krone."]),
    "L": ("Löwe", "🦁", [("Lina", "👧"), ("Lama", "🦙"), ("Lampe", "💡")],
          ["Der Löwe ist stark.", "Lina mag Lamas.", "Die Lampe ist an."]),
    "M": ("Maus", "🐭", [("Mama", "👩"), ("Mond", "🌙"), ("Milch", "🥛")],
          ["Die Maus mag Käse.", "Mama trinkt Milch.", "Der Mond ist hell."]),
    "N": ("Nashorn", "🦏", [("Nudeln", "🍝"), ("Nase", "👃"), ("Nuss", "🥜")],
          ["Das Nashorn hat ein Horn.", "Nudeln sind lecker.", "Meine Nase kann riechen."]),
    "O": ("Oktopus", "🐙", [("Oma", "👵"), ("Opa", "👴"), ("Ohr", "👂")],
          ["Der Oktopus hat acht Arme.", "Oma und Opa kommen heute.", "Ich höre mit dem Ohr."]),
    "P": ("Pia", "", [("Pizza", "🍕"), ("Pinguin", "🐧"), ("Pferd", "🐴")],
          ["Pia ist ein Schwein.", "Pia macht gerne Quatsch.", "Pia isst gerne Pizza."]),
    "Q": ("Qualle", "", [("Quadrat", "🟥"), ("Quiz", "❓"), ("Quatsch", "🤪")],
          ["Die Qualle lebt im Meer.", "Das Quadrat hat vier Ecken.", "Die Ente macht quak, quak."]),
    "R": ("Rakete", "🚀", [("Regenbogen", "🌈"), ("Rose", "🌹"), ("Roboter", "🤖")],
          ["Die Rakete fliegt zum Mond.", "Der Regenbogen ist bunt.", "Der Roboter kann tanzen."]),
    "S": ("Sonne", "☀️", [("Stern", "⭐"), ("Schnecke", "🐌"), ("Sofa", "🛋️")],
          ["Die Sonne scheint.", "Die Schnecke ist langsam.", "Am Himmel ist ein Stern."]),
    "T": ("Teddy", "🧸", [("Tiger", "🐯"), ("Tomate", "🍅"), ("Torte", "🎂")],
          ["Der Teddy ist weich.", "Der Tiger hat Streifen.", "Die Torte ist süß."]),
    "U": ("Uhr", "⏰", [("Ufo", "🛸"), ("Uhu", "🦉"), ("Unterhemd", "👕")],
          ["Die Uhr macht tick tack.", "Das Ufo fliegt.", "Der Uhu ist in der Nacht wach."]),
    "V": ("Vogel", "🐦", [("Vulkan", "🌋"), ("Vase", "🏺"), ("Vier", "4️⃣")],
          ["Der Vogel kann fliegen.", "Der Vulkan ist heiß.", "Vier Vögel sitzen im Baum."]),
    "W": ("Wal", "🐳", [("Wolke", "☁️"), ("Wasser", "💧"), ("Wurst", "🌭")],
          ["Der Wal ist riesig.", "Die Wolke ist weiß.", "Wasser ist nass."]),
    "X": ("Xylofon", "", [("Taxi", "🚕"), ("Hexe", "🧙"), ("Box", "📦")],
          ["Lina spielt Xylofon.", "Das Taxi ist gelb.", "Die Hexe hat einen Besen."]),
    "Y": ("Yoga", "🧘", [("Baby", "👶"), ("Pony", "🐴"), ("Yak", "🐃")],
          ["Mama macht Yoga.", "Das Baby schläft.", "Das Pony ist klein."]),
    "Z": ("Zebra", "🦓", [("Zahn", "🦷"), ("Zug", "🚂"), ("Zitrone", "🍋")],
          ["Das Zebra hat Streifen.", "Der Zug fährt schnell.", "Die Zitrone ist sauer."]),
}


def hl(text, letter):
    """Hebt den Lernbuchstaben (groß und klein) farbig hervor."""
    return "".join(f'<span class="hl">{ch}</span>' if ch.upper() == letter else ch for ch in text)


def strip(active):
    """Tabelle: oben die Nummer, darunter der Buchstabe; der aktuelle ist farbig."""
    cols = "".join(f'<div class="tc{" on" if ch == active else ""}"><span class="tn">{k}</span>'
                   f'<span class="tl">{ch}</span></div>' for k, ch in enumerate(ABC, 1))
    return f'<div class="table">{cols}</div>'


# Zusätzliche Bilder links/rechts vom Hauptbild + 4. Satz (Buchstabe -> ([(Wort, Emoji) x4], Satz))
SIDE = {
    "A": ([("Ananas", "🍍"), ("Anker", "⚓"), ("Ampel", "🚦"), ("Auge", "👁️"), ("Arm", "💪"), ("Adler", "🦅")],
          "Die Ampel ist grün."),
    "B": ([("Biene", "🐝"), ("Blume", "🌸"), ("Brot", "🍞"), ("Bus", "🚌"), ("Buch", "📖"), ("Burg", "🏰")],
          "Die Biene fliegt zur Blume."),
    "C": ([("Cola", "🥤"), ("Christbaum", "🎄"), ("Cupcake", "🧁"), ("City", "🏙️"), ("Comic", "💬"), ("Creme", "🧴")],
          "Der Christbaum ist bunt."),
    "D": ([("Dusche", "🚿"), ("Daumen", "👍"), ("Diamant", "💎"), ("Donut", "🍩"), ("Dorf", "🏘️"), ("Dackel", "🐕")],
          "Der Donut ist süß."),
    "E": ([("Erdbeere", "🍓"), ("Eule", "🦉"), ("Engel", "👼"), ("Einhorn", "🦄"), ("Erde", "🌍"), ("Euro", "💶")],
          "Die Eule schläft am Tag."),
    "F": ([("Feuer", "🔥"), ("Flugzeug", "✈️"), ("Fuß", "🦶"), ("Fee", "🧚"), ("Fahne", "🚩"), ("Feuerwehr", "🚒")],
          "Das Flugzeug fliegt hoch."),
    "G": ([("Geist", "👻"), ("Gitarre", "🎸"), ("Glocke", "🔔"), ("Gorilla", "🦍"), ("Gras", "🌿"), ("Geld", "💰")],
          "Der Geist sagt buh."),
    "H": ([("Haus", "🏠"), ("Hase", "🐰"), ("Hand", "✋"), ("Hahn", "🐓"), ("Hai", "🦈"), ("Hose", "👖")],
          "Der Hase hüpft im Garten."),
    "I": ([("Instrument", "🎺"), ("Kiwi", "🥝"), ("Pilz", "🍄"), ("Bild", "🖼️"), ("Kino", "🎬"), ("Bein", "🦵")],
          "Isabella isst eine Kiwi."),
    "J": ([("Jongleur", "🤹"), ("Jeep", "🚙"), ("Jaguar", "🐆"), ("Judo", "🥋"), ("Jacht", "⛵"), ("Juwel", "💎")],
          "Der Jaguar ist schnell."),
    "K": ([("Kuchen", "🍰"), ("Kerze", "🕯️"), ("Kirsche", "🍒"), ("Keks", "🍪"), ("Koffer", "🧳"), ("Kamel", "🐫")],
          "Lina isst einen Keks."),
    "L": ([("Löffel", "🥄"), ("Lolli", "🍭"), ("Luftballon", "🎈"), ("Laster", "🚚"), ("Laub", "🍂"), ("Leopard", "🐆")],
          "Der Luftballon ist rot."),
    "M": ([("Möhre", "🥕"), ("Melone", "🍉"), ("Muschel", "🐚"), ("Motorrad", "🏍️"), ("Mund", "👄"), ("Mütze", "🧢")],
          "Die Maus mag Möhren."),
    "N": ([("Nacht", "🌃"), ("Nebel", "🌫️"), ("Nikolaus", "🎅"), ("Nilpferd", "🦛"), ("Note", "🎵"), ("Nagellack", "💅")],
          "In der Nacht ist es dunkel."),
    "O": ([("Orange", "🍊"), ("Ostern", "🐣"), ("Obst", "🍎"), ("Ozean", "🌊"), ("Ochse", "🐂"), ("Ordner", "📁")],
          "Die Orange ist rund."),
    "P": ([("Panda", "🐼"), ("Papagei", "🦜"), ("Pommes", "🍟"), ("Polizei", "🚓"), ("Pirat", "🏴‍☠️"), ("Palme", "🌴")],
          "Pia mag Pommes."),
    "Q": ([("Quark", "🥣"), ("Quelle", "⛲"), ("Quietscheente", "🐤"), ("Qualm", "💨"), ("Quittung", "🧾"), ("Aquarium", "🐠")],
          "Im Aquarium sind Fische."),
    "R": ([("Ratte", "🐀"), ("Raupe", "🐛"), ("Ring", "💍"), ("Rucksack", "🎒"), ("Reh", "🦌"), ("Radio", "📻")],
          "Die Raupe frisst ein Blatt."),
    "S": ([("Schaf", "🐑"), ("Schlange", "🐍"), ("Schere", "✂️"), ("Schuh", "👟"), ("Seife", "🧼"), ("Spinne", "🕷️")],
          "Die Schlange ist lang."),
    "T": ([("Tasse", "☕"), ("Telefon", "☎️"), ("Traktor", "🚜"), ("Trommel", "🥁"), ("Tanne", "🌲"), ("Taube", "🕊️")],
          "Der Traktor fährt auf dem Feld."),
    "U": ([("U-Bahn", "🚇"), ("Umschlag", "✉️"), ("Urlaub", "🏖️"), ("Blume", "🌸"), ("Turm", "🗼"), ("Kugel", "🔮")],
          "Im Urlaub gehen wir zum Meer."),
    "V": ([("Vampir", "🧛"), ("Videospiel", "🎮"), ("Violine", "🎻"), ("Vollmond", "🌕"), ("Volleyball", "🏐"), ("Vater", "👨")],
          "Der Vollmond ist rund."),
    "W": ([("Wolf", "🐺"), ("Würfel", "🎲"), ("Waage", "⚖️"), ("Weintraube", "🍇"), ("Wind", "🌬️"), ("Welt", "🌎")],
          "Der Wolf heult laut."),
    "X": ([("Saxofon", "🎷"), ("Boxer", "🥊"), ("Fax", "📠"), ("Nixe", "🧜‍♀️"), ("Lexikon", "📚"), ("Hexenbesen", "🧹")],
          "Die Nixe schwimmt im Meer."),
    "Y": ([("Yacht", "⛵"), ("Party", "🎉"), ("Gymnastik", "🤸"), ("Python", "🐍"), ("Teddy", "🧸"), ("Handy", "📱")],
          "Wir feiern eine Party."),
    "Z": ([("Zelt", "⛺"), ("Zauberer", "🧙‍♂️"), ("Ziege", "🐐"), ("Zirkus", "🎪"), ("Zeitung", "📰"), ("Zucker", "🍬")],
          "Die Ziege frisst Gras."),
}


def side_cards(items, letter):
    out = []
    for w, e in items:
        fs = min(8.5, 62 / len(w))
        out.append(f'<div class="xcard sc"><span class="emoji">{e}</span>'
                   f'<span class="xw" style="font-size:{fs:.1f}mm">{hl(w, letter)}</span></div>')
    return out


def letter_card(letter):
    word, emo, extras, sentences = LETTERS[letter]
    side, extra_sentence = SIDE.get(letter, ([], None))
    if extra_sentence:
        sentences = sentences + [extra_sentence]
    i = ABC.index(letter)
    c, bg = color(i), pastel(i)
    if word in SVGS:
        hero = f'<div class="hero">{SVGS[word](word)}</div>'
    else:
        hero = f'<div class="hero"><span class="emoji">{emo}</span><span class="over">{word}</span></div>'
    if side:
        sc = side_cards(side, letter)
        half = len(sc) // 2
        hero = (f'<div class="herorow"><div class="side">{"".join(sc[:half])}</div>{hero}'
                f'<div class="side">{"".join(sc[half:])}</div></div>')
    xcards = "".join(f'<div class="xcard"><span class="emoji">{e}</span><span class="xw">{hl(w, letter)}</span></div>'
                     for w, e in extras)
    sent = "".join(f'<div>{hl(s, letter)}</div>' for s in sentences)
    inner = (f'<div class="badge"><small>Nr.</small><b>{i + 1}</b></div>'
             f'<div class="letters"><span class="up">{letter}</span><span class="lo">{letter.lower()}</span></div>'
             f'{hero}'
             f'<div class="word">{hl(word, letter)}<span class="wie">{letter} wie {word}</span></div>'
             f'<div class="extras">{xcards}</div>'
             f'<div class="sent">{sent}</div>'
             + strip(letter))
    return page(inner, c, bg, "lc")


def abc_poster(with_lower=True):
    tiles = []
    for i, ch in enumerate(ABC):
        c, bg = color(i), pastel(i)
        lo = f'<span class="L" style="color:{c}">{ch.lower()}</span>' if with_lower else ""
        tiles.append(f'<div class="tile {"" if with_lower else "only"}" style="border-color:{c};background:{bg}">'
                     f'<span class="n" style="background:{c}">{i + 1}</span>'
                     f'<span class="U" style="color:{c}">{ch}</span>{lo}</div>')
    for j, (up, lo) in enumerate([("Ä", "ä"), ("Ö", "ö"), ("Ü", "ü"), ("ß", "")]):
        c = "#888"
        lo_html = f'<span class="L" style="color:{c}">{lo}</span>' if (with_lower and lo) else ""
        tiles.append(f'<div class="tile {"" if with_lower else "only"}" style="border-color:#ccc;background:#f4f4f4;border-style:dashed">'
                     f'<span class="n emoji" style="background:none;font-size:5mm;top:auto;bottom:1mm;left:auto;right:1mm">⭐</span>'
                     f'<span class="U" style="color:{c}">{up}</span>{lo_html}</div>')
    title = "Das ABC"
    sub = "Großbuchstabe, kleiner Buchstabe und seine Nummer" if with_lower else "Jeder Buchstabe hat eine Nummer"
    inner = f'<h1>{title}</h1><div class="sub">{sub}</div><div class="grid">{"".join(tiles)}</div>'
    return page(inner, "#3a7bd5", "#fff")


# Wörter: (Silben, Emoji)
WORDS = [
    (["MA", "MA"], "👩"), (["PA", "PA"], "👨"),
    (["O", "MA"], "👵"), (["O", "PA"], "👴"),
    (["LA", "MA"], "🦙"), (["LI", "LA"], "🟣"),
    (["EIS"], "🍦"), (["AU", "TO"], "🚗"),
    (["SO", "FA"], "🛋️"), (["RO", "SE"], "🌹"),
    (["NA", "SE"], "👃"), (["MAUS"], "🐭"),
]


WORDS_TIERE = [
    (["HUND"], "🐶"), (["KAT", "ZE"], "🐱"), (["HA", "SE"], "🐰"), (["PO", "NY"], "🐴"),
    (["KUH"], "🐄"), (["EN", "TE"], "🦆"), (["AF", "FE"], "🐒"), (["BÄR"], "🐻"),
    (["LÖ", "WE"], "🦁"), (["ZE", "BRA"], "🦓"), (["TI", "GER"], "🐯"), (["FISCH"], "🐟"),
]
WORDS_ESSEN = [
    (["BROT"], "🍞"), (["MILCH"], "🥛"), (["KÄ", "SE"], "🧀"), (["NU", "DELN"], "🍝"),
    (["PIZ", "ZA"], "🍕"), (["TO", "MA", "TE"], "🍅"), (["BA", "NA", "NE"], "🍌"), (["A", "NA", "NAS"], "🍍"),
    (["MÖH", "RE"], "🥕"), (["MAIS"], "🌽"), (["KU", "CHEN"], "🍰"), (["ME", "LO", "NE"], "🍉"),
]
WORDS_ZUHAUSE = [
    (["BETT"], "🛏️"), (["TÜR"], "🚪"), (["LAM", "PE"], "💡"), (["UHR"], "⏰"),
    (["BUCH"], "📖"), (["BALL"], "⚽"), (["TED", "DY"], "🧸"), (["TAS", "SE"], "☕"),
    (["HO", "SE"], "👖"), (["SO", "CKE"], "🧦"), (["SCHU", "LE"], "🏫"), (["HAUS"], "🏠"),
]
WORDS_NATUR = [
    (["SON", "NE"], "☀️"), (["MOND"], "🌙"), (["STERN"], "⭐"), (["BAUM"], "🌳"),
    (["BLU", "ME"], "🌸"), (["RE", "GEN"], "🌧️"), (["WOL", "KE"], "☁️"), (["SCHNEE"], "❄️"),
    (["BERG"], "⛰️"), (["MEER"], "🌊"), (["FEU", "ER"], "🔥"), (["BLATT"], "🍃"),
]


def words_page(title="Erste Wörter", words=None, c="#27ae60", bg="#f0faf3"):
    words = words or WORDS
    cards = []
    for syls, emo in words:
        w = "".join(f'<span style="color:{SYL[k % 2]}">{s}</span>' for k, s in enumerate(syls))
        plain = "".join(syls).capitalize()
        fs = min(12, 54 / len(plain))  # lange Wörter kleiner, damit nichts über den Rand ragt
        cards.append(f'<div class="wcard"><span class="emoji">{emo}</span>'
                     f'<div><div class="w" style="font-size:{fs:.1f}mm">{w}</div><div class="s">{plain}</div></div></div>')
    inner = (f'<h1>{title}</h1>'
             f'<div class="legend">Jede Silbe hat ihre Farbe: <b style="color:{SYL[0]}">blau</b> – '
             f'<b style="color:{SYL[1]}">rot</b> – <b style="color:{SYL[0]}">blau</b> … So liest man leichter!</div>'
             f'<div class="words">{"".join(cards)}</div>')
    return page(inner, c, bg)


def name_row(name, box_mm, font_mm):
    tiles = []
    for ch in name.upper():
        i = ABC.index(ch)
        c = color(i)
        tiles.append(f'<div class="ntile"><div class="box" style="background:{c};width:{box_mm}mm;'
                     f'height:{box_mm}mm;font-size:{font_mm}mm">{ch}</div>'
                     f'<div class="num" style="border-color:{c};color:{c};width:{box_mm * .55}mm;'
                     f'height:{box_mm * .55}mm;font-size:{font_mm * .38}mm">{i + 1}</div></div>')
    return f'<div class="nrow">{"".join(tiles)}</div>'


def names_page():
    inner = ('<h1>Unsere Namen</h1>'
             '<div class="sub">Jeder Buchstabe hat eine Nummer</div>'
             '<div class="nameblock"><div class="who"><span class="emoji">⭐</span> Lina <span class="emoji">⭐</span></div>'
             + name_row("Lina", 34, 26) +
             '</div><div class="nameblock"><div class="who"><span class="emoji">🌸</span> Isabella <span class="emoji">🌸</span></div>'
             + name_row("Isabella", 20.5, 16) +
             '</div><div class="quiz">Welcher Buchstabe hat die Nummer <b>12</b>?<br>'
             'Welcher Buchstabe ist in <b>beiden</b> Namen?<br>Wie oft kommt das <b>A</b> bei Isabella vor?</div>'
             '<div class="sent" style="margin-top:4mm;font-size:7mm;line-height:1.4">'
             '<div><b style="color:#2a9d8f">Lina</b> und <b style="color:#e63946">Isabella</b> lernen das ABC.</div>'
             '<div><b style="color:#2a9d8f">Lina</b> hat 4 Buchstaben.</div>'
             '<div><b style="color:#e63946">Isabella</b> hat 8 Buchstaben.</div>'
             '<div>Beide Namen enden mit <b>A</b>.</div></div>')
    return page(inner, "#e84393", "#fdf0f6")


import unicodedata


def ascii_name(s):
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


# Gruppen -> je eine Sammel-PDF
GROUPS = {
    "1_ABC_Poster": {
        "01_ABC_gross_und_klein": abc_poster(True),
        "02_ABC_nur_gross": abc_poster(False),
    },
    "2_Buchstaben_A-Z": {
        f"1{i:02d}_{L}_{ascii_name(LETTERS[L][0])}": letter_card(L) for i, L in enumerate(ABC, 1)
    },
    "3_Woerter": {
        "301_Woerter_Erste": words_page("Erste Wörter"),
        "302_Woerter_Tiere": words_page("Tiere", WORDS_TIERE, "#f08a24", "#fff6ec"),
        "303_Woerter_Essen": words_page("Essen", WORDS_ESSEN, "#e63946", "#fff1f2"),
        "304_Woerter_Zuhause": words_page("Zuhause", WORDS_ZUHAUSE, "#3a7bd5", "#eef4fd"),
        "305_Woerter_Natur": words_page("Natur", WORDS_NATUR, "#2a9d8f", "#ecf8f6"),
    },
    "4_Namen": {
        "401_Unsere_Namen": names_page(),
    },
}
SHEETS = {k: v for g in GROUPS.values() for k, v in g.items()}


import tempfile
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor

WORKERS = 1
COLLAGE_DIR = ROOT / "ausgabe" / "uebersicht"


def run(args):
    # Eigenes Profil pro Aufruf (erlaubt parallele Aufrufe); Zeitlimit + bis zu 3 Versuche
    for attempt in range(3):
        prof = tempfile.mkdtemp(prefix="abc_edge_")
        try:
            subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--no-pdf-header-footer", "--no-first-run", f"--user-data-dir={prof}",
                            *args], check=True, timeout=60,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as e:
            print("  Browser-Problem, neuer Versuch ...", type(e).__name__, flush=True)
        finally:
            shutil.rmtree(prof, ignore_errors=True)
    raise RuntimeError("Browser hat nicht geantwortet")


def collage_html(pngs):
    imgs = "".join(f'<img src="{p.as_uri()}">' for p in pngs)
    return ('<!doctype html><html><head><meta charset="utf-8"><style>'
            'body{margin:0;background:#e9e9ef;}'
            '.g{display:grid;grid-template-columns:repeat(3,560px);gap:20px;padding:20px;}'
            'img{width:560px;height:792px;box-shadow:0 2px 8px rgba(0,0,0,.2);background:#fff}'
            f'</style></head><body><div class="g">{imgs}</div></body></html>')


def main():
    only = sys.argv[1:]  # optional: nur bestimmte Blätter (Namensanfang)
    for d in (PNG_DIR, PDF_DIR, HTML_DIR, COLLAGE_DIR):
        d.mkdir(parents=True, exist_ok=True)
        if not only:
            for f in d.glob("*.*"):
                f.unlink()

    def one(item):
        name, pg = item
        f = HTML_DIR / f"{name}.html"
        f.write_text(html_doc(name, [pg]), encoding="utf-8")
        run([f"--screenshot={PNG_DIR / (name + '.png')}", "--window-size=794,1123",
             "--force-device-scale-factor=1", f.as_uri()])
        print("Vorschau:", name, flush=True)

    items = [(k, v) for k, v in SHEETS.items() if not only or any(k.startswith(o) for o in only)]
    with ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(one, items))
    if only:
        return

    pdf_jobs = [(g, list(sheets.values())) for g, sheets in GROUPS.items()]
    pdf_jobs.append(("0_ALLE_Tafeln", list(SHEETS.values())))

    def pdf(job):
        g, pages = job
        f = HTML_DIR / f"{g}.html"
        f.write_text(html_doc(g, pages), encoding="utf-8")
        run([f"--print-to-pdf={PDF_DIR / (g + '.pdf')}", f.as_uri()])
        print("PDF:", g, flush=True)

    with ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(pdf, pdf_jobs))

    # Übersichtsbilder: je 6 Tafeln auf einem Bild
    pngs = [PNG_DIR / f"{k}.png" for k in SHEETS]
    for n in range(0, len(pngs), 6):
        f = HTML_DIR / f"uebersicht_{n // 6 + 1}.html"
        f.write_text(collage_html(pngs[n:n + 6]), encoding="utf-8")
        run([f"--screenshot={COLLAGE_DIR / f'uebersicht_{n // 6 + 1}.png'}", "--window-size=1760,1664",
             "--force-device-scale-factor=1", "--allow-file-access-from-files", f.as_uri()])
        print("Übersicht", n // 6 + 1, flush=True)


if __name__ == "__main__":
    main()
