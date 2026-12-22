"""Acabados del Whirlpool WRS325SDH: acero inoxidable, blanco, negro y acero negro.

La lista de repuestos W11737096 nombra el blanco, el negro y el acero negro; el acero
inoxidable (WRS325SDHZ) sale en la ficha del fabricante. Los tonos exactos son aproximados.
"""
from .._moto import variante


def _acabado(puerta, metal, rugoso, lamina, manija=None):
    pintura = {"color": puerta, "metalness": metal, "roughness": rugoso}
    return {"rfPuerta": pintura, "rfManija": manija or pintura, "rfLamina": {"color": lamina}}


COLORES = [
    variante("inoxidable", "Acero inoxidable", "Puertas y manijas de acero, gabinete gris.", ["#c3c6c8", "#8f9498"]),
    variante("blanco", "Blanco", "Puertas, manijas y gabinete blancos.", ["#f3f4f3", "#dfe1e0"], _acabado("#f1f2f1", 0, 0.3, "#eceeed")),
    variante("negro", "Negro", "Puertas, manijas y gabinete negros.", ["#1a1b1d", "#2c2e31"], _acabado("#141517", 0.1, 0.25, "#1b1c1e")),
    variante("acero-negro", "Acero negro", "Acero oscuro con gabinete negro.", ["#4b4d51", "#1d1e20"], _acabado("#4a4c50", 0.85, 0.36, "#1f2022")),
]
