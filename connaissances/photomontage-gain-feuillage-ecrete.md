---
name: photomontage-gain-feuillage-ecrete
description: "GAIN_FEUILLAGE sature au-dela de 87 de releve : la haie perd sa teinte et ses cretes virent au blanc pur — normaliser d'un facteur commun, jamais canal par canal"
type: feedback
---

Chef de projet, 21/10/2026, Saint-Hilaire : « la haie apparait comme
blanche/grise, et ne fait pas du tout haie paysagere. On dirait presque des
gros moutons a premiere vue ». Des moutons : des masses blanches bosselees.

**Why, et c'est de l'arithmetique.** `GAIN_FEUILLAGE` vaut (2,93 / 2,68 /
2,85) : **au-dela de 87 de releve, le canal sature**. Une haie relevee a
(101, 110, 76) part a (296, 295, 217), ressort ecretee a (255, 255, 217) —
rouge et vert soudes, saturation de 0,27 a 0,15 — puis ses CRETES, eclaircies
de 1,26 par le materiau, atteignent (255, 255, 255).

Le gain n'est pas en cause : il a ete mesure sur une haie a 334 m sous ciel
couvert, dont le releve etait sombre (48, 50, 31) et ne saturait pas. C'est
son APPLICATION a un releve clair qui casse.

**How to apply:**
- normaliser d'un **facteur commun** reservant la marge de la crete
  (`_base_gagnee` dans `materiaux_proc`), et non `min(255, b*k)` par canal ;
- **le dire** : le rendu tombera alors sous la cible — ici 32 % — et aucune
  mesure en aval ne saurait pourquoi ;
- nommer la constante de crete (`CRETE_FEUILLAGE`) pour que la marge reservee
  et le materiau ne divergent jamais ; un test le verifie dans le source ;
- ⚠️ pas d'emoji dans un `print` : la sortie de Blender sous Windows est en
  cp1252 et un U+26A0 y tue le rendu.

Meme famille que [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md) : un remede qui fabrique
le symptome qu'il devait corriger.
