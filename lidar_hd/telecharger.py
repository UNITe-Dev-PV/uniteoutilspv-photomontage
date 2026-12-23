"""Télécharge le MNS et le MNT LiDAR HD de l'IGN (Géoplateforme, WMS-R, sans clé) pour un projet.

    python -m lidar_hd.telecharger PREFIXE --centre E N            # Lambert 93
    python -m lidar_hd.telecharger PREFIXE --bbox XMIN YMIN XMAX YMAX [--loin-rayon 4500]

PRES (0,5 m) couvre la boîte donnée — ou ±450 m autour du centre — : elle doit contenir
TOUS les points de vue et tout le site. LOIN (4 m) couvre ±`loin_rayon` autour de son
centre, pour l'horizon. Écrit `{prefixe}_lidar_pres.npz` et `_loin.npz` dans
`lidar_hd.relief.CACHE` (hors OneDrive).

Le service tombe parfois : chaque dalle est retentée. Une dalle à 0,5 m de 900 x 900 m
pèse ~13 Mo ; compter une à trois minutes pour un projet.
"""
import argparse
import time

import numpy as np
import requests

from lidar_hd.relief import CACHE, chemin

URL = "https://data.geopf.fr/wms-r/wms"
COUCHES = {"mns": "IGNF_LIDAR-HD_MNS_ELEVATION.ELEVATIONGRIDCOVERAGE.LAMB93",
           "mnt": "IGNF_LIDAR-HD_MNT_ELEVATION.ELEVATIONGRIDCOVERAGE.LAMB93"}
#: Côté max d'une dalle en pixels : au-delà, le WMS refuse ou tronque.
DALLE_MAX = 1000


def dalle(couche, bb, res, essais=5):
    W, H = int(round((bb[2] - bb[0]) / res)), int(round((bb[3] - bb[1]) / res))
    for k in range(essais):
        try:
            r = requests.get(URL, params={
                "SERVICE": "WMS", "VERSION": "1.3.0", "REQUEST": "GetMap",
                "LAYERS": couche, "STYLES": "", "CRS": "EPSG:2154",
                "BBOX": ",".join(f"{v:.2f}" for v in bb), "WIDTH": W, "HEIGHT": H,
                "FORMAT": "image/x-bil;bits=32"}, timeout=300)
            if r.headers.get("Content-Type", "").startswith("image/x-bil"):
                a = np.frombuffer(r.content, dtype="<f4").reshape(H, W).astype(np.float32)
                return np.where(a < -1000, np.nan, a)
            print(f"   réponse inattendue : {r.status_code} {r.text[:200]}")
        except Exception as e:                       # réseau : on réessaie
            print(f"   échec {k + 1}/{essais} : {type(e).__name__}")
        time.sleep(4 * (k + 1))
    raise RuntimeError(f"{couche} {bb} indisponible")


def grille(prefixe, nom, bb, res, dossier=None):
    """bb découpée en dalles d'au plus DALLE_MAX px, recollées nord en haut, écrites en npz."""
    nx = int(np.ceil((bb[2] - bb[0]) / res / DALLE_MAX)); ny = int(np.ceil((bb[3] - bb[1]) / res / DALLE_MAX))
    xs = np.linspace(bb[0], bb[2], nx + 1); ys = np.linspace(bb[1], bb[3], ny + 1)
    out = {}
    for cle, couche in COUCHES.items():
        lignes = []
        for j in range(ny - 1, -1, -1):              # du nord au sud
            lignes.append(np.hstack([dalle(couche, (xs[i], ys[j], xs[i + 1], ys[j + 1]), res) for i in range(nx)]))
        out[cle] = np.vstack(lignes)
        a = out[cle]
        print(f"{nom} {cle} : {a.shape[1]} x {a.shape[0]}, {np.nanmin(a):.1f} à {np.nanmax(a):.1f} m, "
              f"vide {np.mean(np.isnan(a)) * 100:.2f} %", flush=True)
    f = chemin(prefixe, nom, dossier)
    f.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(f, mns=out["mns"], mnt=out["mnt"], bb=np.array(bb, float), res=res)
    print("écrit", f)
    return f


def telecharger(prefixe, bbox_pres, loin_rayon=4500.0, res_pres=0.5, res_loin=4.0, dossier=None):
    cx, cy = (bbox_pres[0] + bbox_pres[2]) / 2, (bbox_pres[1] + bbox_pres[3]) / 2
    grille(prefixe, "pres", tuple(bbox_pres), res_pres, dossier)
    if loin_rayon:
        grille(prefixe, "loin", (cx - loin_rayon, cy - loin_rayon, cx + loin_rayon, cy + loin_rayon), res_loin, dossier)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prefixe", help="court et unique par projet, ex. « bed » pour Bédarieux")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--centre", nargs=2, type=float, metavar=("E", "N"))
    g.add_argument("--bbox", nargs=4, type=float, metavar=("XMIN", "YMIN", "XMAX", "YMAX"))
    ap.add_argument("--rayon", type=float, default=450.0, help="demi-côté de PRES autour du centre (m)")
    ap.add_argument("--loin-rayon", type=float, default=4500.0, help="demi-côté de LOIN (m), 0 pour s'en passer")
    ap.add_argument("--dossier", default=None, help=f"défaut : {CACHE}")
    a = ap.parse_args()
    bb = a.bbox or (a.centre[0] - a.rayon, a.centre[1] - a.rayon, a.centre[0] + a.rayon, a.centre[1] + a.rayon)
    telecharger(a.prefixe, bb, a.loin_rayon, dossier=a.dossier)
