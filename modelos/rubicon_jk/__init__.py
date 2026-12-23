"""Jeep Wrangler Rubicon de cuatro puertas (JK), modificado como el de las fotos de Erick."""
from .._moto import banco
from ._base import L, PUERTAS, RUBICON, modelo, terminar

# Primero se cambia lo heredado del dos puertas y luego se agrega lo propio.
from . import base_larga, carroceria, mecanica  # noqa: E402,F401  isort: skip
from .colores import COLORES  # noqa: F401

terminar()
NOMBRE = "Jeep Wrangler Rubicon JK de cuatro puertas"
MESA = {"pos": [0, 30, 34], "centro": [0, 0, 0]}
SIN_COFRE = {k: v for k, v in PUERTAS.items() if k != "cofre"}
DEL_MOTOR = [p["clave"] for p in RUBICON.piezas if "motor" in p["_grupos"]]
CASCO = ("piso", "pisoTras", "cortafuego", "faldonDer", "faldonIzq", "soporteRadiador")


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def _motor(apoyos):
    return {
        "clave": "motorArmado", "nombre": "Motor V6 armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado", "seccion": "Motor",
        "acostar": None, "abre": "rubicon-jk-motor", "abreNombre": "al motor", "mira": (0.6, 1, 0.5),
        "abreTexto": f"Abrir y armar el motor ({len(DEL_MOTOR)} piezas)",
        "_apoyos": apoyos, "_tapa": [], "_contiene": DEL_MOTOR,
        "info": {
            "definicion": "Motor Pentastar de gasolina, seis cilindros en V y 3.6 litros, con 285 caballos.",
            "uso": "Quema la gasolina y convierte esa energía en el giro que mueve las ruedas.",
            "conexion": "Va a lo largo, al frente, unido a la caja manual. Las fotos no lo muestran: es el que llevó este modelo de 2012 a 2018. Puedes abrirlo y armarlo por separado.",
            "original": f"Conjunto de {len(DEL_MOTOR)} piezas.",
        },
    }


def _reparto(ancho, fondo=6):
    return {"ancho": ancho, "adelante": fondo, "atras": -fondo, "repartir": True}


def _vista(pos, centro, mesa=MESA):
    return {"modelo": {"pos": pos, "centro": centro}, "piezas": mesa}


def generar_completo():
    return modelo(
        NOMBRE, lambda p: "motor" not in p["_grupos"], escala=0.036, origen=(-L / 2, -1.7, 0),
        vistas=_vista([14, 6.5, 13], [0, 3, 0], {"pos": [0, 34, 40], "centro": [0, 0, 0]}),
        reparto=_reparto(68, 7), sacar=3, conjunto=_motor(["soporteMotorBastDer", "soporteMotorBastIzq"]), base="chasis",
        banco=banco("rkCaballetes", "moto", "rinTrasIzq"), puertas=PUERTAS, puertasCerradas=True)


def generar_motor():
    return modelo(
        f"{NOMBRE}: motor V6", _de("motor"), escala=0.14, origen=(108, 32, 0),
        vistas=_vista([11, 9, 10], [0, 5.5, 0]), reparto=_reparto(44), sacar=3,
        banco=banco("jpBancoMotor", "moto"))


def generar_transmision():
    return modelo(
        f"{NOMBRE}: transmisión 4x4", _de("transmision"), escala=0.045, origen=(-L / 2, -1.7, 0),
        vistas=_vista([10, 9, 14], [0, 2.2, 0]), reparto=_reparto(46), sacar=3,
        conjunto=_motor(["chasis"]), base="chasis", banco=banco("rkCaballetes", "moto"))


def generar_chasis():
    return modelo(
        f"{NOMBRE}: bastidor, suspensión, dirección, frenos y ruedas", _de("chasis"), escala=0.04, origen=(-L / 2, -1.7, 0),
        vistas=_vista([13, 8, 13], [0, 2.2, 0]), reparto=_reparto(60), sacar=3,
        conjunto=_motor(["soporteMotorBastDer", "soporteMotorBastIzq"]), base="chasis",
        banco=banco("rkCaballetes", "moto", "rinTrasIzq"), puertas=SIN_COFRE, puertasCerradas=True)


def generar_carroceria():
    return modelo(
        f"{NOMBRE}: carrocería", _de("carroceria"), escala=0.036, origen=(-L / 2, -1.7, 0),
        vistas=_vista([14, 6.5, 13], [0, 3, 0]), reparto=_reparto(54), sacar=3, base="chasis",
        banco=banco("rkCaballetes", "moto"), puertas=PUERTAS, puertasCerradas=True)


def generar_interior():
    return modelo(
        f"{NOMBRE}: interior", _de("interior"), escala=0.045, origen=(-60, 48, 0),
        vistas=_vista([6, 11, 14], [0, 2.6, 0]), reparto=_reparto(46), sacar=3, base="piso",
        puertas=SIN_COFRE, puertasCerradas=True)


def generar_electrico():
    return modelo(
        f"{NOMBRE}: sistema eléctrico", _de("electrico"), escala=0.036, origen=(-L / 2, 40, 0),
        vistas=_vista([13, 9, 13], [0, 2, 0]), reparto=_reparto(42), sacar=3, fondo=CASCO,
        puertas=PUERTAS, puertasCerradas=True)


PARTES = [
    {"id": "rubicon-jk", "nombre": "Armar toda la Rubicon", "generar": generar_completo},
    {"id": "rubicon-jk-motor", "nombre": "Armar el motor V6", "generar": generar_motor},
    {"id": "rubicon-jk-transmision", "nombre": "Armar la transmisión 4x4", "generar": generar_transmision},
    {"id": "rubicon-jk-chasis", "nombre": "Armar bastidor, suspensión, dirección, frenos y ruedas", "generar": generar_chasis},
    {"id": "rubicon-jk-carroceria", "nombre": "Armar la carrocería", "generar": generar_carroceria},
    {"id": "rubicon-jk-interior", "nombre": "Armar el interior", "generar": generar_interior},
    {"id": "rubicon-jk-electrico", "nombre": "Armar el sistema eléctrico y las luces", "generar": generar_electrico},
]
