---
name: harnais-de-mutation-dans-l-arbre
description: "Un harnais de mutation qui écrit dans l'arbre de travail rend git diff menteur tant qu'il tourne — et un mutant peut se faire prendre pour du code livré"
type: project
---

Un harnais de mutation écrit ses mutants **dans l'arbre de travail**. Tant qu'il
tourne, `git diff` montre le mutant courant **comme s'il était du code écrit à la
main** — et il n'y a rien dans le diff qui dise lequel.

Mesuré le 01/11/2026 : un implémenteur a lancé son harnais en arrière-plan, relu
`git diff`, et y a vu `pose.get("fondation", lu["fondation"])` — sa mutation M1 —
en croyant lire son propre code. Il ne l'a vu que parce que la ligne contredisait
ce qu'il venait d'écrire. Ses mots : « à une relecture près, j'aurais rapporté un
mutant comme livré ». Le même jour, mon propre harnais tournait en fond sur un
fichier où j'avais des changements non commités.

**Why:** la fenêtre est invisible. Un harnais en arrière-plan ne signale pas
qu'il est en cours, le fichier a l'air normal, et le seul outil qu'on consulte
d'instinct pour vérifier un changement — le diff — est précisément celui que le
harnais fausse. Le pire cas n'est pas un test rouge, c'est un **commit de
mutant** ou un rapport qui décrit un mutant comme le remède.

**How to apply:** pendant qu'un harnais tourne en place, **ne lis pas l'arbre et
ne commite pas** — `git diff` n'est pas un juge tant qu'il tourne. Trois gardes
qui coûtent peu : relever le **md5 avant**, restaurer dans un `finally`, et
**vérifier le md5 au retour** en l'imprimant. Puis rejouer la passe complète
**après** toutes les écritures, et ne rapporter que celle-là. Préférer, quand
c'est possible, un harnais qui travaille sur une copie jetable du dépôt plutôt
qu'en place — une relectrice de ce lot l'a fait, et le worktree est resté intact.

## Et une mutation qui ne mute rien rapporte « SURVIT » sans rien mesurer

Deuxième façon dont un harnais ment, mesurée le même jour sur le mien. J'avais
écrit la mutation `return "bi_pieu", (…)` → `return "bi_pieu", None or (…)`
pour forcer un `None`. Mais `None or X` **vaut X** : la mutation ne changeait
rien. Deux de mes huit mutations étaient vides, et toutes deux ont rapporté
« SURVIT ».

**Why:** le verdict est crédible et faux dans les deux sens. « SURVIT » fait
ajouter des tests pour des gardes déjà tenus — du travail inutile, et de la
prose fausse qui déclare un trou inexistant. Et une mutation vide qui rapporte
« TUÉE » est bien pire : elle **valide une protection qui n'existe pas**, puisque
le test tombe pour une autre raison. Le motif piège est tout opérateur dont la
sémantique court-circuite : `or`, `and`, un `if` dont la condition reste vraie,
un défaut de `dict.get` qui n'est jamais atteint.

**How to apply:** le harnais doit **prouver qu'il mute**. Deux lignes : vérifier
que l'ancre est unique (`compte == 1`), puis que le texte muté **diffère** de
l'original, et refuser la mutation autrement en l'annonçant. Et préférer une
mutation qui **supprime ou remplace un bloc entier** à une qui insère un
opérateur — la première ne peut pas être vide.

Le troisième effet, et le plus utile : une mutation qui survit pour une vraie
raison désigne souvent du **code inatteignable**. La mienne a montré qu'une
branche de mon propre code n'était jamais prise, et que la phrase qui la
décrivait était fausse.

Corollaire du même jour, sur un chemin : dans un scratchpad de session, un script
dont le chemin atteint **260 caractères** est vu par `ls` et introuvable pour
`python` (MAX_PATH). Nommer court. Voir [grep-les-mots-du-comportement-change](grep-les-mots-du-comportement-change.md).
