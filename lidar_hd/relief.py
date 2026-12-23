"""Relief LiDAR HD d'un projet : MNS (premier obstacle, végétation comprise) et MNT (sol nu).

DEUX GRILLES PAR PROJET, et pourquoi deux :
  - PRES, à 0,5 m, sur ~900 x 900 m autour des points de vue et du site : haies, buissons,
    crêtes, tables. C'est elle qui donne la profondeur de la photo pixel par pixel.
  - LOIN, à 4 m, sur ~9 x 9 km : la ligne d'horizon (collines, monts) qui sert au calage
    par accord du ciel. À 4 m une colline à 2 km tombe juste ; la PRES à cette taille
    ferait des centaines de Mo.
On lit PRES tant qu'on y est, LOIN au-delà.

Fichiers : `{dossier}/{prefixe}_lidar_pres.npz` et `..._loin.npz` (clés mns, mnt, bb, res),
produits par `lidar_hd.telecharger`. Le dossier par défaut est HORS ONEDRIVE
(`%LOCALAPPDATA%/photomontage/lidar`, ou la variable LIDAR_CACHE) : OneDrive corrompt
les gros fichiers régénérés (voir connaissances/).

⚠️ LE MNT SOUS UNE GARRIGUE DENSE EST TROP HAUT. À Bédarieux, la crête du premier palier
sortait 0,3 à 1,4 m au-dessus de celle de la photo : peu de points sol sous les buissons,
le MNT s'appuie sur leur base. Voir `composer.ecart_crete` et `composer.rampe`.

⚠️ LE MNS EST UNE DATE. Végétation poussée ou coupée depuis le vol, feuillage d'été contre
photo d'hiver : là où la photo montre du ciel, le LiDAR ne doit jamais masquer
(règle appliquée dans `composer`).

⚠️ AU-DELÀ DE LA GRILLE LOIN, RIEN. Une montagne à 10 km n'existe pas pour le profil :
à Bédarieux vue 6, la colline bleutée du bord gauche restait 40 px au-dessus du modèle,
et la caler exigeait 5 à 11° de roulis. Ne pas caler sur un horizon plus lointain que
la grille.
"""
import os
from pathlib import Path

import numpy as np

#: Rayon terrestre et coefficient de réfraction (courbure apparente au-delà du km).
RT, K_REFR = 6371000.0, 0.13

CACHE = Path(os.environ.get("LIDAR_CACHE",
                            Path(os.environ.get("LOCALAPPDATA", Path.home())) / "photomontage" / "lidar"))


def chemin(prefixe, nom, dossier=None):
    return Path(dossier or CACHE) / f"{prefixe}_lidar_{nom}.npz"


def _echant(g, cle, x, y):
    """Bilinéaire sur une grille {cle: tableau nord en haut, bb, res} ; NaN hors grille."""
    a, bb, res = g[cle], g["bb"], g["res"]
    Hg, Wg = a.shape
    fx = (np.asarray(x, float) - bb[0]) / res - 0.5
    fy = (bb[3] - np.asarray(y, float)) / res - 0.5
    j0 = np.floor(fx).astype(int); i0 = np.floor(fy).astype(int)
    dehors = (j0 < 0) | (i0 < 0) | (j0 >= Wg - 1) | (i0 >= Hg - 1)
    j0 = np.clip(j0, 0, Wg - 2); i0 = np.clip(i0, 0, Hg - 2)
    tx = fx - j0; ty = fy - i0
    v = (a[i0, j0] * (1 - tx) * (1 - ty) + a[i0, j0 + 1] * tx * (1 - ty)
         + a[i0 + 1, j0] * (1 - tx) * ty + a[i0 + 1, j0 + 1] * tx * ty)
    return np.where(dehors, np.nan, v)


def distances(d_min, d_max):
    """Pas d'échantillonnage le long d'un rayon horizontal : fin près, lâche loin.

    ⚠️ Les calages de Bédarieux (déc. 2026) ont été faits avec un outil qui commençait TOUJOURS
    à 25 m, quel que soit le d_min demandé (8 ou 3) : pour les rejouer à l'identique, passer
    d_min=25."""
    t = np.concatenate([np.arange(d_min, 150.0, 0.25), np.arange(150.0, 800.0, 0.5),
                        np.arange(800.0, d_max, 1.0)])
    return t[(t >= d_min) & (t < d_max)]


