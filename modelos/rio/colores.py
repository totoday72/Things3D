"""Colores de fabrica del Kia Rio 2017.

Los nombres y codigos son los que publica PaintScratch para el Rio 2017 y el interior negro es uno
de los que da Cars.com. Los tonos en pantalla son aproximados; el plateado sigue las fotos.
"""
from .._moto import variante

# Las piezas compartidas con otros modelos toman aqui el gris carbon del Rio.
INTERIOR = {"sfInterior": {"color": "#33363a"}, "sfInteriorOscuro": {"color": "#202225"}, "sfTela": {"color": "#303239"}}


def color(id, nombre, codigo, detalle, tono, metal=0.55):
    return variante(id, nombre, f"{detalle}, código {codigo}. Interior negro.", [tono, "#202225"],
                    {"krPintura": {"color": tono, "metalness": metal}, **INTERIOR})


COLORES = [
    color("plata", "Plata brillante (Bright Silver)", "3D", "Plateado metálico, el de las fotos", "#c3c7ca"),
    color("blanco", "Blanco claro (Clear White)", "UD", "Blanco sólido", "#eff0ee", 0),
    color("negro", "Negro aurora (Aurora Black)", "ABP", "Negro perlado", "#0b0c0f", 0.2),
    color("grafito", "Grafito platino (Platinum Graphite)", "ABT", "Gris oscuro metálico", "#55595e"),
    color("rojo", "Rojo señal (Signal Red)", "BEG", "Rojo perlado", "#a3101b", 0.3),
    color("azul-profundo", "Azul profundo formal (Formal Deep Blue)", "BLA", "Azul oscuro perlado", "#16223f"),
    color("azul-urbano", "Azul urbano (Urban Blue)", "EU2", "Azul metálico", "#2f5f94"),
    color("castano", "Castaño (Chestnut)", "DBS", "Café perlado metálico", "#4a3227"),
]
