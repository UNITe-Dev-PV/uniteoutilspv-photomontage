---
name: photomontage-resoudre-une-base-par-deux-rendus
description: "Une couleur de materiau se RESOUT par deux rendus et un ajustement lineaire, jamais par tatonnement — et on mesure l'objet, pas la bande ou il se trouve"
type: feedback
---

A Saint-Hilaire, trois essais successifs pour rendre le dos des modules bleu
ont deplace la mesure de trois points quand j'en attendais quinze. Deux
erreurs, et toutes deux coutent des rendus entiers.

**1. Je mesurais LA BANDE, pas LA NAPPE.** « Rendu opaque entre v 1100 et
1220 » contenait aussi le sol du site, la haie creee, la piste, la cloture et
le poste. La moyenne sortait a (37,6 ; 44,3 ; 36,1) et je la lisais comme la
couleur des modules. En projetant les quadrilateres de tables du contrat et
en erodant de 2 px, la vraie mesure etait **(13,1 ; 18,3 ; 24,5)** — deja
bleue. Je reglais contre un chiffre qui ne decrivait pas l'objet.

**2. Je tatonnais sur une reponse que deux rendus donnent exactement.**
```
rendu = pente x base + additif      (EN LINEAIRE, pas en sRGB)
R 0,0290 + 0,00220   V 0,0453 + 0,00293   B 0,0191 + 0,00164
```
L'additif pese **54 / 47 / 17 %** du rendu : c'est lui qui rendait la base
presque sans effet. Deux rendus a bases tres ecartees — (72,76,171) et
(20,20,20) — le donnent, et la base cible se resout en une ligne. Predit
(21,0 ; 23,2 ; 33,1), obtenu **(21,2 ; 23,2 ; 32,9)**.

**Why:** la reflectance diffuse est lineaire en ALBEDO, pas en sRGB ; ajuster
sur les valeurs d'affichage donne une pente fausse d'un facteur deux dans les
tons sombres. Et un terme additif — ciel reflechi, lumiere d'air, speculaire
— ne se devine pas : il se mesure.

**How to apply:**
- avant de regler, **projeter la geometrie de l'objet** et mesurer lui seul ;
- deux rendus, bases tres ecartees, resolution en lineaire, puis UN rendu de
  verification. Trois rendus au total, contre cinq a l'aveugle ;
- si le solveur demande une base > 255, la cible est **hors d'atteinte** : le
  dire au lieu d'ecreter.

Meme famille que [un-reglage-qui-ne-bouge-pas-la-mesure](un-reglage-qui-ne-bouge-pas-la-mesure.md) et
[regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md).
