"""Recorta una imagen de datos/raw en franjas horizontales solapadas y ampliadas, para transcribir.

Uso: python3 -I analisis/recortar.py . <img> [<img> ...]   (img = número del visor, 1-198)

No toca los originales. Escribe datos/derivados/recortes/NNN_k.png (k = 1, 2, ...) y se niega a abrir las
imágenes apartadas en resultados/apartado_v1.json.
"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(sys.argv[1]).resolve()
APARTADO = json.loads((ROOT / "resultados/apartado_v1.json").read_text(encoding="utf-8"))
PROHIBIDAS = sorted({i for c in APARTADO["cartas_apartadas"] for i in c["cifra_imgs"] + c["claro_imgs"]})
FRANJA = 430      # alto de cada franja en píxeles del original
SOLAPE = 60       # solape entre franjas, para no cortar renglones
AMPLIA = 1.6      # factor de ampliación

out = ROOT / "datos/derivados/recortes"
out.mkdir(parents=True, exist_ok=True)
for a in sys.argv[2:]:
    n = int(a)
    if n in PROHIBIDAS:
        sys.exit(f"La imagen {n} está apartada (resultados/apartado_v1.json): no se recorta.")
    im = Image.open(ROOT / f"datos/raw/pares_3939367/{n:03d}.jpg").convert("L")
    w, h = im.size
    y, k = 0, 1
    while y < h:
        c = im.crop((0, y, w, min(h, y + FRANJA)))
        c = c.resize((int(c.width * AMPLIA), int(c.height * AMPLIA)), Image.LANCZOS)
        c.save(out / f"{n:03d}_{k}.png")
        print(f"{n:03d}_{k}.png  y={y}-{min(h, y + FRANJA)}")
        if y + FRANJA >= h:
            break
        y += FRANJA - SOLAPE
        k += 1
