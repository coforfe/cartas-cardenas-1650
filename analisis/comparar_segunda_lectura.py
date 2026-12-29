"""Control de errores (no prueba): renglón a renglón, cuánto se parece a la clave la copia del lector y cuánto la segunda lectura v2 de los 14
descifrados. La segunda lectura se hizo con la clave delante: que suba el parecido es lo esperado y no demuestra nada; sirve para encontrar
renglones donde la v2 se aleja de la clave y hay que volver a mirar la foto.
Uso: python3 -I analisis/comparar_segunda_lectura.py .   -> resultados/comparar_segunda_lectura_v2.txt"""
import importlib.util
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]


def mod(n, f):
    s = importlib.util.spec_from_file_location(n, ROOT / "analisis" / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


pc = mod("pc", "prueba_cotejo.py")
TACH = re.compile(r"\[(?:tachado|al margen|mancha)[^\]]*\]+")


def limpia(t):
    return pc.norm(re.sub(r"\[[^\]]*\?[^\]]*\]", "", TACH.sub("", t.replace("q[ue] pretendia]", "]"))))


def sim(a, b):
    return SequenceMatcher(None, a, b, autojunk=False).ratio() if a or b else 0.0


v2 = {l[:6]: l[8:].strip() for l in (R / "descifrados_segunda_lectura_v2.txt").read_text(encoding="utf-8").splitlines() if re.match(r"\d{3}_\d\d:", l)}
filas, carta, ren = [], None, None
for l in (R / "hoja_dudas_descifrados_v2.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("## Carta"):
        carta = int(l.split()[2])
    elif m := re.match(r"(\d{3}_\d\d)  (.*)", l):
        ren, vieja = m.groups()
    elif ren and l.startswith("        "):
        k = l.strip(); filas.append((carta, ren, k, vieja, v2[ren], sim(limpia(vieja), k), sim(limpia(v2[ren]), k))); ren = None
o = ["# Parecido de cada renglón con la clave: copia del lector y segunda lectura v2. Control de errores, no prueba (la v2 se hizo con la clave delante).", ""]
o.append("carta  renglones  lector  segunda lectura v2")
for c in sorted({f[0] for f in filas}):
    s = [f for f in filas if f[0] == c]
    kk, a, b = "".join(f[2] for f in s), "".join(limpia(f[3]) for f in s), "".join(limpia(f[4]) for f in s)
    o.append(f"{c:5d}  {len(s):9d}  {pc.parecido(kk, a):6.3f}  {pc.parecido(kk, b):6.3f}")
o += ["", "# Renglones donde la v2 se parece a la clave menos que la copia (más de 0,02):"]
for c, ren, k, vieja, nueva, x, y in filas:
    if y < x - 0.02:
        o += [f"{ren}  {x:.2f} -> {y:.2f}", f"    lector: {vieja}", f"    v2:     {nueva}", f"    clave:  {k}"]
(R / "comparar_segunda_lectura_v2.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
print("\n".join(o))
