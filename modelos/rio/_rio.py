"""Componentes del Kia Rio sedan 2017 (generacion UB), motor Gamma 1.6 GDI y caja manual de 6 velocidades.

Los nombres siguen el catalogo de repuestos de Kia para el Rio 2017. Las cantidades que se pudieron
leer alli son las del catalogo; las demas son una estimacion.
Ejes: x = largo (+ adelante), y = alto (0 es el piso), z = ancho (+ lado derecho del conductor).
Medidas y superficies: web/js/piezas/rio/medidas.js.
"""
from .._vehiculo import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS, Vehiculo  # noqa: F401

_VEHICULO = Vehiculo({"motor", "transmision", "chasis", "carroceria", "interior", "electrico"}, "krForma")
RIO = _VEHICULO.catalogo
pieza, forma, par, varias = _VEHICULO.pieza, _VEHICULO.forma, _VEHICULO.par, _VEHICULO.varias
cable, modelo = _VEHICULO.cable, _VEHICULO.modelo

# Lo que se abre: eje de giro y grados. Las puertas giran sobre y; el cofre y la cajuela, sobre z.
PUERTAS = {
    "delDer": {"x": 88, "z": 80, "giro": 58}, "delIzq": {"x": 88, "z": -80, "giro": -58},
    "trasDer": {"x": -21, "z": 82, "giro": 58}, "trasIzq": {"x": -21, "z": -82, "giro": -58},
    "cofre": {"x": 111, "y": 99, "giro": 50, "eje": "z"},
    "cajuela": {"x": -152, "y": 106, "giro": -72, "eje": "z"},
}
