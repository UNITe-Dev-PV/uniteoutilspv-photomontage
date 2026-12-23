---
name: photomontage-defricher-une-masse-pas-une-frange
description: "prolonger_ciel est fait pour une frange de 80 px, pas pour un bois de 450 ; defricher_pixel tient, mais laisse un pâté là où le fond de ciel n'a aucun appui"
type: feedback
---

`defrichement.prolonger_ciel` **extrapole une droite par colonne** depuis un
appui de 150 px. Sur une frange de 80 px (Saint-Cyr PM3) c'est juste ; sur les
**450 px** d'un bois (La Bruère, Image 1) la droite part dans le mur — bandes
blanches, noires et jaunes en travers du cadre. `defricher_au_ciel`, lui, donne
un ciel lisse mais son degré 2 en v **dérive en verdâtre** quand on extrapole
loin sous le support.

**Why:** les trois fonctions du module ne sont pas interchangeables, et seul le
docstring de `defricher_pixel` dit laquelle est la bonne — « la bonne
formulation, trouvée après deux mauvaises ». Elle ne remplace que les pixels
qui ne sont pas du ciel, par un fond multi-échelle ajusté sur le ciel réel.

**How to apply:** sur une masse, prendre `defricher_pixel`, puis une **seconde
passe** : là où un houppier dense fait 300 px, `_fond_ciel` n'a aucun pixel de
ciel dans le voisinage, le fond y reste à la couleur de l'arbre, l'écart au
fond est nul et rien n'est effacé — un pâté sombre subsiste. On le rattrape sur
un modèle (degré 1 en x, 2 en v) **ajusté sur le ciel déjà reconstruit par la
première passe** : il est alors tenu en haut par le ciel réel et en bas par le
ciel réécrit, et ne dérive plus. Mesure à La Bruère : 5,9 % de l'image reprise.

Deux séparations à ne PAS tenter pour épargner un surplomb hors emprise : la
composante connexe sur toute l'image (le houppier touche la broussaille qui
touche l'herbe — 71 % protégé, le piège que `defricher_pixel` documente déjà),
et la silhouette colonne par colonne (elle plonge dans les trouées de feuillage
et laisse des rideaux pendants). Voir [photomontage-la-bruere-site-boise](photomontage-la-bruere-site-boise.md).
