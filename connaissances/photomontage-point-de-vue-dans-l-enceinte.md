---
name: photomontage-point-de-vue-dans-l-enceinte
description: "Un point de vue declare au dossier peut se trouver DANS la cloture : le verifier avant tout calage, c'est une minute et cela evite des jours"
type: feedback
---

Avant de caler quoi que ce soit, confronter chaque prise de vue a l'enceinte :
`Polygon(cloture).contains(Point(E, N))`. Une minute de calcul.

**A Bray-Saint-Aignan (45), le 11/10/2026, trois des sept photos avaient ete
prises DANS l'enceinte** — dont celle que la notice DP11 designe elle-meme
comme le point de vue DP6/DP7, a 4,7 m a l'interieur. On ne photomonte pas un
parc depuis son milieu : a cette vue, le parc occupait 78 deg d'azimut pour un
champ de 67,3, la table la plus proche etait a 10 m, et dix tables sur
dix-sept sortaient du cadre.

**Why:** rien dans la chaine ne le signale. Le solveur de pose converge,
`conformite.verifier` ne regarde pas la camera, et le trace projete a l'air
« dense » au lieu d'avoir l'air faux. Le projet « resiste » sans qu'on sache a
quoi, et on cherche le defaut dans le calage alors qu'il est dans le choix du
cliche.

**How to apply:** a l'arrivee d'un dossier, sortir le tableau de toutes les
vues : dedans/dehors, distance au trace, et ETENDUE ANGULAIRE du parc comparee
au champ de l'objectif. A Bray cela donnait tout de suite les trois seules
vues exploitables — 60 a 66 deg de parc pour 67,3 de champ, et encore, l'une
des trois est a 48 mm equivalents donc 40 deg de champ seulement (voir
[photomontage-carte-geoloc-non-calibree](photomontage-carte-geoloc-non-calibree.md)).

⚠️ ET LA NOTICE NE PROTEGE PAS DE CA. Elle nomme ses points de vue par leurs
coordonnees GPS — mais a Bray ces coordonnees sont LA COPIE DE L'EXIF a 0,2 m
pres, et son « cap 335 » est le cap compas, faux de 28 a 47 deg sur ce genre
de dossier. La notice confirme la correspondance fichier <-> numero de vue,
rien de plus. Voir [photomontage-notice-dp-avant-le-rendu](photomontage-notice-dp-avant-le-rendu.md) pour ce qu'elle
apporte vraiment, et [photomontage-proto-sarnois-constats](photomontage-proto-sarnois-constats.md) pour le compas.
