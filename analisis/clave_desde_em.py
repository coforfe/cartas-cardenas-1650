"""Construye una clave a partir de la tabla del alineador EM (resultados/<nombre>.tsv) y lee con ella.

Como módulo: clave = cargar_clave(ruta_tsv); clave.valor(signo) -> texto o None; clave.leer_archivo(ruta) -> [(renglón, signos)].
Como programa: python3 -I analisis/clave_desde_em.py . resultados/<tabla>.tsv <cifra.txt>   (imprime la lectura)

Reglas (fijas, escritas antes de usarla en las cartas apartadas):
  1. Un signo visto al menos 2 veces cuyo valor más frecuente pesa al menos 0,35 toma ese valor («∅» = sin valor propio).
  2. Una sílaba escrita consonante+vocal que no cumpla 1 toma la consonante de su fila: la consonante leída más votada entre las
     sílabas de esa consonante escrita que sí cumplen 1 y dan consonante+misma vocal; la vocal se conserva.
  3. Un número de dos cifras que no cumpla 1 toma el valor de su fila de cinco (la consonante más votada entre los números de
     la misma fila que cumplen 1 y dan consonante+vocal, con la vocal por su puesto en la fila: a e i o u).
  4. Lo demás queda sin valor.
"""
import collections
import re
import sys
from pathlib import Path

IGUALES = {"4*": "8-"}
VOC = "aeiou"


def base(s):
    s = re.sub(r"(=|\^\w|'|\.|,,|,|\?|//|/)+$", "", s)
    return IGUALES.get(s, s)


class Clave:
    def __init__(self, tsv):
        self.tabla = {}
        for l in Path(tsv).read_text(encoding="utf-8").splitlines()[1:]:
            sg, val, veces, tot, prop = l.split("\t")
            if int(tot) >= 2 and float(prop) >= 0.35:
                self.tabla[sg] = "" if val == "∅" else val
        votos = collections.defaultdict(collections.Counter)
        nvotos = collections.defaultdict(collections.Counter)
        for sg, val in self.tabla.items():
            m = re.fullmatch(r"([b-df-hj-np-tv-z])([aeiou])", sg)
            if m and re.fullmatch(r"[b-df-hj-np-tv-zñ]" + m[2], val):
                votos[m[1]][val[0]] += 1
            if re.fullmatch(r"\d\d", sg) and re.fullmatch(r"[b-df-hj-np-tv-zñ][aeiou]", val):
                n = int(sg)
                # filas de cinco que empiezan en 0 o 5 (25-29, 30-34…): el puesto da la vocal
                ini = n - n % 5
                if VOC[n - ini] == val[1]:
                    nvotos[ini][val[0]] += 1
        self.filas = {c: v.most_common(1)[0][0] for c, v in votos.items()}
        self.numfilas = {i: v.most_common(1)[0][0] for i, v in nvotos.items()}

    def valor(self, s):
        b = base(s)
        if b in self.tabla:
            return self.tabla[b]
        m = re.fullmatch(r"([b-df-hj-np-tv-z])([aeiou])", b)
        if m and m[1] in self.filas:
            return self.filas[m[1]] + m[2]
        if re.fullmatch(r"\d\d", b):
            n = int(b)
            ini = n - n % 5
            if ini in self.numfilas:
                return self.numfilas[ini] + VOC[n - ini]
        return None

    @staticmethod
    def leer_archivo(path):
        out = []
        for linea in Path(path).read_text(encoding="utf-8").splitlines():
            if linea.startswith("#") or ":" not in linea:
                continue
            k, cuerpo = linea.split(":", 1)
            cuerpo = re.sub(r"\[claro:.*$", " ", cuerpo)
            cuerpo = re.sub(r"\[[^\]]*\]", " ", cuerpo)
            out.append((k.strip(), [s for s in cuerpo.split() if s and s != "XX"]))
        return out


def cargar_clave(tsv):
    return Clave(tsv)


if __name__ == "__main__":
    ROOT = Path(sys.argv[1])
    c = Clave(ROOT / sys.argv[2])
    for k, ss in c.leer_archivo(ROOT / sys.argv[3]):
        print(f"{k}: " + " ".join("·" if c.valor(s) == "" else (c.valor(s) or f"<{s}>") for s in ss))
