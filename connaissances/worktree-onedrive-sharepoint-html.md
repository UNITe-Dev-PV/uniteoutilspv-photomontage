---
name: worktree-onedrive-sharepoint-html
description: "dans un worktree sous OneDrive, SharePoint reecrit les identifiants de document des .html suivis — git status est sale des la creation, et ce diff ne se commite pas"
type: project
---

Releve le 12/11/2026 dans le worktree `jovial-curran-63edd6` : sans que rien
ne les touche, `gabarit_vue.html` et `gabarits/calage.html` apparaissaient
modifies, horodates a la creation du worktree. Le diff ne porte que trois
lignes du bloc `mso:CustomDocumentProperties` : `_dlc_DocId`,
`_dlc_DocIdItemGuid` et `_dlc_DocIdUrl` (le service d'identifiants de document
de SharePoint attribue un nouvel ID a chaque copie).

**Why:** le depot vit dans OneDrive, et un worktree est une nouvelle copie que
SharePoint estampille. Ce n'est ni un test ni un outil du depot.

**How to apply:** ne pas chercher le coupable dans le code ; indexer ses
fichiers UN PAR UN (`git add <fichiers>`), jamais `git add -A` ni `-a`, et
laisser ces deux HTML hors du commit. Meme famille que la corruption des gros
fichiers regeneres, voir [photomontage-outil-calage-saint-cyr](photomontage-outil-calage-saint-cyr.md).
