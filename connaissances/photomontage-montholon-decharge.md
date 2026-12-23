---
name: photomontage-montholon-decharge
description: "Montholon (89), 12/11/2026 : GPS iPhone a +-116 m resolu par la crete ET deux arbres isoles ; le plateau de la decharge 15 m au-dessus de l'oeil fait monter les rangees contre le ciel"
type: project
---

Montholon (89), DP 2,5 MW, ancienne decharge couverte au bord de l'A6.
Entrees : contrat `generateur-dp`, origine `plan_pdf` + HelioScope, sous
`PHOM/PV-Montholon-(89)` ; notice DP11 V6 ; brouillon DP en PPTX.
Projet monte dans `projets/89. Montholon/`. Livrables : `PHOM_*.jpg`.

Ce qui a servi ou pese :
- **Le PPTX du dossier DP** porte les planches en SVG, texte vectorise, sans
  texte lisible. PyMuPDF (`fitz.open(svg)`) les rend :
  - planche 5 = DP3, la coupe, qui donne BI-PIEU ;
  - planche 3 = DP2, le plan de masse.
- **Le GPS iPhone annoncait +-116 m** (`GPSHPositioningError`) pour les trois
  photos prises a la meme seconde. La crete seule (colline a 800 m, bord du
  site a 270 m) laisse une VALLEE de positions sur 250 m le long de l'axe de
  visee. Deux arbres isoles a 290 m, trouves au LiDAR (objets > 3 m de moins
  de 400 m2 sans voisin), l'ont tranchee : 1 a 4 px en u. Position retenue a
  29 m du GPS ; la boussole iPhone etait juste a 0,3 deg pres.
- **La crete de la photo se trace par programmation dynamique** sur le bord
  « clair dessus / sombre et colore dessous ». Les deux seuillages avaient
  echoue sous un ciel couvert a nuages sombres.
- **Le plateau du site est 15 m au-dessus de l'oeil.** Les rangees au nord de
  l'axe de visee montrent leur face et montent contre le ciel. C'est juste,
  mais c'est la partie la plus visible du montage.
- **Rayons LiDAR alleges** (arret a 750 m, grille fine seule, seconde passe
  limitee a l'emprise) : 9 min au lieu de 26 pour 500 000 px.
- **Notice** : pieux battus sans beton ; cloture « vert sombre » sans RAL,
  rendue en 6005, A CONFIRMER ; teinte des postes et de la citerne non fixee.
- **DP6 a DP8 sont « a renseigner »** dans la notice. IMG_0504 et 0506 sont
  du meme point que « pour PHOM » ; IMG_0507 a 0509 sont a 4-12 m de la
  cloture, donc inutilisables pour l'insertion.

Voir [photomontage-cap-par-repere-lointain](photomontage-cap-par-repere-lointain.md) et
[photomontage-notice-dp-avant-le-rendu](photomontage-notice-dp-avant-le-rendu.md).
