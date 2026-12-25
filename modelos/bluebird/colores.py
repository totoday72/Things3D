"""Colores de los buses. El amarillo es el National School Bus Yellow; los tonos en pantalla son aproximados.

El techo blanco y los rieles negros siguen especificaciones estatales de buses escolares de EE. UU.
"""
from .._moto import variante

AMARILLO, NEGRO, BLANCO = "#ffc000", "#141517", "#eceeec"


def _color(id, nombre, detalle, pintura, techo, franja=NEGRO, letras=NEGRO, ave=None):
    return variante(id, nombre, detalle, [pintura, techo],
                    {"bbPintura": {"color": pintura}, "bbTecho": {"color": techo}, "bbFranja": {"color": franja}},
                    {"bbRotulo": letras, "bbAve": ave or franja})


COLORES = [
    _color("amarillo", "Amarillo escolar", "National School Bus Yellow · rieles negros", AMARILLO, AMARILLO),
    _color("techo-blanco", "Amarillo escolar con techo blanco", "Techo blanco, que calienta menos el interior", AMARILLO, BLANCO),
    _color("rieles-amarillos", "Amarillo escolar con rieles amarillos", "Rieles del color de la carrocería", AMARILLO, AMARILLO, AMARILLO, ave=NEGRO),
    _color("blanco", "Blanco de actividades", "Bus de actividades, sin letrero escolar", BLANCO, BLANCO, letras=None),
]