class Relief:
    """Les grilles PRES et LOIN d'un projet."""

    def __init__(self, prefixe, dossier=None, grilles=None):
        """`grilles` (dict nom -> {mns, mnt, bb, res}) sert aux tests ; sinon on lit les npz."""
        self.prefixe = prefixe
        self.g = {}
        if grilles is not None:
            self.g = {k: dict(v) for k, v in grilles.items()}
            return
        for nom in ("pres", "loin"):
            f = chemin(prefixe, nom, dossier)
            if f.exists():
                L = np.load(f)
                self.g[nom] = dict(mns=L["mns"].astype(float), mnt=L["mnt"].astype(float),
                                   bb=np.asarray(L["bb"], float), res=float(L["res"]))
        if "pres" not in self.g:
            raise FileNotFoundError(f"{chemin(prefixe, 'pres', dossier)} absent : lancer "
                                    f"`python -m lidar_hd.telecharger {prefixe} ...`")

    def z(self, x, y, cle="mns"):
        """Altitude NGF (cle 'mns' ou 'mnt') : PRES tant qu'on y est, LOIN au-delà."""
        x = np.atleast_1d(np.asarray(x, float)); y = np.atleast_1d(np.asarray(y, float))
        v = _echant(self.g["pres"], cle, x, y)
        hors = np.isnan(v)
        if hors.any() and "loin" in self.g:
            v[hors] = _echant(self.g["loin"], cle, x[hors], y[hors])
        return v

    def sol(self, E, N):
        return float(self.z(E, N, "mnt")[0])

    def profil(self, E, N, azimuts, oeil, d_min=25.0, d_max=4400.0, paquet=400):
        """Horizon vu de (E, N) à `oeil` m au-dessus du MNT, par azimut de GRILLE (Lambert 93, deg).

        Rend (élévation max en deg, distance de l'objet qui la porte, sa hauteur sursol, z de l'oeil).
        `d_min` écarte le premier plan (haie de bord de route vue en branches, pas en ligne).
        Courbure terrestre et réfraction comprises. Le profil ne dépend que de la POSITION :
        cap, tangage et roulis ne font que le placer dans l'image."""
        azimuts = np.atleast_1d(np.asarray(azimuts, float))
        z_oeil = self.sol(E, N) + oeil
        t = distances(d_min, d_max)
        chute = t ** 2 * (1 - K_REFR) / (2 * RT)
        el_max = np.full(len(azimuts), np.nan); d_ = np.full(len(azimuts), np.nan); h_ = np.full(len(azimuts), np.nan)
        for k in range(0, len(azimuts), paquet):
            a = np.radians(azimuts[k:k + paquet])
            X = E + t[:, None] * np.sin(a)[None, :]
            Y = N + t[:, None] * np.cos(a)[None, :]
            S = self.z(X.ravel(), Y.ravel()).reshape(X.shape)
            el = np.degrees(np.arctan2(S - z_oeil - chute[:, None], t[:, None]))
            el = np.where(np.isnan(el), -90.0, el)
            i = el.argmax(axis=0); c = np.arange(el.shape[1])
            el_max[k:k + paquet] = el[i, c]; d_[k:k + paquet] = t[i]
            h_[k:k + paquet] = S[i, c] - self.z(X[i, c], Y[i, c], "mnt")
        return el_max, d_, h_, z_oeil

    def mnt_scene(self, pas=1.0):
        """Le MNT PRES rééchantillonné en `terrain.Mnt`, pour remplacer le RGE ALTI de la scène.

        ⚠️ SANS LUI, LA SCÈNE EST SUR LE RGE ALTI : 2,9 m trop bas sur une carrière remblayée, tables
        enfoncées (connaissances/photomontage-rge-alti-sous-les-tables.md)."""
        import terrain
        g = self.g["pres"]
        k = max(1, int(round(pas / g["res"])))
        zz = g["mnt"][::k, ::k][::-1]                    # terrain.Mnt : lignes = Y croissant
        x0 = g["bb"][0] + g["res"] * k / 2
        y0 = g["bb"][3] - g["res"] * k / 2 - (zz.shape[0] - 1) * pas
        return terrain.Mnt(x0, y0, pas, zz)
