#!/usr/bin/env python3
"""Tests des ouvrages techniques : cotes lues au plan, portails, ouverture.

Aucun de ces tests ne lit un plan reel. Ils fabriquent leur geometrie, et
travaillent en coordonnees LAMBERT 93 — c'est-a-dire avec un nord de l'ordre de
6 750 000. Ce n'est pas un detail : le piege corrige ici tenait entierement a
cet ordre de grandeur.
"""
import math

import numpy as np
import pytest

import ouvrages_techniques as OT

E0, N0 = 622880.0, 6750700.0


def _rect(centre, cap, L, l, fermer=False):
    """Les quatre coins d'un rectangle, dans l'ordre, en Lambert 93."""
    t = math.radians(cap)
    u = np.array([math.sin(t), math.cos(t)])
    v = np.array([-u[1], u[0]])
    c = np.asarray(centre, float)
    pts = [tuple(c + u * (L / 2) * sx + v * (l / 2) * sy)
           for sx, sy in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    return pts + [pts[0]] if fermer else pts


class _Scene:
    def __init__(self, lignes):
        self.lignes = lignes


# --------------------------------------------------------------- l'anneau
def test_anneau_ne_confond_pas_deux_sommets_distants_en_lambert():
    """Le piege : `np.allclose` a une tolerance RELATIVE.

    rtol=1e-5 sur 6 750 000 vaut 67 m. Ecrit avec `np.allclose`, ce test
    retirait un sommet a tout secteur de portail — qui n'en a que trois — et
    plus aucun vantail n'etait reconnu : le plan semblait sans portail.
    """
    triangle = [(E0, N0), (E0 + 3.1, N0 + 1.5), (E0 + 1.5, N0 + 3.1)]
    assert len(OT.anneau(triangle)) == 3


def test_anneau_retire_bien_un_vrai_point_de_fermeture():
    carre = _rect((E0, N0), 30.0, 8.0, 6.0, fermer=True)
    assert len(carre) == 5
    assert len(OT.anneau(carre)) == 4


# ---------------------------------------------------------- le rectangle
@pytest.mark.parametrize("cap", [0.0, 17.5, 64.1, 90.0, 154.1])
def test_rectangle_mini_retrouve_cotes_et_cap(cap):
    pts = _rect((E0, N0), cap, 12.0, 3.0)
    (E, N), lu, L, l = OT.rectangle_mini(pts)
    assert (L, l) == pytest.approx((12.0, 3.0), abs=1e-6)
    assert (E, N) == pytest.approx((E0, N0), abs=1e-6)
    # Le cap est celui du grand cote, a 180 degres pres : un rectangle n'a pas
    # de sens de parcours.
    assert min(abs(lu - cap % 180.0), 180 - abs(lu - cap % 180.0)) < 1e-6


def test_rectangle_mini_refuse_une_polyligne_a_deux_points():
    """Les diagonales du symbole d'aire d'aspiration en sont."""
    assert OT.rectangle_mini([(E0, N0), (E0 + 7.1, N0 - 5.4)]) is None


# -------------------------------------------------------------- les cotes
def test_le_plan_prime_sur_le_gabarit_mais_pas_pour_la_hauteur():
    """La bache de Saint-Cyr : 8,08 x 7,40 au plan, 11,70 x 9,30 au gabarit.

    Montee au gabarit, elle debordait de 15 % de son aire hors de l'enceinte,
    et la cloture la traversait.

    La HAUTEUR reste celle du gabarit ici, faute de contrat. Avec un contrat,
    elle se choisit sur l'empreinte — voir `test_catalogue.py`, ou cette meme
    empreinte designe la « Citerne incendie — 60 », haute de 1,50 m.
    """
    g = OT._cotes(None, "citerne", OT.GABARITS["citerne"], mesure=(8.08, 7.40))
    assert (g["L"], g["l"]) == pytest.approx((8.08, 7.40))
    assert g["h"] == pytest.approx(OT.GABARITS["citerne"]["h"])


def test_sans_plan_le_gabarit_reprend_la_main():
    """⚠️ LE GABARIT CITERNE A ETE CORRIGE LE 30/09/2026.

    Il valait 11,7 x 8,9 x 1,50, ce qui melangeait l'empreinte de la citerne
    de 120 m3 et la hauteur de celle de 60. Le catalogue UNITe, arrive avec le
    contrat de Saint-Cyr IND07, donne « Citerne incendie — 120 » a
    11,7 x 9,3 x 1 m — et le trace du plan mesure 11,70 x 9,32 sur les deux
    sites qui en portent une.
    """
    g = OT._cotes(None, "citerne", OT.GABARITS["citerne"], mesure=None)
    assert (g["L"], g["l"], g["h"]) == pytest.approx((11.7, 9.3, 1.0))


def test_ordre_cotes_fait_foi_et_non_la_position_dans_la_chaine():
    """Un PTR se cote « largeur x longueur x hauteur ». Lu dans l'ordre, il
    sort tourne d'un quart de tour, et rien ne le signale."""
    p = {"cotes_normalisees": [{"ouvrage": "PTR",
                                "ordre_cotes": "largeur x longueur x hauteur",
                                "dimensions": "3,00 x 10,00 x 3,00"}]}
    g = OT._cotes(p, "ptr", OT.GABARITS["ptr"], mesure=None)
    assert (g["L"], g["l"]) == pytest.approx((10.0, 3.0))


# ----------------------------------------------------------- les portails
def _vantail(pivot, bout, rayon=3.5):
    """Un secteur de battement : pivot, et deux rayons vers l'exterieur."""
    p, b = np.asarray(pivot, float), np.asarray(bout, float)
    u = (b - p) / np.hypot(*(b - p))
    w = np.array([-u[1], u[0]])
    # Ordre volontairement quelconque : la pointe ne doit pas dependre du rang.
    return [tuple(p + u * rayon), tuple(p + w * rayon), tuple(p)]


def test_un_portail_est_le_segment_de_cloture_entre_deux_pivots():
    a, b = (E0 + 9.734, N0 + 1.336), (E0 + 6.678, N0 + 7.633)
    scn = _Scene({
        "cloture": [{"pts": [(E0 + 11.86, N0 + 0.74), a, b,
                             (E0 + 9.60, N0 + 10.78)], "fermee": False}],
        "portail": [{"pts": _vantail(a, b)}, {"pts": _vantail(b, a)}],
    })
    p = OT.portails(scn)
    assert len(p) == 1
    (E, N), cap, L = p[0]
    assert L == pytest.approx(7.0, abs=0.01)
    assert (E, N) == pytest.approx(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
    assert cap == pytest.approx(
        math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])), abs=1e-6)


