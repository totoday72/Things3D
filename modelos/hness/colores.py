"""Colores de la Honda H'ness CB350.

Las ocho combinaciones de 2025 (color y version) y sus detalles salen de BikeDekho, Rushlane y
91Wheels. La primera, de tanque rojo con guardabarros gris y asiento negro, es la de la foto que
sirvio de modelo: coincide con la DLX en Precious Red Metallic, anterior a la lista de 2025.
"""
from .._moto import variante

ROJO = {"color": "#7d0a17"}
GRIS = {"color": "#5d6165", "metalness": 0.25, "roughness": 0.3}
NEGRO = {"color": "#0a0b0d", "metalness": 0.25, "roughness": 0.22}
AZUL = {"color": "#123a7c"}
NEGRO_GUARDA = {"color": "#141517", "metalness": 0.2, "roughness": 0.35, "clearcoat": 0.6}
BRILLO = {"clearcoat": 1, "clearcoatRoughness": 0.05}
CROMO = {"color": "#eceef0", "metalness": 1, "roughness": 0.1}
CAFE = {"color": "#5a3219", "roughness": 0.66}


def _dlx(pintura):
    return {"hPintura": pintura, "hGuardaDel": NEGRO_GUARDA}


def _pro(pintura):
    guarda = {"metalness": 0.45, "roughness": 0.3, **pintura, **BRILLO}
    return {"hPintura": pintura, "hGuardaDel": guarda, "hGuardaTras": guarda, "hAsiento": CAFE}


def _cromo(pintura):
    return {"hPintura": pintura, "hGuardaDel": CROMO, "hGuardaTras": CROMO, "hAsiento": CAFE}


COLORES = [
    variante("rojo-foto", "Rojo DLX", "Precious Red Metallic, el de la foto de referencia: guardabarros gris oscuro y asiento negro.",
             ["#86091a", "#45484c"]),
    variante("dlx-gris", "Gris DLX", "Pearl Deep Ground Gray: guardabarros y asiento negros.",
             ["#5d6165", "#141517"], _dlx(GRIS)),
    variante("dlx-negro", "Negro DLX", "Pearl Igneous Black: guardabarros y asiento negros.",
             ["#0a0b0d", "#141517"], _dlx(NEGRO)),
    variante("pro-rojo", "Rojo DLX Pro", "Rebel Red Metallic: guardabarros rojos y asiento café.",
             ["#7d0a17", "#6b3f22"], _pro(ROJO)),
    variante("pro-gris", "Gris DLX Pro", "Pearl Deep Ground Gray: guardabarros grises y asiento café.",
             ["#5d6165", "#6b3f22"], _pro(GRIS)),
    variante("pro-negro", "Negro DLX Pro", "Pearl Igneous Black: guardabarros negros brillantes y asiento café.",
             ["#0a0b0d", "#6b3f22"], _pro(NEGRO)),
    variante("cromo-azul", "Azul DLX Pro Chrome", "Athletic Blue Metallic: franjas azules, guardabarros cromados y asiento café.",
             ["#123a7c", "#6db3e6"], _cromo(AZUL), {"franjas": ["#6db3e6", "#2f6fc0"]}),
    variante("cromo-gris", "Gris DLX Pro Chrome", "Pearl Deep Ground Gray: franjas blanca, amarilla y naranja, guardabarros cromados y asiento café.",
             ["#5d6165", "#e8792b"], _cromo(GRIS), {"franjas": ["#f1f2f0", "#f0b32d", "#e0661f"]}),
    variante("cromo-negro", "Negro DLX Pro Chrome", "Pearl Igneous Black: franjas rojas, guardabarros cromados y asiento café.",
             ["#0a0b0d", "#d8232a"], _cromo(NEGRO), {"franjas": ["#e23a33", "#8c1118"]}),
]
