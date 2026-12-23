---
name: photomontage-rge-alti-interpole-sur-l-eau
description: "Le RGE ALTI interpole au-dessus de l'eau et rabote les berges : ne jamais y prendre l'altitude de reference d'un calage, et choisir le point ou le modele vaut ce qu'il dit"
type: feedback
---

**Le RGE ALTI n'a pas de retour laser sur l'eau** : il interpole depuis les
berges et lisse tout le pourtour vers le bas. A Bray-Saint-Aignan, il donne
130,54 m au CENTRE du bassin de lixiviats, sous deux metres de liquide, et
130,90 m sur sa crete — qui est en realite a **132,50 m**. Un rabot de 1,60 m.

**POURQUOI CA COMPTE.** Un calage sur un ouvrage donne l'horizon et la hauteur
de l'oeil AU-DESSUS DE CET OUVRAGE. Le passage en NGF demande ensuite
l'altitude de l'ouvrage — et si on la prend la ou le modele est faux, toute
l'altitude absolue l'est. A Bray : oeil annonce 136,88 m, vrai 138,48. Le parc
entier etait 27 px trop haut (16 a 44 selon la distance), et le chef de projet
l'a vu a l'oeil nu : « le sol nu au loin n'est pas la, il est bien plus bas,
on le distingue au net changement de vert entre le sol et la foret. »

**CHOISIR LA REFERENCE OU LE MODELE VAUT CE QU'IL DIT.** Ici c'etait le sol du
grillage, a 93 m, loin de toute eau. Et on verifie sur des temoins AU SOL a
des distances tres differentes — chacun donne l'altitude de l'oeil :
    pied du grillage     93 m  ->  138,23 m
    pied de la vegetation 150 m ->  138,69 m
    socle zone technique 300 m  ->  138,52 m
0,19 m de dispersion. Le bungalow, qu'on ne pouvait plus choisir, sort alors a
2,54 m de haut pour 3 px de residu sur son socle.

⚠️ **ET LE SIGNE DE L'ERREUR SE LIT DANS SA VARIATION AVEC LA DISTANCE.** Un
ecart qui varie comme 1/d est une erreur de HAUTEUR D'OEIL ; un ecart constant
est une erreur de TANGAGE. A Bray : +39 px a 110 m, +30 a 150, +16 a 300 —
soit 1,42 / 1,49 / 1,58 m. Constant en metres, donc l'oeil, pas le tangage.
C'est le diagnostic a faire AVANT de toucher quoi que ce soit.

**How to apply:** ne jamais tirer une altitude du RGE ALTI sur un plan d'eau,
un bassin, une lagune ou leur rive. Et poser les objets 2D du contrat sur le
terrain, pas sur un plan : a Bray la cloture tracee a altitude constante etait
fausse de 90 px au plus. Voir [photomontage-echelle-metre-etalon](photomontage-echelle-metre-etalon.md) pour la
levee d'echelle et [photomontage-dxf-fait-foi](photomontage-dxf-fait-foi.md) pour ce qui prime.
