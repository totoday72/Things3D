"""Componentes del Hyundai Santa Fe 2006 (primera generacion, SM), V6 de 2.7 litros y 4x4.

Los nombres siguen el catalogo de repuestos de Hyundai para el Santa Fe 2006 de carroceria
anterior. Las cantidades que ese catalogo no indica son una estimacion.
Ejes: x = largo (+ adelante), y = alto (0 es el piso), z = ancho (+ lado derecho del conductor).
Las piezas de los costados se dibujan para el lado derecho y se reflejan para el izquierdo.
Medidas y superficies: web/js/piezas/santafe/medidas.js.
"""
from .._moto import Catalogo

SANTAFE = Catalogo(grupos={"motor", "transmision", "chasis", "carroceria", "interior", "electrico"},
                   lugar="el vehículo")
# Vistas para el armado por pasos.
DERECHA, IZQUIERDA = (0.35, 0.35, 1), (0.35, 0.35, -1)
ARRIBA, FRENTE, ATRAS, DEBAJO = (0.3, 1, 0.45), (1, 0.45, 0.5), (-1, 0.45, 0.5), (0.5, 0.12, 1)

# Lo que se abre: eje de giro y grados. Las puertas giran sobre y; el cofre y el porton, sobre z.
PUERTAS = {
    "delDer": {"x": 84, "z": 82, "giro": 58}, "delIzq": {"x": 84, "z": -82, "giro": -58},
    "trasDer": {"x": -20, "z": 82, "giro": 58}, "trasIzq": {"x": -20, "z": -82, "giro": -58},
    "cofre": {"x": 98, "y": 106, "giro": 48, "eje": "z"},
    "porton": {"x": -178, "y": 153, "giro": -78, "eje": "z"},
}
LADOS = (("Der", 1), ("Izq", -1))


def _lado(palabra, s):
    """'La puerta' y 'el faro' concuerdan: derecho/derecha, izquierdo/izquierda."""
    return ("derech" if s > 0 else "izquierd") + palabra


def pieza(clave, nombre, dibujo, seccion, info, apoyos=(), grupos=(), **o):
    SANTAFE.pieza(clave, nombre, dibujo, seccion, info, apoyos, grupos, **o)


def forma(clave, nombre, figuras, seccion, info, apoyos=(), grupos=(), **o):
    """Pieza sencilla, descrita con una lista de figuras (ver santafe/forma.js)."""
    SANTAFE.pieza(clave, nombre, "sfForma", seccion, info, apoyos, grupos, args=[figuras, {}, 1], **o)


def _cambiar(claves, sufijo):
    return [c.replace("*", sufijo) for c in claves]


def par(clave, nombre, dibujo, seccion, info, apoyos=(), grupos=(), genero="o", args=(), pos=(0, 0, 0),
        giro=(0, 0, 0), puerta=None, tapa=(), mira=None, igual=False, marco="moto", **o):
    """Dos piezas simetricas. En apoyos y tapa, * es el lado (Der o Izq).

    igual: las dos son intercambiables. figuras: si dibujo es una lista, se dibuja con sfForma.
    """
    for suf, s in LADOS:
        dib, datos = (dibujo, [*args, s]) if isinstance(dibujo, str) else ("sfForma", [dibujo, {}, 1 if igual else s])
        SANTAFE.pieza(clave + suf, f"{nombre} {_lado(genero, s)}", dib, seccion, info, _cambiar(apoyos, suf), grupos,
                      args=datos, pos=(pos[0], pos[1], pos[2] * s), giro=(giro[0] * s, giro[1] * s, giro[2]),
                      puerta=puerta and puerta.replace("*", suf), tapa=_cambiar(tapa, suf), marco=marco,
                      mira=mira or (DERECHA if s > 0 else IZQUIERDA), cantidad=2 if igual else 1,
                      tipo=clave if igual else None, **o)


def varias(clave, nombre, dibujo, seccion, info, posiciones, apoyos=(), grupos=(), args=(), **o):
    """Piezas iguales e intercambiables, una por posicion. apoyos puede ser una funcion del indice."""
    if not isinstance(dibujo, str):
        dibujo, args = "sfForma", [dibujo, {}, 1]
    giros = o.pop("giros", None)
    for i, p in enumerate(posiciones):
        extra = {"giro": giros[i]} if giros else {}
        SANTAFE.pieza(f"{clave}{i + 1}", f"{nombre} {i + 1}", dibujo, seccion, info,
                      apoyos(i) if callable(apoyos) else apoyos, grupos, args=list(args), pos=p,
                      cantidad=len(posiciones), tipo=clave, **extra, **o)


def cable(clave, nombre, estilo, seccion, ruta, info, apoyos=(), grupos=(), **o):
    SANTAFE.cable(clave, nombre, estilo, seccion, ruta, info, apoyos, grupos, **o)


def modelo(*datos, **opciones):
    return SANTAFE.modelo(*datos, original="En el vehículo original", **opciones)
