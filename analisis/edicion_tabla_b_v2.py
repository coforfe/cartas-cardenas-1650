"""Edición (no prueba): une los trozos de palabra de la tabla B, como propone Cyphersolver en el issue 4794 (161 162 = «portugues»).
El emparejamiento EM reparte a veces una palabra entre dos signos seguidos y repite letras: 161 = «ortug», 162 = «ugues».
Regla, fijada antes de medir: para cada par de signos seguidos (x, y) que sale dos veces o más, si el final del valor de x coincide con el
principio del de y (dos letras o más), se propone quitar ese trozo repetido al valor de y. Entra solo si sube el parecido con el descifrado
de la época en las cartas de la tabla B (11-37, sin las apartadas 13 y 26 ni la 36), todas juntas. La tabla em_B_todas.tsv no se toca.
Uso: python3 -I analisis/edicion_tabla_b_v2.py .   -> resultados/edicion_tabla_b_v2.txt y resultados/tabla_b_v2.tsv"""
import importlib.util
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]


def mod(n, f):
    s = importlib.util.spec_from_file_location(n, ROOT / "analisis" / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


pc, cem = mod("pc", "prueba_cotejo.py"), mod("cem", "clave_desde_em.py")
B = cem.cargar_clave(R / "em_B_todas.tsv")
CARTAS = []
for c in [x for x in range(11, 38) if x not in (13, 26, 36)]:
    lec = next(l for l in "AB" if (R / f"transcripcion_v1_carta{c:02d}_cifra_lector{l}.txt").exists())
    sig = [x for _, ss in B.leer_archivo(R / f"transcripcion_v1_carta{c:02d}_cifra_lector{lec}.txt") for x in ss]
    des = next(R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt" for l in "AB" if (R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt").exists())
    d = pc.norm(" ".join(l.split(":", 1)[1] for l in des.read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")))
    CARTAS.append((c, sig, d))


def medir(extra):
    tot = n = 0.0
    for c, sig, d in CARTAS:
        v = [extra.get((cem.base(sig[i - 1]) if i else None, cem.base(x)), B.valor(x)) for i, x in enumerate(sig)]
        tot += pc.parecido(pc.norm(" ".join(x or "" for x in v)), d) * len(d); n += len(d)
    return tot / n


pares = Counter((cem.base(a), cem.base(b)) for _, sig, _ in CARTAS for a, b in zip(sig, sig[1:]))
cand = []
for (a, b), k in sorted(pares.items()):
    va, vb = B.valor(a) or "", B.valor(b) or ""
    if k < 2 or len(va) < 2 or len(vb) < 2:
        continue
    sol = max((j for j in range(2, min(len(va), len(vb)) + 1) if va[-j:] == vb[:j]), default=0)
    if sol:
        cand.append((a, b, k, va, vb, vb[sol:]))
base = medir({})
o = [f"# Trozos repetidos entre signos seguidos de la tabla B (issue 4794). Parecido ponderado, cartas de la tabla B. Base: {base:.4f}",
     "signo_1\tsigno_2\tveces_seguidos\tvalor_1\tvalor_2\tvalor_2_propuesto_tras_signo_1\tparecido\tdiferencia\tentra"]
acept = {}
for a, b, k, va, vb, nv in cand:
    p = medir({(a, b): nv}); e = p > base
    o.append(f"{a}\t{b}\t{k}\t{va}\t{vb}\t{nv or '∅'}\t{p:.4f}\t{p - base:+.4f}\t{'sí' if e else 'no'}")
    if e: acept[(a, b)] = nv
fin = medir(acept)
o.append(f"# Con los aceptados juntos ({len(acept)}): {fin:.4f} ({fin - base:+.4f})")
(R / "edicion_tabla_b_v2.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
(R / "tabla_b_v2_uniones.tsv").write_text("signo_anterior\tsigno\tvalor_tras_el_anterior\n" + "".join(f"{a}\t{b}\t{v}\n" for (a, b), v in acept.items()), encoding="utf-8")
print("\n".join(o))

# Segunda parte, fijada antes de medir: palabras de nomenclátor repartidas entre vecinos (161 = «ortug», con la «p» en el signo de antes y
# «ues» en el de después). Para cada signo de número de tres cifras, en la alineación EM se juntan las letras que sobran al signo de antes
# (lo que su alineación tiene de más tras su valor de tabla), las del propio signo y las que sobran al de después (lo que tiene de más
# antes de su valor). La palabra más repetida, si sale dos veces o más, se propone como valor entero; entra si sube el parecido.
import re
toks = [t.split("=", 1) for t in (R / "em_B_todas_alineacion.txt").read_text(encoding="utf-8").split() if "=" in t]
palabras = {}
for i in range(1, len(toks) - 1):
    (pa, pv), (s, sv), (na, nv) = toks[i - 1], toks[i], toks[i + 1]
    b = cem.base(s)
    if not re.fullmatch(r"\d{3}", b):
        continue
    tp, tn = B.valor(pa) or "", B.valor(na) or ""
    pv, sv, nv = ("" if x == "∅" else x for x in (pv, sv, nv))
    pre = pv[len(tp):] if tp and pv.startswith(tp) else ""
    post = nv[:len(nv) - len(tn)] if tn and nv.endswith(tn) else ""
    palabras.setdefault(b, Counter())[pre + sv + post] += 1
o2 = ["", "# Palabras de nomenclátor repartidas entre vecinos. Base de esta parte: tabla B con las uniones aceptadas arriba.",
      "signo\tvalor_tabla_B\tpalabra_propuesta\tveces\tparecido\tdiferencia\tentra"]
base2 = fin; extra2 = dict(acept); enteras = {}


def medir2(extra, ent):
    tot = n = 0.0
    for c, sig, d in CARTAS:
        v = [ent.get(cem.base(x), extra.get((cem.base(sig[i - 1]) if i else None, cem.base(x)), B.valor(x))) for i, x in enumerate(sig)]
        tot += pc.parecido(pc.norm(" ".join(x or "" for x in v)), d) * len(d); n += len(d)
    return tot / n


for b, cnt in sorted(palabras.items()):
    w, k = cnt.most_common(1)[0]
    if k < 2 or w == (B.valor(b) or ""):
        continue
    p = medir2(extra2, {**enteras, b: w}); e = p > base2
    o2.append(f"{b}\t{B.valor(b)}\t{w}\t{k}\t{p:.4f}\t{p - base2:+.4f}\t{'sí' if e else 'no'}")
    if e: enteras[b] = w; base2 = p
o2.append(f"# Con todo lo aceptado (uniones {len(acept)}, palabras {len(enteras)}): {base2:.4f} ({base2 - base:+.4f} sobre la tabla B)")
with open(R / "edicion_tabla_b_v2.txt", "a", encoding="utf-8") as f:
    f.write("\n".join(o2) + "\n")
(R / "tabla_b_v2_palabras.tsv").write_text("signo\tvalor\n" + "".join(f"{k}\t{v}\n" for k, v in enteras.items()), encoding="utf-8")
print("\n".join(o2))