def test_six_vantaux_font_trois_portails_et_non_six():
    """Le defaut releve : quinze traces, quinze portails emmeles."""
    scn = {"cloture": [], "portail": []}
    for k in range(3):
        a = (E0 + 20 * k, N0)
        b = (E0 + 20 * k + 7.0, N0)
        scn["cloture"].append({"pts": [(a[0] - 5, a[1]), a, b, (b[0] + 5, b[1])],
                               "fermee": False})
        scn["portail"] += [{"pts": _vantail(a, b)}, {"pts": _vantail(b, a)}]
    assert len(OT.portails(_Scene(scn))) == 3


def test_sans_cloture_les_pivots_s_apparient_quand_meme():
    a, b = (E0, N0), (E0 + 6.0, N0)
    scn = _Scene({"cloture": [],
                  "portail": [{"pts": _vantail(a, b)}, {"pts": _vantail(b, a)}]})
    p = OT.portails(scn)
    assert len(p) == 1 and p[0][2] == pytest.approx(6.0)


def test_un_ecartement_invraisemblable_ne_fait_pas_un_portail():
    a, b = (E0, N0), (E0 + 60.0, N0)
    scn = _Scene({"cloture": [],
                  "portail": [{"pts": _vantail(a, b)}, {"pts": _vantail(b, a)}]})
    assert OT.portails(scn) == []


