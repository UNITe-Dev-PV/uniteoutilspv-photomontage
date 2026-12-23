---
name: photomontage-focale-streetview-cran-de-zoom
description: "La focale d'une capture Street View se verifie : elle doit tomber sur un cran de zoom du visualiseur (90 ou 120 deg), sinon le solveur a derive"
type: reference
---

Une capture Street View n'a pas d'EXIF, donc pas de focale — et
[photomontage-captures-streetview](photomontage-captures-streetview.md) dit qu'elle n'est pas identifiable par
l'image seule. Mais elle n'est pas quelconque pour autant : **le visualiseur
n'offre qu'une poignee de champs**, et une focale resolue doit tomber sur l'un
d'eux.

Les valeurs, en pixels, pour une capture de largeur L :

    f_px = (L / 2) / tan(champ / 2)

| champ | L = 780 | L = 798 |
|---|---|---|
| 60 deg | 675 | 691 |
| 75 deg | 508 | 520 |
| 90 deg (defaut) | 390 | 399 |
| 120 deg (zoom arriere maxi) | 225 | 230 |

Verifie a Boisne-la-Tude (16) le 07/10/2026 : focale laissee LIBRE au solveur
sur une image de 798 px, resolue a **230,0 px**, soit **120,08 deg**. Un
parametre qui aurait derive par degenerescence serait tombe n'importe ou ;
celui-la tombe sur le cran.

**Deux recoupements de plus, sur la meme pose**, et ils valent confirmation :
le recadrage hors centre se range entierement dans l'azimut et le tangage, et
les deux ecarts au cap SAISI dans la carte redonnent des decalages de pixels
plausibles — 11,79 deg = 48 px en horizontal, 4,60 deg = 19 px en vertical, sur
un cadre de 798 x 355.

**Comment s'en servir :** sur une vue sans profondeur (tout a 150-400 m), la
focale reste degeneree et ne doit PAS etre liberee. Sur une vue qui porte du
tres proche ET du lointain — 8 m a 290 m ici — elle devient identifiable : on
la libere la, on verifie qu'elle tombe sur un cran, et on la REPORTE figee sur
les autres captures de la meme session.

⚠️ ET UN CHAMP DE 120 DEG TUE LA VUE. A ce zoom, une table de 3,5 m fait 16 px
a 50 m et 2,8 px a 290 : le projet n'occupe plus que 4 % de l'image. Verifier
le champ AVANT de caler, pas apres.

## Le volet n'est pas le fichier

Quand l'URL donne le champ (`<n>y`), la focale se deduit de la HAUTEUR DU
VOLET — pas de celle de la copie d'ecran. Mesure du 10/10/2026 a Lihons : un
fichier de 1916 x 1010 dont les lignes 998 a 1009 sont un aplat d'interface
(ecart-type 0,5, RGB 28/28/28) contre 18 a 50 pour les lignes photographiques.

Les 12 px de trop coutent **1,2 % de focale et 6 px de point principal**, et le
controle aux eoliennes passe de **0,56 a 0,24 deg** une fois le volet recadre a
998. Releve : ecart-type par ligne sur toute la largeur, puis par colonne — ce
qui est de la photographie varie, un aplat non.

⚠️ ET UN SEUL REPERE NE SUFFIT PAS A LE VOIR. Avec un mat, l'erreur se lit
comme un cap faux ; il en faut plusieurs, repartis de part et d'autre du
centre, pour separer un DECALAGE DU CENTRE (ecart constant) d'une ERREUR DE
FOCALE (ecart proportionnel a u - centre). Et il faut ecarter les mats peu
contrastes : a Lihons, 4 mats au-dessus de 25 de contraste donnent 2,1 px
d'ecart moyen et 1,4 d'ecart-type, la ou 8 mats dont 4 faibles donnaient un
ajustement absurde (-365 px de centre, -97 % de focale) par accrochages faux.
