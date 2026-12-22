"""Yamaha Crux 110 (YD110D-4): la moto completa y sus cinco partes armables."""
from . import _moto

# El orden de importacion es el orden de armado.
from . import chasis, motor, frontal, trasera, electrico  # noqa: E402,F401  isort: skip

NOMBRE = "Yamaha Crux 110"
SILUETA_MOTOR = ("carterIzq", "carterDer", "cilindro", "culata", "tapaCulata", "tapaEmbrague",
                 "tapaMagneto", "tapaCadena")


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def generar_motor():
    return _moto.modelo(
        f"{NOMBRE}: motor", _de("motor"), escala=0.24, origen=(2, 12.5, 0),
        vistas={"modelo": {"pos": [8.5, 9.5, 15], "centro": [0, 5.2, 0]},
                "piezas": {"pos": [0, 23, 27], "centro": [0, 0.5, 2.6]}},
        reparto={"ancho": 26, "adelante": 4, "atras": -3.6, "repartir": True}, sacar=3,
        banco=_banco("bancoMotor", "motor"))


def generar_electrico():
    return _moto.modelo(
        f"{NOMBRE}: sistema eléctrico", _de("electrico"), escala=0.09, origen=(-8, 0, 0),
        vistas={"modelo": {"pos": [-7, 10, -17], "centro": [0, 5.2, 0]},
                "piezas": {"pos": [0, 19, 22], "centro": [0, 1, 1.4]}},
        reparto={"ancho": 22, "adelante": 4, "atras": -4, "repartir": True}, sacar=2,
        fondo=("cuadro", "caballeteCentral", "tanque", "manubrio", "puenteSuperior", "puenteInferior",
               "soporteFaro", "botella1", "botella2", "barra1", "barra2", "rinDel", "llantaDel",
               "rinTras", "llantaTras", "basculante", "asiento", *SILUETA_MOTOR))


def generar_frontal():
    return _moto.modelo(
        f"{NOMBRE}: parte frontal", _de("frontal"), escala=0.115, origen=(48, 0, 0),
        vistas={"modelo": {"pos": [12, 11, 16], "centro": [0, 6.4, 0]},
                "piezas": {"pos": [0, 22, 25], "centro": [0, 1, 1.6]}},
        reparto={"ancho": 25, "adelante": 4.5, "atras": -4.5, "repartir": True}, sacar=2.4,
        fondo=("cuadro", "caballeteCentral", *SILUETA_MOTOR))


def generar_trasera():
    return _moto.modelo(
        f"{NOMBRE}: parte trasera", _de("trasera"), escala=0.13, origen=(-55, 0, 0),
        vistas={"modelo": {"pos": [-10, 10, -17], "centro": [0, 5, 0]},
                "piezas": {"pos": [0, 21, 24], "centro": [0, 1, 1.6]}},
        reparto={"ancho": 25, "adelante": 5, "atras": -5, "repartir": True}, sacar=2.4,
        fondo=("cuadro", "caballeteCentral", "asiento", *SILUETA_MOTOR))


def generar_chasis():
    return _moto.modelo(
        f"{NOMBRE}: chasis", _de("chasis"), escala=0.085, origen=(-20, 0, 0),
        vistas={"modelo": {"pos": [9, 8.5, 16], "centro": [0, 3.9, 0]},
                "piezas": {"pos": [0, 21, 24], "centro": [0, 1, 1.8]}},
        reparto={"ancho": 25, "adelante": 4, "atras": -4, "repartir": True}, sacar=2,
        fondo=("rinDel", "llantaDel", "rinTras", "llantaTras", "botella1", "botella2", "barra1",
               "barra2", "puenteInferior", *SILUETA_MOTOR),
        banco=_banco("bancoMoto", "moto", ocultar="caballeteCentral"))


def generar_completa():
    del_motor = [p for p in _moto.PIEZAS if "motor" in p["_grupos"]]
    motor_armado = {
        "clave": "motorArmado", "nombre": "Motor armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado",
        "seccion": "Motor", "acostar": None, "abre": "crux-motor",
        "abreTexto": f"Abrir y armar el motor ({len(del_motor)} piezas)",
        "_apoyos": ["cuadro"], "_tapa": [], "_contiene": [p["clave"] for p in del_motor],
        "info": {
            "definicion": "Motor de 110 cc, 4 tiempos, un cilindro, enfriado por aire. Diámetro por "
                          "carrera: 50.0 × 56.2 mm. Compresión: 9.9 a 1.",
            "uso": "Quema gasolina para producir la fuerza que mueve la moto: unos 7.5 caballos a "
                   "7500 vueltas por minuto. Incluye la caja de 4 velocidades.",
            "conexion": "Se atornilla al centro del cuadro. Puedes abrirlo y armarlo por separado.",
            "original": f"Conjunto de {len(del_motor)} piezas.",
        },
    }
    return _moto.modelo(
        f"{NOMBRE} completa", lambda p: "motor" not in p["_grupos"], escala=0.075,
        origen=(-5, 0, 0),
        vistas={"modelo": {"pos": [9, 8, 17], "centro": [0, 4, 0]},
                "piezas": {"pos": [0, 27, 31], "centro": [0, 0, 2]}},
        reparto={"ancho": 32, "adelante": 3.6, "atras": -3.6, "repartir": True}, sacar=2,
        banco=_banco("bancoMoto", "moto", ocultar="caballeteCentral"), conjunto=motor_armado)


def _banco(dibujo, marco, ocultar=None):
    return {"dibujo": dibujo, "args": [], "marco": marco, "pos": [0, 0, 0], "giro": [0, 0, 0],
            "ocultar": ocultar}


PARTES = [
    {"id": "crux", "nombre": "Armar toda la motocicleta", "generar": generar_completa},
    {"id": "crux-motor", "nombre": "Armar el motor", "generar": generar_motor},
    {"id": "crux-electrico", "nombre": "Armar el sistema eléctrico", "generar": generar_electrico},
    {"id": "crux-frontal", "nombre": "Armar la parte frontal", "generar": generar_frontal},
    {"id": "crux-trasera", "nombre": "Armar la parte trasera", "generar": generar_trasera},
    {"id": "crux-chasis", "nombre": "Armar el chasis", "generar": generar_chasis},
]
