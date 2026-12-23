---
name: metallique-sous-ciel-diffus
description: "Un materiau metallique sous ciel diffus rend NOIR en incidence rasante — defaut paye trois fois, chercher tous les Metallic avant de rendre"
type: feedback
---

Dans `blender_rendu.materiaux`, **tout materiau a fort `Metallic` rend NOIR** quand
la scene n'a pas de soleil et qu'on le voit en incidence rasante : un miroir ne
renvoie que ce qu'il reflechit, et a l'horizon il n'y a rien.

Le defaut a ete paye **trois fois**, a chaque fois decouvert par le chef de projet
a l'oeil :

| materiau | metallique | symptome signale |
|---|---|---|
| `ferrure` (citerne) | 0,70 | « le col de cygne et la trappe rendaient presque noirs » |
| `acier` (structure des tables) | 0,70 | « a quoi correspond cette bande noire au sol ? » |
| `grillage` (cloture) | 0,65 | « ces marques noires au niveau du haut de la cloture » |

**Why:** chaque correction a ete faite localement, sur le seul materiau signale,
sans jamais balayer les autres. Les trois sont dans le meme dictionnaire, a
quinze lignes d'ecart.

**How to apply:** avant le premier rendu d'un projet, lister tous les `Metallic`
du dictionnaire et verifier que chacun decrit une surface reellement polie. Un
acier GALVANISE porte une couche d'oxyde mate : il diffuse, metallique 0,25.
Reserver 0,6 et plus a l'inox brosse ou a l'aluminium neuf.

Deux voisins du meme genre, vus sur Auzainvilliers n°6 le 06/10/2026 :
- la **maille** du grillage etait carree 200x200, alors qu'un panneau rigide de
  parc a ses fils horizontaux tous les 50 mm. A 6 % de pixels couverts la
  cloture disparait de face et fait un mur de biais ; a 200x50 / fil 4,5 mm elle
  en couvre 11 % et se lit comme un voile ;
- a 82 degres d'incidence **on voit le DOS des modules, pas leur verre** :
  changer `module_base` n'a deplace que 232 px sur l'image entiere. Voir
  [photomontage-captures-streetview](photomontage-captures-streetview.md) et [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md).
