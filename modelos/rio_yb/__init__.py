"""Kia Rio hatchback 2017 (generacion YB), motor Kappa 1.4 MPI y caja manual de 6 velocidades."""
from .._moto import banco
from ._rio_yb import PUERTAS, YB, modelo, terminar

# El orden de importacion es el orden de armado.
from . import carroceria, motor, transmision, chasis, interior, electrico  # noqa: E402,F401  isort: skip
from .colores import COLORES  # noqa: F401

terminar()

NOMBRE = "Kia Rio Hatchback 2017"
MESA = {"pos": [0, 30, 34], "centro": [0, 0, 0]}
SIN_COFRE = {k: v for k, v in PUERTAS.items() if k != "cofre"}
DEL_MOTOR = [p["clave"] for p in YB.piezas if "motor" in p["_grupos"]]
CASCO = ("piso", "pisoDel", "pisoTras", "cortafuego", "faldonDer", "faldonIzq", "soporteRadiador")


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def _motor(apoyos):
    return {
        "clave": "motorArmado", "nombre": "Motor 1.4 armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado", "seccion": "Motor",
        "acostar": None, "abre": "rio-yb-motor", "abreNombre": "al motor", "mira": (0.6, 1, 0.5),
        "abreTexto": f"Abrir y armar el motor ({len(DEL_MOTOR)} piezas)",
        "_apoyos": apoyos, "_tapa": [], "_contiene": DEL_MOTOR,
        "info": {
            "definicion": "Motor Kappa de gasolina, con cuatro cilindros en línea, 1.4 litros, inyección en el múltiple y dos árboles de levas. Da 100 caballos.",
            "uso": "Quema la gasolina y convierte esa energía en el giro que mueve las ruedas.",
            "conexion": "Va atravesado al frente, unido a la caja manual. Puedes abrirlo y armarlo por separado.",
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
        banco=banco("krCaballetes", "moto", "rinTrasIzq"), puertas=PUERTAS, puertasCerradas=True)


def generar_motor():
    return modelo(
        f"{NOMBRE}: motor 1.4", _de("motor"), escala=0.14, origen=(142, 7, 14),
        vistas=_vista([10, 9, 12], [0, 6.5, 0]), reparto=_reparto(40), sacar=3,
        banco=banco("sfBancoMotor", "kMotor"))


def generar_transmision():
    return modelo(
        f"{NOMBRE}: caja manual y embrague", _de("transmision"), escala=0.045, origen=(0, 0, 0),
        vistas=_vista([10, 9, 14], [0, 1.6, 0]), reparto=_reparto(44), sacar=3,
        fondo=("piso", "pisoDel", "pisoTras"), conjunto=_motor([]))


def generar_chasis():
    return modelo(
        f"{NOMBRE}: suspensión, dirección, frenos y ruedas", _de("chasis"), escala=0.04, origen=(0, 0, 0),
        vistas=_vista([13, 8, 13], [0, 1.8, 0]), reparto=_reparto(54), sacar=3,
        fondo=[c for c in CASCO if c != "piso"], conjunto=_motor(["puenteDel"]), base="piso",
        banco=banco("krCaballetes", "moto", "rinTrasIzq"))


def generar_carroceria():
    return modelo(
        f"{NOMBRE}: carrocería", _de("carroceria"), escala=0.036, origen=(0, 0, 0),
        vistas=_vista([14, 6.5, 13], [0, 2.6, 0]), reparto=_reparto(50), sacar=3, base="piso",
        banco=banco("krCaballetes", "moto"), puertas=PUERTAS, puertasCerradas=True)


def generar_interior():
    return modelo(
        f"{NOMBRE}: interior", _de("interior"), escala=0.045, origen=(-40, 24, 0),
        vistas=_vista([4, 13, 14], [0, 2.4, 0]), reparto=_reparto(46), sacar=3, base="piso",
        puertas=SIN_COFRE, puertasCerradas=True)


def generar_electrico():
    return modelo(
        f"{NOMBRE}: sistema eléctrico", _de("electrico"), escala=0.036, origen=(0, 0, 0),
        vistas=_vista([13, 9, 13], [0, 2.6, 0]), reparto=_reparto(40), sacar=3, fondo=CASCO,
        puertas=PUERTAS, puertasCerradas=True)


PARTES = [
    {"id": "rio-yb", "nombre": "Armar todo el Kia Rio Hatchback", "generar": generar_completo},
    {"id": "rio-yb-motor", "nombre": "Armar el motor 1.4", "generar": generar_motor},
    {"id": "rio-yb-transmision", "nombre": "Armar la caja manual y embrague", "generar": generar_transmision},
    {"id": "rio-yb-chasis", "nombre": "Armar suspensión, dirección, frenos y ruedas", "generar": generar_chasis},
    {"id": "rio-yb-carroceria", "nombre": "Armar la carrocería", "generar": generar_carroceria},
    {"id": "rio-yb-interior", "nombre": "Armar el interior", "generar": generar_interior},
    {"id": "rio-yb-electrico", "nombre": "Armar el sistema eléctrico y las luces", "generar": generar_electrico},
]