# ------------------------------------------------- l'ouverture de cloture
def test_la_cloture_s_ouvre_au_portail():
    """Sans cela le grillage traverse le vantail — vu sur la vue 4."""
    import exporter_blender as EB

    a, b = (E0, N0), (E0 + 7.0, N0)
    scn = _Scene({"cloture": [{"pts": [(E0 - 30.0, N0), a, b, (E0 + 37.0, N0)],
                               "fermee": False}]})
    plein, _ = EB.geometrie_cloture(scn, lambda x, y: 100.0, E0, N0)
    ouvert, _ = EB.geometrie_cloture(
        scn, lambda x, y: 100.0, E0, N0,
        ouvertures=[((a[0] + b[0]) / 2, N0, 7.0 / 2 + 0.6)])
    assert len(ouvert["f"]) < len(plein["f"])
    # Aucun piquet ne subsiste dans l'ouverture.
    V = np.array(ouvert["v"], float)
    if len(V):
        assert not np.any(np.hypot(V[:, 0] - (E0 + 3.5), V[:, 1] - N0) < 3.5)


# ------------------------------------------------------- surfaces dures
def _aire_bloc(bloc):
    """Aire au sol d'un bloc triangule."""
    v = np.asarray(bloc["v"], float)
    def aire(f):
        a, b, c = v[f[0]][:2], v[f[1]][:2], v[f[2]][:2]
        return abs((b[0] - a[0]) * (c[1] - a[1])
                   - (c[0] - a[0]) * (b[1] - a[1])) / 2
    return sum(aire(f) for f in bloc["f"])


def test_la_grave_est_l_union_du_plan_et_rien_de_plus():
    """La regle qui a demande quatre iterations pour etre posee.

    Les tabliers fabriques par `geometrie_poste` et `geometrie_citerne`
    ajoutaient 356 m2 de grave absents du plan, qui se recouvraient entre eux
    et debordaient sur la cloture et la haie.
    """
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    # Deux surfaces qui se CHEVAUCHENT, comme piste et plateforme sur un plan.
    p1 = _rect((E0, N0), 0.0, 10.0, 6.0, fermer=True)
    p2 = _rect((E0 + 4.0, N0), 0.0, 10.0, 6.0, fermer=True)
    scn = _Scene({"piste": [{"pts": p1, "couche": "UNI_VRD_Piste"}],
                  "plateforme": [{"pts": p2, "couche": "UNI_VRD_Plateforme"}]})
    bloc = OT.surfaces(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    attendu = unary_union([Polygon(OT.anneau(p1)), Polygon(OT.anneau(p2))]).area
    # 10 x 6 chacun, decales de 4 m : 2 m de recouvrement sur 10 m de long.
    assert attendu == pytest.approx(100.0)       # 60 + 60 - 20
    # ⚠️ LE BORD D'UNE PISTE ONDULE DEPUIS LE 03/10/2026, et c'est voulu : un
    # bord au cordeau fait lire la grave comme une dalle posee sur la photo.
    # L'aire n'est donc plus exacte au millionieme. Elle reste tres proche —
    # l'ondulation est de moyenne nulle, mesure +0,08 % ici — et la tolerance
    # mord largement sur ce que ce test protege : les tabliers fabriques
    # ajoutaient 356 m2 sur 684, soit +52 %.
    assert _aire_bloc(bloc) == pytest.approx(attendu, rel=0.01)
    # et la vraie garantie : RIEN n'est pose hors du plan, a l'ondulation pres.
    rendu = unary_union(OT.trianguler_surface(
        unary_union(OT._polygones_durs(scn, E0, N0, 400.0))))
    hors = rendu.difference(unary_union(
        [Polygon(OT.anneau(p1)), Polygon(OT.anneau(p2))]).buffer(
            OT.BORD_AMPLITUDE * 1.5)).area
    assert hors < 1e-6 * attendu, f"{hors:.2f} m2 de grave hors du plan"


def test_la_bache_ne_pose_aucune_grave():
    """Le plan ne lui dessine pas de plateforme : on ne lui en met pas."""
    bache = _rect((E0 + 11.4, N0 + 16.2), 64.1, 8.08, 7.40, fermer=True)
    scn = _Scene({"sdis": [{"pts": bache, "couche": "UNI_SDIS_Bache_incendie"}]})
    blocs, _ouv, _reg = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    assert "pvc" in blocs
    assert "grave" not in blocs


def test_l_aire_d_aspiration_passe_par_les_surfaces_et_une_seule_fois():
    aire = _rect((E0 + 6.0, N0 + 13.5), 154.1, 8.0, 4.0, fermer=True)
    scn = _Scene({"sdis": [{"pts": aire, "couche": "UNI_SDIS_Aire_d-aspiration"},
                           # les deux diagonales du symbole : pas des aires
                           {"pts": [aire[0], aire[2]], "couche": "UNI_SDIS_Aire_d-aspiration"},
                           {"pts": [aire[1], aire[3]], "couche": "UNI_SDIS_Aire_d-aspiration"}]})
    blocs, _ouv, _reg = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    assert _aire_bloc(blocs["grave"]) == pytest.approx(32.0, rel=1e-6)
    assert "pvc" not in blocs


# --------------------------- un polygone qui en contient un autre est un sol
def test_un_polygone_englobant_est_une_plateforme_pas_un_second_batiment():
    """Sarnois IND10b : `VAL-PDL` contient `UNI_PDL` en entier.

    Monter les deux donnait deux postes empiles, dont le plus gros debordait a
    65 % hors de l'enceinte. La nidification tranche sans deviner d'apres le
    nom de la couche : un batiment n'en contient pas un autre.
    """
    dedans = _rect((E0, N0), 50.4, 12.0, 3.0, fermer=True)
    dehors = _rect((E0, N0), 50.4, 15.3, 6.3, fermer=True)
    scn = _Scene({"pdl": [{"pts": dehors, "couche": "VAL-PDL"},
                          {"pts": dedans, "couche": "UNI_PDL"}]})
    assert [o["couche"] for o in OT.englobants(scn)] == ["VAL-PDL"]

    blocs, _ouv, registre = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0,
                                        verbose=False)
    # Un seul poste monte, et c'est l'interieur.
    assert [r["couche"] for r in registre] == ["UNI_PDL"]
    # L'exterieur est devenu de la grave, a son aire exacte.
    assert _aire_bloc(blocs["grave"]) == pytest.approx(15.3 * 6.3, rel=1e-6)


