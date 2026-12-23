---
name: photomontage-auzainvilliers-complements-rd18
description: "Auzainvilliers (88), complements DP6 : tirets d'axe de la RD 18 dans le brouillard ; cloture du plan a 2 m de l'enrobe DEVANT la haie (le 6bis la masquait) ; vue 12 v2 (brouillard 300 m lineaire, RAL 6005) ; vue 19 recalee, talus = rebord d'un plateau a +3 m"
type: project
---

Demande de complements DP6 (instructeur) : « une seule insertion, devant l'acces
du site » ne suffit pas, il veut PLUSIEURS insertions depuis la RD 18 montrant
les mesures paysageres de la notice (haies conservees + haie creee au PDL, 14 m).
Le DP6 depose ETAIT la capture Street View n°6bis (985 x 675) : a ne pas reconduire
(regle : Street View jamais au DP) et les arbustes qu'elle montre ont ete recepes.
Photos du photographe du 10/11/2026 (Galaxy S25, 23 mm, EXIF complet, GPS fige
sur plusieurs vues) dans `projets/88. Auzainvilliers/complements/` ; contrat
copie depuis `PHOM/Contact` (sic) vers `contrat/PV-Auzainvilliers-(88)/`.
Choix de la CDP : 4/5, 12, 15 et 17, 19 ou 20.

Ce qui a servi :
- **Brouillard : on cale sur la CHAUSSEE.** Tirets d'axe releves sur l'ortho
  (T3 : 3 m / pas 4,32 m), regularises en grille ; bouts = points au sol au MNT
  LiDAR. Vue 12 : 3,7 px. Mais la PERIODE laisse 4 solutions a 4,3 m : tranchee
  par l'horizon LiDAR des arbres proches (seule E 913 537 reproduit arbre / trouee /
  bois lointain), la taille de la voiture (28 m) et le GPS des photos voisines.
