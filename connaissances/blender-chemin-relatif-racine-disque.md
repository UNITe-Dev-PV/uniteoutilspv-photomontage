---
name: blender-chemin-relatif-racine-disque
description: "un chemin de sortie relatif passé à blender -b atterrit à la racine du disque, et Blender annonce « Saved » et sort en code 0"
type: feedback
---

`blender -b -P blender_rendu.py -- scene.json "projets/X/montages/rendu.png" 48`
a écrit dans **`C:\projets\X\montages\rendu.png`** — la racine du disque, pas le
dossier courant. Blender a affiché `Saved: 'C:\projets\...'` et **est sorti en
code 0** : rien ne signale l'erreur, et c'est l'étape suivante qui échoue sur un
fichier introuvable.

**Why:** Blender ne résout pas les chemins relatifs comme le shell. Le coût est
un rendu de dix minutes qu'on croit perdu, et une arborescence parasite créée
hors du dépôt.

**How to apply:** toujours passer un chemin ABSOLU en sortie de rendu
(`"$PWD/projets/..."`). Et si un rendu « réussi » est introuvable, chercher à la
racine du disque avant de relancer.
