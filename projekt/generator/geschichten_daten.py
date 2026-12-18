# -*- coding: utf-8 -*-
"""Texte und Bilder der Bilderbuch-Geschichten.

Silben mit "-" markieren. Figuren: (Zeichen, x %, Fuß-y %, Größe mm[, Beschriftung]).
x/y beziehen sich auf die Szene (0 = links/oben, 100 = rechts/unten); y ist die Linie, auf der die Figur steht.
"""
LINA = ("👧", "Li-na")
ISA = ("👱‍♀️", "I-sa-bel-la")
JULIANE = ("👩", "Ju-li-a-ne")
TOBIAS = ("👨", "To-bi-as")
MINKA = ("🐈", "Min-ka")
BALU = ("🐕", "Ba-lu")
PIA = ("PIA", "Pi-a")          # eigene Zeichnung (Schweinchen)


def f(figur, x, y, g=34):
    return (figur[0], x, y, g, figur[1])


def d(zeichen, x, y, g=20):
    return (zeichen, x, y, g, "")


BALU_GESCHICHTE = {
    "titel": "Wo ist Ba-lu?",
    "cover": {"bg": "garten_haus", "dinge": [f(LINA, 22, 88), f(BALU, 50, 90, 32), f(ISA, 78, 88)],
              "text": ["Ei-ne Ge-schich-te mit Li-na, I-sa-bel-la und dem Hund Ba-lu."]},
    "kapitel": [
        ("Ba-lu ist weg", [
            {"bg": "garten_haus", "dinge": [f(LINA, 42, 86), f(ISA, 66, 86), d("🥣", 14, 92, 18)],
             "text": ["Es ist Sams-tag.", "Li-na und I-sa-bel-la spie-len im Gar-ten.", "A-ber wo ist Ba-lu?"]},
            {"bg": "garten", "dinge": [f(LINA, 22, 86), f(ISA, 54, 86), d("📣", 9, 58, 16), d("🔍", 70, 80, 16)],
             "text": ["Li-na ruft: Ba-lu! Ba-lu!", "I-sa-bel-la sucht hin-ter dem Baum.", "Kein Ba-lu."]},
            {"bg": "wiese", "dinge": [f(LINA, 14, 82), f(ISA, 34, 82), d("🐾", 52, 92, 14), d("🐾", 63, 85, 14),
                                      d("🐾", 74, 78, 14), d("🐾", 85, 71, 14)],
             "text": ["Da sind Spu-ren!", "Li-na und I-sa-bel-la ge-hen den Spu-ren nach.", "Sie füh-ren in den Wald."]},
        ]),
        ("Im Wald", [
            {"bg": "wald", "dinge": [f(LINA, 30, 88), f(ISA, 62, 88), d("💥", 84, 70, 16)],
             "text": ["Im Wald ist es still.", "Li-na hört et-was.", "Knack! Was ist das?"]},
            {"bg": "wald", "dinge": [f(LINA, 24, 88), f(ISA, 50, 88), d("🦔", 76, 92, 22)],
             "text": ["Da ist ein I-gel.", "I-sa-bel-la sagt: Hal-lo, I-gel!", "Hast du Ba-lu ge-se-hen?"]},
            {"bg": "wald", "dinge": [f(LINA, 30, 88), f(ISA, 56, 88), d("🐿️", 86, 52, 20)],
             "text": ["Ein Eich-hörn-chen springt auf den Baum.", "Li-na lacht.", "A-ber Ba-lu ist nicht da."]},
        ]),
        ("Am See", [
            {"bg": "see", "dinge": [f(LINA, 16, 92), f(ISA, 42, 92), d("🦆", 66, 64, 16), d("🦆", 78, 70, 14)],
             "text": ["Die Spu-ren füh-ren zum See.", "Da schwim-men En-ten.", "Die En-ten ru-fen: Quak, quak!"]},
            {"bg": "see", "dinge": [d("⛵", 66, 66, 34), d("🎣", 82, 58, 18), f(LINA, 14, 92), f(ISA, 40, 92)],
             "text": ["I-sa-bel-la sieht ein Boot.", "Im Boot sitzt ein Fi-scher.", "Er hat ei-nen Fisch."]},
            {"bg": "see", "dinge": [d("⛵", 78, 64, 30), f(LINA, 18, 92), f(ISA, 44, 92), d("👉", 60, 82, 14)],
             "text": ["Li-na fragt: Hast du ei-nen Hund ge-se-hen?", "Der Fi-scher zeigt zur Wie-se.", "Da drü-ben!"]},
        ]),
        ("Da ist Ba-lu!", [
            {"bg": "wiese", "dinge": [f(LINA, 14, 86), f(ISA, 40, 86), f(BALU, 74, 88, 30), d("⚽", 90, 90, 12)],
             "text": ["Auf der Wie-se ist ein Hund.", "Er spielt mit ei-nem Ball.", "Ist das Ba-lu?"]},
            {"bg": "wiese", "dinge": [f(LINA, 24, 86), f(BALU, 50, 88, 30), f(ISA, 76, 86), d("❤️", 50, 50, 16)],
             "text": ["Ja, das ist Ba-lu!", "Ba-lu bellt: Wau, wau!", "I-sa-bel-la um-armt Ba-lu."]},
            {"bg": "garten_abend", "dinge": [f(JULIANE, 52, 80, 28), f(TOBIAS, 70, 80, 28), f(LINA, 12, 92, 30),
                                             f(ISA, 89, 92, 30), f(BALU, 31, 94, 26), d("🦴", 31, 76, 11)],
             "text": ["Ju-li-a-ne und To-bi-as war-ten schon.", "Ba-lu be-kommt ei-nen Kno-chen.", "En-de"]},
        ]),
    ],
}

