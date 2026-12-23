# Photomontages de centrales PV au sol (PHOM) — consignes pour Claude Code

Ce dépôt produit les photomontages d'insertion paysagère des projets PV d'UNITe : une photo, un
plan, une scène 3D rendue à la pose exacte du cliché, une composition. Il est **public** sur GitHub
et partagé entre plusieurs personnes : ce fichier dit comment y travailler, `README.md` dit comment
la chaîne marche, `connaissances/` dit ce que trois mois de PHOM nous ont appris.

## Avant toute chose

1. Lire `connaissances/README.md` et les notes du thème de la tâche. Elles portent des mesures et
   des décisions déjà payées : ne pas les redécouvrir.
2. Lire la demande en entier (courriel de la CDP) : quelles vues, pour quelle pièce (DP 6, cas par
   cas, pôle ENR, concertation), avec quelles photos, pour quand.
3. Poser tout de suite les questions qui coûtent cher plus tard : photos **originales** (EXIF),
   correspondance fichier ↔ numéro de vue, hypothèse de défrichement, végétation conservée.

## Déroulé d'un PHOM

| étape | outil | à vérifier |
|---|---|---|
| 1. Entrées | `projets/{n°. Nom}/` (voir `dossiers.py`) : contrat `generateur-dp` (`geometries.gpkg` + `projet.json`), DXF, tableau bilan, notice DP, photos, carte photos-geoloc | le DXF fait foi contre le bilan ; la notice tranche structure, RAL, clôture |
| 2. Contrôles | `auditer_projets.py`, `garde_prise_de_vue.py` (ou `streamlit run app.py`) | distance du premier ouvrage ; point de vue DANS l'enceinte ? vue plongeante ? |
| 3. Calage | photo avec EXIF : `preparer_calage.py` (page de points cliqués) ; sans EXIF / Street View : `lidar_hd` (ciel + objet proche, ou route + borne PR) | contrôle superposé (`lidar_hd.controle`) AVANT tout rendu |
| 4. Scène | `exporter_blender.py` (RGE ALTI) ou `lidar_hd.scene` (relief LiDAR HD) | tables au sol, pistes existantes non redessinées, ouvrages selon la notice |
| 5. Rendu | Blender 4.5.9 (`blender_rendu.py`, `lidar_hd.rendu`) | chemins ABSOLUS ; passes fond / grillage |
| 6. Composition | `masque_avant_plan.py`, `composer_blender.py`, ou `lidar_hd.composer` | regarder à 1:1 ET au zoom x3-4 là où le projet touche la photo (crête, haie, pied des ouvrages) |
| 7. Retours CDP | retouches locales | ne toucher QUE la zone demandée ; « la version précédente » : demander laquelle ; archiver, ne pas supprimer |
| 8. Livraison | dossier `PHOM` du projet sur SharePoint ; `livrer_dp6.py` pour la planche DP 6 ; `lidar_hd.planches` | images seules « en grand » sans pied de page + planches ; crédits |
| 9. Consignation | `/consigner` — **sans attendre qu'on le demande**, à chaque livraison | voir « Transmettre ce qu'on apprend » |

Où sont les données (SharePoint, bibliothèque `330_DEV_PV_Autres`, synchronisée par OneDrive) :

