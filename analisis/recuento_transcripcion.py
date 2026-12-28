"""Recuento descriptivo de una transcripción de cifra y de su descifrado (no es una prueba: no lleva predicción).

Uso: python3 -I analisis/recuento_transcripcion.py . <cifra.txt> <descifrado.txt>
Escribe en resultados/recuento_<nombre de la cifra sin .txt>.txt
"""
import collections
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
cif = ROOT / sys.argv[2]
des = ROOT / sys.argv[3]


def signos(path):
    out = []
    for linea in path.read_text(encoding="utf-8").splitlines():
        if linea.startswith("#") or ":" not in linea:
            continue
        cuerpo = re.sub(r"\[[^\]]*\]", " ", linea.split(":", 1)[1])
        out += [s for s in cuerpo.split() if s]
    return out


def base(s):
    return re.sub(r"(=|\^o|'|\.|,,|,|\?)+$", "", s)


def vocales(texto):
    t = re.sub(r"\[[^\]]*\]", " ", texto.lower())
    return len(re.findall(r"[aeiouáéíóú]+", t))


s = signos(cif)
b = [base(x) for x in s]
cat = collections.Counter("número" if x.isdigit() else ("figura" if x in {"4*", "3", "L", "D", "/"} else
                          ("letra" if len(x) == 1 else "sílaba")) for x in b)
frec = collections.Counter(b)
texto = " ".join(l.split(":", 1)[1] for l in des.read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#"))
palabras = re.findall(r"[a-záéíóúñ]+", re.sub(r"\[[^\]]*\]", " ", texto.lower()))
lin = [f"Recuento descriptivo de {cif.name} frente a {des.name}", ""]
lin.append(f"signos de cifra: {len(s)}; formas base distintas: {len(frec)}")
lin.append("por clase: " + ", ".join(f"{k} {v}" for k, v in sorted(cat.items())))
lin.append(f"descifrado: {len(palabras)} palabras, unas {vocales(texto)} sílabas (grupos vocálicos)")
lin.append("")
lin.append("formas más frecuentes:")
for k, v in sorted(frec.items(), key=lambda kv: (-kv[1], kv[0]))[:40]:
    lin.append(f"  {k}\t{v}")
lin.append("")
tri = collections.Counter(tuple(b[i:i + 3]) for i in range(len(b) - 2))
lin.append("trigramas repetidos (3 o más veces):")
for k, v in sorted(tri.items(), key=lambda kv: (-kv[1], kv[0])):
    if v >= 3:
        lin.append(f"  {' '.join(k)}\t{v}")
salida = ROOT / "resultados" / f"recuento_{cif.stem}.txt"
salida.write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin[:12]))
print(f"... escrito en {salida.relative_to(ROOT)}")
