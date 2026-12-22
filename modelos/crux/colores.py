"""Colores de la Yamaha Crux Rev YD110D-4.

Azul, rojo y negro son los que anuncian los distribuidores de Yamaha en Honduras y Republica
Dominicana. El azul y el negro siguen fotos; del rojo solo se confirmo el nombre de fabrica
(Deep Red Metallic K), asi que lleva las calcomanias del azul.
"""
from .._moto import variante

ROJO = {"color": "#8f0f1a"}
NEGRO = "#17181a"

COLORES = [
    variante("azul", "Azul", "Tanque y guardabarros azul metálico, horquilla plateada.", ["#0a76ad", "#c9d23c"]),
    variante("rojo", "Rojo", "Rojo profundo metálico (Deep Red Metallic K), horquilla plateada.", ["#a01420", "#dfe3e6"],
             {"cTanque": ROJO, "cGuarda": ROJO},
             {"franja": "#e8b32a", "sombra": "#3a060b", "clara": "#f0e9e6"}),
    variante("negro", "Negro", "Tanque negro satinado con filos amarillos; guardabarros brillante y horquilla negra.",
             ["#2a2b2e", "#f2b21a"],
             {"cTanque": {"color": "#2b2c30", "metalness": 0.4, "roughness": 0.5, "clearcoat": 0.2, "clearcoatRoughness": 0.5},
              "cGuarda": {"color": "#0b0c0e", "metalness": 0.2, "roughness": 0.25},
              "cBotella": {"color": NEGRO, "metalness": 0.3, "roughness": 0.4},
              "cCuna": {"color": "#1d1f22", "metalness": 0.1, "roughness": 0.6}},
             {"filos": True, "franja": "#f2b21a"}),
]