def test_deux_ouvrages_voisins_mais_disjoints_restent_deux_ouvrages():
    """Les trois PDL de Saint-Cyr s'aboutent sans se contenir."""
    a = _rect((E0, N0), 64.1, 12.0, 3.0, fermer=True)
    b = _rect((E0 + 4.0, N0 + 4.0), 64.1, 12.0, 1.5, fermer=True)
    scn = _Scene({"pdl": [{"pts": a, "couche": "UNI_PDL"},
                          {"pts": b, "couche": "UNI_PDL"}]})
    assert OT.englobants(scn) == []


# ------------------------------------------- reprendre un portail existant
def _scene_a_portail():
    """Une clôture droite de 30 m, avec un portail de 7 m en son milieu."""
    a, b = (E0 + 11.5, N0), (E0 + 18.5, N0)
    return _Scene({
        "cloture": [{"pts": [(E0, N0), a, b, (E0 + 30.0, N0)], "fermee": False}],
        "portail": [{"pts": _vantail(a, b)}, {"pts": _vantail(b, a)}],
    })


def test_portail_non_monte_laisse_quand_meme_l_ouverture():
    """Le projet qui REPREND un portail existant ne doit pas en dessiner un.

    A Lihons, la notice declare l'acces « par l'entree existante » et la photo
    montre ce portail, ouvert : monter le notre par-dessus donnait deux
    portails cote a cote. Mais l'OUVERTURE, elle, reste indispensable — sans
    elle le grillage barre l'entree.
    """
    scn = _scene_a_portail()
    avec, ouv_avec, _ = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    sans, ouv_sans, _ = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False,
                                    portails_montes=False)
    assert len(ouv_avec) == len(ouv_sans) == 1, "l'ouverture existe dans les deux cas"
    assert ouv_sans[0][:2] == ouv_avec[0][:2], "et elle est au meme endroit"
    assert avec["menuiserie"]["f"], "le cas temoin doit bien monter un vantail"
    assert "menuiserie" not in sans, "aucun vantail ne doit etre monte"


def test_le_defaut_est_de_monter_le_portail():
    """Les montages anterieurs ne portent pas le drapeau : ils gardent leur vantail."""
    scn = _scene_a_portail()
    blocs, _ouv, _reg = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    assert blocs["menuiserie"]["f"]


