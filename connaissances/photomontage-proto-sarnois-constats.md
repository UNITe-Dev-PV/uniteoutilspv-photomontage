---
name: photomontage-proto-sarnois-constats
description: "Constats du prototype photomontage PV Sarnois 10A (07/09/2026) : photo GPS Map Camera rognée en 9:16, azimut compas faux de 15°, calage final, projet vu comme un « mur » depuis le sol, attentes de rendu du responsable PHOM"
type: project
---

Prototype `proto_photomontage.py` → `photomontage.html` validé le 07/09/2026 sur IMG_6941
(Sarnois 10A). Fichiers d'entrée dans `exemples/sarnois-A/` (pas `proto/` comme dit le brief).
Compte-rendu complet dans `RESULTATS_validation.md`.

Constats non évidents, à réutiliser pour l'outil photomontage générique :

1. **GPS Map Camera rogne les photos iPhone en 9:16** (2268×4032 au lieu de 3024×4032).
   La règle « 24 mm = largeur image » du brief donne alors une focale trop courte de ~30 %.
   Calculer f_px sur le côté non rogné (hauteur) ou détecter le rognage via le ratio.
   Calage mesuré sur les éoliennes : f ≈ 33,5 mm dans la convention du brief (26 mm EXIF).
2. **L'azimut du cône GPS Map Camera était faux de ~15°** (321,6° → 336,5° après calage sur
   deux éoliennes OSM 7595939636/7595939637 à 1,5–1,9 km). Prévoir une plage azimut ≥ ±20°
   et des repères OpenStreetMap (éoliennes, châteaux d'eau) pour caler le yaw.
3. **Depuis le sol à 200–400 m, une centrale fixe tient dans ~70 px sur 4032** : les rangées
   se recouvrent presque totalement (bord bas 1,50 m = hauteur d'œil). Un rendu « tables seules »
   est illisible. Le responsable PHOM attend au minimum : structure (pieds), clôture avec poteaux, pistes et
   zones VRD au sol, tri en profondeur, plan en encart avec cône de vue, loupe vectorielle,
   photo en pleine résolution. Première version (tables + clôture à 24 % d'opacité, photo 1200 px)
   jugée « pas du tout satisfaisante ».

4. **Le brief disait d'ajouter +1,50 m aux Z DXF, c'était faux pour ce DXF** : PVcase exporte deja
   les coins bas a 1,500 m (+/- 0,006) au-dessus du TIN topo. Corrige le 14/09/2026 : le script mesure
   l'ecart coins bas / sol topo et n'ajoute que le complement. Toujours verifier ce residu sur un
   nouveau DXF au lieu d'appliquer une regle. Sarnois : 15 rangees au pas de 10,33 m, largeur table
   4,784 m. Piege de mesure : projeter TOUS les centroides sur UNE normale moyenne ; projeter chaque
   table sur sa propre normale donne un resultat absurde (j'ai publie 8,4 m a tort le 14/09).

5. **Repere camera du brief (X droite, Y haut, Z avant) = repere GAUCHER** (det R = -1).
   La projection le compense et OpenCV confirme, mais Blender / Three.js attendent un repere
   droitier : prevoir la symetrie Y avant tout branchement 3D.
6. **Mesurer un fut d'eolienne par le maximum de contraste attrape une pale** et donne une
   inclinaison fausse de plusieurs degres (+2,6 au lieu de 0,0). Cibler la bande SOMBRE, les
   pales etant claires, et exiger un residu < 1 px. Sur IMG_6941 le roulis est bien nul.
7. **Azimut et focale sont correles a 0,98 avec deux reperes distants de 5 deg** : ils ne sont
   pas separables. La regle EXIF naive (2457 px) est exclue par les mats, mais la focale exacte
   reste inconnue dans la bande 2900-3300 px. Trancher par une mire imprimee, pas par des reperes.

8. **LE BRIEF DESIGNAIT LA MAUVAISE VARIANTE.** Le brief disait « Sarnois 10A, photo IMG_6941 »
   et fournissait le DXF IND10a. La photo est en realite celle du site **IND10B** :
   - IND10A : cloture a 187 m, premieres tables a 216 m, centrale au nord.
   - IND10B : cloture a 4 m, premieres tables a 19 m, camera a l'angle est de l'emprise.
   Le responsable PHOM a identifie l'erreur le 17/09/2026 en disant qu'il se trouvait a l'angle SE de la
   centrale, a proximite immediate de la cloture, de la piste et des premiers panneaux, et que
   seule la parcelle de gauche recoit des panneaux. Le DXF 10B est dans `exemples/sarnois-B/`.
   Lecon : verifier que l'emprise du plan est coherente avec ce que montre la photo (distance a
   la cloture, parcelles concernees) AVANT de caler quoi que ce soit.
9. **Meme avec la bonne variante, la camera vise le long de la limite nord-est** (336,5 deg) et
   non vers l'interieur : seules 23 des 90 tables entrent dans le champ de 39,4 deg, a 52-205 m,
   sur le tiers gauche de l'image. Les 67 autres, dont les plus proches, sont hors cadre a gauche.
   Le point de cloture le plus proche (4 m) est a l'azimut 266 deg, soit 70 deg a gauche de l'axe.

10. **Focale EXIF exacte sur photo NON rognee**, tranche le 17/09/2026 grace a IMG_6942
    (5712x4284, format natif, 4 eoliennes reparties sur 1300 px, dans
    `generateur-dp/projets/PV-SARNOIS-IND10B/DP_8/`) : mesure 4130 px contre 4125 predits,
    soit +0,1 %. Donc : photo non rognee -> fixer la focale, resoudre seulement la pose.
    Photo rognee (IMG_6941) -> laisser la focale libre, l'ecart y reste de 5 %.
11. **Detecter un mat d'eolienne depend du contraste local** : sombre sur ciel clair dans
    IMG_6941, clair sur nuages sombres dans IMG_6942. Un detecteur « bande sombre » echoue sur
    la seconde. Verifier visuellement l'ajustement avant d'exploiter une mesure de mat.

Calage final IMG_6941 : az 336,5°, tangage −8,5°, roulis 0°, f 33,5 mm, h 1,60 m.

**Why:** rognage et erreur compas sont systématiques avec GPS Map Camera + iPhone et invisibles
dans l'EXIF ; la lisibilité dépend surtout du point de vue et des couches dessinées.
**How to apply:** pour tout futur photomontage, ne pas faire confiance à l'azimut ni à la convention
capteur ; caler sur des repères connus ; dessiner d'emblée clôture, pistes, structure et plan.
Voir aussi [bash-heredoc-long-truncation](bash-heredoc-long-truncation.md).
