---
name: un-decompte-est-une-consigne-de-recherche
description: "Un décompte dans un brief borne le balayage du sous-agent au lieu de le guider ; et on ne corrige pas un décompte faux par un autre décompte"
type: project
---

Un décompte écrit dans un brief n'est pas un ornement de prose : c'est une
**consigne de recherche**. Mon brief disait « **une seule** ligne de
documentation vieillit » en nommant laquelle. L'implémenteur a traité celle-là et
n'a pas cherché au-delà — c'est le comportement **juste** face à un décompte. Une
seconde vieillissait, cinq affirmations devenues fausses dans la fonction même
que la tâche suivante devait modifier. Le décompte a **borné** le balayage.

Et deux clauses de la phrase fautive étaient fausses pour deux raisons
distinctes, qu'il faut savoir distinguer : « les **dix-sept** couches » était un
décompte que personne n'avait jamais mesuré, tandis que « portent **toutes** les
mêmes cinq champs » était une **généralisation qu'un seul contre-exemple abat**
(la couche d'azimut porte d'autres champs). La seconde se réfute en une mesure ;
la première ne se réfute pas, elle se constate non tenue.

Second cas, le 13/11/2026, et dans MON brief : la carte « clôture fermée par
drapeau » nommait trois lecteurs (montage, pivots, cap). Le grep sur
`lignes["cloture"]` et `range(len(pts) - 1)` en a trouvé six vivants, dont les
**ouvertures autour des locaux** : corriger les trois nommés aurait fait passer
le grillage devant la façade du local de Joux. Une liste nommée borne autant
qu'un nombre.

**Why:** un décompte se périme au commit suivant, aucun test ne le tient, et
dans un brief il a en plus un coût **opérationnel** — il dit à qui lit « arrête
de chercher après n ». Il a coûté un défaut, pas une imprécision. Ce lot en a
produit vingt-deux du même genre, sous quatre formes : décomptes, absences
qu'aucun garde ne tient, historique, et annonces de mesure plus larges que
l'assertion.

**How to apply:** dans un brief, ne borne jamais un balayage par un nombre —
donne le **critère** et demande le grep. Et **ne corrige jamais un décompte faux
par un autre décompte** : mets la propriété que l'assertion tient vraiment, ou
rien. Si tu dois citer un nombre mesuré par un tiers, attribue-le et dis sur
quoi il a été relevé, au lieu de le blanchir en mesure propre. Le remède
mécanique est [grep-les-mots-du-comportement-change](grep-les-mots-du-comportement-change.md) ; la famille du défaut
est la même que [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md).
