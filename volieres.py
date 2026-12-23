#!/usr/bin/env python3
"""Parcours avicoles sous les ombrières : clôtures, brise-vue, filet, volailles.

CE QUE MONTRENT LES RÉFÉRENCES, et c'est de là que vient tout ce module.
Deux dossiers HOCH d'ombrières hautes portent des parcours avicoles, et les
deux ne montrent pas la même chose :

  - Saint-Hilaire-le-Vouhis, vue B : une clôture HAUTE en panneaux soudés qui
    monte jusque sous la nappe, avec une BANDE VERTE OPAQUE sur le bas — un
    brise-vue — et un portillon à cadre bois. Pas de filet.
  - Saint-Étienne-sous-Barbuise, vue C : des clôtures de refend plus basses
    qui divisent le parcours, un FILET anti-prédateur tendu en nappes qui
    pendent entre les poteaux, et les volailles au sol, par centaines.

⚠️ CE QUI SE VOIT À CETTE DISTANCE N'EST PAS CE QU'ON CROIT. Relevé sur
SV_Sud, où les tables sont à 63-260 m :

    poteau de 0,09 m à 100 m ...........  0,7 px   — un trait
    maille de grillage .................  sous le pixel, un voile
    BANDE DE BRISE-VUE de 1,20 m .......  9,4 px   — c'est elle qui porte
    volaille de 0,35 m .................  2,7 px   — un grain

Le brise-vue est donc l'élément qui fait lire un parcours ; la volaille est un
grain de texture, pas un sujet. On ne la monte pas pour qu'on la reconnaisse
mais pour que le sol sous la nappe ne soit pas une pelouse vide.

LA RÈGLE PAR DÉFAUT, ET CE QU'ELLE VAUT. Le plan ne porte aucune couche de
parcours : ni le `geometries.gpkg` de Saint-Hilaire (treize couches, aucune
avicole) ni son `projet.json`. L'emprise est donc DÉDUITE — un parcours par
bloc de tables, dilaté de `MARGE`, recoupé par la clôture du site et privé des
surfaces dures. C'est une hypothèse de travail, pas une lecture de plan : dès
que le plan portera les parcours, c'est lui qui devra faire foi
(`emprises(scn, couche=...)`).
"""
import math

import numpy as np

#: Dilatation de l'emprise des tables, en mètres : le parcours déborde la
#: nappe de ce qu'il faut pour que les volailles sortent de l'ombre.
MARGE = 3.0

#: Clôture du parcours. Plus basse que celle du site (2,17 m) : elle retient
#: des volailles, pas un troupeau, et elle passe SOUS la nappe — à
#: Saint-Hilaire le bord bas est à 2,50 m.
HAUTEUR_CLOTURE = 2.00
PAS_POTEAU = 2.50
SECTION_POTEAU = 0.09

#: Bande opaque en pied de clôture. C'est la seule pièce qui compte vraiment à
#: cent mètres : 1,20 m font 9,4 px quand un poteau en fait 0,7.
HAUTEUR_BRISE_VUE = 1.20

#: Filet anti-prédateur : nappe tendue entre les files de poteaux, qui pend.
#: ⚠️ IL NE VA PAS DE SOI. Vouhis n'en a pas, Barbuise si. On le déclare.
HAUTEUR_FILET = 2.20
FLECHE_FILET = 0.25

#: Volailles au sol, en sujets par mètre carré de parcours. Un parcours label
#: tourne autour de 4 m2 par sujet, mais toutes ne sortent pas en même temps :
#: 0,05 donne un semis visible sans faire tapis.
DENSITE = 0.05

#: Cotes d'une poule, en mètres : corps, hauteur du dos, tête.
CORPS, DOS, TETE = 0.34, 0.30, 0.09


def emprises(scn, marge=MARGE, durs=None, couche=None):
    """Emprises des parcours, un par bloc de tables — ou la couche du plan.

    `couche` : nom d'une catégorie de `scn.lignes` qui porterait les parcours.
    Elle prime sur la règle par défaut dès qu'elle existe.
    """
    from shapely.geometry import MultiPolygon, Polygon
    from shapely.ops import unary_union

    if couche and (scn.lignes.get(couche) or []):
        brut = [Polygon(np.asarray(o["pts"], float)[:, :2]).buffer(0)
                for o in scn.lignes[couche]]
        u = unary_union([p for p in brut if p.is_valid and p.area > 1.0])
    else:
        if not getattr(scn, "tables", None):
            return []
        # ⚠️ ANGLES VIFS, PAS ARRONDIS. `buffer` arrondit les coins par défaut
        # et une clôture ne fait pas de quart de cercle : elle tourne net.
        u = unary_union([Polygon(np.asarray(t.q, float)[:, :2])
                         .buffer(marge, join_style=2) for t in scn.tables])
    lignes = scn.lignes.get("cloture") or []
    if lignes:
        cl = Polygon(np.asarray(lignes[0]["pts"], float)[:, :2]).buffer(0)
        if cl.is_valid and cl.area > 0:
            u = u.intersection(cl)
    if durs is not None and not durs.is_empty:
        u = u.difference(durs)
    if u.is_empty:
        return []
    gs = list(u.geoms) if isinstance(u, MultiPolygon) else [u]
    return [g for g in gs if g.area > 50.0]


