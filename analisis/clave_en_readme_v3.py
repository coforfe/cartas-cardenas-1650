"""Versión 3 (2027-01-01): como la 2, con los siete valores de la edición v4 de la tabla A (resultados/edicion_tabla_a_v4.txt).
Versión 2 (2026-12-29): escribe la clave legible entre las marcas <!-- clave --> y <!-- /clave --> de README.es.md y README.md,
con las ediciones posteriores a las pruebas. La versión 1 (clave_en_readme.py) daba las tablas selladas tal cual, con las palabras del
nomenclátor de la tabla B partidas en trozos (161 = «ortug»).

Uso: python3 -I analisis/clave_en_readme_v3.py .

No cambia ninguna tabla sellada. Lee la tabla A (analisis/clave_1650_v2.py) y le añade los tres valores de la edición v3
(resultados/edicion_tabla_a_v3.txt: pe = ye, 2 = n, 4 = s). Lee la tabla B (resultados/em_B_todas.tsv con las reglas de
analisis/clave_desde_em.py) y le pone las 14 palabras juntadas de la edición v2 (resultados/tabla_b_v2_palabras.tsv).
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
sys.argv = [sys.argv[0], str(ROOT), "x"]


def mod(n, f):
    s = importlib.util.spec_from_file_location(n, ROOT / "analisis" / f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


A = mod("ka", "clave_1650_v2.py")
B = mod("cem", "clave_desde_em.py").cargar_clave(ROOT / "resultados" / "em_B_todas.tsv")
# Ediciones (no pruebas). Tabla A v3: valores de la K2 de Cyphersolver que subieron el parecido (resultados/edicion_tabla_a_v3.txt).
SUELTOS_A = dict(A.SUELTOS)
SUELTOS_A.update({"pe": "ye", "2": "n", "4": "s"})
# Tabla A v4: valores vistos en la carta de Laura (Génova, 1650) y en K2c, que subieron el parecido (resultados/edicion_tabla_a_v4.txt).
SUELTOS_A.update({"153": "orden", "179": "quenta", "180": "quanto", "hac": "haviendo", "p": "x", "sil": "su magestad", "pu": "yu"})
# Tabla B v2: palabras del nomenclátor juntadas (resultados/tabla_b_v2_palabras.tsv).
TABLA_B = dict(B.tabla)
for _l in (ROOT / "resultados" / "tabla_b_v2_palabras.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    if _l.strip():
        _s, _v = _l.split("\t")
        TABLA_B[_s] = _v
VOC = "aeiou"
CV = re.compile(r"[b-df-hj-np-tv-z][aeiou]")
VC = re.compile(r"[aeiou][b-df-hj-np-tv-z]")

T = {
    "es": {
        "h": "## La clave y el sistema de cifrado",
        "intro": "La embajada usó dos tablas de la misma familia: hasta el 4 de noviembre de 1650, la A; desde el 11 de noviembre, la B. "
                 "En las dos, la sílaba escrita cambia la consonante y conserva la vocal, los números de dos cifras van en filas de cinco "
                 "y hay un nomenclátor de palabras y signos sin valor. Lo que sigue lo escribe `analisis/clave_en_readme_v3.py` desde las "
                 "tablas selladas y sus ediciones posteriores; no se corrige a mano. Un «·» en la tabla quiere decir «cualquier vocal».",
        "A": "Tabla A: del 7 de septiembre al 4 de noviembre de 1650 (cartas 1-10)",
        "B": "Tabla B: del 11 de noviembre de 1650 a diciembre de 1653 (cartas 11-37)",
        "filas": "**Sílabas escritas.** Una sílaba de consonante y vocal se lee con otra consonante y la misma vocal",
        "inv": "**Sílabas al revés.** Una sílaba de vocal y consonante cambia la consonante final",
        "num": "**Números por filas de cinco.** El primero de la fila da la consonante y el puesto da la vocal (a, e, i, o, u)",
        "letras": "**Letras, números y signos sueltos**",
        "exc": "**Sílabas que no siguen su fila**",
        "nom": "**Nomenclátor: palabras con signo propio**",
        "nulos": "**Signos sin valor** (nulos o de puntuación)",
        "escrita": "Se escribe", "lee": "Se lee", "ej": "Ejemplo", "fila": "Fila", "vale": "Vale",
        "notaB": "La tabla B es la sellada (`resultados/em_B_todas.tsv`, la de la prueba 2) con una edición posterior: el alineador "
                 "repartía algunas palabras del nomenclátor entre signos vecinos (161 = «ortug», con la p en el signo de antes), y se "
                 "juntaron las 14 que suben el parecido con el descifrado de la época (`resultados/tabla_b_v2_palabras.tsv`, "
                 "`resultados/edicion_tabla_b_v2.txt`). Otros signos que salen pocas veces pueden seguir dando trozos (por ejemplo, "
                 "160 = «port»). Dos valores dependen del signo anterior: 169 tras 120^+ se lee «r» («per»), y ro tras ro no añade nada. "
                 "Solo se listan los signos vistos al menos dos veces y con un valor que gana en el 35 % de los casos o más.",
        "notaA": "La tabla A se cerró y se selló antes de la prueba 1. Después, como edición, se añadieron pe = ye, 2 = n y 4 = s, "
                 "tres valores de la clave K2 de Cyphersolver (`albornoz1648`) que suben un poco el parecido "
                 "(`resultados/edicion_tabla_a_v3.txt`), y siete más con la carta de Laura y K2c: 153, 179, 180, hac, p, sil y pu "
                 "(`resultados/edicion_tabla_a_v4.txt`). Las equivalencias de palabra con pocos casos son menos seguras.",
    },
    "en": {
        "h": "## The key and the cipher system",
        "intro": "The embassy used two tables of the same family: table A until 4 November 1650 and table B from 11 November. In both, "
                 "a written syllable changes its consonant and keeps its vowel, two-digit numbers go in rows of five, and there is a "
                 "nomenclator of words and signs with no value. What follows is written by `analisis/clave_en_readme_v3.py` from the sealed "
                 "tables and their later editions; it is not edited by hand. A «·» in the table stands for «any vowel».",
        "A": "Table A: 7 September to 4 November 1650 (letters 1-10)",
        "B": "Table B: 11 November 1650 to December 1653 (letters 11-37)",
        "filas": "**Written syllables.** A consonant-vowel syllable is read with another consonant and the same vowel",
        "inv": "**Reversed syllables.** A vowel-consonant syllable changes its final consonant",
        "num": "**Numbers in rows of five.** The first number of the row gives the consonant and the place gives the vowel (a, e, i, o, u)",
        "letras": "**Single letters, numbers and signs**",
        "exc": "**Syllables that do not follow their row**",
        "nom": "**Nomenclator: words with a sign of their own**",
        "nulos": "**Signs with no value** (nulls or punctuation)",
        "escrita": "Written", "lee": "Read", "ej": "Example", "fila": "Row", "vale": "Value",
        "notaB": "Table B is the sealed one (`resultados/em_B_todas.tsv`, used in test 2) with a later edition: the aligner had "
                 "spread some nomenclator words across neighbouring signs (161 = «ortug», with the p on the sign before), and the 14 that "
                 "raise the match with the period decipherment were joined (`resultados/tabla_b_v2_palabras.tsv`, "
                 "`resultados/edicion_tabla_b_v2.txt`). Other rare signs may still give pieces (for example, 160 = «port»). Two values "
                 "depend on the sign before: 169 after 120^+ reads «r» («per»), and ro after ro adds nothing. Only signs seen at least "
                 "twice, whose leading value wins in 35 % of cases or more, are listed.",
        "notaA": "Table A was closed and sealed before test 1. Later, as an edition, pe = ye, 2 = n and 4 = s were added: three "
                 "values of Cyphersolver's K2 key (`albornoz1648`) that raise the match slightly (`resultados/edicion_tabla_a_v3.txt`), and "
                 "seven more from Laura's letter and K2c: 153, 179, 180, hac, p, sil and pu (`resultados/edicion_tabla_a_v4.txt`). "
                 "Word equivalents with few cases are less certain.",
    },
}


def tabla(cab, filas):
    out = ["| " + " | ".join(cab) + " |", "|" + "|".join([":---:"] * len(cab)) + "|"]
    out += ["| " + " | ".join(f) + " |" for f in filas]
    return out


def cod(s):
    return "`" + s.replace("|", "\\|") + "`"


def lista(pares):
    return " · ".join(f"{cod(s)} {v}" for s, v in pares)


def orden(s):
    return (0, int(s), s) if s.isdigit() else (1, 0, s)


def tabla_A(t):
    o = [f"#### {t['A']}", ""]
    o += [t["filas"] + ":", ""]
    o += tabla([t["escrita"], t["lee"], t["ej"]],
               [[f"{cod(c + '·')}", f"{v}·", f"{cod(c + 'a')} = {v}a"] for c, v in sorted(A.FILAS.items())])
    o += ["", t["inv"] + ":", ""]
    o += tabla([t["escrita"], t["lee"], t["ej"]],
               [[f"{cod('·' + c)}", f"·{v}", f"{cod('e' + c)} = e{v}"] for c, v in sorted(A.INVERSAS.items())])
    o += ["", t["num"] + ":", ""]
    o += tabla([t["fila"], t["lee"]],
               [[f"{i}-{i + 4}", " ".join(c + x for x in VOC)] for i, c in sorted(A.NUM_FILAS.items())])
    sue = sorted(SUELTOS_A.items(), key=lambda x: orden(x[0]))
    letras = [(s, v) for s, v in sue if v and len(v) <= 3 and not CV.fullmatch(s)]
    exc = [(s, v) for s, v in sue if v and CV.fullmatch(s) and len(v) <= 3]
    nom = [(s, v) for s, v in sue if v and len(v) > 3]
    nul = [s for s, v in sue if not v]
    o += ["", t["letras"] + ": " + lista(letras), ""]
    o += [t["exc"] + ": " + lista(exc), ""]
    o += [t["nom"] + ": " + lista(nom), ""]
    o += [t["nulos"] + ": " + " · ".join(cod(s) for s in nul), ""]
    o += [f"*{t['notaA']}*", ""]
    return o


def tabla_B(t):
    tb = TABLA_B
    o = [f"#### {t['B']}", ""]
    o += [t["filas"] + ":", ""]
    o += tabla([t["escrita"], t["lee"], t["ej"]],
               [[f"{cod(c + '·')}", f"{v}·", f"{cod(c + 'a')} = {v}a"] for c, v in sorted(B.filas.items())])
    inv = sorted((s, v) for s, v in tb.items() if VC.fullmatch(s) and VC.fullmatch(v) and s[0] == v[0])
    o += ["", t["inv"] + ": " + lista(inv), ""]
    o += [t["num"] + ":", ""]
    o += tabla([t["fila"], t["lee"]],
               [[f"{i}-{i + 4}", " ".join(c + x for x in VOC)] for i, c in sorted(B.numfilas.items())])
    ya = {s for s, _ in inv}
    def en_fila(s, v):
        m = CV.fullmatch(s)
        if m and s[0] in B.filas and v == B.filas[s[0]] + s[1]:
            return True
        if re.fullmatch(r"\d\d", s):
            n = int(s); i = n - n % 5
            return i in B.numfilas and v == B.numfilas[i] + VOC[n - i]
        return False
    resto = sorted(((s, v) for s, v in tb.items() if s not in ya and not en_fila(s, v)), key=lambda x: orden(x[0]))
    letras = [(s, v) for s, v in resto if v and len(v) <= 3 and not CV.fullmatch(s)
              and not (s.isdigit() and int(s) >= 100)]
    exc = [(s, v) for s, v in resto if v and CV.fullmatch(s) and len(v) <= 3]
    nom = [(s, v) for s, v in resto if v and (len(v) > 3 or (s.isdigit() and int(s) >= 100))]
    nul = [s for s, v in resto if not v]
    o += ["", t["letras"] + ": " + lista(letras), ""]
    o += [t["exc"] + ": " + lista(exc), ""]
    o += [t["nom"] + ": " + lista(nom), ""]
    o += [t["nulos"] + ": " + " · ".join(cod(s) for s in nul), ""]
    o += [f"*{t['notaB']}*", ""]
    return o


for f, lang in (("README.es.md", "es"), ("README.md", "en")):
    p = ROOT / f
    s = p.read_text(encoding="utf-8")
    bloque = "\n".join(["<!-- clave -->", "", T[lang]["h"], "", T[lang]["intro"], ""] + tabla_A(T[lang]) + tabla_B(T[lang]) + ["<!-- /clave -->"])
    s2, n = re.subn(r"<!-- clave -->.*?<!-- /clave -->", lambda m: bloque, s, flags=re.S)
    assert n == 1, f
    p.write_text(s2, encoding="utf-8")
    print(f, "clave escrita")
