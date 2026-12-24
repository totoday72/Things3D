"""Honda CRF1100L Africa Twin Adventure Sports 2025 con caja DCT: completa y sus cinco partes armables."""
from .._moto import banco
from ._moto import AFRICA, modelo
from .colores import COLORES  # noqa: F401

# El orden de importacion es el orden de armado.
from . import chasis, motor, frontal, electrico, trasera, carroceria  # noqa: E402,F401  isort: skip

NOMBRE = "Honda Africa Twin Adventure Sports"
SILUETA_MOTOR = ("carterSup", "carterInf", "carterAceite", "culata", "tapaCulata", "tapaDer", "tapaIzq", "tapaReduc")
RUEDAS = ("mazaDel", "aroDel", "llantaDel", "mazaTras", "aroTras", "llantaTras")
HORQUILLA = ("botella1", "botella2", "barra1", "barra2", "tijaInf", "tijaSup")


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def _parte(titulo, grupo, escala, origen, camara, ancho, sacar, **otras):
    return modelo(
        f"{NOMBRE}: {titulo}", _de(grupo), escala=escala, origen=origen,
        vistas={"modelo": camara, "piezas": {"pos": [0, 34, 40], "centro": [0, 1, 1.8]}},
        reparto={"ancho": ancho, "adelante": 4.8, "atras": -4.8, "repartir": True}, sacar=sacar, **otras)


def generar_motor():
    return _parte("motor", "motor", 0.13, (6, 20, 0), {"pos": [11, 9, 15], "centro": [0, 5, 0]}, 38, 3, banco=banco("atBancoMotor", "atMotor"))


def generar_electrico():
    return _parte("sistema eléctrico", "electrico", 0.075, (-8, 0, 0), {"pos": [-8, 11, -19], "centro": [0, 5.6, 0]}, 36, 2,
                  fondo=("cuadro", "subchasis", "tanque", "manubrio", "basculante", "asientodel", "asientotras", *HORQUILLA, *RUEDAS, *SILUETA_MOTOR))


def generar_frontal():
    return _parte("parte frontal", "frontal", 0.09, (58, 0, 0), {"pos": [14, 11, 18], "centro": [0, 6.6, 0]}, 38, 2.4, fondo=("cuadro", *SILUETA_MOTOR))


def generar_trasera():
    return _parte("parte trasera", "trasera", 0.1, (-68, 0, 0), {"pos": [-10, 10, 19], "centro": [0, 5, 0]}, 36, 2.4, fondo=("cuadro", *SILUETA_MOTOR))


def generar_chasis():
    return _parte("chasis", "chasis", 0.075, (-12, 0, 0), {"pos": [10, 9, 18], "centro": [0, 4.4, 0]}, 40, 2,
                  fondo=(*RUEDAS, *HORQUILLA, *SILUETA_MOTOR), banco=banco("atBancoMoto", "moto"))


def generar_completa():
    del_motor = [p for p in AFRICA.piezas if "motor" in p["_grupos"]]
    motor_armado = {
        "clave": "motorArmado", "nombre": "Motor armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado",
        "seccion": "Motor", "acostar": None, "abre": "africa-motor",
        "abreTexto": f"Abrir y armar el motor ({len(del_motor)} piezas)",
        "_apoyos": ["cuadro"], "_tapa": [], "_contiene": [p["clave"] for p in del_motor],
        "info": {
            "definicion": "Motor de 1084 cc, 4 tiempos, dos cilindros en línea, 8 válvulas Unicam, inyección y enfriamiento por agua. "
                          "Diámetro por carrera: 92 × 81.5 mm. Compresión: 10.5 a 1.",
            "uso": "Quema gasolina para producir la fuerza que mueve la moto: unos 100 caballos a 7500 vueltas por "
                   "minuto y 112 Nm a 5500. Incluye la caja automática de doble clutch (DCT) de 6 velocidades.",
            "conexion": "Se atornilla al centro del chasis. Puedes abrirlo y armarlo por separado.",
            "original": f"Conjunto de {len(del_motor)} piezas.",
        },
    }
    return modelo(
        f"{NOMBRE} completa", lambda p: "motor" not in p["_grupos"], escala=0.062, origen=(-6, 0, 0),
        vistas={"modelo": {"pos": [11, 8.6, 17], "centro": [0, 4.6, 0]},
                "piezas": {"pos": [0, 42, 48], "centro": [0, 0, 2]}},
        reparto={"ancho": 54, "adelante": 4, "atras": -4, "repartir": True}, sacar=2,
        banco=banco("atBancoMoto", "moto"), conjunto=motor_armado)


PARTES = [
    {"id": "africa", "nombre": "Armar toda la motocicleta", "generar": generar_completa},
    {"id": "africa-motor", "nombre": "Armar el motor", "generar": generar_motor},
    {"id": "africa-electrico", "nombre": "Armar el sistema eléctrico", "generar": generar_electrico},
    {"id": "africa-frontal", "nombre": "Armar la parte frontal", "generar": generar_frontal},
    {"id": "africa-trasera", "nombre": "Armar la parte trasera", "generar": generar_trasera},
    {"id": "africa-chasis", "nombre": "Armar el chasis", "generar": generar_chasis},
]
