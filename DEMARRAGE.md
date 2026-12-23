# Démarrer des photomontages avec Claude Code

Pour un·e collègue qui veut produire ses propres PHOM avec Claude, en partant de tout ce qui a
déjà été construit et appris. Compter une demi-heure d'installation.

## 1. Ce qu'il faut avoir

| | |
|---|---|
| **Claude Code** | l'application de bureau Claude (onglet Code) ou la ligne de commande `claude` |
| **Git** | et un compte GitHub avec **accès en écriture** au dépôt (le demander au responsable PHOM) |
| **Python 3.12** | Windows : python.org, cocher « Add to PATH » |
| **Blender 4.5.9 LTS** | blender.org, version 4.5 LTS précisément |
| **OneDrive** | la bibliothèque SharePoint `330_DEV_PV_Autres` synchronisée (les pièces des projets) |

## 2. Installer

```powershell
cd $env:USERPROFILE
git clone https://github.com/UNITe-Dev-PV/uniteoutilspv-photomontage.git photomontage
cd photomontage
pip install -r requirements.txt
python -m pytest -q
```

Cloner **hors de OneDrive** (ici dans le dossier utilisateur) : OneDrive réécrit certains fichiers
du dépôt et corrompt les gros fichiers régénérés. Les tests doivent tous passer.

Les **données** ne sont pas sur GitHub : elles sont dans le dossier partagé
`330_DEV_PV_Autres/01_Outils/11. DP-PC Instruction/PHOM maison/` (lire son `LISEZMOI.md`). Pour
reprendre un projet existant, copier son dossier dans `projets/` du clone ; pour les références de
rendu et les jeux d'essai, copier `references/HOCH` et `jeux_essai/*` dans `exemples/` :

```powershell
$phom = "$env:USERPROFILE\OneDrive - Unite\330_DEV_PV_Autres\01_Outils\11. DP-PC Instruction\PHOM maison"
robocopy "$phom\projets\34. Bédarieux" "projets\34. Bédarieux" /E
```

(Le chemin local de la bibliothèque dépend de votre synchronisation OneDrive : l'adapter.)

Si Blender n'est pas installé à l'emplacement par défaut, indiquer son chemin une fois pour toutes :

```powershell
[Environment]::SetEnvironmentVariable("BLENDER", "C:\chemin\vers\blender.exe", "User")
```

## 3. Lancer une conversation de PHOM

Ouvrir Claude Code **dans le dossier `photomontage`**. Claude y lit `CLAUDE.md` tout seul : le
déroulé, les règles acquises et l'index des connaissances. Une conversation par projet.

Premier message, à adapter :

> Nouveau PHOM pour **{projet}**. Voici la demande de la CDP : *(coller le courriel)*.
> Les pièces sont dans *(chemin du dossier où la CDP les a déposées)*. Rassemble les entrées utiles
> dans `PHOM maison/projets/{n°. Nom}/` et travaille sur une copie locale dans `projets/`.
> Commence par lire les connaissances utiles, ranger les entrées dans `projets/`, faire les
> contrôles préalables, et dis-moi ce qui manque avant de caler quoi que ce soit.

Ou taper `/nouveau-phom {projet}` : la même procédure, en commande.

## 4. Pendant le travail

- **Regarder les images** que Claude produit, à taille réelle ET zoomées là où le projet touche la
  photo. Dire ce qui ne va pas avec les mots de la vue (« le projet flotte au-dessus de la butte »,
  « les panneaux sont trop bleus ») : Claude cherche la cause physique avant de retoucher.
- **Décisions** (défrichement, Street View au dossier, version à garder) : elles vous reviennent, ou
  au responsable PHOM. Claude les pose en question ; il ne doit pas les prendre seul.
- **Livrer** dans le dossier `PHOM` du projet, images seules et planches.

## 5. Transmettre ce qu'on apprend

C'est **automatique** : à chaque livraison d'une vue, Claude consigne de lui-même ce que le projet a
appris dans `connaissances/` (défauts relevés et leurs causes, valeurs mesurées, pièges, décisions),
le pousse sur une branche `connaissances/...`, et une action GitHub ouvre la pull request. Il vous
dit en une ligne par note ce qu'il a consigné. Le responsable PHOM relit et fusionne.

Pour le déclencher à un autre moment : `/consigner`. S'il oublie, le lui rappeler : ce qui reste
dans la seule mémoire de votre Claude est perdu pour les autres.

## 6. À ne jamais faire

- Mettre une photo, un plan, une capture ou un document de projet dans le dépôt (il est **public**).
- Écrire un nom de personne dans le code, un commit ou une note : des rôles (la CDP, le photographe).
- Livrer une capture Street View au dossier réglementaire sans exception écrite du responsable PHOM.
