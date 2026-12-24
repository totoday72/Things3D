"""Colores de la Honda CRF1100L Africa Twin Adventure Sports, modelos 2024 y 2025.

Nombres: Pearl Glare White (Tricolour) y Matt Iridium Gray Metallic en 2025; Pearl Glare White
(Tricolour) y Matt Ballistic Black Metallic en 2024. La blanca de 2025 sigue una foto. De las demas
son aproximados los tonos y que panel lleva cada uno.
"""
from .._moto import variante

MATE = {"metalness": 0.35, "roughness": 0.5, "clearcoat": 0.15, "clearcoatRoughness": 0.5}
ROJO, AZUL, BLANCO = "#c22431", "#1f4b9c", "#eceeef"
NEGRO_RIN = {"color": "#1b1c1f", "metalness": 0.5, "roughness": 0.45}
GRIS_ASIENTO = {"color": "#3a3c40"}


def _cuerpo(color, guarda=None, puno=None, marco=None, **otras):
    p = {"color": color, **MATE}
    return {"atCuerpo": p, "atGuarda": {"color": guarda, **MATE} if guarda else p, "atPuno": {"color": puno, **MATE} if puno else p,
            "atMarco": {"color": marco or "#1b1c1f"}, "atRin": NEGRO_RIN, "atAsiento": GRIS_ASIENTO, **otras}


COLORES = [
    variante("tricolor", "Blanco perla tricolor (2025)", "Pearl Glare White Tricolour: rojo arriba, azul abajo y rines dorados. Es la de la foto.", [BLANCO, ROJO, AZUL]),
    variante("gris-iridio", "Gris iridio mate (2025)", "Matt Iridium Gray Metallic, el otro color de 2025. Tonos y paneles aproximados.", ["#5f6469", "#1b1c1f"],
             _cuerpo("#5f6469", atFranja={"color": "#1f2124"}), {"atRojo": "#24262a", "atAzul": "#8d9297", "atLetra": "#f0f1f2"}),
    variante("tricolor-2024", "Blanco perla tricolor (2024)", "Pearl Glare White Tricolour de 2024, con el azul arriba y el guardabarros delantero azul.", [BLANCO, AZUL, ROJO],
             {"atGuarda": {"color": AZUL}, "atFranja": {"color": AZUL}}, {"atRojo": AZUL, "atAzul": ROJO}),
    variante("negro-balistico", "Negro balístico mate (2024)", "Matt Ballistic Black Metallic. Tonos y paneles aproximados.", ["#1d1f22", ROJO],
             _cuerpo("#1d1f22", atFranja={"color": ROJO}), {"atAzul": "#43474c", "atLetra": "#f0f1f2"}),
]
