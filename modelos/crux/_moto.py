"""Componentes de la Yamaha Crux 110.

Las cantidades y los nombres siguen el catalogo de repuestos de Yamaha para la
YD110D-4 (codigo BY41). Marcos: moto, motor, cil (cilindro), dir (direccion), valAdm y
valEsc (valvulas).
"""
from math import cos, radians, sin

from .._moto import Catalogo

CRUX = Catalogo()
pieza, serie, cable, modelo = CRUX.pieza, CRUX.serie, CRUX.cable, CRUX.modelo


def en_direccion(x, y, z=0):
    """Pasa un punto del marco de la direccion, inclinado 26 grados, a la moto."""
    c, s = cos(radians(26)), sin(radians(26))
    return (round(72.3 + x * c - y * s, 2), round(x * s + y * c, 2), z)


def en_motor(x, y, z=0):
    return (round(5 + x, 2), round(34.5 + y, 2), z)
