#!/usr/bin/env python3
"""Tests des parcours avicoles sous ombrière.

CE QUE CES TESTS PROTÈGENT. Le plan ne porte aucune couche de parcours : leur
emprise est DÉDUITE des tables, et c'est une hypothèse de travail. Trois
choses doivent donc rester vraies — l'hypothèse s'efface dès qu'une couche
existe, elle ne déborde jamais l'enceinte ni les surfaces dures, et ce qui est
monté se tient à la hauteur annoncée.
"""
import math

import numpy as np
import pytest
from shapely.geometry import Point, Polygon

import lecture_dxf
import volieres as V

E0, N0 = 620000.0, 6550000.0


def _plat(x, y):
    return 100.0


def _table(x0=0.0, L=60.0, W=16.48):
    """Une table qui court vers l'EST, à `x0` mètres à l'est de la station."""
    a, b = E0 + x0, N0
    return lecture_dxf.Table(q=[(a, b + W, 103.0), (a + L, b + W, 103.0),
                                (a + L, b, 100.5), (a, b, 100.5)])


def _rect(cx, cy, L, l):
    return [(cx - L / 2, cy - l / 2), (cx + L / 2, cy - l / 2),
            (cx + L / 2, cy + l / 2), (cx - L / 2, cy + l / 2)]


def _scene(tables, **lignes):
    base = {"cloture": [{"pts": _rect(E0 + 100, N0 + 10, 400.0, 200.0),
                         "fermee": True, "couche": "Clôture"}]}
    base.update(lignes)
    return lecture_dxf.Scene(tables=tables, lignes=base)


def test_un_parcours_par_bloc_de_tables():
    """Deux tables écartées donnent deux enclos, pas un."""
    scn = _scene([_table(0.0), _table(200.0)])
    zones = V.emprises(scn)
    assert len(zones) == 2
    for z in zones:
        assert z.area > 60.0 * 16.0


def test_les_angles_du_parcours_sont_VIFS():
    """⚠️ Une clôture ne fait pas de quart de cercle : elle tourne net.
    `buffer` arrondit par défaut, ce qui donnerait un enclos en stade."""
    scn = _scene([_table(0.0)])
    z = V.emprises(scn)[0]
    #: un rectangle dilaté à angles vifs reste un rectangle : 4 ou 5 sommets
    assert len(z.exterior.coords) <= 6, (
        f"{len(z.exterior.coords)} sommets : les angles sont arrondis")
    boite = z.minimum_rotated_rectangle
    assert z.area == pytest.approx(boite.area, rel=0.02)


def test_une_couche_du_plan_prime_sur_la_regle_par_defaut():
    """⚠️ LA DÉDUCTION N'EST QU'UN DÉFAUT. Dès que le plan porte les parcours,
    c'est lui qui fait foi — on ne garde pas une hypothèse à côté d'une
    déclaration."""
    scn = _scene([_table(0.0)],
                 parcours=[{"pts": _rect(E0 + 20, N0 + 8, 30.0, 12.0),
                            "fermee": True, "couche": "Parcours"}])
    deduit = V.emprises(scn)[0]
    declare = V.emprises(scn, couche="parcours")[0]
    assert declare.area == pytest.approx(30.0 * 12.0, rel=0.05)
    assert declare.area < deduit.area


def test_le_parcours_ne_deborde_ni_l_enceinte_ni_les_surfaces_dures():
    scn = _scene([_table(0.0)])
    cl = Polygon(scn.lignes["cloture"][0]["pts"])
    piste = Polygon(_rect(E0 + 30, N0 + 8, 10.0, 60.0))
    zones = V.emprises(scn, durs=piste)
    for z in zones:
        assert z.difference(cl).area < 0.5
        assert z.intersection(piste).area < 0.5


def test_sans_table_et_sans_couche_on_ne_monte_rien():
    """Faute d'emprise, on ne devine pas : on ne monte rien et on le dit."""
    assert V.emprises(_scene([])) == []
    blocs = V.geometrie(_scene([]), _plat, E0, N0, verbose=False)
    assert all(not b["f"] for b in blocs.values())


def test_le_brise_vue_occupe_le_BAS_et_le_grillage_le_HAUT():
    """C'est la bande basse qui porte à cent mètres : 1,20 m font 9,4 px."""
    scn = _scene([_table(0.0)])
    b = V.geometrie(scn, _plat, E0, N0, filet=False, densite=0.0,
                    verbose=False)
    bv = np.array(b["brise_vue"]["v"], float)[:, 2] - 100.0
    gr = np.array(b["grillage"]["v"], float)[:, 2] - 100.0
    assert bv.min() == pytest.approx(0.0, abs=1e-6)
    assert bv.max() == pytest.approx(V.HAUTEUR_BRISE_VUE, abs=1e-6)
    assert gr.min() == pytest.approx(V.HAUTEUR_BRISE_VUE, abs=1e-6)
    assert gr.max() == pytest.approx(V.HAUTEUR_CLOTURE, abs=1e-6)


def test_la_cloture_du_parcours_passe_SOUS_la_nappe():
    """Elle retient des volailles, pas un troupeau, et le bord bas d'une
    ombrière est à 2,50 m : une clôture plus haute la percerait."""
    assert V.HAUTEUR_CLOTURE < 2.50
    assert V.HAUTEUR_FILET < 2.50


def test_le_filet_PEND_entre_ses_appuis():
    """⚠️ Un filet plan se lit comme une vitre. Ce sont les caténaires de
    Barbuise qui disent « filet »."""
    scn = _scene([_table(0.0)])
    b = V.geometrie(scn, _plat, E0, N0, densite=0.0, verbose=False)
    z = np.array(b["filet"]["v"], float)[:, 2] - 100.0
    assert b["filet"]["f"], "le filet doit etre monte"
    assert z.max() - z.min() > 0.05, "le filet doit pendre"
    assert z.max() <= V.HAUTEUR_FILET + 1e-6


def test_le_filet_se_declare_et_peut_ne_pas_etre_monte():
    """Vouhis n'en a pas, Barbuise si : ce n'est pas un automatisme."""
    scn = _scene([_table(0.0)])
    b = V.geometrie(scn, _plat, E0, N0, filet=False, verbose=False)
    assert not b["filet"]["f"]


def test_les_volailles_sont_DANS_le_parcours():
    scn = _scene([_table(0.0)])
    zone = V.emprises(scn)[0]
    b = V.geometrie(scn, _plat, E0, N0, filet=False, densite=0.05,
                    verbose=False)
    v = np.array(b["volaille"]["v"], float)
    assert len(v), "il doit y avoir des volailles"
    dehors = sum(1 for x, y, _z in v if not zone.buffer(0.5).contains(Point(x, y)))
    assert dehors == 0, f"{dehors} sommets de volaille hors du parcours"
    haut = v[:, 2].max() - 100.0
    assert 0.2 < haut < 0.6, f"une poule de {haut:.2f} m n'est pas une poule"


def test_la_densite_commande_le_nombre():
    scn = _scene([_table(0.0)])
    zone = V.emprises(scn)[0]
    for d in (0.02, 0.08):
        b = V.geometrie(scn, _plat, E0, N0, filet=False, densite=d,
                        verbose=False)
        #: deux boites par poule, CINQ faces chacune — quatre flancs et un
        #: dessus, pas de fond : une poule est posee au sol.
        n = len(b["volaille"]["f"]) / 10
        assert n == pytest.approx(zone.area * d, rel=0.15), (
            f"densite {d} : {n:.0f} volailles pour {zone.area * d:.0f} attendues")
