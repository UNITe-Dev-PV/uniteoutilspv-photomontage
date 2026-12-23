---
name: photomontage-cap-par-repere-lointain
description: "Recaler une vue lointaine au LiDAR : un repere a plusieurs km (OSM + LiDAR) fixe le cap, la parallaxe des haies proches fixe la position ; les cimes sans feuilles faussent le tangage"
type: project
---

Saint-Cyr `lointain.jpg`, recale le 09/11/2026 →
`projets/45. Saint-Cyr-en-Val/montages/pose_lointain.json`.
Resultat : cap 219,25, tangage 1,85, position 5 m au SW du GPS (au pied de
l'aubepine de bord de route). Scripts `lt_*.py` dans le scratchpad de la
session.

Ce qui a tranche :
1. **Un repere a 3,6 km fixe le cap**, quelle que soit la position (2 m d'erreur
   y pesent 0,03 deg).
   - Chercher dans OSM `man_made=chimney|tower|water_tower|mast` dans le
     secteur. Le miroir overpass-api.de repond si l'on passe un User-Agent ;
     sans, il renvoie 406.
   - Prendre ensuite la hauteur et l'emprise au LiDAR (WMS-R, petite fenetre).
   - Piege : la « cheminee » de la photo etait l'arete d'un batiment de 36 m
     (Orleans-La Source) qui depasse de 5 px au bord de la haie. Il faut verifier la
     forme au LiDAR, pas se fier a l'etiquette OSM.
2. **La parallaxe separe le cap et la position.** Au point GPS, la haie a 85 m
   sortait 1,4 deg a cote, et les arbres a 280 m tombaient juste. Aucune rotation
   ne les accorde ; un deplacement de quelques metres, si.
   - Calculer le decalage photo/LiDAR fenetre par fenetre, avec la distance de
     chaque fenetre. Un decalage constant vient du cap, un decalage en 1/d vient
     de la position.
   - Un deplacement VERS la scene imite une rotation sur une seule moitie de
     l'image : il faut des reperes des deux cotes, ou un repere lointain.
3. **Le soleil dans le cadre** donne un cap a +-0,4 deg. Son tangage est biaise :
   une branche masque le bas du disque et remonte le centroide de la tache
   saturee.

Pieges :
- **En decembre, a contre-jour**, une cime sans feuilles ne se voit pas
  jusqu'en haut. Tout ajustement sur la ligne d'horizon LiDAR tire le tangage
  vers le haut et pousse le roulis a 1 deg. Fixer le roulis sur des piquets de
  cloture (0 +- 0,4 deg), puis croiser plusieurs temoins du tangage ; ils
  s'etalent de 1,43 a 2,3.
- **Une haie pousse** entre le releve LiDAR et la photo (plus large, plus
  haute) : pour le masque, detourer la haie sur la photo.

**Why:** le calage CDP avait glisse de 83 m et 22,7 deg (voir
[photomontage-calage-page-position-libre](photomontage-calage-page-position-libre.md)), et la pose « soleil + GPS » ratait
la haie proche de 1,4 deg.
**How to apply:** pour toute vue lointaine (projet a plus de 300 m), commencer
par chercher un repere a plusieurs km. Voir
[photomontage-lidar-hd-profondeur-photo](photomontage-lidar-hd-profondeur-photo.md) et
[photomontage-nord-vrai-nord-lambert](photomontage-nord-vrai-nord-lambert.md).

**Montage de cette vue (09/11/2026)**, livre en `PM9_lointain_*.jpg`. Ce qu'il
faut savoir pour la prochaine vue lointaine :
- **Lancer les rayons LiDAR sur la seule bande du projet**, en partant a 15 m.
  L'arbre au pied duquel se tient le photographe est un bloc plein dans le MNS
  et aveuglerait toute la bande. Meme ainsi, 430 000 px en numpy ont pris
  26 min : le lancer en arriere-plan, et rendre Blender pendant ce temps.
- **Sous les tables, une bande grise opaque a 70 % n'est PAS un defaut du
  grillage** (7 % de couverture de face). C'est l'empilement d'environ 1 500
  pieux bi-pieu vus de biais. Elle sort plus claire que la lisiere : acier
  galvanise contre ecorce, c'est juste.
- **Le defrichement se voit aussi de loin** : les buissons de l'ancienne
  pepiniere (400-585 m), dans l'emprise des tables + 6 m, faisaient une bande
  rousse. On les remplace par la lisiere a 620-700 m que donne le LiDAR,
  texture prise sur les memes lignes, sources au-dela de 250 m seulement.
- **De ce point, 70 % des pixels du projet sont caches** par des bosquets a
  290-370 m : le projet n'apparait qu'en liseré sur environ 40 % de sa largeur.

**Le tangage se tranche AU SOL, pres du projet, pas sur un repere lointain.**
Remarque du CDP (09/11/2026) : « on dirait qu'elle flotte un peu au-dessus du
sol ».
- A 1,85 deg, le pied des tables tombait 10 px au-dessus du bord du pre. La
  bande sombre entre les deux etait du « sol nu a 180-340 m » pour le LiDAR, et
  le pied des buissons pour la photo.
- A 2,04 deg (-9 px), le pied des buissons et celui du projet tombent ensemble
  sur le bord du pre.
- Le haut du batiment a 3,6 km disait 1,75 : il cale l'horizon lointain, pas
  le contact au sol a 400 m.
Pour faire varier le tangage, inutile de relancer 26 min de rayons ni le
rendu : decaler le RENDU et les PROFONDEURS de f.tan(delta) px. C'est exact a
0,04 px pres dans une bande proche du centre, ensuite on recompose (variante
`LT_SUFFIXE=_dv9`).

**Un ouvrage derriere la centrale se voit SOUS les modules dans le rendu.**
Remarque du CDP (10/11/2026) : « on voit la citerne alors qu'elle est de
l'autre cote de la centrale ». La bache (1,5 m de haut, a 620 m) passait sous
les modules, qui commencent a 2,50 m, entre les pieux, et sortait en tache
vert clair alors que 19 a 21 tables la cachent en plan.
- Avant de livrer une vue lointaine, compter les tables traversees en plan par
  la ligne de vue vers chaque ouvrage (bache, poste, local).
- Au-dela de quelques rangees, retirer l'ouvrage du rendu de cette vue et le
  noter dans la pose.
