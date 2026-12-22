"""Colores de la TVS Apache RTR 200 4V con carburador.

Los cinco esquemas de 2018 (BikeDekho, Motoroids, ZigWheels) y los mates de 2016 que no se
repiten despues (BikeWale; raya blanca en los rines, segun Motoroids). La negra mate sigue una
foto. De las demas se confirmaron los colores, no que panel lleva cada uno.
"""
from .._moto import variante

MATE = {"metalness": 0.15, "roughness": 0.5, "clearcoat": 0.2, "clearcoatRoughness": 0.5}
BRILLANTE = {"metalness": 0.15, "roughness": 0.28, "clearcoat": 1, "clearcoatRoughness": 0.08}
ROJO, LIMA, BLANCO = "#d2121b", "#d3e021", "#eceef0"


def _cuerpo(color, acabado, filete=None):
    pintura = {"color": color, **acabado}
    pinturas = {"aCuerpo": pintura, "aCola": pintura}
    if filete:
        pinturas["aFilete"] = {"color": filete}
    return pinturas


COLORES = [
    variante("negro-mate", "Negro mate con rojo", "Esquema de 2018, el de la foto de referencia.", ["#232427", ROJO]),
    variante("negro", "Negro brillante con rojo", "El esquema original, que siguió en 2018.", ["#08090b", ROJO],
             _cuerpo("#08090b", BRILLANTE)),
    variante("gris", "Gris con amarillo", "Esquema de 2018, con amarillo neón.", ["#6a6e73", LIMA],
             _cuerpo("#6a6e73", MATE, LIMA), {"acento": LIMA, "gris": "#34363a"}),
    variante("rojo", "Rojo con negro", "Esquema de 2018.", ["#c0111a", "#17181a"],
             _cuerpo("#b80f18", BRILLANTE), {"acento": "#131416", "sombra": "#c0111a", "gris": "#34363a", "realce": ROJO}),
    variante("blanco", "Blanco con rojo", "Esquema de 2018.", [BLANCO, ROJO],
             _cuerpo("#e6e8ea", {**BRILLANTE, "metalness": 0}), {"gris": "#34363a", "clara": "#2a2c30"}),
    variante("rojo-mate", "Rojo mate (2016)", "Color de lanzamiento, con raya blanca en los rines.", ["#9c1a20", BLANCO],
             _cuerpo("#96161c", MATE, BLANCO), {"acento": "#1b1c1f", "sombra": None, "gris": "#34363a", "realce": "#96161c"}),
    variante("amarillo-mate", "Amarillo mate (2016)", "Color de lanzamiento, con raya blanca en los rines.", ["#e0b010", BLANCO],
             _cuerpo("#dba90c", MATE, BLANCO), {"acento": "#1b1c1f", "sombra": None, "gris": "#34363a", "clara": "#2a2c30", "realce": "#dba90c"}),
    variante("blanco-mate", "Blanco mate (2016)", "Color de lanzamiento, con raya blanca en los rines.", ["#dfe0de", "#1b1c1f"],
             _cuerpo("#d9dad8", {**MATE, "metalness": 0}, BLANCO), {"acento": "#1b1c1f", "sombra": None, "gris": "#5a5d62", "clara": "#2a2c30", "realce": "#d9dad8"}),
    variante("gris-mate", "Gris mate (2016)", "Color de lanzamiento, con raya blanca en los rines.", ["#55585d", BLANCO],
             _cuerpo("#55585d", MATE, BLANCO), {"acento": "#1b1c1f", "sombra": None, "gris": "#34363a", "realce": "#8a8d92"}),
]
