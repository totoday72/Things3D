"""Buses escolares Blue Bird: Conventional (con cofre) y All American de motor trasero (sin cofre)."""
from functools import partial

from .._moto import banco
from . import carroceria, chasis, electrico, interior, motor, transmision
from ._bus import crear
from .colores import COLORES  # noqa: F401

ESCALA = 0.0145
MESA = {"pos": [0, 34, 40], "centro": [0, 0, 0]}
CASCO = ("bastidor", "planchaCabina", "planchaTras", *[f"plancha{i}" for i in range(1, 6)])
MOTORES = {
    "C": ("Motor DT466E armado", "Motor diésel International de seis cilindros en línea, 7.6 litros, con turbo e inyección hidráulica controlada por computadora."),
    "R": ("Motor Cummins ISL armado", "Motor diésel Cummins de seis cilindros en línea, 8.9 litros, con turbo, 24 válvulas e inyección de riel común."),
}


def _completo(b):
    """El bus con todas sus piezas. El orden de los modulos es el orden de armado."""
    d = crear(b)
    for modulo in (motor, transmision, chasis, carroceria, interior, electrico):
        modulo.agregar(d)
    d.del_motor = [p["clave"] for p in d.catalogo.piezas if "motor" in p["_grupos"]]
    return d


BUSES = {b: _completo(b) for b in "CR"}


def _de(grupo):
    return lambda p: grupo in p["_grupos"]


def _motor(d, apoyos):
    nombre, definicion = MOTORES[d.b]
    return {
        "clave": "motorArmado", "nombre": nombre, "dibujo": "motorArmado", "args": [],
        "marco": None, "pos": [0, 0, 0], "giro": [0, 0, 0], "tipo": "motorArmado", "seccion": "Motor",
        "acostar": None, "abre": f"{d.id}-motor", "abreNombre": "al motor", "mira": (0.6, 1, 0.5),
        "abreTexto": f"Abrir y armar el motor ({len(d.del_motor)} piezas)",
        "_apoyos": apoyos, "_tapa": [], "_contiene": d.del_motor,
        "info": {
            "definicion": definicion,
            "uso": "Quema el diésel y convierte esa energía en el giro que mueve las ruedas traseras.",
            "conexion": ("Va al frente, bajo el cofre" if d.con_cofre else "Va atrás, a lo largo, debajo de la ventana trasera") + ". Puedes abrirlo y armarlo por separado.",
            "original": f"Conjunto de {len(d.del_motor)} piezas.",
        },
    }


def _reparto(ancho, fondo=6):
    return {"ancho": ancho, "adelante": fondo, "atras": -fondo, "repartir": True}


def _vista(pos, centro, mesa=MESA):
    return {"modelo": {"pos": pos, "centro": centro}, "piezas": mesa}


def _centro(d):
    return (d.frente + d.atras) / 2


def _entero(d, titulo, elegidas, **o):
    """El bus completo o una parte que ocupa todo su largo."""
    datos = dict(escala=ESCALA, origen=(_centro(d), 0, 0), vistas=_vista([13.5, 6, 13.5], [0, 1.9, 0]), reparto=_reparto(64, 7), sacar=3)
    return d.modelo(titulo, elegidas, **{**datos, **o})


def generar_completo(b):
    d = BUSES[b]
    return _entero(d, d.nombre, lambda p: "motor" not in p["_grupos"], conjunto=_motor(d, ["bastidor"]), base="bastidor",
                   vistas=_vista([13.5, 6, 13.5], [0, 1.9, 0], {"pos": [0, 40, 46], "centro": [0, 0, 0]}), reparto=_reparto(76, 7),
                   banco=banco("bbCaballetes", "moto", "rinTrasIntIzq") | {"args": [b]}, puertas=d.abre, puertasCerradas=True)


def generar_motor(b):
    d = BUSES[b]
    return d.modelo(
        f"{d.nombre}: motor {d.motor.nombre}", _de("motor"), escala=0.09, origen=(d.motor.x, d.motor.y - 46, 0),
        vistas=_vista([10, 9, 12], [0, 5, 0]), reparto=_reparto(46), sacar=3, banco=banco("bbBancoMotor", d.motor.marco) | {"args": [b]})


def generar_transmision(b):
    d = BUSES[b]
    return d.modelo(
        f"{d.nombre}: caja automática, cardán y eje trasero", _de("transmision"), escala=0.022 if b == "C" else 0.045,
        origen=(0, 0, 0) if b == "C" else (-440, 0, 0), vistas=_vista([9, 9, 14], [0, 1.6, 0]), reparto=_reparto(44), sacar=3,
        fondo=("bastidor",), conjunto=_motor(d, []))


def generar_chasis(b):
    d = BUSES[b]
    return _entero(d, f"{d.nombre}: suspensión, dirección, frenos y ruedas", _de("chasis"), conjunto=_motor(d, ["bastidor"]),
                   vistas=_vista([13, 9, 13], [0, 1, 0]), base="bastidor", banco=banco("bbCaballetes", "moto", "rinTrasIntIzq") | {"args": [b]})


def generar_carroceria(b):
    d = BUSES[b]
    return _entero(d, f"{d.nombre}: carrocería", _de("carroceria"), base="bastidor",
                   banco=banco("bbCaballetes", "moto") | {"args": [b]}, puertas=d.abre, puertasCerradas=True)


def generar_interior(b):
    d = BUSES[b]
    return _entero(d, f"{d.nombre}: interior", _de("interior"), origen=(_centro(d), 60, 0), base="bastidor",
                   vistas=_vista([6, 13, 13], [0, 1.4, 0]), puertas=d.abre, puertasCerradas=True)


def generar_electrico(b):
    d = BUSES[b]
    return _entero(d, f"{d.nombre}: sistema eléctrico y luces", _de("electrico"), vistas=_vista([13, 9, 13], [0, 1.9, 0]),
                   fondo=CASCO, puertas=d.abre, puertasCerradas=True)


def _partes(b):
    d = BUSES[b]
    lista = [
        ("", f"Armar todo el {d.nombre}", generar_completo),
        ("-motor", f"Armar el motor {d.motor.nombre}", generar_motor),
        ("-transmision", "Armar la caja automática, el cardán y el eje trasero", generar_transmision),
        ("-chasis", "Armar suspensión, dirección, frenos y ruedas", generar_chasis),
        ("-carroceria", "Armar la carrocería", generar_carroceria),
        ("-interior", "Armar el interior", generar_interior),
        ("-electrico", "Armar el sistema eléctrico y las luces", generar_electrico),
    ]
    return [{"id": d.id + fin, "nombre": nombre, "generar": partial(generar, b)} for fin, nombre, generar in lista]


CON_COFRE, SIN_COFRE = _partes("C"), _partes("R")
