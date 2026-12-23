---
name: photomontage-la-voie-sous-la-camera
description: "Caler une vue Street View sur une capture calibree du meme panorama, et les deux pieges de la voie sous la camera (azimut lu dans l'herbe, cran de zoom sur une bande rognee)"
type: feedback
---

Un calage a 5 points sur l'ouvrage ne tranche pas la focale : les points sont
tous a 160-320 m, et a cette distance focale et recul s'echangent sans que
l'ecart bouge. A Saint-Hilaire, 3,2 px avec une focale fausse de 6 %, et le
projet passait sur la route.

**Why:** la bonne contrainte ne vient pas d'un repere de plus — elle vient
d'une AUTRE VUE DU MEME PANORAMA, prise avec un cap connu. Deux vues
rectilignes d'un meme panorama partagent leur centre : on passe de l'une a
l'autre par une simple rotation, sans parallaxe. Ajuster cette rotation donne
cap, tangage ET focale d'un coup, sur toute l'image au lieu de cinq points.

**How to apply:**
- ouvrir Street View dans le navigateur integre a `@lat,lon,3a,90y,<cap>h,92t`
  avec `data=!3m6!1e1!3m4!1e1!3m2!1e0!2e0` — sans id de panorama, sinon la vue
  sort noire. Le visualiseur HONORE le cap demande et le reecrit en `yaw=` ;
- ⚠️ **dans une URL Street View, `y` est le champ VERTICAL**, pas l'horizontal :
  a 90y sur une toile de 600 px, f = 300 px. Verifie a 1,7 % pres sur le point
  de fuite de la voie ;
- recaler ensuite la bande sur cette capture par maximum de correlation sur
  (f, cap, tangage) — ncc 0,9887 sur 197 050 px, et le point de fuite de la
  voie retombe a 3,6 px. ⚠️ sortir le redimensionnement de la boucle : dedans,
  5 355 essais ne rendaient rien en deux minutes.

**Les deux pieges, payes dans la meme seance :**
- ⚠️ **l'azimut de la voie se lit sur le BITUME, pas sur un score de clarte.**
  Un balayage circulaire « clair et peu vert » a pris les RANGS DE PEPINIERE a
  nu pour de l'enrobe et sorti 208,67 deg au lieu de 213,4 : 5,7 deg d'erreur,
  et une conclusion fausse livree au chef de projet, qui l'a corrigee d'un
  trait sur l'ortho. Le signe etait pourtant dans la mesure — les deux lobes,
  devant et derriere, faisaient 168 deg d'ecart au lieu de 180. **Une voie
  droite sous la camera ne fait pas cela ; ce controle-la etait gratuit.**
  Verifier en echantillonnant la VERDEUR le long du rayon : l'enrobe tient
  sous 10 sur toute sa longueur, l'herbe monte a 25 ;
- ⚠️ **« la focale doit tomber sur un cran de zoom » ne vaut que pour une
  capture ENTIERE.** Sur une bande rognee, le cran porte sur la hauteur de la
  TOILE, pas sur le fichier : 808 px pour un champ de 99,6 deg ne contredit
  rien. Voir [photomontage-focale-streetview-cran-de-zoom](photomontage-focale-streetview-cran-de-zoom.md), a lire avec
  cette reserve.

Si l'on n'a qu'une seule vue, la voie sous la camera donne quand meme une
equation — `f = (u_fuite - W/2) / tan(az_voie - cap)` — avec son controle
gratuit : l'ecartement des deux bords vaut w/h, donc `ecartement x
hauteur_oeil` = la largeur de la voie, 3,6 m ici sur deux images
independantes. Mais il y faut le cap, et un second repere ne suffit pas s'il
est proche en azimut : le poteau electrique, a 4,3 deg de la voie, laissait la
focale flotter entre 330 et 713 px. Bras de levier court, voir
[photomontage-calage-sur-eoliennes](photomontage-calage-sur-eoliennes.md) et [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md).
