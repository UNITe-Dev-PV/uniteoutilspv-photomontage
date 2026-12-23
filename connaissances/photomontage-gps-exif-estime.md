---
name: photomontage-gps-exif-estime
description: "Le champ GPSProcessingMethod declare parfois lui-meme que la position a ete reconstituee a la main — a lire avant de caler dessus"
type: feedback
---

Avant de donner le moindre poids au GPS d'une photo de reportage, lire
`GPSProcessingMethod` (IFD GPS, tag 0x001B). A Saint-Hilaire les trois photos
fournies ne portaient QUE du GPS — ni marque, ni modele, ni focale, ni date —
et le champ disait :

    P01_IMG_9344  MANUAL_REFERENCE_ANNEX_4
    P02_IMG_9346  MANUAL_RECONSTRUCTION_ESTIMATED
    P10_IMG_9364  MANUAL_RECONSTRUCTION_ESTIMATED

**Why:** P01 et P02 tombaient au meme point a 0,3 m pres. Deux prises d'une
meme station ne se ressemblent jamais a ce point : la coordonnee de P02 a ete
RECOPIEE de P01. Le champ le disait, et il l'aurait dit avant qu'on cale
dessus. C'est le meme defaut que
[photomontage-carte-geoloc-non-calibree](photomontage-carte-geoloc-non-calibree.md) et
[photomontage-rapport-photos-inexploitable](photomontage-rapport-photos-inexploitable.md), mais cette fois la preuve est
dans le fichier, gratuite.

**How to apply:** lire le champ au moment de l'inventaire des entrees, avec la
focale et les dimensions. S'il contient ESTIMATED, RECONSTRUCTION ou MANUAL,
la position ne vaut qu'un reperage grossier : il faut une contrainte
independante dans l'image, voir [photomontage-la-voie-sous-la-camera](photomontage-la-voie-sous-la-camera.md).
Et deux photos a moins d'un metre l'une de l'autre sont un signal en elles-
memes, meme sans le champ.