MINKA_GESCHICHTE = {
    "titel": "Min-ka will raus",
    "cover": {"bg": "haustuer", "dinge": [f(MINKA, 50, 84, 34), f(LINA, 22, 92), f(ISA, 78, 92)],
              "text": ["Ei-ne Ge-schich-te mit Li-na, I-sa-bel-la und der Kat-ze Min-ka."]},
    "kapitel": [
        ("Min-ka schläft", [
            {"bg": "schlafzimmer", "dinge": [f(MINKA, 23, 82, 28), d("💤", 34, 62, 14)],
             "text": ["Das ist Min-ka.", "Min-ka ist ei-ne Kat-ze.", "Sie schläft im Schlaf-zim-mer von Ju-li-a-ne und To-bi-as."]},
            {"bg": "schlafzimmer", "dinge": [f(MINKA, 23, 82, 28), d("🎶", 36, 62, 12), f(LINA, 80, 92)],
             "text": ["Min-ka hat dort ei-nen wei-chen Korb.", "Sie schnurrt lei-se.", "Li-na schaut her-ein."]},
            {"bg": "flur", "dinge": [f(MINKA, 70, 92, 28), d("💨", 54, 88, 14)],
             "text": ["Plötz-lich springt Min-ka auf.", "Sie läuft zur Tür.", "Mi-au! Mi-au!"]},
        ]),
        ("Raus in den Gar-ten", [
            {"bg": "flur", "dinge": [f(MINKA, 64, 94, 26), f(ISA, 88, 90), f(LINA, 30, 90)],
             "text": ["Min-ka will raus.", "I-sa-bel-la macht die Tür auf.", "Schwupp! Min-ka ist drau-ßen."]},
            {"bg": "garten", "dinge": [f(MINKA, 64, 88, 28), d("🦋", 78, 58, 14), f(LINA, 14, 86), f(ISA, 38, 86)],
             "text": ["Min-ka läuft durch den Gar-ten.", "Sie jagt ei-nen Schmet-ter-ling.", "Li-na und I-sa-bel-la la-chen."]},
            {"bg": "garten", "dinge": [f(MINKA, 84, 36, 22), f(LINA, 24, 86), f(ISA, 50, 86), d("😮", 66, 72, 14)],
             "text": ["Min-ka klet-tert auf den Baum.", "Sie ist ganz o-ben.", "Oh nein! Kommt Min-ka wie-der run-ter?"]},
        ]),
        ("Hil-fe für Min-ka", [
            {"bg": "garten", "dinge": [f(MINKA, 84, 36, 22), f(LINA, 20, 86), f(TOBIAS, 46, 84, 32), d("🪜", 66, 86, 30)],
             "text": ["Li-na ruft: To-bi-as, komm schnell!", "To-bi-as holt ei-ne Lei-ter.", "Er stellt sie an den Baum."]},
            {"bg": "garten", "dinge": [f(MINKA, 70, 90, 26), d("✨", 76, 72, 14), f(TOBIAS, 40, 84, 32), f(ISA, 18, 86)],
             "text": ["Doch Min-ka springt al-lei-ne run-ter.", "Sie lan-det auf ih-ren Pfo-ten.", "I-sa-bel-la staunt."]},
            {"bg": "haustuer", "dinge": [f(MINKA, 50, 80, 28), d("💬", 62, 58, 16)],
             "text": ["Jetzt sitzt Min-ka vor der Tür.", "Sie mi-aut ganz laut.", "Min-ka will wie-der rein!"]},
        ]),
        ("Gu-te Nacht, Min-ka", [
            {"bg": "haustuer", "dinge": [f(JULIANE, 50, 64, 30), f(MINKA, 32, 84, 24), f(LINA, 14, 94), f(ISA, 84, 94)],
             "text": ["Ju-li-a-ne macht die Tür auf.", "Min-ka läuft schnell hin-ein.", "Sie hat Hun-ger."]},
            {"bg": "kueche", "dinge": [f(MINKA, 50, 94, 26), d("🥣", 64, 95, 14), d("💧", 36, 94, 12), f(ISA, 80, 90), f(LINA, 20, 90)],
             "text": ["I-sa-bel-la gibt Min-ka Fut-ter.", "Li-na gibt ihr fri-sches Was-ser.", "Min-ka frisst al-les auf."]},
            {"bg": "schlafzimmer_nacht", "dinge": [f(MINKA, 23, 82, 28), d("💤", 34, 62, 14), d("🌙", 70, 30, 16)],
             "text": ["Jetzt ist Min-ka mü-de.", "Sie legt sich in ih-ren Korb.", "Gu-te Nacht, Min-ka! En-de"]},
        ]),
    ],
}

