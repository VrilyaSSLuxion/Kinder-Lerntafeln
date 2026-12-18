# -*- coding: utf-8 -*-
"""100 Lese-Tafeln mit Lina und Isabella (nur Text, Silben farbig).

Aufruf:  python generator/build_saetze.py
Ergebnis: ausgabe/pdf/5_Saetze_1-100.pdf  und  ausgabe/uebersicht_saetze/*.png
Silben werden mit "-" markiert (I-sa-bel-la), der Bindestrich wird nicht gedruckt.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build import CSS, COLORS, PASTEL, SYL, run, ROOT  # noqa: E402

OUT_HTML = ROOT / "ausgabe" / "html"
OUT_PDF = ROOT / "ausgabe" / "pdf"
OUT_PNG = ROOT / "ausgabe" / "uebersicht_saetze"

# Stufe 1: ein Satz
S1 = [
    "Li-na ist da.", "I-sa-bel-la ist da.", "Li-na malt.", "I-sa-bel-la lacht.",
    "Die Blu-me ist schön.", "Li-na hat ei-nen Ball.", "I-sa-bel-la hat ei-ne Pup-pe.",
    "Das Eis ist kalt.", "Li-na isst ein Eis.", "I-sa-bel-la trinkt Milch.",
    "Die Son-ne scheint.", "Li-na und I-sa-bel-la spie-len.", "Der Hund bellt.",
    "Die Kat-ze schläft.", "I-sa-bel-la rennt schnell.", "Li-na singt ein Lied.",
    "Ich bin Li-na.", "Ich bin I-sa-bel-la.", "Wir ge-hen zur Schu-le.", "Li-na liest ein Buch.",
    "I-sa-bel-la malt ein Haus.", "Das Au-to ist rot.", "Der Baum ist grün.", "Li-na hat Hun-ger.",
    "I-sa-bel-la ist mü-de.", "Wir es-sen Nu-deln.", "Pi-a backt ei-nen Ku-chen.",
    "Der Bär liest ein Buch.", "Li-na putzt die Zäh-ne.", "I-sa-bel-la wäscht die Hän-de.",
    "Der Ball ist rund.", "Li-na mag Piz-za.", "I-sa-bel-la mag Ba-na-nen.", "Es reg-net heu-te.",
    "Wir spie-len im Gar-ten.", "Li-na fährt Rad.", "I-sa-bel-la tanzt.", "Der Vo-gel fliegt.",
    "Die En-te schwimmt.", "Gu-te Nacht, Li-na!",
]
# Stufe 2: zwei Sätze
S2 = [
    "Ba-lu ist ein Hund. Ba-lu bellt laut.",
    "I-sa-bel-la hat ei-nen Ball. Der Ball ist blau.",
    "Li-na malt ei-ne Son-ne. Die Son-ne ist gelb.",
    "Pi-a kocht Sup-pe. Die Sup-pe ist heiß.",
    "I-sa-bel-la geht in die Schu-le. Sie hat ei-nen Ran-zen.",
    "Li-na und I-sa-bel-la spie-len zu-sam-men. Sie la-chen viel.",
    "Die Kat-ze ist klein. Sie trinkt Milch.",
    "Es schneit. Li-na baut ei-nen Schnee-mann.",
    "I-sa-bel-la hat Ge-burts-tag. Es gibt Ku-chen.",
    "Pi-a ist ein Schwein. Pi-a mag Matsch.",
    "Li-na hat ein Buch. Sie liest gern.",
    "Der Hund ist nass. Er war im See.",
    "I-sa-bel-la isst ei-nen Ap-fel. Der Ap-fel ist süß.",
    "Wir ge-hen in den Park. Dort ist ei-ne Rut-sche.",
    "Li-na schau-kelt. Sie fliegt ganz hoch.",
    "Ein Freund kommt zu Be-such. Wir freu-en uns.",
    "Die Uhr macht tick tack. Es ist acht Uhr.",
    "I-sa-bel-la zählt bis zehn. Eins, zwei, drei!",
    "Li-na hat ro-te Schu-he. Sie sind neu.",
    "Der Mond ist hell. Die Ster-ne fun-keln.",
    "I-sa-bel-la hat ei-nen Ted-dy. Er ist weich.",
    "Wir ba-cken Kek-se. Sie rie-chen gut.",
    "Li-na hilft beim Ko-chen. Sie deckt den Tisch.",
    "Das Ba-by schläft. Wir sind lei-se.",
    "I-sa-bel-la malt ein Bild. Es ist für Li-na.",
    "Li-na hat ei-ne Müt-ze. Die Müt-ze ist warm.",
    "Der Frosch springt. Er macht quak.",
    "I-sa-bel-la hat ein Pferd ge-malt. Das Pferd ist braun.",
    "Li-na spielt Fuß-ball. Sie schießt ein Tor.",
    "Die Bie-ne summt. Sie fliegt zur Blu-me.",
    "I-sa-bel-la hat ei-ne Ta-sche. Da-rin ist ein Buch.",
    "Li-na mag Erd-bee-ren. Sie sind rot und süß.",
    "Der Bus ist gelb. Er fährt ganz schnell.",
    "I-sa-bel-la singt laut. Li-na singt mit.",
    "Heu-te ist Mon-tag. Wir ha-ben Schu-le.",
]
# Stufe 3: kleine Geschichten
S3 = [
    "Li-na geht in den Zoo. Sie sieht ei-nen Lö-wen. Der Lö-we brüllt laut.",
    "I-sa-bel-la hat ei-nen Dra-chen. Der Wind ist stark. Der Dra-chen fliegt hoch.",
    "Es ist Win-ter. Drau-ßen liegt Schnee. Li-na und I-sa-bel-la fah-ren Schlit-ten.",
    "Pi-a ist ein klei-nes Schwein. Pi-a springt in die Pfüt-ze. Jetzt ist Pi-a ganz nass.",
    "I-sa-bel-la geht ein-kau-fen. Sie kauft Brot und Kä-se. Das Brot ist noch warm.",
    "Li-na hat ei-nen Fisch. Der Fisch ist o-ran-ge. Er schwimmt im Glas.",
    "Heu-te ist Sonn-tag. Wir ge-hen an den See. Li-na schwimmt wie ein Fisch.",
    "I-sa-bel-la baut ei-nen Turm. Der Turm ist sehr hoch. Bums! Jetzt ist er um-ge-fal-len.",
    "Ba-lu ist ein Hund. Ba-lu mag Kno-chen. Ba-lu wa-ckelt mit dem Schwanz.",
    "Li-na pflanzt ei-ne Blu-me. Sie gießt die Blu-me je-den Tag. Bald blüht sie.",
    "I-sa-bel-la ver-klei-det sich. Sie ist ei-ne Prin-zes-sin. Sie hat ei-ne Kro-ne.",
    "Li-na ist ein Pi-rat. Sie hat ein Schiff. Sie sucht ei-nen Schatz.",
    "Es don-nert. Der Re-gen ist laut. Li-na und I-sa-bel-la blei-ben im Haus.",
    "I-sa-bel-la hat ei-nen Zahn ver-lo-ren. Die Lü-cke ist groß. Sie lacht trotz-dem.",
    "Li-na malt ei-nen Re-gen-bo-gen. Er ist rot, gelb, grün und blau. Wie schön!",
    "Pi-a und Ba-lu spie-len Ver-ste-cken. Pi-a zählt bis zehn. Wo ist Ba-lu?",
    "I-sa-bel-la lernt das ABC. Sie kann schon A, B und C. Das ist toll!",
    "Li-na und I-sa-bel-la ma-chen ein Pick-nick. Sie es-sen Äp-fel und Bro-te. Ei-ne A-mei-se krab-belt vor-bei.",
    "Heu-te ist Fa-sching. Li-na ist ein Lö-we. I-sa-bel-la ist ei-ne Fee.",
    "Der Bus kommt. Li-na und I-sa-bel-la stei-gen ein. Der Bus fährt zur Schu-le.",
    "I-sa-bel-la füt-tert die En-ten. Die En-ten ru-fen quak. Sie wol-len mehr Brot.",
    "Li-na hat ei-nen Wa-ckel-zahn. Er wa-ckelt und wa-ckelt. Bald fällt er raus.",
    "Es ist A-bend. Die Son-ne geht un-ter. Der Him-mel ist ganz rot.",
    "Li-na und I-sa-bel-la sind mü-de. Sie put-zen die Zäh-ne. Dann ge-hen sie ins Bett.",
    "Toll ge-macht, Li-na und I-sa-bel-la! Ihr könnt schon le-sen. Wir sind stolz auf euch!",
]
assert len(S1) + len(S2) + len(S3) == 100, len(S1) + len(S2) + len(S3)

EXTRA_CSS = """
.st .frame { justify-content: space-between; padding: 6mm 9mm; }
.st .head { width: 100%; text-align: center; font-size: 6.5mm; color: #777; margin-top: 3mm; }
.st .head b { color: var(--c); }
.st .level { display: flex; gap: 2mm; justify-content: center; margin-top: 2mm; }
.st .level i { width: 5mm; height: 5mm; border-radius: 50%; border: .8mm solid var(--c); display: block; }
.st .level i.f { background: var(--c); }
.st .body { flex: 1; width: 100%; display: flex; flex-direction: column; justify-content: center;
            align-items: center; text-align: center; gap: 7mm; font-weight: 700; line-height: 1.35; }
.st .sentence { background: #fff; border-radius: 8mm; padding: 5mm 7mm; width: 100%; }
.st .w { display: inline-block; white-space: nowrap; margin: 0 .25em; }
.st .foot { width: 100%; display: flex; justify-content: space-between; align-items: center;
            font-size: 6mm; color: #555; }
.st .foot .box { display: inline-block; width: 7mm; height: 7mm; border: .8mm solid #555;
                 border-radius: 1.5mm; vertical-align: middle; margin: 0 2mm 0 5mm; background: #fff; }
.st .legend2 { font-size: 4.5mm; color: #888; }
"""


def color_word(token):
    """'I-sa-bel-la,' -> Silben abwechselnd blau/rot, Satzzeichen schwarz."""
    core = token.rstrip(".,!?")
    punct = token[len(core):]
    syl = core.split("-") if core else []
    inner = "".join(f'<span style="color:{SYL[k % 2]}">{s}</span>' for k, s in enumerate(syl))
    return f'<span class="w">{inner}<span style="color:#333">{punct}</span></span>'


def split_sentences(text):
    out, cur = [], []
    for tok in text.split():
        cur.append(tok)
        if tok[-1] in ".!?":
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def tafel(nr, text, level):
    c, bg = COLORS[(nr - 1) % len(COLORS)], PASTEL[(nr - 1) % len(PASTEL)]
    fs = {1: 28, 2: 20, 3: 16}[level]
    sentences = "".join(
        f'<div class="sentence" style="font-size:{fs}mm">{"".join(color_word(t) for t in s)}</div>'
        for s in split_sentences(text))
    dots = "".join(f'<i class="{"f" if k < level else ""}"></i>' for k in range(3))
    return (f'<section class="page st" style="--c:{c};--bg:{bg}"><div class="frame">'
            f'<div class="badge"><small>Nr.</small><b style="font-size:{9 if nr == 100 else 11}mm">{nr}</b></div>'
            f'<div class="head">Lesen mit <b>Lina</b> und <b>Isabella</b><div class="level">{dots}</div></div>'
            f'<div class="body">{sentences}</div>'
            f'<div class="foot"><span>Gelesen von:<span class="box"></span>Lina<span class="box"></span>Isabella</span>'
            f'<span class="legend2">Silben: <b style="color:{SYL[0]}">blau</b> – <b style="color:{SYL[1]}">rot</b></span></div>'
            f'</div></section>')


def doc(title, body, extra=""):
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{CSS}{EXTRA_CSS}{extra}</style></head><body>{body}</body></html>')


def main():
    for d in (OUT_HTML, OUT_PDF, OUT_PNG):
        d.mkdir(parents=True, exist_ok=True)
    for f in OUT_PNG.glob("*.png"):
        f.unlink()
    pages = ([tafel(i + 1, t, 1) for i, t in enumerate(S1)]
             + [tafel(len(S1) + i + 1, t, 2) for i, t in enumerate(S2)]
             + [tafel(len(S1) + len(S2) + i + 1, t, 3) for i, t in enumerate(S3)])

    f = OUT_HTML / "5_Saetze_1-100.html"
    f.write_text(doc("Sätze 1-100", "".join(pages)), encoding="utf-8")
    run([f"--print-to-pdf={OUT_PDF / '5_Saetze_1-100.pdf'}", f.as_uri()])
    print("PDF fertig", flush=True)

    # Übersichten: 12 verkleinerte Tafeln pro Bild (4 x 3), ohne Einzel-Screenshots
    grid_css = (""
                "body{background:#e9e9ef;margin:0}"
                ".grid{display:grid;grid-template-columns:repeat(4,70mm);gap:5mm;padding:5mm}"
                ".cell{width:70mm;height:99mm;overflow:hidden;box-shadow:0 1px 4px rgba(0,0,0,.25);background:#fff}"
                ".cell .page{transform:scale(.3333);transform-origin:0 0}")
    for n in range(0, 100, 12):
        cells = "".join(f'<div class="cell">{p}</div>' for p in pages[n:n + 12])
        hf = OUT_HTML / f"saetze_uebersicht_{n // 12 + 1}.html"
        hf.write_text(doc("Übersicht", f'<div class="grid">{cells}</div>', grid_css), encoding="utf-8")
        run([f"--screenshot={OUT_PNG / f'saetze_{n + 1:03d}-{min(n + 12, 100):03d}.png'}",
             "--window-size=1160,1200", "--force-device-scale-factor=1.4", hf.as_uri()])
        print("Übersicht", n // 12 + 1, flush=True)


if __name__ == "__main__":
    main()
