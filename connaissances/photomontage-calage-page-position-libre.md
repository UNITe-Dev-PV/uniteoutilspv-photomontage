---
name: photomontage-calage-page-position-libre
description: "La page de calage libere TOUJOURS est/nord : le calage CDP de lointain.jpg (Saint-Cyr) a glisse de 83 m dans la pepiniere et de 22,7 deg de cap ; deux temoins le refutent en une minute"
type: project
---

09/11/2026, Saint-Cyr `lointain.jpg` : le CDP renvoie `est=623366.667
nord=6751183.394 azimut=241.951 tangage=2.300`. La pose de depart (GPS + disque
solaire) etait 623284.27 / 6751194.91 / 219.28 / 1.43.

Le solveur de `gabarit_vue.html` libere toujours `est, nord, azimut, tangage,
roulis`. Il n'existe pas d'option pour bloquer la position. Si les points sont a
des distances voisines, la position et le cap s'echangent :
- ici, 71 m de decalage lateral compensent exactement 22,7 deg de cap pour un
  repere a 130-170 m ;
- l'ecart affiche reste bas et ne signale rien.
C'est la meme famille que [photomontage-focale-position-degenerees](photomontage-focale-position-degenerees.md) et
[photomontage-caler-sur-des-lignes-laisse-glisser](photomontage-caler-sur-des-lignes-laisse-glisser.md).

Deux temoins independants des points cliques ont refute ce calage :
1. **Le soleil dans le cadre.** Sa direction ne depend pas de la position :
   - la pose CDP le reprojette a 865 px de sa tache, au bord gauche du cadre ;
   - la tache y deviendrait un astre a 227,9 deg et 16,2 deg de haut, ce que le
     soleil de decembre ne fait a aucune heure (a 228 deg, il est a 5 deg).
   - L'EXIF porte `OffsetTimeOriginal +01:00` : l'heure est sure.
2. **La position resolue posee sur l'ortho.** Elle tombe au milieu des planches
   de la pepiniere. La photo montre un pre, un grillage et une haie
   d'aubepine. Le GPS, lui, est sur la route, au droit de la haie.

**Why:** un calage faux de 22 deg deplace le projet de ~550 px dans l'image, sans
qu'aucun residu le dise.
**How to apply:** avant d'accepter un calage renvoye par la page :
- reprojeter le soleil s'il est dans le cadre (`scv_soleil_lointain.py`,
  `scv_verif_calage_lointain.py` dans le scratchpad de la session) ;
- poser la position resolue sur l'ortho ;
- comparer le deplacement au GPS : 83 m pour un GPS donne a 5-10 m est un signal
  a lui seul.
