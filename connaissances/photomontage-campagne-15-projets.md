---
name: photomontage-campagne-15-projets
description: "Campagne de ~15 photomontages début octobre 2026, entrées standard (photo géoloc + DXF complet ou DXF tables + plan PDF) ; les points de vue viennent du BE ou du CDP, existants ou à reprendre"
type: project
---

Le responsable PHOM veut faire produire une quinzaine de photomontages (PHOM) d'ici début
octobre 2026, sur des entrées standardisées :

- une photo géolocalisée, soit fournie directement, soit extraite du rapport
  photo-géoloc HTML ;
- un plan DXF, soit **complet** (tous les éléments de la centrale, cas
  Sarnois), soit **limité aux tables** (cas Helioscope / Gannay) — et dans ce
  second cas un plan PDF avec tous les éléments dessinés, plus les données
  techniques de base.

**Le point de vue est variable et il n'est pas toujours acquis** (dit le
23/09/2026) : il vient tantôt du BE, tantôt du chef de projet, et il est soit
**déjà existant**, soit **à reprendre**. C'est donc un paramètre du projet, pas
une donnée d'entrée fixe — et quand il est à reprendre, `proposer_vues.py` sert
à le choisir avant la visite.

**Why:** l'objectif n'est pas un montage réussi mais un *débit* : la contrainte
est le nombre d'aller-retours de validation par vue, pas le temps de calcul.
À Gannay il en a fallu une douzaine, dont la moitié sur le seul masque de
premier plan.

Et le pilote de Saint-Cyr (23/09/2026) a été **abandonné sans livrable** :
photos prises à **3,6 m et 9,3 m de la clôture**, là où Gannay et Sarnois sont
à 100-400 m. À 3,6 m un portail de 7 m couvre 2 603 px sur une image de 2 040,
et l'incertitude GPS d'un téléphone (5 à 10 m) rend le calage indéterminé.
Aucun réglage ne rattrape une prise de vue de détail d'ouvrage : ce n'est pas
une insertion paysagère.

**How to apply:** avant de lancer un projet, verrouiller les quatre points qui
ont coûté les itérations de Gannay et de Saint-Cyr — la **distance de prise de
vue** (si elle est inférieure à ~30 m de la clôture, le dire tout de suite et
proposer de reprendre la vue), la focale (voir
[photomontage-focale-position-degenerees](photomontage-focale-position-degenerees.md)), le détourage de premier plan
(proposer le contour AVANT de rendre, pas après), et la correspondance
fichier ↔ numéro de vue du dossier.