# --------------------------------------------- les accessoires de la citerne
def test_une_citerne_montee_par_ouvrages_porte_ses_accessoires():
    """La bache ne doit pas sortir nue de ce chemin-la.

    `accessoires_citerne` — col de cygne, trappe de visite, raccord pompier et
    ses plaques — existait depuis la planche PC5, mais n'etait appele que par
    la scene de catalogue. Monte par `ouvrages`, le volume sortait lisse.
    """
    scn = _Scene({"sdis": [{"pts": _rect((E0, N0 + 40), 12.0, 11.7, 8.9,
                                         fermer=True),
                            "couche": "UNI_SDIS_citerne"}]})
    blocs, _ouv, _reg = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    assert blocs["pvc"]["f"], "la membrane doit etre montee"
    for m in ("acier", "pompier", "plaque"):
        assert m in blocs and blocs[m]["f"], f"accessoire manquant : {m}"


def test_sans_voie_au_plan_le_raccord_se_rabat_sur_l_observateur():
    """A DEFAUT DE VOIE, on garde l'ancien choix : le long pan vu de l'oeil.

    Ce n'est plus la regle mais le repli — voir le test suivant. Il tient pour
    les plans qui ne portent aucune piste, ou la seule information disponible
    est d'ou l'on regarde.

    ⚠️ Le cap compte dans la formulation du test : a cap 0 les longs pans
    regardent l'est et l'ouest, et un oeil pose plein sud tombe dans le plan
    median — le choix du cote y est degenere, pas faux. On interroge donc une
    citerne en travers, cap 90, dont les longs pans regardent le nord et le sud.
    """
    import numpy as np
    scn = _Scene({"sdis": [{"pts": _rect((E0, N0 + 40), 90.0, 11.7, 8.9,
                                         fermer=True),
                            "couche": "UNI_SDIS_citerne"}]})
    blocs, _o, _r = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    v = np.array(blocs["pompier"]["v"], float)
    assert v[:, 1].mean() < N0 + 40, "le raccord doit etre du cote de l'oeil"


def test_le_raccord_pompier_donne_sur_la_voie_engin():
    """⚠️ ET LA VOIE PRIME SUR L'OEIL, MEME QUAND ELLE EST DERRIERE.

    Un raccord pompier est l'endroit ou l'engin du SDIS se branche : il donne
    sur la piste, qu'on le voie ou non. Pose « du cote qui regarde
    l'observateur », il se retrouvait coince entre la bache et la cloture.
    Releve du 25/10/2026 a Saint-Hilaire : la piste est du cote OPPOSE a
    l'observateur pour les DEUX citernes du projet, et le chef de projet l'a
    vu — « la il est cote cloture donc inaccessible ».

    La piste est ici au NORD de la citerne, l'oeil au SUD : le raccord doit
    partir au nord.
    """
    import numpy as np
    scn = _Scene({
        "sdis": [{"pts": _rect((E0, N0 + 40), 90.0, 11.7, 8.9, fermer=True),
                  "couche": "UNI_SDIS_citerne"}],
        "piste": [{"pts": _rect((E0, N0 + 60), 90.0, 30.0, 6.0, fermer=True),
                   "couche": "Piste légère (6 m)"}],
    })
    blocs, _o, _r = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    v = np.array(blocs["pompier"]["v"], float)
    assert v[:, 1].mean() > N0 + 40, "le raccord doit donner sur la piste"


def test_la_voie_la_plus_proche_ignore_ce_qui_n_est_pas_carrossable():
    """Une haie ou une cloture n'est pas une voie engin."""
    scn = _Scene({"haie": [{"pts": _rect((E0, N0 + 45), 0.0, 40.0, 2.0),
                            "couche": "Haie à créer"}]})
    assert OT.voie_la_plus_proche(scn, E0, N0 + 40) is None
    scn2 = _Scene({"piste": [{"pts": _rect((E0 + 25, N0 + 40), 0.0, 20.0, 6.0),
                              "couche": "Piste légère (6 m)"}]})
    p = OT.voie_la_plus_proche(scn2, E0, N0 + 40)
    assert p is not None and p[0] > E0, "la piste est a l'est"


