"""Pose d'une photo prise DEPUIS UNE ROUTE, par ses marquages et une borne PR.

Quand le ciel glisse (premier plan sans relief, route rectiligne), la route elle-même est
le meilleur repère : son axe est dans la BD TOPO, son profil en travers dans le LiDAR, ses
lignes peintes dans la photo, et les bornes PR (points de repère kilométriques) sont
géoréférencées dans la BD TOPO (`point_de_repere`) — un panneau « 44 » sur le bas-côté
donne la position le long de la route à quelques mètres.

MODÈLE : la caméra est sur l'axe à l'abscisse s, décalée de c (à DROITE de l'axe, dans le
sens de numérisation BD TOPO, si c > 0), à h m du MNT, orientée (cap, tangage, roulis),
focale f. Chaque ligne observée est l'axe décalé d'une quantité FIXE ou INCONNUE (avec
a priori) ; chaque point observé (pied de borne) est sur l'axe à une abscisse connue,
décalé d'une quantité inconnue. Moindres carrés robustes sur la distance point-polyligne.

LEÇONS (Bédarieux vue 6, déc. 2026) :
  - LIBÉRER h. Avec h imposé à 2,5 m, deux lignes seules donnaient une voie de 6,1 m et la
    rive tombait SUR le caniveau. Une troisième ligne à décalage CONNU (bord du caniveau,
    lu au profil en travers LiDAR) fixe l'échelle : h = 1,68 m, voie de 3,5 m.
  - Sens de la caméra : rien n'oblige la voiture à rouler dans le sens du regard. Laisser c
    libre ; le premier ajustement voulait la voie de droite et a fini à gauche.
  - Le roulis doit rester petit : un poteau vertical sur la photo (borne PR) le borne.
  - Interpoler la position le long de l'axe (pas l'indice le plus proche), sinon le gradient
    en s est nul et l'abscisse reste clouée au départ.
  - FOCALE ET CAP RESTENT FAIBLEMENT CONTRAINTS par la seule route : 766 ou 841 px (cap 75,4 ou
    73,1°) pour des coûts voisins. Trancher par une contrainte indépendante : le ciel
    (`calage_ciel.CalageCiel.desaccord` aux deux poses), un objet de hauteur connue, ou le cran
    de zoom Street View. Toujours lancer `balayer` avec plusieurs départs.
"""
import json

import numpy as np
import requests
from scipy import ndimage
from scipy.optimize import least_squares

import camera

WFS = "https://data.geopf.fr/wfs/ows"


def bdtopo(couche, bbox):
    """Entités BD TOPO V3 (GeoJSON, Lambert 93) dans une boîte. Couches utiles :
    'BDTOPO_V3:troncon_de_route' (axe, cpx_numero, largeur_de_chaussee, nombre_de_voies),
    'BDTOPO_V3:point_de_repere' (route, numero, type_de_pr = 'PR' pour les bornes physiques)."""
    r = requests.get(WFS, params={"SERVICE": "WFS", "VERSION": "2.0.0", "REQUEST": "GetFeature",
                                  "TYPENAMES": couche, "OUTPUTFORMAT": "application/json", "SRSNAME": "EPSG:2154",
                                  "BBOX": ",".join(f"{v:.1f}" for v in bbox) + ",EPSG:2154"}, timeout=120)
    r.raise_for_status()
    return r.json()["features"]


