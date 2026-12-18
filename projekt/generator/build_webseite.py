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
SRC = P/"ausgabe"/"pdf"
for d in ("pdf","einzeln","bilder/klein","bilder/gross"): (Z/d).mkdir(parents=True, exist_ok=True)
G = [
 ("poster","1_ABC_Poster",["ABC-Poster groß und klein","ABC-Poster nur groß"]),
 ("buchstaben","2_Buchstaben_A-Z",[f"{c} wie {b.LETTERS[c][0]}" for c in b.ABC]),
 ("woerter","3_Woerter",["Erste Wörter","Tiere","Essen","Zuhause","Natur"]),
 ("namen","4_Namen",["Unsere Namen"]),
 ("saetze","5_Saetze_1-100",[t.replace("-","") for t in s.S1+s.S2+s.S3]),
 ("schule","6_Schul-Leseblaetter",["Leseliste M L S W","Leseblatt W"]),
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
        n = f"saetze-{i+1:03d}" if key=="saetze" else f"buchstabe-{b.ABC[i]}" if key=="buchstaben" else f"{key}-{i+1}"
        im=doc[i].render(scale=1000/595).to_pil().convert("RGB")
        im.save(Z/"bilder/gross"/f"{n}.webp",quality=82)
        im.resize((340,round(340*im.height/im.width))).save(Z/"bilder/klein"/f"{n}.webp",quality=80)
        e=pypdf.PdfWriter(); e.add_page(r.pages[i]); e.add_metadata({"/Title":t}); e.compress_identical_objects(remove_unreferenced=True)
        e.write(Z/"einzeln"/f"{n}.pdf"); bl.append([n,t])
    out.append(dict(key=key,pdf=f"{ziel}.pdf",mb=round((Z/'pdf'/f'{ziel}.pdf').stat().st_size/1e6,1),blaetter=bl))
alle.add_metadata({"/Title":"Kinder-ABC-Lern-Tafeln komplett"}); alle.compress_identical_objects(remove_unreferenced=True)
alle.write(Z/"pdf"/"0_ALLES_136_Blaetter.pdf")
n=len(pypdf.PdfReader(Z/"pdf"/"0_ALLES_136_Blaetter.pdf").pages); assert n==seite==136,(n,seite)
(Z/"daten.json").write_text(json.dumps(out,ensure_ascii=False),encoding="utf-8")
print(n,[ (o["key"],o["mb"],len(o["blaetter"])) for o in out])
