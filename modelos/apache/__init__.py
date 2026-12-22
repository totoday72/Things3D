"""TVS Apache RTR 200 4V con carburador: la moto completa y sus cinco partes armables."""
from .._moto import banco
from ._moto import APACHE, modelo
from .colores import COLORES  # noqa: F401

# El orden de importacion es el orden de armado.
from . import chasis, motor, frontal, electrico, trasera  # noqa: E402,F401  isort: skip

NOMBRE = "TVS Apache RTR 200 4V"
SILUETA_MOTOR = ("carterIzq", "carterDer", "cilindro", "culata", "tapaCulata", "tapaClutch", "tapaVolante")
RUEDAS = ("rinDel", "llantaDel", "rinTras", "llantaTras")
HORQUILLA = ("botella1", "botella2", "barra1", "barra2", "espiga")


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def generar_motor():
    return modelo(
        f"{NOMBRE}: motor", _de("motor"), escala=0.18, origen=(-1, 15.5, 0),
        vistas={"modelo": {"pos": [11, 8.5, 14], "centro": [0, 5, 0]},
                "piezas": {"pos": [0, 25, 29], "centro": [0, 0.5, 2.6]}},
        reparto={"ancho": 30, "adelante": 4.4, "atras": -4, "repartir": True}, sacar=3,
        banco=banco("aBancoMotor", "aMotor"))


def generar_electrico():
    return modelo(
        f"{NOMBRE}: sistema eléctrico", _de("electrico"), escala=0.085, origen=(-15, 0, 0),
        vistas={"modelo": {"pos": [-7, 10, -18], "centro": [0, 5.4, 0]},
                "piezas": {"pos": [0, 23, 27], "centro": [0, 1, 1.4]}},
        reparto={"ancho": 28, "adelante": 4.4, "atras": -4.4, "repartir": True}, sacar=2,
        fondo=("cuadro", "gatoCentral", "tanque", "manubrio1", "manubrio2", "horquillaSup", "brazo", "sillinDel", "sillinTras", *HORQUILLA, *RUEDAS, *SILUETA_MOTOR))


def generar_frontal():
    return modelo(
        f"{NOMBRE}: parte frontal", _de("frontal"), escala=0.105, origen=(48, 0, 0),
        vistas={"modelo": {"pos": [13, 11, 17], "centro": [0, 6.8, 0]},
                "piezas": {"pos": [0, 30, 36], "centro": [0, 1, 1.6]}},
        reparto={"ancho": 32, "adelante": 4.8, "atras": -4.8, "repartir": True}, sacar=2.4,
        fondo=("cuadro", "gatoCentral", *SILUETA_MOTOR))


def generar_trasera():
    return modelo(
        f"{NOMBRE}: parte trasera", _de("trasera"), escala=0.12, origen=(-63, 0, 0),
        vistas={"modelo": {"pos": [-9, 10, 18], "centro": [0, 5, 0]},
                "piezas": {"pos": [0, 25, 29], "centro": [0, 1, 1.6]}},
        reparto={"ancho": 30, "adelante": 5, "atras": -5, "repartir": True}, sacar=2.4,
        fondo=("cuadro", "gatoCentral", "sillinDel", "sillinTras", *SILUETA_MOTOR))


def generar_chasis():
    return modelo(
        f"{NOMBRE}: chasis", _de("chasis"), escala=0.08, origen=(-22, 0, 0),
        vistas={"modelo": {"pos": [9, 8.5, 17], "centro": [0, 4, 0]},
                "piezas": {"pos": [0, 30, 36], "centro": [0, 1, 1.8]}},
        reparto={"ancho": 32, "adelante": 4.4, "atras": -4.4, "repartir": True}, sacar=2,
        fondo=(*RUEDAS, *HORQUILLA, *SILUETA_MOTOR), banco=banco("aBancoMoto", "moto", ocultar="gatoCentral"))


def generar_completa():
    del_motor = [p for p in APACHE.piezas if "motor" in p["_grupos"]]
    motor_armado = {
        "clave": "motorArmado", "nombre": "Motor armado", "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado",
        "seccion": "Motor", "acostar": None, "abre": "apache-motor",
        "abreTexto": f"Abrir y armar el motor ({len(del_motor)} piezas)",
        "_apoyos": ["cuadro"], "_tapa": [], "_contiene": [p["clave"] for p in del_motor],
        "info": {
            "definicion": "Motor de 197.75 cc, 4 tiempos, un cilindro, 4 válvulas, enfriado por aire y aceite, con carburador. "
                          "Diámetro por carrera: 66 × 57.8 mm. Compresión: 9.7 a 1.",
            "uso": "Quema gasolina para producir la fuerza que mueve la moto: unos 20 caballos a "
                   "8500 vueltas por minuto y 18.1 Nm a 7000. Incluye la caja de 5 velocidades.",
            "conexion": "Se atornilla al centro del chasis. Puedes abrirlo y armarlo por separado.",
            "original": f"Conjunto de {len(del_motor)} piezas.",
        },
    }
    return modelo(
        f"{NOMBRE} completa", lambda p: "motor" not in p["_grupos"], escala=0.07, origen=(-2, 0, 0),
        vistas={"modelo": {"pos": [10, 8.4, 17], "centro": [0, 4.2, 0]},
                "piezas": {"pos": [0, 36, 42], "centro": [0, 0, 2]}},
        reparto={"ancho": 44, "adelante": 4, "atras": -4, "repartir": True}, sacar=2,
        banco=banco("aBancoMoto", "moto", ocultar="gatoCentral"), conjunto=motor_armado)


PARTES = [
    {"id": "apache", "nombre": "Armar toda la motocicleta", "generar": generar_completa},
    {"id": "apache-motor", "nombre": "Armar el motor", "generar": generar_motor},
    {"id": "apache-electrico", "nombre": "Armar el sistema eléctrico", "generar": generar_electrico},
    {"id": "apache-frontal", "nombre": "Armar la parte frontal", "generar": generar_frontal},
    {"id": "apache-trasera", "nombre": "Armar la parte trasera", "generar": generar_trasera},
    {"id": "apache-chasis", "nombre": "Armar el chasis", "generar": generar_chasis},
]
