"""Colores de fabrica del Jeep Wrangler Rubicon 2026.

Nombres y codigos de la guia de pedidos de cuatro puertas. Los tonos en pantalla son aproximados.
El techo rigido y las aletas son negros en todos. Interior negro con costura roja.
"""
from .._moto import variante

INTERIOR = {"jpInterior": {"color": "#2b2c2e"}, "jpTela": {"color": "#232427"}, "jpCostura": {"color": "#b3202a"}, "jlBanda": {"color": "#2a2b2d"}, "jlTecho": {"color": "#191a1c"}}


def _color(id, nombre, codigo, pintura, metal, calca="#1a1b1d", filo="#c3141b"):
    return variante(id, nombre, f"Código {codigo} · techo negro", [pintura, "#191a1c"],
                    {"jpPintura": {"color": pintura, "metalness": metal, "roughness": 0.36 if metal else 0.3},
                     "jpImprimado": {"color": pintura, "metalness": metal * 0.6, "roughness": 0.5}, **INTERIOR},
                    {"jlCalca": calca, "jlFilo": filo})


COLORES = [
    _color("rojo", "Rojo Firecracker", "PRC", "#a80f16", 0.05, filo="#d9dcde"),
    _color("mojito", "Verde Mojito!", "PGE", "#4fb02a", 0.05),
    _color("azul", "Azul Hydro", "PBJ", "#1454a8", 0.4),
    _color("goldilocks", "Goldilocks", "PYC", "#e3a21a", 0.05),
    _color("reign", "Morado Reign", "PHT", "#46226f", 0.35),
    _color("verde41", "Verde '41", "PJ5", "#4b5138", 0.05),
    _color("anvil", "Gris Anvil", "PDS", "#74807f", 0.05),
    _color("granito", "Granite Crystal", "PAU", "#43474b", 0.5),
    _color("blanco", "Blanco Brillante", "PW7", "#eceeed", 0),
    _color("negro", "Negro", "PX8", "#0c0d0f", 0.1, calca="#54585b"),
]
