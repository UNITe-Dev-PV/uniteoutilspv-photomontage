---
name: photomontage-rai-vues-a-b-est
description: "Rai (61), vue A (19-20/11/2026) : premier calage FAUX (cap 15,3 au lieu de 23) — LiDAR lointain pris dans la direction de la boussole fausse, immeubles mal identifies ; repris par accord du ciel pixel par pixel ; portail du plan 4,4 m a cote de l'entree"
type: project
---

Complement DP : un PHOM de plus. Photos A et B (iPhone XS, 21/10/2026 14:53,
soleil 201,7 grille / 28 deg), meme station, sous l'arbre en bout de la haie
nord-sud, coin sud-est. A montee (`RAI_vueA_*`), B non retenue (B = A + 23,83).

**Le premier calage (19/11, cap 15,3) etait faux** ; le CDP l'a vu au portail
« trop a gauche » et a l'absence de tout panneau. Deux causes :
- **le LiDAR lointain avait ete telecharge vers l'OUEST**, la ou la boussole
  (fausse de ~100 deg) faisait regarder la vue : vers le NNE le profil
  s'arretait a 540 m, la crete du fond n'entrait jamais dans le calage ;
- **les immeubles de B mal identifies** : plusieurs groupes de toits a 4-5 km
  se ressemblent ; ceux qui collent sont les plus hauts (253-255 m, 72-77 deg).

**Ce qui a tranche : l'accord du CIEL, pixel par pixel** (`rai_ciel.py`) : ciel
photo contre profil MNS (proche 0,5 m + lointain dans la BONNE direction), sur
une grille position x cap x tangage. Profil a partir de 10 m : le MNS ne garde
que le dessus du houppier, sous l'arbre il bouche tout ; zone des branches
au-dessus de l'objectif exclue. Vallee position/cap residuelle (5,2-5,5 %) :
milieu retenu, cap 23,0, a 4,5 m du GPS.

Les reperes ponctuels (petits arbres proches) se contredisaient : un arbuste du
LiDAR a ete coupe depuis. Ne pas caler sur des arbres de 4-5 m a 20 m.

**Le portail SE du plan est dessine ~4,4 m a l'ouest de l'entree existante** ;
le CDP le veut entre les deux poteaux de l'entree : decale dans la scene
(`rai_scene.decaler_portail_se`), le reste du plan ne bouge pas.

**Regle de masquage du CDP** : seuls masquent les arbres a hauteur du portail
(bosquet, buissons secs du pied, petit arbre, haie, chene) ; « les arbres de
second plan sont bien loin derriere les panneaux ». Ombres portees : profondeur
du sol LiDAR, sinon jamais masquees (bandes noires).

Outillage : portail sur le segment de fermeture ecarte en silence (`_cordes`,
contourne par `decaler_anneau`) ; `ral_menuiserie` ajoute (defaut 6003) ; RAL
7016 nuancier. Teintes a confirmer : postes 7016, portail 6005, bache 6011.

**26/11/2026 — plan du 25/11 (`PV-Rai_contrat_20261125.zip`), vue A v2.**
Ancien contrat archivé dans `projets/61. Rai/archives/` (fichier renommé :
`dossiers.contrat` exige UN seul `geometries.gpkg` sous le projet) ; v1 dans
`montages/v1_2026-11-20`. Scripts : `rai_scene2.py`, `rai_split.py`, `rai_monter.py`.
- Le plan met le portail SE ~11 m à l'ouest, au bout d'un accès en biseau,
  **dans le bosquet de bouleaux** (25 m² de végétation LiDAR sur 46, jusqu'à 7 m).
  Le CDP l'a remis entre les deux poteaux de l'entrée existante et
  **corrigera le plan** : accès en biseau supprimé, ancienne corde refermée.
- Pièges du contrat : `piste_lourde_existante` porte le calque « Piste lourde »
  (sans « existante ») → l'anneau sortait en grave neuve ; « zone de remise »
  = « zone gardée libre » (légende DP 2), pas un conteneur ; bac de rétention
  (17,5 × 3 × 2,3 m) écarté par le lecteur, monté à la main en tôle.
- Puis le CDP : « au plan on a la citerne derrière le portail ». Le bloc aire
  en T + citerne + aire d'aspiration suit le portail (+10,6 m LE LONG de la
  piste, pas le vecteur brut) ; tout décaler ne rentrait pas (courbe de piste,
  BESS à 7 m de la clôture), donc le PTR et ses abords prennent la place
  libérée (−24,3 m, entre PDL et aire en T). Carte :
  `RAI_vueA_zone_technique_montee.jpg`. **Visée oblique** : l'« arrière » du
  portail en plan sort À GAUCHE du portail sur la photo ; au travers, on voit
  ce qui est 10-20 m plus à l'est.
- 2e retour : l'échange mettait le BAC derrière la citerne (« gros conteneur ») ;
  le CDP veut **TOUT décaler** (+10,6 m, PDL compris → il entre au bord gauche ;
  variante `_pdlfixe` livrée). Bac = **bassin béton ouvert**, pas un conteneur.
  Bout est à reprendre au plan (refroidissement sur la piste, aire hors enceinte).
- 3e-4e retours (26/11) : PDL HORS CHAMP (non décalé) ; bac semi-enterré 0,5 m ;
  ancienne clôture bois EFFACÉE de la photo (`rai_effacer_ancienne_cloture.py`,
  photo `..._sans_ancienne_cloture.png`) ; piste périphérique DESSINÉE en entier
  (« assumer la piste plutôt que des taches dans l'herbe ») — depuis 7bf5d47 le
  lecteur garde « existante », on le retire sciemment dans `rai_scene2`.
  Masques = MATTES PROGRESSIVES (`rai_mattes.py`, M∈[0,1] + distance seuil T) :
  plus de zones rectangulaires ni de colonne binaire « végétation devant la
  clôture » — elles cachaient la clôture neuve en bandes verticales entières.
  Ligne du CDP : tout le fond sous elle est caché. Panneaux : base 58/68/102 →
  bleu saturé, 84/74/44 → olive ; réponse ~linéaire, viser 70/72/77.
- Masques v3 : contour TRACÉ du bouquet de bouleaux (à sa gauche = bois lointain,
  les tables s'y voient) ; pied de l'entrée : poteaux, tiges du bouleau et crête
  tracés à la main (`rai_pied_entree.py`). Ni teinte (G−R ≈ −8) ni grain (sd5 ≈ 8,5)
  ne séparent les tiges sèches de la prairie d'automne lointaine ; le top-hat fait
  des taches brunes. Voir [photomontage-un-poteau-dans-l-herbe-est-vert](photomontage-un-poteau-dans-l-herbe-est-vert.md).
- Masquage v2 : écran plein du bosquet jusqu'à v 2120 (plafond 18 m) ; au pied de
  l'entrée, la prairie entre les herbes est à 100-130 m (LiDAR) — ne
  l'occultent que les vieux poteaux, l'écorce du bouleau et la crête des herbes
  denses ; l'ancien plafond de 30 m y effaçait la citerne (33-40 m).
- Au dossier : la DP 6 n° 10 bis « Vue B » cite la photo 125322881 (notre B)
  et trace le cône à 302° (compas EXIF faux de ~96°) ; le vrai cap est 23° (A).

Voir [photomontage-calage-page-position-libre](photomontage-calage-page-position-libre.md), [photomontage-cap-par-repere-lointain](photomontage-cap-par-repere-lointain.md).
