#!/usr/bin/env python3
"""Le gain de feuillage ne doit JAMAIS ecreter canal par canal.

⚠️ CE QUE L'ECRETAGE COUTAIT. `GAIN_FEUILLAGE` vaut (2,93 / 2,68 / 2,85) :
au-dela de 87 de releve, un canal sature. Une haie relevee a (101, 110, 76)
sur la vue Street View de Saint-Hilaire partait donc a (296, 295, 217) et
ressortait a (255, 255, 217) — rouge et vert soudes, saturation tombee de
0,27 a 0,15 — puis ses CRETES, multipliees par 1,26, atteignaient (255, 255,
255). Du blanc pur.

Le chef de projet, 21/10/2026 : « la haie apparait comme blanche/grise, et ne
fait pas du tout haie paysagere. On dirait presque des gros moutons ».

Le gain lui-meme est juste : il a ete mesure sur une haie a 334 m sous ciel
couvert, dont le releve etait sombre et ne saturait pas. C'est son APPLICATION
a un releve clair qui cassait la teinte.
"""
import pytest

import materiaux_proc as MP

RELEVE_SAINT_HILAIRE = (101.0, 110.0, 76.0)


def _saturation(c):
    return (max(c) - min(c)) / max(c)


def test_la_teinte_survit_a_un_releve_clair():
    b = MP._base_gagnee("haie", RELEVE_SAINT_HILAIRE, MP.GAIN_FEUILLAGE,
                        MP.CRETE_FEUILLAGE)
    attendue = _saturation([v * k for v, k in
                            zip(RELEVE_SAINT_HILAIRE, MP.GAIN_FEUILLAGE)])
    assert _saturation(b) == pytest.approx(attendue, abs=0.01), (
        "la normalisation doit etre un facteur COMMUN : un ecretage par canal "
        "rapproche les canaux et delave la haie")


def test_les_cretes_ne_deviennent_jamais_blanches():
    for releve in (RELEVE_SAINT_HILAIRE, (144.0, 166.0, 62.0),
                   (200.0, 210.0, 180.0), (48.0, 50.0, 31.0)):
        b = MP._base_gagnee("haie", releve, MP.GAIN_FEUILLAGE,
                            MP.CRETE_FEUILLAGE)
        crete = MP._teinte(b, MP.CRETE_FEUILLAGE)
        assert max(crete) <= 255.0 + 1e-6
        #: le vrai critere n'est pas la borne, c'est que la crete garde sa
        #: couleur : du blanc pur, c'est une saturation nulle.
        assert _saturation(crete) > 0.05, (
            f"crete delavee pour un releve {releve} : {crete}")


def test_un_releve_sombre_passe_inchange():
    """Le cas de la mesure d'origine ne doit pas bouger d'un pouce."""
    sombre = (48.0, 50.0, 31.0)
    b = MP._base_gagnee("haie", sombre, MP.GAIN_FEUILLAGE, MP.CRETE_FEUILLAGE)
    for got, (v, k) in zip(b, zip(sombre, MP.GAIN_FEUILLAGE)):
        assert got == pytest.approx(v * k)


def test_la_crete_du_materiau_et_celle_du_plafond_sont_LA_MEME():
    """Si les deux divergent, la normalisation ne protege plus rien.

    La constante est nommee pour cela : `feuillage` eclaircit ses cretes de
    `CRETE_FEUILLAGE` et `_base_gagnee` reserve exactement cette marge.
    """
    src = (MP.__file__).replace(".pyc", ".py")
    with open(src, encoding="utf-8") as f:
        texte = f.read()
    assert "_teinte(base, CRETE_FEUILLAGE)" in texte
    assert "_teinte(base, CRETE_CARTE)" in texte
    assert "_teinte(base, 1.26)" not in texte
    assert "_teinte(base, 1.32)" not in texte
