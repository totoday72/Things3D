"""Ayudas para los modelos de montaje: piezas detalladas que se fijan unas a otras.

Las medidas se escriben en centimetros y salen en unidades de la escena.
Ejes: x = ancho, y = alto, z = fondo (hacia el usuario es +z).
"""


class Montaje:
    def __init__(self, nombre, escala, vistas, reparto, sacar):
        self.escala = escala
        self.piezas = []
        self.ids = {}
        self.modelo = {
            "nombre": nombre,
            "montaje": True,        # las piezas se fijan en su lugar, no se apilan
            "escala": escala,       # unidades de la escena por centimetro
            "vistas": vistas,       # camara con el modelo armado y desarmado
            "reparto": reparto,     # donde se ordenan las piezas al desarmar
            "sacar": sacar,         # cuanto se acerca a la camara una pieza al soltarse
            "bloques": self.piezas,
        }

    def _u(self, medidas):
        return [round(m * self.escala, 4) for m in medidas]

    def pieza(self, clave, nombre, dibujo, dim, pos, info, apoyos=(), despejar=(),
              ejes=("+x", "+y", "+z"), cajas=None, **extra):
        """Agrega una pieza.

        dibujo: funcion de web/js/piezas/ que la dibuja, acostada como descansa en la mesa.
        ejes: hacia donde apunta cada eje de la pieza cuando esta en su lugar.
        apoyos: piezas que deben estar puestas antes; si falta una, esta se cae.
        despejar: piezas que estorban y hay que quitar antes de colocarla.
        cajas: volumenes solidos (centro + medidas); por omision, uno del tamano de dim.
        info: definicion, uso y conexion que se muestran al seleccionarla.
        """
        definicion, uso, conexion = info
        self.ids[clave] = len(self.piezas)
        self.piezas.append({
            "id": len(self.piezas), "clave": clave, "nombre": nombre, "dibujo": dibujo,
            "forma": "pieza", "material": "pieza", "densidad": 1.0,
            "dim": self._u(dim), "pos": self._u(pos), "giro": 0, "ejes": list(ejes),
            "cajas": [self._u(c) for c in cajas] if cajas else None,
            "apoyos": [self.ids[a] for a in apoyos], "_despejar": despejar,
            "info": {"definicion": definicion, "uso": uso, "conexion": conexion},
            **extra,
        })

    def cable(self, clave, nombre, estilo, pos, ruta, info, apoyos, despejar=(),
              dim=(13, 2.4, 11)):
        """Agrega un cable. Suelto se ve enrollado; puesto, sigue la ruta indicada.

        ruta: lista de puntos en centimetros; None separa ramales.
        """
        self.pieza(clave, nombre, "cable", dim, pos, info, apoyos, despejar,
                   estilo=estilo, ruta=ruta)

    def terminar(self):
        for p in self.piezas:
            p["despejar"] = [self.ids[c] for c in p.pop("_despejar")]
        return self.modelo
