"""Segunda hoja de trabajo (no prueba ni lectura): los 14 descifrados de la época con dudas, renglón a renglón, con lo que da la clave en
TODO el renglón y no solo en el hueco. Se hace porque la revisión v1 siguió en varios sitios la copia del lector donde la clave decía otra
cosa. La clave es una pista: la decisión se toma mirando la foto y va en resultados/descifrados_revision_v2.tsv.
Uso: python3 -I analisis/hoja_dudas_descifrados_v2.py .   -> resultados/hoja_dudas_descifrados_v2.txt"""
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
o = ["# Los 14 descifrados con dudas: cada renglón de la copia del lector y, debajo, todo lo que da la clave en ese tramo (tabla A v3 en 1-10;",
     "# tabla B con las uniones y palabras de la edición v2 en 11-37). La clave va normalizada: sin h, v/u = b, y = i, sin letras dobles.", ""]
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
    d, filas = "", []
    for ln in des.read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ":" not in ln:
            continue
        ren, txt = ln.split(":", 1)
        ini = len(d)
        for parte in re.split(r"(\[[^\]]*\?[^\]]*\])", txt):
            if not re.fullmatch(r"\[[^\]]*\?[^\]]*\]", parte):
                d += pc.norm(parte)
        filas.append((ren.strip(), txt.strip(), ini, len(d)))
    bloques = [b for b in SequenceMatcher(None, d, k, autojunk=False).get_matching_blocks()]

    def a_clave(p, final):
        """Posición de la clave que toca al punto p de la copia; en un hueco, el borde de fuera, para no perder letras."""
        previo = (0, 0)
        for b in bloques:
            if b.size and b.a <= p < b.a + b.size:
                return b.b + p - b.a
            if b.a > p:
                return b.b if final else previo[1]
            previo = (b.a + b.size, b.b + b.size)
        return len(k)

    o.append(f"## Carta {c}")
    for ren, txt, a, b in filas:
        o.append(f"{ren}  {txt}")
        o.append(f"        {k[a_clave(a, False):a_clave(b, True)]}")
    o.append("")
(R / "hoja_dudas_descifrados_v2.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
