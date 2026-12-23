---
name: photomontage-contrat-generateur-dp
description: "Le photomontage doit consommer le contrat de generateur-dp (geometries.gpkg + projet.json) et alimenter sa planche DP 6"
type: project
---

Les deux dépôts se rejoignent, et ni l'un ni l'autre ne le dit.

`git_unite/generateur-dp` porte un **contrat de sortie versionné** —
`sortie/{projet}/geometries.gpkg` + `projet.json`, `VERSION_CONTRAT = 2`,
champ `origine` — que deux producteurs écrivent à l'identique : le lot 2
(`dp_socle/helioscope.py`, DXF HelioScope) et le lot 2bis
(`dp_socle/import_be.py`, plan du BE). Un test interdit aux deux de diverger.

En aval, `dp_socle/planches/dp6_insertions.py` compose la planche « Insertions
paysagères » à partir de **2 ou 3 images par point de vue** : l'état actuel,
le photomontage, et le photomontage avec mesures paysagères. C'est exactement
ce que produit le dépôt `photomontage`.

**Why:** tout ce que j'ai écrit à Gannay pour lire le DXF HelioScope et le
caler en Lambert 93 (`caler_site.py`, corrélation FFT sur l'orthophoto IGN)
double `helioscope.py`, qui le fait mieux — il reconstitue le géoréférencement
par la résolution de l'entité IMAGE, qui encode le zoom Web Mercator donc la
latitude, avec un test d'intégrité sur la partie fractionnaire.

**Le but est de se passer du bureau d'études** (dit le 24/09/2026). Les
photomontages doivent pouvoir se faire depuis un dossier HelioScope + plan PDF
seul, sans DXF du BE. C'est ce qui a décidé la reconstruction 3D des tables
côté photomontage (`tables_plates.py`) plutôt que d'exiger un plan 3D.

**How to apply:** ne plus relire de DXF ni de PDF côté photomontage — partir
du contrat. Et coder la digitalisation du plan PDF DANS generateur-dp, comme
troisième producteur du même contrat, pas comme un script de projet. Attention
à sa convention : « une conversation par lot », donc cela passe par un brief
dans `_briefs/`, pas par une modification au fil de l'eau. Voir
[photomontage-campagne-15-projets](photomontage-campagne-15-projets.md).
