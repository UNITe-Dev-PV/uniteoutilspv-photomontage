"""Pose d'une photo sans EXIF par ACCORD DU CIEL avec la silhouette LiDAR, et par points de contrôle.

Principe : pour une position, le profil LiDAR donne l'élévation du premier plan opaque par
azimut. Un pixel est « ciel » pour le modèle s'il est au-dessus ; on compare au ciel de la
photo (masque à K px) et on cherche focale x cap x tangage qui minimise le désaccord, puis
la position sur une grille. Roulis nul par défaut (Street View est redressé).

CE QUE LE CIEL TRANCHE ET CE QU'IL NE TRANCHE PAS (leçons payées) :
  - il tranche cap, tangage et focale dès que l'horizon a du relief ;
  - il GLISSE le long d'une route : à Bédarieux vue 6, 43 m d'erreur sur la position, la
    borne PR visible 16 m devant la caméra se retrouvait derrière. Toujours croiser avec un
    objet proche : `avec_points` (silhouette d'un bâtiment, poteaux) ou `calage_route` ;
  - la position seule par le ciel n'est fiable qu'à quelques dizaines de mètres ; une
    silhouette proche (cabine taguée à 27 m, Bédarieux vue 4) la fixe à 2 m ;
  - le masque de ciel (`defrichement._est_ciel`) prend une colline brumeuse lointaine pour du
    ciel : vérifier le masque avant de conclure (connaissances/photomontage-bedarieux.md).
"""
import math

import numpy as np
from scipy import ndimage, optimize

import camera


