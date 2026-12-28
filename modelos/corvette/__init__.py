"""Chevrolet Corvette cupe 1998 (C5), motor LS1 de 5.7 litros y caja manual T56 de 6 velocidades."""
from .._moto import banco
from ._corvette import CORVETTE, PUERTAS, modelo

# El orden de importacion es el orden de armado.
from . import carroceria, motor, transmision, chasis, interior, electrico  # noqa: E402,F401  isort: skip
from .colores import COLORES  # noqa: F401

NOMBRE = "Chevrolet Corvette 1998"
MESA = {"pos": [0, 30, 34], "centro": [0, 0, 0]}
DEL_MOTOR = [p["clave"] for p in CORVETTE.piezas if "motor" in p["_grupos"]]
CASCO = ("piso", "rielDer", "rielIzq", "tunel", "cortafuego", "pisoCarga", "soporteRadiador")
CABALLETES = banco("cvCaballetes", "moto", "rinTrasIzq")


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def _motor(apoyos):
    return {
        "clave": "motorArmado", "nombre": "Motor LS1 armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado", "seccion": "Motor",
        "acostar": None, "abre": "corvette-motor", "abreNombre": "al motor", "mira": (0.6, 1, 0.5),
        "abreTexto": f"Abrir y armar el motor ({len(DEL_MOTOR)} piezas)",
        "_apoyos": apoyos, "_tapa": [], "_contiene": DEL_MOTOR,
        "info": {
            "definicion": "Motor V8 de aluminio de 5.7 litros, con 16 válvulas movidas por varillas y 345 caballos de fuerza.",
            "uso": "Quema la gasolina y convierte esa energía en el giro que mueve las ruedas traseras.",
            "conexion": "Va detrás del eje delantero, unido a la caja por el tubo de torsión. Puedes abrirlo y armarlo por separado.",
            "original": f"Conjunto de {len(DEL_MOTOR)} piezas.",
        },
    }


def _reparto(ancho, fondo=6):
    return {"ancho": ancho, "adelante": fondo, "atras": -fondo, "repartir": True}


def _vista(pos, centro, mesa=MESA):
    return {"modelo": {"pos": pos, "centro": centro}, "piezas": mesa}


def generar_completo():
    return modelo(
        NOMBRE, lambda p: "motor" not in p["_grupos"], escala=0.036, origen=(0, 0, 0),
        vistas=_vista([14, 6, 12.5], [0, 2, 0], {"pos": [0, 36, 42], "centro": [0, 0, 0]}),
        reparto=_reparto(66, 7), sacar=3, conjunto=_motor(["cunaDel", "soporteMotorDer", "soporteMotorIzq"]), base="piso",
        banco=CABALLETES, puertas=PUERTAS, puertasCerradas=True)


def generar_motor():
    return modelo(
        f"{NOMBRE}: motor LS1", _de("motor"), escala=0.11, origen=(114, 4, 0),
        vistas=_vista([12, 8, 9], [0, 4, 0], {"pos": [0, 34, 38], "centro": [0, 0, 0]}), reparto=_reparto(60, 7), sacar=3,
        banco=banco("sfBancoMotor", "vMotor"))


def generar_transmision():
    return modelo(
        f"{NOMBRE}: embrague, caja y diferencial", _de("transmision"), escala=0.05, origen=(-20, 0, 0),
        vistas=_vista([9, 9, 13], [0, 1.8, 0]), reparto=_reparto(44), sacar=3,
        fondo=("piso", "rielDer", "rielIzq", "tunel"), conjunto=_motor([]))


def generar_chasis():
    return modelo(
        f"{NOMBRE}: suspensión, dirección, frenos y ruedas", _de("chasis"), escala=0.04, origen=(0, 0, 0),
        vistas=_vista([13, 8, 13], [0, 1.6, 0]), reparto=_reparto(60, 7), sacar=3,
        fondo=[c for c in CASCO if c not in ("piso", "rielDer", "rielIzq", "tunel")], conjunto=_motor(["cunaDel"]), base="piso", banco=CABALLETES)


def generar_carroceria():
    return modelo(
        f"{NOMBRE}: carrocería", _de("carroceria"), escala=0.036, origen=(0, 0, 0),
        vistas=_vista([14, 6, 12.5], [0, 2, 0]), reparto=_reparto(52), sacar=3, base="piso",
        banco=banco("cvCaballetes", "moto"), puertas=PUERTAS, puertasCerradas=True)


def generar_interior():
    return modelo(
        f"{NOMBRE}: interior", _de("interior"), escala=0.05, origen=(-10, 10, 0),
        vistas=_vista([-8, 11, 8], [1, 2, 0]), reparto=_reparto(46), sacar=3, base="piso",
        puertas={k: v for k, v in PUERTAS.items() if k.startswith("puerta")}, puertasCerradas=True)


def generar_electrico():
    return modelo(
        f"{NOMBRE}: sistema eléctrico", _de("electrico"), escala=0.036, origen=(0, 0, 0),
        vistas=_vista([13, 9, 13], [0, 2, 0]), reparto=_reparto(44), sacar=3, fondo=CASCO,
        puertas=PUERTAS, puertasCerradas=True)


PARTES = [
    {"id": "corvette", "nombre": "Armar todo el Corvette", "generar": generar_completo},
    {"id": "corvette-motor", "nombre": "Armar el motor LS1", "generar": generar_motor},
    {"id": "corvette-transmision", "nombre": "Armar embrague, caja y diferencial", "generar": generar_transmision},
    {"id": "corvette-chasis", "nombre": "Armar suspensión, dirección, frenos y ruedas", "generar": generar_chasis},
    {"id": "corvette-carroceria", "nombre": "Armar la carrocería", "generar": generar_carroceria},
    {"id": "corvette-interior", "nombre": "Armar el interior", "generar": generar_interior},
    {"id": "corvette-electrico", "nombre": "Armar el sistema eléctrico y las luces", "generar": generar_electrico},
]
