# -*- coding: utf-8 -*-
"""Baut aus ausgabe/pdf die Dateien für das öffentliche Repo Kinder-Lerntafeln:
Gesamt-PDF, Sammel-PDFs, Einzel-PDFs, Vorschaubilder und daten.json.

Aufruf: python generator/build_webseite.py <Projektordner> <Ordner des Repos Kinder-Lerntafeln>
Braucht: pip install pypdf pypdfium2 pillow
"""
import json, pathlib, sys
import pypdf, pypdfium2
P = pathlib.Path(sys.argv[1]); Z = pathlib.Path(sys.argv[2])
sys.path.insert(0, str(P/"generator"))
import build as b, build_saetze as s
from satz_daten import BLAETTER
from geschichten_daten import GESCHICHTEN


def _gtitel():
    out = []
    for g in GESCHICHTEN:
        t = g["titel"].replace("-", "")
        out.append(f"{t} (Titelblatt)")
        nr = 0
        for k, (kt, ss) in enumerate(g["kapitel"]):
            for _ in ss:
                nr += 1
                out.append(f"{t}: {k + 1}. Kapitel, Seite {nr}")
    return out


SRC = P/"ausgabe"/"pdf"
for d in ("pdf","einzeln","bilder/klein","bilder/gross"): (Z/d).mkdir(parents=True, exist_ok=True)
G = [
 ("poster","1_ABC_Poster",["ABC-Poster groß und klein","ABC-Poster nur groß"]),
 ("buchstaben","2_Buchstaben_A-Z",[f"{c} wie {b.LETTERS[c][0]}" for c in b.ABC]),
 ("woerter","3_Woerter",["Erste Wörter","Tiere","Essen","Zuhause","Natur"]),
 ("namen","4_Namen",["Unsere Namen"]),
 ("saetze","5_Saetze_1-100",[t.replace("-","") for t in s.S1+s.S2+s.S3]),
 ("schule","6_Schul-Leseblaetter",["Leseliste M L S W","Leseblatt W"]),
 ("satzblaetter","7_Satz-Blaetter",[t for t,_,_ in BLAETTER]),
 ("geschichten","8_Geschichten",_gtitel()),
]
NAMEN={"4_Namen":"4_Unsere_Namen","5_Saetze_1-100":"5_Lese-Tafeln_1-100"}
alle = pypdf.PdfWriter(); out=[]; seite=0
for key,fn,titel in G:
    r=pypdf.PdfReader(SRC/f"{fn}.pdf"); assert len(r.pages)==len(titel),(fn,len(r.pages),len(titel))
    ziel=NAMEN.get(fn,fn); w=pypdf.PdfWriter(); w.append(r); w.add_metadata({"/Title":ziel.replace("_"," ")}); w.write(Z/"pdf"/f"{ziel}.pdf")
    alle.append(r, outline_item=ziel[2:].replace("_"," "))
    doc=pypdfium2.PdfDocument(SRC/f"{fn}.pdf"); bl=[]
    for i,t in enumerate(titel):
        seite+=1
        n = f"{key}-{i+1:03d}" if key in ("saetze","satzblaetter","geschichten") else f"buchstabe-{b.ABC[i]}" if key=="buchstaben" else f"{key}-{i+1}"
        im=doc[i].render(scale=1000/595).to_pil().convert("RGB")
        im.save(Z/"bilder/gross"/f"{n}.webp",quality=82)
        im.resize((340,round(340*im.height/im.width))).save(Z/"bilder/klein"/f"{n}.webp",quality=80)
        e=pypdf.PdfWriter(); e.add_page(r.pages[i]); e.add_metadata({"/Title":t}); e.compress_identical_objects(remove_unreferenced=True)
        e.write(Z/"einzeln"/f"{n}.pdf"); bl.append([n,t])
    out.append(dict(key=key,pdf=f"{ziel}.pdf",mb=round((Z/'pdf'/f'{ziel}.pdf').stat().st_size/1e6,1),blaetter=bl))
alle.add_metadata({"/Title":"Kinder-ABC-Lern-Tafeln komplett"}); alle.compress_identical_objects(remove_unreferenced=True)
GESAMT=f"0_ALLES_{seite}_Blaetter.pdf"
for alt in (Z/"pdf").glob("0_ALLES_*_Blaetter.pdf"): alt.unlink()
alle.write(Z/"pdf"/GESAMT)
n=len(pypdf.PdfReader(Z/"pdf"/GESAMT).pages); assert n==seite,(n,seite)
print("Gesamt:",GESAMT,round((Z/"pdf"/GESAMT).stat().st_size/1e6,1),"MB")
(Z/"daten.json").write_text(json.dumps(out,ensure_ascii=False),encoding="utf-8")
print(n,[ (o["key"],o["mb"],len(o["blaetter"])) for o in out])
