---
name: photomontage-saint-hilaire-bipoteaux-et-batiments
description: "Saint-Hilaire — ombrières sur portiques BI-POTEAUX, et les bâtiments du bord gauche sont CONSERVÉS bien que le plan les mette dans l'enceinte"
type: project
---

Deux décisions du chef de projet du 23/10/2026, sur Saint-Hilaire-la-Plaine
(23) :

**1. « Les structures sont a priori bi-poteaux. »** La pose doit porter
`"structure": "bipieu"`. `pose_P10` l'avait, `pose_SV_Sud` et `pose_P02`
étaient MUETTES — et l'export prenait `monopieu` sans un mot, pour une ombrière
de 16,5 m de rampant dont le bord haut est à 5,9 m.

⚠️ **Le défaut est TOUJOURS LIVE sur `main`.** Cette note disait le contraire ;
mesuré le 01/11/2026, c'est faux : `exporter_blender.py` garde
`structure="monopieu"` en défaut de signature, son site d'appel fait
`pose.get("structure", "monopieu")` sans un mot, aucun seuil de rampant
n'existe dans `exporter_blender.py`, `tables_plates.py` ni `montage.py`, et
aucun des sept commits de `main` touchant ce fichier ne porte sur la structure.
Le remède était une intention, pas un état de l'arbre.

La racine est supprimée par la branche `fondation-au-contrat`, dont la tâche 7
fait **gagner le contrat sur la pose** : le contrat portant
`pieds_par_portique`, une pose muette n'aura plus de pouvoir. Voir
[photomontage-contrat-generateur-dp](photomontage-contrat-generateur-dp.md).
⚠️ **`pose_P02` reste à reprendre** : son montage montre encore un pieu par
portique.

**2. « Il faut garder les bâtiments existants sur la gauche. »** Les hangars
agricoles à 89-125 m de la station SV_Sud sont CONSERVÉS. Le plan ne les
épargne pas : 75 % de leur emprise au sol tombe dans le polygone de clôture, et
aucune des cinq `zone_evitee` ne les couvre. C'est donc une décision qui ajoute
à ce que le plan dit, pas une lecture de plan ([photomontage-dxf-fait-foi](photomontage-dxf-fait-foi.md) ne
tranche que les désaccords, pas les silences). Le reste de la pépinière —
rangs, serres, clôture — est bien démoli.

**Why:** sans la consigne, l'emprise clôturée est remise en herbe en entier et
les bâtiments disparaissent du montage.

**How to apply:** détourer les bâtiments sur la LUMINANCE (aucun couvert
naturel du cliché ne dépasse L = 103 : herbe 90, haie 89, terre nue 103 ; les
toits sont à 120-165), rattacher les pans à l'ombre par connexité, les exclure
de l'effacement ET du sol peint, puis les recomposer **par comparaison de
profondeur**. ⚠️ La profondeur d'un bâtiment est celle de **son pied**, colonne
par colonne : un seuil plat laissait repasser devant 338 px de piste et 359 px
d'ombre portée situés entre 93 et 130 m, et le hangar blanc sortait
translucide. Voir [photomontage-un-poteau-dans-l-herbe-est-vert](photomontage-un-poteau-dans-l-herbe-est-vert.md).


**3. La piste légère ne passe pas entre la clôture et les hangars.** Mesuré le
25/10/2026 sur l'ortho IGN : les deux hangars les plus proches sont à **3,92 m
et 4,10 m** de la clôture, et la piste fait **6,00 m**. Elle les recoupe donc
sur 2,87 et 3,61 m de profondeur. « Rapprocher la piste de la clôture » ne
suffit pas : elle la longe déjà à **0,65-1,80 m**, et la presser à fond ne
gagne qu'environ 1,5 m. Il faut arbitrer entre rétrécir la piste localement,
décaler la clôture vers l'accotement (il y a de la place côté route), la faire
passer à l'est des hangars, ou démolir les deux petits (15,5 x 6,7 et
15,9 x 7,5 m). ⚠️ À remonter à la chaîne de conception : le `geometries.gpkg`
porte le tracé actuel.
