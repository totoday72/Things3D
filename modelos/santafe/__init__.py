"""Hyundai Santa Fe 2006 (primera generacion), V6 de 2.7 litros, automatico y 4x4."""
from .._moto import banco
from ._santafe import PUERTAS, SANTAFE, modelo

# El orden de importacion es el orden de armado.
from . import carroceria, motor, transmision, chasis, interior, electrico  # noqa: E402,F401  isort: skip
from .colores import COLORES  # noqa: F401

NOMBRE = "Hyundai Santa Fe 2006"
MESA = {"pos": [0, 30, 34], "centro": [0, 0, 0]}
SIN_COFRE = {k: v for k, v in PUERTAS.items() if k != "cofre"}
DEL_MOTOR = [p["clave"] for p in SANTAFE.piezas if "motor" in p["_grupos"]]
CASCO = ("piso", "pisoDel", "pisoTras", "cortafuego", "faldonDer", "faldonIzq", "soporteRadiador")


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def _motor(apoyos):
    return {
        "clave": "motorArmado", "nombre": "Motor V6 armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado", "seccion": "Motor",
        "acostar": None, "abre": "santafe-motor", "abreNombre": "al motor", "mira": (0.6, 1, 0.5),
        "abreTexto": f"Abrir y armar el motor ({len(DEL_MOTOR)} piezas)",
        "_apoyos": apoyos, "_tapa": [], "_contiene": DEL_MOTOR,
        "info": {
            "definicion": "Motor de gasolina de seis cilindros en V y 2.7 litros, con doble árbol de levas por bancada.",
            "uso": "Quema la gasolina y convierte esa energía en el giro que mueve las ruedas.",
            "conexion": "Va atravesado al frente, unido a la caja automática. Puedes abrirlo y armarlo por separado.",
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
        vistas=_vista([14, 6.5, 13], [0, 2.6, 0], {"pos": [0, 34, 40], "centro": [0, 0, 0]}),
        reparto=_reparto(64, 7), sacar=3, conjunto=_motor(["puenteDel", "faldonDer", "faldonIzq"]), base="piso",
        banco=banco("sfCaballetes", "moto", "rinTrasIzq"), puertas=PUERTAS, puertasCerradas=True)


def generar_motor():
    return modelo(
        f"{NOMBRE}: motor V6", _de("motor"), escala=0.14, origen=(150, 14, 20),
        vistas=_vista([10, 9, 12], [0, 6.5, 0]), reparto=_reparto(40), sacar=3,
        banco=banco("sfBancoMotor", "sMotor"))


def generar_transmision():
    return modelo(
        f"{NOMBRE}: transmisión 4x4", _de("transmision"), escala=0.045, origen=(0, 0, 0),
        vistas=_vista([10, 9, 14], [0, 1.6, 0]), reparto=_reparto(44), sacar=3,
        fondo=("piso", "pisoDel", "pisoTras"), conjunto=_motor([]))


def generar_chasis():
    return modelo(
        f"{NOMBRE}: suspensión, dirección, frenos y ruedas", _de("chasis"), escala=0.04, origen=(0, 0, 0),
        vistas=_vista([13, 8, 13], [0, 1.8, 0]), reparto=_reparto(54), sacar=3,
        fondo=[c for c in CASCO if c != "piso"], conjunto=_motor(["puenteDel"]), base="piso",
        banco=banco("sfCaballetes", "moto", "rinTrasIzq"))


def generar_carroceria():
    return modelo(
        f"{NOMBRE}: carrocería", _de("carroceria"), escala=0.036, origen=(0, 0, 0),
        vistas=_vista([14, 6.5, 13], [0, 2.6, 0]), reparto=_reparto(50), sacar=3, base="piso",
        banco=banco("sfCaballetes", "moto"), puertas=PUERTAS, puertasCerradas=True)


def generar_interior():
    return modelo(
        f"{NOMBRE}: interior", _de("interior"), escala=0.045, origen=(-40, 24, 0),
        vistas=_vista([4, 13, 14], [0, 2.4, 0]), reparto=_reparto(46), sacar=3, base="piso",
        puertas=SIN_COFRE, puertasCerradas=True)


def generar_electrico():
    return modelo(
        f"{NOMBRE}: sistema eléctrico", _de("electrico"), escala=0.036, origen=(0, 0, 0),
        vistas=_vista([13, 9, 13], [0, 2.6, 0]), reparto=_reparto(40), sacar=3, fondo=CASCO,
        puertas=SIN_COFRE, puertasCerradas=True)


PARTES = [
    {"id": "santafe", "nombre": "Armar todo el Santa Fe", "generar": generar_completo},
    {"id": "santafe-motor", "nombre": "Armar el motor V6", "generar": generar_motor},
    {"id": "santafe-transmision", "nombre": "Armar la transmisión 4x4", "generar": generar_transmision},
    {"id": "santafe-chasis", "nombre": "Armar suspensión, dirección, frenos y ruedas", "generar": generar_chasis},
    {"id": "santafe-carroceria", "nombre": "Armar la carrocería", "generar": generar_carroceria},
    {"id": "santafe-interior", "nombre": "Armar el interior", "generar": generar_interior},
    {"id": "santafe-electrico", "nombre": "Armar el sistema eléctrico y las luces", "generar": generar_electrico},
]
