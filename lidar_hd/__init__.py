"""Calage et composition sur le LiDAR HD de l'IGN — la boîte à outils des vues sans EXIF.

Né des captures Street View d'Auzainvilliers, de Rai et de Bédarieux (oct.-déc. 2026),
où l'on n'a ni focale, ni position fiable, ni cap juste. Le LiDAR HD (MNS = sursol,
MNT = sol nu, 0,5 m) remplace ce qui manque :

    relief        les deux grilles d'un projet (PRES 0,5 m, LOIN 4 m) et le profil d'horizon
    telecharger   les récupère sur la Géoplateforme (WMS-R, sans clé), hors OneDrive
    pose          WGS84 -> Lambert 93, convergence des méridiens, caméra d'une pose
    calage_ciel   pose par ACCORD DU CIEL (photo vs silhouette LiDAR), + points de contrôle
    calage_route  pose par les MARQUAGES d'une route (BD TOPO) et une borne PR
    scene         scène Blender sur le relief LiDAR (tables rassises, grave drapée)
    rendu         lance Blender sur une passe, chemins absolus
    composer      profondeur LiDAR de la photo, composition des passes, rampe de crête
    carte         carte des matériaux au pixel (z-buffer de la scène)
    controle      silhouette LiDAR et plan projetés sur la photo
    planches      crédit sur l'image, planche état initial / état projeté

Mode d'emploi et exemple complet : `lidar_hd/README.md`. Les leçons qui ont fixé chaque
réglage sont dans `connaissances/`.
"""
