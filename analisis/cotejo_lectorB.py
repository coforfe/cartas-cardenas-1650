"""Descriptivo (no es prueba sellada): parecido entre la lectura con la clave de 1650 v2 congelada y el descifrado, para las
cartas copiadas por el lector B (subagentes, que no vieron la clave). Uso: python3 -I analisis/cotejo_lectorB.py . NN NN ..."""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
sys.argv = [sys.argv[0], str(ROOT), "x"] + sys.argv[2:]
spec = importlib.util.spec_from_file_location("pc", ROOT / "analisis" / "prueba_cotejo.py")
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
v2 = pc.cargar("clave_1650_v2")
R = ROOT / "resultados"
for c in [int(x) for x in sys.argv[3:]]:
    L = v2.leer_archivo(R / f"transcripcion_v1_carta{c:02d}_cifra_lectorB.txt")
    s = [x for _, ss in L for x in ss]
    con = sum(v2.valor(x) is not None for x in s)
    lect = pc.norm(" ".join(v2.valor(x) or "" for x in s))
    des = pc.norm(" ".join(l.split(":", 1)[1] for l in (R / f"transcripcion_v1_carta{c:02d}_descifrado_lectorB.txt")
                           .read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")))
    print(f"carta {c}: {len(s)} signos, {con / len(s):.2f} con valor, parecido {pc.parecido(lect, des):.3f}")
