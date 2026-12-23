#!/usr/bin/env python3
"""Tests synthétiques de `lidar_hd` : aucune donnée de projet, aucun réseau.

CE QUE CES TESTS PROTÈGENT. Les outils de calage et de composition ont été validés sur
Bédarieux en reproduisant au pixel près l'image livrée ; ici on fige les propriétés
géométriques qui font que cette reproduction tient : un mur se voit à l'élévation
attendue, la grille LOIN prend le relais hors de PRES, une rampe se retrouve malgré les
buissons, un décalage descend bien la colonne, la normale d'un axe est à droite.
"""
import math

import numpy as np
import pytest

from lidar_hd import composer as CP
from lidar_hd import pose as PS
from lidar_hd.calage_route import Axe, dist_poly
from lidar_hd.relief import Relief


def _grille(x0, y0, x1, y1, res, f):
    xs = np.arange(x0, x1, res) + res / 2
    ys = np.arange(y1, y0, -res) - res / 2            # nord en haut
    X, Y = np.meshgrid(xs, ys)
    z = f(X, Y)
    return dict(mns=z, mnt=np.zeros_like(z), bb=np.array([x0, y0, x1, y1], float), res=res)


def _relief_mur(h_mur=10.0, d_mur=100.0):
    """Sol plat à 0 ; un mur de h_mur m à d_mur m au nord de l'origine."""
    mur = lambda X, Y: np.where((Y > d_mur) & (Y < d_mur + 4), h_mur, 0.0)
    pres = _grille(-300, -300, 300, 300, 1.0, mur)
    loin = _grille(-3000, -3000, 3000, 3000, 4.0, lambda X, Y: np.full_like(X, 7.0))
    return Relief("test", grilles={"pres": pres, "loin": loin})


def test_un_mur_se_voit_a_l_elevation_attendue():
    R = _relief_mur()
    el, d, h, z = R.profil(0.0, 0.0, [0.0], oeil=1.6, d_min=25.0, d_max=250.0)
    attendu = math.degrees(math.atan2(10.0 - 1.6, d[0]))
    assert 100.0 <= d[0] <= 104.5
    assert el[0] == pytest.approx(attendu, abs=0.05)
    assert h[0] == pytest.approx(10.0, abs=0.5)


def test_la_grille_loin_prend_le_relais_hors_de_pres():
    R = _relief_mur()
    assert R.z(0.0, -50.0)[0] == pytest.approx(0.0)
    assert R.z(1000.0, 1000.0)[0] == pytest.approx(7.0)      # hors PRES : LOIN


def test_decaler_descend_la_colonne():
    a = np.zeros((20, 3)); a[5, :] = 1.0
    b = CP.decaler(a, np.array([0.0, 2.0, 4.0]))
    # le haut decouvert vaut NaN (une profondeur inconnue, pas une profondeur nulle)
    assert [int(np.nanargmax(b[:, k])) for k in range(3)] == [5, 7, 9]
    assert np.isnan(b[:4, 2]).all()


def test_la_rampe_ignore_les_buissons_plus_hauts_que_le_mnt():
    rng = np.random.default_rng(0)
    u = np.arange(500, 700)
    vrai = 1.5 + 0.05 * (u - 500)
    e = vrai + rng.normal(0, 0.8, len(u))
    e[::7] = -15.0                                   # buissons de la photo au-dessus du MNT : ne tirent pas
    dv = CP.rampe(u, e, 800)
    assert dv[600] == pytest.approx(1.5 + 0.05 * 100.5, abs=0.4)
    assert dv.min() >= 0 and dv.max() <= 10


def test_distance_point_polyligne():
    poly = np.array([[0.0, 0.0], [10.0, 0.0], [10.0, 10.0]])
    pts = np.array([[5.0, 3.0], [12.0, 5.0], [-4.0, 0.0]])
    assert dist_poly(pts, poly) == pytest.approx([3.0, 2.0, 4.0])


def test_la_normale_d_un_axe_est_a_droite():
    axe = Axe([[0.0, 0.0], [0.0, 100.0]], pas=0.5, lissage=1.0)   # vers le nord
    P, T, N = axe.au(50.0)
    assert T == pytest.approx([0.0, 1.0], abs=1e-6) and N == pytest.approx([1.0, 0.0], abs=1e-6)
    assert axe.s_de([3.0, 40.0]) == pytest.approx(40.0, abs=0.5)


def test_convergence_nulle_au_meridien_3():
    assert PS.convergence(3.0) == pytest.approx(0.0)
    assert PS.convergence(4.0) == pytest.approx(math.sin(math.radians(46.5)))
    assert PS.cap_grille(100.0, 4.0) < 100.0
