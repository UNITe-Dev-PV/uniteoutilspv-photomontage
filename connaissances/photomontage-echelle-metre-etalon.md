---
name: photomontage-echelle-metre-etalon
description: "Un objet au sol ne donne que le RAPPORT hauteur d'oeil / distance ; il faut un objet de hauteur normalisee — un grillage de site — pour lever l'echelle"
type: feedback
---

Caler sur un ouvrage au sol donne le cap et le tangage, mais **pas la hauteur
de l'oeil** : seul le RAPPORT hauteur/distance se mesure. A Bray-Saint-Aignan
le 11/10/2026, l'ajustement sur la crete du bassin rendait **exactement** le
meme residu — 3,06 px — pour un oeil a 4,0, 5,0 et 6,0 m, la camera glissant
de 30 m en meme temps. Degenerescence d'echelle pure, que rien dans l'image ne
signale.

**CE QUI SURVIT A LA DEGENERESCENCE, ET CE QUI N'Y SURVIT PAS.** Le long de la
famille, le cap restait 327,47 / 327,47 / 327,79 et le tangage -1,20 / -1,20 /
-1,27. Le CAP et le TANGAGE sont donc acquis des qu'on a l'ouvrage ; seule la
HAUTEUR reste ouverte. Ne pas tout rejouer pour ca.

**LE GRILLAGE DE SITE EST UN METRE ETALON.** Sa hauteur est normalisee (1,80
ou 2,00 m) et ses poteaux sont a 2,50 m. Trois mesures, trois verifications
croisees :
    d = f * H / hauteur_apparente        oeil = (v_pied - v_horizon) * d / f
    entraxe_reel = entraxe_px * d / f
A Bray, 7 poteaux mesures : hauteur apparente 59 px, entraxe 81 px.
  H = 1,80 -> grillage a  92,4 m, oeil 5,98 m, entraxe 2,47 m ✓, et le bassin
              place alors son angle W a 87 m contre 86,9 m a l'EXIF ✓
  H = 2,00 -> 102,7 m, oeil 6,65 m, entraxe 2,75 m, angle W a 96 m ✗
L'entraxe tranche entre les deux hauteurs, et le GPS confirme.

⚠️ **ET LA CLOTURE DU PROJET N'EST PAS CELLE QU'ON VOIT.** Elle n'est pas
construite — c'est un ouvrage a batir, donne en 2D par le contrat. A Bray, le
grillage visible DESCEND vers la droite (il se rapproche) quand le trace du
contrat s'eloigne de 92 a 114 m : ce sont deux objets differents. Le grillage
reel sert quand meme, comme etalon, pas comme repere au sol.

**Why:** sans cela on prend la hauteur d'oeil par defaut (1,60 m) et tout le
vertical du montage est faux d'un facteur quatre.

**How to apply:** apres [photomontage-caler-sur-objet-proche](photomontage-caler-sur-objet-proche.md), balayer la
hauteur d'oeil A POSITION LIBRE et regarder si le residu bouge. S'il ne bouge
pas, chercher dans l'image un ouvrage de hauteur normalisee. Verifier aussi le
RGE ALTI contre les z du DXF : a Bray il s'accordait a 0,26 m pres sur le parc
mais etait faux de 5,6 m sous le point de vue, pose sur un merlon qu'il ne
porte pas (voir [photomontage-dxf-fait-foi](photomontage-dxf-fait-foi.md)).

**LE CONTROLE QUI COUTE UNE MINUTE : L'HORIZON DOIT COUPER LES BOIS.** Un
horizon pose sur la CIME d'un boisement lointain est presque toujours faux —
des arbres de 15 a 20 m a 500 m depassent l'oeil de plusieurs metres et le
franchissent donc largement. A Bray il les rasait, et le chef de projet l'a vu
avant moi. Verification faite, c'etait juste cette fois : l'oeil est sur un
merlon a 136,88 m, le pays alentour a 127, et 16 m d'arbre ne depassent que de
6,4 m, soit 0,67 deg — la cime mesuree tombe a v 1403-1432 pour un horizon a
1446, qui coupe donc le bois a 40 % de sa hauteur. Mais la question valait
d'etre posee : c'est le seul controle du vertical qui ne demande ni ortho ni
modele, juste de regarder ou passe la ligne.
