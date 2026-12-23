---
name: photomontage-caler-sur-objet-proche
description: "Quand les reperes lointains ne tranchent pas, caler sur un OUVRAGE PROCHE et etendu : bras de levier court, geometrie connue, et la forme s'ajuste au lieu de se pointer"
type: feedback
---

Un repere lointain cale mal : a 300 m, un metre d'erreur vaut 0,2 deg et
n'importe quel cap lui trouve un voisin. **Un ouvrage PROCHE et ETENDU cale
bien** — a 30-90 m, un degre de cap le deplace de dizaines de pixels.

**A Bray-Saint-Aignan le 11/10/2026**, les poteaux Enedis d'OSM n'ont pas
tranche le cap de la vue 6 (OSM s'arrete a l'azimut 334, et le poteau le plus
net de la photo, 1 681 x 13 px, est a 51-82 m donc non cartographie). Le
**bassin de lixiviats** l'a tranche en une passe : cap **327,75 deg**, residu
**3,1 px**, appareil a 10 cm de l'EXIF — contre 334,6 au compas, faux de 6,9.

LA RECETTE, en trois temps :

1. **La geometrie, sur l'ortho IGN, PAR AJUSTEMENT DE FORME.** Un ajustement
   cote par cote avait donne trois bons cotes (8, 11, 37 cm) et un mauvais
   (222 cm : la pente eclairee passait sous le seuil), d'ou des diagonales a
   61,89 et 65,78 m. Un bassin est un OUVRAGE : on impose le rectangle et on
   ajuste cinq parametres sur toute la tache par difference symetrique —
   28,78 x 58,57 m, 42 cm d'erreur moyenne de bord sur 175 m de perimetre.

2. **La crete, dans la photo, par un critere PHYSIQUE** (voir
   [photomontage-deux-lignes-paralleles](photomontage-deux-lignes-paralleles.md) pour le piege).

3. **L'ajustement sur la FORME, pas sur les bouts.** La hauteur apparente de
   la crete vaut f*DZ/d(u) : la distance a chaque colonne impose toute la
   courbe. On ajuste cap, tangage et DZ sur le MILIEU de la crete, jamais sur
   ses extremites — a Bray les deux angles W et E etaient coupes par la
   vegetation du premier plan, et rien dans l'image ne le disait.

**Why:** c'est la contrainte independante que reclamait
[photomontage-calage-sur-eoliennes](photomontage-calage-sur-eoliennes.md), et elle existe presque toujours : tout
site industriel a un bassin, une plateforme, un batiment a moins de 100 m.
Encore faut-il y penser avant de passer des heures sur des mats lointains.

**How to apply:** avant de chercher un repere lointain, regarder l'ortho a
100 m autour du point de vue et prendre le plus grand ouvrage rectiligne qui
s'y trouve. Verifier ensuite [photomontage-point-de-vue-dans-l-enceinte](photomontage-point-de-vue-dans-l-enceinte.md).
