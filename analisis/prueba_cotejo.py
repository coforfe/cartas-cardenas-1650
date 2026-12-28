"""Prueba 1: ¿la clave de 1650 (versión 2, congelada) lee cartas que no se usaron para sacarla?

Uso: python3 -I analisis/prueba_cotejo.py . calibrar       -> controles y umbral (resultados/prueba01_calibracion.json)
     python3 -I analisis/prueba_cotejo.py . comprobar      -> cartas 3, 4 y 5 (resultados/prueba01_resultado.json)

Medida: parecido entre la lectura de la cifra con la clave y el descifrado de la época, como proporción de letras en común
(difflib.SequenceMatcher.ratio) tras normalizar la ortografía (minúsculas, sin acentos ni h, v=b=u, y=i, ç=z, sin dobles).
Los signos sin valor no aportan letras.
"""
import difflib
import importlib.util
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

SEED = 20370001
ROOT = Path(sys.argv[1]).resolve()
FASE = sys.argv[2]
R = ROOT / "resultados"


def cargar(nombre):
    spec = importlib.util.spec_from_file_location(nombre, ROOT / "analisis" / f"{nombre}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def norm(t):
    t = re.sub(r"\[[^\]]*\]", "", t.lower())
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-zñç]", "", t).replace("h", "").replace("ç", "z").replace("ñ", "n")
    t = t.translate(str.maketrans("vuy", "bbi"))
    return re.sub(r"(.)\1+", r"\1", t)


def descifrado(c):
    p = R / f"transcripcion_v1_carta{c:02d}_descifrado_lectorA.txt"
    return norm(" ".join(l.split(":", 1)[1] for l in p.read_text(encoding="utf-8").splitlines()
                         if ":" in l and not l.startswith("#")))


def lectura(clave, c):
    L = clave.leer_archivo(R / f"transcripcion_v1_carta{c:02d}_cifra_lectorA.txt")
    return norm(" ".join(clave.valor(s) or "" for _, ss in L for s in ss))


def parecido(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


if FASE == "calibrar":
    v1, v2 = cargar("clave_trabajo_v1"), cargar("clave_1650_v2")
    rng = random.Random(SEED)
    pos = parecido(lectura(v1, 1), descifrado(1))            # carta 1 leída con la clave sacada solo de la carta 2
    neg_cruce = [parecido(lectura(v2, 1), descifrado(2)), parecido(lectura(v2, 2), descifrado(1))]
    # control negativo 2: la clave v2 con los valores barajados entre signos
    vals = sorted(v2.SUELTOS.items())
    perm = [v for _, v in vals]
    neg_bar = []
    for _ in range(20):
        rng.shuffle(perm)
        orig = dict(v2.SUELTOS)
        v2.SUELTOS.clear(); v2.SUELTOS.update({k: p for (k, _), p in zip(vals, perm)})
        neg_bar.append(parecido(lectura(v2, 1), descifrado(1)))
        v2.SUELTOS.clear(); v2.SUELTOS.update(orig)
    neg = max(neg_cruce + neg_bar)
    umbral = round((pos + neg) / 2, 3)
    out = {"prueba": 1, "seed": SEED, "control_positivo_carta1_clave_v1": round(pos, 3),
           "control_negativo_cruzado": [round(x, 3) for x in neg_cruce],
           "control_negativo_barajado_max": round(max(neg_bar), 3), "umbral": umbral}
    (R / "prueba01_calibracion.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out)
elif FASE == "comprobar":
    v2 = cargar("clave_1650_v2")
    pred = json.loads((R / "prueba01_prediccion.json").read_text(encoding="utf-8"))
    res = {c: round(parecido(lectura(v2, c), descifrado(c)), 3) for c in pred["cartas"]}
    pasan = sum(v >= pred["umbral"] for v in res.values())
    out = {"prueba": 1, "parecido": res, "umbral": pred["umbral"], "pasan": pasan,
           "veredicto": "confirmada" if pasan == len(res) else "parcial" if pasan == len(res) - 1 else "refutada"}
    (R / "prueba01_resultado.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out)
