"""Catalogo de componentes de una motocicleta, u otra maquina, y seleccion por parte.

Cada modelo crea su Catalogo y le agrega piezas en el orden en que se arman. Los pernos,
tuercas y arandelas se dibujan en la pieza que sujetan y se cuentan en su ficha. El lugar
de cada pieza lo define su dibujo, en web/js/piezas/, dentro de un marco: un sistema de
ejes de la moto (el motor, el cilindro, la direccion...) definido en moto/forma.js.
"""
DISPONIBLES = {"motor", "electrico", "frontal", "trasera", "chasis"}


class Catalogo:
    def __init__(self, grupos=DISPONIBLES, lugar="la moto"):
        self.piezas = []
        self.grupos = set(grupos)       # partes que se pueden armar por separado
        self.lugar = lugar

    def pieza(self, clave, nombre, dibujo, seccion, info, apoyos=(), grupos=(), args=(), marco="moto",
              pos=(0, 0, 0), giro=(0, 0, 0), cantidad=1, sujeta=None, tipo=None, tapa=(),
              acostar=None, numero=None, mira=None, puerta=None):
        """Agrega un componente.

        info: que es, para que sirve y donde va.
        apoyos: piezas que deben estar puestas antes. tapa: piezas que quedan encerradas por esta.
        cantidad: cuantas lleva la moto. sujeta: tornilleria original con que se fija.
        tipo: igual en las piezas intercambiables entre si.
        numero: el que tiene en la lamina del catalogo del fabricante.
        mira: desde donde se ve mejor, para el armado por pasos. puerta: la puerta con la que gira.
        """
        grupos = {grupos} if isinstance(grupos, str) else set(grupos)
        assert grupos and grupos <= self.grupos, clave
        lamina = f"{seccion}, n.º {numero}" if numero else seccion
        original = f"{lamina}. Cantidad en {self.lugar}: {cantidad}."
        if sujeta:
            original += f" Se fija con {sujeta}."
        self.piezas.append({
            "clave": clave, "nombre": nombre, "dibujo": dibujo, "args": list(args),
            "marco": marco, "pos": list(pos), "giro": list(giro), "tipo": tipo or clave,
            "seccion": seccion, "acostar": acostar, "_grupos": grupos, "_apoyos": list(apoyos),
            "_tapa": list(tapa),
            "info": {"definicion": info[0], "uso": info[1], "conexion": info[2],
                     "original": original},
        })
        for k, v in (("mira", mira), ("puerta", puerta)):
            if v:
                self.piezas[-1][k] = v

    def serie(self, cuantas, clave, nombre, *resto, args=None, pos=None, giro=None, **opciones):
        """Agrega varias piezas iguales e intercambiables, numeradas desde 1."""
        for i in range(cuantas):
            extra = {k: f(i) for k, f in (("args", args), ("pos", pos), ("giro", giro)) if f}
            self.pieza(f"{clave}{i + 1}", f"{nombre} {i + 1}", *resto, tipo=clave, cantidad=cuantas,
                  **extra, **opciones)

    def cable(self, clave, nombre, estilo, seccion, ruta, info, apoyos=(), grupos=(), rollo=(16, 2.6, 13), **opciones):
        """Agrega un cable o manguera que sigue una ruta en coordenadas de la moto."""
        puntos = [p for p in ruta if p]
        centro = [sum(p[k] for p in puntos) / len(puntos) for k in range(3)]
        self.pieza(clave, nombre, "cable", seccion, info, apoyos, grupos, pos=centro, **opciones)
        self.piezas[-1].update(estilo=estilo, ruta=ruta, rollo=rollo)

    def modelo(self, nombre, elegidas, *, escala, origen, vistas, reparto, sacar, fondo=(), banco=None,
               conjunto=None, base=None, **otros):
        """Arma el modelo con las piezas elegidas.

        conjunto: pieza que es otro modelo completo. base: pieza que no se mueve al desarmar.
        otros: datos del modelo para la web, como el titulo de la ficha o las puertas.
        """
        piezas = [p for p in self.piezas if elegidas(p)]
        if conjunto:
            piezas.insert(1, conjunto)
        piezas = _en_orden(piezas)
        ids = {p["clave"]: i for i, p in enumerate(piezas)}
        dentro = set(conjunto["_contiene"]) if conjunto else set()

        def referencias(claves):
            # Lo que va dentro del motor armado se apoya en el motor.
            nuevas = {conjunto["clave"] if c in dentro else c for c in claves}
            return sorted(ids[c] for c in nuevas if c in ids)

        despejar = {p["clave"]: [] for p in piezas}
        for p in piezas:
            for c in p["_tapa"]:
                if c in despejar:
                    despejar[c].append(p["clave"])

        def unidades(punto):
            return [round((v - o) * escala, 4) for v, o in zip(punto, origen)]

        bloques = []
        for i, p in enumerate(piezas):
            b = {k: v for k, v in p.items() if k[0] != "_" and k not in ("rollo", "ruta")}
            b.update(id=i, forma="pieza", material="pieza", densidad=1.0,
                     apoyos=[r for r in referencias(p["_apoyos"]) if r != i],
                     despejar=[ids[c] for c in despejar[p["clave"]]])
            if "ruta" in p:
                b.update(pos=unidades(p["pos"]), marco=None, ejes=["+x", "+y", "+z"],
                         dim=[round(v * escala, 4) for v in p["rollo"]],
                         ruta=[q and [round(v - o, 3) for v, o in zip(q, origen)] for q in p["ruta"]])
            bloques.append(b)
        bloques[0]["base"] = banco is not None
        if base in ids:
            bloques[ids[base]]["base"] = True

        por_clave = {p["clave"]: p for p in self.piezas}
        silueta = [{k: por_clave[c][k] for k in ("dibujo", "args", "marco", "pos", "giro")}
                   for c in fondo if c not in ids]
        return {
            "nombre": nombre, "montaje": True, "moto": True, "escala": escala, "origen": origen,
            "vistas": vistas, "reparto": reparto, "sacar": sacar, "fondo": silueta, "banco": banco,
            "bloques": bloques, **otros,
        }


def _en_orden(piezas):
    """Orden de armado: cada pieza despues de las que la sostienen."""
    por_clave, listas, orden = {p["clave"]: p for p in piezas}, set(), []

    def poner(p):
        if p["clave"] in listas:
            return
        listas.add(p["clave"])
        for c in p["_apoyos"]:
            if c in por_clave:
                poner(por_clave[c])
        orden.append(p)

    for p in piezas:
        poner(p)
    return orden


def banco(dibujo, marco, ocultar=None):
    """Lo que sostiene el modelo. ocultar: pieza que, ya puesta, lo hace innecesario."""
    return {"dibujo": dibujo, "args": [], "marco": marco, "pos": [0, 0, 0], "giro": [0, 0, 0],
            "ocultar": ocultar}


def variante(id, nombre, detalle, muestra, pinturas=None, tintas=None):
    """Una version de color de la moto. La primera de la lista es la que se ve al empezar.

    muestra: colores del boton. pinturas: cambios a los materiales registrados con pintable()
    en web/js/piezas/. tintas: colores de las calcomanias. Lo que no se indica queda igual.
    """
    return {"id": id, "nombre": nombre, "detalle": detalle, "muestra": muestra,
            "pinturas": pinturas or {}, "tintas": tintas or {}}
