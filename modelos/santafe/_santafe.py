"""Componentes del Hyundai Santa Fe 2006 (primera generacion, SM), V6 de 2.7 litros y 4x4.

Los nombres siguen el catalogo de repuestos de Hyundai para el Santa Fe 2006 de carroceria
anterior. Las cantidades que ese catalogo no indica son una estimacion.
Ejes: x = largo (+ adelante), y = alto (0 es el piso), z = ancho (+ lado derecho del conductor).
Medidas y superficies: web/js/piezas/santafe/medidas.js.
"""
from .._vehiculo import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS, Vehiculo  # noqa: F401

_VEHICULO = Vehiculo({"motor", "transmision", "chasis", "carroceria", "interior", "electrico"}, "sfForma")
SANTAFE = _VEHICULO.catalogo
pieza, forma, par, varias = _VEHICULO.pieza, _VEHICULO.forma, _VEHICULO.par, _VEHICULO.varias
cable, modelo = _VEHICULO.cable, _VEHICULO.modelo

# Lo que se abre: eje de giro y grados. Las puertas giran sobre y; el cofre y el porton, sobre z.
PUERTAS = {
    "delDer": {"x": 84, "z": 82, "giro": 58}, "delIzq": {"x": 84, "z": -82, "giro": -58},
    "trasDer": {"x": -20, "z": 82, "giro": 58}, "trasIzq": {"x": -20, "z": -82, "giro": -58},
    "cofre": {"x": 98, "y": 106, "giro": 48, "eje": "z"},
    "porton": {"x": -178, "y": 153, "giro": -78, "eje": "z"},
}
