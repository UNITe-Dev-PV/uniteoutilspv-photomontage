---
name: photomontage-bedarieux
description: "Bédarieux (34), PHOM pour le complément du cas par cas et le pôle ENR (demande de la CDP, 26/11/2026) : captures Street View 4/5 et 6 depuis la D908, AUTORISÉES AU DOSSIER par exception (crédit © Google), projet au sommet d'une colline à deux paliers"
type: project
---

Demande de la CDP (courriel du 26/11/2026, « Bédarieux (34) - PHOM ») : le complément du cas
par cas ET les pièces du pôle ENR demandent des photomontages d'insertion paysagère. Vues retenues :
photo 4 ou 5 (même point, recul différent, depuis la D908, cap ~192-198) et photo 6 (cap ~61). Photos 1
et 2 sont dans l'emprise (peu pertinentes) ; photo 7 = prise depuis le chemin du 1er palier.

**EXCEPTION À LA RÈGLE STREET VIEW (décision du responsable PHOM, 30/11/2026)** : les photos 4, 5, 6 sont des
captures Street View, et elles vont AU DOSSIER réglementaire, crédit « © Google » porté sur chaque image.
La règle générale (concertation uniquement) reste valable ailleurs.

Site (notes de la CDP) : projet au sommet d'une « colline » qui surplombe la D908, deux niveaux ; le
premier palier est un chemin où l'on ne s'implante pas (violet sur sa coupe N/S). Contrat :
`PHOM/PV-Bédarieux-IND01/` (26/11/2026). Positions des photos saisies à la main dans « Visite de site
(2).html » (pas d'EXIF) : 4 = 43,610268 / 3,172112 cap 192 ; 5 = 43,610331 / 3,172239 cap 198 ;
6 = 43,607369 / 3,168947 cap 61 ; 7 = 43,609146 / 3,171271 cap 223.

**Etat au 30/11/2026 (soir)** — scripts dans le scratchpad de la session (bed_*.py) :
- **Vue 4** calee ciel + cabine taguee (rms 1,8 px) ; montage fait : depuis la D908 la crete du 1er palier
  cache presque tout, seuls cloture, portail et haut des PDL/locaux depassent sur le ciel. Le LiDAR porte
  sur cette crete 1 a 2 m de vegetation absente de la photo (hiver/fauche) : un pixel de CIEL de la photo ne
  masque jamais.
- **Vue 6** : le ciel seul glissait de 43 m le long de la D908 (camera APRES la borne PR 44 qu'on voit 16 m
  devant). Recalee sur la ROUTE : axe (ligne continue), rive (tirets), bord herbe du caniveau (+6,8 m, fond du
  caniveau a +6 au profil LiDAR) et pied de la **borne PR 44** (BD TOPO `point_de_repere`, 713641,2 /
  6278711,3). Avec h impose a 2,5 m la voie sortait a 6,1 m : **hauteur de camera resolue a 1,68 m**, voie
  3,5 m, f 767 px, camera sur la voie NO (sens vers le SW), 16,5 m avant la borne.
- Vue 6 : les tables sont derriere la haie du talus (hors enceinte, gardee : la notice DP11 dit « UNITe
  gardera une bande de la flore existante du cote de la departementale »). La vegetation DANS l'enceinte qui
  borde la cloture (mediane 1,9 m de la cloture) decide de tout : defrichee a emprise+2 m -> 350 px de tables
  visibles ; a emprise+6 m -> 4 100 px. Question posee au responsable PHOM le 30/11.
- La grave (pistes) n'a que les sommets de son contour : triangles plans jusqu'a 1,5 m au-dessus du LiDAR,
  piste en ruban beige sur le ciel -> subdiviser a 1,5 m et redraper (`draper_grave`).
- Piste d'acces « PVcase Road » = chemin prive EXISTANT (notice) : seule la partie a moins de 8 m de
  l'enceinte est dessinee.

- **Vue 4, « le projet flotte au-dessus de la butte » (responsable PHOM, 30/11)** : ni masque ni tangage (colline a
  150-400 m a +1 px, cabine a 1,8 px) ; le SOL LiDAR de la crete sous garrigue est 0,3 a 1,4 m trop haut, la
  cloture s'y pose et flotte sur une bande de ciel. Correction : rendu descendu de l'ecart crete photo - crete
  MNT, en RAMPE lineaire (Theil-Sen, 1,5 -> 6,9 px) — un decalage colonne par colonne cintrait le portail.
- **Vue 4, « un gros trou entre le sol et la centrale » (responsable PHOM, 07/12)** : apres la rampe, le pied des objets
  touchait la crete a 1-3 px, mais le SOL DU MODELE n'est jamais dessine (capteur d'ombre transparent) : la ou
  le modele voit le terre-plein (sous la reserve incendie, au pied du portail, dans une encoche de la crete),
  la photo montrait du ciel. Mesure : carte AVEC sol_ombre, sol plus proche que tout objet, au-dessus de la
  crete photo et sur du ciel photo (80 px) ; on y peint la teinte de la crete juste dessous, grillage repasse
  devant (`composer(..., sol_visible=True)`).
- Le scratchpad est purge des fichiers de plus de ~12 jours : lt_horizon, lt_lidar, carte_materiaux ont ete
  reconstruits le 07/12 depuis le transcript (Write + modifs bash rejouees ; image de la vue 4 reproduite a 0 px).
- **Vue 6, horizon lointain** : la colline bleutee du bord gauche est AU-DELA du LiDAR (4,4 km) ; la caler
  exigeait 5 a 11 deg de roulis, que le poteau de la borne PR 44 (vertical a 0,5 px) exclut. Calage route garde.
  `DF._est_ciel` prend cette colline brumeuse pour du ciel : saut de luminance a la place.
- **Vue 6, defrichement 6 m** : ~30 000 px a effacer sur la ligne de ciel (2 arbres nus + buissons) ; cinq
  restitutions automatiques ratees (Telea : trainees et rectangles ; fermeture : nuages en pates ; lignes :
  rayures ; ortho et colline de la photo 4 : camouflage). Le ciel couvert pres de l'horizon ne pardonne pas.
  Bande conservee : 205 px changes, parc invisible.

Voir [photomontage-captures-streetview](photomontage-captures-streetview.md), [photomontage-auzainvilliers-complements-rd18](photomontage-auzainvilliers-complements-rd18.md),
[photomontage-bande-cloture-tables](photomontage-bande-cloture-tables.md), [photomontage-defricher-teinte-et-grain](photomontage-defricher-teinte-et-grain.md).