def test_l_ouverture_degage_les_vantaux_rabattus():
    """Un portail non monte est un portail OUVERT : ses vantaux longent la clôture.

    Le defaut releve a Lihons : le premier poteau au-dela d'une ouverture de
    L/2 tombait derriere le vantail que montre la photo, et s'y lisait comme
    une bande beige entre le montant et les barreaux.
    """
    scn = _scene_a_portail()
    _b, ouv_avec, _r = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False)
    _b, ouv_sans, _r = OT.ouvrages(scn, lambda x, y: 100.0, E0, N0, verbose=False,
                                   portails_montes=False)
    assert len(ouv_avec) == len(ouv_sans) == 1
    assert ouv_sans[0][2] == pytest.approx(ouv_avec[0][2] * 2 - 0.20, abs=0.01)
    assert ouv_sans[0][:2] == ouv_avec[0][:2], "le centre ne bouge pas"


# ------------------------------------------- la plateforme nivelee
def _sol_en_pente(pente):
    """Terrain qui monte de `pente` vers l'est."""
    return lambda x, y: 100.0 + pente * (x - E0)


def test_sur_terrain_plat_la_citerne_garde_sa_dalle_au_terrain_naturel():
    """Les sites plats ne bougent pas, et les montages livres non plus."""
    import exporter_equipements as EE
    geo = {"c": dict(centre=(E0, N0 + 40), angle=0.0, L=11.7, l=8.9)}
    assert EE.niveau_plateforme(geo, (11.7, 8.9), 2.0, lambda x, y: 100.0,
                                "c") is None


def test_sous_la_pente_la_dalle_se_nivelle_AU_NIVEAU_AMONT():
    """⚠️ PAS A LA MOYENNE. Une dalle calee a la moyenne est EXCAVEE du cote
    haut, et comme l'observateur est souvent de ce cote-la, la crete du deblai
    passe devant le pied de l'ouvrage : la citerne reste « a moitie enterree »
    derriere son propre talus. Une plateforme de citerne draine, donc elle se
    cale sur son bord amont et le reste est du remblai."""
    import exporter_equipements as EE
    sol = _sol_en_pente(0.09)
    geo = {"c": dict(centre=(E0, N0 + 40), angle=0.0, L=11.7, l=8.9)}
    niv = EE.niveau_plateforme(geo, (11.7, 8.9), 2.0, sol, "c")
    moyen = sol(E0, N0 + 40)
    assert niv is not None
    assert niv > moyen, "la dalle ne doit pas rester a la moyenne"
    #: le bord amont, lu sur la dalle elle-meme : le test ne suppose pas
    #: comment `_base` oriente L et l.
    _pvc, plat = EE.geometrie_citerne(geo, moyen, cote=(11.7, 8.9), haut=1.50,
                                      cle="c", sol=sol)
    v = np.array(plat["v"], float)
    dessus = v[np.abs(v[:, 2] - niv) < 0.02]
    amont = max(sol(x, y) for x, y, _z in dessus)
    #: le 95e centile ignore volontairement le coin extreme — il ne faut pas
    #: qu'un point haut isole du MNT dicte toute la plateforme. On verifie donc
    #: que la dalle est AU BORD AMONT a un decimetre pres, pas qu'elle y colle.
    assert amont - 0.15 <= niv <= amont + 0.02, (
        f"dalle a {niv:.2f}, bord amont a {amont:.2f}, moyenne a {moyen:.2f}")


def test_la_bache_et_ses_accessoires_prennent_le_niveau_de_la_dalle():
    """Sinon ils s'enfoncent ou flottent de la hauteur du nivellement."""
    import exporter_equipements as EE
    sol = _sol_en_pente(0.09)
    geo = {"c": dict(centre=(E0, N0 + 40), angle=0.0, L=11.7, l=8.9)}
    niv = EE.niveau_plateforme(geo, (11.7, 8.9), 2.0, sol, "c")
    pvc, _plat = EE.geometrie_citerne(geo, sol(E0, N0 + 40), cote=(11.7, 8.9),
                                      haut=1.50, cle="c", sol=sol)
    v = np.array(pvc["v"], float)
    assert v[:, 2].min() == pytest.approx(niv + 0.01, abs=0.02)
    acc = EE.accessoires_citerne(geo, sol(E0, N0 + 40), cote=(11.7, 8.9),
                                 haut=1.50, cle="c", sol=sol)
    pied = np.array(acc[1]["v"], float)[:, 2].min()
    assert pied == pytest.approx(niv + 0.01, abs=0.05)


