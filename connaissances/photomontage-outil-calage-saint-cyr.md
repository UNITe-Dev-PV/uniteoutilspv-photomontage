---
name: photomontage-outil-calage-saint-cyr
description: "Outil de calage par points d'appui construit le 17/09/2026 sur Saint-Cyr (solveur de pose validé), et pièges rencontrés (altitude GPS ellipsoïdale, OneDrive qui corrompt les gros fichiers régénérés)"
type: project
---

Outil livré dans `photomontage/` : `lecture_dxf.py`, `terrain.py` (RGE ALTI + ortho IGN, cache
disque), `solveur.py`, `gabarit_vue.html`, `preparer_vue.py`, et `calage/calage_PV1..9.html`
(un fichier autonome par point de vue). Compte rendu : `OUTIL_calage_Saint-Cyr.md`. 49 tests.

Le calage ne dépend plus des métadonnées : le CDP clique le même point sur la photo et sur
l'orthophoto, le solveur calcule position, orientation et focale optionnelle.

Points non évidents à retenir :

1. **L'altitude GPS d'un téléphone est ellipsoïdale**, environ 40 m au-dessus du NGF en France, et
   bruitée de plus ou moins 10 m. Le shapefile Evinerude de Saint-Cyr donne 125-140 m là où le
   terrain est à 95 m. Toujours prendre l'altitude du RGE ALTI de l'IGN.
2. **Le point bas des tables se mesure contre le terrain, jamais ne se suppose** : 1,50 m à
   Sarnois, 1,72 m à Saint-Cyr. Voir [photomontage-proto-sarnois-constats](photomontage-proto-sarnois-constats.md).
3. **Les plans PVcase ont deux structures** : blocs INSERT avec OCS (Sarnois) ou POLYLINE 3D
   directes dans le modelspace (Saint-Cyr). `lecture_dxf.lire()` gère les deux.
4. **Points d'appui tous au sol sur terrain plat = focale non identifiable** (elle se confond avec
   tangage et hauteur). Le solveur refuse et le dit. Il faut deux points en hauteur.
5. **OneDrive corrompt les fichiers de 2-3 Mo régénérés plusieurs fois de suite** : copies de
   conflit `-UNILYOPO-EMORE2` puis erreur « le fournisseur de synchronisation du cloud n'a pas pu
   valider les données téléchargées » (OSError errno 22 en lecture). `preparer_vue.py` relit ce
   qu'il écrit et accepte un dossier de sortie en argument. Pour toute mise au point répétée sur
   de gros fichiers générés, écrire hors OneDrive puis copier une fois.
6. **Sept des neuf points de vue de Saint-Cyr sont à moins de 30 m de la première rangée**, donc
   le rendu y est un mur de modules. Seuls les points 8 et 9 (plus de 500 m) donnent la vue
   lointaine classique. À discuter avec le BE au moment de choisir les points de vue.

7. **Le masquage par la vegetation est ce qui fait la difference** entre « le projet levite » et un
   photomontage credible. Implemente le 17/09/2026 : pinceau, gomme, outil « sous un trait », et
   surtout une DISTANCE de masquage (seul ce qui est plus loin est cache), car une haie a 97 m ne
   doit pas cacher des tables a 52 m. Filtrer la cloture segment par segment, pas au centroide.
8. **OneDrive injecte des metadonnees SharePoint (`<!--[if gte mso 9]><xml>`) dans les fichiers
   HTML** d'un dossier synchronise, y compris dans les sources. `preparer_vue.py` les retire.

9. **Une couche DXF peut porter plusieurs objets distincts et eloignes.** A Sarnois,
   `UNI_SDIS_Bache_incendie` contient le bloc `CIT_RIGID_120m3` de la citerne ET un contour
   d'aire 70 m plus loin. Un filtre de points aberrants en retient un au hasard et vise a cote,
   sans rien signaler. Separer les points en amas (lien simple, 25 m) et faire primer les blocs
   INSERT, qui sont l'equipement, sur les polylignes nues, qui ne sont que des contours de zone.
10. **Dans un rendu synthetique, le fond ciel/sol doit basculer sur la ligne d'horizon calculee
   par la camera, pas au milieu de l'image.** Avec un tangage de -1,5 deg elle remonte de 30 px
   et tout element au-dela de 60 m pose le pied sur du ciel : il levite. Erreur de 22 px a 219 m,
   nulle a 45 m, donc visible seulement sur les vues lointaines.

11. **Ne jamais reecrire la formule de l'horizon a la main** : `camera.Camera.horizon_v()`
   existe. L'horizon vaut `cy + f*tan(tangage)`, et le signe s'inverse tres facilement. Une
   erreur de signe donne un tangage oppose, donc un projet pose a l'envers par rapport au sol.
   L'horizon est bien une droite horizontale quand le roulis est nul, meme en grand angle.
