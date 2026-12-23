---
name: nouveau-phom
description: Démarre un nouveau photomontage (PHOM) de centrale PV au sol dans ce dépôt — collecte des entrées, contrôles préalables, questions à poser à la CDP, plan de calage. À utiliser quand l'utilisateur annonce un nouveau projet de photomontage, colle une demande de CDP, ou tape /nouveau-phom.
---

# Nouveau PHOM

Argument : le nom (ou un fragment) du projet, éventuellement suivi de la demande de la CDP.

## 1. Lire avant d'agir

- `CLAUDE.md` (déroulé, règles acquises) et `connaissances/README.md`.
- Les notes des thèmes « Avant de monter », « Calage », et « Captures Street View » si la demande
  porte sur des captures.
- La demande de la CDP en entier : vues, pièce visée (DP 6, cas par cas, pôle ENR, concertation),
  photos désignées, échéance.

## 2. Rassembler les entrées

Le projet a peut-être déjà un dossier dans le partagé
`330_DEV_PV_Autres/01_Outils/11. DP-PC Instruction/PHOM maison/projets/{n°. Nom}/` : le copier dans
`projets/` du clone et partir de là. Sinon, depuis le dossier où la CDP a déposé les pièces
(`.../Cas par Cas 3MW/{n°. Nom}/`, `320_DEV_PV_Projets/...`), rassembler dans `projets/{n°. Nom}/`
puis recopier ces entrées vers `PHOM maison/projets/{n°. Nom}/` (les dossiers d'origine peuvent
bouger) :

- contrat `generateur-dp` (`contrat/PV-xxx/geometries.gpkg` + `projet.json`) ; à défaut le DXF ;
- tableau bilan, notice DP (docx : la lire — RAL, structure, clôture, portails, végétation conservée) ;
- photos ORIGINALES (EXIF) et carte `Photos géolocalisées.html` ;
- ne jamais copier ces pièces ailleurs que dans `projets/` (exclu du dépôt public).

## 3. Contrôles préalables (avant tout calage)

- `python auditer_projets.py` ; `python garde_prise_de_vue.py <plan> <photo>` pour chaque vue.
- Pour chaque vue : distance du premier ouvrage, point de vue dans ou hors de l'enceinte, vue
  plongeante, EXIF présent ou non, position et cap de la carte (vrais ou estimés ?).
- Captures Street View : rappeler la règle (concertation, crédit) et demander l'exception si la
  CDP les veut au dossier.

## 4. Rendre compte et poser les questions

Un tableau par vue (exploitable ? par quelle voie de calage ? ce qui manque), puis les questions
qui coûtent cher plus tard, en une fois : photos originales, numérotation des vues, défrichement
et végétation conservée, horizon des mesures paysagères, échéance. Proposer le plan : voie de
calage (points cliqués si EXIF ; `lidar_hd` sinon), télécharger le relief
(`python -m lidar_hd.telecharger ...`), contrôle superposé, scène, rendu, composition, livraison.

Ne rien rendre avant que la pose soit contrôlée.
