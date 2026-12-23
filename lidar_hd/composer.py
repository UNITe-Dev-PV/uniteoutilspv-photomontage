"""Composition d'une photo calée et de ses passes Blender, la PROFONDEUR DE LA PHOTO venant du LiDAR.

Profondeur de la photo = premier obstacle du MNS le long du rayon de chaque pixel (calculée
sur les seules lignes où le rendu a des pixels). Pour chaque pixel on garde aussi le point
touché : sursol, et appartenance à l'enceinte — pour savoir si la végétation qui masque
l'installation est DANS l'emprise (ce que le montage suppose défriché) ou dehors.

RÈGLES DE MASQUAGE (chacune a coûté une itération) :
  - un pixel de CIEL de la photo ne masque jamais : la silhouette LiDAR déborde d'un ou deux
    pixels, et la végétation du vol n'est pas forcément celle de la photo (hiver, fauche) ;
  - un pixel de végétation prend la profondeur LiDAR la plus proche dans un voisinage de 2 px
    (pointes de buisson que le MNS à 0,5 m ne porte pas) ;
  - la photo passe devant si sa profondeur est inférieure à celle du rendu moins une
    tolérance (0,6 m + 2 % de la distance) ;
  - chaque passe est masquée par SA profondeur (le grillage ajouré à part).

DEUX CORRECTIONS QUI NE SONT PAS DES RÉGLAGES (Bédarieux vue 4, déc. 2026) :
  - « LE PROJET FLOTTE AU-DESSUS DE LA BUTTE » : ni le masque ni le tangage (colline à
    150-400 m à 1 px, cabine à 1,8 px) — le SOL LiDAR de la crête sous garrigue est trop haut,
    la clôture s'y pose et flotte sur une bande de ciel. `ecart_crete` mesure, par colonne,
    crête de la photo moins crête du MNT nu ; `rampe` en tire un décalage LINÉAIRE en u
    (Theil-Sen) — un décalage colonne par colonne cintrait le portail.
  - « UN GROS TROU ENTRE LE SOL ET LA CENTRALE » : le sol du modèle n'est jamais dessiné
    (capteur d'ombre transparent). Là où le modèle voit le terre-plein au-dessus de la crête de
    la photo, celle-ci montrait du ciel. `sol_visible=True` y peint la teinte de la crête juste
    en dessous, grillage repassé devant.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage, stats

from lidar_hd.carte import carte
from lidar_hd.pose import camera_de


def ciel_simple(photo, lum_min=135, sat_max=38):
    """Ciel couvert : clair et peu saturé. À ajuster par photo (ciel bleu : seuil plus bas)."""
    lum = photo.mean(2); sat = photo.max(2) - photo.min(2)
    return ndimage.binary_opening((lum > lum_min) & (sat < sat_max), iterations=1)


def rayons(relief, pose, v0, v1, d_min=1.0, d_max=700.0, cache=None):
    """Premier obstacle du MNS pour chaque pixel des lignes [v0, v1) : distance D, sursol H, point X."""
    if cache and Path(cache).exists():
        R = np.load(cache)
        if R["v0"] <= v0 and R["v1"] >= v1:
            return {k: R[k] for k in R.files}
    cam = camera_de(pose); W = pose["largeur"]
    z_oeil = relief.sol(pose["est"], pose["nord"]) + pose["hauteur_oeil"]
    t = np.concatenate([np.arange(d_min, 30.0, 0.1), np.arange(30.0, 200.0, 0.2), np.arange(200.0, d_max, 0.5)])
    us = np.arange(W) + 0.5
    D = np.full((v1 - v0, W), np.inf, np.float32); Hs = np.zeros_like(D); X = np.full((v1 - v0, W, 2), np.nan, np.float32)
    for i, v in enumerate(range(v0, v1)):
        d = cam.rayon(np.stack([us, np.full(W, v + 0.5)], 1)); d = d / np.linalg.norm(d, axis=1, keepdims=True)
        XX = pose["est"] + t[:, None] * d[None, :, 0]; YY = pose["nord"] + t[:, None] * d[None, :, 1]
        ZZ = z_oeil + t[:, None] * d[None, :, 2]
        S = relief.z(XX.ravel(), YY.ravel(), "mns").reshape(XX.shape)
        sous = ZZ <= S; tou = sous.any(0); k = np.argmax(sous, 0); c = np.nonzero(tou)[0]
        D[i, c] = t[k[c]]
        X[i, c, 0] = XX[k[c], c]; X[i, c, 1] = YY[k[c], c]
        Hs[i, c] = S[k[c], c] - relief.z(XX[k[c], c], YY[k[c], c], "mnt")
    out = dict(D=D, H=Hs, X=X, v0=v0, v1=v1)
    if cache:
        np.savez_compressed(cache, **out)
    return out


def decaler(a, dv, ordre=1):
    """Descend chaque colonne de dv(u) px (fractionnaire). a : HxW ou HxWxC."""
    H, W = a.shape[:2]
    vv, uu = np.meshgrid(np.arange(H, dtype=float), np.arange(W, dtype=float), indexing="ij")
    src = vv - dv[None, :]
    if a.ndim == 2:
        return ndimage.map_coordinates(a, [src, uu], order=ordre, mode="constant", cval=np.nan if a.dtype.kind == "f" else 0)
    return np.stack([ndimage.map_coordinates(a[..., k], [src, uu], order=ordre, mode="constant", cval=0)
                     for k in range(a.shape[2])], -1)


def crete_photo(ciel, v0, v1):
    """Par colonne, la première ligne non-ciel de la bande [v0, v1)."""
    return np.array([v0 + np.argmax(~ciel[v0:v1, u]) if (~ciel[v0:v1, u]).any() else np.nan
                     for u in range(ciel.shape[1])], float)


def crete_mnt(relief, pose, colonnes, d_min=8.0, d_max=110.0):
    """Par colonne, la ligne de la crête du SOL NU (MNT) vue de la caméra, entre d_min et d_max m."""
    cam = camera_de(pose); H = pose["hauteur"]
    z0 = relief.sol(pose["est"], pose["nord"]); ze = z0 + pose["hauteur_oeil"]
    us = np.asarray(colonnes, float) + 0.5
    d = cam.rayon(np.stack([us, np.full(len(us), H / 2)], 1)); az = np.degrees(np.arctan2(d[:, 0], d[:, 1])) % 360
    t = np.arange(d_min, d_max, 0.25); vm = np.full(len(us), np.nan)
    for i, a in enumerate(az):
        r = np.radians(a); X = pose["est"] + t * np.sin(r); Y = pose["nord"] + t * np.cos(r)
        Z = relief.z(X, Y, "mnt"); k = np.argmax(np.arctan2(Z - ze, t))
        vm[i] = cam.projeter(np.array([[t[k] * np.sin(r), t[k] * np.cos(r), Z[k] - z0]]))[0][1]
    return vm


def ecart_crete(relief, pose, ciel, colonnes, bande, d_max=110.0):
    """Écart (px) crête de la PHOTO moins crête du MNT nu, par colonne : > 0 = sol LiDAR trop haut."""
    vp = crete_photo(ciel, *bande)[np.asarray(colonnes)]
    return vp - crete_mnt(relief, pose, colonnes, d_max=d_max)


def rampe(colonnes, ecart, W, garder_au_dessus=-2.0, borne=10.0):
    """Décalage vertical du rendu, LINÉAIRE en u (Theil-Sen sur les colonnes de sol nu : celles où la
    photo a des buissons plus hauts que le MNT, écart < garder_au_dessus, ne tirent pas)."""
    u = np.asarray(colonnes, float) + 0.5; e = np.asarray(ecart, float)
    ok = np.isfinite(e) & (e > garder_au_dessus)
    pente, orig, _, _ = stats.theilslopes(e[ok], u[ok])
    print(f"  rampe de crête : {orig + pente * u[ok].min():+.1f} -> {orig + pente * u[ok].max():+.1f} px "
          f"({ok.sum()} colonnes, résidu médian {np.median(np.abs(e[ok] - (orig + pente * u[ok]))):.1f} px)")
    return np.clip(orig + pente * (np.arange(W) + 0.5), 0, borne)


def composer(photo, pose, relief, passes, sortie, enceinte=None, tol0=0.6, tol_k=0.02, voisinage=2,
             dv=None, sol_visible=False, bande_crete=None, cache_rayons=None, ciel=None, rapport=True):
    """photo : tableau HxWx3 ; passes : [(scene_fond.json, rendu_fond.png), (scene_fin.json, rendu_fin.png)] ;
    enceinte : matplotlib.path.Path de la clôture (pour le diagnostic de végétation dans l'emprise)."""
    photo = np.asarray(photo, float)
    H, W = photo.shape[:2]
    alphas = [np.asarray(Image.open(r).convert("RGBA"))[..., 3] > 3 for _, r in passes]
    rows = np.nonzero(np.any(alphas, axis=(0, 2)))[0]
    v0, v1 = max(0, rows.min() - 12), min(H, rows.max() + 13)
    R = rayons(relief, pose, v0, v1, cache=cache_rayons)
    Dp = np.full((H, W), np.inf, np.float32); Hs = np.zeros((H, W), np.float32); XY = np.full((H, W, 2), np.nan, np.float32)
    o = int(R["v0"]); n = R["D"].shape[0]
    Dp[o:o + n] = R["D"]; Hs[o:o + n] = R["H"]; XY[o:o + n] = R["X"]
    ciel = ciel_simple(photo) if ciel is None else ciel
    dedans = np.zeros((H, W), bool)
    if enceinte is not None:
        ok = np.isfinite(XY[..., 0]); dedans[ok] = enceinte.contains_points(XY[ok])
    veg_dedans = dedans & (Hs > 0.5)
    Dv = ndimage.minimum_filter(np.where(np.isfinite(Dp), Dp, 1e6), size=2 * voisinage + 1)
    Dv = np.where(Dv > 1e5, np.inf, Dv)
    Dphoto = np.where(ciel, np.inf, np.minimum(Dp, Dv))
    out = photo.copy()
    uu, vv = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
    stats_ = {}
    for scene_f, rendu_f in passes:
        sc = json.loads(Path(scene_f).read_text(encoding="utf-8"))
        rd = np.asarray(Image.open(rendu_f).convert("RGBA"), float); a = rd[..., 3] / 255.0
        mid, prof = carte(sc, ignore=("sol_ombre",))
        f = float(sc["camera"]["f_px"])
        Dr = prof * np.sqrt(1 + ((uu - W / 2) / f) ** 2 + ((vv - H / 2) / f) ** 2)
        if dv is not None:
            rd = decaler(rd, dv); a = rd[..., 3] / 255.0
            Dr = decaler(np.where(np.isfinite(Dr), Dr, 1e6), dv, ordre=0); Dr = np.where(Dr > 1e5, np.inf, Dr)
        manque = ~np.isfinite(Dr) & (a > 0.02)
        if manque.any():
            fini = np.isfinite(Dr); dpx, (iy, ix) = ndimage.distance_transform_edt(~fini, return_indices=True)
            c = manque & (dpx <= 4); Dr[c] = Dr[iy[c], ix[c]]
        tol = tol0 + tol_k * np.where(np.isfinite(Dr), Dr, 0)
        devant = np.isfinite(Dr) & (Dphoto < Dr - tol)
        ae = a * (1 - ndimage.gaussian_filter(devant.astype(float), 0.5))
        out = out * (1 - ae[..., None]) + rd[..., :3] * ae[..., None]
        vis = a > 0.05
        stats_[Path(rendu_f).stem] = dict(rendu=int(vis.sum()), masque=int((devant & vis).sum()),
                                          masque_par_veg_enceinte=int((devant & vis & veg_dedans).sum()),
                                          visible=int((vis & ~devant).sum()))
    if sol_visible:
        sc0 = json.loads(Path(passes[0][0]).read_text(encoding="utf-8"))
        noms0 = [o_["materiau"] for o_ in sc0["objets"]]
        mid0, _ = carte(sc0)
        if dv is not None:
            mid0 = np.nan_to_num(decaler(mid0.astype(float), dv, ordre=0), nan=-1).astype(int)
        sol = np.isin(mid0, [i for i, n_ in enumerate(noms0) if n_ in ("sol_ombre", "herbe")])
        b0, b1 = bande_crete or (max(0, v0 - 12), min(H, v1 + 20))
        vp = np.array([b0 + np.argmax(~ciel[b0:b1, u_]) for u_ in range(W)])
        trou = sol & (np.arange(H)[:, None] < vp[None, :]) & ciel
        if trou.any():
            rng = np.random.default_rng(4)
            vv_, uu_ = np.nonzero(trou)
            teinte = np.stack([photo[np.clip(vp[uu_] + k, 0, H - 1), uu_] for k in range(1, 6)], 0).mean(0)
            out[vv_, uu_] = teinte + rng.normal(0, 6, (len(vv_), 1))
            if len(passes) > 1:                       # le grillage repasse devant le sol peint
                rdf = np.asarray(Image.open(passes[1][1]).convert("RGBA"), float)
                if dv is not None:
                    rdf = decaler(rdf, dv)
                af = (rdf[..., 3] / 255.0)[trou][:, None]
                out[vv_, uu_] = out[vv_, uu_] * (1 - af) + rdf[..., :3][trou] * af
            print(f"  sol du modèle peint sous la centrale : {int(trou.sum())} px")
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(sortie, quality=95)
    if rapport:
        for k, s in stats_.items():
            print(f"  {k} : {s}")
    return out, dict(Dp=Dp, ciel=ciel, veg_dedans=veg_dedans, dedans=dedans, stats=stats_)
