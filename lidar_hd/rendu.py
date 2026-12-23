"""Rend une passe de scène avec Blender (`blender_rendu.py`), en arrière-plan.

    python -m lidar_hd.rendu scene_4_fond.json passe_4_fond.png

⚠️ CHEMINS ABSOLUS. Un chemin de sortie relatif atterrit à la racine du disque et Blender
sort quand même avec le code 0 : on vérifie que le fichier existe
(connaissances/blender-chemin-relatif-racine-disque.md).

Blender est cherché par `parite_blender.trouver_blender` : variable BLENDER, puis
`%USERPROFILE%/AppData/Local/Programs/blender-4.5.9-windows-x64/blender.exe`, puis
`C:/Program Files/Blender Foundation/Blender 4.5/blender.exe`, puis le PATH.
Version : 4.5.9 LTS, `view_transform = "Standard"` (voir requirements.txt).
"""
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def rendre(scene_json, sortie_png, journal=None):
    from parite_blender import trouver_blender
    b = trouver_blender()
    if b is None:
        raise FileNotFoundError("Blender introuvable : définir la variable BLENDER (chemin de blender.exe)")
    scene_json, sortie_png = Path(scene_json).resolve(), Path(sortie_png).resolve()
    if sortie_png.exists():
        sortie_png.unlink()
    r = subprocess.run([str(b), "-b", "-P", str(RACINE / "blender_rendu.py"), "--", str(scene_json), str(sortie_png)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if journal:
        Path(journal).write_text(r.stdout + r.stderr, encoding="utf-8")
    if r.returncode != 0 or not sortie_png.exists():
        raise RuntimeError(f"rendu raté ({r.returncode}) : {sortie_png} absent\n{(r.stdout + r.stderr)[-1500:]}")
    return sortie_png


if __name__ == "__main__":
    print(rendre(sys.argv[1], sys.argv[2]))
