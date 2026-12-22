"""Bombilla LED A60 de 9 W con casquillo E27: completa, por partes y un LED por dentro."""
from .._moto import banco
from . import led
from ._bombilla import BOMBILLA, ORIGINAL

# El orden de importacion es el orden de armado.
from . import casquillo, controlador, cuerpo, placa  # noqa: E402,F401  isort: skip

NOMBRE = "Bombilla LED"
PLACA_LEDS = ("baseAluminio", "mascara", *(f"led{i + 1}" for i in range(18)))
ELECTRONICA = ("tarjeta", "condEntrada", "varistor", "pelicula", "filtro", "condSalida", "carrete", "devanado",
               "nucleo1", "nucleo2", "fusible")


def _modelo(titulo, elegidas, **opciones):
    m = BOMBILLA.modelo(titulo, elegidas, **opciones)
    m["original"] = ORIGINAL
    return m


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def generar_completa():
    return _modelo(
        f"{NOMBRE} completa", lambda p: True, escala=0.68, origen=(0, -2.05, 0),
        vistas={"modelo": {"pos": [6.5, 7.5, 16.5], "centro": [0, 3.7, 0]},
                "piezas": {"pos": [-1, 18, 21], "centro": [-1, 0, 2.6]}},
        reparto={"ancho": 17, "adelante": 3.4, "atras": -3.4, "repartir": True}, sacar=3,
        banco=banco("focoPortalamparas", "moto"))


def generar_cuerpo():
    m = _modelo(
        f"{NOMBRE}: casquillo y cuerpo", _de("cuerpo"), escala=0.68, origen=(0, -2.05, 0),
        vistas={"modelo": {"pos": [6.5, 7.5, 16.5], "centro": [0, 3.7, 0]},
                "piezas": {"pos": [-1, 16, 20], "centro": [-1, 0, 1.6]}},
        reparto={"ancho": 17, "adelante": 3.4, "atras": -3.4, "repartir": True}, sacar=3,
        fondo=(*ELECTRONICA, *PLACA_LEDS), banco=banco("focoPortalamparas", "moto"))
    m["enciende"] = False       # le faltan el controlador y los LEDs
    return m


def generar_controlador():
    return _modelo(
        f"{NOMBRE}: controlador", _de("controlador"), escala=1.6, origen=(0, 0, 0),
        vistas={"modelo": {"pos": [6, 7.5, 16.5], "centro": [0, 4.6, 0]},
                "piezas": {"pos": [-1, 16, 19], "centro": [-1, 0.4, 2.4]}},
        reparto={"ancho": 15, "adelante": 3, "atras": -3, "repartir": True}, sacar=2.5,
        fondo=("casquillo", "carcasa"), banco=banco("focoPrensa", "moto"))


def generar_placa():
    m = _modelo(
        f"{NOMBRE}: placa de LEDs", _de("placa"), escala=1.8, origen=(0, 2.5, 0),
        vistas={"modelo": {"pos": [4.5, 15, 13], "centro": [0, 5.2, 0]},
                "piezas": {"pos": [-1, 28, 29], "centro": [-1, 0, 4.6]}},
        reparto={"ancho": 21, "adelante": 5, "atras": -5, "repartir": True}, sacar=2.5,
        fondo=("carcasa",), banco=banco("focoAro", "moto"))
    m["enciende"] = False       # la placa sola no tiene quien la alimente
    return m


PARTES = [
    {"id": "bombilla", "nombre": "Armar toda la bombilla", "generar": generar_completa},
    {"id": "bombilla-cuerpo", "nombre": "Armar el casquillo y el cuerpo", "generar": generar_cuerpo},
    {"id": "bombilla-controlador", "nombre": "Armar el controlador", "generar": generar_controlador},
    {"id": "bombilla-placa", "nombre": "Armar la placa de LEDs", "generar": generar_placa},
    {"id": "bombilla-led", "nombre": "Armar un LED por dentro (ampliado)", "generar": led.generar},
]
