---
name: photomontage-un-ouvrage-plat-sur-un-terrain-qui-ne-l-est-pas
description: "une bâche posée sur UNE altitude sort à demi enterrée dès que le terrain penche ; il faut une plateforme nivelée, calée au niveau AMONT, avec son talus, ET qui PERCE le capteur d'ombre"
type: project
---

`geometrie_citerne` posait la bâche sur **une seule altitude**, celle du
centre, pendant que le capteur d'ombre suit le MNT. Sur une pente, le sol
remonte donc sur un flanc et redescend sur l'autre : l'ouvrage sort à demi
enterré d'un côté et flottant de l'autre.

Mesure du 25/10/2026, Saint-Hilaire citerne sud : **0,80 m de dénivelé sous une
empreinte de 8,1 × 7,4 m** — 9,4 % — pour une bâche de 1,50 m de haut. Soit
0,4 m enterré côté haut. Le chef de projet l'a relevé **deux fois** : « la
citerne semble comme semi-enterrée », puis « pas entièrement sur sa
plateforme ».

**Why:** l'erreur n'est pas dans le matériau ni dans le profil — le méridien
donne bien un pain et non une lentille (rayon à 0,994 dès 0,25 m de hauteur).
Elle est dans l'ASSISE. J'ai perdu un tour à chercher le défaut dans le reflet
et dans le relief avant de mesurer le terrain.

**How to apply:** `exporter_equipements.niveau_plateforme` rend l'altitude
moyenne de l'emprise élargie, ou None si le dénivelé reste sous 0,25 m — les
sites plats gardent la dalle au terrain naturel et les montages livrés ne
bougent pas. `_plateforme_nivelee` ajoute **le talus**, à 1,5 pour 1 : une
dalle horizontale posée seule sur une pente flotte du côté bas, et c'est
exactement ce qui se lisait comme « pas entièrement sur sa plateforme ». La
membrane ET ses accessoires prennent ce niveau.

⚠️ Le commentaire qui écartait la plateforme — « le plan n'en dessine pas, et
l'emprise ne repose qu'à 6 % sur les surfaces dures » — est vrai d'un site
plat. Sous 9 % de pente on nivelle, le plan le dessine ou non.

⚠️ **ET IL A FALLU TROIS ÉTAGES, DANS CET ORDRE.** Chacun a produit son
propre symptôme, et le suivant ne se voyait qu'une fois le précédent corrigé :

1. **Pas de plateforme du tout** → « semble comme semi-enterrée ».
2. **Plateforme calée à la MOYENNE** → excavée de 1,04 m côté amont, et comme
   l'observateur est de ce côté-là, la crête du déblai passe devant le pied.
   Le terrain coupait le rayon dès 16,6 m et la grave s'arrêtait net à v = 312
   quand la dalle se projette jusqu'à 351. → « toujours à moitié enterrée ».
   Une plateforme de citerne DRAINE : elle se cale au bord amont (95e centile),
   le reste est du remblai.
3. **Plateforme qui ne perce pas le capteur d'ombre** → le capteur suit le MNT,
   donc il traverse la dalle côté amont et laisse un vide côté aval. La dalle
   sortait en coin qui se pince et la bâche « semble léviter au dessus du sol,
   et la forme de sa plateforme est étrange, pas du tout rectangulaire ».
   **Une plateforme nivelée est une surface DURE** : le terrain naturel
   n'existe plus dessous. `ouvrages_techniques._polygones_durs(..., sol=)` y
   ajoute son contour de pied de talus. ⚠️ La couche SDIS écarte la bâche des
   surfaces dures — « la bâche est un volume » — et c'est vrai du VOLUME, pas
   de sa plateforme.

4. **Plateforme qui déborde de l'enceinte** → à Saint-Hilaire la citerne sud
   n'est qu'à **1,79 m** de la clôture : à 2,00 m de marge, 11 m² de dalle et
   de talus (6 %) passaient de l'autre côté du grillage. La dalle filait alors
   vers l'observateur **sous** la clôture et y perdait sa référence au sol →
   « elle semble toujours voler au dessus de la plateforme ». On **rabote la
   marge** (`marge_admissible`) plutôt que de découper la dalle : un rectangle
   raboté reste un rectangle, une dalle coupée par la limite ne l'est plus.
   Ici 2,00 → **0,50 m**. ⚠️ Et si même le minimum déborde, le dire : c'est au
   plan d'être repris.

C'est le défaut déjà payé sur le local technique de Sarnois, où le capteur
enfoncé de 0,20 m le faisait « léviter » : la séparation se fait **EN PLAN**,
jamais en hauteur (`trous` dans `capteur_ombre`).

5. **La dalle recevait `zsol` au lieu de `niveau`** → elle se posait **0,52 m
   SOUS la membrane**, qui est à `niveau`. La bâche flottait au-dessus de sa
   propre plateforme et on voyait dessous. Troisième « elle lévite », et le
   seul des trois qui était vrai.

⚠️⚠️ **UN ÉCART D'IMAGE NE PROUVE PAS UN CONTACT, SEULE L'ALTITUDE LE FAIT.**
C'est ce qui m'a fait passer à côté pendant deux tours. J'avais mesuré l'écart
entre le dernier pixel de bâche et le premier pixel de dalle : **1 px médian**
sur 243 colonnes, et j'en avais conclu au contact. Il ne prouvait que leur
succession à l'écran. Ce qui l'a révélé, c'est le **z-buffer** : sous le bord
avant de la bâche, à 23,3 m, la dalle apparaissait à **26,6 m** — on regardait
3,3 m sous l'ouvrage, soit 0,70 m de vide. Quand on soupçonne une lévitation,
comparer les DISTANCES des deux surfaces, jamais leur voisinage en pixels.

⚠️ **CE QUI N'ÉTAIT PAS EN CAUSE**, pour ne pas y revenir : le soleil n'est pas
inversé — l'ombre d'un piquet part bien vers la gauche, comme l'azimut 161°
l'exige ; le bump du fronçage ne déplaçait pas la mesure ; et la clôture du
projet, à 1,79 m, ne projetait pas la bande (rendu sans elle, elle reste).

Même famille que [regler-la-grandeur-qui-se-voit](regler-la-grandeur-qui-se-voit.md) : le symptôme était dans
l'apparence, la cause dans la géométrie.
