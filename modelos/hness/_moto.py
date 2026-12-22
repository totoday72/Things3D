"""Componentes de la Honda H'ness CB350 (modelo 2025).

Los nombres y las cantidades siguen el catalogo de repuestos de Honda para la CB350
(13K0ZT01) y, donde ese catalogo no estaba disponible, el de la H'ness GB350 (F-29 a F-50).
Marcos: moto, hMotor (cigueñal), hCil (cilindro), hAdm y hEsc (valvulas), hDir (direccion).
Los puntos de cada marco estan en web/js/piezas/hness/medidas.js.
"""
from math import cos, radians, sin

from .._moto import Catalogo

HNESS = Catalogo()
pieza, serie, cable, modelo = HNESS.pieza, HNESS.serie, HNESS.cable, HNESS.modelo


def en_direccion(x, y, z=0):
    """Pasa un punto del marco de la direccion, inclinado 27.5 grados, a la moto."""
    c, s = cos(radians(27.5)), sin(radians(27.5))
    return (round(84.1 + x * c - y * s, 2), round(x * s + y * c, 2), z)


def en_motor(x, y, z=0):
    return (round(7.2 + x, 2), round(36.5 + y, 2), z)
