# -*- coding: utf-8 -*-
"""Bilder-Satz-Blätter: (Titel, 6 x (Emoji, Wort), 10 x (Satz, Emoji)). Jeder Satz enthält Lina oder Isabella."""
BLAETTER = [
    ("Im Garten",
     [("🌸", "Blu-me"), ("🦋", "Schmet-ter-ling"), ("🍎", "Ap-fel"), ("🐝", "Bie-ne"), ("⚽", "Ball"), ("🐱", "Kat-ze")],
     [("Li-na pflückt ei-ne Blu-me.", "🌸"),
      ("I-sa-bel-la sieht ei-nen Schmet-ter-ling.", "🦋"),
      ("Li-na isst ei-nen Ap-fel.", "🍎"),
      ("Die Bie-ne fliegt zu I-sa-bel-la.", "🐝"),
      ("I-sa-bel-la kickt den Ball.", "⚽"),
      ("Li-na fängt den Ball.", "⚽"),
      ("Die Kat-ze schläft bei Li-na.", "🐱"),
      ("I-sa-bel-la strei-chelt die Kat-ze.", "🐱"),
      ("Li-na zeigt auf den Schmet-ter-ling.", "🦋"),
      ("Li-na und I-sa-bel-la spie-len im Gar-ten.", "🏡")]),
    ("In der Küche",
     [("🥝", "Ki-wi"), ("🥛", "Milch"), ("🍌", "Ba-na-ne"), ("🍞", "Brot"), ("🧀", "Kä-se"), ("🥚", "Ei")],
     [("I-sa-bel-la isst ei-ne Ki-wi.", "🥝"),
      ("Li-na trinkt Milch.", "🥛"),
      ("I-sa-bel-la schält ei-ne Ba-na-ne.", "🍌"),
      ("Li-na schnei-det das Brot.", "🍞"),
      ("I-sa-bel-la mag Kä-se.", "🧀"),
      ("Li-na kocht ein Ei.", "🥚"),
      ("Li-na fin-det die Ki-wi le-cker.", "🥝"),
      ("I-sa-bel-la gibt Li-na die Milch.", "🥛"),
      ("Li-na legt Kä-se auf das Brot.", "🧀"),
      ("Li-na und I-sa-bel-la es-sen zu-sam-men.", "🍽️")]),
]

from satz_daten_mehr import MEHR  # noqa: E402
BLAETTER += MEHR
