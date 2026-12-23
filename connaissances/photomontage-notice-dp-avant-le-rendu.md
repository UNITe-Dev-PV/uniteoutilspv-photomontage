---
name: photomontage-notice-dp-avant-le-rendu
description: "La notice DP11 declare ce que le contrat ne porte pas — fondations, RAL, socles — et la lire avant le premier rendu evite de dessiner ce que le dossier dit impossible"
type: feedback
---

Le contrat de `generateur-dp` donne la GEOMETRIE. Il ne dit rien de ce que la
notice descriptive (DP11) declare par ecrit et qui engage le dossier.

Releve a Bray-Saint-Aignan (45) le 07/10/2026, en quatre minutes de lecture du
PDF, et aucun de ces points n'etait au `projet.json` :

| declare a la notice | ce que l'outil faisait sans elle |
|---|---|
| « aucun pieu ni ancrage profond [...] longrines beton posees en surface » | pieux battus — **ce que la notice dit impossible** |
| cloture RAL 6003 vert olive | gris galvanise (112, 116, 110) |
| postes sur un socle de 0,30 a 0,50 m | poste pose au sol |
| PDL 12 x 3 x 3 m | 10 x 3 x 3 au contrat |

**Why:** un montage qui contredit la notice du meme dossier est une faute que
ni le controle de pose ni `conformite.verifier` ne voient — la geometrie, elle,
est juste. Et la fondation ne se rattrape pas en retouche : c'est de la
geometrie, elle se decide avant le rendu.

**How to apply:** avant la premiere scene, extraire le texte de la notice DP et
y chercher `fondation`, `longrine`, `pieu`, `RAL`, `socle`, `hauteur`,
`cloture`. La notice nomme aussi ses points de vue par leurs coordonnees GPS :
a Bray elle designait DP6/DP7 et DP8 au metre pres sur deux des sept photos
recues, ce qui tranche la correspondance fichier <-> numero de vue que
[photomontage-rapport-photos-inexploitable](photomontage-rapport-photos-inexploitable.md) signale comme couteuse.

**Deuxieme cas, la STRUCTURE (Saint-Cyr, 08/11/2026).** J'avais deduit un
monopieu du tableau bilan : ses 733 pieux tombent EXACTEMENT sur le nombre de
portiques a 4 m d'entraxe (95 tables de 15 et 30 m). Le chef de projet a
corrige par la coupe de principe DP3 du dossier (DPC02, page 2, generee par
l'outil) : deux poteaux par portique et contrefiches en Λ — le `bipieu` du
depot. Le bilan compte donc UN pieu par portique ; un nombre impair de pieux ne
peut pas venir d'un bi-pieu. La coupe DP3 tranche, pas un recomptage.

Ou trouver les pieces : `OneDrive - Unite\320_DEV_PV_Projets\<region>\<projet>\
2. Permis de construire\Declaration Prealable\Dosseir de demande\` (DPC02 =
plan de masse + coupe). PyMuPDF (`fitz`) les rend en image : pdftoppm manque.

Le projet pose sur casier de dechets a sa propre mecanique : voir
[photomontage-carte-geoloc-non-calibree](photomontage-carte-geoloc-non-calibree.md) pour l'autre surprise du meme
dossier.
