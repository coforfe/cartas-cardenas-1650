"""Prueba 2: ¿la tabla B, sacada solo de cartas no apartadas, lee las cartas apartadas 13 (25-XI-1650) y 26 (22-VIII-1653)?

Uso: python3 -I analisis/prueba_tabla_b.py . calibrar     -> resultados/prueba02_calibracion.json
     python3 -I analisis/prueba_tabla_b.py . comprobar    -> resultados/prueba02_resultado.json

Medida: la de la prueba 1 (analisis/prueba_cotejo.py: parecido de letras con ortografía normalizada).
Claves: resultados/em_B_todas.tsv (tabla B, 24 cartas) para comprobar; resultados/em_B_sin_20_33_37.tsv (sin las cartas 20, 33 y 37)
para el control positivo; analisis/clave_1650_v2.py (tabla A) como comparación en la carta 13.
"""
import importlib.util
import json
import random
import sys
from pathlib import Path

SEED = 20370002
ROOT = Path(sys.argv[1]).resolve()
FASE = sys.argv[2]
R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]
spec = importlib.util.spec_from_file_location("pc", ROOT / "analisis" / "prueba_cotejo.py")
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
spec = importlib.util.spec_from_file_location("cem", ROOT / "analisis" / "clave_desde_em.py")
cem = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cem)


def arch(c, tipo):
    for lec in "AB":
        p = R / f"transcripcion_v1_carta{c:02d}_{tipo}_lector{lec}.txt"
        if p.exists():
            return p


def lectura(clave, c):
    return pc.norm(" ".join(clave.valor(s) or "" for _, ss in clave.leer_archivo(arch(c, "cifra")) for s in ss))


def descif(c):
    return pc.norm(" ".join(l.split(":", 1)[1] for l in arch(c, "descifrado").read_text(encoding="utf-8").splitlines()
                            if ":" in l and not l.startswith("#")))


if FASE == "calibrar":
    cv = cem.cargar_clave(R / "em_B_sin_20_33_37.tsv")
    pos = {c: round(pc.parecido(lectura(cv, c), descif(c)), 3) for c in (20, 33, 37)}
    cruz = [round(pc.parecido(lectura(cv, a), descif(b)), 3) for a, b in ((20, 33), (33, 37), (37, 20))]
    rng = random.Random(SEED)
    claves = sorted(cv.tabla)
    bar = []
    for _ in range(10):
        vals = [cv.tabla[k] for k in claves]
        rng.shuffle(vals)
        orig = dict(cv.tabla)
        cv.tabla = dict(zip(claves, vals))
        bar.append(pc.parecido(lectura(cv, 33), descif(33)))
        cv.tabla = orig
    neg = max(cruz + bar)
    umbral = round((min(pos.values()) + neg) / 2, 3)
    out = {"prueba": 2, "seed": SEED, "control_positivo_validacion_cruzada": pos, "control_negativo_cruzado": cruz,
           "control_negativo_barajado_max": round(max(bar), 3), "umbral": umbral}
    (R / "prueba02_calibracion.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out)
elif FASE == "comprobar":
    pred = json.loads((R / "prueba02_prediccion.json").read_text(encoding="utf-8"))
    B = cem.cargar_clave(R / "em_B_todas.tsv")
    spec = importlib.util.spec_from_file_location("ka", ROOT / "analisis" / "clave_1650_v2.py")
    A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
    res = {c: round(pc.parecido(lectura(B, c), descif(c)), 3) for c in pred["cartas"]}
    a13 = round(pc.parecido(pc.norm(" ".join(A.valor(s) or "" for _, ss in A.leer_archivo(arch(13, "cifra")) for s in ss)),
                            descif(13)), 3)
    pasan = sum(v >= pred["umbral"] for v in res.values())
    out = {"prueba": 2, "parecido_tabla_B": res, "carta13_con_tabla_A": a13, "umbral": pred["umbral"], "pasan": pasan,
           "B_mejor_que_A_en_13": res[13] > a13,
           "veredicto": "confirmada" if pasan == 2 and res[13] > a13 else "parcial" if pasan >= 1 else "refutada"}
    (R / "prueba02_resultado.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out)
