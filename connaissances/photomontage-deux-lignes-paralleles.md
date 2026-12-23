---
name: photomontage-deux-lignes-paralleles
description: "Un bon residu ne prouve rien si l'on mesure la mauvaise ligne : crete et ligne d'eau sont paralleles et identiques en luminance ; et un couloir qui suit le modele fabrique un profil plat"
type: feedback
---

**Un ouvrage bache porte DEUX lignes paralleles** : la CRETE (herbe dessus,
bache dessous) et la LIGNE D'EAU (bache dessus, eau dessous, avec un lisere
beige d'ecume sechee). A Bray-Saint-Aignan, le 11/10/2026, elles sont
separees d'une centaine de pixels et font un contour « clair dessus, sombre
dessous » aussi franc l'une que l'autre.

Le couloir, parti 100 px trop bas, s'est accroche a la ligne d'eau. **Et
l'ajustement a converge proprement dessus : rms 7,3 px sur 2 177 colonnes.**
Le cap sorti de la etait faux de plusieurs degres. ⚠️ **Un bon residu ne
prouve rien si l'on mesure autre chose que ce qu'on croit.** Seule la
superposition peinte sur la photo l'a montre.

CE QUI LES SEPARE EST LA COULEUR, PAS LA CLARTE. Verdeur = G - (R+B)/2 :
    herbe +9,5 a +13,5     bache -3,0 a +1,4     eau +0,1     ecume -1,7
La crete fait un saut de verdeur d'une dizaine d'unites, la ligne d'eau aucun.
En detectant le SAUT DE VERDEUR, la ligne d'eau cesse d'exister pour le
detecteur — le probleme disparait au lieu de se regler.

**ET LE PROFIL D'INCERTITUDE SE FAIT A DONNEES FIXES.** Un profil qui, a
chaque cap, releve le bord DANS UN COULOIR CENTRE SUR LE MODELE fait suivre
les donnees a l'hypothese : a Bray il donnait 8 a 12 px de 321 a 336 deg, un
plateau qui ne dit pas que tous les caps se valent — il dit que la mesure ne
mesure plus rien. Sur douze points lus une fois pour toutes, le meme profil
donne 3,2 px a 328 et 13,2 a 332 : le cap sort au degre pres.

**Why:** c'est la « validation circulaire » de
[photomontage-calage-sur-eoliennes](photomontage-calage-sur-eoliennes.md) sous une autre forme. Un optimiseur ne
previent jamais qu'il a saute de branche ni qu'il mesure le mauvais objet.

**How to apply:** avant de croire un residu, (1) peindre le modele sur la
photo et REGARDER, (2) nommer le critere physique qui distingue la bonne ligne
de ses voisines, (3) profiler l'incertitude sur des donnees qui ne bougent pas
avec le modele. Voir [photomontage-caler-sur-objet-proche](photomontage-caler-sur-objet-proche.md) pour la methode
d'ensemble.
