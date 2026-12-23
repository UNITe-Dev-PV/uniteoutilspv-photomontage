"""Carte des matériaux visibles au pixel, par z-buffer, depuis un scene_*.json.

Le rendu Blender ne sort qu'une couleur : impossible de savoir SI un pixel vert est du sol,
de la haie ou une bâche de citerne. On rejoue la projection de la scène — la même matrice
que celle envoyée à Blender — et on garde, pour chaque pixel, le matériau du triangle le
plus proche, et sa profondeur (le long de l'axe optique).

Sert à : mesurer la couleur rendue d'un OBJET ; repérer un objet qui ne devrait pas être
dans le champ ; donner sa profondeur au rendu pour la composition ; et, AVEC le sol
(`sol_ombre`), voir où le modèle voit le terrain que le rendu ne dessine pas.

    python -m lidar_hd.carte scene_4_fond.json carte_4.npz
"""
import json
import sys

import numpy as np


def projeter(scene):
    """Projette tous les sommets. Rend (uv par objet, profondeur par objet)."""
    cam = scene["camera"]
    R = np.asarray(cam["R"], float)
    pos = np.asarray(cam["position"], float)
    f = float(cam["f_px"])
    cx, cy = float(cam["largeur"]) / 2.0, float(cam["hauteur"]) / 2.0
    uv, prof = [], []
    for o in scene["objets"]:
        v = np.asarray(o["v"], float).reshape(-1, 3) - pos
        p = v @ R.T                       # x droite, y haut, z avant
        z = np.maximum(p[:, 2], 1e-6)
        uv.append(np.stack([cx + f * p[:, 0] / z, cy - f * p[:, 1] / z], axis=1))
        prof.append(np.where(p[:, 2] > 1e-6, p[:, 2], np.inf))
    return uv, prof


def triangles(faces):
    """Découpe des faces quelconques en triangles (éventail)."""
    tri = [(fa[0], fa[k], fa[k + 1]) for fa in faces for k in range(1, len(fa) - 1)]
    return np.asarray(tri, np.int64) if tri else np.zeros((0, 3), np.int64)


def carte(scene, ignore=()):
    """Rend (mid, prof) : index d'objet visible (-1 = rien) et profondeur (axe optique, m)."""
    W, H = int(scene["camera"]["largeur"]), int(scene["camera"]["hauteur"])
    uv, prof = projeter(scene)
    zb = np.full((H, W), np.inf)
    mid = np.full((H, W), -1, np.int16)
    for i, o in enumerate(scene["objets"]):
        if o["materiau"] in ignore:
            continue
        T = triangles(o["f"])
        if not len(T):
            continue
        P, Z = uv[i], prof[i]
        a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
        za, zb_, zc = Z[T[:, 0]], Z[T[:, 1]], Z[T[:, 2]]
        fini = np.isfinite(za) & np.isfinite(zb_) & np.isfinite(zc)
        x0 = np.floor(np.minimum.reduce([a[:, 0], b[:, 0], c[:, 0]]))
        x1 = np.ceil(np.maximum.reduce([a[:, 0], b[:, 0], c[:, 0]]))
        y0 = np.floor(np.minimum.reduce([a[:, 1], b[:, 1], c[:, 1]]))
        y1 = np.ceil(np.maximum.reduce([a[:, 1], b[:, 1], c[:, 1]]))
        garde = fini & (x1 >= 0) & (x0 < W) & (y1 >= 0) & (y0 < H)
        for t in np.nonzero(garde)[0]:
            ax, ay = a[t]; bx, by = b[t]; cx_, cy_ = c[t]
            d = (bx - ax) * (cy_ - ay) - (by - ay) * (cx_ - ax)
            if abs(d) < 1e-9:
                continue
            i0 = max(0, int(x0[t])); i1 = min(W - 1, int(x1[t]))
            j0 = max(0, int(y0[t])); j1 = min(H - 1, int(y1[t]))
            if i1 < i0 or j1 < j0:
                continue
            X, Y = np.meshgrid(np.arange(i0, i1 + 1) + 0.5, np.arange(j0, j1 + 1) + 0.5)
            w0 = ((bx - ax) * (Y - ay) - (by - ay) * (X - ax)) / d
            w1 = ((cx_ - bx) * (Y - by) - (cy_ - by) * (X - bx)) / d
            dedans = (w0 >= -1e-9) & (w1 >= -1e-9) & (w0 + w1 <= 1 + 1e-9)
            if not dedans.any():
                continue
            zz = (1.0 - w0 - w1) * za[t] + w1 * zb_[t] + w0 * zc[t]
            sl = (slice(j0, j1 + 1), slice(i0, i1 + 1))
            mieux = dedans & (zz < zb[sl])
            if mieux.any():
                zb[sl] = np.where(mieux, zz, zb[sl])
                mid[sl] = np.where(mieux, i, mid[sl])
    return mid, zb


def distance_au_pixel(scene, prof):
    """Profondeur le long de l'axe -> distance le long du rayon (m)."""
    W, H = int(scene["camera"]["largeur"]), int(scene["camera"]["hauteur"])
    f = float(scene["camera"]["f_px"])
    uu, vv = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
    return prof * np.sqrt(1 + ((uu - W / 2) / f) ** 2 + ((vv - H / 2) / f) ** 2)


if __name__ == "__main__":
    scene = json.loads(open(sys.argv[1], encoding="utf-8").read())
    mid, zbuf = carte(scene)
    noms = [o["materiau"] for o in scene["objets"]]
    np.savez_compressed(sys.argv[2], mid=mid, prof=zbuf, noms=np.array(noms))
    for i, n in enumerate(noms):
        c = int(np.count_nonzero(mid == i))
        if c:
            ys, xs = np.nonzero(mid == i)
            d = zbuf[ys, xs]
            print(f"  [{i:>2}] {n:<12} {c:>7} px  u {xs.min():>4}-{xs.max():>4}  v {ys.min():>4}-{ys.max():>4}  "
                  f"d {d.min():6.0f}-{d.max():6.0f} m")
