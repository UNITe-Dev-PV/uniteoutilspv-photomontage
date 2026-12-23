---
name: photomontage-defricher-teinte-et-grain
description: "Restituer ce qu'il y a derriere une vegetation abattue : separer TEINTE (moyenne ponderee multi-echelle du reel voisin) et GRAIN (passe-bande decale d'une hauteur constante) ; recopie de motifs, miroir et Poisson ont echoue sur 600 x 120 px"
type: feedback
---

Auzainvilliers, captures Street View, 27/11/2026 : le CDP voulait des montages « propres » pour la
concertation ; la v3 avait des coutures verticales, un ciel pale en bande et un bois « en colonnes ».

Ce qui a ECHOUE sur une zone defrichee de ~600 x 120 px (ciel + lisiere lointaine + sol du site) :
- recopie de motifs (Criminisi) : sur une grande zone, le bord connu ne guide pas — blocs de ciel blanc
  au milieu du bois, taches sombres dans le ciel ;
- bois donneur repete en miroir : la symetrie se voit ; un calage vertical PAR COLONNE fait des rayures
  ou des chevrons (tout decalage qui varie d'une colonne a l'autre en fait) ;
- fusion de Poisson (cv2.seamlessClone) : elle tire la teinte des arbres CONSERVES qui bordent la zone
  dans le ciel refait (bande grise) ;
- recopier le ciel d'au-dessus : il est plus nuageux, plus blanc, et dessine la forme des cimes ;
- comprimer le rideau abattu : les cimes s'etirent en flammes.

Ce qui MARCHE (`sv_defricher_motifs.defricher_lisse`) : TEINTE = moyenne ponderee gaussienne du reel
voisin, MULTI-ECHELLE (16 px pres du reel, 40/100/250 px au-dela — sinon noir a 100 px du ciel) ; bois =
interpolation HORIZONTALE entre les bois reels de gauche et de droite ; GRAIN = passe-bande (sigma 8
pour le ciel, 2,5 pour le bois) decale d'une hauteur CONSTANTE ; lisiere = ligne LiDAR lissee (sigma 9,
sinon dents de scie) + bruit fin. Ciel de reference : erode, et seuil de luminance PAR PHOTO (185 ciel
couvert, 120 ciel bleu). Les cimes de la photo depassent celles du LiDAR (pousse) : etendre le trou a la
silhouette photo robuste, plus les pointes isolees. Aux bords : fondu 12 px, ou lisiere de feuillage
irreguliere ; ne PAS raccorder la lisiere a des voisins hauts (vallee en V au PDL).

Petits objets (barriere, poteaux) : la recopie de motifs, elle, est la bonne (`inpaint_motifs.remplir`,
carreaux 9 px, fenetre 60) — a condition de masquer la VRAIE structure (traces + couleur dans une boite),
pas un rectangle ; le fondu gauche-droite fait des boites des que le fond change (grave / herbe).

**Mise a jour (2e retour CDP, 27/11) : la lisiere en « teinte + grain » faisait FEUTRE (« completement
ratee »).** Ce qui marche pour le BOIS : de vraies bandes de bois de la MEME photo, a la meme distance LiDAR
(190-200 m contre 220 m vises), alternees endroit/miroir en fondu de 30 px (`bande_bois`), calees sur la
ligne LiDAR ; trouees de ciel sous les cimes bouchees ; sources recadrees AVANT le sol (sinon ligne sombre)
et sans arbre isole voisin (sinon fantomes aux raccords). Sous la bande : prairie teinte + bruit 2 echelles
(des tuiles miroir 2D font un kaleidoscope). Le grain du ciel se prend sur un ciel ERODE de 8 px.

**Why:** on a perdu cinq iterations a changer de methode ; c'est la separation teinte / grain qui a tranche.
**How to apply:** pour tout defrichement de vue (Saint-Hilaire, La Bruere...), partir de `defricher_lisse`
et regarder a l'echelle 1, pas seulement au zoom x2 qui exagere. Voir
[photomontage-defricher-une-masse-pas-une-frange](photomontage-defricher-une-masse-pas-une-frange.md), [photomontage-auzainvilliers-complements-rd18](photomontage-auzainvilliers-complements-rd18.md).
