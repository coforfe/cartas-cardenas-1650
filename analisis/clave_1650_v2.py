"""Clave de 1650, versión 2 CONGELADA (copia de clave_trabajo.py en el commit 911df38). La usa la prueba 1. No cambiarla.

Uso: python3 -I analisis/clave_trabajo.py . <cifra.txt>   -> imprime cada renglón con su lectura bajo la clave actual.

Estructura (la misma familia que la tabla de 1687, inferido):
  - FILAS: las sílabas escritas consonante+vocal cambian la consonante y conservan la vocal (n -> d: «no» = «do»).
  - INVERSAS: las sílabas vocal+consonante cambian la consonante final («el» = «es»).
  - SUELTOS: letras sueltas, números y figuras con su valor (letra, sílaba o palabra entera); "" es un nulo.
Lo que no tiene valor sale entre < >. Esta clave cambia al alinear: no sirve para ninguna prueba hasta que se cierre y se selle
en otro archivo.
"""
import re
import sys
from pathlib import Path

# Sílabas escritas consonante+vocal: consonante escrita -> consonante leída, la vocal se conserva (carta 2).
FILAS = {"n": "d", "m": "c", "r": "s", "t": "m", "l": "p", "d": "b", "x": "h"}
# Sílabas vocal+consonante: consonante final escrita -> leída (er = en, et = el, at = al...).
INVERSAS = {"l": "s", "r": "n", "t": "l"}
# Números en filas de cinco: primer número de la fila -> consonante (35-39 = la le li lo lu...).
NUM_FILAS = {25: "f", 30: "g", 35: "l", 40: "n", 45: "r", 50: "t", 57: "j"}
# Signos con valor propio (letras sueltas, sílabas fuera de fila, números de palabra, figuras). "" = nulo o signo de puntuación.
SUELTOS = {
    # letras sueltas
    "m": "r", "m=": "rr", "e": "n", "n": "s", "x": "e", "g": "y", "q": "y", "f": "o", "y": "f", "u": "d", "ig": "m",
    "3": "a", "6": "i", "7": "v", "18": "l",
    # sílabas que no siguen la fila
    "si": "te", "so": "ta", "ti": "mi", "fo": "yo", "lo": "po", "qi": "ne", "xe": "ce", "da": "ba", "de": "be",
    # números de sílaba sueltos
    "55": "que", "60": "jo",
    # palabras (nomenclátor)
    "207": "señor", "75": "consejo", "74": "como", "43": "no", "2ot": "satisfacion", "176": "particular", "177": "para",
    "136": "particular", "mil": "mente", "rog": "secretaria", "dol": "estado", "dil": "su magestad", "mul": "ministro",
    "163": "otra", "gi": "catolico", "85": "consideracion", "93": "conveniente", "D": "embaxador", "gos": "gente",
    "72": "buenos", "tin": "todos", "lot": "carta", "10": "aviso", "poz": "portugal", "vin": "v.e.", "fal": "flandes",
    "m4": "lla",
    # figuras
    "4*": "", "/": "",
    # añadidos al cotejar la carta 1 con su descifrado (2026-12-28, después de la lectura a ciegas)
    "D": "ingles", "fol": "frances", "fil": "francia", "pol": "portugal", "van": "rey", "gu": "guerra", "gus": "guerra",
    "tos": "trata", "124": "ellos", "144": "mucho", "ten": "tiempo", "t-": "aquello", "mol": "medio", "70": "bien",
    "98": "lo", "go": "ciudad", "135": "hecho", "192": "resolucion", "19": "m", "t": "c", "po": "yo", "fe": "che",
}


def base(s):
    return re.sub(r"(=|\^o|'|\.|,,|,|\?)+$", "", s)


def valor(s):
    b = base(s)
    if b in SUELTOS:
        return SUELTOS[b]
    if b.isdigit():
        n = int(b)
        for ini, c in NUM_FILAS.items():
            if ini <= n < ini + 5:
                return c + "aeiou"[n - ini]
        return None
    m = re.fullmatch(r"([b-df-hj-np-tv-z])([aeiou])", b)
    if m and m[1] in FILAS:
        return FILAS[m[1]] + m[2]
    m = re.fullmatch(r"([aeiou])([b-df-hj-np-tv-z])", b)
    if m and m[2] in INVERSAS:
        return m[1] + INVERSAS[m[2]]
    return None


def leer_archivo(path):
    out = []
    for linea in Path(path).read_text(encoding="utf-8").splitlines():
        if linea.startswith("#") or ":" not in linea:
            continue
        clave, cuerpo = linea.split(":", 1)
        cuerpo = re.sub(r"\[claro:.*$", " ", cuerpo)
        cuerpo = re.sub(r"\[[^\]]*\]", " ", cuerpo)
        out.append((clave.strip(), [s for s in cuerpo.split() if s]))
    return out


def leer(signos):
    r = []
    for s in signos:
        v = valor(s)
        r.append(f"<{s}>" if v is None else (v if v else "·"))
    return " ".join(r)


if __name__ == "__main__":
    ROOT = Path(sys.argv[1])
    for clave, signos in leer_archivo(ROOT / sys.argv[2]):
        print(f"{clave}: {leer(signos)}")
