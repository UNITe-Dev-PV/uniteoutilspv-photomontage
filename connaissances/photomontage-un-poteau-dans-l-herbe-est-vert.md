---
name: photomontage-un-poteau-dans-l-herbe-est-vert
description: "effacer l'existant à démolir dans l'emprise — la teinte ne trie pas (93,7 % des poteaux passent pour de l'herbe), la forme oui ; et un faux positif n'y coûte presque rien"
type: project
---

`montage.peindre_sol` recouvre l'emprise clôturée d'herbe rase, mais il peint
le SOL et passe par `_teinte_sol`, qui **garde la texture de la photo**. Un
poteau de clôture, une serre ou un rang de pépinière y sont donc repeints en
herbe DE LEUR PROPRE LUMINANCE : ils survivent en taches sombres à leur forme.
Relevé le 23/10/2026 sur Saint-Hilaire SV_Sud — poteaux, jambe de force et
cadre de portail lisibles sur toute la moitié droite, **à travers** l'herbe
peinte. On efface donc AVANT de peindre.

**La teinte ne trie rien : 93,7 %** des pixels de la zone où survivait la
clôture passaient le test « c'est de l'herbe ». Un poteau à quarante mètres
dans une prairie n'est pas gris, il est vert sombre — il prend le rebond de
l'herbe. Pire, construire le fond local sur ce support l'y incluait : le fond
s'assombrissait à l'endroit du poteau et l'écart tombait sous le seuil.

**C'est la forme qui trie** (le tri de `masque_avant_plan.traits_verticaux`) :
médiane le long des lignes, puis ouverture par un élément allongé dans le sens
de l'objet, et idem en colonnes. Séparation mesurée à seuil 14 : prairie nue
4,3 % de pixels retenus, bande de clôture 24,6 %.

**Why:** un faux positif ne coûte presque rien ici — on remplace par l'herbe
des voisins, qui est déjà ce que le pixel est. C'est l'inverse d'un masque de
premier plan, où un faux positif efface un arbre
([photomontage-masque-trois-regles](photomontage-masque-trois-regles.md)). D'où un seuil choisi généreux.

**How to apply:** `defrichement.effacer_sur_herbe(photo, emprise)` avant
`peindre_sol`. Borner l'emprise en distance (150 m à SV_Sud) : au-delà, un
pixel porte des dizaines de mètres et la bande sous l'horizon mêle l'emprise au
lointain qui la borde. Le tri par la forme sert deux fois — retirer les traits
du support, puis les désigner.

Même famille que [photomontage-defricher-une-masse-pas-une-frange](photomontage-defricher-une-masse-pas-une-frange.md) : effacer
n'est honnête que si le fond est déjà dans la photo.
