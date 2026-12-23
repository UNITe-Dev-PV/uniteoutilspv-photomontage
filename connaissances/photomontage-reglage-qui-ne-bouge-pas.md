---
name: photomontage-reglage-qui-ne-bouge-pas
description: "Un balayage de reglage qui ne deplace pas la mesure dit que le reglage n'est pas en cause — arreter de caler et aller voir la geometrie"
type: feedback
---

Quand une mesure de rendu sort fausse, le reflexe est de caler la matiere.
**Si le balayage ne deplace pas la mesure, le reglage n'est pas la cause.** Il
faut alors arreter de caler et aller identifier ce qui est reellement rendu.

**Mesure du 02/10/2026, Joux-la-Ville, vue eloignee.**
`panneau_luminance_sur_ciel` sortait a 0,430 pour une mediane de reference a
0,266 — les tables trop claires, avec deux teintes franches separees par une
diagonale nette. J'ai balaye rugosite, speculaire et couleur de base :

    actuel            spec 0,06  base [84,74,44]  ->  0,432
    sans speculaire   spec 0,00  base [84,74,44]  ->  0,420
    rugueux 0,95      spec 0,00  base [84,74,44]  ->  0,420
    base -29 %        spec 0,00  base [60,54,34]  ->  0,399

Supprimer **entierement** le speculaire : 3 %. C'etait le signal, et je ne l'ai
pas lu tout de suite. La vraie cause etait geometrique — 21 des 60 tables
avaient leur normale vers le bas et montraient leur dos BLANC (206/206/201),
soit 16,6 % des pixels du rendu. Mon balayage ne touchait jamais `module_dos`.

**Comment appliquer.** Pour savoir ce qui est rendu, peindre chaque materiau
suspect d'une couleur repere — modules en magenta, dos en cyan — et rendre a
32 echantillons. Le comptage par couleur donne la reponse en une minute, la ou
le balayage en a coute une heure. C'est la variante rendu du principe general :
predire quelque chose qu'on n'a PAS utilise pour ajuster, puis le verifier.
Voir [photomontage-calage-sur-eoliennes](photomontage-calage-sur-eoliennes.md), ou la validation visuelle etait
circulaire pour la meme raison.