def _contour(poly, pas):
    """Points régulièrement espacés le long du contour, et la tangente."""
    ring = poly.exterior
    n = max(4, int(round(ring.length / pas)))
    pts = [np.asarray(ring.interpolate(i / n, normalized=True).coords[0], float)
           for i in range(n)]
    return pts


def geometrie(scn, sol_abs, E0, N0, dmax=400.0, marge=MARGE, durs=None,
              couche=None, filet=True, densite=DENSITE, graine=5,
              verbose=True):
    """Blocs de géométrie des parcours : poteaux, grillage, brise-vue, filet,
    volailles. Tout est en coordonnées absolues, comme le reste de l'export."""
    from shapely.geometry import Point

    sorties = {k: {"v": [], "f": []} for k in
               ("bois", "grillage", "brise_vue", "filet", "volaille")}
    zones = emprises(scn, marge, durs, couche)
    if not zones:
        if verbose:
            print("  parcours avicoles : aucune emprise (pas de tables ?)")
        return sorties

    rng = np.random.default_rng(graine)
    n_pot = n_vol = 0
    long_cl = 0.0
    for poly in zones:
        c = poly.centroid
        if math.hypot(c.x - E0, c.y - N0) > dmax:
            continue
        pts = _contour(poly, PAS_POTEAU)
        long_cl += poly.exterior.length
        for i, p in enumerate(pts):
            q = pts[(i + 1) % len(pts)]
            zp, zq = sol_abs(p[0], p[1]), sol_abs(q[0], q[1])
            _poteau(sorties["bois"], p, zp)
            n_pot += 1
            # la nappe de grillage, et le brise-vue qui en occupe le bas
            _nappe(sorties["grillage"], p, q, zp, zq,
                   HAUTEUR_BRISE_VUE, HAUTEUR_CLOTURE)
            _nappe(sorties["brise_vue"], p, q, zp, zq, 0.0, HAUTEUR_BRISE_VUE)
        if filet:
            _filet(sorties["filet"], poly, sol_abs)
        n_vol += _volailles(sorties["volaille"], poly, sol_abs, densite, rng)

    if verbose:
        print(f"  parcours avicoles : {len(zones)} enclos, "
              f"{long_cl:,.0f} m de cloture, {n_pot} poteaux, "
              f"{'filet tendu, ' if filet else 'sans filet, '}{n_vol} volailles")
    return sorties


def _poteau(bloc, p, z, h=HAUTEUR_CLOTURE, s=SECTION_POTEAU):
    a = s / 2
    base = [(p[0] - a, p[1] - a), (p[0] + a, p[1] - a),
            (p[0] + a, p[1] + a), (p[0] - a, p[1] + a)]
    for i in range(4):
        x0, y0 = base[i]
        x1, y1 = base[(i + 1) % 4]
        _quad(bloc, [x0, y0, z], [x1, y1, z], [x1, y1, z + h], [x0, y0, z + h])
    _quad(bloc, *[[x, y, z + h] for x, y in base])


def _nappe(bloc, p, q, zp, zq, z0, z1):
    """Panneau vertical entre deux poteaux, de `z0` à `z1` au-dessus du sol."""
    _quad(bloc, [p[0], p[1], zp + z0], [q[0], q[1], zq + z0],
          [q[0], q[1], zq + z1], [p[0], p[1], zp + z1])


