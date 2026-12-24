"""Colores de fabrica del Kia Rio 2017.

Los nombres y codigos salen de las listas de pintura del Rio 2017 (PaintColourChart y Vernici Spray). Kia
publica ocho colores exteriores para esta generacion, sin nombrarlos en su comunicado; la oferta real cambia
segun el pais. Los tonos en pantalla son aproximados; el blanco sigue la foto.
"""
from ..rio.colores import INTERIOR
from .._moto import variante


def color(id, nombre, codigo, detalle, tono, metal=0.55):
    return variante(id, nombre, f"{detalle}, código {codigo}. Interior negro.", [tono, "#202225"],
                    {"kyPintura": {"color": tono, "metalness": metal}, **INTERIOR})


COLORES = [
    color("blanco", "Blanco claro (Clear White)", "UD", "Blanco sólido, el de la foto", "#eceeed", 0),
    color("plata", "Plata sedoso (Silky Silver)", "4SS", "Plateado metálico", "#bfc3c6"),
    color("grafito", "Grafito platino (Platinum Graphite)", "ABT", "Gris oscuro metálico", "#55595e"),
    color("negro", "Negro aurora (Aurora Black)", "ABP", "Negro perlado", "#0b0c0f", 0.2),
    color("rojo", "Rojo señal (Signal Red)", "BEG", "Rojo perlado", "#a3101b", 0.3),
    color("azul-humo", "Azul humo (Smoke Blue)", "EU3", "Azul grisáceo metálico", "#3f566e"),
    color("cafe", "Café siena (Deep Sienna Brown)", "SEN", "Café oscuro metálico", "#4b3428"),
    color("verde", "Verde urbano (Urban Green)", "URG", "Verde oscuro metálico", "#3a4a3f"),
]
