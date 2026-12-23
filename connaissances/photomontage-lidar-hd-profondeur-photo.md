---
name: photomontage-lidar-hd-profondeur-photo
description: "Le LiDAR HD de l'IGN donne la PROFONDEUR de chaque pixel de la photo : controle de calage independant, masque de premier plan par distance, et il separe la vegetation de l'enceinte du bois lointain — ce que defrichement.py jugeait impossible"
type: project
---

La Geoplateforme sert le LiDAR HD en WMS-R, en altitudes brutes : couches
`IGNF_LIDAR-HD_MNS_ELEVATION.ELEVATIONGRIDCOVERAGE.LAMB93` (et `_MNT_`, `_MNH_`),
`FORMAT=image/x-bil;bits=32`, CRS EPSG:2154, 0,5 m. Le depot ne l'utilise pas
encore (scripts `scv_*` de la session du 08/11/2026, scratchpad seulement).

Un rayon par pixel, avec la matrice de la scene, donne distance, point touche
et hauteur sursol. Mesure sur Saint-Cyr SV_Est (Street View, 800 px) :
- **calage** : silhouette LiDAR du lointain a 1 px de la photo (mediane, 344
  colonnes), decalage horizontal nul — une contrainte INDEPENDANTE, dont
  [photomontage-calage-sur-eoliennes](photomontage-calage-sur-eoliennes.md) dit qu'on manque toujours ;
- **defrichement** : 9 449 px de buissons DANS l'emprise des tables, que le
  relancer dans un MNS ramene au MNT classe en ciel / bois exterieur
  (255-295 m) / sol. `defrichement.py` dit « rien dans l'image ne separe » un
  bois lointain d'un buisson proche : le LiDAR le fait.

**Why:** sans profondeur, le premier plan se decide par adjacence de pixels, et
cela a deja menti (citerne « posee » a 1 px pres, 0,70 m au-dessus de sa dalle).

**How to apply:** pieges mesures —
- le LiDAR ne voit pas l'objet MINCE (panneau, fut, lampadaire) : ses rayons le
  traversent et touchent ce qui est derriere — detourer et proteger a la main ;
- un FEUILLU proche sort 30 a 50 px plus etroit que sur la photo de septembre
  (releve hors feuilles ?) : ne pas croire le bord LiDAR d'une couronne proche ;
- prendre l'emprise au-dela du plus lointain utile (340 -> 800 m a change 67 px) ;
- reconstituer un bois cache : forme LiDAR + couleur mediane du FEUILLAGE visible
  a meme profondeur sous la cime. Recopier la texture repete ses arbres
  reconnaissables ; un arbre nu dans la reserve fait sortir un camouflage.
Voir [photomontage-defricher-une-masse-pas-une-frange](photomontage-defricher-une-masse-pas-une-frange.md).
