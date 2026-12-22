"""Colores de fabrica del Hyundai Santa Fe 2006.

Los ocho nombres son los que publica Cars.com para el modelo 2006; los codigos de pintura salen de
AutomotiveTouchup y PaintScratch. La combinacion de cada color con el tono de la moldura inferior y
con el interior (gris o beige) es aproximada, igual que los tonos en pantalla.
"""
from .._moto import variante

GRIS = {"sfInterior": {"color": "#7f8284"}, "sfInteriorOscuro": {"color": "#3c3e41"}, "sfTela": {"color": "#8a8c8e"}}
BEIGE = {"sfInterior": {"color": "#b3a78f"}, "sfInteriorOscuro": {"color": "#5d5344"}, "sfTela": {"color": "#b9ad96"}}


def color(id, nombre, detalle, tono, moldura, interior, metal=0.5):
    return variante(id, nombre, detalle, [tono, moldura],
                    {"sfPintura": {"color": tono, "metalness": metal}, "sfMoldura": {"color": moldura}, **interior})


COLORES = [
    color("peltre", "Peltre (Pewter)", "Gris plata metálico, código LS. Interior gris.", "#c4c7c9", "#575a5e", GRIS, 0.55),
    color("blanco-nordico", "Blanco nórdico (Nordic White)", "Blanco sólido, código NW. Interior gris.", "#eceeec", "#9da1a4", GRIS, 0),
    color("blanco-ceramica", "Blanco cerámica (Ceramic White)", "Blanco cálido. Interior beige.", "#e6e2d6", "#a39d92", BEIGE, 0.1),
    color("negro", "Obsidiana negra (Black Obsidian)", "Negro, código EB. Interior gris.", "#0c0d0f", "#4b4f54", GRIS, 0.2),
    color("azul", "Azul náutico (Nautical Blue)", "Azul oscuro perlado, código OL. Interior gris.", "#1b2f57", "#6d747c", GRIS),
    color("verde-esmeralda", "Verde esmeralda oscuro (Dark Emerald Green)", "Verde profundo metálico, código NS. Interior beige.", "#12382f", "#77766c", BEIGE),
    color("verde-salvia", "Verde salvia (Sage Green)", "Verde grisáceo metálico. Interior beige.", "#7d8a76", "#5f6259", BEIGE),
    color("moca", "Moca escarchado (Mocha Frost)", "Café claro metálico, código M2. Interior beige.", "#83715f", "#5b5148", BEIGE),
]
