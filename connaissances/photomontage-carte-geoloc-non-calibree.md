---
name: photomontage-carte-geoloc-non-calibree
description: "Une carte photos-geoloc peut arriver sans AUCUN point replace ni cap calibre : verifier lat_manuel/cap_manuel avant de lui faire confiance"
type: feedback
---

`preparer_calage.point_du_rapport` lit une carte `photos-geoloc` **parce que le
chef de projet y a replace le point et calibre le cone** : c'est tout son
interet face a l'EXIF brut. Mais rien ne garantit que ce travail a ete fait.

A Bray-Saint-Aignan (45), le 07/10/2026 : **0 point sur 32** porte un
`lat_manuel` ou un `cap_manuel`. La carte ne valait donc exactement que son
EXIF — y compris un point a **6 594 m de `precision_m`**, la ou le seuil de la
carte elle-meme est a 20 m.

**Why:** `point_du_rapport` rend la position sans dire d'ou elle vient, et
`source_position` etait `None` sur les 32 points. Faire confiance a la carte
« parce que c'est la carte » revient alors a caler sur un cap compas — faux de
28 a 47 degres, voir [photomontage-proto-sarnois-constats](photomontage-proto-sarnois-constats.md).

**How to apply:** a l'arrivee d'un projet, compter les points dont
`lat_manuel`/`cap_manuel` ne sont pas `None`, et lire `precision_m` vue par
vue. S'ils sont tous nuls, le dire au chef de projet : la carte n'ajoute rien a
l'EXIF, et un point a plus de quelques dizaines de metres de precision est a
rejouer au calage avec est/nord libres. Voir
[photomontage-focale-position-degenerees](photomontage-focale-position-degenerees.md) pour ce que la position coute.

Bonne surprise du meme dossier, et elle n'est pas la regle : les photos etaient
celles **sorties du telephone** — 4032x3024, EXIF complet, iPhone XS. Une seule
sortait du lot a **48 mm equivalents** (zoom numerique 1,85x) quand les six
autres etaient a 26 : le champ passe de 67 a 40 degres, et la prendre pour une
26 mm aurait fausse tout le calage.
