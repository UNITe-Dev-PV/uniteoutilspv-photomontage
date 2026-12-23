---
name: photomontage-orientation-banque-references
description: "Orientation du responsable PHOM pour l'outil photomontage (08/09/2026) : banque de photomontages de référence (HOCH) avec métadonnées, ouverture à l'IA générative, exemples stockés dans exemples/references-HOCH"
type: project
---

Le 08/09/2026, après le prototype géométrique jugé insuffisant, le responsable PHOM a fourni 3 vues
de photomontages réalisés par HOCH (prestataire) sur un autre projet : Avant / Après sans
mesures / Après avec mesures (« mesures » = mesures d'intégration paysagère, haies et arbres).
Copiées dans `photomontage/exemples/references-HOCH/` avec un `references.csv` à compléter.

Ce qu'il propose : une banque de photomontages existants dont le nom ou les métadonnées
donnent la configuration (1V/2V/3V, hauteur point bas, inclinaison…), pour que les rendus
soient plus réalistes ; il accepte l'usage d'IA générative à chaque photomontage si le résultat
est meilleur.

Ce que montrent les exemples HOCH : rendu 3D composité (matériaux, ombres, brume), PDL en
cabine verte, portail, piste gravier, clôture grillagée à poteaux bois, moutons conservés,
vues A et B issues de Google Street View (caméra ~2,5 m), vue C = photo terrain à 300–500 m
qui donne aussi une bande fine à l'horizon (même situation que Sarnois IMG_6941).

**Why:** le niveau attendu est celui d'un prestataire pro ; la géométrie seule ne suffit pas.
**How to apply:** conserver le cœur géométrique validé (calage caméra, DXF, topo), viser un
rendu 3D (Blender) + masquage végétation, et ne mettre du génératif qu'en finition sous
contrainte de la géométrie. Utiliser la banque comme référence de style et jeu de contrôle.
Voir [photomontage-proto-sarnois-constats](photomontage-proto-sarnois-constats.md).

## Mecanisme retenu le 18/09/2026 : une CHARTE MESUREE, pas un apprentissage

`charte_rendu.py` mesure les paires avant/apres des references (une paire isole au pixel
pres ce que le prestataire a peint) et ecrit `charte_rendu.json`, que `montage.py` lit au
lieu de constantes choisies a l'oeil.

Mesures qui comptent, relevees sur les 3 paires HOCH :
  - luminance des panneaux / luminance du ciel = 0,309 (un RAPPORT, donc transposable
    d'une photo a l'autre, contrairement a une couleur absolue)
  - teinte R/V/B = 1,04 / 1,09 / 0,87 : **chaude et neutre, pas bleue**. Vus de l'arriere
    et en rasant, les panneaux renvoient le paysage, pas le bleu du zenith. Mon rendu etait
    a 0,91 / 1,01 / 1,08, c'est-a-dire bleu : erreur visible.
  - rapport d'ombre au sol = 0,778
  - aeration dans la bande = 0,895 : HOCH ne repeint PAS le sol, il garde la photo et
    ajoute surtout des ombres.
  - ecart-type dans la nappe = 20,2 contre 13 pour un rendu vectoriel : c'est la limite,
    elle demande un vrai moteur 3D avec materiaux.

`REFLEX_MAX` dans montage.py est un plafond de Fresnel CALE (0,16) pour retrouver la charte,
pas une constante physique. A recaler quand de nouvelles references arrivent.

**Format utile a demander** : paire avant/apres du MEME cadrage, sans les mesures
paysageres, plus date et heure (elles donnent le soleil, donc les ombres portees, manque
principal aujourd'hui).

**Why:** cela transforme « inspire-toi de ces images » en quelque chose de verifiable et
reproductible.
**How to apply:** `python charte_rendu.py` a chaque nouvelle reference, puis comparer son
propre montage avec le meme outil (`charte_rendu.mesurer(photo, montage)`).

## Banque livree le 18/09/2026 : 18 projets HOCH

`exemples/references-HOCH/` contient desormais 18 dossiers de projets (182 fichiers, 2,2 Go),
un sous-dossier par site : Albestroff, Billancelles, Brigueil, Crepand, Epeigne, Insming,
La-Ville-au-Bois, Massay, Moulin sous Touvent, Moulin sur Cephons, Pontivy, Ruffec 3,
Saint-Etienne-ss-Barbuise, Saint-Hilaire-le-Vouhis, Saint-Lubin, Sinard, Sougy, SPLE.

Ingestion : `python ingerer_references.py exemples/references-HOCH --par-projet`
(mode PAR PROJET obligatoire : on n'apparie jamais deux sites differents).

**Metadonnees, releve du 18/09** : 37 images sur 156 portent une date, 15 un GPS.
Projets exploitables pour les OMBRES PORTEES (date + heure) :
  - Brigueil (SONY DSC-HX400V, 03/10/2023 09h03, avec GPS sur 5 images)
  - Pontivy (iPhone XS, 07/08/2024 15h58, GPS)
  - La-Ville-au-Bois (samsung + drone DJI, 24/07/2024, GPS)
  - Billancelles (Canon EOS 1000D, 24/07/2025, sans GPS)
  - Moulin sur Cephons (Canon G7X, 15/11/2023), Moulin sous Touvent, Crepand, SPLE,
    Saint-Etienne-ss-Barbuise, Saint-Hilaire-le-Vouhis
Fait notable : chez Brigueil et Pontivy, **les montages APRES conservent l'EXIF de la photo
d'origine**, donc le montage lui-meme est date et geolocalise.

Insming et Sinard n'ont que le PDF : passer par l'extraction d'images.

## Ombres : ne pas confondre position du soleil et conditions d'eclairage (18/09/2026)

Verification faite sur Brigueil A (03/10/2023 09h03, soleil a 10,6 deg d'apres l'almanach) :
la photo est sous lumiere DIFFUSE, aucune ombre portee, et HOCH n'en a pose aucune. Mesure :
surface de sol assombri = 0,04 fois la surface des panneaux, et confinee dans la meme bande
d'image que les rangees, donc contact et non ombre.

Contre-epreuve La-Ville-au-Bois vue C (24/07/2024 11h31, soleil a 49,4 deg, ombres reelles
visibles dans la photo) : le rapport monte a 0,75. Presque vingt fois plus.

**Regle a appliquer** : ombre portee UNIQUEMENT si la photo montre du soleil direct. Une date
et un GPS donnent la POSITION du soleil, pas les CONDITIONS d'eclairage ; c'est la photo qui
tranche. Le rapport surface d'ombre / surface de panneaux est un bon indicateur (0,04 contre
0,75).

**Limite connue** : la DIRECTION des ombres reste invérifiable sans le cap de la camera. Les
XMP DJI de La-Ville-au-Bois ont les champs de nacelle a zero. Comparer l'orientation des
ombres ajoutees a celle des ombres reelles de la photo ne marche PAS si les deux zones sont
eloignees dans une vue oblique : la perspective fait tourner les directions apparentes.

## Cap camera : ce qui marche et ce qui ne marche pas (18/09/2026)

**Marche** : l'HORIZON donne tangage et roulis sans aucun point d'appui (ajustement robuste
sur les colonnes de ciel ; 6,2 px de residu sur la vue drone de La-Ville-au-Bois, soit
-12,58 deg et -2,09 deg). Et si le SOLEIL est dans le cadre, il donne azimut ET tangage d'un
coup, a quelques pixels pres : c'est la meilleure reference possible (Saint-Etienne vue B,
accord a 3,4 deg avec la boussole du telephone).

**Ne marche pas** sur une vue aerienne oblique recalee contre une ortho d'un autre millesime :
  - point de fuite d'une piste : bords mal definis, le point de fuite tombe 507 px hors de
    l'horizon alors qu'il doit etre dessus par construction — bon test de coherence a garder ;
  - points d'appui lus a l'oeil sur une grille : residu de 648 px, points contradictoires ;
  - azimut d'une haie par seuillage : attrape un bosquet, pas une ligne.
Dans ce cas il faut pointer les correspondances a la main dans l'outil de calage.

**Balise EXIF `GPSImgDirection`** : le cap de la camera, ecrit par les iPhone. Seulement 5
images sur 156 chez HOCH. A chercher systematiquement, c'est ce qui rend une photo verifiable.

