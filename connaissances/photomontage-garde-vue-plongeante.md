---
name: photomontage-garde-vue-plongeante
description: "Le garde-fou de prise de vue sous-estime les vues plongeantes, car il juge la lisibilite sur la hauteur d'une table et non sur l'emprise angulaire"
type: project
---

`garde_prise_de_vue.py` juge la lisibilite d'une vue sur `PART_PROJET_MIN = 0.01` :
la hauteur apparente d'une table de 3 m a la distance de la premiere table visible.
Ce critere suppose une ligne de visee horizontale. **Des que le point de vue domine
le site, il sous-estime la vue d'un facteur 3 et plus.**

Mesure sur Joux-la-Ville (89), vue `Lointain.jpg`, oeil 15,9 m au-dessus du parc :

    critere du garde-fou (hauteur d'une table)      0,80 % -> A REPRENDRE
    emprise angulaire reelle du parc                2,7 %  -> largement lisible
    en largeur                                      34 %   (696 px sur 2048)

La raison : en vue plongeante le parc est vu presque en plan, et c'est la
PROFONDEUR de la nappe de tables (140 m ici) qui remplit le cadre, pas la hauteur
d'une table. L'etendue en elevation passe de 0,46 deg (une table) a 1,54 deg
(toute la nappe).

**Comment appliquer :** avant de recaler une vue que le garde-fou refuse pour
« projet illisible », verifier le denivele entre l'oeil et le parc sur le MNT
(`terrain.charger_mnt`). S'il depasse quelques metres, remesurer sur l'etendue
angulaire du nuage de tables, bas a haut, et non sur `HAUTEUR_TABLE`. Le verdict
peut s'inverser. Voir [photomontage-campagne-15-projets](photomontage-campagne-15-projets.md) : les points de vue
sont choisis par le BE ou le CDP, souvent sur un point haut, donc le cas est
frequent et non marginal.

Le meme module a deja ete corrige une fois sur un defaut de la meme famille —
il mesurait la distance MEDIANE aux tables au lieu de la plus proche, et
recalait une vue ou la premiere rangee remplissait le cadre.
