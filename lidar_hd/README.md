# `lidar_hd` — caler et composer une vue sans EXIF sur le LiDAR HD de l'IGN

Pour les photos dont on ne sait **ni la focale, ni la position exacte, ni le cap** : captures
Street View, photos extraites d'un rapport, photos recadrées. Le LiDAR HD (MNS = premier obstacle,
MNT = sol nu, à 0,5 m, gratuit et sans clé) remplace ce qui manque, à trois étapes :

| étape | ce que le LiDAR apporte | module |
|---|---|---|
| calage | la silhouette de l'horizon et des haies, à comparer au ciel de la photo | `calage_ciel` |
| scène | un sol juste sous les tables (le RGE ALTI peut être faux de plusieurs mètres) | `scene` |
| composition | la profondeur de CHAQUE pixel de la photo : qui passe devant le projet | `composer` |

Les photos de téléphone **avec EXIF** se calent plutôt par la page de points cliqués
(`preparer_calage.py`, voir le README principal). Les deux voies se rejoignent à la pose JSON.

Tout a été validé sur Bédarieux (34, déc. 2026) : la chaîne ci-dessous, rejouée avec ces
modules, redonne **au pixel près** l'image livrée de la vue 4.

---

## 0. Récupérer le relief

```bash
python -m lidar_hd.telecharger bed --bbox 713300 6278400 714200 6279300   # PRES 0,5 m + LOIN 4 m
```

La boîte PRES doit contenir **tous les points de vue et tout le site**. Les fichiers vont dans
`%LOCALAPPDATA%/photomontage/lidar/` (hors OneDrive, qui corrompt les gros fichiers régénérés) ;
la variable `LIDAR_CACHE` change ce dossier.

```python
from lidar_hd.relief import Relief
R = Relief("bed")
R.sol(713896.8, 6279039.1)          # altitude du sol nu sous la caméra
```

## 1. Caler la photo

### a. Par le ciel, puis par un objet proche

```python
import numpy as np
from PIL import Image
from lidar_hd import pose as PS
from lidar_hd.calage_ciel import CalageCiel

E0, N0 = PS.wgs84_vers_l93(3.172112, 43.610268)          # position saisie (carte, Street View)
cap0 = PS.cap_grille(192.0, 3.172112)                     # cap VRAI -> cap de GRILLE
rgb = np.asarray(Image.open("photo_4.png").convert("RGB"))
cc = CalageCiel(R, rgb, oeil=2.5, d_min=25.0)             # Street View : 2,5 m (à vérifier, voir § c)
p = cc.chercher(E0, N0, cap0)                             # grossier, grille de positions, fin
```

Le ciel seul **glisse** (jusqu'à 43 m le long d'une route). Croiser avec un objet proche dont on
connaît la position et la hauteur — coins d'un bâtiment, pied et tête de poteaux :

```python
z = R.sol(713911.2, 6279014.5)                            # pied de la cabine (LiDAR)
points = [((160, 344), (713911.19, 6279014.49, z + 2.5)), ((160, 399), (713911.19, 6279014.49, z)), ...]
p = cc.avec_points(p["est"], p["nord"], points, x0=(p["azimut"], p["tangage"], p["f_px"]))
```

### b. Contrôler AVANT de rendre

```python
from lidar_hd.controle import controle
controle("photo_4.png", p, R, contrat="projets/34. Bédarieux/contrat/PV-Bédarieux-IND01", sortie="controle_4.png")
```

Magenta = horizon LiDAR, bleu = tables, rouge = clôture, jaune = PDL et locaux. Un écart
**constant** est un tangage ; un écart qui **croît avec la proximité** est une hauteur d'oeil ou une
position ; un écart **d'un seul côté, au loin**, est un horizon hors de la grille LOIN : ne pas
caler dessus.

### c. Depuis une route : marquages et borne PR

Quand la photo est prise d'une route (Street View), la route est le meilleur repère :

```python
from lidar_hd.calage_route import Axe, CalageRoute, bdtopo, marquages_blancs

bbox = (713450, 6278550, 713850, 6278900)
axe = Axe.de_bdtopo(bbox, "D908")
prs = [f for f in bdtopo("BDTOPO_V3:point_de_repere", bbox) if f["properties"]["type_de_pr"] == "PR"]
s_pr = axe.s_de(prs[0]["geometry"]["coordinates"])        # borne « 44 » visible sur la photo
axe.profil_en_travers(R, s_pr)                            # caniveaux et pieds de talus : décalages CONNUS

cr = CalageRoute(R, axe, 967, 640,
                 lignes=[dict(pts=ligne_axiale, decalage=0.0),       # (u, v) relevés sur la photo
                         dict(pts=ligne_rive, prior=(3.6, 3.0)),     # décalage inconnu
                         dict(pts=bord_caniveau, prior=(6.7, 0.4))], # lu au profil en travers
                 points=[dict(uv=(351.3, 495.0), s=s_pr, prior=(7.7, 0.9))],
                 priors={"c": (-1.9, 1.5), "h": (2.5, 0.8), "ro": (0.0, 1.5)})
r = cr.balayer([s_pr - 30, s_pr - 18, s_pr - 12], [600, 800], c0=-1.9, cap0=70.0, tg0=8.0)
p = cr.pose(r.x)
```

