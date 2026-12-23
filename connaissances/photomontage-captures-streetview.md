---
name: photomontage-captures-streetview
description: "Caler une capture Street View : hauteur de camera 2,5 m, focale indeterminable meme a deux captures, et pourquoi le bootstrap ment"
type: feedback
---

Une capture d'ecran Street View ne porte **ni EXIF, ni focale, ni position**. Trois
regles tirees d'Auzainvilliers (05/10/2026) :

1. **La camera est a ~2,5 m du sol**, pas a hauteur d'oeil. Passer `--oeil 2.5` a
   `preparer_calage.py` et au `garde_prise_de_vue`.
2. **Deux captures du meme lieu ne partagent pas forcement le centre optique.**
   Les deux n°6 d'Auzainvilliers venaient de deux noeuds differents : sur
   53 appariements SIFT stricts et reciproques, 53 au lointain et **zero** au
   premier plan, et une homographie globale ne retenait que 19 % des
   correspondances. Le test qui tranche : les objets proches et lointains se
   deplacent en sens **opposes** d'une vue a l'autre.
3. **La focale ne se recupere pas de la paire**, meme quand le lointain se
   comporte bien. Le lointain est insensible a la translation, donc son
   homographie EST `K2·R·K1⁻¹` et la formule de Hartley s'y applique — mais elle
   rend un point quelconque d'une **vallee plate**.

**Why:** le bootstrap sur ces 29 points donnait 25,5 mm [24,2–28,0], un intervalle
serre et faux : reechantillonner les memes points groupes mesure le tirage, pas
l'identifiabilite. Le balayage du residu sur (f1, f2) montrait 0,4 a 0,9 deg pour
f1 de 400 a 2500 px. Meme piege que [photomontage-calage-sur-eoliennes](photomontage-calage-sur-eoliennes.md) et
[regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md).

**How to apply:** declarer la focale (20 mm eq. 35 est un depart raisonnable pour
une capture Street View : 18–23 mm selon la fenetre) et la laisser au solveur, qui
la determine des que la vue a du contraste de distance. Avant de publier un chiffre
tire d'un ajustement, balayer le parametre et regarder si le residu bouge — pas
bootstrapper. Voir aussi [photomontage-focale-position-degenerees](photomontage-focale-position-degenerees.md).

Une capture Street View reste **concertation uniquement, credit porte, jamais le
DP** — y compris quand le recadrage a fait disparaitre le filigrane, ce qui ne
change rien a la provenance.