12. **Une photo sans EXIF se cale sur le paysage** — `calage_paysage.py`. Eoliennes d'OSM
   (`generator:source=wind`) pour l'azimut et la focale. Mais 3 mats pour 2 inconnues laissent
   des MILLIERS de solutions numeriquement bonnes et geometriquement absurdes (3 487 sur la
   photo 9 de Sarnois, la meilleure a 3,7 km avec un champ de 105 deg). **Le controle d'echelle
   est obligatoire** : px_moyeu * distance doit rester constant d'un mat a l'autre, et le
   rapport donne la hauteur de moyeu, qui doit rester plausible. Cela ramene 3 487 a 142.
   Recouper avec le rotor mesure : a Sarnois, diametre 94 m sur moyeu 68 m = 115 m en bout de
   pale, exactement la valeur OSM. La position vient ensuite de la silhouette des boisements
   comparee a l'ortho IGN, a +/- 50 m seulement. OSM ne cartographie pas les haies ici : passer
   par un masque de texture sur l'ortho. Verifier enfin que deux photos du meme reportage
   donnent des focales voisines (26,5 et 28,1 mm eq. a Sarnois) : c'est un controle gratuit.
13. **Piege de rendu : un element translucide dessine des dizaines de fois blanchit tout.**
   Vu trois fois le 18/09 dans `montage.py` — ombres de contact table par table, grillage de
   cloture (56 segments, dont un a 4 m de l'objectif), et Fresnel non plafonne. Remedes :
   mettre les elements translucides repetes sur un CALQUE SEPARE sans fusion, ne pas peindre
   l'aplat de grillage en deca de 45 m (de pres un grillage se lit par ses piquets et ses
   fils), et plafonner la reflectance du verre a 42%.
14. **Ce qui enleve l'effet de levitation** : les pieux, la panne, la trame des modules sur un
   cadre plein (sinon on voit le ciel entre les modules), et l'assombrissement de contact au
   sol. Sans date ni heure, ne PAS inventer d'ombre portee directionnelle ; sur une lumiere
   diffuse le contact suffit et c'est physiquement juste.

15. **Le sol d'un photomontage se pose par LANCER DE RAYON, pas en projetant un contour.**
   Pour chaque pixel sous l'horizon, chercher le point du terrain vise (3 iterations contre le
   MNT), puis tester l'appartenance a l'emprise cloturee (herbe rase) ou aux pistes (grave).
   Projeter le polygone d'emprise echoue des que la camera est a cote : le contour s'enroule
   autour du point de vue. C'est `montage.peindre_sol`. Echantillonner la couleur d'herbe sur
   la photo elle-meme pres de l'horizon, garder ~25% de la photo dans le melange, et attenuer
   le grain avec la distance.
16. **Un pieu est VERTICAL.** Le faire partir du bord bas de la table en suivant le vecteur de
   pente l'incline de plus de 60 deg, parce que ce vecteur porte aussi 2,17 m d'horizontale.
   Le pied se place a l'aplomb de la panne.
17. **Un grillage se dessine en FILS tant que la maille est resolue** (20 cm a 3,8 m = 29 px),
   en aplat leger seulement au-dela de 60 m. Supprimer l'aplat de pres sans mettre les fils
   rend la cloture invisible ; le garder blanchit tout le montage.

18. **Blender 4.5.9 LTS installe le 18/09/2026** dans
   `AppData\Local\Programslender-4.5.9-windows-x64` (portable, sans droits admin, hors
   OneDrive, Python 3.11 embarque). `pip install bpy` est IMPOSSIBLE en Python 3.12 : les
   roues officielles visent 3.11.
   - **Le sandbox refuse de lancer blender.exe depuis un sous-processus Python** (WinError 5).
     Decouper : Python prepare un JSON, le SHELL lance `blender -b -P script.py -- in out`,
     Python compare. Un seul lancement peut traiter tous les cas.
   - **Conversion de repere** : les colonnes de `cam.matrix_world` sont (droite, haut, -avant),
     ou ces axes sont les LIGNES de `camera.Camera.R`. Focale : `lens = f_px * 36 / W` avec
     `sensor_fit='HORIZONTAL'` et `sensor_width=36`.
   - **Parite verifiee a 0,0004 px** sur 6 poses (dont tangage negatif, roulis, vue plongeante,
     azimut pres de 360). Verrouillee par empreintes dans `parite_blender.json` + un test.

19. **Pieges Blender rencontres le 18/09/2026, tous invisibles a l'oeil** :
   - `view_transform` vaut AgX par defaut en 4.x : delave les sombres, un module bleu nuit
     sort beige. Mettre "Standard" pour composer sur une photo.
   - les couleurs sRGB doivent etre converties en LINEAIRE avant d'entrer dans Cycles, pour
     le monde ET pour les materiaux. Sinon tout est trop clair et desature.
   - `Geometry > Incoming` pointe VERS l'observateur : son Z est positif quand le rayon
     DESCEND. Sans inversion, les hemispheres ciel et sol sont echanges.
   - `Texture Coordinate > Generated` ne donne PAS la direction du rayon dans un monde.
   - en mode `-b`, le CUBE PAR DEFAUT est present : un diagnostic camera a l'origine rend
     tout noir. Supprimer les objets d'abord.
   - Blender ne met pas le dossier du script sur `sys.path`.
   - un quad plein pour un grillage fait un mur ; exporter des UV EN METRES et faire la
     maille par un alpha procedural (modulo maille, seuil au diametre du fil).
   - melanger altitudes absolues et relatives entre constructeurs avait envoye la cloture
     192 m sous terre, sans aucun signalement.

**Why:** ces erreurs sont silencieuses et décalent tout le photomontage sans rien signaler.
**How to apply:** mesurer plutôt que supposer, et vérifier ce qu'on écrit sur disque.
