"""Componentes de la Honda CRF1100L Africa Twin Adventure Sports 2025, con caja DCT.

Los nombres y las cantidades siguen las laminas de partes de Honda para la CRF1100 (FortNine,
2021) y las de la version DCT (RevZilla, 2024). Lo que cambia en la Adventure Sports de 2024 y
2025 sale de la ficha tecnica de Honda y de sus fotos.
Marcos: moto, atMotor (cigueñal), atCil (cilindros), atAdm y atEsc (valvulas), atDir (direccion).
Los puntos de cada marco estan en web/js/piezas/africa/medidas.js.
"""
from math import cos, radians, sin

from .._moto import Catalogo

AFRICA = Catalogo()
pieza, serie, cable, modelo = AFRICA.pieza, AFRICA.serie, AFRICA.cable, AFRICA.modelo

LADOS = ((1, "derecho", "derecha"), (-1, "izquierdo", "izquierda"))
CIG = (11.4, 44)
HULE = "Pieza de hule."
BUJE = "Tubo corto de acero."
ORING = "Aro de hule de sección redonda."
RETEN = "Aro de hule con un labio que abraza el eje."
ARANDELA = "Anillo plano de acero."
BOLAS = "Rodamiento de bolas: dos aros de acero con bolas pulidas entre ellos."
AGUJAS = "Rodamiento de rodillos muy finos."
CLIP = "Sujetador de plástico."


def girar(x, y, grados):
    c, s = cos(radians(grados)), sin(radians(grados))
    return x * c - y * s, x * s + y * c


def en_direccion(x, y, z=0):
    """Pasa un punto del marco de la direccion, inclinado 27.5 grados, a la moto."""
    a, b = girar(x, y, 27.5)
    return (round(86.1 + a, 2), round(b, 2), z)


def en_motor(x, y, z=0):
    return (round(CIG[0] + x, 2), round(CIG[1] + y, 2), z)


def en_cilindro(x, y, z=0):
    """Pasa un punto del marco de los cilindros, inclinado 10 grados hacia adelante, a la moto."""
    return en_motor(*girar(x, y, -10), z)


def foto(x, y, z=0):
    """Punto medido sobre la vista lateral, en centimetros de la moto (igual que f() en medidas.js)."""
    return (round(3.23 + 0.941 * x, 2), round(0.941 * y, 2), z)
