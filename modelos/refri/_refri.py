"""Componentes de un refrigerador de dos puertas verticales con dispensador de hielo y agua.

Los nombres siguen la lista de repuestos W11737096 (Rev. A, mayo de 2024) del Whirlpool
WRS325SDH. Esa lista no da cantidades: repisas, anaqueles y cajones siguen la ficha del
fabricante y las demas cantidades son una estimacion.
Ejes: x = ancho, y = alto, z = fondo (el usuario esta en +z). y = 0 es el piso.
Las piezas de una puerta se ubican con la puerta cerrada. Medidas: web/js/piezas/refri/medidas.js.
"""
from .._moto import Catalogo

REFRI = Catalogo(grupos={"gabinete", "frio", "compresor", "hielo", "agua", "puertas", "electrico"},
                 lugar="el refrigerador")
FRENTE, ATRAS = (0.08, 0.22, 1), (-0.35, 0.3, -1)    # desde donde se ve mejor cada pieza
AFUERA, ADENTRO = (0.35, 0.2, 1), (0.25, 0.25, -1)  # lo mismo en las puertas, segun su cara
# Las puertas giran sobre sus bisagras: posicion del eje y grados al abrir.
PUERTAS = {"cong": {"x": -44, "z": 39, "giro": -122}, "refri": {"x": 44, "z": 39, "giro": 122}}


def pieza(*datos, mira=FRENTE, **opciones):
    REFRI.pieza(*datos, mira=mira, **opciones)


def varias(clave, nombre, *resto, pos, args=None, giro=None, mira=FRENTE, **opciones):
    """Piezas iguales, una por cada posicion de la lista. args y giro pueden cambiar en cada una."""
    listas = {k: v for k, v in (("args", args), ("giro", giro)) if v}
    for i, p in enumerate(pos):
        REFRI.pieza(f"{clave}{i + 1}", f"{nombre} {i + 1}", *resto, tipo=clave, cantidad=len(pos), pos=p,
                    mira=mira, **{k: v[i] for k, v in listas.items()}, **opciones)


def cable(*datos, mira=FRENTE, **opciones):
    REFRI.cable(*datos, mira=mira, **opciones)


def modelo(*datos, **opciones):
    return REFRI.modelo(*datos, original="En el refrigerador original", **opciones)
