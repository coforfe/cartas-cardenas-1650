"""Edición (no prueba): los cinco valores de la clave K2 de Cyphersolver (`albornoz1648`, Brice Dudout) que la tabla A deja sin valor,
propuestos en el issue 4794: a = h, pe = ye, 2 = n, 4 = s, 12 = d. La tabla A sellada (clave_1650_v2.py) no se toca.
Regla, fijada antes de medir (la misma que en Milán 1610): un valor entra solo si sube el parecido con el descifrado de la época en las
cartas 1-10, todas juntas. Las cartas 3, 4 y 5 ya se gastaron en la prueba 1: esto es edición.
Uso: python3 -I analisis/edicion_tabla_a_v3.py .   -> resultados/edicion_tabla_a_v3.txt"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]


def mod(n, f):
    s = importlib.util.spec_from_file_location(n, ROOT / "analisis" / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


pc, A = mod("pc", "prueba_cotejo.py"), mod("ka", "clave_1650_v2.py")
K2 = [("a", "h"), ("pe", "ye"), ("2", "n"), ("4", "s"), ("12", "d")]
CARTAS = []
for c in range(1, 11):
    lec = next(l for l in "AB" if (R / f"transcripcion_v1_carta{c:02d}_cifra_lector{l}.txt").exists())
    sig = [x for _, ss in A.leer_archivo(R / f"transcripcion_v1_carta{c:02d}_cifra_lector{lec}.txt") for x in ss]
    des = next(R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt" for l in "AB" if (R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt").exists())
    d = pc.norm(" ".join(l.split(":", 1)[1] for l in des.read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")))
    CARTAS.append((c, sig, d))


def medir(extra):
    def v(x):
        b = A.base(x)
        return extra[b] if b in extra else A.valor(x)
    por = []; tot_l = 0; tot = 0.0
    for c, sig, d in CARTAS:
        p = pc.parecido(pc.norm(" ".join(v(x) or "" for x in sig)), d); por.append(p); tot += p * len(d); tot_l += len(d)
    return tot / tot_l, por


base, por0 = medir({})
o = [f"# Edición de la tabla A con valores de la K2 (issue 4794). Parecido ponderado por longitud, cartas 1-10. Base (tabla A sellada): {base:.4f}",
     "signo\tvalor_K2\tveces_en_1-10\tvalor_tabla_A\tparecido_con_el_valor\tdiferencia\tentra"]
acept = {}
for s, val in K2:
    n = sum(A.base(x) == s for _, sig, _ in CARTAS for x in sig)
    p, _ = medir({s: val})
    entra = p > base
    o.append(f"{s}\t{val}\t{n}\t{A.valor(s)}\t{p:.4f}\t{p - base:+.4f}\t{'sí' if entra else 'no'}")
    if entra: acept[s] = val
fin, por = medir(acept)
o.append(f"# Con los aceptados juntos ({', '.join(f'{k} = {v}' for k, v in acept.items()) or 'ninguno'}): {fin:.4f} ({fin - base:+.4f})")
o.append("# Por carta, antes -> después: " + "; ".join(f"{c}: {a:.3f} -> {b:.3f}" for (c, _, _), a, b in zip(CARTAS, por0, por)))
(R / "edicion_tabla_a_v3.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
print("\n".join(o))
