"""Componentes del Kia Rio hatchback 2017 (generacion YB), motor Kappa 1.4 MPI y caja manual de 6 velocidades.

El hatchback conserva la mecanica y buena parte de la cabina del sedan (modelos/rio/). Lo que no cambio de
forma se hereda de alli con heredar(); lo demas se describe aqui. El eje delantero esta en el mismo lugar que
en el sedan y el trasero va un centimetro mas atras.
Medidas y superficies: web/js/piezas/rio-yb/medidas.js.
"""
from copy import deepcopy
from fnmatch import fnmatchcase

from .._vehiculo import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS, Vehiculo, editar  # noqa: F401
from ..rio import RIO

VEHICULO = Vehiculo({"motor", "transmision", "chasis", "carroceria", "interior", "electrico"}, "kyForma")
YB = VEHICULO.catalogo
pieza, forma, par, varias = VEHICULO.pieza, VEHICULO.forma, VEHICULO.par, VEHICULO.varias
cable, modelo = VEHICULO.cable, VEHICULO.modelo

# Lo que se abre: eje de giro y grados. Las puertas giran sobre y; el cofre y el porton, sobre z.
PUERTAS = {
    "delDer": {"x": 88, "z": 80, "giro": 58}, "delIzq": {"x": 88, "z": -80, "giro": -58},
    "trasDer": {"x": -21, "z": 82, "giro": 58}, "trasIzq": {"x": -21, "z": -82, "giro": -58},
    "cofre": {"x": 111, "y": 99, "giro": 50, "eje": "z"},
    "porton": {"x": -150, "y": 135.4, "giro": -76, "eje": "z"},
}

SIN_SEDAN = set()                              # piezas del sedan que el hatchback no lleva
CAMBIO = {}                                    # referencia a una pieza del sedan: la que ocupa su lugar


def heredar(desde, hasta, sin=(), cambios=None, despues=None, textos=(), mover=None):
    """Copia las piezas del sedan que van de la clave desde hasta la clave hasta, incluidas.

    sin: claves que no lleva o que se describen de nuevo. cambios: campos distintos por clave (ver editar).
    En las dos, * es cualquier texto. despues: por clave, funcion que agrega piezas en ese punto del armado.
    textos: reemplazos en nombres y fichas. mover: funcion que corre la x de las piezas.
    """
    claves = [p["clave"] for p in RIO.piezas]
    inicio, despues, usadas = claves.index(desde), dict(despues or {}), set()
    for p in RIO.piezas[inicio:claves.index(hasta, inicio) + 1]:
        clave = p["clave"]
        fuera = [c for c in sin if fnmatchcase(clave, c)]
        if fuera:
            usadas.update(fuera)
            SIN_SEDAN.add(clave)
        else:
            p = deepcopy(p)
            if p["dibujo"] == "krForma":
                p["dibujo"] = "kyForma"
            if mover and p["marco"] == "moto" and any(p["pos"]):
                p["pos"][0] = mover(p["pos"][0])
            for a, b in textos:
                p["nombre"] = p["nombre"].replace(a, b)
                p["info"] = {k: v.replace(a, b) for k, v in p["info"].items()}
            for c, v in (cambios or {}).items():
                if fnmatchcase(clave, c):
                    usadas.add(c)
                    if "ruta" in v:
                        v = {**v, "pos": [sum(q[k] for q in v["ruta"]) / len(v["ruta"]) for k in range(3)]}
                    editar(p, v)
            YB.piezas.append(p)
        if clave in despues:
            despues.pop(clave)()
    sobran = ({*sin, *(cambios or {})} - usadas) | set(despues)
    assert not sobran, sorted(sobran)


def terminar():
    """Lleva los apoyos y lo que tapa cada pieza a las que reemplazan a las del sedan."""
    claves = {p["clave"] for p in YB.piezas} | {"motorArmado"}
    assert len(claves) == len(YB.piezas) + 1, "clave repetida"
    for p in YB.piezas:
        for k in ("_apoyos", "_tapa"):
            p[k] = list(dict.fromkeys(CAMBIO.get(c, c) for c in p[k]))
            faltan = [c for c in p[k] if c not in claves]
            assert not faltan, (p["clave"], k, faltan)
