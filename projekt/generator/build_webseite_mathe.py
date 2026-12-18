# -*- coding: utf-8 -*-
"""Wie build_webseite.py, aber für die Mathe-Tafeln: schreibt in <Repo>/mathe/.

Aufruf: python generator/build_webseite_mathe.py <Projektordner> <Ordner des Repos Kinder-Lerntafeln>
"""
import json, pathlib, sys
import pypdf, pypdfium2
P = pathlib.Path(sys.argv[1]); Z = pathlib.Path(sys.argv[2]) / "mathe"
sys.path.insert(0, str(P / "generator"))
import build_mathe as m
SRC = P / "ausgabe" / "pdf"
for d in ("pdf", "einzeln", "bilder/klein", "bilder/gross"):
    (Z / d).mkdir(parents=True, exist_ok=True)
gr = m.blaetter()
TITEL = {
    "M1_Zahlen-Poster": ("poster", ["Zahlen 0 bis 20", "Zahlwörter und Zahlenstrahl"]),
    "M2_Zahlen_0-10": ("zahlen", [f"Die Zahl {n} ({m.WORT[n]})" for n in range(11)]),
    "M3_Zahlenhaeuser": ("haeuser", [f"Zahlenhaus {n}" for n in range(2, 11)] + ["Verliebte Zahlen"]),
    "M4_Plus_Minus_bis_10": ("rechnen", [f"Plus bis {g} · Blatt {i}" for i, g in enumerate([5, 6, 7, 8, 10], 1)]
                             + [f"Minus bis {g} · Blatt {i}" for i, g in enumerate([5, 6, 7, 8, 10], 1)]),
    "M5_Groesser_Kleiner": ("vergleichen", ["Größer, kleiner, gleich (Bilder)", "Größer, kleiner, gleich bis 20"]),
}
out, seite = [], 0
for fn, (key, titel) in TITEL.items():
    r = pypdf.PdfReader(SRC / f"{fn}.pdf"); assert len(r.pages) == len(titel) == len(gr[fn]), fn
    w = pypdf.PdfWriter(); w.append(r); w.add_metadata({"/Title": fn[3:].replace("_", " ")}); w.write(Z / "pdf" / f"{fn}.pdf")
    doc = pypdfium2.PdfDocument(SRC / f"{fn}.pdf"); bl = []
    for i, t in enumerate(titel):
        seite += 1
        n = f"{key}-{i + 1:02d}"
        im = doc[i].render(scale=1000 / 595).to_pil().convert("RGB")
        im.save(Z / "bilder/gross" / f"{n}.webp", quality=82)
        im.resize((340, round(340 * im.height / im.width))).save(Z / "bilder/klein" / f"{n}.webp", quality=80)
        e = pypdf.PdfWriter(); e.add_page(r.pages[i]); e.add_metadata({"/Title": t}); e.compress_identical_objects(remove_unreferenced=True)
        e.write(Z / "einzeln" / f"{n}.pdf"); bl.append([n, t])
    out.append(dict(key=key, pdf=f"{fn}.pdf", mb=round((Z / 'pdf' / f'{fn}.pdf').stat().st_size / 1e6, 1), blaetter=bl))
a = pypdf.PdfWriter(); a.append(pypdf.PdfReader(SRC / "M0_ALLE_Mathe.pdf")); a.add_metadata({"/Title": "Mathe-Tafeln komplett"})
a.write(Z / "pdf" / f"0_ALLES_Mathe_{seite}_Blaetter.pdf")
assert len(pypdf.PdfReader(Z / "pdf" / f"0_ALLES_Mathe_{seite}_Blaetter.pdf").pages) == seite
(Z / "daten.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print(seite, [(o["key"], o["mb"], len(o["blaetter"])) for o in out])
