"""Scène Blender d'une pose, montée sur le RELIEF LiDAR au lieu du RGE ALTI.

`exporter_scene` enchaîne : lecture du contrat, tables rassises sur le MNT LiDAR, pistes
existantes coupées, export par `exporter_blender` avec le MNT LiDAR, grave redrapée, puis
découpe en deux passes — FOND (tout sauf le grillage) et FIN (le grillage seul), parce que
la composition doit masquer chaque passe par SA profondeur : un grillage ajouré ne bouche
pas ce qu'il y a derrière lui.

LEÇONS QUI ONT FIXÉ CHAQUE ÉTAPE (Bédarieux, déc. 2026) :
  - LES TABLES DU DXF PEUVENT ÊTRE À ALTITUDE CONSTANTE (bord bas à 261,10 m pour les 131
    tables, le LiDAR donnant 246 à 260 m dessous : jusqu'à 15 m de vide). On les rassoit :
    empreinte 2D du plan, point bas et inclinaison de la notice, bord haut déduit du bord bas
    (`tables_plates._quad_3d` : le panneau est rigide, les pieux suivent le terrain).
  - LA PISTE D'ACCÈS DU PLAN PEUT REPRENDRE UN CHEMIN EXISTANT (notice : « via le chemin privé
    existant ») : la photo le porte déjà ; on ne dessine que le raccord près de l'enceinte.
  - LA GRAVE N'A QUE LES SOMMETS DE SON CONTOUR (triangulation contrainte) : sur un replat
    ondulé, les grands triangles plans passent jusqu'à 1,5 m au-dessus du sol et la piste
    dépasse de la crête en ruban beige sur le ciel. On subdivise (côté <= 1,5 m) et on redrape.
"""
import json
from pathlib import Path

import numpy as np


def rasseoir(scn, mnt, point_bas=1.10, inclinaison=15.0):
    """Repose chaque table du plan sur le MNT : point bas et inclinaison de la notice DP."""
    import tables_plates
    sol = lambda x, y: float(mnt.altitude(x, y))
    avant = np.array([np.asarray(t.q, float)[:4, 2].min() for t in scn.tables])
    for t in scn.tables:
        q = np.asarray(t.q, float)[:4, :2]
        centre, u, v, lu, lv = tables_plates._rectangle(q)
        t.q = tables_plates._quad_3d(np.asarray(centre), np.asarray(u), np.asarray(v), lu, lv, sol, point_bas, inclinaison)
    apres = np.array([np.asarray(t.q, float)[:, 2].min() for t in scn.tables])
    print(f"  tables rassises : bord bas {avant.min():.1f}-{avant.max():.1f} m (plan) -> {apres.min():.1f}-{apres.max():.1f} m")


def couper_pistes_hors_enceinte(scn, marge=8.0, part_min=0.95):
    """Une surface de voirie dont moins de `part_min` est dans l'enceinte (+ marge) est un chemin
    EXISTANT prolongé par le plan : on n'en garde que la partie près de l'enceinte."""
    from shapely.geometry import Polygon
    encl = Polygon(np.asarray(scn.lignes["cloture"][0]["pts"], float)[:, :2]).buffer(marge)
    n = 0
    for o in scn.lignes.get("voirie", []):
        P = np.asarray(o["pts"], float)[:, :2]
        if len(P) < 3:
            continue
        pg = Polygon(P).buffer(0)
        if pg.area and pg.intersection(encl).area / pg.area < part_min:
            g = pg.intersection(encl)
            g = max(getattr(g, "geoms", [g]), key=lambda x: x.area)
            o["pts"] = [tuple(map(float, q)) for q in np.asarray(g.exterior.coords)]
            n += 1
    print(f"  pistes : {n} tracé(s) coupé(s) à {marge} m de l'enceinte (le chemin existant reste celui de la photo)")


