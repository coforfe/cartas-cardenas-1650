"""Escribe la clave legible de las dos tablas congeladas entre las marcas <!-- clave --> y <!-- /clave --> de README.es.md y README.md.

Uso: python3 -I analisis/clave_en_readme.py .

No cambia ninguna tabla: lee la tabla A (analisis/clave_1650_v2.py) y la tabla B (resultados/em_B_todas.tsv con las reglas de
analisis/clave_desde_em.py) y las ordena por clases. Los valores de la tabla B salen tal como los dio el alineador: algunos son trozos de
palabra (161 = «ortug»), porque el alineador reparte las letras entre signos vecinos.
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
VOC = "aeiou"
CV = re.compile(r"[b-df-hj-np-tv-z][aeiou]")
VC = re.compile(r"[aeiou][b-df-hj-np-tv-z]")

T = {
    "es": {
        "h": "## La clave y el sistema de cifrado",
        "intro": "La embajada usó dos tablas de la misma familia: hasta el 4 de noviembre de 1650, la A; desde el 11 de noviembre, la B. "
                 "En las dos, la sílaba escrita cambia la consonante y conserva la vocal, los números de dos cifras van en filas de cinco "
                 "y hay un nomenclátor de palabras y signos sin valor. Lo que sigue lo escribe `analisis/clave_en_readme.py` desde las "
                 "tablas congeladas; no se corrige a mano. Un «·» en la tabla quiere decir «cualquier vocal».",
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
        "notaB": "Los valores de la tabla B salen tal como los dio el alineador. Algunos son trozos de palabra (161 = «ortug», 162 = "
                 "«ugues»), porque el alineador reparte las letras de una palabra entre signos vecinos; la lectura de la época dice "
                 "«portugueses». Solo se listan los signos vistos al menos dos veces y con un valor que gana en el 35 % de los casos o más.",
        "notaA": "La tabla A se cerró y se selló antes de la prueba 1. Las equivalencias de palabra con pocos casos son menos seguras.",
    },
    "en": {
        "h": "## The key and the cipher system",
        "intro": "The embassy used two tables of the same family: table A until 4 November 1650 and table B from 11 November. In both, "
                 "a written syllable changes its consonant and keeps its vowel, two-digit numbers go in rows of five, and there is a "
                 "nomenclator of words and signs with no value. What follows is written by `analisis/clave_en_readme.py` from the frozen "
                 "tables; it is not edited by hand. A «·» in the table stands for «any vowel».",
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
        "notaB": "Table B values are given as the aligner produced them. Some are pieces of words (161 = «ortug», 162 = «ugues»), "
                 "because the aligner shares the letters of one word among neighbouring signs; the period decipherment reads "
                 "«portugueses» (the Portuguese). Only signs seen at least twice, whose leading value wins in 35 % of cases or more, are listed.",
        "notaA": "Table A was closed and sealed before test 1. Word equivalents with few cases are less certain.",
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
    sue = sorted(A.SUELTOS.items(), key=lambda x: orden(x[0]))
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
    tb = B.tabla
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
