---
name: photomontage-masque-trois-regles
description: "Un masque de premier plan obeit a TROIS regles distinctes — geometrie sous la cloture, vegetation basse PLAFONNEE, arbres designes et masques par leur feuillage — et aucune ne se deduit des autres"
type: feedback
---

A Rai, quatre allers-retours avec le chef de projet pour un seul masque. Les
quatre defauts etaient distincts, et chacun suffisait a ruiner le montage.

**1. ECHANTILLONNAGE DU TRAIT DE CLOTURE.** Le bord PROCHE de l'enceinte ne
fait qu'une centaine de metres sur 753 de perimetre, mais il occupe toute la
largeur de l'image. A 24 000 echantillons il en tombe **0,8 par colonne** :
une colonne sur cinq n'en recoit aucun, son maximum devient celui du bord
LOINTAIN — 200 px plus haut — et l'interpolation propage le trou. Toute la
prairie a implanter basculait au premier plan. Il faut ~4 echantillons par
colonne au plus pres : ici 240 000, soit 3 mm.

**2. `binary_fill_holes` SUR LE MASQUE ENTIER.** Il bouche toute ouverture
CERNEE par du premier plan — or une trouee entre deux buissons en est une par
definition, et c'est justement ce par quoi on voit l'ouvrage. Mesure : 65 a
85 % de rendu sous la trouee, masquee a 100 %.

**3. LA VEGETATION BASSE DOIT ETRE PLAFONNEE.** Laissee libre, une croissance
par le sombre depuis le trait monte jusqu'a avaler le grillage et la piste
derriere — 92 a 98 % du rendu masque. Le plafond se calcule : 1,5 m a 50 m
font 110 px. Elle ne doit cacher que le PIED de la cloture.

**4. LES ARBRES SE DESIGNENT, ILS NE SE DEDUISENT PAS.** Au-dessus du trait,
TOUT SE TOUCHE : le bois du fond rejoint les buissons par la prairie, et
n'importe quelle connexite rend une masse unique d'un bord a l'autre. La
hauteur ne separe pas non plus — le bois du fond a 400 m culmine PLUS HAUT
dans l'image que l'arbuste du premier plan. Seule la connaissance du terrain
tranche : « a gauche du premier arbuste, seul l'arbre est un masque ». On
inscrit donc les colonnes.

**Why:** ces quatre regles portent sur des objets de natures differentes —
une geometrie, une topologie, une hauteur physique, une designation humaine.
Les traiter par un seul critere de segmentation ne peut pas marcher.

**5. UN MASQUE DE BRANCHAGE N'EST PAS BINAIRE.** Un arbre ne cache pas, il
TAMISE : entre les feuilles passent des dizaines de percees de quelques
pixels, et aucun seuil ne les decoupe proprement. Decoupe franche, le montage
sort avec des marches rectangulaires au bord des houppiers — aussi voyantes
que le defaut qu'on corrige. On rend donc un MATTE CONTINU, la clarte du
pixel donnant l'opacite du feuillage : plein a 70 de luminance, transparent a
132. A Rai, 5 % du cadre finit en demi-teinte, et c'est ce qui fait la
difference entre un collage et un montage.

⚠️ **Et tout bord de masque se fond** : les colonnes d'arbre sur 45 px, le
plafond de la vegetation basse sur 25. Un plafond est une convention, pas une
arete.

⚠️ **La part cachee se compte alors en OPACITE, pas en pixels** : un
branchage a demi transparent cache la moitie de ce qu'il couvre.

**How to apply:**
- ⚠️ **dans les colonnes d'arbre, masquer le FEUILLAGE et non la silhouette**
  (luminance < ~104, fermeture de 7 px). Un remplissage par colonne, meme
  tolerant, referme les trouees : « mon trait initial n'est la que pour te
  guider, ce n'est pas une coupe franche » ;
- mesurer la part CACHEE du rendu par bande de colonnes : c'est le chiffre
  qui revele le defaut avant que le chef de projet ne le voie ;
- et se rappeler que le premier plan se juge sur le MONTAGE, pas sur le
  masque : 81 % de rendu cache au depart, 58 % a l'arrivee.

Voir aussi [photomontage-le-trace-fait-le-premier-plan](photomontage-le-trace-fait-le-premier-plan.md) et
[photomontage-defricher-une-masse-pas-une-frange](photomontage-defricher-une-masse-pas-une-frange.md).
