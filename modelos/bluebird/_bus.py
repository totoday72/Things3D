"""Datos comunes de los dos buses escolares Blue Bird.

C: Conventional, con cofre, sobre chasis International 3800 y motor DT466E.
R: All American de motor trasero, sin cofre, con motor Cummins ISL de 8.9 litros.
Ejes: x = largo (+ adelante), y = alto (0 es el piso), z = ancho (+ lado derecho del conductor).
Las medidas repiten las de web/js/piezas/bluebird/medidas.js.
"""
from types import SimpleNamespace

from .._vehiculo import Vehiculo

GRUPOS = {"motor", "transmision", "chasis", "carroceria", "interior", "electrico"}
W, ALFEIZAR, DINTEL, ALERO, PISO, RUEDA = 121.5, 176, 238, 248, 104, 52.5

DATOS = {
    "C": dict(
        id="bus-conventional", nombre="Blue Bird Conventional", eje=350.5, x0=178, paso=88, n=10, alto=310, falda=54,
        frente=290, atras=-737, puerta=(180, 262), riel=(70, 95), chofer=(196, -62), filas=12, fila0=140, paso_fila=70.5,
        motor=dict(nombre="DT466E", x=316, y=90, dir=1, r=5.83, mu=5.945, bi=21.4, hp=6.6, paso=14.4, valv=2, tren=1, hp_motor=210),
        caja=dict(nombre="Allison 2000", largo=71, k=0.88, marchas=5),
        abre={
            "cofre": {"x": 408, "y": 76, "giro": -58, "eje": "z"},
            "hojaDel": {"x": 261, "z": 119, "giro": 82}, "hojaTras": {"x": 181, "z": 119, "giro": -82},
            "emergencia": {"x": -736, "z": 47, "giro": 105},
            }),
    "R": dict(
        id="bus-all-american", nombre="Blue Bird All American", eje=346.5, x0=435, paso=83, n=12, alto=318, falda=50,
        frente=575, atras=-652, puerta=(437, 530), riel=(70, 95), chofer=(462, -62), filas=14, fila0=394, paso_fila=67.5,
        motor=dict(nombre="Cummins ISL 8.9", x=-568, y=80, dir=-1, r=5.7, mu=7.225, bi=21.6, hp=6.4, paso=13.6, valv=4, tren=-1, hp_motor=300),
        caja=dict(nombre="Allison 3000", largo=71.5, k=1, marchas=6),
        abre={
            "hojaDel": {"x": 529, "z": 119, "giro": 82}, "hojaTras": {"x": 438, "z": 119, "giro": -82},
            "lateral": {"x": -397, "z": 121, "giro": 100},
            "porton": {"x": -651, "y": 178, "giro": -75, "eje": "z"}, "ventana": {"x": -648, "y": 240, "giro": -50, "eje": "z"},
            "alto1": {"x": 386, "z": -123, "giro": -88}, "cruce": {"x": 586, "z": 104, "giro": -88}}),
}


def crear(b):
    """Un bus vacio: sus datos y las funciones que le agregan piezas."""
    v = Vehiculo(GRUPOS, "bbForma")
    d = SimpleNamespace(**DATOS[b])
    d.motor, d.caja = SimpleNamespace(**d.motor), SimpleNamespace(**d.caja)
    d.b, d.con_cofre = b, b == "C"
    m = d.motor
    m.deck, m.medio, m.marco = m.mu + m.bi + m.hp, m.paso * 3 + 4, f"bbMotor{b}"
    d.pieza, d.forma, d.par, d.varias, d.cable, d.modelo = v.pieza, v.forma, v.par, v.varias, v.cable, v.modelo
    d.catalogo = v.catalogo
    d.secciones = [d.x0 - i * d.paso for i in range(d.n + 1)]         # bordes de cada seccion de la carroceria
    d.fin = d.secciones[-1]
    return d


def anillo(re, ri, z0, z1):
    return [[ri, z0], [re, z0], [re, z1], [ri, z1], [ri, z0]]


# Frente y parte trasera: la misma curva que punta() en medidas.js.
EXTREMOS = {"CT": (-737, 12, -1, 4, 0), "RF": (575, 30, 1, 4.4, 15), "RT": (-652, 14, -1, 4, 9)}


def pared_x(cual, z, y):
    """x de la lamina delantera o trasera en el punto (y, z)."""
    x, fondo, dir_, e, inclina = EXTREMOS[cual]
    ancho = W - 3 * min(1, max(0, (y - ALFEIZAR) / (ALERO - ALFEIZAR))) ** 1.5
    v = (1 - min(1, abs(z) / ancho) ** e) ** (1 / e)
    return round(x - dir_ * fondo * (1 - v) - dir_ * inclina * max(0, min(1.2, (y - 118) / 130)) ** 1.5 * v, 2)