def test_la_dalle_porte_son_talus_jusqu_au_terrain():
    """⚠️ UNE DALLE SEULE FLOTTE DU COTE BAS. C'est ce qui se lisait comme
    « pas entierement sur sa plateforme » : le talus n'est pas un ornement,
    c'est lui qui raccorde la dalle au terrain naturel."""
    import exporter_equipements as EE
    sol = _sol_en_pente(0.09)
    geo = {"c": dict(centre=(E0, N0 + 40), angle=0.0, L=11.7, l=8.9)}
    niv = EE.niveau_plateforme(geo, (11.7, 8.9), 2.0, sol, "c")
    _pvc, plat = EE.geometrie_citerne(geo, sol(E0, N0 + 40), cote=(11.7, 8.9),
                                      haut=1.50, cle="c", sol=sol)
    v = np.array(plat["v"], float)
    assert len(plat["f"]) > 10, "la dalle seule ferait une face"
    assert v[:, 2].min() < niv - 0.30, "le talus doit descendre au terrain"
    assert v[:, 2].max() == pytest.approx(niv, abs=0.05)


def test_la_plateforme_de_citerne_perce_le_capteur_d_ombre():
    """⚠️ SINON LA BACHE LEVITE. Une plateforme nivelee est une surface DURE :
    le terrain naturel n'existe plus dessous. Laissee hors des trous, elle se
    fait traverser par le capteur — qui suit le MNT — du cote amont, et laisse
    un vide du cote aval. Releve du 27/10/2026 : « la citerne semble leviter au
    dessus du sol », et « la forme de sa plateforme est etrange, pas du tout
    rectangulaire ». C'est le meme defaut que le local technique de Sarnois,
    et la meme reponse : la separation se fait EN PLAN.

    La couche SDIS ecarte la bache des surfaces dures — « la bache est un
    volume ». C'est vrai du volume, pas de sa plateforme."""
    from shapely.ops import unary_union
    scn = _Scene({"sdis": [{"pts": _rect((E0, N0 + 40), 0.0, 11.7, 8.9,
                                         fermer=True),
                            "couche": "UNI_SDIS_citerne"}]})
    plat = lambda x, y: 100.0
    pente = _sol_en_pente(0.09)
    sans = OT._polygones_durs(scn, E0, N0, 400.0)
    sur_plat = OT._polygones_durs(scn, E0, N0, 400.0, sol=plat)
    sur_pente = OT._polygones_durs(scn, E0, N0, 400.0, sol=pente)
    assert not sans, "sans terrain, rien ne change"
    assert not sur_plat, "sur terrain plat, pas de plateforme donc pas de trou"
    assert sur_pente, "sous la pente, la plateforme doit percer le capteur"
    aire = unary_union(sur_pente).area
    assert aire > (11.7 + 4) * (8.9 + 4), (
        f"le trou ({aire:.0f} m2) doit couvrir la dalle ET son talus")


def test_le_terrassement_ne_deborde_pas_de_l_enceinte():
    """⚠️ UNE PLATEFORME NE PASSE PAS DE L'AUTRE COTE DU GRILLAGE. A
    Saint-Hilaire la citerne sud n'est qu'a 1,79 m de la cloture : a 2,00 m de
    marge, 11 m2 de dalle et de talus — 6 % — sortaient de l'enceinte, et la
    dalle y perdait sa reference au sol. On RABOTE la marge plutot que de
    decouper la dalle : un rectangle rabote reste un rectangle."""
    import exporter_equipements as EE
    from shapely.geometry import Polygon
    sol = _sol_en_pente(0.09)
    centre, ang, cote = (E0, N0 + 40), 0.0, (11.7, 8.9)
    geo = {"c": dict(centre=centre, angle=ang, L=cote[0], l=cote[1])}
    niv = EE.niveau_plateforme(geo, cote, 2.0, sol, "c")
    #: une enceinte qui laisse 2,5 m autour de l'empreinte : de quoi loger la
    #: dalle et son talus, mais pas avec 2,00 m de marge.
    lim = Polygon(EE._base(centre, ang, cote[0] + 5.0, cote[1] + 5.0)[3])
    assert EE.marge_admissible(centre, ang, cote, 2.0, niv, sol, None) == 2.0
    m = EE.marge_admissible(centre, ang, cote, 2.0, niv, sol, lim)
    assert m < 2.0, "la marge doit etre rabotee"
    toe = Polygon(EE.contour_plateforme(centre, ang, cote, m, niv, sol))
    assert toe.difference(lim).area <= 0.05, (
        f"a marge {m:.2f} il reste {toe.difference(lim).area:.2f} m2 dehors")