- **Dans le virage du PDL l'axe est discontinu** : les tirets interpoles y sont
  faux. Caler sur les BALISES J6 blanches (sorties de l'ortho, pas irregulier).
- **Le MNS LiDAR n'a pas les arbustes du talus** (recepes/repousses) : la
  vegetation proche se reconnait sombre sur brouillard et se pose sur le haut du
  talus (`az_monter`). Voiture detouree a la main.
- **Composer en DEUX passes** (fond / grillage+menuiserie) : en une passe le
  z-buffer prend la cloture ajouree et les tables vues au travers echappent au masque.
- **Terrain de scene = MNT LiDAR 1 m** (patch de `terrain.charger_mnt`) : la
  cloture est dans le fosse, le RGE ALTI 5 m l'aurait fait flotter.
- Brouillard : **300 m en lumiere LINEAIRE** (25/11), pas 130 m : les 130 m etaient mesures en sRGB et
  blanchissaient portail et local (voir [photomontage-brume-srgb-lineaire](photomontage-brume-srgb-lineaire.md)). Air (200,211,220).

**Vue 19 : le calage du 12/11 etait FAUX de 5,4 m le long de la route.** La
detection prenait le bas de la bande grise pour la tete des balises (201 px au lieu
de 320) et l'ortho n'en porte que 7 quand la photo en montre 9. Recale le 25/11
(`az_caler19.py` : balises tete + pied, abscisse libre sur le bord sud) :
E 913 725,5 N 6 797 373,0 cap 133,8 ; 5 balises tombent a 1 m de l'ortho, et la
lisiere LiDAR colle (l'ancien la decalait de ~80 px). Consequence : le PDL est
ENTIEREMENT dans le cadre (u 2430-3800), la haie ouest et la cloture passent au
premier plan a droite (4-8 m).
**Le « gros talus » n'est pas un merlon** : route 340,7, fosse 340,1, puis rebord
d'un plateau a 343,2-343,4 ; le PDL du plan est pose SUR le rebord. Hypothese
soumise au CDP le 25/11 (`az_pdl19.py`, `AUZ_vue19_analyse_renfoncement.jpg`) :
renfoncement 17,8 m (encoche 13,6 + 2 m de chaque cote), fond au bord de chaussee
+10 cm, PDL descendu au fond, deblai 3/2, ~320 m3. **REFUSE par le CDP (25/11)** :
« PDL sur le plateau avec des marches pour Enedis, deja fait sur un projet construit ;
creuser le plateau serait tres cher ». Retenu (`az_scene19.py`) : fond en grave au
niveau route jusqu'au fond de l'aire (t 9,2), talus 1/1 enherbe, PDL sur plateforme a
342,6 (terrain sous sa face avant), escalier beton 12 marches devant la porte, et le
PDL RETOURNE de 180 deg (le modele generique met la porte cote site).

**Cloture derriere la haie (CDP, 25/11)** pour la 12 et le 6bis : a l'est du portail
elle suit la piste existante a 1 m cote route (`az_cloture.py`), retour le long de la
piste d'entree, portail inchange ; a l'ouest le plan est deja derriere la haie.
6bis refait en v12 avec le masque exact de la v11 (fichiers d'octobre retrouves dans
l'ancien scratchpad `C--Users-...-photomontage/5a83bfc1.../scratchpad` :
violet_montage.npy, loin.npy, profondeur.npy, masque_final.npy). Vues proposees au CDP : face au PDL depuis l'accotement cote
bois (~17 m), et en approche depuis l'ouest (~45 m). Vue 12 livree le 12/11/2026, v2 le 25/11
(v1 archivee `montages/v1_2026-11-12`), 15/17/04 en attente de la decision sur la cloture.

Vue 12 v2 : `ral_menuiserie` 6005 (portail ET portes du local, la notice DP11 ne
donne de RAL qu'aux batiments techniques). Positions verifiees au plan ET sur la
barriere existante triangulee depuis 6bis et 12 : coherentes. Le montage 6bis du
06/10 (Street View, concertation) etait en 6003 (avant lecture de la notice) et
**masquait la cloture du bord de route** derriere ses masques de premier plan
alors que la scene la contenait (`AUZ_6bis_cloture_manquante.jpg`).

A remonter au CDP : **la cloture du plan longe la RD 18 a ~2 m de l'enrobe**
(de l'entree au PDL), DEVANT le talus et la haie — visible partout, contrairement
a la notice ; tables a 13-25 m de la cloture. Materiaux valides le 06/10 (vue 6) :
grillage a moutons 150 mm, fil 6 mm, (74,78,73), poteaux bois.
Voir [photomontage-captures-streetview](photomontage-captures-streetview.md), [photomontage-bande-cloture-tables](photomontage-bande-cloture-tables.md).

**PLAN DECALE DE 2,5 M AU NORD (25/11)** : la piste existante du plan, decalee de
(0 ; -2,5 m), recouvre 61 % de sable de l'ortho IGN contre 32 % sans (meme resultat
a l'ouest, au milieu, a l'est). Les photos sont calees sur l'ortho/LiDAR : c'est le
PLAN qu'on recale (`az_cloture.recaler_plan`). Effet : le portail du plan tombait
1,9 m devant la barriere, la cloture « derriere la haie » passait dans la haie. Le CDP
voulait le portail SUR la barriere (triangulee 6bis x 12, `az_cloture.BARRIERE`),
barriere effacee (`12_sans_barriere.png`), cloture 0,5 m au nord de la piste recalee.
Teintes trop pales sous brouillard : bois de poteau `bois_rgb` (cle ajoutee a
blender_rendu), fil plus sombre, brouillard 500 m (haies sombres a 25-30 m de la photo).
PDL recale : face avant a 9,6 m du bord de chaussee, 2,7 m au-dessus du fond du
renfoncement (`AUZ_vue19_plan_recale.jpg`) — raccord a trancher par le CDP.

**Essais sur captures Street View (25/11, demande du CDP pour juger si le photographe doit
refaire les photos par temps clair)** : `photo_SV_entree.png`, `photo_SV_PDL.png`,
planches `AUZ_SV_*_planche_essai.jpg`. Concertation seulement, credit (c) Google.
- Barriere de l'entree RE-TRIANGULEE sur 3 vues (12, 6bis, SV entree) : la 2-vues
  etait circulaire, fleche 2,3 m trop courte (`az_cloture.BARRIERE`).
- Focale des deux captures : 659-661 px (meme cran « 75y ») ; le cap et le tangage du
  lien Google ne valent pas pour la capture (cadrage d'ecran) : 105,89t = 15,9 deg vers
  le HAUT, mais cap reel 274 deg grille pour 264,6 annonce.
- Cote PDL : camera sous un houppier -> rayons LiDAR a partir de 4 m ; volume deblaye
  libere du masque photo (`sv_composer.composer(deblai=...)`) sinon le talus cache tout.
- Hypotheses montees par defaut, a confirmer : raccord aire/plateau en talus 1/1 (l'autre
  option : soutenement), haies a 2 m, escalier 15 marches.

**Essais v2 (25/11 soir), retours du CDP** :
- entree : « toute la vegetation au milieu de la parcelle saute » -> defrichement LiDAR
  (1er obstacle dans l'enceinte a > 4 m de la cloture), rayon relance : ciel derriere ->
  modele local + grain du ciel ; bois hors site derriere -> photo GARDEE comme fond (une
  texture recopiee du bois voisin faisait un rideau a motifs) ; profondeur imposee pour que
  les tables passent devant. Depuis la route, seule la 1re rangee apparait (le terrain cache
  les suivantes). Cloture : le sommet du virage tombait SUR la piste -> elle suit le bord de
  la piste a 1 m (`az_cloture.nouveau_trace`).
- PDL : capture REDRESSEE (voiture Street View en devers, 5,8 deg ; poteaux J6 penches a
  gauche), PDL recule de 4 m, escalier ENTAILLE dans le talus (sinon enterre sous le 1/1),
  `fondu` de la grave = TRANSPARENCE (1 = invisible), capteur d'ombre perce sous le
  terrassement, la chaussee de la photo prime sur le rendu.

**25/11 nuit — v15 (6bis), 12 v5, essais SV v3** : defrichement generique `defrich_vue.py`
(rayons LiDAR, enceinte - 4 m ; ciel : modele / miroir / inpaint selon le ciel ; bois hors
site : blocs donneurs). Pieges : ne remettre du ciel que si le 1er obstacle de la colonne est
la vegetation a defricher (sinon on efface un arbre conserve) ; le BAS de la bande ne doit pas
nourrir l'inpainting. Sur la 12 (photo du 10/11) les coniferes du centre, encore au LiDAR,
sont DEJA abattus (71 % de brouillard a leur place, grumes au sol) : rien a defricher.

**27/11 — v6, deux lecons.** (1) PDL : `RECUL_PDL` (25/11) ne deplacait que plateforme, terrassement et cloture
(`A.PDL`) ; l'OBJET poste, lu au contrat, restait a mi-talus AU-DESSUS de l'escalier, non retourne (la porte « s 6,1 »
etait le centre par defaut). Corrige par `sv_scene_pdl.reculer_pdl_du_plan` ; verifier la silhouette RENDUE (carte des
materiaux) contre la geometrie voulue, jamais le seul journal. Depuis la route l'oeil est 1 m SOUS le plateau : le
palier de 3 m est invisible, la crete cache le pied du poste. CDP : cloture EN AVANT, haies DERRIERE et haut sur le
talus (masque) — l'inverse du 25/11. (2) Entree : les tables sont sur le boisement central, mais la camera au ras du
sol tasse tout le champ de tables (50-170 m) en 30-40 px ; le reste est le paysage AU-DELA. Reprise du debut
(`sv_entree_v6.py`) : ciel + UNE lisiere de vrai bois jusqu'aux tables, sans prairie ni touffes conservees au milieu.

**27/11 — v9 = la V7 retouchee** (« repars de la version precedente » visait la v7 annotee, pas la v8 livree
juste avant : demander laquelle quand ce n'est pas dit). La v8 est abandonnee. **Methode : quand le CDP entoure des zones, RETOUCHER L'IMAGE LIVREE en local** (`sve_retouche_v9.py`,
0 pixel modifie hors zones) au lieu de relancer la chaine, qui deplace tout le reste. Surepaisseurs sur des barreaux :
median VERTICAL dans une bande, en ne gardant que l'eclaircissement. Pied de bois sur une butte : crete prolongeant le
haut des tables, bois copie des colonnes voisines, butte reelle decalee vers le haut.

**27/11 — PDL : talus enherbe 1/1 RETENU par le CDP** (pas de mur de soutenement). Entree v8 : les « fers de lance »
dans le portail etaient l'OMBRE PORTEE des barreaux (capteur d'ombre : pixels sans materiau, NOIRS a alpha partiel)
— retirer seulement les noirs, la carte des materiaux rate les barreaux fins. Sous la crete, le vrai sol de la photo
prolonge en miroir (teinte ramenee a la prairie si c'est de la grave), crete irreguliere DEVANT le pied du bois
voile : sinon « le bois passe devant la butte ». Le sol du site rendu (herbe unie) est masque dans la zone defrichee.

**27/11 soir — v7.** Le modele de poste pose DEJA ses portes sur la face qui regarde l'oeil : le retourner
(`tourner_pdl`, 25/11) les envoyait cote site et l'escalier montait vers une facade aveugle. Plus de retournement ;
escalier sur la porte s 7,9 (portes en s 3,5 et 7,9, lues sur les `creux` de la face route). Main courante en UNE
barre (12 paliers = « marches fantomes »). Ligne de rive blanche 20 cm sur le bord reel de l'enrobe. Ne forcer
l'opacite du terrain refait qu'au-dessus de alpha 0,5 (les ombres, alpha 0,1, sortaient en tache noire). Entree :
fleche de barriere en miroir VERTICAL (la recopie de motifs tirait de la grave sur l'herbe) ; bois sans voile, gain
de teinte cale sur le bois reel de chaque cote ; vegetation POREUSE pour la passe de cloture (`poreux`).

**27/11 — captures Street View v4 (concertation)** : `AUZ_SV_entree_planche_v4.jpg`, `AUZ_SV_PDL_planche_v4.jpg`
(montages + copie PHOM). Barriere effacee par recopie de motifs (`sv_effacer_barriere.py`), defrichement
refait en teinte + grain (`sv_defricher_motifs.defricher_lisse`, voir [photomontage-defricher-teinte-et-grain](photomontage-defricher-teinte-et-grain.md)).
PDL : les grands arbres du fond SONT dans l'enceinte (95-360 m le long des rayons) mais plus hauts sur la
photo que dans le LiDAR ; zone limitee a u 250-548 pour garder le grand arbre ; la photo ne passe jamais
devant les materiaux du poste (talus refait). Entree : on voit le DOS des rangees par en dessous, d'ou
le bandeau sombre (bifacial). En suspens : haie creee « en boule » devant le PDL, talus 1/1 ou mur.
