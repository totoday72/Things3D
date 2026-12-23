"""Medidas de cada pieza y en cual se apoya: python3 herramientas/cuerpo/indice.py TRABAJO  ->  modelos/cuerpo/medidas.json"""
import json
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, "..", "..")
sys.path.insert(0, RAIZ)
from modelos.cuerpo.ampliado import AMPLIADOS  # noqa: E402
from modelos.cuerpo.partes import SEXOS, ampliadas, partes  # noqa: E402


def cargar(carpeta):
    d = os.path.join(sys.argv[1], "salida", carpeta)
    P = np.fromfile(os.path.join(d, "p.bin"), "f4").reshape(-1, 3).astype("f8") * 100
    return {m["clave"]: P[m["po"]:m["po"] + m["v"]] for m in json.load(open(os.path.join(d, "m.json")))}


def apoyos(puntos, claves):
    """Para cada pieza, la mas cercana de las que ya estan puestas."""
    poca = [puntos[c][:: max(1, len(puntos[c]) // 90)] for c in claves]
    todo = np.vstack(poca)
    de = np.repeat(np.arange(len(poca)), [len(p) for p in poca])
    out = [-1]
    for i in range(1, len(poca)):
        previos = de < i
        d, k = cKDTree(todo[previos]).query(poca[i])
        out.append(int(de[previos][k[np.argmin(d)]]))
    return out


def modelo(puntos, claves):
    todo = [puntos[c] for c in claves]
    a, b = np.min([p.min(0) for p in todo], 0), np.max([p.max(0) for p in todo], 0)
    bajo = min((p[np.argmin(p[:, 1])] for p in todo), key=lambda q: q[1])
    r = lambda v: [round(float(x), 2) for x in v]
    return {"min": r(a), "max": r(b), "bajo": r(bajo), "apoyos": apoyos(puntos, claves)}


salida = {}
for carpeta in (*SEXOS, "ampliado"):
    puntos = cargar(carpeta)
    lista = [(g, ampliadas(g)) for g in AMPLIADOS] if carpeta == "ampliado" else [(p[0], p[3](carpeta)) for p in partes(carpeta)]
    salida[carpeta] = {"piezas": {c: [round(float(x), 2) for x in np.ptp(p, 0)] for c, p in puntos.items()},
                       "modelos": {k: modelo(puntos, [p["clave"] for p in piezas]) for k, piezas in lista}}
    print(carpeta, {k: len(v["apoyos"]) for k, v in salida[carpeta]["modelos"].items()})
with open(os.path.join(RAIZ, "modelos", "cuerpo", "medidas.json"), "w", encoding="utf-8") as f:
    json.dump(salida, f, separators=(",", ":"))