def _filet(bloc, poly, sol_abs, h=HAUTEUR_FILET, fleche=FLECHE_FILET, pas=6.0):
    """Nappe tendue au-dessus du parcours, qui pend entre ses appuis.

    ⚠️ ELLE PEND, ET C'EST CE QUI LA REND LISIBLE. Un filet plan se lit comme
    une vitre ; ce sont les caténaires de Barbuise qui disent « filet ».
    """
    x0, y0, x1, y1 = poly.bounds
    nx = max(2, int(round((x1 - x0) / pas)))
    ny = max(2, int(round((y1 - y0) / pas)))
    # ⚠️ ON RETIENT UNE MAILLE PAR SON CENTRE, PAS PAR SES QUATRE COINS.
    # Exiger les quatre coins dedans rejetait la moitié des mailles sur un
    # enclos long et étroit — 202 faces pour cinq parcours — et le filet
    # sortait troué sur tout son pourtour. Un filet s'accroche à la clôture :
    # il déborde l'emprise plutôt que de s'en retirer.
    from shapely.geometry import Point

    def noeud(i, j):
        # ⚠️ `sin(pi * (i % 2))` VAUT TOUJOURS ZERO : sin(0) et sin(pi) le sont
        # tous les deux. Le premier jet donnait donc un creux constant, c'est a
        # dire un filet PLAN — exactement ce qu'on voulait eviter. Il faut un
        # demi-tour par maille : sin(pi.i/2) alterne 0, 1, 0, -1, et son carre
        # 0, 1, 0, 1. Appui aux noeuds pairs, fleche maximale aux impairs.
        x = x0 + (x1 - x0) * i / nx
        y = y0 + (y1 - y0) * j / ny
        creux = fleche * 0.5 * (math.sin(math.pi * i / 2) ** 2
                                + math.sin(math.pi * j / 2) ** 2)
        return (x, y, sol_abs(x, y) + h - creux)

    for i in range(nx):
        for j in range(ny):
            cx = x0 + (x1 - x0) * (i + 0.5) / nx
            cy = y0 + (y1 - y0) * (j + 0.5) / ny
            if not poly.contains(Point(cx, cy)):
                continue
            _quad(bloc, *[list(noeud(*k)) for k in
                          ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))])


def _volailles(bloc, poly, sol_abs, densite, rng):
    """Semis de volailles dans l'emprise : corps, dos, tête, trois volumes."""
    from shapely.geometry import Point

    n = int(round(poly.area * densite))
    if n <= 0:
        return 0
    x0, y0, x1, y1 = poly.bounds
    # ⚠️ LE TIRAGE DANS LA BOITE S'EPUISE SUR UN PARCOURS ALLONGE. Un enclos
    # d'ombriere fait 160 x 22 m dans une boite qui en fait autant : le taux
    # d'acceptation y est bon, mais il s'effondre des que l'enclos est oblique.
    # On borne les essais au prorata de ce que la boite contient de parcours,
    # pas a un multiple fixe — sinon la densite demandee n'est pas celle qu'on
    # monte, et c'est le genre d'ecart qui ne se voit jamais.
    boite = max((x1 - x0) * (y1 - y0), 1e-9)
    essais = int(n * max(4.0, 6.0 * boite / max(poly.area, 1e-9)))
    pose = 0
    for _ in range(essais):
        if pose >= n:
            break
        x = rng.uniform(x0, x1)
        y = rng.uniform(y0, y1)
        if not poly.contains(Point(x, y)):
            continue
        z = sol_abs(x, y)
        cap = rng.uniform(0.0, 2 * math.pi)
        _poule(bloc, x, y, z, cap, rng.uniform(0.85, 1.15))
        pose += 1
    return pose


def _poule(bloc, x, y, z, cap, ech):
    """Trois boîtes : corps, poitrail et tête. A trois pixels, c'est assez."""
    c, s = math.cos(cap), math.sin(cap)
    L, H, T = CORPS * ech, DOS * ech, TETE * ech

    def boite(dx, dy, dz, lx, ly, lz):
        cx, cy = x + dx * c - dy * s, y + dx * s + dy * c
        a, b = lx / 2, ly / 2
        base = [(-a, -b), (a, -b), (a, b), (-a, b)]
        pts = [(cx + u * c - v * s, cy + u * s + v * c) for u, v in base]
        for i in range(4):
            p, q = pts[i], pts[(i + 1) % 4]
            _quad(bloc, [p[0], p[1], z + dz], [q[0], q[1], z + dz],
                  [q[0], q[1], z + dz + lz], [p[0], p[1], z + dz + lz])
        _quad(bloc, *[[u, v, z + dz + lz] for u, v in pts])

    boite(0.0, 0.0, H * 0.30, L * 0.80, L * 0.45, H * 0.55)   # corps
    boite(L * 0.34, 0.0, H * 0.62, T * 1.3, T, T * 1.6)       # tete et cou


def _quad(bloc, a, b, c, d):
    n = len(bloc["v"])
    bloc["v"].extend([list(a), list(b), list(c), list(d)])
    bloc["f"].append([n, n + 1, n + 2, n + 3])
