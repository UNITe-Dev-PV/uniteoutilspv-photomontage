---
name: photomontage-rge-alti-sous-les-tables
description: "Une scene exportee sans le patch LiDAR prend le RGE ALTI 5 m ; sur une ancienne carriere remblayee il est 2,9 m trop bas sous les tables (jusqu'a 9 m) -> tables enfoncees, « les tables paraissent basses »"
type: project
---

`exporter_blender.exporter` charge le terrain par `terrain.charger_mnt` (RGE ALTI 5 m) ;
`az_scene` le remplace par le MNT LiDAR HD 1 m, mais les scenes faites a la main (captures
Street View d'Auzainvilliers : 6bis jusqu'a la v13, entree) l'avaient oublie.

Mesure du 25/11/2026 (Auzainvilliers, ancienne carriere remblayee) : RGE ALTI - LiDAR =
-2,9 m en mediane sous les 79 tables, de -0,5 a -9,1 m ; seulement -0,4 m sous la camera.
Les tables etaient donc enfoncees de 1 a 3 m par rapport a l'oeil, et la cloture passait
sous le talus (masquee). Le CDP l'a vu : « les tables paraissent basses a cause de la topo ? »

**Why:** le RGE ALTI date d'avant les remblais ; l'ecart est nul sur une prairie, enorme sur
une carriere ou une decharge.
**How to apply:** toute scene d'un site remanie s'exporte sur le LiDAR
(`sv_exporter_lidar.py` / patch `terrain.charger_mnt`) ; controler RGE - LiDAR sous les
tables avant de rendre. Voir [photomontage-auzainvilliers-complements-rd18](photomontage-auzainvilliers-complements-rd18.md),
[photomontage-lidar-hd-profondeur-photo](photomontage-lidar-hd-profondeur-photo.md).
