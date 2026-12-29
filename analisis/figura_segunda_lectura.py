"""Figura de los README: tres renglones de los descifrados de la época con lo que se había leído y lo que dice la foto.
Uso: python3 -I analisis/figura_segunda_lectura.py .  -> docs/img/segunda_lectura_ejemplos.png (necesita datos/raw/, que no va a git)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(sys.argv[1]).resolve(); W = 1400
F = lambda n: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", n)
B = lambda n: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", n)
CASOS = [(155, 1040, 1135, 480, 1100, "Carta 28 · Letter 28 (155_16)", "«Juamo»", "«El a despachado a su amo»"),
         (155, 1215, 1320, 180, 1170, "Carta 28 · Letter 28 (155_19)", "«30 mill», «Cadi[z]»", "«de los 200 mill escudos y de casi»"),
         (145, 1190, 1290, 170, 900, "Carta 26 · Letter 26 (145_18)", "«los Sacerdotes»", "«los acreedores»")]
blo = []
for n, y0, y1, x0, x1, tit, antes, ahora in CASOS:
    im = Image.open(ROOT / f"datos/raw/pares_3939367/{n:03d}.jpg").convert("L").crop((x0, y0, x1, y1))
    f = min((W - 40) / im.width, 2.0); im = ImageOps.autocontrast(im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS), cutoff=1)
    b = Image.new("RGB", (W, im.height + 96), "white"); d = ImageDraw.Draw(b)
    d.text((20, 10), tit, font=B(24), fill="#222222"); b.paste(im.convert("RGB"), ((W - im.width) // 2, 44))
    y = im.height + 52; d.text((20, y), "Copia · Copy: ", font=F(24), fill="#555555"); d.text((190, y), antes, font=F(24), fill="#a33a2a")
    d.text((560, y), "Foto y clave · Photo and key: ", font=F(24), fill="#555555"); d.text((900, y), ahora, font=B(24), fill="#1f5f8b"); blo.append(b)
s = Image.new("RGB", (W, sum(b.height for b in blo) + 20), "white"); y = 10
for b in blo:
    s.paste(b, (0, y)); y += b.height
s.save(ROOT / "docs/img/segunda_lectura_ejemplos.png", optimize=True); print(s.size)
