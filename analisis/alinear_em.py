"""Alineador EM (Viterbi duro) entre la cifra transcrita y el descifrado de la época, para sacar una tabla de signos.

Uso: python3 -I analisis/alinear_em.py . <salida_sin_extension> <carta> [<carta> ...]
     (cada carta es NN; usa la transcripción del lector A si existe y si no la del B)

Modelo: cada signo de la cifra, en orden, da un trozo de 0 a 5 letras del descifrado (normalizado: minúsculas, sin acentos
ni h, v=b, ç=z, sin dobles). Se empieza con una preferencia suave por la forma (una sílaba escrita «consonante+vocal» suele
dar dos letras acabadas en esa vocal; «vocal+consonante», dos letras empezando por esa vocal) y se itera: alinear con la
tabla actual (programación dinámica con banda), contar qué trozo sale con cada signo y rehacer la tabla.
No mira nada de las cartas apartadas: se niega a usar la 13 y la 26.
Escribe <salida>.tsv (signo, valor más frecuente, veces, total, proporción) y <salida>_alineacion.txt.
"""
import collections
import math
import re
import sys
import unicodedata
from pathlib import Path

SEED = 20370002
ROOT = Path(sys.argv[1]).resolve()
SALIDA = ROOT / "resultados" / sys.argv[2]
CARTAS = [int(c) for c in sys.argv[3:]]
if {13, 26} & set(CARTAS):
    sys.exit("Las cartas 13 y 26 están apartadas.")
R = ROOT / "resultados"
VOC = "aeiou"
MAXL = 5
ITER = 12


def archivo(c, tipo):
    for lec in "AB":
        p = R / f"transcripcion_v1_carta{c:02d}_{tipo}_lector{lec}.txt"
        if p.exists():
            return p
    return None


IGUALES = {"4*": "8-"}   # en la tabla B unos lectores anotan «4*» y otros «8-» para el mismo 8 cruzado (no hay 8- en la tabla A)


def base(s):
    s = re.sub(r"(=|\^\w|'|\.|,,|,|\?|//|/)+$", "", s)
    return IGUALES.get(s, s)


def signos(p):
    out = []
    for l in p.read_text(encoding="utf-8").splitlines():
        if l.startswith("#") or ":" not in l:
            continue
        cuerpo = re.sub(r"\[claro:.*$", " ", l.split(":", 1)[1])
        cuerpo = re.sub(r"\[[^\]]*\]", " ", cuerpo)
        out += [base(s) for s in cuerpo.split() if s and base(s) and base(s) != "XX"]
    return out


def norm(t):
    t = re.sub(r"\[[^\]]*\]", "", t.lower())
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-zñç]", "", t).replace("h", "").replace("ç", "z").replace("ñ", "n").replace("v", "b")
    return re.sub(r"(.)\1+", r"\1", t)


def texto(p):
    return norm(" ".join(l.split(":", 1)[1] for l in p.read_text(encoding="utf-8").splitlines()
                         if ":" in l and not l.startswith("#")))


def previa(tok, s):
    """Log-preferencia inicial por la forma del signo."""
    L = len(s)
    lp = -1.0 * abs(L - 2)
    m = re.fullmatch(r"[b-df-hj-np-tv-z]([aeiou])", tok)
    if m:
        lp += 3.0 if (L == 2 and s[-1] == m[1]) else 0
    m = re.fullmatch(r"([aeiou])[b-df-hj-np-tv-z]", tok)
    if m:
        lp += 3.0 if (L == 2 and s[0] == m[1]) else 0
    if L == 0:
        lp -= 2.0
    return lp


def viterbi(toks, txt, tabla, banda):
    n, m = len(toks), len(txt)
    INF = -1e18
    best = [dict() for _ in range(n + 1)]
    best[0][0] = (0.0, None)
    for i, tk in enumerate(toks):
        centro = (i + 1) * m / n
        lo, hi = max(0, int(centro - banda)), min(m, int(centro + banda))
        cur = best[i]
        nxt = best[i + 1]
        tt = tabla.get(tk, {})
        for j, (sc, _) in cur.items():
            for L in range(0, MAXL + 1):
                k = j + L
                if k > m or k < lo or k > hi:
                    continue
                s = txt[j:k]
                v = tt.get(s)
                if v is None:
                    v = previa(tk, s) - 6.0
                cand = sc + v
                if cand > nxt.get(k, (INF,))[0]:
                    nxt[k] = (cand, (j, s))
    if m not in best[n]:
        return None
    out, k = [], m
    for i in range(n, 0, -1):
        _, (j, s) = best[i][k]
        out.append(s)
        k = j
    return out[::-1]


datos = []
for c in CARTAS:
    pc, pd = archivo(c, "cifra"), archivo(c, "descifrado")
    if pc and pd:
        datos.append((c, signos(pc), texto(pd)))
print("cartas:", [c for c, _, _ in datos], "signos:", sum(len(t) for _, t, _ in datos))
tabla = {}
for it in range(ITER):
    cuenta = collections.defaultdict(collections.Counter)
    alins = {}
    for c, toks, txt in datos:
        banda = max(150, int(0.25 * len(txt)))
        a = viterbi(toks, txt, tabla, banda)
        if a is None:
            continue
        alins[c] = a
        for tk, s in zip(toks, a):
            cuenta[tk][s] += 1
    tabla = {}
    for tk, cnt in cuenta.items():
        tot = sum(cnt.values())
        tabla[tk] = {s: math.log((v + 0.1) / (tot + 1)) for s, v in cnt.items()}
    print("iteración", it + 1, "alineadas", len(alins))
filas = []
for tk, cnt in sorted(cuenta.items(), key=lambda kv: -sum(kv[1].values())):
    tot = sum(cnt.values())
    s, v = cnt.most_common(1)[0]
    filas.append(f"{tk}\t{s or '∅'}\t{v}\t{tot}\t{v / tot:.2f}")
SALIDA.with_suffix(".tsv").write_text("signo\tvalor\tveces\ttotal\tproporcion\n" + "\n".join(filas) + "\n", encoding="utf-8")
with open(str(SALIDA) + "_alineacion.txt", "w", encoding="utf-8") as f:
    for c, toks, _ in datos:
        if c in alins:
            f.write(f"## carta {c}\n" + " ".join(f"{t}={s or '∅'}" for t, s in zip(toks, alins[c])) + "\n")
print("escrito", SALIDA.with_suffix(".tsv").relative_to(ROOT))
