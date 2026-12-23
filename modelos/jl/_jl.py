"""Componentes del Jeep Wrangler Rubicon 2026 (JL, cuatro puertas), V6 3.6, automatica de 8 y 4x4.

El JL conserva la arquitectura del JK de 2016: lo que no cambio de forma se hereda de modelos/jeep/
con heredar(), corrido a la batalla larga, y lo demas se describe aqui. El eje delantero esta en el mismo
lugar y todo lo de atras se corre LARGO centimetros. El piso queda en y = PISO.
Medidas y superficies: web/js/piezas/jl/medidas.js.
"""
import re
from copy import deepcopy
from math import cos, radians, sin

from .._vehiculo import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS, Vehiculo  # noqa: F401
from ..jeep import JEEP

_VEHICULO = Vehiculo({"motor", "transmision", "chasis", "carroceria", "interior", "electrico"}, "jlForma")
JL = _VEHICULO.catalogo
pieza, forma, par, varias = _VEHICULO.pieza, _VEHICULO.forma, _VEHICULO.par, _VEHICULO.varias
cable, modelo = _VEHICULO.cable, _VEHICULO.modelo

LARGO, PISO = 58.5, -1.5
X, XT, Y = 121.15, -179.65, 40                    # ejes de las ruedas

PUERTAS = {
    "delDer": {"x": 53, "z": 79, "giro": 62}, "delIzq": {"x": 53, "z": -79, "giro": -62},
    "trasDer": {"x": -49, "z": 79, "giro": 62}, "trasIzq": {"x": -49, "z": -79, "giro": -62},
    "porton": {"x": -238.5, "z": 63, "giro": 88},
    "cofre": {"x": 85, "y": 117, "giro": 42, "eje": "z"},
    "luneta": {"x": -223.5, "y": 176, "giro": -80, "eje": "z"},
}


def del_motor(x, y, z):
    """Pasa un punto del marco del motor (z al frente, x a la izquierda) al vehiculo."""
    t = radians(4)
    return [round(108 + z * cos(t) - y * sin(t), 2), round(66 + z * sin(t) + y * cos(t), 2), round(-x, 2)]


# ---------- Herencia ----------
def atras(x):
    """Lleva una x del JK al bastidor largo: igual adelante, corrida atras y estirada en medio."""
    if x >= -20:
        return x
    return round(x - LARGO if x <= -60 else -20 - (-20 - x) * (40 + LARGO) / 40, 2)


def cabina(x):
    """Igual, pero sin mover los asientos delanteros ni el poste entre las puertas."""
    return x if x > -56 else round(x - LARGO, 2)


ABSOLUTOS = {"jpBrazo": (0, 1), "jpBarraRotulas": (0, 1), "sfTubo": (0,), "sfBarra": (0,), "sfCintaPar": (0,), "sfCableado": (0, 1), "jpBarraRollo": (0,)}
ENTEROS = {"jpPiso", "jpUmbralTras", "jpCostadoInt", "jpPorton", "jpBisagraPorton", "jpLuneta", "jpTanque", "jpProtectorTanque", "jpAlfombra"}


def _punto(v, f):
    """Corre los [x, y, z] que haya dentro de una lista anidada."""
    if isinstance(v, (list, tuple)):
        if len(v) == 3 and all(isinstance(n, (int, float)) for n in v):
            return [f(v[0]), v[1], v[2]]
        return [_punto(n, f) for n in v]
    return v


def _correr(p, f):
    if p["marco"] != "moto" and p["dibujo"] != "cable":
        return
    if "ruta" in p:
        p["ruta"] = [q and _punto(q, f) for q in p["ruta"]]
        puntos = [q for q in p["ruta"] if q]
        p["pos"] = [sum(q[k] for q in puntos) / len(puntos) for k in range(3)]
    elif p["dibujo"] in ABSOLUTOS:
        for i in ABSOLUTOS[p["dibujo"]]:
            p["args"][i] = _punto(p["args"][i], f)
    elif p["dibujo"] in ENTEROS:
        if p["args"][:1] != [False]:             # la mitad delantera del piso y de la alfombra no se mueve
            p["pos"][0] -= LARGO
    elif p["dibujo"] == "jlForma" and not any(p["pos"]):
        for q in p["args"][0]:
            if q[0] == "tubo":
                q[2] = _punto(q[2], f)
    else:
        p["pos"][0] = f(p["pos"][0])


def _editar(p, cambio):
    """cambio: campos de la pieza; tambien definicion, uso, conexion, cantidad y sujeta de su ficha."""
    for k, v in cambio.items():
        if callable(v):
            v = v(p)
        if k in ("definicion", "uso", "conexion"):
            p["info"][k] = v
        elif k == "cantidad":
            p["info"]["original"] = re.sub(r"(vehículo: )\d+", rf"\g<1>{v}", p["info"]["original"])
        elif k == "sujeta":
            p["info"]["original"] = re.sub(r" Se fija con .*", "", p["info"]["original"]) + f" Se fija con {v}."
        elif k in ("apoyos", "tapa", "grupos"):
            p["_" + k] = set(v) if k == "grupos" else list(v)
        elif k == "seccion":
            p["info"]["original"] = p["info"]["original"].replace(p["seccion"], v, 1)
            p[k] = v
        else:
            p[k] = list(v) if isinstance(v, tuple) else v


def sin_lamina(p):
    """Quita el numero de lamina, porque es el del catalogo de 2016."""
    p["info"]["original"] = re.sub(r", n\.º [^.]*\.", ".", p["info"]["original"])


def heredar(desde, hasta, sin=(), cambios=None, mover=atras, textos=()):
    """Copia las piezas del JK que van de la clave desde hasta la clave hasta, incluidas.

    sin: claves que el JL no lleva o que se describen de nuevo. cambios: campos distintos por clave.
    En las dos, * es el lado (Der o Izq). textos: reemplazos en nombres y fichas.
    """
    claves = [p["clave"] for p in JEEP.piezas]
    sin = {c.replace("*", s) for c in sin for s in ("Der", "Izq")}
    cambios = {c.replace("*", s): (v, s) for c, v in (cambios or {}).items() for s in ("Der", "Izq")}
    usadas = set()
    inicio = claves.index(desde)
    for p in JEEP.piezas[inicio:claves.index(hasta, inicio) + 1]:
        if p["clave"] in sin:
            usadas.add(p["clave"])
            continue
        p = deepcopy(p)
        if p["dibujo"] == "jpForma":
            p["dibujo"] = "jlForma"
        sin_lamina(p)
        _correr(p, mover)
        for a, b in textos:
            p["nombre"] = p["nombre"].replace(a, b)
            p["seccion"] = p["seccion"].replace(a, b)
            p["info"] = {k: v.replace(a, b) for k, v in p["info"].items()}
        if p["clave"] in cambios:
            v, lado = cambios[p["clave"]]
            usadas.add(p["clave"])
            _editar(p, {k: [c.replace("*", lado) for c in q] if k in ("apoyos", "tapa") else q for k, q in v.items()})
        JL.piezas.append(p)
    pedidas = {c for c in (*sin, *cambios) if c in claves}
    assert usadas == pedidas, sorted(pedidas - usadas)
