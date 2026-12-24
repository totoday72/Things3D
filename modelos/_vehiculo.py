"""Ayudas para los automoviles: piezas en pares, en serie y descritas con figuras sencillas.

Ejes: x = largo (+ adelante), y = alto (0 es el piso), z = ancho (+ lado derecho del conductor).
Las piezas de los costados se dibujan para el lado derecho y se reflejan para el izquierdo.
"""
import re

from ._moto import Catalogo

# Vistas para el armado por pasos.
DERECHA, IZQUIERDA = (0.35, 0.35, 1), (0.35, 0.35, -1)
ARRIBA, FRENTE, ATRAS, DEBAJO = (0.3, 1, 0.45), (1, 0.45, 0.5), (-1, 0.45, 0.5), (0.5, 0.12, 1)
LADOS = (("Der", 1), ("Izq", -1))


def _lado(palabra, s):
    """'La puerta' y 'el faro' concuerdan: derecho/derecha, izquierdo/izquierda."""
    return ("derech" if s > 0 else "izquierd") + palabra


def _cambiar(claves, sufijo):
    return [c.replace("*", sufijo) for c in claves]


class Vehiculo:
    def __init__(self, grupos, figuras, lugar="el vehículo"):
        """figuras: funcion de web/js/piezas/ que dibuja las piezas descritas con una lista."""
        self.catalogo = Catalogo(grupos=grupos, lugar=lugar)
        self.figuras = figuras

    def pieza(self, clave, nombre, dibujo, seccion, info, apoyos=(), grupos=(), **o):
        self.catalogo.pieza(clave, nombre, dibujo, seccion, info, apoyos, grupos, **o)

    def forma(self, clave, nombre, figuras, seccion, info, apoyos=(), grupos=(), **o):
        """Pieza sencilla, descrita con una lista de figuras (ver santafe/forma.js)."""
        self.catalogo.pieza(clave, nombre, self.figuras, seccion, info, apoyos, grupos, args=[figuras, {}, 1], **o)

    def par(self, clave, nombre, dibujo, seccion, info, apoyos=(), grupos=(), genero="o", args=(), pos=(0, 0, 0),
            giro=(0, 0, 0), puerta=None, tapa=(), mira=None, igual=False, marco="moto", **o):
        """Dos piezas simetricas. En apoyos y tapa, * es el lado (Der o Izq).

        igual: las dos son intercambiables. figuras: si dibujo es una lista, se dibuja con self.figuras.
        """
        for suf, s in LADOS:
            dib, datos = (dibujo, [*args, s]) if isinstance(dibujo, str) else (self.figuras, [dibujo, {}, 1 if igual else s])
            self.catalogo.pieza(clave + suf, f"{nombre} {_lado(genero, s)}", dib, seccion, info, _cambiar(apoyos, suf), grupos,
                                args=datos, pos=(pos[0], pos[1], pos[2] * s), giro=(giro[0] * s, giro[1] * s, giro[2]),
                                puerta=puerta and puerta.replace("*", suf), tapa=_cambiar(tapa, suf), marco=marco,
                                mira=mira or (DERECHA if s > 0 else IZQUIERDA), cantidad=2 if igual else 1,
                                tipo=clave if igual else None, **o)

    def varias(self, clave, nombre, dibujo, seccion, info, posiciones, apoyos=(), grupos=(), args=(), **o):
        """Piezas iguales e intercambiables, una por posicion. apoyos puede ser una funcion del indice."""
        if not isinstance(dibujo, str):
            dibujo, args = self.figuras, [dibujo, {}, 1]
        giros = o.pop("giros", None)
        for i, p in enumerate(posiciones):
            extra = {"giro": giros[i]} if giros else {}
            self.catalogo.pieza(f"{clave}{i + 1}", f"{nombre} {i + 1}", dibujo, seccion, info,
                                apoyos(i) if callable(apoyos) else apoyos, grupos, args=list(args), pos=p,
                                cantidad=len(posiciones), tipo=clave, **extra, **o)

    def cable(self, clave, nombre, estilo, seccion, ruta, info, apoyos=(), grupos=(), **o):
        self.catalogo.cable(clave, nombre, estilo, seccion, ruta, info, apoyos, grupos, **o)

    def modelo(self, *datos, **opciones):
        return self.catalogo.modelo(*datos, original="En el vehículo original", **opciones)


# ---------- Para heredar piezas de otro vehiculo ----------
def correr_punto(v, f):
    """Corre los [x, y, z] que haya dentro de una lista anidada."""
    if isinstance(v, (list, tuple)):
        if len(v) == 3 and all(isinstance(n, (int, float)) for n in v):
            return [f(v[0]), v[1], v[2]]
        return [correr_punto(n, f) for n in v]
    return v


def editar(p, cambio):
    """cambio: campos de la pieza; tambien definicion, uso, conexion, cantidad y sujeta de su ficha."""
    for k, v in cambio.items():
        if callable(v):
            v = v(p)
        if k in ("definicion", "uso", "conexion"):
            p["info"][k] = v
        elif k == "cantidad":
            p["info"]["original"] = re.sub(r"(vehículo: )\d+", rf"\g<1>{v}", p["info"]["original"])
        elif k == "sujeta":
            p["info"]["original"] = re.sub(r" Se fija con .*", "", p["info"]["original"]) + f" Se fija con {v}."
        elif k in ("apoyos", "tapa", "grupos"):
            p["_" + k] = set(v) if k == "grupos" else list(v)
        elif k == "seccion":
            p["info"]["original"] = p["info"]["original"].replace(p["seccion"], v, 1)
            p[k] = v
        else:
            p[k] = list(v) if isinstance(v, tuple) else v
