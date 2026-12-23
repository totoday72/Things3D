"""Colores de la Rubicon: el de las fotos y los de fabrica de la Unlimited Rubicon 2016, segun Edmunds.

El gris de las fotos se parece al Granite Crystal; su tono se tomo de las imagenes. El techo, las
aletas, las defensas y la parrilla son negros en todos.
"""
from ..jeep.colores import COLORES as DE_FABRICA, NEGRO
from .._moto import variante

GRIS = "#625f69"
COLORES = [
    variante("fotos", "Gris de las fotos", "Tono tomado de las fotos, parecido al Granite Crystal · interior negro", [GRIS, "#26272a"],
             {"jpPintura": {"color": GRIS, "metalness": 0.5, "roughness": 0.34}, "jpImprimado": {"color": "#504e56", "metalness": 0.3, "roughness": 0.5}, **NEGRO}),
    *[c for c in DE_FABRICA],
]
