---
name: photomontage-un-raccord-regarde-la-voie
description: "le raccord pompier d'une citerne se pose du côté de la piste, pas du côté de l'observateur — sinon il sort visible et inaccessible"
type: project
---

`exporter_equipements.accessoires_citerne` posait le raccord pompier « au pied
du long pan qui regarde l'observateur », pour qu'on le voie. Un raccord pompier
est l'endroit où l'engin du SDIS se branche : il donne sur la voie engin, qu'on
le voie ou non.

Mesure du 25/10/2026 à Saint-Hilaire : la piste la plus proche est du côté
**opposé** à l'observateur pour les **deux** citernes du projet (projections
−7,6 m et +8,1 m de part et d'autre de l'axe). Le raccord se retrouvait donc
coincé entre la bâche et la clôture, et le chef de projet l'a vu tout de
suite — « là il est côté clôture donc inaccessible ».

**Why:** « ce qui se voit » et « ce qui marche » ne sont pas le même critère.
Un montage de dossier est lu par des gens qui vérifient la faisabilité, pas
seulement l'insertion.

**How to apply:** `ouvrages_techniques.voie_la_plus_proche(scn, E, N)` rend le
point de voie carrossable le plus proche (catégories `piste`, `acces`,
`voirie` — ni haie ni clôture). Il est passé en `acces=` ; `oeil=` ne sert plus
que de repli quand le plan ne porte aucune voie. Conséquence assumée : sur
cette vue le raccord passe DERRIÈRE la citerne et ne se voit presque plus.

La même question se pose pour tout accessoire qui sert à quelqu'un : porte de
poste, portail, prise de terre.
