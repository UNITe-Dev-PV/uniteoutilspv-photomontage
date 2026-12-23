---
name: photomontage-soleil-streetview-boule
description: "Le soleil d'une capture Street View se MESURE : en visant en l'air on voit le DISQUE, sinon par l'ombre de la boule de l'objectif — jamais estime au milieu du mois"
type: reference
---

Street View ne publie que le MOIS de la prise de vue. Jusqu'au 10/10/2026 je
posais donc un soleil estime — « le 15 a 14h » — et a Lihons cela s'est revele
faux de **70 degres d'azimut et 11 d'elevation**.

**La mesure existe, et elle est dans l'image.** La voiture porte ombre au pied
de l'appareil, et dans cette ombre se reconnait la BOULE DE L'OBJECTIF : une
tache ronde au bout du mat, le mat descendant d'un cote, la barre de toit
partant de l'autre. Cette boule EST le centre optique, a 2,50 m du sol. Donc :

- **azimut** = direction du pixel de la boule, vue au sol, + 180 deg ;
- **elevation** = `atan(2,50 / distance)`, la distance etant celle du point
  ou le rayon de ce pixel coupe le plan a -2,50 m.

Un seul point donne les deux. Releve a Lihons sur cinq pixels candidats de la
boule : **126,8 deg d'azimut, 15,3 deg d'elevation**, dispersion 0,6 sur les
deux — soit le 25/02/2025 vers 9h40 a 1,4 deg pres, pour un cliche date
« fevr. 2025 ». Deux grandeurs independantes qui tombent ensemble sur un
soleil possible du bon mois : c'est le controle.

**Le recoupement coute dix secondes** et il faut le faire : regarder de quel
cote sont eclaires trois objets de la photo. A Lihons, citerne, fut blanc et
piquets etaient tous eclaires par la droite et portaient ombre vers l'ouest,
avec un cap de 2,4 deg — cohérent avec un soleil au sud-est.

⚠️ NE PAS CHERCHER L'OMBRE PAR SEUILLAGE. Sur du bitume mouille, un percentile
bas attrape les flaques, pas l'ombre : mon premier releve automatique a trouve
une tache de 3 224 px qui n'etait pas la bonne. On recadre et on REGARDE la
silhouette — elle est reconnaissable.

## PLUS SIMPLE ENCORE : VISER EN L'AIR (Saint-Hilaire, 20/10/2026)

Le panorama est SPHERIQUE : le soleil y est, il suffit de regarder vers le
haut. Dans le navigateur integre, une URL suffit —
`@lat,lon,3a,90y,<cap>h,<t>t` avec `t = 90 + elevation` — et le disque
apparait. Pas besoin de bitume, pas besoin d'ombre, pas besoin que la voiture
ait porte ombre.

- on vise large une premiere fois (t 168, soit 78 deg au-dessus de l'horizon),
  on repere le disque, puis on RECENTRE dessus et l'on remesure ;
- le coeur a seuil 254 fait 30 px de rayon pour un soleil de 0,53 deg : c'est
  du halo, pas le disque. Le barycentre reste bon, sa dispersion non.

⚠️ **L'AZIMUT EST FIABLE, L'ELEVATION NE L'EST PAS.** Deux visees differentes
ont donne le meme azimut a **0,29 deg** pres — et des elevations de **51,20 et
53,53 deg**, soit 2,3 deg d'ecart. La convention de pitch du visualiseur et
l'asymetrie du halo pesent sur la verticale, pas sur l'horizontale.

**Le remede : poser l'elevation sur la trajectoire solaire du mois**, qui est
une contrainte dure. A 46,11 N en avril (declinaison +10 deg) l'elevation
maximale du jour vaut 53,9 deg ; pour l'azimut mesure 161,04 deg le seul point
possible est **52,56 deg**, soit 0,77 h avant le midi solaire. Azimut mesure,
elevation deduite : les deux grandeurs restent independantes de l'estimation
« le 15 a 14h ».

Voir [photomontage-captures-streetview](photomontage-captures-streetview.md) et
[photomontage-focale-streetview-cran-de-zoom](photomontage-focale-streetview-cran-de-zoom.md) pour le reste de la pose.
