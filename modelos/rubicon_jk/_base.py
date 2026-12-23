"""Componentes de la Rubicon de las fotos, a partir de los del Wrangler de dos puertas.

Las dos comparten frente, motor, caja y ejes. La de cuatro puertas mide 52.3 cm mas entre ejes: lo de
atras se corre y lo que va de adelante a atras se alarga (web/js/piezas/rubicon-jk/adaptar.js). Aqui
se copia el catalogo del otro Jeep y se cambia lo que es distinto. Ejes: los de jeep/_jeep.py.
"""
from copy import deepcopy

from .. import jeep  # noqa: F401  llena el catalogo JEEP
from .._vehiculo import Vehiculo
from ..jeep._jeep import JEEP

L = 52.3
_VEHICULO = Vehiculo(JEEP.grupos, "jpForma")
RUBICON = _VEHICULO.catalogo
RUBICON.piezas = deepcopy(JEEP.piezas)
pieza, forma, par, varias, cable = _VEHICULO.pieza, _VEHICULO.forma, _VEHICULO.par, _VEHICULO.varias, _VEHICULO.cable
modelo = _VEHICULO.modelo


def x_nueva(x, a=-20, b=-60):
    """x del dos puertas a la de este: igual delante de a, corrida detras de b y estirada en medio."""
    return x if x >= a else x - L if x <= b else x - L * (a - x) / (a - b)


def _puntos(v, f):
    """Cambia la x de cada punto [x, y, z] dentro de listas anidadas."""
    if isinstance(v, (list, tuple)):
        if len(v) == 3 and all(isinstance(n, (int, float)) for n in v):
            return [round(f(v[0]), 2), v[1], v[2]]
        return [_puntos(q, f) for q in v]
    return v


def _elegir(claves):
    """Claves exactas, o terminadas en * para un principio comun. Falla si alguna no existe."""
    for c in claves:
        hay = [p for p in RUBICON.piezas if (p["clave"].startswith(c[:-1]) if c[-1] == "*" else p["clave"] == c)]
        assert hay, c
        yield from hay


def quitar(*claves):
    fuera = {p["clave"] for p in _elegir(claves)}
    RUBICON.piezas = [p for p in RUBICON.piezas if p["clave"] not in fuera]
    for p in RUBICON.piezas:
        for k in ("_apoyos", "_tapa"):
            p[k] = [c for c in p[k] if c not in fuera]


def correr(*claves, dx=-L, dy=0):
    for p in _elegir(claves):
        p["pos"][0] = round(p["pos"][0] + dx, 2)
        p["pos"][1] = round(p["pos"][1] + dy, 2)
        if "ruta" in p:
            p["ruta"] = _puntos(p["ruta"], lambda x: x + dx)


def alargar_ruta(*claves):
    """Cables, tubos y cableados que van de adelante a atras: se mueve su recorrido."""
    for p in _elegir(claves):
        if "ruta" in p:
            p["ruta"] = _puntos(p["ruta"], x_nueva)
            p["pos"] = [sum(q[k] for q in p["ruta"]) / len(p["ruta"]) for k in range(3)]
        else:
            p["args"] = _puntos(p["args"], x_nueva)


def adaptar(*claves, estira=None, angosta=None, **acabado):
    """estira: puntos [x, x nueva]. angosta: puntos [z, z nueva], desde el centro. acabado: material original = material nuevo."""
    o = {**({"estira": estira} if estira else {}), **({"angosta": angosta} if angosta else {})}
    for p in _elegir(claves):
        if p["dibujo"] == "rkAdaptada":            # ya estaba adaptada: se suman los cambios
            dibujo, args, antes = p["args"]
        else:
            dibujo, args, antes = p["dibujo"], p["args"], {}
        nuevo = {**antes, **o, "acabado": {**antes.get("acabado", {}), **acabado}}
        p.update(dibujo="rkAdaptada", args=[dibujo, args, nuevo])


def cambiar(*claves, nombre=None, que=None, uso=None, donde=None, **datos):
    for p in _elegir(claves):
        p.update(datos)
        if nombre:
            p["nombre"] = nombre
        for k, v in (("definicion", que), ("uso", uso), ("conexion", donde)):
            if v:
                p["info"][k] = v


def apoyar(clave, *nuevos):
    next(_elegir([clave]))["_apoyos"].extend(nuevos)


def rotular(antes, despues):
    """Cambia un texto en los nombres y las fichas."""
    for p in RUBICON.piezas:
        for d, claves in ((p, ("nombre", "seccion")), (p["info"], list(p["info"]))):
            for k in claves:
                d[k] = d[k].replace(antes, despues)


def terminar():
    """Una pieza agregada con la clave de otra toma su lugar en el orden de armado."""
    unicas = {}
    for p in RUBICON.piezas:
        unicas[p["clave"]] = p
    RUBICON.piezas = list(unicas.values())


PUERTAS = {
    "delDer": {"x": 53, "z": 79, "giro": 62}, "delIzq": {"x": 53, "z": -79, "giro": -62},
    "trasDer": {"x": -41, "z": 80, "giro": 62}, "trasIzq": {"x": -41, "z": -80, "giro": -62},
    "porton": {"x": -180 - L, "z": 57.6, "giro": 88},
    "cofre": {"x": 85, "y": 117, "giro": 42, "eje": "z"},
    "luneta": {"x": -165 - L, "y": 176, "giro": -80, "eje": "z"},
}
