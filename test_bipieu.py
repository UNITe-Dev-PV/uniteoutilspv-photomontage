#!/usr/bin/env python3
"""Tests des portiques a deux pieds.

L'exporteur ne montait qu'UNE file de poteaux, a mi-pente, sous une panne
unique. C'est un portique MONOPIEU, et il existe — mais une table fixe a 15
degres dont le bord bas est a 1,10 m et le bord haut a 3,00 m se tient
presque toujours sur DEUX files : un pied court devant, un pied long derriere.

⚠️ ET LE DEFAUT NE SE VOIT PAS SUR UNE VUE EN ENFILADE. A Bray-Saint-Aignan
(45), la vue DP 6 regarde a 20 degres de l'axe des rangees : la rangee de
devant masque le pied de toutes les autres, et un portique a un pied y est
indiscernable d'un portique a deux. C'est la vue DP 8, qui prend les rangees
de flanc a 69 degres, qui les separe — et c'est le chef de projet qui l'a vu,
sur un plan, avant le premier rendu.
"""
import math

import numpy as np
import pytest

import exporter_blender as EB
import lecture_dxf
import montage as M

L_RANGEE = 21.0
PROFONDEUR, BAS, HAUT = 6.92, 1.10, 2.95


def _table(L=L_RANGEE):
    """Une rangee qui court vers l'EST, module face au SUD."""
    return lecture_dxf.Table(q=[(0.0, PROFONDEUR, HAUT), (L, PROFONDEUR, HAUT),
                                (L, 0.0, BAS), (0.0, 0.0, BAS)])


def _scene():
    return lecture_dxf.Scene(tables=[_table()], lignes={})


def _plat(x, y):
    return 0.0


class _MntNul:
    def altitude(self, x, y):
        return 0.0


def _tables(**kw):
    return EB.geometrie_tables(_scene(), _MntNul(), _plat, **kw)


def _pieds(met):
    """Les pieds de poteaux : les sommets poses au sol, groupes par position.

    Un poteau fait deux quads opposes, donc quatre sommets au sol pour une
    seule file ; on les replie sur leur position en plan.
    """
    v = np.asarray(met["v"], float)
    bas = v[v[:, 2] <= v[:, 2].min() + 1e-6]
    vus = []
    for p in bas:
        if not any(np.linalg.norm(p[:2] - q[:2]) < 0.30 for q in vus):
            vus.append(p)
    return np.array(vus)


def _fractions_de_pente(met):
    """Ou les pieds tombent le long de la pente, en fraction de la profondeur.

    La rangee court vers l'est, la pente vers le nord : la fraction se lit
    donc directement sur y.
    """
    return np.unique(np.round(_pieds(met)[:, 1] / PROFONDEUR, 3))


# --------------------------------------------------------------------------


def test_sans_declaration_la_structure_reste_monopieu():
    """⚠️ QUATORZE DOSSIERS SONT DEJA MONTES ET VALIDES SUR UNE FILE. Le
    bipieu s'ajoute, il ne remplace pas."""
    _mod, met, *_ = _tables()
    fr = _fractions_de_pente(met)
    assert len(fr) == 1
    assert fr[0] == pytest.approx(M.FRACTION_PIEU, abs=0.01)


