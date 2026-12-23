---
name: photomontage-compensations-calibrees-sans-soleil
description: "trois réglages du dépôt (chroma, clarté, reflet de bâche) sont calibrés sous ciel diffus et débordent dès qu'une scène déclare un soleil"
type: project
---

Les deux compensations de peinture du dépôt (`materiaux_proc.CHROMA_PEINTURE`
= 1,85 et `CLARTE_PEINTURE` = 1,47) sont calibrées sur Saint-Cyr, **qui ne
déclare pas de soleil**. Appliquées à une scène qui en déclare un, elles se
comptent en trop : à Saint-Hilaire SV_Sud (soleil à 52,6°, 23/10/2026) la
citerne RAL 6011 sortait à L = 165 pour 118 au nuancier et 0,426 de saturation
pour 0,300 — 1,40 et 1,42 fois trop, soit exactement les deux facteurs.

**Mais le soleil n'annule que la clarté.** Balayage par rendus isolés
(`seulement: ["pvc"]`, 48 échantillons) à clarté 1,00 : chroma 1,00 → 0,209 de
saturation ; 1,40 → 0,272 ; **1,60 → 0,307** ; 1,80 → 0,338, la luminance
restant à 120 ± 1. Le ciel bleu lave encore la teinte même sous un soleil
franc. C'est l'ÉCLAIREMENT qui n'a plus besoin d'être relevé.

**Why:** les deux constantes portent le même nom de « compensation » et
viennent du même relevé, ce qui invite à les bouger ensemble. Elles ne
compensent pas la même chose.

**How to apply:** ne jamais toucher aux constantes globales — elles tiennent
les montages livrés. Écrire le réglage dans la pose : `materiaux:
{"chroma_peinture": 1.60, "clarte_peinture": 1.00}`. La clarté n'était pas
ouverte au réglage par pose, elle l'est depuis le 23/10/2026
(`blender_rendu.materiaux`). Cible de luminance : la photo expose l'herbe
(réflectance ~13 %) à L ≈ 101, donc le linéaire d'affichage y vaut la
réflectance, et une surface horizontale doit rendre sa propre valeur de
nuancier. Vérifier d'abord que le balayage déplace la mesure
([photomontage-reglage-qui-ne-bouge-pas](photomontage-reglage-qui-ne-bouge-pas.md)).

**TROISIÈME CAS, LE 25/10/2026 : le reflet de la bâche de citerne.** Le repli
de pied de `bache_pvc` portait une bande spéculaire claire et continue — « la
citerne semble comme semi-enterrée », chef de projet. Sa docstring décrivait
déjà le défaut et son correctif (0,42/0,52 → 0,58-0,83 de rugosité et 0,33 de
specular), **mesuré sur Saint-Cyr, qui ne déclare pas de soleil**. Sous un
soleil à 52,6° le trait revient : p99 = 185 pour 121 de médiane, les pixels les
plus clairs à 0,86 de hauteur dans la silhouette — vers le BAS. Balayage
specular/rugosité-de-pied : 0,33/212 → p99 185 ; 0,12/232 → 148 ;
**0,04/248 → 123** et les clairs remontent à 0,66 ; 0,00/255 → 117 et 0,52.

⚠️ **ET LE PREMIER SUSPECT ÉTAIT LE MAUVAIS.** J'ai d'abord soupçonné le bump
du fronçage de pied. Balayage 1,00 / 0,45 / 0,20 / 0,00 : les clairs restent à
0,82-0,86 et L_haut = L_bas = 120 à chaque fois. Un réglage qui ne déplace pas
la mesure n'est pas la cause — [photomontage-reglage-qui-ne-bouge-pas](photomontage-reglage-qui-ne-bouge-pas.md).

**La règle générale** : avant de régler un matériau, demander si son calage a
été fait avec ou sans soleil. Le dépôt en porte au moins trois faits sans.

Même famille que [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md) et
[metallique-sous-ciel-diffus](metallique-sous-ciel-diffus.md) : un réglage calibré dans une condition
d'éclairage, reporté dans une autre.