- **`01_Outils/11. DP-PC Instruction/PHOM maison/`** — le dossier partagé de l'outil : `projets/{n°. Nom}/`
  (entrées rassemblées + `montages/` de chaque projet déjà travaillé), `references/HOCH/` (vues de
  référence d'un BE, usage interne), `jeux_essai/` (ce que le README appelle `exemples/`). Voir son
  `LISEZMOI.md`.
- Les pièces d'origine d'un NOUVEAU projet sont là où la CDP les dépose (aujourd'hui
  `11. DP-PC Instruction/Cas par Cas 3MW/{n°. Nom}/` : DXF, bilan, notice `DP11`, `Photos/`, `PHOM/` ;
  ou `320_DEV_PV_Projets/{région}/{projet}/`). Ces dossiers peuvent bouger : rassembler les entrées
  utiles dans `PHOM maison/projets/{n°. Nom}/` dès le début.

Travailler en LOCAL : copier le dossier du projet dans `projets/` du clone (exclu du dépôt), puis
recopier entrées, poses et montages livrés vers `PHOM maison` à chaque jalon (`robocopy ... /E /XF
*.npz`). Ne pas travailler dans le dossier synchronisé : OneDrive corrompt les gros fichiers
régénérés, et deux personnes sur le même projet s'y écraseraient. Les livrables vont AUSSI là où la
CDP les attend (dossier `PHOM` du projet).

## Règles acquises — ne pas les rediscuter sans le responsable PHOM

- **Street View** : concertation uniquement, jamais au dossier réglementaire, SAUF exception décidée
  par écrit par le responsable PHOM pour un projet (Bédarieux, 30/11/2026). Crédit
  « Image Street View © Google » sur CHAQUE image ; ne jamais effacer le filigrane Google.
- **Modules bifaciaux** pour tous les nouveaux montages (dos en verre bleu foncé) ; on ne reprend pas
  les montages déjà livrés.
- **Cap vrai ≠ cap de grille** (Lambert 93) : convertir (`lidar_hd.pose.cap_grille`).
- **Mesurer, ne pas tâtonner** : un réglage se résout par deux rendus et une mesure sur l'objet
  (`lidar_hd.carte`), pas à l'oeil. Si un réglage ne bouge pas la mesure, arrêter et chercher
  ce qui est vraiment rendu.
- **Un défaut signalé a une cause physique** avant d'avoir un remède : la mesurer, la dire, puis
  corriger (ex. « le projet flotte » = sol LiDAR trop haut sur la crête, pas le tangage).
- **Ne jamais publier de données de projet** : `projets/`, `exemples/`, photos, captures, plans,
  dossiers de tiers restent hors du dépôt (`.gitignore`). Le dépôt est public : **pas de noms de
  personnes** dans le code, les commits ou `connaissances/` — des rôles (la CDP, le responsable
  PHOM, le photographe).

## Transmettre ce qu'on apprend

La mémoire de Claude Code est propre à chaque poste : **ce que les autres doivent savoir va dans
`connaissances/`**, dans la même pull request que le code qui l'illustre.

**C'est automatique — règle permanente du projet, décidée par le responsable PHOM le 23/12/2026.**
À chaque livraison d'une vue (et en fin de session si une leçon s'est dégagée), Claude, SANS
ATTENDRE QU'ON LE DEMANDE, suit `/consigner` (`.claude/skills/consigner/SKILL.md`) : il rédige ou
corrige les notes, lance les tests, committe sur une branche `connaissances/{projet}-{AAAAMMJJ}` et
la pousse. Une action GitHub (`.github/workflows/pr-connaissances.yml`) ouvre alors la pull request
toute seule ; le responsable PHOM relit et fusionne. Ce commit et ce push-là sont autorisés une fois
pour toutes ; tout autre commit ou push reste sur demande. Claude dit à l'utilisateur, en une ligne
par note, ce qu'il a consigné.

Ce qui mérite une note : un défaut relevé par la CDP et sa cause mesurée ; une valeur qui a fixé un
réglage, avec sa mesure ; un piège qui a coûté une itération ; une décision qui fera jurisprudence
(exception Street View, hypothèse de défrichement). Pas le récit du projet : la leçon réutilisable.

- Une leçon = une note `connaissances/kebab-case.md` (en-tête `name`, `description`, `type`), le fait
  avec sa mesure, `**Why:**`, `**How to apply:**`, et une ligne dans `connaissances/README.md`.
- Une note devenue fausse se corrige ou se supprime, elle ne s'accumule pas.
- Un outil écrit pour un projet et qui resservira va dans le dépôt (`lidar_hd/` en est l'exemple),
  pas dans un dossier temporaire : le scratchpad de Claude Code est purgé au bout de ~12 jours
  (les scripts de calage d'octobre ont dû être reconstruits depuis l'historique).

## Code, tests, git

- `python -m pytest -q` doit rester vert (475 tests synthétiques, sans données ni réseau).
  Tout comportement nouveau ou corrigé reçoit un test ; les docstrings disent POURQUOI, avec la
  mesure qui a fixé la valeur (style du dépôt : `⚠️ CE QUE ÇA COÛTAIT`).
- Travailler sur une branche et ouvrir une pull request ; ne pas pousser sur `main`.
- Commit ou push seulement quand l'utilisateur le demande. Messages en français, le titre dit le
  défaut corrigé (« Une piste existante dont le calque taisait le statut sortait en grave neuve »).

## Environnement

- Windows ; Git Bash et PowerShell. Python 3.12, `pip install -r requirements.txt`.
- Blender 4.5.9 LTS (pas une dépendance pip) : variable `BLENDER` si non trouvé
  (`parite_blender.trouver_blender`). `view_transform = "Standard"`.
- Services IGN sans clé : `data.geopf.fr` (WMS-R LiDAR HD et orthophotos, WFS BD TOPO). Cache LiDAR
  hors OneDrive : `%LOCALAPPDATA%/photomontage/lidar` (OneDrive corrompt les gros fichiers régénérés).
- Console Windows en cp1252 : `PYTHONIOENCODING=utf-8` pour les sorties accentuées.
- Un heredoc Bash de plus de ~100 lignes est tronqué : écrire les fichiers avec l'outil d'écriture.