**Laisser h libre** : à Bédarieux, la route a imposé 1,68 m et non 2,5 m. La focale et le cap
restent faiblement contraints par la route seule : trancher au ciel (`cc.desaccord`) entre les
meilleures solutions.

## 2. Monter la scène sur le LiDAR

```python
from lidar_hd.scene import completer_pose, exporter_scene

p = completer_pose(p, photo="photo_4.png", structure="bipieu", fondation="pieux",
                   materiaux={"ral_poste": "6005", "ral_conteneur": "6005", "grillage_rgb": [74, 78, 73]},
                   appui="Capture Street View (c) Google ; calage ciel + cabine")
PS.ecrire("projets/34. Bédarieux/montages/pose_4.json", p)
fond, fin = exporter_scene("projets/34. Bédarieux/contrat/PV-Bédarieux-IND01",
                           "projets/34. Bédarieux/montages/pose_4.json", R,
                           "projets/34. Bédarieux/montages", "4", point_bas=1.10, inclinaison=15.0)
```

Lire la **notice DP** d'abord : RAL des locaux, mono ou bi-pieu, point bas et inclinaison des
tables, clôture et portails, végétation conservée (`connaissances/photomontage-notice-dp-avant-le-rendu.md`).

## 3. Rendre

```bash
python -m lidar_hd.rendu "projets/34. Bédarieux/montages/scene_4_fond.json" "projets/34. Bédarieux/montages/passe_4_fond.png"
python -m lidar_hd.rendu "projets/34. Bédarieux/montages/scene_4_fin.json"  "projets/34. Bédarieux/montages/passe_4_fin.png"
```

## 4. Composer

```python
from matplotlib.path import Path as MPath
import lecture_contrat
from lidar_hd import composer as CP

M = "projets/34. Bédarieux/montages/"
photo = np.asarray(Image.open(M + "photo_4.png").convert("RGB"), float)
ciel = CP.ciel_simple(photo)
cols = np.arange(575, 696)                                  # colonnes où le projet touche la crête
dv = CP.rampe(cols, CP.ecart_crete(R, p, ciel, cols, (240, 320)), p["largeur"])   # si le projet « flotte »
scn = lecture_contrat.lire(...); enc = MPath(np.asarray(scn.lignes["cloture"][0]["pts"])[:, :2])
CP.composer(photo, p, R, [(M + "scene_4_fond.json", M + "passe_4_fond.png"),
                          (M + "scene_4_fin.json", M + "passe_4_fin.png")],
            M + "montage_4.png", enceinte=enc, dv=dv, sol_visible=True)
```

Le rapport donne, par passe, les pixels rendus, masqués, et **masqués par de la végétation
DANS l'enceinte** : si ce dernier chiffre n'est pas nul, le montage dépend d'une hypothèse de
défrichement — la poser à la CDP avant de livrer (`connaissances/photomontage-bande-cloture-tables.md`).

## 5. Livrer

```python
from lidar_hd.planches import crediter, planche
crediter(M + "photo_4.png", PHOM + "XXX_vue4_1_etat_initial.jpg")
crediter(M + "montage_4.png", PHOM + "XXX_vue4_2_etat_projete.jpg")
planche(a, b, "Vue 4 — état actuel, ...", "Vue 4 — état projeté, ...", ["Image Street View © Google. ..."], sortie)
```

Street View : concertation seulement, sauf exception décidée et écrite par le responsable PHOM ;
crédit sur chaque image ; ne jamais effacer le filigrane Google.

---

## Ce qui n'est PAS dans ce paquet, et pourquoi

- **La restitution du fond derrière une végétation défrichée** (ciel, versant lointain). Cinq
  méthodes automatiques essayées à Bédarieux vue 6 (Telea, fermeture morphologique, interpolation
  par lignes, orthophoto drapée, texture d'une autre photo) : aucune présentable sur ~30 000 px de
  ligne de ciel. Le seul défrichement qui a marché est la méthode **teinte + grain** et les **vraies
  bandes de bois de la même photo** d'Auzainvilliers (`connaissances/photomontage-defricher-teinte-et-grain.md`),
  sur un fond de bois lointain et non sur un ciel bas.
