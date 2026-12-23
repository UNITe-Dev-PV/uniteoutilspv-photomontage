---
name: photomontage-calage-sur-eoliennes
description: "Caler sur les eoliennes sans EXIF marche, mais un ajustement a 4 mats n'est PAS unique et donne de faux amis ; il faut une contrainte independante"
type: project
---

Sans EXIF, on peut chercher focale et cap sur les eoliennes visibles a l'horizon :
positions par Overpass (OSM, `generator:source=wind`, **avec un `User-Agent`** sinon
406), mats detectes dans la bande de ciel au-dessus de l'horizon (par colonne, le
pixel le plus clair moins un median glissant de 61 px), puis ajustement de
`x = cx + f.tan(az_i - A)`.

**⚠️ LE PIEGE, PAYE LE 02/10/2026 SUR JOUX-LA-VILLE.** Quatre mats isoles de 200 m
s'ajustaient a **0,77 px de rms**, espacement irregulier (0,85 / 0,80 / 2,43 deg),
et l'ajustement sur ces quatre points seuls redonnait celui sur les 180 du catalogue
a 0,005 deg pres. J'en ai conclu que la pose etait etablie : cap 330,9 deg et
47,8 mm eq., contre 314 deg et 26 mm supposes. **C'etait faux.**

Enumeration de TOUS les quadruplets du catalogue compatibles avec les 4 pics :

    498 quadruplets s'ajustent a moins de 3 px,
    focales de 1202 a 3600 px (20 a 61 mm eq.),
    le meilleur a 0,14 px de rms — bien mieux que mes 0,77.

Deux parametres libres contre quatre points, puises dans 81 machines serrees en
azimut : des centaines de solutions. Un bon rms ne prouve RIEN ici, et
« l'espacement irregulier ne peut pas etre du hasard » est un raisonnement faux
tant qu'on n'a pas compte les quadruplets candidats.

**Et la validation visuelle ne vaut rien non plus** : superposer les eoliennes
projetees aux mats reels apres avoir ajuste SUR ces mats est circulaire. Elle
etait belle et elle ne testait rien.

**Ce qu'il faut faire a la place :** ajouter des contraintes independantes avant
de conclure. Sur Joux, deux ont suffi a ramener la focale dans 1600-2000 px
(27-34 mm, donc pres des 26 mm supposes) :

  - la camera est SUR LA ROUTE (visible au premier plan de la photo, et l'ortho
    donne la route) ;
  - le site se projette sur la zone decapee de la carriere, mesurable dans la
    photo et sur l'ortho.

Meme ainsi, la solution reste etalee — f de 1550 a 2025, position sur 80 m. **Les
eoliennes degrossissent, elles ne calent pas.** Le calage reste celui des points
cliques, et il faut y cocher « ajuster aussi la focale ».

Le controle honnete d'une pose est toujours le meme : predire quelque chose qu'on
n'a PAS utilise pour l'ajuster, puis le verifier. Voir
[photomontage-focale-position-degenerees](photomontage-focale-position-degenerees.md).
