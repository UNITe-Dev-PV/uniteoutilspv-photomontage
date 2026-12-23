---
name: photomontage-brume-srgb-lineaire
description: "Brume : le rendu mele en LINEAIRE (verifie dans Cycles a 0,1 niveau), donc portee_m est lineaire et se mesure avec brume.py ; une portee mesuree en sRGB ne se convertit pas (x1,2 a x3). Auzainvilliers 12 : 130 m mesures, 300 m vrais"
type: project
---

`_brumer_materiau` (blender_rendu) mele la couleur d'air au materiau par un Mix
Shader, donc en lumiere LINEAIRE — verifie le 25/11/2026 par cinq rendus Cycles
reels : pixel a 0,1 niveau du modele lineaire, le modele « octets » a 55 niveaux.
`brume.portee_m` est donc une portee lineaire ; `visibilite_km` l'est par
definition (Koschmieder porte sur la luminance).

L'erreur a ete faite DEUX fois : Saint-Cyr (1 742 m sur les octets, 3 712 m en
lineaire, corrige le 01/10/2026 par visibilite_km 18) puis Auzainvilliers vue 12
le 12/11 (130 m au lieu de 300 : portail et local RAL 6005 a (115,123,124) a
27,5 m quand la voiture voisine est a (73,76,80)). La recidive venait de ce que
la docstring de `_brumer_materiau` et le test Beer-Lambert enseignaient encore
le calcul sur les octets apres la correction du README.

Correctif de fond (25/11/2026, branche claude/vigorous-gates-e4ff8f, non commite
a cette date) : module `brume.py` (`mesurer_portee`, `portee_minimale`,
`rendu_srgb`, CLI `python brume.py --ciel C --proche L@d --loin L@d` ou
`--sombre L@d`), docstrings et tests corriges. Rendu inchange.

**Why:** pas de facteur de conversion octets -> lineaire : il va de 1,2 a 3 selon
la clarte de l'objet de reference et la part d'air atteinte ; une conversion a
l'export serait fausse. En brouillard sur des objets a 10-50 m l'ecart est
criant (le CDP l'a vu comme une incoherence de teintes).
**How to apply:** mesurer la portee avec `brume.py` sur des valeurs pipette, et
la borner par un objet SOMBRE a distance connue (voiture, poteau) avec
`--sombre` ; ne pas reprendre les montages livres sans demande. Les poses en
visibilite_km les plus sensibles a leur provenance : Montholon (15 km, projet a
350-435 m) et les lointains de Saint-Cyr et Joux.
Voir [photomontage-auzainvilliers-complements-rd18](photomontage-auzainvilliers-complements-rd18.md), [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md),
[grep-les-mots-du-comportement-change](grep-les-mots-du-comportement-change.md).
