"""Componentes del Jeep Wrangler Sahara 2016 (JK, dos puertas), V6 de 3.6 litros, manual y 4x4.

Los nombres, y las cantidades cuando las publican, siguen los catalogos de repuestos Mopar del
Wrangler 2016 (moparpartsgiant.com y jeeppartsdeal.com). Las demas cantidades son una estimacion.
Ejes: x = largo (+ adelante), y = alto (0 es el piso), z = ancho (+ lado derecho del conductor).
Medidas y superficies: web/js/piezas/jeep/medidas.js.
"""
from math import cos, radians, sin

from .._vehiculo import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS, Vehiculo  # noqa: F401

_VEHICULO = Vehiculo({"motor", "transmision", "chasis", "carroceria", "interior", "electrico"}, "jpForma")
JEEP = _VEHICULO.catalogo
pieza, forma, par, varias = _VEHICULO.pieza, _VEHICULO.forma, _VEHICULO.par, _VEHICULO.varias
cable, modelo = _VEHICULO.cable, _VEHICULO.modelo

# Lo que se abre: eje de giro y grados. Las puertas y el porton giran sobre y; el resto, sobre z.
PUERTAS = {
    "delDer": {"x": 53, "z": 79, "giro": 62}, "delIzq": {"x": 53, "z": -79, "giro": -62},
    "porton": {"x": -180, "z": 63, "giro": 88},
    "cofre": {"x": 85, "y": 117, "giro": 42, "eje": "z"},
    "luneta": {"x": -165, "y": 176, "giro": -80, "eje": "z"},
}


def del_motor(x, y, z):
    """Pasa un punto del marco del motor (z al frente, x a la izquierda) al vehiculo."""
    t = radians(4)
    return [round(108 + z * cos(t) - y * sin(t), 2), round(66 + z * sin(t) + y * cos(t), 2), round(-x, 2)]
