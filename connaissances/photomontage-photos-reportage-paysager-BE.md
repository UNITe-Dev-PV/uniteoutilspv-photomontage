---
name: photomontage-photos-reportage-paysager-be
description: "Les photos de photomontage peuvent venir du reportage paysager de l'etude d'impact du BE, extractible du .docx ; limites (0,4 Mpx, EXIF perdu) et methode de localisation"
type: project
---

Quand un projet n'a pas de photo terrain exploitable, chercher le **reportage paysager de
l'étude d'impact du bureau d'études**. Trouvé le 17/09/2026 pour Sarnois dans
`generateur-dp/exemples/sarnois-1-DXF/A135824 - Etude d'impact - Sarnois_v0 draft.docx` :
20 prises de vue numérotées, localisées sur une carte (figure 45), avec pour chacune une
légende qui donne le lieu et la direction.

Un `.docx` est un zip : `word/media/*` contient les images, `word/document.xml` leur ordre,
et `word/_rels/document.xml.rels` la correspondance rId → media. Le texte du paragraphe
suivant une image est sa légende. C'est ainsi qu'on relie photo, numéro et direction.

**Trois limites systématiques de cette source :**

1. Word recompresse : à Sarnois 0,35 et 0,42 Mpx. Bon pour une planche de travail, pas pour
   une pièce de dossier. Demander les originaux au BE.
2. L'EXIF est perdu : ni focale, ni GPS, ni date. La focale doit être résolue avec la pose,
   donc il faut deux points d'appui en hauteur (les éoliennes d'un parc voisin font l'affaire).
   Voir [photomontage-outil-calage-saint-cyr](photomontage-outil-calage-saint-cyr.md) point 4.
3. Sans date ni heure, pas de position solaire, donc pas d'ombres cohérentes.

**Localiser une prise de vue** : la carte du BE porte une barre d'échelle (2,488 m/px à
Sarnois) et est orientée au nord. Caler sur un repère commun avec le DXF — à Sarnois la
pointe sud du parc — puis lire les positions des marqueurs. La corrélation automatique de
cette carte avec l'orthophoto IGN a échoué (millésimes différents, teintes d'habillage) :
ne pas s'y fier. Recouper avec le réseau OSM : pour la photo 10, le chemin le plus proche
tombait à 11 m de l'estimation, ce qui l'a confirmée.

À Sarnois, 12 des 20 vues portent « le site n'est pas visible » — l'environnement
intermédiaire et éloigné est entièrement masqué par les haies et le bâti. Seules 2 vues
montrent le site au premier plan.

**Demander les originaux au BE : ça marche.** Antea les a fournis le 18/09/2026, dans
`exemples/sarnois-A|B/Reportage photo Sarnois` : 36 photos en 4624×3468 (16 Mpx, soit 40×
les extractions du .docx), Samsung SM-A525F, **date et heure sur les 36** (24/10/2025,
10 h 50 – 11 h 20), focale donnée (24 mm équivalent → f ≈ 3206 px sur la diagonale).
Toujours **pas de GPS ni de cap**, donc la pose reste à résoudre par points d'appui — mais
la focale n'est plus une inconnue, et le soleil devient calculable.

Retrouver quelle photo originale correspond à une extraction .docx : corrélation croisée
sur des vignettes 64×64 centrées-réduites. BE_09 = S9 (0,999), BE_10 = S10 (0,992). Un
balayage de recadrage centré confirme que Word **ne rogne pas** (k = 1,00), il recompresse
seulement.

**Conséquence non résolue au 18/09/2026** : les focales que la résection avait trouvées
sont 6 % (PV10) à 13 % (PV9) trop longues par rapport à l'EXIF. Le calage est à refaire
avec f fixée.

**Why:** sans cette source, un projet sans photo terrain semble bloqué alors que le dossier
réglementaire contient déjà un reportage complet.
**How to apply:** avant de conclure qu'il n'y a pas de photo, ouvrir le .docx de l'étude
d'impact et lister `word/media`.
