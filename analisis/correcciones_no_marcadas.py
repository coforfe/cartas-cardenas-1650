"""Errores de la copia del lector que NO estaban marcados con «[?]» en los 14 descifrados, sacados comparando palabra a palabra la copia con la
segunda lectura (resultados/descifrados_segunda_lectura_v2.txt). No cuenta diferencias de ortografía, mayúsculas, abreviaturas ni corte de línea.
Uso: python3 -I analisis/correcciones_no_marcadas.py .  -> resultados/descifrados_correcciones_no_marcadas_v2.tsv"""
import importlib.util
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); R = ROOT / "resultados"
sys.argv = [sys.argv[0], str(ROOT), "x"]
s = importlib.util.spec_from_file_location("pc", ROOT / "analisis" / "prueba_cotejo.py"); pc = importlib.util.module_from_spec(s); s.loader.exec_module(pc)
GRAFIA = {("deeste", "deste"), ("deste", "deeste"), ("agora", "aora"), ("deestas", "destas"), ("deleo", "del"), ("", "c")}  # solo grafía o fórmula final
CARTAS = [6, 7, 19, 23, 24, 25, 26, 27, 28, 29, 30, 31, 34, 35]


def lineas(p):
    return {l[:6]: l[8:].strip() for l in p.read_text(encoding="utf-8").splitlines() if re.match(r"\d{3}_\d\d:", l)}


def forma(w):
    w = re.sub(r"V\[?uestra\]?", "V.", w); w = re.sub(r"E\[?xcelencia\]?", "E.", w)
    if re.search(r"\d", w):
        return re.sub(r"\D", "", w)  # las cifras cuentan: norm() las borraría
    return pc.norm(w.replace("[", "").replace("]", "")).replace("z", "c").replace("ç", "c")


def palabras(d):
    o = []
    for r in sorted(d):
        t = d[r]
        t = re.sub(r"\[(?:tachado|al margen|mancha)[^\]]*\]+", " ", t)
        t = re.sub(r"\[entre renglones: ([^\]]*)\]", r"\1", t).replace("[¿?]", " ¿¿ ").replace("[?]", "¿")
        for w in t.split():
            duda = "¿" in w; f = forma(w.replace("¿", ""))
            if f or duda:
                o.append((r, w.replace("¿", ""), f, duda))
    return o


v2 = lineas(R / "descifrados_segunda_lectura_v2.txt"); filas = []
for c in CARTAS:
    a = palabras(lineas(next(iter(sorted(R.glob(f"transcripcion_v1_carta{c:02d}_descifrado_lector?.txt"))))))
    pre = {x[0][:3] for x in a}
    b = palabras({r: t for r, t in v2.items() if r[:3] in pre})
    for op, i, j, k, m in SequenceMatcher(None, [x[2] for x in a], [x[2] for x in b], autojunk=False).get_opcodes():
        if op == "equal" or any(x[3] for x in a[i:j]) or "".join(x[2] for x in a[i:j]) == "".join(x[2] for x in b[k:m]):
            continue
        if ("".join(x[2] for x in a[i:j]), "".join(x[2] for x in b[k:m])) in GRAFIA:
            continue
        ren = (a[i:j] or b[k:m])[0][0]
        if (i and a[i - 1][3]) or (j < len(a) and a[j][3]):
            continue  # junto a una duda ya marcada: está en la revisión v2
        filas.append((c, ren, " ".join(x[1] for x in a[i:j]) or "(falta)", " ".join(x[1] for x in b[k:m]) or "(sobra)"))
cab = ["# Errores de la copia del lector sin marcar, vistos en la segunda lectura de los 14 descifrados. 2026-12-29. Las copias no se tocan.",
       "# Sacado con analisis/correcciones_no_marcadas.py; no cuenta ortografía, mayúsculas, abreviaturas ni corte de línea, ni lo que va junto a un «[?]».",
       "carta\trenglon\tcopia_del_lector\tsegunda_lectura"]
(R / "descifrados_correcciones_no_marcadas_v2.tsv").write_text("\n".join(cab + ["\t".join(map(str, f)) for f in filas]) + "\n", encoding="utf-8")
print(len(filas)); print("\n".join(" | ".join(map(str, f)) for f in filas))
