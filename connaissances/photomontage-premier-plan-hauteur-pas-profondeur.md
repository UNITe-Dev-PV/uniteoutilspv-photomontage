---
name: photomontage-premier-plan-hauteur-pas-profondeur
description: "« L'ouvrage parait trop proche » au premier plan est presque toujours une erreur de HAUTEUR d'oeil, pas de distance — le rapport des sensibilites le prouve en une ligne"
type: feedback
---

Le chef de projet : « ton calage semble trop proche du point de prise de vue,
la cloture devrait etre plusieurs metres plus loin en profondeur ». Reflexe
naturel : reculer la camera. C'est presque toujours faux.

**Why:** pour un point au sol a distance d, vu d'un oeil a `Δh` au-dessus de
LUI, la ligne image vaut `v = v_horizon + f·Δh/d`. La sensibilite a la hauteur
est `f/d`, celle a la distance `f·Δh/d²` — leur rapport est `d/Δh`, soit
**plusieurs dizaines au premier plan**. A Saint-Hilaire, a 74 m avec
Δh = 1,5 m : 1 m de hauteur d'oeil = 10,9 px, mais 7 m de recul = 1 px. Le
symptome « trop proche » ne pouvait donc PAS etre un probleme de distance.

**How to apply:**
- avant de toucher a la position, calculer les deux sensibilites. Si `d/Δh`
  est grand, le defaut est vertical : hauteur d'oeil, tangage, ou MNT ;
- le MNT est le suspect par defaut au bord d'une voie : le RGE ALTI a 5 m ne
  voit ni le fosse ni le remblai, et 0,77 m d'erreur suffisait ici. Voir
  [photomontage-rge-alti-interpole-sur-l-eau](photomontage-rge-alti-interpole-sur-l-eau.md) ;
- on cale alors une **hauteur d'oeil EFFECTIVE**, qui absorbe la hauteur
  reelle de la camera et le biais du modele de terrain, sur un repere du
  premier plan que le chef de projet designe — ici la base de la haie qui
  marque la limite de parcelle, mesuree a v 272,0 sur 13 colonnes. 2,50 m
  est devenu 1,73 m, et le coin de l'enceinte y tombe a 0,8 px ;
- ⚠️ **et c'est sans danger pour le reste** : la correction decroit en 1/d —
  10,9 px/m a 74 m, 2,1 a 382 m, 1,3 a 600 m. Une hauteur d'oeil ne vaut que
  le premier plan, et il faut l'ecrire dans la pose.

⚠️ **Mesurer la ligne de base PROPREMENT avant d'en conclure quoi que ce
soit.** Un premier ajustement bacle de la base de haie (rms 16,9 px) donnait
un ecart de 18 px et une focale absurde de 48 px ; la mediane sur 13 colonnes
donnait 8,4 px. Un facteur deux sur le diagnostic. Meme faute que
[photomontage-trait-plus-large-que-la-marge](photomontage-trait-plus-large-que-la-marge.md).