def test_la_charpente_sort_dans_son_propre_bloc_et_pas_dans_l_acier():
    """⚠️ SINON LE TRI PAR LA GEOMETRIE DEVIENT MUET. Les tests de `met`
    classent ses faces — un pieu est vertical, une panne horizontale, une
    diagonale ni l'un ni l'autre. Versee dans le meme bloc, la charpente y
    ajoutait trente-six diagonales et le contreventement du portique passait
    de 4 a 40. Les deux familles portent le meme materiau, restent deux
    objets."""
    *_, charpente = _tables(structure="bipieu")
    assert charpente["f"], "la charpente doit etre montee"
    met = _tables(structure="bipieu")[1]
    assert len(_diagonales(met)) == 4 * (len(_pieds(met)) // 2)


def test_la_charpente_porte_pannes_traverses_et_diagonales_de_travee():
    """Les trois familles relevees sur les references HOCH. Leur compte se
    deduit de la geometrie : `NB_PANNES - 1` pannes, une traverse par portique,
    et une diagonale par travee et par file."""
    import exporter_blender as EB
    *_, charpente = _tables(structure="bipieu")
    met = _tables(structure="bipieu")[1]
    portiques = len(_pieds(met)) // 2
    #: six faces par barre
    attendu = ((M.NB_PANNES - 1) + portiques
               + (portiques - 1) * len(M.FRACTIONS_BIPIEU)) * 6
    assert len(charpente["f"]) == attendu, (
        f"{len(charpente['f'])} faces pour {attendu} attendues "
        f"({portiques} portiques)")


def test_la_charpente_reste_SOUS_le_plan_des_modules():
    """Une panne qui perce la nappe se voit par-dessus : on verifie qu'aucun
    sommet de charpente ne monte au-dessus du bord haut des modules."""
    mod, _met, _cadre, _lo, charpente = _tables(structure="bipieu")
    assert max(v[2] for v in charpente["v"]) <= max(v[2] for v in mod["v"])


def test_une_pose_muette_le_dit_et_nomme_le_rampant(capsys):
    """⚠️ LE DEFAUT SILENCIEUX EST LE CAS RARE. Le nombre de pieds ne traverse
    pas le contrat : il se redéclare dans la pose, et une pose qui l'oublie
    prenait le monopieu sans un mot — alors que `STRUCTURES` note que le
    bipieu est « de loin le plus courant ». Relevé le 23/10/2026 : les poses
    SV_Sud et P02 de Saint-Hilaire étaient muettes, et l'ombrière — 16,5 m de
    rampant — est sortie sur UN pieu par portique."""
    _tables()
    sortie = capsys.readouterr().out
    assert "NON DECLAREE" in sortie
    assert "monopieu" in sortie
    assert f"{PROFONDEUR:.2f}" in sortie, "le rampant doit être nommé"


def test_un_grand_rampant_muet_renvoie_au_bipieu(capsys):
    """Six mètres de rampant est la limite : au-delà, un portique à un pied
    n'est plus une hypothèse neutre et le message doit le dire."""
    grande = lecture_dxf.Table(q=[(0.0, 16.5, 5.9), (21.0, 16.5, 5.9),
                                  (21.0, 0.0, 2.5), (0.0, 0.0, 2.5)])
    EB.geometrie_tables(lecture_dxf.Scene(tables=[grande], lignes={}),
                        _MntNul(), _plat)
    sortie = capsys.readouterr().out
    assert "bipieu" in sortie and "declarez-le" in sortie


def test_en_bipieu_il_y_a_deux_files_de_poteaux():
    _mod, met, *_ = _tables(structure="bipieu")
    fr = _fractions_de_pente(met)
    assert len(fr) == 2, f"files trouvees : {fr}"
    assert tuple(fr) == pytest.approx(M.FRACTIONS_BIPIEU, abs=0.01)


def test_le_pied_arriere_est_nettement_plus_haut_que_l_avant():
    """C'est LA signature d'un portique a deux pieds vu de flanc : deux traits
    verticaux de hauteurs franchement differentes sous chaque rangee. A Bray,
    1,10 m au bord bas contre 3,00 m au bord haut."""
    _mod, met, *_ = _tables(structure="bipieu")
    v = np.asarray(met["v"], float)
    avant, arriere = sorted(M.FRACTIONS_BIPIEU)
    def _sommet(fr):
        y = fr * PROFONDEUR
        pres = v[np.abs(v[:, 1] - y) < 0.30]
        return float(pres[:, 2].max())
    assert _sommet(arriere) - _sommet(avant) == pytest.approx(
        (HAUT - BAS) * (arriere - avant), abs=0.05)
    assert _sommet(arriere) > 2.0 and _sommet(avant) < 2.0


def _pannes(met):
    """Les pannes : seules faces de l'acier a courir toute la rangee."""
    v = np.asarray(met["v"], float)
    return [f for f in met["f"] if np.ptp(v[f][:, 0]) > L_RANGEE / 2]


def test_chaque_file_porte_sa_panne():
    """Une panne par file : un pied qui ne porte rien ne tient rien, et une
    panne sans pied dessous flotte."""
    assert len(_pannes(_tables()[1])) == 1
    assert len(_pannes(_tables(structure="bipieu")[1])) == 2


def test_les_deux_pieds_se_posent_sur_la_MEME_longrine():
    """⚠️ C'EST LA RAISON D'ETRE DE LA LONGRINE TRANSVERSALE. Elle porte le
    pied avant ET le pied arriere d'un cadre ; une longrine par pied n'aurait
    aucun sens, et deux longrines decalees non plus."""
    _mod, met, _cadre, lo, _ch = _tables(structure="bipieu", fondation="longrines")
    boites = np.asarray(lo["v"], float).reshape(-1, 24, 3)
    pieds = _pieds(met)
    assert len(pieds) == 2 * len(boites), (
        f"{len(pieds)} pieds pour {len(boites)} longrines")
    for p in pieds:
        dedans = [b for b in boites
                  if (b[:, 0].min() - 0.01 <= p[0] <= b[:, 0].max() + 0.01
                      and b[:, 1].min() - 0.01 <= p[1] <= b[:, 1].max() + 0.01)]
        assert len(dedans) == 1, f"le pied {np.round(p, 2)} ne tombe sur aucune longrine"


def test_en_bipieu_sur_longrines_les_deux_pieds_partent_du_dessus():
    _mod, met, _cadre, _lo, _ch = _tables(structure="bipieu", fondation="longrines")
    assert min(v[2] for v in met["v"]) == pytest.approx(M.HAUTEUR_LONGRINE,
                                                        abs=1e-6)
    assert len(_fractions_de_pente(met)) == 2


def test_la_longrine_deborde_de_chaque_pied_de_ce_que_dit_la_planche():
    """Un lest qui s'arreterait au pied ne lesterait rien : la poutre deborde,
    de 0,50 m releves par `generateur-dp` sur la planche DP 4-3 de Pontivy.

    ⚠️ ET ELLE NE COUVRE PAS TOUTE LA TABLE. Une poutre calee sur les BORDS de
    la table aurait fait 6,22 m ici au lieu de 4,24 : une tout autre quantite
    de beton, et un lisere bien plus large au pied de chaque rangee.
    """
    *_, lo, _ch = _tables(structure="bipieu", fondation="longrines")
    b = np.asarray(lo["v"], float).reshape(-1, 24, 3)[0]
    avant, arriere = sorted(M.FRACTIONS_BIPIEU)
    assert b[:, 1].min() == pytest.approx(
        avant * PROFONDEUR - M.DEBORD_LONGRINE, abs=1e-6)
    assert b[:, 1].max() == pytest.approx(
        arriere * PROFONDEUR + M.DEBORD_LONGRINE, abs=1e-6)
    assert np.ptp(b[:, 1]) < PROFONDEUR


def test_une_structure_inconnue_est_refusee_bruyamment():
    with pytest.raises(ValueError, match="structure"):
        _tables(structure="tripieu")


def _diagonales(met):
    """Les membres qui ne sont ni une panne ni un poteau : ils penchent."""
    v = np.asarray(met["v"], float)
    return [f for f in met["f"]
            if 0.2 < np.ptp(v[f][:, 1]) < PROFONDEUR and np.ptp(v[f][:, 2]) > 0.2]


def test_le_monopieu_n_a_pas_de_contreventement():
    """⚠️ ON NE REJOUE PAS QUATORZE MONTAGES POUR UN MEMBRE DE 5 CM. Le
    triangle n'arrive qu'avec le bipieu, qui est neuf."""
    assert _diagonales(_tables()[1]) == []


def test_le_bipieu_porte_son_triangle_de_contreventement():
    """Deux diagonales par portique, et deux faces par diagonale."""
    bi = _tables(structure="bipieu")[1]
    portiques = len(_pieds(bi)) // 2
    assert len(_diagonales(bi)) == 4 * portiques


def test_les_deux_diagonales_se_rejoignent_au_gousset():
    """Un triangle qui ne se ferme pas ne tient rien : les deux diagonales
    montent au MEME point, a mi-rampant, sous la panne."""
    bi = _tables(structure="bipieu")[1]
    v = np.asarray(bi["v"], float)
    p = np.array([q for f in _diagonales(bi) for q in v[f]])
    sommet = p[p[:, 2] > p[:, 2].max() - 1e-6]
    assert sommet[:, 1].min() == pytest.approx(
        M.GOUSSET_RAMPANT * PROFONDEUR, abs=0.05)
    # et il est SOUS le plan des modules, pas dessus
    assert sommet[:, 2].max() < BAS + (HAUT - BAS) * M.GOUSSET_RAMPANT


def test_une_table_de_champ_n_a_pas_de_diagonale_de_travee():
    """⚠️ La grande diagonale de travée vient des ombrières HOCH (16 m de
    rampant). Une table fixe de champ — Saint-Cyr, 2V, 4,8 m — n'en porte pas :
    ses pannes et ses traverses suffisent. Montée sur Saint-Cyr, elle dessinait
    des croix de Saint-André entre des pieux qui n'en ont pas."""
    courte = lecture_dxf.Table(q=[(0.0, 4.8, 2.5 + 4.8 * 0.26),
                                  (21.0, 4.8, 2.5 + 4.8 * 0.26),
                                  (21.0, 0.0, 2.5), (0.0, 0.0, 2.5)])
    *_, ch = EB.geometrie_tables(lecture_dxf.Scene(tables=[courte], lignes={}),
                                 _MntNul(), _plat, structure="monopieu")
    assert 4.8 <= M.RAMPANT_OMBRIERE
    portiques = max(2, int(round(21.0 / M.ESPACEMENT_PIEUX)) + 1)
    #: six faces par barre : pannes et traverses seulement
    assert len(ch["f"]) == ((M.NB_PANNES - 1) + portiques) * 6
