"""Hoja de trabajo (no prueba ni lectura): las palabras dudosas «[…?]» de los 14 descifrados de la época que Cyphersolver señala en el
issue 4794 (cartas 6, 7, 19, 23-31, 34 y 35), cada una con lo que da la clave en ese sitio, para volver a mirarlas en la foto.
La copia de los lectores no se corrige: lo que se decida al mirar la foto irá en una versión nueva, con su motivo.
La clave se usa como pista, no como prueba: rellenar el descifrado con la clave y medir después el parecido sería circular.
Uso: python3 -I analisis/hoja_dudas_descifrados.py .   -> resultados/hoja_dudas_descifrados_v1.txt"""
import importlib.util
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]


def mod(n, f):
    s = importlib.util.spec_from_file_location(n, ROOT / "analisis" / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


pc, cem, A = mod("pc", "prueba_cotejo.py"), mod("cem", "clave_desde_em.py"), mod("ka", "clave_1650_v2.py")
B = cem.cargar_clave(R / "em_B_todas.tsv")
UNI = {tuple(l.split("\t")[:2]): l.split("\t")[2] for l in (R / "tabla_b_v2_uniones.tsv").read_text(encoding="utf-8").splitlines()[1:] if l}
PAL = dict(l.split("\t") for l in (R / "tabla_b_v2_palabras.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
CARTAS = [6, 7, 19, 23, 24, 25, 26, 27, 28, 29, 30, 31, 34, 35]
o = ["# Palabras dudosas de 14 descifrados de la época, con lo que da la clave en ese sitio (tabla A v3 en 1-10; tabla B con las uniones y",
     "# palabras de la edición v2 en 11-37). Texto normalizado como en las medidas (sin h, v/u = b, y = i, sin letras dobles).",
     "# Columnas: renglón · lo que copió el lector · contexto del descifrado (# = la duda) · lo que da la clave entre los mismos vecinos.", ""]
total = 0
for c in CARTAS:
    lec = next(l for l in "AB" if (R / f"transcripcion_v1_carta{c:02d}_cifra_lector{l}.txt").exists())
    des = next(R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt" for l in "AB" if (R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt").exists())
    if c <= 10:
        sig = [x for _, ss in A.leer_archivo(R / f"transcripcion_v1_carta{c:02d}_cifra_lector{lec}.txt") for x in ss]
        extra = {"pe": "ye", "2": "n", "4": "s"}
        k = pc.norm(" ".join((extra.get(A.base(x)) or A.valor(x) or "") for x in sig))
    else:
        sig = [x for _, ss in B.leer_archivo(R / f"transcripcion_v1_carta{c:02d}_cifra_lector{lec}.txt") for x in ss]
        k = pc.norm(" ".join((PAL.get(cem.base(x)) or UNI.get((cem.base(sig[i - 1]) if i else None, cem.base(x))) or B.valor(x) or "") for i, x in enumerate(sig)))
    d, marcas = "", []
    for ln in des.read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ":" not in ln:
            continue
        ren, txt = ln.split(":", 1)
        for parte in re.split(r"(\[[^\]]*\?[^\]]*\])", txt):
            if re.fullmatch(r"\[[^\]]*\?[^\]]*\]", parte):
                marcas.append((len(d), ren.strip(), parte))
            else:
                d += pc.norm(parte)
    bloques = SequenceMatcher(None, d, k, autojunk=False).get_matching_blocks()
    o.append(f"## Carta {c} ({len(marcas)} dudas; parecido de toda la carta {pc.parecido(k, d):.3f})")
    for p, ren, m in marcas:
        antes = max((b for b in bloques if b.a + b.size <= p and b.size), key=lambda b: b.a, default=None)
        despues = min((b for b in bloques if b.a >= p and b.size), key=lambda b: b.a, default=None)
        ini = antes.b + antes.size if antes else 0
        fin = despues.b if despues else len(k)
        hueco = k[ini:fin] if fin >= ini and fin - ini <= 30 else "(sin anclar)"
        o.append(f"{ren}\t{m}\t{d[max(0, p - 12):p]}#{d[p:p + 12]}\t{hueco or '(nada)'}")
        total += 1
    o.append("")
o.insert(3, f"# {total} dudas en total.")
(R / "hoja_dudas_descifrados_v1.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
print("\n".join(o[:40]))
