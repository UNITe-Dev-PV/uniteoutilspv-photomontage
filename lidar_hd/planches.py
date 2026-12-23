"""Livrables : crédit porté SUR l'image, et planche état initial / état projeté.

⚠️ STREET VIEW. Règle générale : captures Street View pour la CONCERTATION uniquement, jamais
au dossier DP, crédit « © Google » sur chaque volet, filigrane Google jamais effacé. Une
EXCEPTION se décide projet par projet par le chef de projet et s'écrit (Bédarieux, 30/11/2026 :
captures au dossier, crédit porté). Le crédit va SUR l'image (`crediter`), pas seulement en pied
de planche : une image extraite de la planche le garde.

Livrer aussi les images seules, sans pied de page, quand on les demande « en grand ».
"""
from PIL import Image, ImageDraw, ImageFont

CREDIT = "Image Street View © Google"


def crediter(src, dst, texte=CREDIT, taille=15):
    im = Image.open(src).convert("RGB")
    f = ImageFont.truetype("arial.ttf", taille)
    d = ImageDraw.Draw(im, "RGBA")
    w = d.textlength(texte, font=f)
    x1, y1 = im.width - 6, im.height - 6
    x0, y0 = x1 - w - 10, y1 - taille - 8
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255, 170))
    d.text((x0 + 5, y0 + 3), texte, fill=(40, 40, 40), font=f)
    im.save(dst, quality=95)
    return dst


def _couper(t, police, large, d):
    mots, lignes, cur = t.split(), [], ""
    for m in mots:
        essai = f"{cur} {m}".strip()
        if cur and d.textlength(essai, font=police) > large:
            lignes.append(cur); cur = m
        else:
            cur = essai
    return lignes + ([cur] if cur else [])


def planche(avant, apres, titre_a, titre_b, pied, sortie, taille_titre=26, taille_pied=20):
    """Deux images l'une sous l'autre, un titre chacune, des lignes de pied (liste de str)."""
    F = ImageFont.truetype("arial.ttf", taille_titre); Fs = ImageFont.truetype("arial.ttf", taille_pied)
    a = Image.open(avant).convert("RGB"); b = Image.open(apres).convert("RGB"); W = a.width
    sonde = ImageDraw.Draw(Image.new("RGB", (1, 1)))

    def bande(t):
        lignes = _couper(t, F, W - 24, sonde)
        x = Image.new("RGB", (W, 12 + (taille_titre + 8) * len(lignes)), "white"); dx = ImageDraw.Draw(x)
        for i, l in enumerate(lignes):
            dx.text((12, 8 + (taille_titre + 8) * i), l, fill=(0, 0, 0), font=F)
        return x
    lignes = [l for p in pied for l in _couper(p, Fs, W - 24, sonde)]
    bas = Image.new("RGB", (W, (taille_pied + 8) * len(lignes) + 14), "white"); d = ImageDraw.Draw(bas)
    for i, l in enumerate(lignes):
        d.text((12, 6 + (taille_pied + 8) * i), l, fill=(70, 70, 70), font=Fs)
    parts = [bande(titre_a), a, bande(titre_b), b, bas]
    out = Image.new("RGB", (W, sum(p.height for p in parts)), "white"); y = 0
    for p in parts:
        out.paste(p, (0, y)); y += p.height
    out.save(sortie, quality=93)
    return out.size
