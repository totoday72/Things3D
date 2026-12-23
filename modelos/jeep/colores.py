"""Colores de fabrica del Jeep Wrangler 2016.

Los nombres y codigos salen de la lista de colores 2016 de Quadratec, contrastada con PaintScratch.
La disponibilidad de cada uno para la version Sahara no se pudo confirmar, y los tonos en pantalla
son aproximados. El interior puede ser negro o, en algunos, cuero verde oliva con costura clara.
"""
from .._moto import variante

NEGRO = {"jpInterior": {"color": "#2b2c2e"}, "jpTela": {"color": "#26272a"}, "jpCostura": {"color": "#a8abad"}}
OLIVA = {"jpInterior": {"color": "#2b2c2e"}, "jpTela": {"color": "#4c4f3a"}, "jpCostura": {"color": "#c2a878"}}


def _color(id, nombre, codigo, pintura, metal, interior, calca="#c9ccce"):
    texto = "interior negro" if interior is NEGRO else "cuero verde oliva"
    p = {"color": pintura, "metalness": metal, "roughness": 0.36 if metal else 0.3}
    return variante(id, nombre, f"Código {codigo} · {texto}", [pintura, "#4c4f3a" if interior is OLIVA else "#26272a"],
                    {"jpPintura": p, "jpImprimado": {"color": pintura, "metalness": metal * 0.6, "roughness": 0.5}, "jpCalca": {"color": calca}, **interior})


COLORES = [
    _color("rojo", "Rojo Firecracker", "PRC", "#a80f16", 0.05, NEGRO),
    _color("tanque", "Verde Tank", "PGK", "#4a4d3c", 0.05, OLIVA),
    _color("arena", "Arena Mojave", "PTA", "#b59b6c", 0.05, OLIVA),
    _color("azul", "Azul Hydro", "PBJ", "#1454a8", 0.4, NEGRO),
    _color("rinoceronte", "Gris Rhino", "PSQ", "#6c7071", 0.05, NEGRO),
    _color("granito", "Granite Crystal", "PAU", "#43474b", 0.5, NEGRO),
    _color("plata", "Plata Billet", "PSC", "#b3b7ba", 0.55, NEGRO),
    _color("blanco", "Blanco Brillante", "PW7", "#eceeed", 0, NEGRO),
    _color("negro", "Negro", "PX8", "#0c0d0f", 0.1, NEGRO),
    _color("verde", "Verde Hypergreen", "PJK", "#5cae1e", 0.05, NEGRO),
]
