"""Contrôle d'une pose : silhouette LiDAR (magenta) et plan (tables, clôture, ouvrages) sur la photo.

À faire AVANT tout rendu. Ce qu'il faut regarder :
  - la silhouette magenta suit-elle l'horizon de la photo ? Un écart constant = tangage ; un
    écart qui croît avec la proximité = hauteur d'oeil ou position ; un écart d'un seul côté
    au loin = horizon au-delà de la grille LiDAR (ne pas caler dessus) ;
  - le plan tombe-t-il où la carte le met (portail sur l'entrée, clôture sur la crête) ?
  - le contrôle visuel sur l'objet calé est CIRCULAIRE : il faut une contrainte indépendante
    (connaissances/photomontage-calage-sur-eoliennes.md).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from lidar_hd.pose import camera_de


def projeter(relief, pose, X):
    cam = camera_de(pose)
    z0 = relief.sol(pose["est"], pose["nord"])
    X = np.atleast_2d(np.asarray(X, float))
    return cam.projeter(np.column_stack([X[:, 0] - pose["est"], X[:, 1] - pose["nord"], X[:, 2] - z0]))


def silhouette(relief, pose, d_min=25.0, d_max=4400.0, pas=2):
    """Ligne d'horizon LiDAR dans l'image : liste de (u, v)."""
    cam = camera_de(pose); W, H = pose["largeur"], pose["hauteur"]
    us = np.arange(0, W, pas) + 0.5
    d = cam.rayon(np.stack([us, np.full(len(us), H / 2)], 1))
    az = np.degrees(np.arctan2(d[:, 0], d[:, 1])) % 360
    el = relief.profil(pose["est"], pose["nord"], az, pose["hauteur_oeil"], d_min=d_min, d_max=d_max)[0]
    t = np.radians(az); D = 1000.0
    q = cam.projeter(np.column_stack([D * np.sin(t), D * np.cos(t), pose["hauteur_oeil"] + D * np.tan(np.radians(el))]))
    return [tuple(p) for p in q if np.isfinite(p).all()]


def controle(photo_path, pose, relief, contrat=None, sortie=None, d_min=25.0):
    im = Image.open(photo_path).convert("RGB")
    d = ImageDraw.Draw(im)
    d.line(silhouette(relief, pose, d_min=d_min), fill=(255, 0, 255), width=2)
    if contrat is not None:
        import lecture_contrat
        scn = lecture_contrat.lire(Path(contrat), verbose=False)
        for tb in scn.tables:
            q = np.asarray(tb.q, float)[:4].copy()
            q[:, 2] = relief.z(q[:, 0], q[:, 1], "mnt") + 1.1        # au sol LiDAR, pas à la cote du DXF
            uv = projeter(relief, pose, q)
            if np.isfinite(uv).all():
                d.polygon([tuple(x) for x in uv], outline=(80, 160, 255))
        for k, col in (("cloture", (255, 40, 40)), ("pdl", (255, 255, 0)), ("local", (255, 255, 0)),
                       ("portail", (255, 255, 255))):
            for o in scn.lignes.get(k, []):
                P = np.asarray(o["pts"], float)[:, :2]
                z = relief.z(P[:, 0], P[:, 1], "mnt") + (2.0 if k == "cloture" else 0.0)
                uv = projeter(relief, pose, np.column_stack([P, z]))
                ok = np.isfinite(uv).all(1)
                if ok.sum() > 1:
                    d.line([tuple(x) for x in uv[ok]], fill=col, width=2)
    if sortie:
        im.save(sortie)
    return im
