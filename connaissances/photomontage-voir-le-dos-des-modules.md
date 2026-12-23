---
name: photomontage-voir-le-dos-des-modules
description: "Avant de choisir un point de vue, calculer l'angle entre la visee et la normale des modules — au-dela de 90 deg on montre le DOS, et un array sureleve sur terrain montant se rend en plan sombre uniforme"
type: feedback
---

A Saint-Hilaire, le montage sortait en « bache verte » au lieu de centrale.
Ce n'etait ni la focale, ni `sol_rgb`, ni le soleil : c'etait la geometrie du
point de vue, et elle se calcule AVANT de depenser un rendu.

```
rangee  distance  bas des tables / oeil  angle visee/normale
     1     163 m          +4,2 m               101,9 deg
     5     274 m          +8,1 m               101,5 deg
```

**Why:** la camera est au NORD d'un champ oriente plein sud, incline a 10 deg,
sur un terrain qui monte de 30 m. L'angle visee/normale depasse 90 deg sur
toutes les rangees : on ne voit pas le verre, on voit le DOS. Et comme le bas
des tables est 4 a 8 m au-dessus de l'oeil, on le voit par DESSOUS. Un
dessous de module est a l'ombre, eclaire par le rebond vert de la prairie :
il rend sombre, verdatre et uniforme — exactement ce que le rendu montrait.
Le diagnostic s'est fait en coupant le sol du site : le plan vert est reste,
donc c'etait bien l'array.

**How to apply, au moment de choisir la vue :**
- normale des modules = azimut des rangees + inclinaison ; visee = du point de
  vue vers le centre de chaque rangee, a mi-hauteur des tables. `acos` du
  produit scalaire. **Au-dela de 90 deg, prevenir le chef de projet avant de
  monter** : la vue montrera l'arriere de l'installation ;
- comparer aussi `point_bas_m` du contrat a la hauteur d'oeil. A Saint-Hilaire
  les tables vont de **2,50 a 5,90 m** (structure agrivoltaique, d'ou le
  grillage a mouton) : un point de vue au ras du sol regarde dessous ;
- et verifier la resolution d'un module : largeur_m x f / d. Ici 1,13 m a
  200 m sous f 808 donne 4,6 px — les cadres sont sous le pixel, donc le plan
  sort lisse meme bien rendu. Rien ne le rattrape en post-traitement.

Ce controle complete [photomontage-garde-vue-plongeante](photomontage-garde-vue-plongeante.md) et le garde-fou
`garde_prise_de_vue` : lui regarde ce qui MASQUE, celui-ci ce qu'on MONTRE.