class Axe:
    """Axe de route rééchantillonné au pas `pas`, lissé, avec tangente et normale à DROITE."""

    def __init__(self, xy, pas=0.5, lissage=6.0):
        P = np.asarray(xy, float)[:, :2]
        seg = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        self.S = np.arange(0, seg[-1], pas)
        X = np.interp(self.S, seg, P[:, 0]); Y = np.interp(self.S, seg, P[:, 1])
        X = ndimage.gaussian_filter1d(X, lissage, mode="nearest"); Y = ndimage.gaussian_filter1d(Y, lissage, mode="nearest")
        self.P = np.column_stack([X, Y])
        T = np.gradient(self.P, axis=0); self.T = T / np.linalg.norm(T, axis=1, keepdims=True)
        self.N = np.column_stack([self.T[:, 1], -self.T[:, 0]])

    @classmethod
    def de_bdtopo(cls, bbox, numero, **kw):
        """Le plus long tronçon de la route `numero` (ex. 'D908') dans la boîte."""
        fs = [f for f in bdtopo("BDTOPO_V3:troncon_de_route", bbox) if f["properties"].get("cpx_numero") == numero]
        if not fs:
            raise ValueError(f"aucun tronçon {numero} dans {bbox}")
        f = max(fs, key=lambda f: len(f["geometry"]["coordinates"]))
        return cls(f["geometry"]["coordinates"], **kw)

    def au(self, s):
        X = np.interp(s, self.S, self.P[:, 0]); Y = np.interp(s, self.S, self.P[:, 1])
        tx = np.interp(s, self.S, self.T[:, 0]); ty = np.interp(s, self.S, self.T[:, 1])
        n = np.hypot(tx, ty); tx, ty = tx / n, ty / n
        return np.array([X, Y]), np.array([tx, ty]), np.array([ty, -tx])

    def s_de(self, pt):
        return float(self.S[np.argmin(np.hypot(*(self.P - np.asarray(pt, float)[:2]).T))])

    def ligne(self, relief, s0, s1, decalage, pas=1.0):
        ss = np.arange(s0, s1, pas)
        i = np.clip(np.searchsorted(self.S, ss), 1, len(self.S) - 1)
        XY = self.P[i] + decalage * self.N[i]
        return np.column_stack([XY, relief.z(XY[:, 0], XY[:, 1], "mnt")])

    def profil_en_travers(self, relief, s, decalages=np.arange(-14, 16, 1.0)):
        """MNT relatif à l'axe, de part et d'autre : fossés, caniveaux et pieds de talus s'y lisent
        (Bédarieux : caniveau à +6 m, pied de talus à +7 m -> bord herbe du caniveau ~ +6,7 m)."""
        P, T, Nr = self.au(s)
        Q = P[None] + np.asarray(decalages)[:, None] * Nr[None]
        z = relief.z(Q[:, 0], Q[:, 1], "mnt")
        return np.asarray(decalages), z - float(relief.z(P[0], P[1], "mnt")[0])


def dist_poly(pts, poly):
    """Distance de chaque point (n, 2) à la polyligne image (m, 2)."""
    a = poly[:-1]; b = poly[1:]; ab = b - a; L2 = np.maximum((ab ** 2).sum(1), 1e-9)
    t = np.clip(((pts[:, None, :] - a[None]) * ab[None]).sum(2) / L2[None], 0, 1)
    q = a[None] + t[..., None] * ab[None]
    return np.sqrt(((pts[:, None, :] - q) ** 2).sum(2)).min(1)