def ciel_masque(rgb, K=3, part_haute=0.75):
    """Masque de ciel de la photo, sous-échantillonné par blocs de K px, sur la partie haute."""
    import defrichement as DF
    c = DF._est_ciel(np.asarray(rgb)[..., :3].astype(np.uint8))
    c = ndimage.binary_opening(c, iterations=1)
    H, W = c.shape
    v1 = int(H * part_haute) // K * K; u1 = W // K * K
    sub = c[:v1, :u1]
    return sub.reshape(v1 // K, K, u1 // K, K).mean(axis=(1, 3)) > 0.5, (W, H)


class CalageCiel:
    def __init__(self, relief, rgb, oeil=2.5, d_min=25.0, d_max=4400.0, K=3, part_haute=0.75):
        self.relief, self.oeil, self.d_min, self.d_max, self.K = relief, oeil, d_min, d_max, K
        self.C, (self.W, self.H) = ciel_masque(rgb, K, part_haute)
        self._prof = {}

    def profil(self, E, N):
        k = (round(E, 1), round(N, 1))
        if k not in self._prof:
            AZ = np.arange(-180.0, 180.0, 0.1)
            el = self.relief.profil(E, N, AZ % 360, self.oeil, d_min=self.d_min, d_max=self.d_max)[0]
            self._prof[k] = (AZ, el)
        return self._prof[k]

    def rayons(self, f, tg, ro=0.0):
        cam = camera.Camera(self.W, self.H, 0.0, tg, ro, 26.0, 0.0); cam.f_px = f
        us = (np.arange(self.C.shape[1]) + 0.5) * self.K; vs = (np.arange(self.C.shape[0]) + 0.5) * self.K
        UU, VV = np.meshgrid(us, vs)
        d = cam.rayon(np.stack([UU.ravel(), VV.ravel()], 1))
        az = np.degrees(np.arctan2(d[:, 0], d[:, 1])).reshape(UU.shape)
        el = np.degrees(np.arctan2(d[:, 2], np.hypot(d[:, 0], d[:, 1]))).reshape(UU.shape)
        return az, el

    def desaccord(self, E, N, cap, tg, f, ro=0.0):
        AZ, el_p = self.profil(E, N)
        az, el = self.rayons(f, tg, ro)
        a = ((az + cap + 180) % 360) - 180
        return float(np.mean((el > np.interp(a, AZ, el_p)) != self.C))

    def accord(self, E, N, fs, caps, tgs):
        AZ, el_p = self.profil(E, N)
        best = None
        for f in fs:
            for tg in tgs:
                az, el = self.rayons(f, tg)
                for cap in caps:
                    a = ((az + cap + 180) % 360) - 180
                    m = float(np.mean((el > np.interp(a, AZ, el_p)) != self.C))
                    if best is None or m < best[0]:
                        best = (m, f, cap, tg)
        return best

    def chercher(self, E0, N0, cap0, rayon=30.0, pas=6.0, verbose=True):
        """Grossier à la position saisie, puis grille de positions, puis fin. `cap0` de GRILLE."""
        W = self.W
        b = self.accord(E0, N0, np.arange(W * 0.42, W * 0.95, W * 0.03), np.arange(cap0 - 25, cap0 + 25.1, 1.0),
                        np.arange(-8, 12.1, 2.0))
        if verbose:
            print(f"  grossier : désaccord {b[0] * 100:.2f} % f {b[1]:.0f} cap {b[2]:.1f} tg {b[3]:.1f}")
        res = []
        for dE in np.arange(-rayon, rayon + 0.1, pas):
            for dN in np.arange(-rayon, rayon + 0.1, pas):
                bb = self.accord(E0 + dE, N0 + dN, [b[1] - W * 0.03, b[1], b[1] + W * 0.03],
                                 np.arange(b[2] - 4, b[2] + 4.1, 1.0), np.arange(b[3] - 2, b[3] + 2.1, 1.0))
                res.append((bb[0], E0 + dE, N0 + dN, *bb[1:]))
        res.sort()
        if verbose:
            for r in res[:5]:
                print(f"  {r[0] * 100:5.2f} % | E {r[1]:.1f} N {r[2]:.1f} (à {math.hypot(r[1] - E0, r[2] - N0):4.1f} m) "
                      f"| f {r[3]:.0f} cap {r[4]:.1f} tg {r[5]:.1f}")
        r = res[0]
        bf = self.accord(r[1], r[2], np.arange(r[3] - 25, r[3] + 25.1, 5.0), np.arange(r[4] - 1.5, r[4] + 1.51, 0.25),
                         np.arange(r[5] - 1.0, r[5] + 1.01, 0.25))
        return self.pose(r[1], r[2], bf[2], bf[3], bf[1], desaccord_ciel=bf[0])

    def avec_points(self, E0, N0, points, x0, rayon=14.0, pas=2.0, poids=0.004, bornes=None, verbose=True):
        """Position sur une grille ; à chaque position, cap/tangage/focale aux moindres carrés sur des
        POINTS DE CONTRÔLE, puis coût = désaccord du ciel + `poids` x rms des points (px).

        points : liste de ((u, v), (E, N, Z_NGF)) — coins d'un bâtiment, pied et tête de poteau…
        x0 : (cap, tangage, f) de départ ; bornes : ((cap_min, tg_min, f_min), (cap_max, tg_max, f_max))."""
        uv = np.array([p[0] for p in points], float); X = np.array([p[1] for p in points], float)

        def res_pts(x, E, N):
            cap, tg, f = x
            cam = camera.Camera(self.W, self.H, cap, tg, 0.0, 26.0, self.oeil); cam.f_px = f
            z0 = self.relief.sol(E, N)
            q = cam.projeter(np.column_stack([X[:, 0] - E, X[:, 1] - N, X[:, 2] - z0]))
            return (q - uv).ravel()

        res = []
        for dE in np.arange(-rayon, rayon + 0.1, pas):
            for dN in np.arange(-rayon, rayon + 0.1, pas):
                E, N = E0 + dE, N0 + dN
                kw = {"bounds": bornes} if bornes else {}
                s = optimize.least_squares(res_pts, x0, args=(E, N), **kw)
                rp = math.sqrt(np.mean(s.fun ** 2) * 2)
                m = self.desaccord(E, N, *s.x)
                res.append((m + poids * rp, m, rp, E, N, *s.x))
        res.sort()
        if verbose:
            for r in res[:5]:
                print(f"  coût {r[0]:.4f} ciel {r[1] * 100:.2f} % points {r[2]:.1f} px | E {r[3]:.1f} N {r[4]:.1f} "
                      f"| cap {r[5]:.2f} tg {r[6]:.2f} f {r[7]:.0f}")
        r = res[0]
        return self.pose(r[3], r[4], r[5], r[6], r[7], desaccord_ciel=r[1], points_rms_px=r[2])

    def pose(self, E, N, cap, tg, f, ro=0.0, **extra):
        p = dict(largeur=self.W, hauteur=self.H, est=round(float(E), 2), nord=round(float(N), 2),
                 hauteur_oeil=self.oeil, azimut=round(float(cap), 3), tangage=round(float(tg), 3),
                 roulis=round(float(ro), 3), f_px=round(float(f), 1))
        p.update({k: round(float(v), 4) for k, v in extra.items()})
        return p
