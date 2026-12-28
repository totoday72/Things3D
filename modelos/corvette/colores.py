"""Colores de fabrica del Corvette 1998.

Nombres, codigos y cantidades: Corvette Action Center y CorvSport. Van los once que llevo el cupe; el
morado del Pace Car solo se vendio en el convertible. Los tonos en pantalla son aproximados.
"""
from .._moto import variante

NEGRO = ("negro", "#26282b", "#222428", "#232528")
GRIS = ("gris claro", "#77797b", "#8f9192", "#6c6e70")
CAFE = ("roble claro", "#8f7f68", "#a8967c", "#83745f")
ROJO = ("rojo", "#5c1418", "#7a171d", "#541216")


def color(id, nombre, codigo, detalle, tono, cuantos, metal=0.5, interior=NEGRO):
    nom, plastico, piel, alfombra = interior
    return variante(id, nombre, f"{detalle}, código {codigo}. {cuantos} cupés. Interior {nom}.", [tono, piel],
                    {"cvPintura": {"color": tono, "metalness": metal}, "cvInterior": {"color": plastico},
                     "cvPiel": {"color": piel}, "cvAlfombra": {"color": alfombra}})


COLORES = [
    color("azul-nassau", "Azul Nassau (Nassau Blue)", 23, "Azul metálico, como el de las fotos", "#0f56b8", 777),
    color("rojo-antorcha", "Rojo antorcha (Torch Red)", 70, "Rojo sólido, el más vendido", "#c8101a", "5,535", 0),
    color("negro", "Negro (Black)", 41, "Negro sólido", "#0a0b0d", "4,080", 0, ROJO),
    color("plata-sebring", "Plata Sebring (Sebring Silver)", 13, "Plateado metálico", "#aeb3b7", "3,223"),
    color("peltre", "Peltre claro (Light Pewter)", 11, "Gris cálido metálico", "#a39d92", "2,103", interior=GRIS),
    color("blanco", "Blanco ártico (Arctic White)", 10, "Blanco sólido", "#f1f2f0", "2,074", 0, CAFE),
    color("rojo-carmin", "Rojo carmín claro (Light Carmine Red)", 53, "Rojo oscuro metálico", "#8a1424", "1,037", interior=CAFE),
    color("morado", "Morado perlado (Medium Purple Pearl)", 95, "Morado perlado", "#46306e", 229),
    color("verde", "Verde calle (Fairway Green)", 87, "Verde oscuro metálico", "#12402f", 153, interior=CAFE),
    color("azul-marino", "Azul marino (Navy Blue)", 28, "Azul muy oscuro metálico", "#17223f", 12, interior=GRIS),
    color("oro-azteca", "Oro azteca (Aztec Gold)", 58, "Dorado metálico", "#a98242", 12),
]