class CalageRoute:
    """lignes : liste de dict(pts=(n,2) px, decalage=float (connu) OU prior=(mu, sigma) (inconnu)).
    points : liste de dict(uv=(u, v), s=abscisse sur l'axe, prior=(mu, sigma) du décalage).
    priors : a priori sur c, h, ro (mu, sigma) ; None = libre."""

    def __init__(self, relief, axe, W, H, lignes, points=(), priors=None, poids_point=3.0, portee=(2.0, 160.0)):
        self.relief, self.axe, self.W, self.H = relief, axe, W, H
        self.lignes, self.points = list(lignes), list(points)
        self.priors = {"c": None, "h": (2.5, 0.8), "ro": (0.0, 1.5)}
        self.priors.update(priors or {})
        self.poids_point, self.portee = poids_point, portee
        self.libres = [i for i, L in enumerate(self.lignes) if "decalage" not in L]

    # x = [s, c, cap, tg, f, h, ro] + décalages des lignes libres + décalages des points
    def camera(self, x):
        s, c, cap, tg, f, h, ro = x[:7]
        P, T, Nr = self.axe.au(s)
        E, N = P + c * Nr
        cam = camera.Camera(self.W, self.H, cap, tg, ro, 26.0, h); cam.f_px = f
        return cam, float(E), float(N), self.relief.sol(E, N)

    def residus(self, x):
        cam, E, N, z0 = self.camera(x)
        s = x[0]
        k = 7
        out, prior = [], []
        for i, L in enumerate(self.lignes):
            if "decalage" in L:
                d = L["decalage"]
            else:
                d = x[k]; k += 1
                prior.append((d - L["prior"][0]) / L["prior"][1])
            X = self.axe.ligne(self.relief, s + self.portee[0], s + self.portee[1], d)
            uv = cam.projeter(np.column_stack([X[:, 0] - E, X[:, 1] - N, X[:, 2] - z0]))
            ok = np.isfinite(uv).all(1)
            out.append(dist_poly(np.asarray(L["pts"], float), uv[ok]) if ok.sum() > 1 else np.full(len(L["pts"]), 500.0))
        for p in self.points:
            d = x[k]; k += 1
            prior.append((d - p["prior"][0]) / p["prior"][1])
            P, T, Nr = self.axe.au(p["s"]); Q = P + d * Nr
            zq = self.relief.sol(Q[0], Q[1])
            q = cam.projeter(np.array([[Q[0] - E, Q[1] - N, zq - z0]]))[0]
            out.append(self.poids_point * (q - np.asarray(p["uv"], float)))
        for nom, j in (("c", 1), ("h", 5), ("ro", 6)):
            if self.priors.get(nom):
                mu, sg = self.priors[nom]
                prior.append((x[j] - mu) / sg)
        return np.concatenate(out + [np.array(prior)])

    def depart(self, s, c, cap, tg, f, h=2.5, ro=0.0):
        x = [s, c, cap, tg, f, h, ro]
        x += [self.lignes[i]["prior"][0] for i in self.libres]
        x += [p["prior"][0] for p in self.points]
        return np.array(x, float)

    def ajuster(self, x0):
        n = len(x0)
        echelle = [2, 0.5, 1, 1, 50, 0.2, 0.5] + [0.3] * (n - 7)
        return least_squares(self.residus, x0, x_scale=echelle, loss="soft_l1", f_scale=3.0)

    def balayer(self, s0_liste, f_liste, c0, cap0, tg0, verbose=True):
        """Départs multiples (abscisse x focale) : le problème a des minima locaux."""
        best = None
        n_obs = sum(len(L["pts"]) for L in self.lignes)
        for s0 in s0_liste:
            for f0 in f_liste:
                r = self.ajuster(self.depart(s0, c0, cap0, tg0, f0))
                rms = float(np.sqrt(np.mean(r.fun[:n_obs] ** 2)))
                if verbose:
                    x = r.x
                    print(f"  départ s {s0:7.1f} f {f0:4.0f} -> coût {r.cost:8.1f} lignes rms {rms:5.2f} px | s {x[0]:.1f} "
                          f"c {x[1]:.2f} cap {x[2]:.2f} tg {x[3]:.2f} f {x[4]:.0f} h {x[5]:.2f} ro {x[6]:.2f} "
                          f"décalages {np.round(x[7:], 2).tolist()}")
                if best is None or r.cost < best.cost:
                    best = r
        return best

    def pose(self, x, **extra):
        cam, E, N, z0 = self.camera(x)
        p = dict(largeur=self.W, hauteur=self.H, est=round(E, 2), nord=round(N, 2), hauteur_oeil=round(float(x[5]), 2),
                 azimut=round(float(x[2]), 3), tangage=round(float(x[3]), 3), roulis=round(float(x[6]), 3),
                 f_px=round(float(x[4]), 1))
        p.update(extra)
        return p


def marquages_blancs(rgb, zone, lum_min=185, sat_max=30, taille_min=15):
    """Composantes blanches (lignes peintes) dans `zone` = (u0, u1, v0, v1). Rend une liste de
    tableaux de points (u, v) — à trier à l'oeil entre axe, rive, etc. Pour les tirets lointains,
    moins contrastés, comparer à la médiane locale (lum - médiane(3x25) > 35)."""
    a = np.asarray(rgb, float)
    lum = a.mean(2); sat = a.max(2) - a.min(2)
    m = (lum > lum_min) & (sat < sat_max)
    u0, u1, v0, v1 = zone
    hors = np.ones_like(m); hors[v0:v1, u0:u1] = False; m[hors] = False
    lab, n = ndimage.label(m)
    out = []
    for i in range(1, n + 1):
        vv, uu = np.nonzero(lab == i)
        if len(vv) >= taille_min:
            out.append(np.column_stack([uu + 0.5, vv + 0.5]))
    return out
