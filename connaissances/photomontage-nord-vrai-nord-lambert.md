---
name: photomontage-nord-vrai-nord-lambert
description: "un cap Street View ou un azimut solaire est rapporté au nord VRAI, la caméra au nord Lambert 93 — 0,75° d'écart en région Centre, et le dépôt ne convertit nulle part"
type: project
---

Deux sources de cap du dépôt sont **géographiques** : le `<n>h` d'une URL Street
View, et l'azimut solaire de `pvlib` (`preparer_vue.position_soleil`). La
caméra (`camera.Camera`) travaille en **Lambert 93**, dont le nord de grille
s'en écarte de la **convergence des méridiens**. Constaté le 08/11/2026 :
**aucun fichier du dépôt ne la corrige** (`grep convergence` ne trouve que le
drapeau de succès du solveur).

Valeur et signe, vérifiés numériquement (un point 1 km au nord vrai, projeté en
L93) et non lus dans une convention :

    azimut de grille = azimut vrai + |γ|      (à l'ouest du méridien 3°E)
    Saint-Cyr-en-Val (1,97°E) : γ = -0,749°   Saint-Hilaire (1,98°E) : -0,742°

`pyproj.Proj("EPSG:2154").get_factors(lon, lat).meridian_convergence` la donne.
Elle croît avec l'écart au méridien 3°E : à Rai (vue C, 0,57°E) elle vaut
**-1,763°**, mesuré.

**Why:** 0,75° paraît négligeable et ne l'est pas. Sur SV_Sud de Saint-Hilaire
(f = 784 px), le cap 58,5° de l'URL a été posé tel quel : **10 px de décalage
sur 800**, 1,3 m à 100 m, projet décalé vers la droite. Un calage par couples de
points sur l'ortho, lui, est déjà en grille et n'est pas touché — seules les
poses tirées DIRECTEMENT d'un cap vrai le sont.

**How to apply:** convertir tout cap vrai avant de le donner à la caméra ou à
`preparer_calage --azimut`. Le soleil d'une scène (`scene.soleil.azimut`) est
dans le même cas, mais 0,75° d'éclairage ne se voit pas. À faire au niveau du
dépôt : une fonction de conversion unique, appelée là où un cap vrai entre.
Voir [photomontage-captures-streetview](photomontage-captures-streetview.md) et
[photomontage-soleil-streetview-boule](photomontage-soleil-streetview-boule.md).
