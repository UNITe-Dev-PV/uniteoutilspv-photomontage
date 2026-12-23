#!/usr/bin/env python3
"""Tests de l'effacement de l'existant à démolir, sur fond d'herbe.

CE QUE CES TESTS PROTÈGENT. Le sol peint recouvre l'emprise d'herbe rase mais
GARDE LA TEXTURE DE LA PHOTO : un poteau de clôture y survit en tache sombre à
sa propre forme. L'effacement passe donc avant, et il doit tenir deux
propriétés contraires — faire disparaître un trait que la teinte ne distingue
pas de l'herbe, et ne pas raboter l'herbe elle-même.
"""
import numpy as np
import pytest

import defrichement as D


def prairie(H=120, W=200, graine=3):
    """Herbe plausible : teinte verte et grain, sans aucune structure."""
    rng = np.random.default_rng(graine)
    a = np.zeros((H, W, 3), float)
    a[..., 0], a[..., 1], a[..., 2] = 93.0, 118.0, 48.0
    return np.clip(a + rng.normal(0, 7.0, (H, W, 3)), 0, 255)


def test_un_poteau_disparait_alors_que_sa_teinte_est_celle_de_l_herbe():
    """⚠️ C'EST LA FORME QUI TRIE, PAS LA TEINTE. Un poteau photographié dans
    une prairie prend le rebond vert de l'herbe : sur SV_Sud, 93,7 % des pixels
    de la zone où survivait la clôture passaient `est_herbe`. Le poteau de ce
    test est donc VERT lui aussi, seulement plus sombre — s'il disparaît, c'est
    bien sa forme qui l'a désigné."""
    a = prairie()
    a[30:100, 96:102] *= 0.68                      # un piquet, vert et sombre
    assert D.est_herbe(a)[60, 98], "le piquet doit passer pour de l'herbe"
    zone = np.ones(a.shape[:2], bool)
    out, n, _ = D.effacer_sur_herbe(a, zone, verbose=False)

    avant = abs(float(a[40:90, 96:102].mean() - a[40:90, 60:80].mean()))
    apres = abs(float(out[40:90, 96:102].mean() - out[40:90, 60:80].mean()))
    assert avant > 25, "le piquet doit être visible avant"
    assert apres < 0.25 * avant, f"piquet encore lisible : {apres:.1f} vs {avant:.1f}"
    assert n > 0


def test_une_prairie_nue_n_est_presque_pas_touchee():
    """Un faux positif ne coûte presque rien — on remplace par l'herbe des
    voisins — mais raboter la moitié d'une prairie ferait un aplat."""
    a = prairie(graine=11)
    zone = np.ones(a.shape[:2], bool)
    _out, n, _ = D.effacer_sur_herbe(a, zone, verbose=False)
    assert n / a[..., 0].size < 0.12, f"{n} px réécrits sur une prairie nue"


def test_hors_zone_rien_n_est_touche():
    """L'effacement suppose que ce qu'il recouvre sera démoli. Hors emprise,
    un poteau reste un poteau : il est dans la photo et il y restera."""
    a = prairie()
    a[30:100, 150:156] *= 0.68
    zone = np.zeros(a.shape[:2], bool)
    zone[:, :120] = True                           # le poteau est en dehors
    out, _n, _ = D.effacer_sur_herbe(a, zone, verbose=False)
    assert np.array_equal(out[:, 130:], a[:, 130:].astype(np.uint8))


def test_le_support_du_fond_exclut_ce_qu_on_efface():
    """⚠️ LA RÉGRESSION QUI A COÛTÉ UN TOUR. Première version : le fond était
    construit sur « c'est de l'herbe », donc SUR les poteaux, qui en font
    partie. Le fond s'assombrissait à leur endroit, l'écart tombait sous le
    seuil, et l'effacement ne les voyait plus. On vérifie ici que le fond, à
    l'endroit du poteau, vaut l'herbe et non le poteau."""
    a = prairie()
    a[30:100, 96:102] *= 0.68
    zone = np.ones(a.shape[:2], bool)
    forme = D.suspect_forme(a.mean(axis=2))
    fond = D._fond_herbe(a, zone & D.est_herbe(a) & ~forme)
    herbe = float(a[40:90, 60:80].mean())
    assert abs(float(fond[40:90, 96:102].mean()) - herbe) < 0.12 * herbe


def test_sans_herbe_lisible_on_ne_touche_a_rien_et_on_le_dit():
    """Une emprise entièrement bâtie n'a pas de fond à prolonger. On rend la
    photo telle quelle plutôt que d'inventer."""
    a = np.full((60, 60, 3), 40.0)                 # gris sombre, pas d'herbe
    out, n, gros = D.effacer_sur_herbe(a, np.ones((60, 60), bool), verbose=False)
    assert (n, gros) == (0, 0)
    assert np.array_equal(out, a.astype(np.uint8))


@pytest.mark.parametrize("sens", ["vertical", "horizontal"])
def test_un_trait_est_vu_dans_les_deux_sens(sens):
    """Un piquet est vertical, une lisse est horizontale, et les deux s'en
    vont. La médiane se prend donc le long des lignes ET des colonnes."""
    a = prairie()
    if sens == "vertical":
        a[20:110, 98:103] *= 0.7
        boite = (slice(30, 100), slice(98, 103))
    else:
        a[58:63, 20:180] *= 0.7
        boite = (slice(58, 63), slice(30, 170))
    assert D.suspect_forme(a.mean(axis=2))[boite].mean() > 0.5
