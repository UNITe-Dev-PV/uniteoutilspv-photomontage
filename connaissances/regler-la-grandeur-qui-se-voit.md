---
name: regler-la-grandeur-qui-se-voit
description: "Trois defauts du 03/10/2026 venaient de regler une grandeur surveillee au lieu de celle qui se voit (pente vs amplitude, albedo vs apparence)"
type: feedback
---

Sur le photomontage, trois defauts distincts du 03/10/2026 avaient la meme
structure : **la grandeur tenue n'etait pas celle qui se voit.**

- La palette de grave a ete reglee sur l'**apparence** dans des photos de
  reference (sRGB 205) alors qu'elle fixe un **albedo** : 205 vaut 0,61 en
  lineaire, de la neige. La piste est sortie a 160 de clarte contre 86 pour le
  sol de la photo. Une photo expose la scene ; ce qui y parait a 205 a un
  albedo de 0,3 a 0,4.
- L'ondulation du bord de piste tenait son **amplitude** (45 cm, plausible)
  mais sa **pente** valait A.2.pi/L = 0,73 : le bord montait a 36 deg et
  sortait en dents de scie.
- Le relief de la toison des moutons tenait son amplitude (22 mm) mais cumulait
  une pente de 2,47 sur quatre octaves : au-dela de 1 la surface se replie sur
  elle-meme.

**Pourquoi :** une amplitude ou une couleur se verifient d'un coup d'oeil sur
la constante, et donnent le sentiment d'avoir controle le reglage. La pente,
elle, est un rapport entre deux constantes posees a des endroits differents du
code, et personne ne la regarde. L'albedo et l'apparence portent le meme nom
courant — « la couleur de la piste » — et rien ne signale qu'on passe de l'un a
l'autre.

**Comment l'appliquer :** devant un reglage visuel, demander quelle grandeur
DERIVEE commande l'effet, et la calculer explicitement — pente = A.2.pi/L,
albedo = (sRGB/255)^2.2 — avant de toucher a la constante. Mettre cette
grandeur derivee dans le test, pas la constante : les tests qui gardaient
l'amplitude passaient pendant que le rendu etait faux. Voir aussi
[photomontage-reglage-qui-ne-bouge-pas](photomontage-reglage-qui-ne-bouge-pas.md).

Corollaire du meme jour : **un remede non verifie fabrique des symptomes.** Des
triangles en lame de rasoir ont ete pris pour la cause de points noirs et
retires ; ils ne couvraient aucune surface mais portaient des aretes, et les
jeter a ouvert 155 trous dans la peau. Mesurer que le remede a bien agi sur la
cause supposee, pas seulement qu'on l'a applique.
