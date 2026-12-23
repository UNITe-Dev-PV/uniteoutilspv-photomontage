---
name: photomontage-portail-decroche-de-sa-cloture
description: "un portail refuse par `_cordes` disparait sans un message ; a La Bruere le cote de fermeture manquant faisait 2,88/3,06 m (corrige d5619a6), la correction amont n'en laisse que 0,55 m, encore hors tolerance ; le registre ne liste JAMAIS les portails"
type: feedback
---

A La Bruère, le portail proche ne sortait pas au montage de l'Image 1, alors
que le contrat en déclare deux.

**Why:** `ouvrages_techniques._cordes` ne retient un portail que si LES DEUX
BOUTS du segment dessine sont a moins de `TOL_PIVOT = 0,35 m` de la cloture.
Deux causes s'empilaient, et la premiere attribution etait FAUSSE :
- **2,88 et 3,06 m venaient du cote de fermeture** : `_cordes` tirait une
  LineString sur `anneau(pts)`, qui retire le point repete — le 14e cote
  manquait. Corrige le 12/11/2026 (commit d5619a6, `LinearRing`). Le meme
  defaut privait Sarnois et Montholon de tout portail, Rai d'un sur trois, et
  Bray retombait sur les pivots (2,69 m pour 7,00).
- **la correction amont ne pese que 0,57 et 0,52 m** : `generateur-dp` a
  retire la cloture de 4,05 m vers la limite (`corrections_plan`) sans deplacer
  les portails. C'est encore au-dessus de 0,35 m : APRES d5619a6 le portail
  proche de La Bruère reste refuse. Le lointain (0,14 / 0,20 m) passe.

⚠️ LE REGISTRE NE PROUVE RIEN SUR LES PORTAILS. `ouvrages()` n'y inscrit que ce
que pose `_pose` (postes, conteneurs, citernes, BESS) : un portail monte n'y
figure jamais. Pour voir les portails, lire `OT.portails(scn, verbose=True)` ou
le `compte` qu'imprime `ouvrages()`. Restaient refusees en silence apres
d5619a6 : La Bruère (0,57/0,52 m), deux cordes a Bray (2,48 et 2,38 m), une a
Saint-Cyr IND07 (1,38 m), une a Saint-Aubin (0,85 m).

**How to apply:** pour recoller localement un portail decroche, **projeter le
MILIEU de la corde** sur la cloture et reposer la corde a sa largeur declaree
(`portails_plan[].largeur_m`). Deux variantes fausses : la translation moyenne
des bouts s'annule de part et d'autre d'un coude, et projeter chaque bout
ETIRE la corde (9,84 m pour 4,00). La rotation d'anneau ne sert plus depuis
d5619a6 ; si on y revient, tourner ET refermer, faute de quoi
`geometrie_cloture` perd un cote — a La Bruère 6,9 m a 7 m de l'objectif, soit
la moitie droite du cadre sans cloture. Ce qui compte est la DISTANCE d'un
cote, pas sa longueur.

Depuis 3923c5f (13/11/2026), toute la chaine de cloture lit les deux
ecritures de la fermeture par `OT.parcours` : grillage, ouvertures, pivots,
cap de secours, garde, page de calage, et `_cordes`. Restent aux sommets
bruts la haie paysagere, le catalogue et les traces 2D d'avant Blender. A
Joux le cote de fermeture longe le local technique : monte sans ouverture il
barrerait sa facade. Voir [photomontage-la-bruere-site-boise](photomontage-la-bruere-site-boise.md).
