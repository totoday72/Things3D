"""Componentes del Chevrolet Corvette 1998 (C5) cupe, motor LS1 y caja manual T56 de 6 velocidades.

Las medidas generales, los colores y los datos del motor son los publicados (ver Fuentes del Corvette
en el README). El despiece y parte de las cantidades son una estimacion.
Ejes: x = largo (+ adelante), y = alto (0 es el piso), z = ancho (+ lado derecho del conductor).
Medidas y superficies: web/js/piezas/corvette/medidas.js.
"""
from .._vehiculo import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS, Vehiculo  # noqa: F401

_VEHICULO = Vehiculo({"motor", "transmision", "chasis", "carroceria", "interior", "electrico"}, "cvForma")
CORVETTE = _VEHICULO.catalogo
pieza, forma, par, varias = _VEHICULO.pieza, _VEHICULO.forma, _VEHICULO.par, _VEHICULO.varias
cable, modelo = _VEHICULO.cable, _VEHICULO.modelo

# Lo que se abre: eje de giro y grados. Las puertas giran sobre y; lo demas, sobre z.
PUERTAS = {
    "puertaDer": {"x": 58.8, "z": 72, "giro": 58}, "puertaIzq": {"x": 58.8, "z": -72, "giro": -58},
    "cofre": {"x": 77, "y": 82, "giro": 48, "eje": "z"},
    "luneta": {"x": -61, "y": 114, "giro": -52, "eje": "z"},
    "faroDer": {"x": 156, "y": 60, "giro": 42, "eje": "z"}, "faroIzq": {"x": 156, "y": 60, "giro": 42, "eje": "z"},
}
