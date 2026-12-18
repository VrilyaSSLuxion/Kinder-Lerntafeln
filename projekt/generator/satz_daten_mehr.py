# -*- coding: utf-8 -*-
"""Weitere 48 Bilder-Satz-Blätter (kurz geschrieben).

Je Blatt: Titel, 6 Bilder "Emoji Wort" (mit ; getrennt), 10 Sätze "Satz | Emoji".
Steht statt Emoji ei-ne Zahl 0–5, wird das Bild mit dieser Nummer genommen.
"""
ROH = r"""
Im Zoo
🦁 Lö-we; 🐘 E-le-fant; 🦒 Gi-raf-fe; 🐒 Af-fe; 🦓 Ze-bra; 🐧 Pin-gu-in
Li-na sieht ei-nen Lö-wen. | 0
Der Lö-we brüllt laut, und I-sa-bel-la lacht. | 0
I-sa-bel-la gibt dem E-le-fan-ten ein Brot. | 1
Die Gi-raf-fe ist grö-ßer als Li-na. | 2
Ein Af-fe winkt I-sa-bel-la zu. | 3
Li-na zählt die Strei-fen vom Ze-bra. | 4
Der Pin-gu-in schwimmt zu Li-na. | 5
I-sa-bel-la mag den klei-nen Pin-gu-in. | 5
Li-na macht ein Fo-to von der Gi-raf-fe. | 2
Li-na und I-sa-bel-la es-sen ein Eis im Zoo. | 🍦

Auf dem Bauernhof
🐄 Kuh; 🐖 Schwein; 🐓 Hahn; 🐑 Schaf; 🐴 Pferd; 🚜 Trak-tor
Li-na strei-chelt die Kuh. | 0
Die Kuh sagt muh zu I-sa-bel-la. | 0
I-sa-bel-la füt-tert das Schwein. | 1
Der Hahn weckt Li-na am Mor-gen. | 2
Li-na sucht die Ei-er im Stroh. | 🥚
Das Schaf ist weich, sagt I-sa-bel-la. | 3
I-sa-bel-la gibt dem Pferd ei-nen Ap-fel. | 4
Li-na sitzt auf dem Trak-tor. | 5
Der Trak-tor ist laut, und I-sa-bel-la hält sich die Oh-ren zu. | 5
Li-na und I-sa-bel-la hel-fen auf dem Hof. | 🏡

Am Meer
🌊 Meer; 🐚 Mu-schel; 🦀 Krebs; ⛵ Boot; 🏖️ Strand; 🪣 Ei-mer
Li-na läuft ins Meer. | 0
I-sa-bel-la sam-melt Mu-scheln. | 1
Li-na fin-det ei-ne gro-ße Mu-schel. | 1
Ein klei-ner Krebs läuft zu I-sa-bel-la. | 2
Li-na sieht ein Boot auf dem Meer. | 3
I-sa-bel-la baut ei-ne Burg am Strand. | 4
Li-na holt Was-ser mit dem Ei-mer. | 5
Der Krebs zwickt Li-na nicht. | 2
I-sa-bel-la liegt im war-men Sand. | 4
Li-na und I-sa-bel-la spie-len in den Wel-len. | 0

Im Winter
❄️ Schnee; ⛄ Schnee-mann; 🧣 Schal; 🧤 Hand-schu-he; 🛷 Schlit-ten; 🧊 Eis
Bei Li-na liegt viel Schnee. | 0
I-sa-bel-la baut ei-nen Schnee-mann. | 1
Der Schnee-mann hat Li-nas Schal um. | 2
Li-na zieht die Hand-schu-he an. | 3
I-sa-bel-la fährt mit dem Schlit-ten. | 4
Li-na sitzt hin-ter I-sa-bel-la auf dem Schlit-ten. | 4
Das Eis ist glatt, und Li-na rutscht. | 5
I-sa-bel-la wirft ei-nen Schnee-ball. | 0
Li-na hat kal-te Fin-ger. | 3
Li-na und I-sa-bel-la trin-ken war-men Ka-kao. | ☕

Im Herbst
🍂 Blatt; 🌰 Kas-ta-nie; 🍄 Pilz; 🦔 I-gel; 🪁 Dra-chen; ☔ Schirm
Li-na sam-melt bun-te Blät-ter. | 0
I-sa-bel-la fin-det ei-ne Kas-ta-nie. | 1
Li-na bas-telt ein Tier aus Kas-ta-ni-en. | 1
I-sa-bel-la sieht ei-nen Pilz im Wald. | 2
Ein I-gel schläft im Laub bei Li-na. | 3
I-sa-bel-la lässt ei-nen Dra-chen stei-gen. | 4
Der Wind ist stark, und Li-na hält den Dra-chen. | 4
Es reg-net, und I-sa-bel-la hat ei-nen Schirm. | 5
Li-na springt in die Pfüt-ze. | 💦
Li-na und I-sa-bel-la ma-chen ei-nen Blät-ter-hau-fen. | 0

Im Frühling
🌷 Tul-pe; 🐣 Kü-ken; 🐝 Bie-ne; 🌈 Re-gen-bo-gen; 🐌 Schne-cke; 🌱 Pflan-ze
Li-na pflückt ei-ne Tul-pe. | 0
I-sa-bel-la sieht ein klei-nes Kü-ken. | 1
Das Kü-ken piept bei Li-na. | 1
Ei-ne Bie-ne fliegt um I-sa-bel-la he-rum. | 2
Li-na sieht ei-nen Re-gen-bo-gen. | 3
I-sa-bel-la zählt die Far-ben vom Re-gen-bo-gen. | 3
Ei-ne Schne-cke kriecht auf Li-nas Hand. | 4
Die Schne-cke ist lang-sam, sagt I-sa-bel-la. | 4
Li-na pflanzt ei-ne klei-ne Pflan-ze. | 5
I-sa-bel-la gießt die Pflan-ze je-den Tag. | 5

Im Sommer
☀️ Son-ne; 🍉 Me-lo-ne; 🩱 Ba-de-an-zug; 🕶️ Bril-le; 🍦 Eis; 🌻 Son-nen-blu-me
Die Son-ne scheint auf Li-na. | 0
I-sa-bel-la isst ei-ne Me-lo-ne. | 1
Li-na spuckt die Ker-ne aus. | 1
I-sa-bel-la zieht den Ba-de-an-zug an. | 2
Li-na hat ei-ne Son-nen-bril-le auf. | 3
I-sa-bel-la kauft ein Eis. | 4
Das Eis tropft auf Li-nas Hand. | 4
Die Son-nen-blu-me ist grö-ßer als I-sa-bel-la. | 5
Li-na malt ei-ne Son-nen-blu-me. | 5
Li-na und I-sa-bel-la spie-len im Schat-ten. | 🌳

In der Schule
🎒 Ran-zen; ✏️ Stift; 📚 Bü-cher; 🖍️ Krei-de; ✂️ Sche-re; 🔔 Klin-gel
Li-na packt ih-ren Ran-zen. | 0
I-sa-bel-la trägt den Ran-zen zur Schu-le. | 0
Li-na schreibt mit dem Stift. | 1
I-sa-bel-la spitzt den Stift. | 1
Li-na liest in den Bü-chern. | 2
I-sa-bel-la malt mit Krei-de an die Ta-fel. | 3
Li-na schnei-det mit der Sche-re. | 4
I-sa-bel-la klebt ein Bild ins Heft. | 📒
Die Klin-gel läu-tet, und Li-na geht in die Pau-se. | 5
Li-na und I-sa-bel-la spie-len auf dem Schul-hof. | 🏫

Im Badezimmer
🛁 Wan-ne; 🧼 Sei-fe; 🪥 Zahn-bürs-te; 🧽 Schwamm; 🦆 En-te; 🧴 Sham-poo
Li-na sitzt in der Wan-ne. | 0
I-sa-bel-la wäscht die Hän-de mit Sei-fe. | 1
Die Sei-fe macht bei Li-na viel Schaum. | 1
I-sa-bel-la putzt die Zäh-ne mit der Zahn-bürs-te. | 2
Li-na putzt auch ih-re Zäh-ne. | 2
I-sa-bel-la nimmt den Schwamm. | 3
Die gel-be En-te schwimmt zu Li-na. | 4
I-sa-bel-la spielt mit der En-te. | 4
Li-na wäscht die Haa-re mit Sham-poo. | 5
I-sa-bel-la trock-net Li-na ab. | 🧺

Im Kinderzimmer
🛏️ Bett; 🧸 Ted-dy; 🪀 Jo-Jo; 🧩 Puzz-le; 💡 Lam-pe; 📖 Buch
Li-na macht ihr Bett. | 0
I-sa-bel-la ku-schelt mit dem Ted-dy. | 1
Der Ted-dy heißt Bru-no, sagt Li-na. | 1
I-sa-bel-la spielt mit dem Jo-Jo. | 2
Li-na legt ein Puzz-le. | 3
I-sa-bel-la hilft Li-na beim Puzz-le. | 3
Li-na macht die Lam-pe an. | 4
I-sa-bel-la liest ein Buch. | 5
Li-na hört gut zu. | 5
Li-na und I-sa-bel-la räu-men auf. | 🧺

Beim Frühstück
🥐 Hörn-chen; 🍯 Ho-nig; 🥣 Müs-li; 🧃 Saft; 🍳 Spie-gel-ei; 🍓 Erd-bee-re
Li-na isst ein Hörn-chen. | 0
I-sa-bel-la mag Brot mit Ho-nig. | 1
Der Ho-nig ist süß, sagt Li-na. | 1
I-sa-bel-la isst Müs-li mit Milch. | 2
Li-na trinkt Saft. | 3
I-sa-bel-la gießt Saft ins Glas. | 3
Li-na mag ein Spie-gel-ei. | 4
I-sa-bel-la legt ei-ne Erd-bee-re auf das Müs-li. | 5
Li-na isst al-le Erd-bee-ren auf. | 5
Li-na und I-sa-bel-la sind satt. | 😊

Obst
🍐 Bir-ne; 🍇 Trau-ben; 🍑 Pfir-sich; 🍍 A-na-nas; 🍋 Zi-tro-ne; 🍒 Kir-schen
Li-na isst ei-ne Bir-ne. | 0
I-sa-bel-la nascht Trau-ben. | 1
Li-na zählt die Trau-ben. | 1
I-sa-bel-la mag den wei-chen Pfir-sich. | 2
Die A-na-nas ist stach-lig, sagt Li-na. | 3
I-sa-bel-la beißt in ei-ne Zi-tro-ne. | 4
Die Zi-tro-ne ist sau-er, und Li-na lacht. | 4
Li-na hängt sich Kir-schen an die Oh-ren. | 5
I-sa-bel-la isst die Kir-schen. | 5
Li-na und I-sa-bel-la ma-chen Obst-sa-lat. | 🥗

Gemüse
🥕 Möh-re; 🥒 Gur-ke; 🍅 To-ma-te; 🌽 Mais; 🥦 Brok-ko-li; 🥔 Kar-tof-fel
Li-na knab-bert ei-ne Möh-re. | 0
I-sa-bel-la schnei-det die Gur-ke. | 1
Die To-ma-te ist rot, sagt Li-na. | 2
I-sa-bel-la isst ei-ne To-ma-te. | 2
Li-na mag gel-ben Mais. | 3
I-sa-bel-la sagt: Brok-ko-li sieht aus wie ein Baum. | 4
Li-na isst den Brok-ko-li auf. | 4
I-sa-bel-la schält ei-ne Kar-tof-fel. | 5
Li-na kocht die Kar-tof-feln. | 5
Li-na und I-sa-bel-la es-sen Sup-pe. | 🍲

Kleidung
👕 Hemd; 👖 Ho-se; 👗 Kleid; 🧦 So-cken; 👟 Schu-he; 🧢 Müt-ze
Li-na zieht ein Hemd an. | 0
I-sa-bel-la hat ei-ne blau-e Ho-se. | 1
Li-na trägt ein ro-tes Kleid. | 2
I-sa-bel-la dreht sich im Kleid. | 2
Li-na sucht ih-re So-cken. | 3
I-sa-bel-la hat bun-te So-cken. | 3
Li-na bin-det die Schu-he zu. | 4
I-sa-bel-la hat neu-e Schu-he. | 4
Li-na setzt die Müt-ze auf. | 5
I-sa-bel-la und Li-na sind fer-tig. | 😊

Spielzeug
🪀 Jo-Jo; 🧸 Ted-dy; 🪁 Dra-chen; 🎲 Wür-fel; 🚂 Zug; 🪆 Pup-pe
Li-na spielt mit dem Jo-Jo. | 0
I-sa-bel-la gibt dem Ted-dy ei-nen Kuss. | 1
Li-na lässt den Dra-chen flie-gen. | 2
I-sa-bel-la wür-felt ei-ne Sechs. | 3
Li-na wür-felt ei-ne Drei. | 3
I-sa-bel-la baut ei-ne Bahn für den Zug. | 4
Der Zug fährt zu Li-na. | 4
Li-na zieht der Pup-pe ein Kleid an. | 5
I-sa-bel-la kämmt der Pup-pe die Haa-re. | 5
Li-na und I-sa-bel-la tei-len das Spiel-zeug. | 🤝

Im Wald
🌲 Tan-ne; 🦉 Eu-le; 🐿️ Eich-hörn-chen; 🦊 Fuchs; 🍄 Pilz; 🪵 Holz
Li-na geht durch den Wald. | 0
I-sa-bel-la sieht ei-ne gro-ße Tan-ne. | 0
Ei-ne Eu-le sitzt ü-ber Li-na. | 1
Die Eu-le ruft: Hu-hu! I-sa-bel-la lacht. | 1
Ein Eich-hörn-chen springt vor Li-na. | 2
I-sa-bel-la sieht ei-nen ro-ten Fuchs. | 3
Der Fuchs rennt vor Li-na weg. | 3
Li-na fin-det ei-nen Pilz. | 4
I-sa-bel-la sagt: Pil-ze nicht es-sen! | 4
Li-na und I-sa-bel-la sam-meln Holz. | 5

Auf dem Spielplatz
🛝 Rut-sche; 🏖️ Sand-kas-ten; ⚽ Ball; 🛴 Rol-ler; 🪣 Ei-mer; 🧃 Saft
Li-na rutscht die Rut-sche run-ter. | 0
I-sa-bel-la rutscht hin-ter-her. | 0
Li-na spielt im Sand-kas-ten. | 1
I-sa-bel-la kickt den Ball zu Li-na. | 2
Li-na fährt mit dem Rol-ler. | 3
I-sa-bel-la fährt schnel-ler. | 3
Li-na füllt den Ei-mer mit Sand. | 4
I-sa-bel-la baut ei-nen Ku-chen aus Sand. | 4
Li-na hat Durst und trinkt Saft. | 5
Li-na und I-sa-bel-la ge-hen nach Hau-se. | 🏡

Fahrzeuge
🚗 Au-to; 🚌 Bus; 🚲 Fahr-rad; ✈️ Flug-zeug; 🚒 Feu-er-wehr; 🚢 Schiff
Li-na fährt mit dem Au-to. | 0
I-sa-bel-la fährt mit dem Bus zur Schu-le. | 1
Li-na fährt Fahr-rad. | 2
I-sa-bel-la klin-gelt am Fahr-rad. | 2
Li-na sieht ein Flug-zeug am Him-mel. | 3
I-sa-bel-la winkt dem Flug-zeug. | 3
Die Feu-er-wehr ist rot, sagt Li-na. | 4
I-sa-bel-la hört die Feu-er-wehr: Ta-tü-ta-ta! | 4
Li-na fährt mit dem Schiff. | 5
Li-na und I-sa-bel-la win-ken vom Schiff. | 5

Geburtstag
🎂 Tor-te; 🎁 Ge-schenk; 🎈 Bal-lon; 🕯️ Ker-ze; 🎉 Fest; 🥤 Li-mo
Heu-te hat Li-na Ge-burts-tag. | 🥳
I-sa-bel-la backt ei-ne Tor-te. | 0
Auf der Tor-te sind sechs Ker-zen für Li-na. | 3
Li-na pus-tet die Ker-zen aus. | 3
I-sa-bel-la gibt Li-na ein Ge-schenk. | 1
Li-na packt das Ge-schenk aus. | 1
I-sa-bel-la bläst ei-nen Bal-lon auf. | 2
Der Bal-lon fliegt zu Li-na. | 2
I-sa-bel-la trinkt Li-mo. | 5
Li-na und I-sa-bel-la fei-ern ein Fest. | 4

Weihnachten
🎄 Baum; ⭐ Stern; 🎅 Weih-nachts-mann; 🍪 Kek-se; 🔔 Glo-cke; 🦌 Ren-tier
Li-na schmückt den Baum. | 0
I-sa-bel-la hängt ei-nen Stern an den Baum. | 1
Der Stern glänzt, sagt Li-na. | 1
I-sa-bel-la schreibt dem Weih-nachts-mann. | 2
Li-na backt Kek-se. | 3
I-sa-bel-la isst ei-nen Keks. | 3
Li-na hört ei-ne Glo-cke. | 4
I-sa-bel-la sieht ein Ren-tier im Schnee. | 5
Li-na singt ein Lied. | 🎶
Li-na und I-sa-bel-la freu-en sich auf Weih-nach-ten. | 🎁

Ostern
🐰 Ha-se; 🥚 Ei; 🧺 Korb; 🐣 Kü-ken; 🍫 Scho-ko-la-de; 🌼 Blu-me
Der Ha-se hüpft zu Li-na. | 0
I-sa-bel-la malt ein Ei an. | 1
Li-na malt ihr Ei rot an. | 1
I-sa-bel-la sucht mit dem Korb. | 2
Li-na fin-det ein Ei im Gras. | 1
I-sa-bel-la hat ein Kü-ken aus Zu-cker. | 3
Li-na fin-det Scho-ko-la-de. | 4
I-sa-bel-la isst ei-nen Scho-ko-ha-sen. | 4
Li-na pflückt ei-ne Blu-me. | 5
Li-na und I-sa-bel-la ha-ben vol-le Kör-be. | 2

Musik
🎸 Gi-tar-re; 🥁 Trom-mel; 🎹 Kla-vier; 🎺 Trom-pe-te; 🎤 Mi-kro; 🎵 No-te
Li-na spielt Gi-tar-re. | 0
I-sa-bel-la haut auf die Trom-mel. | 1
Die Trom-mel ist laut, sagt Li-na. | 1
I-sa-bel-la spielt Kla-vier. | 2
Li-na bläst in die Trom-pe-te. | 3
I-sa-bel-la hält sich die Oh-ren zu. | 3
Li-na singt ins Mi-kro. | 4
I-sa-bel-la singt mit. | 4
Li-na malt ei-ne No-te. | 5
Li-na und I-sa-bel-la ma-chen ein Kon-zert. | 🎶

Sport
⚽ Fuß-ball; 🏀 Bas-ket-ball; 🤸 Rad; 🏊 Schwim-men; 🚴 Rad-fah-ren; 🏅 Me-dail-le
Li-na schießt ein Tor. | 0
I-sa-bel-la wirft den Ball in den Korb. | 1
Li-na schlägt ein Rad. | 2
I-sa-bel-la schlägt auch ein Rad. | 2
Li-na schwimmt schnell. | 3
I-sa-bel-la fährt Rad. | 4
Li-na fährt hin-ter I-sa-bel-la. | 4
I-sa-bel-la be-kommt ei-ne Me-dail-le. | 5
Li-na be-kommt auch ei-ne Me-dail-le. | 5
Li-na und I-sa-bel-la sind stolz. | 😊

Im Schwimmbad
🏊 Be-cken; 🩱 Ba-de-an-zug; 🥽 Bril-le; 🛟 Ring; 🦈 Hai; 🧴 Cre-me
Li-na springt ins Be-cken. | 0
I-sa-bel-la hat ei-nen ro-ten Ba-de-an-zug. | 1
Li-na setzt die Tauch-bril-le auf. | 2
I-sa-bel-la taucht mit der Bril-le. | 2
Li-na schwimmt mit dem Ring. | 3
I-sa-bel-la spielt mit ei-nem Hai aus Gum-mi. | 4
Der Hai beißt nicht, sagt Li-na. | 4
I-sa-bel-la cremt Li-na ein. | 5
Li-na rutscht die Rut-sche run-ter. | 🛝
Li-na und I-sa-bel-la sind ganz nass. | 💦

Beim Einkaufen
🛒 Wa-gen; 🍞 Brot; 🥛 Milch; 🧀 Kä-se; 💶 Geld; 🛍️ Tü-te
Li-na schiebt den Wa-gen. | 0
I-sa-bel-la legt Brot in den Wa-gen. | 1
Li-na holt die Milch. | 2
I-sa-bel-la fin-det den Kä-se. | 3
Li-na fragt: Brau-chen wir noch Kä-se? | 3
I-sa-bel-la zählt das Geld. | 4
Li-na be-zahlt an der Kas-se. | 4
I-sa-bel-la packt al-les in die Tü-te. | 5
Li-na trägt die Tü-te. | 5
Li-na und I-sa-bel-la ge-hen nach Hau-se. | 🏡

Das Wetter
☀️ Son-ne; 🌧️ Re-gen; ⛈️ Ge-wit-ter; 🌬️ Wind; 🌈 Re-gen-bo-gen; ⛄ Schnee-mann
Heu-te scheint die Son-ne für Li-na. | 0
I-sa-bel-la mag die Son-ne. | 0
Mor-gen gibt es Re-gen, sagt Li-na. | 1
I-sa-bel-la hat Gum-mi-stie-fel an. | 👢
Bei Ge-wit-ter bleibt Li-na im Haus. | 2
Der Wind weht I-sa-bel-la die Müt-ze weg. | 3
Li-na fängt die Müt-ze. | 3
I-sa-bel-la sieht ei-nen Re-gen-bo-gen. | 4
Im Win-ter baut Li-na ei-nen Schnee-mann. | 5
Li-na und I-sa-bel-la mö-gen je-des Wet-ter. | 😊

Mit Minka
🐈 Min-ka; 🧶 Wol-le; 🐟 Fisch; 🥣 Napf; 🛏️ Korb; 🐭 Maus
Min-ka ist die Kat-ze von Li-na und I-sa-bel-la. | 0
Li-na strei-chelt Min-ka. | 0
Min-ka spielt mit Li-nas Wol-le. | 1
I-sa-bel-la rollt die Wol-le auf. | 1
Min-ka mag Fisch, sagt I-sa-bel-la. | 2
Li-na füllt den Napf. | 3
Min-ka schläft im Korb, und Li-na ist lei-se. | 4
I-sa-bel-la gibt Min-ka ei-ne Maus aus Stoff. | 5
Min-ka jagt die Maus, und Li-na lacht. | 5
Min-ka schnurrt bei I-sa-bel-la. | 💤

Mit Pia
🐷 Pi-a; 🍕 Piz-za; 🛝 Rut-sche; 🪣 Ei-mer; 🌧️ Re-gen; 🟤 Matsch
Pi-a ist ein Schwein und ei-ne Freun-din von Li-na. | 0
Pi-a isst mit I-sa-bel-la Piz-za. | 1
Li-na rutscht mit Pi-a die Rut-sche run-ter. | 2
I-sa-bel-la gibt Pi-a ei-nen Ei-mer. | 3
Pi-a holt Was-ser für Li-na. | 3
Es gibt Re-gen, und I-sa-bel-la freut sich. | 4
Pi-a springt mit Li-na in den Matsch. | 5
Jetzt ist Li-na ganz schmut-zig. | 5
I-sa-bel-la lacht ü-ber Pi-a. | 😂
Li-na und I-sa-bel-la wa-schen Pi-a. | 🛁

Mit Juliane und Tobias
👩 Ju-li-a-ne; 👨 To-bi-as; 🍰 Ku-chen; 🚗 Au-to; 📖 Buch; 🌙 Mond
Ju-li-a-ne backt mit Li-na ei-nen Ku-chen. | 2
I-sa-bel-la darf den Teig pro-bie-ren. | 2
To-bi-as fährt Li-na mit dem Au-to. | 3
I-sa-bel-la sitzt hin-ten im Au-to. | 3
Ju-li-a-ne liest Li-na ein Buch vor. | 4
To-bi-as spielt mit I-sa-bel-la Ball. | ⚽
Li-na hilft Ju-li-a-ne im Gar-ten. | 0
I-sa-bel-la hilft To-bi-as beim Ko-chen. | 1
Am A-bend scheint der Mond, und Li-na ist mü-de. | 5
Ju-li-a-ne sagt: Gu-te Nacht, Li-na und I-sa-bel-la! | 5

Im Tanzkurs
💃 Tanz; 🩰 Schu-he; 🎵 Mu-sik; 🪞 Spie-gel; 👗 Rock; 🏆 Po-kal
Li-na geht zum Tanz-kurs. | 0
I-sa-bel-la zieht die Tanz-schu-he an. | 1
Li-na hört die Mu-sik. | 2
I-sa-bel-la tanzt im Takt. | 2
Li-na sieht sich im Spie-gel. | 3
I-sa-bel-la dreht sich vor dem Spie-gel. | 3
Li-na hat ei-nen ro-sa Rock an. | 4
I-sa-bel-la hüpft hoch. | 💃
Li-na und I-sa-bel-la tan-zen zu-sam-men. | 0
Li-na und I-sa-bel-la be-kom-men ei-nen Po-kal. | 5

Beim Reiten
🐎 Pferd; 🏇 Rei-ter; 🥕 Möh-re; 🪖 Helm; 🐴 Po-ny; 🌾 Heu
Li-na geht zum Rei-ten. | 0
I-sa-bel-la setzt den Helm auf. | 3
Li-na setzt auch den Helm auf. | 3
I-sa-bel-la strei-chelt das Po-ny. | 4
Li-na gibt dem Po-ny ei-ne Möh-re. | 2
I-sa-bel-la sitzt auf dem Pferd. | 0
Das Pferd läuft lang-sam, und I-sa-bel-la lacht. | 1
Li-na bürs-tet das Pferd. | 0
I-sa-bel-la gibt dem Pferd Heu. | 5
Li-na und I-sa-bel-la sa-gen: Tschüss, Po-ny! | 4

Im Zirkus
🎪 Zelt; 🤡 Clown; 🐘 E-le-fant; 🤹 Jong-leur; 🦁 Lö-we; 🍿 Pop-corn
Li-na geht in den Zir-kus. | 0
I-sa-bel-la sieht das gro-ße Zelt. | 0
Der Clown macht Li-na la-chen. | 1
Der Clown hat ei-ne ro-te Na-se, sagt I-sa-bel-la. | 1
Ein E-le-fant winkt I-sa-bel-la. | 2
Der Jong-leur wirft drei Bäl-le, und Li-na staunt. | 3
I-sa-bel-la will auch jong-lie-ren. | 3
Der Lö-we springt durch ei-nen Ring, und Li-na klatscht. | 4
I-sa-bel-la isst Pop-corn. | 5
Li-na und I-sa-bel-la klat-schen laut. | 👏

Kleine Tiere
🐞 Kä-fer; 🐜 A-mei-se; 🐛 Rau-pe; 🦋 Fal-ter; 🕷️ Spin-ne; 🐌 Schne-cke
Ein Kä-fer krab-belt auf Li-nas Arm. | 0
I-sa-bel-la zählt die Punk-te vom Kä-fer. | 0
Li-na sieht ei-ne A-mei-se. | 1
Die A-mei-se trägt ein Blatt, sagt I-sa-bel-la. | 1
Li-na fin-det ei-ne Rau-pe. | 2
Aus der Rau-pe wird ein Fal-ter, sagt I-sa-bel-la. | 3
Der Fal-ter fliegt zu Li-na. | 3
I-sa-bel-la sieht ei-ne Spin-ne im Netz. | 4
Li-na hat kei-ne Angst vor der Spin-ne. | 4
Ei-ne Schne-cke kriecht zu I-sa-bel-la. | 5

Vögel
🐦 Vo-gel; 🦆 En-te; 🦢 Schwan; 🦜 Pa-pa-gei; 🪺 Nest; 🦉 Eu-le
Ein Vo-gel singt für Li-na. | 0
I-sa-bel-la füt-tert die En-te. | 1
Die En-te sagt quak zu Li-na. | 1
I-sa-bel-la sieht ei-nen wei-ßen Schwan. | 2
Der Pa-pa-gei sagt: Hal-lo, Li-na! | 3
I-sa-bel-la lacht ü-ber den Pa-pa-gei. | 3
Li-na fin-det ein Nest im Baum. | 4
Im Nest sind drei Ei-er, sagt I-sa-bel-la. | 4
Nachts ruft die Eu-le, und Li-na hört zu. | 5
I-sa-bel-la malt ei-nen Vo-gel. | 0

Unter Wasser
🐠 Fisch; 🐙 Kra-ke; 🐢 Schild-krö-te; 🐬 Del-fin; 🦭 Rob-be; 🐳 Wal
Li-na sieht ei-nen bun-ten Fisch. | 0
I-sa-bel-la zählt die Ar-me der Kra-ke. | 1
Die Kra-ke hat acht Ar-me, sagt Li-na. | 1
Ei-ne Schild-krö-te schwimmt zu I-sa-bel-la. | 2
Li-na mag den Del-fin. | 3
Der Del-fin springt, und I-sa-bel-la ju-belt. | 3
Li-na sieht ei-ne Rob-be. | 4
Die Rob-be klatscht für I-sa-bel-la. | 4
Der Wal ist rie-sig, sagt Li-na. | 5
Li-na und I-sa-bel-la win-ken dem Wal. | 5

Farben
🔴 rot; 🔵 blau; 🟢 grün; 🟡 gelb; 🟣 li-la; 🟠 o-ran-ge
Li-na hat ei-nen ro-ten Ball. | 0
I-sa-bel-la mag die Far-be blau. | 1
Das Gras ist grün, sagt Li-na. | 2
I-sa-bel-la malt ei-ne gel-be Son-ne. | 3
Li-na hat ei-ne li-la Ja-cke. | 4
I-sa-bel-la isst ei-ne o-ran-ge Möh-re. | 5
Li-na mischt blau und gelb. | 2
Jetzt hat Li-na grün, staunt I-sa-bel-la. | 2
I-sa-bel-la mischt rot und gelb. | 5
Li-na und I-sa-bel-la ma-len ei-nen Re-gen-bo-gen. | 🌈

Beim Backen
🥚 Ei; 🧈 But-ter; 🌾 Mehl; 🍫 Scho-ko; 🥄 Löf-fel; 🍪 Kek-se
Li-na backt mit I-sa-bel-la. | 🧑‍🍳
I-sa-bel-la schlägt ein Ei auf. | 0
Li-na gibt But-ter da-zu. | 1
I-sa-bel-la nimmt Mehl. | 2
Jetzt hat Li-na Mehl auf der Na-se. | 2
I-sa-bel-la rührt mit dem Löf-fel. | 4
Li-na gibt Scho-ko in den Teig. | 3
I-sa-bel-la nascht vom Teig. | 4
Li-na und I-sa-bel-la ba-cken Kek-se. | 5
Die Kek-se sind le-cker, sagt Li-na. | 5

In der Nacht
🌙 Mond; ⭐ Stern; 🦉 Eu-le; 🔦 Lam-pe; 🛏️ Bett; 🌌 Him-mel
Es ist Nacht, und Li-na schaut zum Mond. | 0
I-sa-bel-la zählt die Ster-ne. | 1
Li-na sieht ei-nen hel-len Stern. | 1
Ei-ne Eu-le ruft vor I-sa-bel-las Fens-ter. | 2
Li-na macht die Ta-schen-lam-pe an. | 3
I-sa-bel-la liest mit der Lam-pe. | 3
Li-na ku-schelt sich ins Bett. | 4
I-sa-bel-la deckt sich zu. | 4
Der Him-mel ist dun-kel, sagt Li-na. | 5
Li-na und I-sa-bel-la träu-men schön. | 💤

Im Zelt
⛺ Zelt; 🔥 Feu-er; 🌭 Würst-chen; 🎒 Ruck-sack; 🗺️ Kar-te; 🌲 Wald
Li-na baut ein Zelt auf. | 0
I-sa-bel-la hilft Li-na beim Zelt. | 0
Li-na und I-sa-bel-la sit-zen am Feu-er. | 1
I-sa-bel-la grillt ein Würst-chen. | 2
Li-na isst zwei Würst-chen. | 2
I-sa-bel-la packt den Ruck-sack. | 3
Li-na liest die Kar-te. | 4
I-sa-bel-la fragt: Wo ist der Weg? | 4
Li-na geht in den Wald. | 5
I-sa-bel-la schläft im Zelt. | 0

Malen und Basteln
🖌️ Pin-sel; 🎨 Far-ben; ✂️ Sche-re; 📄 Pa-pier; 🖍️ Stif-te; ⭐ Stern
Li-na malt mit dem Pin-sel. | 0
I-sa-bel-la mischt die Far-ben. | 1
Li-na malt ein Haus. | 🏠
I-sa-bel-la schnei-det mit der Sche-re. | 2
Li-na fal-tet das Pa-pier. | 3
I-sa-bel-la malt mit bun-ten Stif-ten. | 4
Li-na bas-telt ei-nen Stern. | 5
I-sa-bel-la klebt den Stern ans Fens-ter. | 5
Li-na zeigt ihr Bild. | 🖼️
Li-na und I-sa-bel-la räu-men auf. | 🧹

Dinosaurier
🦕 Di-no; 🦖 T‑Rex; 🥚 Ei; 🌋 Vul-kan; 🦴 Kno-chen; 🌴 Pal-me
Li-na hat ei-nen Di-no aus Plas-tik. | 0
I-sa-bel-la mag den lan-gen Hals vom Di-no. | 0
Der T‑Rex brüllt, und Li-na lacht. | 1
I-sa-bel-la malt ei-nen T‑Rex. | 1
Li-na fin-det ein Di-no‑Ei im Sand. | 2
I-sa-bel-la baut ei-nen Vul-kan. | 3
Li-na gräbt ei-nen Kno-chen aus. | 4
I-sa-bel-la zeigt den Kno-chen. | 4
Der Di-no frisst Blät-ter von der Pal-me, sagt Li-na. | 5
Li-na und I-sa-bel-la spie-len Di-no. | 0

Im Weltall
🚀 Ra-ke-te; 🌍 Er-de; 🌕 Mond; ⭐ Stern; 👽 Mars-männ-chen; 🪐 Pla-net
Li-na baut ei-ne Ra-ke-te. | 0
I-sa-bel-la fliegt mit der Ra-ke-te. | 0
Li-na sieht die Er-de von o-ben. | 1
I-sa-bel-la lan-det auf dem Mond. | 2
Li-na hüpft auf dem Mond. | 2
I-sa-bel-la zählt die Ster-ne. | 3
Ein Mars-männ-chen winkt Li-na. | 4
I-sa-bel-la sagt: Hal-lo, Mars-männ-chen! | 4
Li-na sieht ei-nen Pla-ne-ten mit Ring. | 5
Li-na und I-sa-bel-la flie-gen nach Hau-se. | 🏡

Prinzessin und Ritter
👑 Kro-ne; 🏰 Burg; 🐉 Dra-che; 🛡️ Schild; 🦄 Ein-horn; 💎 Schatz
I-sa-bel-la trägt ei-ne Kro-ne. | 0
Li-na wohnt in ei-ner Burg. | 1
Ein Dra-che fliegt zu Li-na. | 2
Der Dra-che ist lieb, sagt I-sa-bel-la. | 2
Li-na hat ei-nen Schild. | 3
I-sa-bel-la rei-tet auf ei-nem Ein-horn. | 4
Das Ein-horn ist weiß, sagt Li-na. | 4
I-sa-bel-la fin-det ei-nen Schatz. | 5
Li-na zählt die Stei-ne im Schatz. | 5
Li-na und I-sa-bel-la fei-ern in der Burg. | 1

Piraten
🏴‍☠️ Flag-ge; ⛵ Schiff; 🗺️ Kar-te; 🦜 Pa-pa-gei; 🏝️ In-sel; 💰 Gold
Li-na ist ein Pi-rat. | 🏴‍☠️
I-sa-bel-la hisst die Flag-ge. | 0
Li-na und I-sa-bel-la se-geln mit dem Schiff. | 1
Li-na liest die Schatz-kar-te. | 2
Ein Pa-pa-gei sitzt auf I-sa-bel-las Schul-ter. | 3
Der Pa-pa-gei ruft: Li-na, Li-na! | 3
I-sa-bel-la sieht ei-ne In-sel. | 4
Li-na gräbt im Sand. | 4
I-sa-bel-la fin-det das Gold. | 5
Li-na und I-sa-bel-la tei-len das Gold. | 5

Bei der Feuerwehr
🚒 Au-to; 🧯 Lö-scher; 🔥 Feu-er; 🪜 Lei-ter; 🧑‍🚒 Feu-er-wehr-mann; 🚿 Was-ser
Li-na be-sucht die Feu-er-wehr. | 0
I-sa-bel-la sitzt im ro-ten Au-to. | 0
Li-na sieht ei-nen Lö-scher. | 1
Der Feu-er-wehr-mann löscht ein Feu-er, und I-sa-bel-la schaut zu. | 2
Li-na klet-tert auf die Lei-ter. | 3
I-sa-bel-la klet-tert hin-ter-her. | 3
Der Feu-er-wehr-mann gibt Li-na ei-nen Helm. | 4
I-sa-bel-la hält den Schlauch mit Was-ser. | 5
Das Was-ser spritzt auf Li-na. | 5
Li-na und I-sa-bel-la wol-len zur Feu-er-wehr. | 0

Picknick
🧺 Korb; 🥪 Brot; 🍎 Ap-fel; 🧃 Saft; 🐜 A-mei-se; 🌳 Baum
Li-na packt den Korb. | 0
I-sa-bel-la legt die De-cke un-ter den Baum. | 5
Li-na isst ein Brot. | 1
I-sa-bel-la gibt Li-na ei-nen Ap-fel. | 2
Li-na trinkt Saft. | 3
I-sa-bel-la trinkt auch Saft. | 3
Ei-ne A-mei-se läuft ü-ber Li-nas Brot. | 4
I-sa-bel-la trägt die A-mei-se ins Gras. | 4
Li-na liegt im Schat-ten vom Baum. | 5
Li-na und I-sa-bel-la ha-ben ei-nen schö-nen Tag. | 😊

Gefühle
😊 froh; 😢 trau-rig; 😠 bö-se; 😮 stau-nen; 😴 mü-de; 🥰 lieb
Li-na ist froh. | 0
I-sa-bel-la lacht mit Li-na. | 0
Li-na ist trau-rig, ihr Eis ist run-ter-ge-fal-len. | 1
I-sa-bel-la trös-tet Li-na. | 🤗
I-sa-bel-la ist bö-se, weil es reg-net. | 2
Li-na staunt ü-ber den Re-gen-bo-gen. | 3
I-sa-bel-la ist mü-de. | 4
Li-na gähnt auch. | 4
Li-na hat I-sa-bel-la lieb. | 5
I-sa-bel-la hat Li-na auch lieb. | 5

Im Garten arbeiten
🌱 Sa-men; 🪴 Topf; 💧 Was-ser; 🍓 Erd-bee-re; 🐛 Wurm; 🌻 Blu-me
Li-na legt Sa-men in die Er-de. | 0
I-sa-bel-la stellt den Topf ans Fens-ter. | 1
Li-na gießt mit Was-ser. | 2
I-sa-bel-la gießt je-den Mor-gen. | 2
Li-na pflückt ei-ne Erd-bee-re. | 3
I-sa-bel-la isst die Erd-bee-re. | 3
Li-na fin-det ei-nen Wurm. | 4
Der Wurm ist gut für die Er-de, sagt I-sa-bel-la. | 4
Li-na hat ei-ne gro-ße Blu-me. | 5
Li-na und I-sa-bel-la sind stolz auf den Gar-ten. | 5
"""


def _lesen():
    out = []
    for block in ROH.strip().split("\n\n"):
        zeilen = [z.strip() for z in block.strip().split("\n")]
        titel, bilder = zeilen[0], []
        for teil in zeilen[1].split(";"):
            e, w = teil.strip().split(" ", 1)
            bilder.append((e, w.strip()))
        saetze = []
        for z in zeilen[2:]:
            s, e = [x.strip() for x in z.split("|")]
            saetze.append((s, bilder[int(e)][0] if e.isdigit() else e))
        out.append((titel, bilder, saetze))
    return out


MEHR = _lesen()