def draper_grave(scene, mnt, E, N, pas=1.5, epaisseur=0.04):
    """Subdivise les triangles de grave (côté <= `pas`) et repose chaque sommet sur le MNT."""
    z0 = float(mnt.altitude(E, N))
    for o in scene["objets"]:
        if o["materiau"] != "grave":
            continue
        V = np.asarray(o["v"], float)
        F = [(fc[0], fc[k], fc[k + 1]) for fc in o["f"] for k in range(1, len(fc) - 1)]
        Fd = np.asarray(o.get("fondu", np.zeros(len(V))), float)
        nv, nf, nd = [], [], []
        for a, b, c in F:
            P = V[[a, b, c]]
            L = max(np.linalg.norm(P[0] - P[1]), np.linalg.norm(P[1] - P[2]), np.linalg.norm(P[2] - P[0]))
            n = max(1, int(np.ceil(L / pas)))
            idx = {}
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    w = np.array([n - i - j, i, j], float) / n
                    q = w @ P
                    idx[(i, j)] = len(nv)
                    nv.append([q[0], q[1], float(mnt.altitude(E + q[0], N + q[1])) - z0 + epaisseur])
                    nd.append(float(w @ Fd[[a, b, c]]))
            for i in range(n):
                for j in range(n - i):
                    nf.append([idx[(i, j)], idx[(i + 1, j)], idx[(i, j + 1)]])
                    if i + j < n - 1:
                        nf.append([idx[(i + 1, j)], idx[(i + 1, j + 1)], idx[(i, j + 1)]])
        print(f"  grave drapée : {len(F)} -> {len(nf)} triangles")
        o["v"], o["f"], o["fondu"] = nv, nf, nd


def completer_pose(pose, ciel_rgb=(170, 176, 186), sol_rgb=(84, 104, 52), **reglages):
    """Ajoute à une pose ce que `exporter_blender` attend pour rendre : horizon, teintes de ciel et de
    sol mesurées sur la photo, et les réglages du projet (structure, fondation, materiaux, appui…).
    Lire la notice DP AVANT (RAL, structure mono/bi-pieu, fondations, clôture) :
    connaissances/photomontage-notice-dp-avant-le-rendu.md."""
    from lidar_hd.pose import camera_de
    p = dict(pose)
    p.update({"horizon": round(float(camera_de(p).horizon_v()), 1), "ciel_rgb": list(ciel_rgb),
              "sol_rgb": list(sol_rgb), "sol_site": True})
    p.update(reglages)
    return p


def exporter_scene(contrat, pose_json, relief, dossier, nom, point_bas=1.10, inclinaison=15.0,
                   rasseoir_tables=True, marge_pistes=8.0, draper=True, pas_mnt=1.0):
    """Écrit `{dossier}/scene_{nom}.json`, `scene_{nom}_fond.json` et `scene_{nom}_fin.json`.

    `dossier` est le dossier de travail du projet (`dossiers.montages(nom)`) : `exporter_blender` y
    relit la photo nommée dans la pose (`pose["photo"]`) pour en prendre la taille."""
    import exporter_blender
    import lecture_contrat
    import terrain
    from lidar_hd.pose import lire
    dossier = Path(dossier)
    scn = lecture_contrat.lire(Path(contrat), verbose=False)
    m = relief.mnt_scene(pas_mnt)
    if rasseoir_tables:
        rasseoir(scn, m, point_bas, inclinaison)
    if marge_pistes is not None:
        couper_pistes_hors_enceinte(scn, marge_pistes)
    vrai = terrain.charger_mnt
    terrain.charger_mnt = lambda *a, **k: m          # la scène sur le LiDAR, pas sur le RGE ALTI
    try:
        exporter_blender.exporter(None, dossier / f"scene_{nom}.json", pose=Path(pose_json), scn=scn, dossier=dossier)
    finally:
        terrain.charger_mnt = vrai
    d = json.loads((dossier / f"scene_{nom}.json").read_text(encoding="utf-8"))
    if draper:
        p = lire(pose_json)
        draper_grave(d, m, p["est"], p["nord"])
        (dossier / f"scene_{nom}.json").write_text(json.dumps(d), encoding="utf-8")
    fond = [o for o in d["objets"] if o["materiau"] != "grillage"]
    fin = [o for o in d["objets"] if o["materiau"] == "grillage"]
    for suffixe, objs in (("fond", fond), ("fin", fin)):
        (dossier / f"scene_{nom}_{suffixe}.json").write_text(json.dumps(dict(d, objets=objs)), encoding="utf-8")
    print(f"  scène {nom} : {len(d['objets'])} objets ; passes fond ({len(fond)}) et fin ({len(fin)}) écrites")
    return dossier / f"scene_{nom}_fond.json", dossier / f"scene_{nom}_fin.json"
