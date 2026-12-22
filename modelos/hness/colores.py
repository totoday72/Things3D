"""Colores de la Honda H'ness CB350.

Las ocho combinaciones de 2025 (color y version) y sus detalles salen de BikeDekho, Rushlane y
91Wheels, con fotos de Rushlane. Las dos primeras, de guardabarros gris oscuro y asiento negro,
siguen fotos de referencia: coinciden con la DLX en Precious Red Metallic y Mat Marshall Green
Metallic, anteriores a la lista de 2025.
"""
from .._moto import variante

ROJO = {"color": "#7d0a17"}
GRIS = {"color": "#868d92", "metalness": 0.25, "roughness": 0.3}
NEGRO = {"color": "#0a0b0d", "metalness": 0.25, "roughness": 0.22}
VERDE = {"color": "#223d29", "metalness": 0.4, "roughness": 0.42, "clearcoat": 0.25, "clearcoatRoughness": 0.5}  # mate
AZUL = {"color": "#0c49ad"}
NEGRO_GUARDA = {"color": "#141517", "metalness": 0.2, "roughness": 0.35, "clearcoat": 0.6}
BRILLO = {"clearcoat": 1, "clearcoatRoughness": 0.05}
CROMO = {"color": "#eceef0", "metalness": 1, "roughness": 0.1}
CAFE = {"color": "#40241f", "roughness": 0.66}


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
    variante("verde", "Verde DLX", "Mat Marshall Green Metallic, verde mate: guardabarros gris oscuro y asiento negro.",
             ["#1f3f2c", "#45484c"], {"hPintura": VERDE}),
    variante("dlx-gris", "Gris DLX", "Pearl Deep Ground Gray: guardabarros y asiento negros.",
             ["#868d92", "#141517"], _dlx(GRIS)),
    variante("dlx-negro", "Negro DLX", "Pearl Igneous Black: guardabarros y asiento negros.",
             ["#0a0b0d", "#141517"], _dlx(NEGRO)),
    variante("pro-rojo", "Rojo DLX Pro", "Rebel Red Metallic: guardabarros rojos y asiento café.",
             ["#7d0a17", "#55332d"], _pro(ROJO)),
    variante("pro-gris", "Gris DLX Pro", "Pearl Deep Ground Gray: guardabarros grises y asiento café.",
             ["#868d92", "#55332d"], _pro(GRIS)),
    variante("pro-negro", "Negro DLX Pro", "Pearl Igneous Black: guardabarros negros brillantes y asiento café.",
             ["#0a0b0d", "#55332d"], _pro(NEGRO)),
    variante("cromo-azul", "Azul DLX Pro Chrome", "Athletic Blue Metallic: franjas azules, guardabarros cromados y asiento café.",
             ["#0c49ad", "#6db3e6"], _cromo(AZUL), {"franjas": [["#e4f3fb", 0], ["#58b4ee", 0.14], ["#0b3488", 0.45]]}),
    variante("cromo-gris", "Gris DLX Pro Chrome", "Pearl Deep Ground Gray: franjas crema, amarilla, naranja y roja, guardabarros cromados y asiento café.",
             ["#868d92", "#e8792b"], _cromo(GRIS), {"franjas": [["#f6f0dc", 0], ["#f5a623", 0.12], ["#f26a1b", 0.32], ["#e3261b", 0.48]]}),
    variante("cromo-negro", "Negro DLX Pro Chrome", "Pearl Igneous Black: franjas rojas, guardabarros cromados y asiento café.",
             ["#0a0b0d", "#d8232a"], _cromo(NEGRO), {"franjas": [["#ef3b3b", 0], ["#a3121c", 0.4]]}),
]
