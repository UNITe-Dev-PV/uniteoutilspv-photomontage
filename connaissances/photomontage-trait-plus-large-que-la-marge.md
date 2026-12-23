---
name: photomontage-trait-plus-large-que-la-marge
description: "Une figure de controle dont le trait est plus epais que la marge jugee ne peut pas repondre — et une reference tracee a la main n'est pas une mesure"
type: feedback
---

Le chef de projet demande : « le projet s'arrete-t-il avant la route ? » La
figure envoyee montrait la cloture en trait de 4 px, avec un marqueur de 22 px
de diametre, sur une chaussee large de **7 px** a cette distance. Il a repondu
« la cloture deborde completement sur la route » — et depuis la figure, il
avait raison : le dessin couvrait la route a lui seul.

**Why:** une figure de controle doit avoir un trait plus FIN que la quantite
qu'on lui demande de juger. Sinon elle ne mesure que son propre crayon, et
elle coute un aller-retour au chef de projet — ici deux.

**How to apply:**
- dessiner la geometrie testee en 1 px, et la reference comme une SURFACE
  (la chaussee remplie, pas son axe) ;
- la reference se MESURE dans l'image, ligne par ligne, et ne se modelise pas :
  on suit le bitume depuis le bas de bande, et on compare bord a bord ;
- ⚠️ **ne jamais prendre pour reference un trace fait a la main.** La premiere
  mesure — « cloture a 12,4 px a gauche, bon cote » — comparait le projet au
  trait que le chef de projet avait dessine sur l'ortho. Ce trait porte
  quelques metres de decalage ; la bande reconstituee autour de lui tombait
  visiblement a cote de la route reelle. Un trait a la main localise un objet,
  il ne le mesure pas. Voir [photomontage-carte-geoloc-non-calibree](photomontage-carte-geoloc-non-calibree.md) ;
- et donner le verdict en comptant : « 1 ligne sur 32 ou la cloture tombe sur
  le bitume » se verifie, « ca a l'air bon » non.

La verite de plan se lit sur l'orthophoto a 12,5 cm : ici le coin est de
l'enceinte est TANGENT au bord du bitume. Une projection correcte doit donc
montrer la cloture longeant le bord et le touchant au coin — ni dessus, ni
loin. C'est ce critere-la qu'il fallait tracer d'emblee.

Voir aussi [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md) et
[photomontage-la-voie-sous-la-camera](photomontage-la-voie-sous-la-camera.md).
