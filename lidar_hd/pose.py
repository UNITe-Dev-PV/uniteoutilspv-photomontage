"""Pose d'une prise de vue : coordonnées, nord, caméra.

Une pose est un dict JSON (le format `pose_*.json` que lit `exporter_blender`) :
    photo, largeur, hauteur, est, nord (Lambert 93), hauteur_oeil (m au-dessus du MNT),
    azimut (cap de GRILLE, deg), tangage (deg, + vers le haut), roulis (deg), f_px.

⚠️ CAP VRAI CONTRE CAP DE GRILLE. Un cap Street View, une boussole, un azimut solaire sont
VRAIS ; la caméra vit en Lambert 93. L'écart (convergence des méridiens) vaut +0,75° en
région Centre, -1,4° à l'ouest de la Bretagne : 10 px sur une vue Street View si on l'oublie
(connaissances/photomontage-nord-vrai-nord-lambert.md).

⚠️ HAUTEUR D'OEIL. Photo à la main : 1,60 m. Voiture Street View : 2,5 m en principe — mais
à Bédarieux vue 6 la route a imposé 1,68 m (trois lignes de marquage et une borne PR) :
la laisser libre quand le premier plan le permet.
"""
import json
import math
from pathlib import Path

import numpy as np


def wgs84_vers_l93(lon, lat):
    from pyproj import Transformer
    return Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True).transform(lon, lat)


def convergence(lon, lat=None):
    """Gamma (deg) entre nord vrai et nord Lambert 93 : cap_grille = cap_vrai - gamma."""
    return (lon - 3.0) * math.sin(math.radians(46.5))


def cap_grille(cap_vrai, lon):
    return cap_vrai - convergence(lon)


def lire(chemin):
    return json.loads(Path(chemin).read_text(encoding="utf-8"))


def ecrire(chemin, pose):
    p = {k: (float(v) if isinstance(v, np.floating) else v) for k, v in pose.items()}
    Path(chemin).write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")


def camera_de(pose, oeil=None):
    """`camera.Camera` d'une pose (focale en pixels, pas en mm)."""
    import camera
    c = camera.Camera(pose["largeur"], pose["hauteur"], pose["azimut"], pose["tangage"], pose.get("roulis", 0.0),
                      26.0, pose["hauteur_oeil"] if oeil is None else oeil)
    c.f_px = pose["f_px"]
    return c


def champ(largeur, f_px):
    """Champ horizontal (deg). Street View : une focale résolue doit tomber sur un cran de zoom
    du visualiseur (90 deg par défaut) ; sinon le solveur a dérivé
    (connaissances/photomontage-focale-streetview-cran-de-zoom.md)."""
    return 2 * math.degrees(math.atan(largeur / 2 / f_px))
