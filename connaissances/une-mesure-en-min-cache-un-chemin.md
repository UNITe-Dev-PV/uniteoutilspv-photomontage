---
name: une-mesure-en-min-cache-un-chemin
description: "quand l'observable est le min (ou max, ou OU) de deux calculs, un test sur l'observable passe avec un seul des deux repare — asserter chaque chemin, et jouer un mutant par chemin"
type: feedback
---

Le 13/11/2026, le test du garde de prise de vue sur le côté de fermeture
assertait `distance_premier_ouvrage_visible_m`. Rouge avant le correctif, vert
après — et pourtant les deux mutants qui remettaient UN seul des deux chemins
aux sommets bruts (`points_projet`, puis `_segments` du profil) SURVIVAIENT.
`evaluer` prend `min(points, profil)` : l'un suffit à donner 25 m, et l'oubli
de l'autre passe.

**Why:** le rouge initial prouve seulement que le test voit la panne des DEUX
chemins à la fois ; il ne dit rien d'un chemin oublié seul, qui est
exactement le défaut qu'un correctif partiel laisse.

**How to apply:** dès que l'observable agrège deux calculs (min, max, OU, la
première source qui répond), asserter aussi chaque calcul par sa fonction
publique, et jouer un mutant par chemin. Voir [harnais-de-mutation-dans-l-arbre](harnais-de-mutation-dans-l-arbre.md).