def test_sans_enceinte_connue_la_marge_ne_bouge_pas():
    """Un plan sans clôture garde le comportement d'avant."""
    import exporter_equipements as EE
    sol = _sol_en_pente(0.09)
    geo = {"c": dict(centre=(E0, N0 + 40), angle=0.0, L=11.7, l=8.9)}
    niv = EE.niveau_plateforme(geo, (11.7, 8.9), 2.0, sol, "c")
    assert EE.marge_admissible((E0, N0 + 40), 0.0, (11.7, 8.9), 2.0, niv,
                               sol, None) == 2.0
    scn = _Scene({"sdis": [{"pts": _rect((E0, N0 + 40), 0.0, 11.7, 8.9,
                                         fermer=True),
                            "couche": "UNI_SDIS_citerne"}]})
    assert OT.enceinte(scn) is None


def test_un_terrassement_qui_ne_tient_pas_le_dit(capsys):
    """Si même la marge minimale déborde, c'est l'ouvrage qui ne tient pas dans
    son enceinte. On rend le minimum, mais on ne le cache pas : c'est au plan
    d'être repris."""
    import exporter_equipements as EE
    from shapely.geometry import Polygon
    sol = _sol_en_pente(0.09)
    centre, ang, cote = (E0, N0 + 40), 0.0, (11.7, 8.9)
    geo = {"c": dict(centre=centre, angle=ang, L=cote[0], l=cote[1])}
    niv = EE.niveau_plateforme(geo, cote, 2.0, sol, "c")
    serre = Polygon(EE._base(centre, ang, cote[0] + 1.0, cote[1] + 1.0)[3])
    EE.marge_admissible(centre, ang, cote, 2.0, niv, sol, serre)
    assert "hors de l'enceinte" in capsys.readouterr().out


def test_la_bache_POSE_sur_sa_dalle_et_on_le_verifie_en_ALTITUDE():
    """⚠️ UN ECART D'IMAGE NE PROUVE RIEN, SEULE L'ALTITUDE COMPTE.

    La dalle recevait `zsol` — l'altitude BRUTE du terrain au centre — quand la
    membrane, elle, est posee a `niveau`. La bache flottait donc 0,52 m
    au-dessus de sa propre plateforme et l'on voyait DESSOUS. Releve du
    27/10/2026 : sous le bord avant de la bache, a 23,3 m, la dalle
    apparaissait a 26,6 m — 3,3 m de regard sous l'ouvrage.

    Et le controle qui aurait du l'attraper ne le voyait pas : l'ecart entre le
    dernier pixel de bache et le premier pixel de dalle valait UN pixel, ce qui
    semblait prouver le contact. Il ne prouvait que leur succession a l'ecran.
    """
    import exporter_equipements as EE
    sol = _sol_en_pente(0.09)
    geo = {"c": dict(centre=(E0, N0 + 40), angle=0.0, L=11.7, l=8.9)}
    pvc, plat = EE.geometrie_citerne(geo, sol(E0, N0 + 40), cote=(11.7, 8.9),
                                     haut=1.50, cle="c", sol=sol)
    base = np.array(pvc["v"], float)[:, 2].min()
    dessus = np.array(plat["v"], float)[:, 2].max()
    assert base - dessus == pytest.approx(0.01, abs=0.02), (
        f"la bache est a {base:.3f}, la dalle a {dessus:.3f} : "
        f"{base - dessus:+.3f} m d'ecart")
