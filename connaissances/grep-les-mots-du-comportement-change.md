---
name: grep-les-mots-du-comportement-change
description: "Quand un comportement change, grep les mots qui le décrivaient — en dernier, en cherchant le jumeau de chaque clause, et en portant la liste des termes au rapport"
type: project
---

Quand tu changes un comportement, **grep les mots qui le décrivent** sur tout le
dépôt — code, tests, README, briefs — et **porte la liste des termes cherchés
dans ton rapport**. La liste rend le balayage vérifiable ; sans elle, « j'ai
vérifié » est une affirmation.

C'est le remède **mécanique** à une famille de défauts que l'attention ne
rattrape pas : la prose qui décrivait l'ancien comportement reste vraie-à-l'œil
et devient fausse-en-fait, souvent dans un fichier que le diff ne touche pas.

**Trois clauses, chacune payée par une mesure :**

**Rejoue-le en dernier, pas seulement avant d'écrire.** Un grep qui précède la
rédaction ne couvre pas la rédaction. Mesuré : deux phrases fausses contenaient
les **propres termes du ratissage** de celui qui les avait écrites, après lui.

**Cherche le jumeau de chaque clause que tu corriges.** La même phrase vit
souvent en double — une fois dans le code, une fois dans le commentaire ou le
docstring du test qui la garde. Une troisième dormait dans le docstring qu'un hit
du ratissage **désignait déjà** : le hit était là, le jumeau n'a pas été comparé.

**La forme la plus tenace est celle qui naît dans le commit de son propre
remède.** Elle s'est reproduite round après round sur un même lot — y compris
dans la phrase qui énonçait cette règle et affirmait qu'aucune n'y survivrait.
Deux ont survécu.

**Why:** on ne voit pas ces phrases, même en les cherchant à la main, parce
qu'elles sont à la bonne place et dans le bon ton — ce sont les mots qui ont
changé de valeur de vérité, pas le texte. Interdire la **forme** (décomptes,
absences qu'aucun garde ne tient, historique, annonces de mesure plus larges que
l'assertion) vaut mieux que demander de corriger les occurrences.

**How to apply:** liste les termes, grep, rapporte la liste, **puis regrep après
avoir écrit**. Deux gardes transforment une phrase en test : `assert not
hasattr(...)` pour une absence affirmée, et — éprouvé, meilleur — un garde **AST**
qui cherche l'appel ou le motif que la phrase nie, et qui passe au rouge le jour
où la phrase devient fausse, avec un message disant quoi reprendre. Relis aussi
systématiquement ce qu'un round a **retiré** : le pire défaut d'un lot entier
était une ligne **supprimée**, pas une ligne ajoutée. Corollaire sur les briefs :
[un-decompte-est-une-consigne-de-recherche](un-decompte-est-une-consigne-de-recherche.md).
