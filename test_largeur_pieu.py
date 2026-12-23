#!/usr/bin/env python3
"""La section d'un poteau suit ce qu'il porte, pas une constante.

⚠️ CE QU'UNE CONSTANTE UNIQUE COUTAIT. 0,12 m convient a une table de Rai —
7,09 m de rampant, tete de poteau a 2,05 m. Appliquee a l'ombriere de
Saint-Hilaire — 16,67 m de rampant, tete a plus de quatre metres, soit 2,3
fois la charge et 2 fois la hauteur de flambement — elle faisait lire la
structure comme une petite table posee trop haut. Le chef de projet l'a
releve avant le rendu : « sur des structures de ce type, les poteaux sont
donc plus gros ».
"""
import montage as M


def test_rai_ne_bouge_pas():
    """Le calage historique doit sortir inchange, sinon on rejoue 14 dossiers."""
    assert M.largeur_pieu(M.ESPACEMENT_PIEUX * 7.09, 2.05) == M.LARGEUR_PIEU


def test_une_ombriere_a_des_poteaux_plus_gros():
    petit = M.largeur_pieu(M.ESPACEMENT_PIEUX * 7.09, 2.05)
    grand = M.largeur_pieu(M.ESPACEMENT_PIEUX * 16.67, 4.2)
    assert grand > 1.6 * petit, (
        f"une ombriere de 16,7 m de rampant dont la tete est a 4,2 m doit "
        f"porter un profil nettement plus large : {grand:.3f} contre "
        f"{petit:.3f}")
    assert 0.18 <= grand <= 0.26, (
        f"{grand:.3f} m — hors du domaine des profils courants pour cette "
        f"portee (HEA 200 a HEA 240)")


def test_la_largeur_ne_descend_jamais_sous_la_base():
    """Une table minuscule ne doit pas rendre des poteaux filiformes."""
    assert M.largeur_pieu(1.0, 0.5) == M.LARGEUR_PIEU


def test_la_largeur_est_bornee_en_haut():
    assert M.largeur_pieu(10000.0, 50.0) <= 0.45


def test_la_loi_est_en_puissance_un_quart():
    """Seize fois la charge doit doubler la largeur, pas la multiplier par 16."""
    a = M.largeur_pieu(M.ESPACEMENT_PIEUX * 7.09, 2.05)
    b = M.largeur_pieu(M.ESPACEMENT_PIEUX * 7.09 * 16, 2.05)
    assert abs(b / a - 2.0) < 0.02
