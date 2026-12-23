---
name: photomontage-caler-sur-des-lignes-laisse-glisser
description: "Ajuster une pose sur des LIGNES laisse libre le glissement le long d'elles, et les residus n'en disent rien — il faut un POINT, et le catalogue d'objectifs tranche la focale"
type: feedback
---

A Saint-Hilaire, la resection de P02 sur deux lignes — les deux bords de la
chaussee et le pied de la limite de parcelle, 68 deg d'ecart — sortait a
12,0 / 11,7 / 6,0 px de rms. Chiffres honnetes, pose fausse : le chef de
projet a pointe le sommet v4 **135 px** a cote.

**Why:** un residu de distance PERPENDICULAIRE a une droite ne voit pas le
glissement LE LONG de cette droite. Deux lignes contraignent les directions,
pas les abscisses. Le test le montre net — forcer v4 a l'endroit pointe fait
passer le cout de 5 674 a 6 562, soit +16 %, et les rms de 12,0/11,7/6,0 a
12,7/12,3/7,1 px. **Rien dans les residus ne signale la degenerescence.**

Et ce qui absorbe le glissement, c'est la FOCALE : 1265 px dans l'ajustement
libre, 1452 px avec v4 pointe. Un balayage a focale imposee le confirme —
cout 6 082, 6 372, 6 678 pour 24, 25 et 26 mm d'equivalent : plat.

**How to apply:**
- une resection sur des lignes exige **au moins un POINT** — une extremite,
  un coin, un sommet identifiable. Les lignes donnent l'attitude, le point
  donne l'echelle ;
- faire le test de degenerescence AVANT de livrer : deplacer un sommet connu
  de 100 px et regarder le cout. S'il bouge de moins de 20 %, la pose n'est
  pas determinee et il ne faut pas la presenter comme telle ;
- ⚠️ **et faire trancher la focale par le catalogue des objectifs**, comme
  les crans de zoom le font pour Street View
  ([photomontage-focale-streetview-cran-de-zoom](photomontage-focale-streetview-cran-de-zoom.md)). Un telephone moderne a
  son objectif principal entre 24 et 26 mm d'equivalent, soit 70 a 74 deg de
  champ horizontal en 4:3 ; l'ultra grand angle est a 13 mm, 106 deg, sans
  rien entre les deux. Ici la lecture du chef de projet donnait 25,5 mm : les
  deux indications concordaient, et c'est cela qui fait la preuve.

Voir aussi [photomontage-focale-position-degenerees](photomontage-focale-position-degenerees.md) et
[photomontage-calage-sur-eoliennes](photomontage-calage-sur-eoliennes.md) — meme famille, autre visage.
