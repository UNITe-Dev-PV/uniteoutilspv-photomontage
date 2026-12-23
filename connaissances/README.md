# Connaissances — ce que les photomontages nous ont appris

Une note = une leçon, avec sa mesure et sa raison (**Why**) et comment l'appliquer (**How to apply**).
Elles viennent de trois mois de PHOM (sept.-déc. 2026, une quinzaine de projets) et ont été versées
depuis la mémoire de Claude Code le 23/12/2026, personnes anonymisées : **la CDP** = la cheffe ou le chef
de projet PV qui demande la vue, **le responsable PHOM** = le pilote de l'outil, **le photographe** = qui
prend les photos sur site.

**Avant toute tâche, lire les notes du thème concerné.** Une note qui ne décrit plus le code est fausse :
la corriger (ou la supprimer) dans la même pull request que le code.

**Ajouter une note** : un fichier `kebab-case.md` avec l'en-tête `name / description / type`, le fait, puis
`**Why:**` et `**How to apply:**` ; lier les notes voisines par `[nom](nom.md)` ; l'ajouter ci-dessous.

## Avant de monter : les entrées et le point de vue

- [Campagne 15 photomontages (oct. 2026)](photomontage-campagne-15-projets.md) — entrées standard, points de vue variables (BE ou CDP), et la distance de prise de vue décide de tout
- [Contrat generateur-dp ↔ photomontage](photomontage-contrat-generateur-dp.md) — consommer geometries.gpkg/projet.json, alimenter la planche DP 6
- [Lire la notice DP avant le rendu](photomontage-notice-dp-avant-le-rendu.md) — fondations, RAL, socles, points de vue ET structure : la coupe DP3 tranche mono/bi-pieu, pas le bilan (733 = portiques)
- [Le DXF fait foi, pas le tableau bilan](photomontage-dxf-fait-foi.md) — en cas de desaccord sur ce qui est implante, c'est le plan qui tranche ; le bilan ne sert que pour ce que le plan ne porte pas
- [Un point de vue peut etre DANS l'enceinte](photomontage-point-de-vue-dans-l-enceinte.md) — 3 photos sur 7 a Bray, dont le DP6 de la notice : verifier dedans/dehors et l'etendue angulaire avant tout calage
- [Garde-fou et vues plongeantes](photomontage-garde-vue-plongeante.md) — le critere de lisibilite suppose une visee horizontale et sous-estime d'un facteur 3 des qu'on domine le site
- [Rapport photos inexploitable comme source](photomontage-rapport-photos-inexploitable.md) — 1280x960 sans EXIF par construction, brief ecrit pour corriger a la source
- [Carte photos-geoloc non calibree](photomontage-carte-geoloc-non-calibree.md) — 0 point replace sur 32 : la carte ne vaut alors que son EXIF, et un point annoncait 6,6 km de precision
- [GPS EXIF qui se déclare estimé](photomontage-gps-exif-estime.md) — `GPSProcessingMethod` dit MANUAL_RECONSTRUCTION_ESTIMATED : la position a été recopiée d'une autre photo
- [Photos issues du reportage paysager du BE](photomontage-photos-reportage-paysager-BE.md) — extraire les photos du .docx d'etude d'impact : 20 vues localisees, mais 0,4 Mpx et EXIF perdu
- [Orientation banque de références photomontage](photomontage-orientation-banque-references.md) — exemples HOCH dans exemples/references-HOCH, banque avec métadonnées, IA générative acceptée en finition
- [Constats prototype photomontage Sarnois](photomontage-proto-sarnois-constats.md) — GPS Map Camera rogne en 9:16 (focale), azimut compas faux de 15°, calage final, entrées dans exemples/sarnois-A

## Calage de la prise de vue

- [Outil de calage Saint-Cyr](photomontage-outil-calage-saint-cyr.md) — solveur de pose par points cliqués validé ; altitude GPS ellipsoïdale, point bas à mesurer, OneDrive corrompt les gros fichiers régénérés
- [Page de calage : la position est toujours libre](photomontage-calage-page-position-libre.md) — le calage CDP de lointain.jpg a glissé de 83 m dans la pépinière et de 22,7° ; le soleil et l'ortho le réfutent en une minute
- [Focale et position degenerees au calage](photomontage-focale-position-degenerees.md) — 6 % de focale = 100 m de recul ; l'arbitre par profil d'elevation des boisements, et pourquoi Sarnois reste non tranche
- [Caler sur les eoliennes : le piege](photomontage-calage-sur-eoliennes.md) — un ajustement a 4 mats n'est PAS unique (498 quadruplets a moins de 3 px) et la validation visuelle est circulaire ; il faut une contrainte independante
- [Caler sur un objet proche](photomontage-caler-sur-objet-proche.md) — le bassin de Bray a tranche le cap a 3,1 px la ou les poteaux Enedis avaient echoue : bras de levier court, rectangle ajuste en forme, et on ne pointe jamais les bouts
- [Caler sur des lignes laisse glisser](photomontage-caler-sur-des-lignes-laisse-glisser.md) — les résidus ne voient pas le glissement le long des lignes ajustées ; il faut un point, et la focale se tranche au catalogue d'objectifs
- [Cap par repère lointain](photomontage-cap-par-repere-lointain.md) — une cheminée OSM à 3,6 km fixe le cap, la parallaxe des haies la position ; le TANGAGE se tranche au sol près du projet (sinon il flotte)
- [Deux lignes paralleles](photomontage-deux-lignes-paralleles.md) — crete et ligne d'eau se ressemblent en luminance, pas en verdeur ; un rms de 7,3 px sur la mauvaise ligne, et un profil d'incertitude a couloir mobile qui ne mesure plus rien
- [L'echelle, et le metre etalon](photomontage-echelle-metre-etalon.md) — un ouvrage au sol ne donne que hauteur/distance ; le grillage de site (1,80 m, poteaux a 2,50) leve l'echelle, et la cloture du PROJET n'est pas celle qu'on voit
- [Nord vrai, nord Lambert](photomontage-nord-vrai-nord-lambert.md) — cap Street View et azimut solaire sont VRAIS, la camera est en L93 : +0,75 deg en region Centre, et le depot ne convertit nulle part (SV_Sud : 10 px)
- [Recaler sur une capture calibrée](photomontage-la-voie-sous-la-camera.md) — une autre vue du même panorama donne cap, tangage et focale d'un coup ; et deux pièges : l'azimut lu dans l'herbe, le cran de zoom sur une bande rognée
- [Premier plan : hauteur, pas profondeur](photomontage-premier-plan-hauteur-pas-profondeur.md) — « trop proche » au premier plan se corrige par la hauteur d'œil (10,9 px/m à 74 m) et non par un recul (1 px pour 7 m)

## Captures Street View

- [Captures Street View](photomontage-captures-streetview.md) — camera a 2,5 m, focale indeterminable meme a deux captures, et le bootstrap qui ment
- [Focale Street View : un cran de zoom](photomontage-focale-streetview-cran-de-zoom.md) — une focale resolue doit tomber sur 90 ou 120 deg, un 120 deg rend la vue inutilisable, et la focale se deduit du VOLET mesure, pas du fichier
- [Soleil Street View : viser en l'air](photomontage-soleil-streetview-boule.md) — le disque est dans le panorama ; l'azimut sort à 0,29° près, l'élévation non : la poser sur la trajectoire du mois

## Relief : LiDAR HD et RGE ALTI

- [LiDAR HD : la profondeur de la photo](photomontage-lidar-hd-profondeur-photo.md) — WMS-R x-bil 0,5 m : calage controle a 1 px, premier plan par distance, buisson de l'enceinte separe du bois lointain ; objets minces et feuillus proches a reprendre a la main
- [RGE ALTI sous les tables](photomontage-rge-alti-sous-les-tables.md) — scene sans patch LiDAR : 2,9 m trop bas sur une carriere remblayee, tables enfoncees ; exporter sur le LiDAR
- [Le RGE ALTI interpole sur l'eau](photomontage-rge-alti-interpole-sur-l-eau.md) — il rabote la crete d'un bassin de 1,60 m ; choisir la reference loin de l'eau, et lire le signe : ecart en 1/d = hauteur d'oeil, ecart constant = tangage

## Scène : tables, clôture, ouvrages

- [Modules bifaciaux](photomontage-modules-bifaciaux.md) — tous les projets UNITe : le dos est du verre bleu foncé, pas un film clair ; à appliquer aux nouveaux montages, sans reprendre les livrés
- [Voir le dos des modules](photomontage-voir-le-dos-des-modules.md) — angle visée/normale > 90° et tables à 2,50–5,90 m au-dessus de l'œil : le montage sort en plan sombre, et ça se calcule avant le rendu
- [Un portail décroché de sa clôture](photomontage-portail-decroche-de-sa-cloture.md) — refusé sans un mot ; à La Bruère le côté de fermeture manquant (2,88/3,06 m, corrigé d5619a6) masquait l'écart amont de 0,55 m, encore hors tolérance ; le registre ne liste jamais les portails ; depuis 3923c5f toute la chaîne lit le drapeau `fermee`
- [Un ouvrage plat sur un terrain qui ne l'est pas](photomontage-un-ouvrage-plat-sur-un-terrain-qui-ne-l-est-pas.md) — 0,80 m de dénivelé sous la citerne : plateforme au niveau AMONT, avec talus, ET qui PERCE le capteur d'ombre — trois étages, trois symptômes
- [Un raccord regarde la voie](photomontage-un-raccord-regarde-la-voie.md) — le raccord pompier donne sur la piste, pas sur l'observateur : visible et inaccessible n'est pas un montage juste
- [Saint-Hilaire : bi-poteaux et bâtiments gardés](photomontage-saint-hilaire-bipoteaux-et-batiments.md) — la pose muette prenait monopieu en silence, et le plan ne dit rien des hangars que le CDP conserve
- [La bande clôture–tables](photomontage-bande-cloture-tables.md) — l'emprise + 6 m y laisse arbustes et objets devant un portail : les signaler, le CDP tranche au cas par cas ; un arbuste photo peut en être deux au LiDAR

## Rendu et matériaux

- [Resoudre une base par deux rendus](photomontage-resoudre-une-base-par-deux-rendus.md) — mesurer l'objet et non la bande, puis ajuster en lineaire : trois rendus au lieu de cinq a l'aveugle
- [Un reglage qui ne bouge pas la mesure](photomontage-reglage-qui-ne-bouge-pas.md) — si le balayage ne deplace rien, arreter de caler et peindre les materiaux en couleurs reperes pour voir ce qui est vraiment rendu
- [Regler la grandeur qui se voit](regler-la-grandeur-qui-se-voit.md) — pente vs amplitude, albedo vs apparence : trois defauts du meme genre en un jour, et le remede qui fabrique le symptome
- [Metallique sous ciel diffus](metallique-sous-ciel-diffus.md) — un miroir sans soleil rend noir en rasant : defaut paye trois fois (ferrure, acier, grillage), balayer tous les Metallic avant de rendre
- [Le calage module vaut pour une incidence](photomontage-calage-module-vaut-pour-une-incidence.md) — 78° donne 0,265 du ciel, 83,5° donne 0,442 ; recalage en trois rendus isolés
- [Compensations calibrées sans soleil](photomontage-compensations-calibrees-sans-soleil.md) — chroma, clarté ET reflet de bâche : trois réglages mesurés sans soleil, qui débordent dès qu'il y en a un
- [Le gain de feuillage ecrete](photomontage-gain-feuillage-ecrete.md) — au-dela de 87 de releve la haie perd sa teinte et ses cretes virent au blanc : « on dirait des gros moutons »
- [Brume : sRGB mesure, lineaire rendu](photomontage-brume-srgb-lineaire.md) — portee_m est LINEAIRE, se mesure avec brume.py et ne se convertit pas (x1,2 a x3) ; 130 m -> 300 m a Auzainvilliers ; borner par un objet sombre
- [Pas d'ombre, c'est un contre-jour](photomontage-pas-d-ombre-c-est-un-contre-jour.md) — un piquet a 15 m ne projette que 13 px quand le soleil est devant l'objectif ; l'azimut se lit sur le blanchiment du ciel

## Masques, premier plan, défrichement

- [Un masque, trois regles](photomontage-masque-trois-regles.md) — geometrie, vegetation basse PLAFONNEE, arbres designes et masques par leur feuillage ; et le piege d'echantillonnage du trait de cloture
- [Le tracé fait le premier plan](photomontage-le-trace-fait-le-premier-plan.md) — à 9 m de la limite, aucune ligne calculée ne sépare ; un tracé du CDP sert de masque de conservation ET d'occultation
- [Un poteau dans l'herbe est vert](photomontage-un-poteau-dans-l-herbe-est-vert.md) — effacer l'existant à démolir : la teinte ne trie pas (93,7 %), la forme oui, et un faux positif n'y coûte rien
- [Un trait plus large que la marge](photomontage-trait-plus-large-que-la-marge.md) — une figure de contrôle au crayon de 4 px sur une route de 7 px ne répond pas ; et un tracé à la main n'est pas une référence de mesure
- [Défricher : teinte + grain](photomontage-defricher-teinte-et-grain.md) — restituer derrière une végétation abattue : teinte multi-échelle + grain décalé constant ; motifs, miroir et Poisson échouent sur une grande zone
- [Défricher une masse, pas une frange](photomontage-defricher-une-masse-pas-une-frange.md) — prolonger_ciel explose sur 450 px ; defricher_pixel plus une seconde passe ancrée sur le ciel déjà réécrit
- [La Bruère : un site déjà boisé](photomontage-la-bruere-site-boise.md) — 86 % de l'enceinte sous le bois, le montage suppose un défrichement, et l'écran conservé décide du point de vue
- [Saint-Hilaire : la pepiniere est dans l'enceinte](photomontage-saint-hilaire-pepiniere-dans-enceinte.md) — serres, rangs et hangar de 104 m : le montage suppose leur demolition

## Journaux de projet (ce qui a été décidé, et pourquoi)

- [Bédarieux : Street View au dossier](photomontage-bedarieux.md) — complément cas par cas + pôle ENR ; captures 4/5 et 6 depuis la D908 AUTORISÉES au dossier par exception (crédit © Google) ; colline à deux paliers
- [Auzainvilliers : complements RD 18](photomontage-auzainvilliers-complements-rd18.md) — tirets dans le brouillard ; cloture a 2 m de l'enrobe (le 6bis la masquait) ; 12 v2 ; plan APS decale de 2,5 m au nord de l'ortho (recaler le PLAN) ; portail sur la barriere ; vue 19 recalee de 5,4 m
- [Rai : vue A depuis l'est](photomontage-rai-vues-a-b-est.md) — 1er calage faux (boussole) ; accord du ciel pixel par pixel ; plan du 25/11 : portail remis sur l'entree existante (plan a corriger), piste existante sans le mot, remise = zone libre, cone DP 6 a 302 faux
- [Montholon : la décharge en plateau](photomontage-montholon-decharge.md) — GPS iPhone ±116 m tranché par deux arbres isolés ; planches DP en SVG lues par PyMuPDF ; le plateau 15 m au-dessus de l'œil fait monter les rangées contre le ciel

## Travailler avec Claude Code sur ce dépôt

- [Blender et les chemins relatifs](blender-chemin-relatif-racine-disque.md) — un chemin de sortie relatif atterrit à la racine du disque, et Blender sort code 0
- [Worktree OneDrive : HTML réécrits](worktree-onedrive-sharepoint-html.md) — SharePoint change `_dlc_DocId` dans gabarit_vue.html et gabarits/calage.html : git status sale dès la création, ne pas les committer
- [Heredoc Bash long tronqué](bash-heredoc-long-truncation.md) — fichiers > 100 lignes : utiliser Write, pas un heredoc
- [Grep les mots du comportement change](grep-les-mots-du-comportement-change.md) — le remede mecanique a la prose devenue fausse ; la liste des termes cherches va au rapport
- [Un decompte est une consigne de recherche](un-decompte-est-une-consigne-de-recherche.md) — « une seule ligne vieillit » a borne le balayage et coute un defaut ; et on ne corrige pas un decompte par un decompte ; une liste nommee borne autant (13/11 : 3 lecteurs nommes, 6 trouves)
- [Une mesure en min cache un chemin](une-mesure-en-min-cache-un-chemin.md) — un observable min(points, profil) passe avec un seul chemin repare : asserter chaque chemin, un mutant par chemin
- [Harnais de mutation dans l arbre](harnais-de-mutation-dans-l-arbre.md) — git diff mente pendant qu il tourne, et une mutation qui ne mute rien rapporte SURVIT sans mesurer
