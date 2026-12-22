"""Refrigerador de dos puertas verticales con dispensador de hielo y agua."""
from ._refri import PUERTAS, REFRI, modelo

# El orden de importacion es el orden de armado.
from . import gabinete, frio, compresor, agua, electrico, hielo, puertas  # noqa: E402,F401  isort: skip
from .colores import COLORES  # noqa: F401

frio.tapa_unidad()

NOMBRE = "Refrigerador con dispensador de hielo"
CUERPO = ("gabinete",)
VISTA_MESA = {"pos": [0, 24, 28], "centro": [0, 0.5, 0.6]}


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


DEL_COMPRESOR = [p["clave"] for p in REFRI.piezas if "compresor" in p["_grupos"]]


def _compresor():
    return {
        "clave": "compresorArmado", "nombre": "Compresor armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "compresorArmado", "seccion": "Unidad",
        "acostar": None, "abre": "refri-compresor", "abreNombre": "al compresor", "mira": (-0.35, 0.3, -1),
        "abreTexto": f"Abrir y armar el compresor ({len(DEL_COMPRESOR)} piezas)",
        "_apoyos": frio.APOYO_COMPRESOR, "_tapa": [], "_contiene": DEL_COMPRESOR,
        "info": {
            "definicion": "Bomba sellada con un motor eléctrico dentro. Usa refrigerante R600a (isobutano).",
            "uso": "Aspira el gas frío del evaporador, lo comprime y lo empuja al condensador. Es el "
                   "corazón del sistema de enfriamiento.",
            "conexion": "Va abajo y atrás, sobre cuatro amortiguadores. Puedes abrirlo y armarlo por separado.",
            "original": f"Unidad, n.º 28. Conjunto de {len(DEL_COMPRESOR)} piezas.",
        },
    }


def generar_completo():
    return modelo(
        NOMBRE, lambda p: "compresor" not in p["_grupos"], escala=0.06, origen=(0, 0, 0),
        vistas={"modelo": {"pos": [2.5, 8.2, 20], "centro": [0, 5.1, 0.6]},
                "piezas": {"pos": [0, 28, 34], "centro": [0, 0, 0]}},
        reparto={"ancho": 44, "adelante": 4.6, "atras": -4, "repartir": True}, sacar=3,
        conjunto=_compresor(), base="gabinete", puertas=PUERTAS)


def generar_gabinete():
    return modelo(
        f"{NOMBRE}: gabinete", _de("gabinete"), escala=0.06, origen=(0, 0, 0),
        vistas={"modelo": {"pos": [4, 8, 18], "centro": [0, 5.1, 0]}, "piezas": VISTA_MESA},
        reparto={"ancho": 30, "adelante": 4, "atras": -4, "repartir": True}, sacar=3, base="gabinete")


def generar_frio():
    return modelo(
        f"{NOMBRE}: sistema de enfriamiento", _de("frio"), escala=0.09, origen=(-4, 6, -20),
        vistas={"modelo": {"pos": [-7, 10, -17], "centro": [0, 5.4, 0]}, "piezas": VISTA_MESA},
        reparto={"ancho": 32, "adelante": 4.4, "atras": -4.4, "repartir": True}, sacar=2.4,
        fondo=CUERPO, conjunto=_compresor())


def generar_compresor():
    return modelo(
        f"{NOMBRE}: compresor", _de("compresor"), escala=0.42, origen=(26, 10, -23),
        vistas={"modelo": {"pos": [9, 9, 12], "centro": [0, 3.2, 0]}, "piezas": {"pos": [0, 22, 25], "centro": [0, 0.5, 1.6]}},
        reparto={"ancho": 26, "adelante": 4.6, "atras": -4.6, "repartir": True}, sacar=3)


def generar_hielo():
    return modelo(
        f"{NOMBRE}: hielo y dispensador", _de("hielo"), escala=0.075, origen=(-25, 0, 6),
        vistas={"modelo": {"pos": [5, 11.5, 13], "centro": [0, 9.4, 0]}, "piezas": VISTA_MESA},
        reparto={"ancho": 32, "adelante": 5, "atras": -5, "repartir": True}, sacar=2.4,
        puertas={"cong": PUERTAS["cong"]})


def generar_agua():
    return modelo(
        f"{NOMBRE}: sistema de agua", _de("agua"), escala=0.06, origen=(0, 0, 0),
        vistas={"modelo": {"pos": [-9, 9, -17], "centro": [0, 5.1, 0]}, "piezas": {"pos": [0, 17, 21], "centro": [0, 0.5, 1]}},
        reparto={"ancho": 20, "adelante": 3.6, "atras": -3.6, "repartir": True}, sacar=2.4,
        fondo=CUERPO, puertas={"cong": PUERTAS["cong"]})


def generar_puertas():
    return modelo(
        f"{NOMBRE}: puertas", _de("puertas"), escala=0.06, origen=(0, 0, 20),
        vistas={"modelo": {"pos": [3, 8, 19], "centro": [0, 5.1, 0]}, "piezas": VISTA_MESA},
        reparto={"ancho": 32, "adelante": 4, "atras": -4, "repartir": True}, sacar=2.4,
        fondo=CUERPO, puertas=PUERTAS)


def generar_electrico():
    return modelo(
        f"{NOMBRE}: sistema eléctrico", _de("electrico"), escala=0.06, origen=(0, 0, 0),
        vistas={"modelo": {"pos": [-8, 9, -17], "centro": [0, 5.1, 0]}, "piezas": {"pos": [0, 19, 23], "centro": [0, 0.5, 1]}},
        reparto={"ancho": 22, "adelante": 3.6, "atras": -3.6, "repartir": True}, sacar=2.4,
        fondo=CUERPO, conjunto=_compresor(), puertas={"cong": PUERTAS["cong"]})


PARTES = [
    {"id": "refri", "nombre": "Armar todo el refrigerador", "generar": generar_completo},
    {"id": "refri-gabinete", "nombre": "Armar el gabinete, repisas y cajones", "generar": generar_gabinete},
    {"id": "refri-frio", "nombre": "Armar el sistema de enfriamiento", "generar": generar_frio},
    {"id": "refri-compresor", "nombre": "Armar el compresor", "generar": generar_compresor},
    {"id": "refri-hielo", "nombre": "Armar la fábrica y el dispensador de hielo", "generar": generar_hielo},
    {"id": "refri-agua", "nombre": "Armar el sistema de agua", "generar": generar_agua},
    {"id": "refri-puertas", "nombre": "Armar las puertas", "generar": generar_puertas},
    {"id": "refri-electrico", "nombre": "Armar el sistema eléctrico", "generar": generar_electrico},
]
