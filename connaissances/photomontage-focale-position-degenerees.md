---
name: photomontage-focale-position-degenerees
description: "Calage sur eoliennes lointaines : focale et position sont degenerees (6 % de focale = 100 m de recul a Sarnois) ; ce qui les separe, et ce qui ne les separe pas"
type: project
---

Quand on cale une photo sur des mâts d'éoliennes **tous à la même distance** (1,3 à 1,9 km
à Sarnois), la focale et la position de l'observateur sont **fortement dégénérées** : une
focale plus longue se compense presque exactement par un recul de la caméra. Mesuré le
18/09/2026 sur Sarnois : **6 % de focale valent 100 m de position**. Les deux solutions
ajustent les mâts au pixel près.

**Ce qui ne sépare pas** :
- ajouter des mâts à la même distance — ça ne change rien à la dégénérescence ;
- le score de silhouette booléen de `calage_paysage._accord_silhouette` (présence ou non
  d'un boisement par secteur de 1,5°) : à Sarnois les arbres ceinturent tout l'horizon,
  il vaut 100 % pour des dizaines de positions ;
- des éoliennes très lointaines (7-8 km) : leur étalement angulaire mesure bien la focale
  en théorie, mais il y a trop de quadruplets candidats pour que l'appariement soit sûr.

**Ce qui sépare** : un repère **proche**, donc à forte parallaxe. D'où `arbitre_silhouette.py`,
qui compare le **profil d'élévation** des cimes boisées (40 à 900 m) entre la photo et
l'orthophoto IGN + MNT. Attention : laisser l'horizon libre dans ce test, sinon il mesure
l'horizon et non la position.

**Résultat à Sarnois, non tranché au 18/09/2026** : le test départage la vue 9 en faveur
de la focale EXIF (médiane 1,08° contre 5,84°) et la vue 10 en faveur de l'ancienne focale
libre (0,55° contre 1,31°). Il reste un biais systématique de 15 à 30 px sur l'horizon
ajusté, probablement dû à la hauteur d'arbre forfaitaire de 15 m.

**Ce qu'il faudrait pour trancher** : le GPS des points de vue, ou un repere au sol
de distance connue. Le GPS n'existe pas : les 36 originaux Antea (SM-A525F, 24 mm eq.,
4624x3468) n'ont pas de position, et les quatre qui portent un bloc GPS l'ont VIDE —
date epoque, altitude nulle. Inutile de les redemander.

**Troisieme source, trouvee le 21/09/2026 : la CARTE DE REPERAGE de l'etude d'impact.**
`carte_reperage.py` la georeference sur l'orthophoto IGN par correlation (pic a 23 fois
le fond) et digitalise les 20 fleches. Elle place la vue 9 a E=621861 N=6954039 et la
vue 10 a E=621812 N=6954147, soit **41 m de la pose EXIF contre 59 m de l'ancienne pour
la vue 9, et 26 contre 50 pour la vue 10**. Les deux vues penchent du meme cote, celui
de la focale EXIF. Le symbole fait 42 m de large, donc la position vaut +/- 25 m : c'est
une PRESOMPTION, pas une preuve, mais c'est la premiere independante, et le biais
probable — centre du chevron au lieu de sa pointe — la renforce au lieu de l'affaiblir.

A noter : la carte place la vue 9 a 43 m des premieres tables, la ou la pose EXIF la met
a 4 m et l'ancienne a 101 m. Elle est donc plus proche de l'EXIF tout en restant une vue
PAYSAGERE, ce que la pose EXIF n'est plus.

**Suite logique** : refaire la resection a focale fixee en ajoutant la position de la
carte comme PENALITE, pour obtenir une pose compatible des deux sources a la fois.

**Conséquence pratique** : avec la focale EXIF, les points de vue 9 et 10 remontent de 100
et 65 m vers le nord et se retrouvent **à 10 m de la nappe**. Le photomontage montre alors
un mur de panneaux au lieu d'une vue paysagère. Ce n'est pas un défaut de rendu, c'est ce
que la pose implique.

**Why:** deux jeux de poses coexistent dans `exemples/sarnois-B/reportage-BE`
(`pose_PV*.json` = focale EXIF, `pose_PV*_ancienne_focale_libre.json`) et il ne faut pas
croire l'un « corrigé » et l'autre « faux » sans le repère manquant.
**How to apply:** avant de refaire un calage de ce type, vérifier qu'il existe un repère
proche ou une distance connue ; sinon, annoncer l'incertitude au lieu de livrer une pose
unique. Voir [[photomontage-photos-reportage-paysager-BE]] et
[photomontage-outil-calage-saint-cyr](photomontage-outil-calage-saint-cyr.md).
