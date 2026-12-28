"""Descriptivo: lee cada carta no apartada con su tabla (A = clave_1650_v2 para las cartas 1-10; B = em_B_todas para 11-37) y mide
el parecido con el descifrado. Las cartas de la tabla B se usaron para sacarla (parecido optimista).
Uso: python3 -I analisis/leer_todas.py .   -> resultados/lecturas_v1_resumen.tsv y resultados/lecturas_v1/cartaNN.txt"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]


def mod(n, f):
    s = importlib.util.spec_from_file_location(n, ROOT / "analisis" / f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


pc, cem, A = mod("pc", "prueba_cotejo.py"), mod("cem", "clave_desde_em.py"), mod("ka", "clave_1650_v2.py")
B = cem.cargar_clave(R / "em_B_todas.tsv")
(R / "lecturas_v1").mkdir(exist_ok=True)
filas = ["carta\ttabla\tlector\tsignos\tcon_valor\tparecido"]
for c in [x for x in range(1, 38) if x not in (13, 26, 36)]:
    lec = next(l for l in "AB" if (R / f"transcripcion_v1_carta{c:02d}_cifra_lector{l}.txt").exists())
    cif = R / f"transcripcion_v1_carta{c:02d}_cifra_lector{lec}.txt"
    des = next(R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt" for l in "AB"
               if (R / f"transcripcion_v1_carta{c:02d}_descifrado_lector{l}.txt").exists())
    K, t = (A, "A") if c <= 10 else (B, "B")
    L = (A.leer_archivo(cif) if t == "A" else B.leer_archivo(cif))
    s = [x for _, ss in L for x in ss]
    n = sum(K.valor(x) is not None for x in s)
    lect = pc.norm(" ".join(K.valor(x) or "" for x in s))
    d = pc.norm(" ".join(l.split(":", 1)[1] for l in des.read_text(encoding="utf-8").splitlines() if ":" in l and not l.startswith("#")))
    filas.append(f"{c}\t{t}\t{lec}\t{len(s)}\t{n / len(s):.2f}\t{pc.parecido(lect, d):.3f}")
    with open(R / "lecturas_v1" / f"carta{c:02d}.txt", "w", encoding="utf-8") as f:
        f.write(f"# Carta {c}, tabla {t}, cifra del lector {lec}. «·» = signo sin valor propio; <x> = sin valor.\n")
        for k, ss in L:
            f.write(f"{k}: " + " ".join("·" if K.valor(x) == "" else (K.valor(x) or f"<{x}>") for x in ss) + "\n")
(R / "lecturas_v1_resumen.tsv").write_text("\n".join(filas) + "\n", encoding="utf-8")
print("\n".join(filas))
