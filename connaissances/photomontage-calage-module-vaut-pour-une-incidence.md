---
name: photomontage-calage-module-vaut-pour-une-incidence
description: "le module_base calé à 78° rend 0,442 du ciel à 83,5° au lieu de 0,266 ; le recalage tient en trois rendus isolés"
type: project
---

`blender_rendu.materiaux` le dit déjà de lui-même — « le calage est donc
valable pour cette géométrie ; une vue plus de face demanderait de le
refaire » — mais la portée est plus étroite qu'elle n'en a l'air : **six
degrés et demi d'incidence suffisent**.

Mesure du 23/10/2026, Saint-Hilaire. Le défaut `module_base = [58, 68, 102]`
est calé à 78° d'incidence (P02) et y rend 0,265 du ciel. Sur SV_Sud, qui
regarde les faces avant à **83,5°** de leur normale, le même matériau rend
**0,442** du ciel et sort bleu (teinte 1,30 au bleu pour 0,87 attendu) : le
verre renvoie beaucoup plus de ciel dès qu'on rase. La nappe lisait « rendu »
au lieu de photographique.

**Recalage en trois rendus** (`seulement: ["module", "cadre"]`, mesurés sur les
pixels de module de la carte des matériaux, érodés de 2 px) :
`rendu = pente × albédo + additif` est **linéaire en albédo**, donc deux bases
écartées — [58, 68, 102] et [18, 18, 18] — donnent pente [1,232 / 1,331 /
1,323] et additif [0,0142 / 0,0186 / 0,0200], et la cible se résout d'un trait.
Un pas de raffinement a suffi : `module_base = [32,0 / 31,6 / 15,7]` rend
**0,2669** pour 0,2659 visé, teinte [1,004 / 1,086 / 0,910].

**Why:** l'additif — le ciel que le verre renvoie — vaut la moitié du signal à
cette incidence. La base n'est donc pas un albédo mais sa compensation, et elle
ne vaut que pour cette géométrie.

**How to apply:** calculer l'angle normale/(module→caméra) AVANT le rendu
(l'export le fait déjà) ; au-delà de ~80°, prévoir un recalage. L'écrire dans
la pose (`materiaux: {"module_base": [...]}`), jamais dans les constantes.
Méthode : [photomontage-resoudre-une-base-par-deux-rendus](photomontage-resoudre-une-base-par-deux-rendus.md). Mesurer les
modules eux-mêmes, pas la bande : `charte_rendu` appelle « panneaux » tout ce
qui est assombri et sous 0,58 du ciel, ce qui attrapait ici le SOL (médiane
68/74/44, olive) tant que les panneaux étaient trop clairs.
