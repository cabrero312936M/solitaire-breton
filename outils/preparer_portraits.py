"""Prépare les portraits Gemini pour le jeu.

- harmonise le fond : la couleur du bord de chaque image est ramenée au même crème que les cartes (balance des blancs par canal) ;
- redimensionne en 600 × 900 (2:3) et compresse en JPEG (~100–150 Ko).

Usage : python outils/preparer_portraits.py portraits cartes
Les originaux (portraits/) ne sont pas modifiés.
"""
import os, sys
from statistics import median
from PIL import Image

SRC, DST = sys.argv[1], sys.argv[2]
CREAM = (244, 237, 224)            # même valeur que --cream dans index.html
OUT = (600, 900)
os.makedirs(DST, exist_ok=True)

def border_color(im):
    w, h = im.size
    px = im.load()
    band = max(8, w // 40)
    samples = [px[x, y] for x in range(0, w, 7) for y in list(range(band)) + list(range(h - band, h))]
    samples += [px[x, y] for y in range(0, h, 7) for x in list(range(band)) + list(range(w - band, w))]
    return tuple(median(s[c] for s in samples) for c in range(3))

for f in sorted(os.listdir(SRC)):
    if not f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        continue
    im = Image.open(os.path.join(SRC, f)).convert("RGB")
    bg = border_color(im)
    gains = [CREAM[c] / max(bg[c], 1) for c in range(3)]
    chans = [ch.point(lambda v, g=g: min(255, int(v * g + 0.5))) for ch, g in zip(im.split(), gains)]
    im = Image.merge("RGB", chans)
    # recadrage 2:3 centré puis redimensionnement
    w, h = im.size
    tw = min(w, int(h * 2 / 3)); th = int(tw * 3 / 2)
    im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize(OUT, Image.LANCZOS)
    name = os.path.splitext(f)[0] + ".jpg"
    im.save(os.path.join(DST, name), "JPEG", quality=82, optimize=True, progressive=True)
    print(f"{name:22s} fond {tuple(round(v) for v in bg)} -> {CREAM}  {os.path.getsize(os.path.join(DST, name)) // 1024} Ko")
