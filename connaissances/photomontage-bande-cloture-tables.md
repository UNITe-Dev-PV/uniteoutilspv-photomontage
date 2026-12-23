---
name: photomontage-bande-cloture-tables
description: "L'emprise defrichee (enveloppe des tables + 6 m) laisse la bande cloture-tables ; le CDP fait retirer ce qui y reste devant les tables, et l'objet qui barre un portail"
type: feedback
---

Saint-Cyr SV_Est, 09/11/2026 : le CDP a demande d'effacer « completement » un
fut pose devant le portail et un arbuste a droite du portail, devant les
tables. L'arbuste (2,3 m au LiDAR) etait DANS la cloture, a 3,6 m d'elle, au
bord de la piste existante et a moins de 2 m du portail — mais a 8,4 m de la
premiere table : hors de l'emprise defrichee (enveloppe convexe + 6 m), d'ou
son maintien au premier montage. Sur les deux autres que je lui ai signales a
gauche du portail, il a retire celui sur la piste et GARDE l'autre (75 m) :
c'est un choix au cas par cas, pas une regle « tout raser ».

**Why:** ce qui pousse dans la bande cloture-tables, au droit d'un portail ou
d'une piste, ne survit pas au chantier ; et un objet devant un portail fait lire
un acces condamne (meme famille que [photomontage-un-raccord-regarde-la-voie](photomontage-un-raccord-regarde-la-voie.md)).

**How to apply:** avant de livrer, lister la vegetation > 1 m DANS l'enceinte
hors emprise defrichee qui passe devant un ouvrage (LiDAR `dedans & hsur > 1 &
~a_def & devant`), et les objets devant un portail : les montrer au CDP, entoures,
plutot qu'attendre la remarque. Reconstituer en deux temps :
- distance : rayons relances dans un MNS ramene au MNT sur le pied de l'objet ;
- image : exemples pris sur les MEMES lignes (+- 3 px). Dans un trou etroit,
  garder le grain des exemples et prendre la teinte du bord (membrane
  harmonique) — sinon une touffe seche sort en piece beige a 3x.
Pieges payes le meme jour :
- un arbuste de la photo peut en etre DEUX au LiDAR (34 m devant, 49 m
  derriere, meme masse verte) : n'effacer que celui du fond tranche la masse a
  l'horizontale. Et derriere, un troisieme etage (62-75 m) peut rester et
  cacher legitimement les tables lointaines ;
- les sources doivent venir du cote ou le FOND continue (la piste vue a travers
  le portail), pas du pre hors cloture : un aplat olive de 24 x 6 px sinon ;
- le buisson garde au bord du trou est IGNORE au rapprochement (sinon damier),
  et son flanc, coupe droit sur 45 px, se lit a 3x : bruit lisse +- 2 px,
  epaule arrondie, un pixel de fondu ;
- un masque a la couleur mord les objets de meme teinte (le fut vert touchait
  l'arbuste) : en exclure les objets detoures.
Voir [photomontage-lidar-hd-profondeur-photo](photomontage-lidar-hd-profondeur-photo.md).
