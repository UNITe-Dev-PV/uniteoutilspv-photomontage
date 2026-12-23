---
name: consigner
description: Consigne dans connaissances/ ce que la session de photomontage a appris (défauts relevés et leurs causes, valeurs mesurées, pièges, décisions), puis committe et pousse sur une branche connaissances/ — une action GitHub ouvre la pull request. À lancer SANS ATTENDRE QU'ON LE DEMANDE à chaque livraison d'une vue, en fin de session si une leçon s'est dégagée, ou quand l'utilisateur tape /consigner.
---

# Consigner les leçons de la session

Règle permanente du projet (voir `CLAUDE.md`, « Transmettre ce qu'on apprend ») : ce commit et ce
push sur une branche `connaissances/...` sont autorisés sans nouvelle demande. Rien d'autre.

## 1. Relever les leçons

Repasser la session et lister ce qui RESSERVIRA à un autre projet :
- chaque défaut que l'utilisateur ou la CDP a relevé, avec sa cause MESURÉE (pas supposée) ;
- chaque valeur qui a fixé un réglage, avec la mesure qui l'a fixée ;
- chaque piège qui a coûté une itération (et ce qui l'aurait évité) ;
- chaque décision qui fera jurisprudence (exception Street View, défrichement, version retenue).
Pas le récit du projet ; pas ce que le code ou une note existante disent déjà.

## 2. Écrire

- Chercher d'abord une note existante sur le même sujet (`connaissances/README.md`, grep) : la
  compléter ou la corriger plutôt qu'en créer une deuxième. Une note devenue fausse se corrige ou
  se supprime.
- Sinon une note `connaissances/kebab-case.md` : en-tête `name`, `description` (une ligne), `type`
  (`feedback` pour une leçon de méthode, `project` pour un journal de projet, `reference`), puis le
  fait avec sa mesure, `**Why:**`, `**How to apply:**`, liens `[nom](nom.md)` vers les notes voisines.
- Le journal du projet (`photomontage-{projet}.md`) reçoit l'état et les décisions.
- Une ligne par note nouvelle dans `connaissances/README.md`, sous le bon thème.
- **Dépôt public** : aucun nom de personne (des rôles : la CDP, le responsable PHOM, le
  photographe), aucune adresse, aucun extrait de document de projet. Relire `git diff --cached`
  avant de committer, en cherchant noms, prénoms et adresses (`@`).
- Un outil écrit pendant la session et qui resservira va dans le dépôt (`lidar_hd/` ou un module),
  avec son test, dans la même branche.

## 3. Pousser

```bash
python -m pytest -q
git switch -c connaissances/{projet}-{AAAAMMJJ}      # depuis main à jour
git add connaissances/ [modules et tests concernés]
git commit -m "<le défaut ou la leçon, en une phrase>" -m "<détail>"
git push -u origin connaissances/{projet}-{AAAAMMJJ}
```

L'action GitHub `pr-connaissances` ouvre la pull request vers `main`. Si `gh` est installé, la
vérifier avec `gh pr list --head <branche>`. Revenir ensuite sur la branche de travail.

## 4. Dire

Une ligne par note à l'utilisateur : « consigné : <titre> — <ce que ça change pour la prochaine
fois> », et le lien de la branche. Si rien ne méritait une note, le dire aussi.
