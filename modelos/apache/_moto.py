"""Componentes de la TVS Apache RTR 200 4V con carburador.

Los nombres y las cantidades siguen el catalogo de partes de Auteco para la Apache RTR 200 4V
(octubre de 2023, 43 figuras; carburador de la figura 12A). Donde una pieza del catalogo es un
kit o una variante, aqui va la que lleva una sola moto.
Marcos: moto, aMotor (cigueñal), aCil (cilindro), aAdm y aEsc (valvulas), aDir (direccion).
Los puntos de cada marco estan en web/js/piezas/apache/medidas.js.
"""
from math import cos, radians, sin

from .._moto import Catalogo

APACHE = Catalogo()
pieza, serie, cable, modelo = APACHE.pieza, APACHE.serie, APACHE.cable, APACHE.modelo


def _girar(x, y, grados):
    c, s = cos(radians(grados)), sin(radians(grados))
    return x * c - y * s, x * s + y * c


def en_direccion(x, y, z=0):
    """Pasa un punto del marco de la direccion, inclinado 26 grados, a la moto."""
    a, b = _girar(x, y, 26)
    return (round(78.2 + a, 2), round(b, 2), z)


def en_motor(x, y, z=0):
    return (round(4 + x, 2), round(37.5 + y, 2), z)


def en_cilindro(x, y, z=0):
    """Pasa un punto del marco del cilindro, inclinado 14 grados hacia adelante, a la moto."""
    return en_motor(*_girar(x, y, -14), z)
