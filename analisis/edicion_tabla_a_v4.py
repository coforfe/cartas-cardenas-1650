"""Edición (no prueba), versión 4: valores para signos que la tabla A dejaba vacíos.
153, 179, 180, 209, hac y p salen de la carta de Diego de Laura (Génova, 18-3-1650; repositorio carta-laura-1650), que usa la misma
clave y cuya tabla se congeló antes de compararla con esta. sil sale de K2c (Brice Dudout, `penaranda1649`) y de Laura. xu y pu salen de
la serie de la x y de la p (xa = ha, xe = he, xi = hi, xo = ho; pe = ye, po = yo), propuestos también por Brice Dudout (K2d).
Se parte de la tabla A v3 (pe = ye, 2 = n, 4 = s). La tabla A sellada (clave_1650_v2.py) no se toca.
Regla, la misma de la v3: un valor entra solo si sube el parecido con el descifrado de la época en las cartas 1-10, todas juntas.
Uso: python3 -I analisis/edicion_tabla_a_v4.py .   -> resultados/edicion_tabla_a_v4.txt"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]


def mod(n, f):
    s = importlib.util.spec_from_file_location(n, ROOT / "analisis" / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


pc, A = mod("pc", "prueba_cotejo.py"), mod("ka", "clave_1650_v2.py")
V3 = {"pe": "ye", "2": "n", "4": "s"}
NUEVOS = [("153", "orden"), ("179", "quenta"), ("180", "quanto"), ("209", "secretario"), ("hac", "haviendo"), ("p", "x"),
          ("sil", "su magestad"), ("xu", "hu"), ("pu", "yu")]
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


base, por0 = medir(V3)
o = [f"# Edición v4 de la tabla A. Parecido ponderado por longitud, cartas 1-10. Base (tabla A v3): {base:.4f}",
     "signo\tvalor\tveces_en_1-10\tvalor_tabla_A\tparecido_con_el_valor\tdiferencia\tentra"]
acept = {}
for s, val in NUEVOS:
    n = sum(A.base(x) == s for _, sig, _ in CARTAS for x in sig)
    p, _ = medir({**V3, s: val})
    entra = p > base
    o.append(f"{s}\t{val}\t{n}\t{A.valor(s)}\t{p:.4f}\t{p - base:+.4f}\t{'sí' if entra else 'no'}")
    if entra: acept[s] = val
fin, por = medir({**V3, **acept})
o.append(f"# Con los aceptados juntos ({', '.join(f'{k} = {v}' for k, v in acept.items()) or 'ninguno'}): {fin:.4f} ({fin - base:+.4f})")
o.append("# Por carta, antes -> después: " + "; ".join(f"{c}: {a:.3f} -> {b:.3f}" for (c, _, _), a, b in zip(CARTAS, por0, por)))
(R / "edicion_tabla_a_v4.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
print("\n".join(o))