PIA_GESCHICHTE = {
    "titel": "Pi-a tanzt und rei-tet",
    "cover": {"bg": "tanzsaal", "dinge": [f(PIA, 50, 92, 46), f(LINA, 20, 90), f(ISA, 80, 90)],
              "text": ["Ei-ne Ge-schich-te mit Li-na, I-sa-bel-la und dem Schwein-chen Pi-a."]},
    "kapitel": [
        ("Der Tanz-kurs", [
            {"bg": "tanzsaal", "dinge": [f(LINA, 34, 90), f(ISA, 62, 90), d("🩰", 48, 94, 14)],
             "text": ["Heu-te ist Tanz-kurs.", "Li-na und I-sa-bel-la ha-ben Tanz-schu-he an.", "Sie freu-en sich."]},
            {"bg": "tanzsaal", "dinge": [f(LINA, 22, 90), f(ISA, 44, 90), f(PIA, 78, 94, 40), d("🚪", 92, 60, 16)],
             "text": ["Da klopft es an der Tür.", "Wer ist das?", "Es ist Pi-a, das klei-ne Schwein!"]},
            {"bg": "tanzsaal", "dinge": [f(PIA, 50, 94, 40), f(LINA, 22, 90), f(ISA, 78, 90), d("❓", 60, 46, 14)],
             "text": ["Pi-a fragt: Darf ich mit-tan-zen?", "Li-na sagt: Na klar!", "I-sa-bel-la zeigt Pi-a die Schrit-te."]},
        ]),
        ("Pi-a tanzt", [
            {"bg": "tanzsaal", "dinge": [f(PIA, 50, 94, 40), f(LINA, 22, 90), f(ISA, 78, 90), d("🎵", 36, 46, 14), d("🎶", 66, 40, 14)],
             "text": ["Eins, zwei, drei.", "Pi-a wa-ckelt mit dem Po.", "Li-na und I-sa-bel-la la-chen."]},
            {"bg": "tanzsaal", "dinge": [f(PIA, 50, 94, 42), d("🌀", 50, 40, 18), f(LINA, 18, 90), f(ISA, 82, 90)],
             "text": ["Pi-a dreht sich im Kreis.", "Sie dreht sich und dreht sich.", "Hui! Jetzt ist ihr schwin-de-lig."]},
            {"bg": "tanzsaal", "dinge": [f(PIA, 50, 98, 40), d("💫", 50, 60, 16), f(LINA, 22, 90), f(ISA, 78, 90)],
             "text": ["Plumps! Pi-a fällt hin.", "A-ber sie lacht.", "I-sa-bel-la sagt: Tan-zen macht Spaß!"]},
        ]),
        ("Auf dem Rei-ter-hof", [
            {"bg": "weide", "dinge": [d("🐎", 64, 88, 48), f(LINA, 14, 90), f(ISA, 36, 90), f(PIA, 90, 94, 30)],
             "text": ["Am Sonn-tag ge-hen al-le zum Rei-ter-hof.", "Dort steht ein Po-ny.", "Es heißt Ka-ra-mell."]},
            {"bg": "weide", "dinge": [d("🏇", 56, 88, 56), f(ISA, 22, 90), f(PIA, 88, 94, 30)],
             "text": ["Li-na darf zu-erst rei-ten.", "I-sa-bel-la führt das Po-ny.", "Ka-ra-mell läuft ganz brav."]},
            {"bg": "weide", "dinge": [d("🐎", 66, 92, 50), f(PIA, 62, 76, 24), f(LINA, 14, 90), f(ISA, 38, 90)],
             "text": ["Dann will Pi-a auch rei-ten.", "Li-na hilft ihr hoch.", "Hopp, hopp, hopp! Pi-a rei-tet!"]},
        ]),
        ("Das gro-ße Fest", [
            {"bg": "fest", "dinge": [f(JULIANE, 26, 86, 32), d("🎂", 50, 74, 18), f(TOBIAS, 74, 86, 32), d("🎸", 90, 88, 16)],
             "text": ["Am A-bend gibt es ein Fest.", "Ju-li-a-ne bringt ei-nen Ku-chen.", "To-bi-as macht Mu-sik."]},
            {"bg": "fest", "dinge": [f(LINA, 26, 90), f(PIA, 50, 94, 40), f(ISA, 74, 90), d("🎶", 50, 44, 14)],
             "text": ["Li-na und I-sa-bel-la tan-zen.", "Pi-a tanzt mit.", "Jetzt kann sie die Schrit-te!"]},
            {"bg": "nacht", "dinge": [f(LINA, 56, 92, 30), f(PIA, 72, 94, 30), f(ISA, 88, 92, 30)],
             "text": ["Am Him-mel fun-keln die Ster-ne.", "Al-le sind mü-de und froh.", "Gu-te Nacht, Pi-a! En-de"]},
        ]),
    ],
}

GESCHICHTEN = [BALU_GESCHICHTE, MINKA_GESCHICHTE, PIA_GESCHICHTE]
