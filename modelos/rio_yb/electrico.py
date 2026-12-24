"""Luces, bateria, computadoras, sensores, limpiadores, sonido y cableado del hatchback."""
from ._rio_yb import ATRAS, forma, heredar, par, pieza

E = {"grupos": "electrico"}
EC = {"grupos": ("electrico", "carroceria")}
ADENTRO = (1, 0.3, 0.3)


def repetidor():
    par("repetidor", "Direccional lateral", "kyRepetidor", "Luces delanteras", ("Lámpara pequeña con mica ámbar y aro cromado.", "Avisa los giros a quien va al lado.", "Va en el guardabarros, delante de la puerta."), ["guardabarros*"], genero="a", sujeta="a presión", **EC)


def faroles():
    s = "Luces traseras"
    par("farolPorton", "Farol del portón", "kyFarolPorton", s, ("Continuación roja del farol, con la luz blanca de reversa al centro.", "Completa la luz trasera en forma de flecha y alumbra al retroceder.", "Va en el portón."), ["porton"], sujeta="tuercas", puerta="porton", mira=ATRAS, **EC)


def limpiador():
    s = "Limpiadores"
    pieza("motorLimpiaTras", "Motor del limpiador trasero", "kyMotorLimpiaTras", s, ("Motor eléctrico con engranes.", "Mueve el limpiador del vidrio trasero.", "Va dentro del portón, al centro."), ["porton"], sujeta="3 pernos sobre hule", puerta="porton", mira=ADENTRO, **E)
    pieza("plumillaTras", "Limpiador trasero", "kyPlumillaTras", s, ("Brazo corto con resorte y hule.", "Barre el agua del vidrio trasero.", "Va al pie del vidrio trasero."), ["motorLimpiaTras", "luneta"], sujeta="1 tuerca con tapa", puerta="porton", mira=ATRAS, **EC)
    forma("boquillaTras", "Boquilla de agua trasera", [["caja", "negro", [2, 1, 2.4], [0, 0, 0], 0.4], ["y", "negro", 0.4, 1.6, [1, 0.8, 0]]], s, ("Boquilla plástica.", "Rocía agua en el vidrio trasero.", "Va debajo del alerón."), ["aleron"], pos=(-165.4, 134.4, 17), sujeta="a presión", puerta="porton", mira=ATRAS, **EC)


FAROL = "kyFoco"
heredar(
    "faroDer", "arnesPuertaTrasIzq",
    sin=("farolCajuela*", "arnesCajuela"),
    despues={"micaFaroIzq": repetidor, "farolTrasIzq": faroles, "plumilla2": limpiador, "arnesCajuela": lambda: pieza(
        "arnesPorton", "Cableado del portón", "sfCableado", "Cableado", ("Mazo de cables con conectores.", "Alimenta el limpiador, la cerradura, el desempañador y las luces del portón.", "Sale del techo y baja por dentro del portón."), ["porton"],
        args=([[-149, 134, -36], [-160, 131, -43], [-170, 117, -48.6], [-178.6, 102, -50], [-181, 91, -42], [-181.4, 90, -10], [-181, 91, 42]],
              [[[-181, 91, -42], [-183, 94, -40]], [[-181, 91, 42], [-183, 94, 40]], [[-181.4, 90, -10], [-181, 96, -4]], [[-181.4, 90, -10], [-181.6, 82, -2]], [[-160, 131, -43], [-163, 133.4, -12]]]),
        sujeta="grapas", puerta="porton", mira=(1, 0.3, 0.4), **E)},
    cambios={
        "faro???": {"dibujo": "kyFaro", "definicion": "Carcasa alargada con un proyector y una luz diurna en forma de U.", "uso": "Alumbra el camino y lleva la direccional."},
        "focoPrincipal*": {"dibujo": FAROL, "args": lambda p: [False, 62, 75, 11, "claro", p["args"][-1]], "conexion": "Va detrás del proyector."},
        "focoDirDer": {"dibujo": FAROL, "args": (False, 47.6, 74, 7, "ambar", 1)}, "focoDirIzq": {"dibujo": FAROL, "args": (False, 47.6, 74, 7, "ambar", -1)},
        "focoPosicion*": {"dibujo": FAROL, "args": lambda p: [False, 71, 79, 8, "claro", p["args"][-1]], "nombre": lambda p: p["nombre"].replace("de posición", "de la luz diurna"), "uso": "Enciende la luz en U que hace visible el auto de día."},
        "micaFaro*": {"dibujo": "kyMicaFaro"},
        "antiniebla*": {"dibujo": "kyAntiniebla", "definicion": "Faro redondo pequeño."},
        "farolTras*": {"dibujo": "kyFarolTras", "definicion": "Farol rojo que rodea la esquina, con la luz en forma de flecha."},
        "focoFreno*": {"dibujo": FAROL, "args": lambda p: [True, 63, 92, 7, "claro", p["args"][-1]]},
        "focoDirTras*": {"dibujo": FAROL, "args": lambda p: [True, 61, 98.6, 7, "ambar", p["args"][-1]]},
        "focoReversa*": {"dibujo": FAROL, "args": lambda p: [True, 46, 94.4, 7, "claro", p["args"][-1]], "apoyos": lambda p: [f"farolPorton{p['clave'][-3:]}"], "puerta": "porton", "conexion": "Va detrás del farol del portón."},
        "tercerStop": {"dibujo": "kyTercerStop", "apoyos": ["aleron"], "puerta": "porton", "conexion": "Va al centro del alerón, sobre el vidrio trasero."},
        "luzPlaca1": {"pos": (-194.6, 57.6, 9)}, "luzPlaca2": {"pos": (-194.6, 57.6, -9)},
        "luzCajuela": {"nombre": "Luz de la zona de carga", "uso": "Alumbra el equipaje al abrir el portón.", "conexion": "Va en el tapizado del lado derecho.", "apoyos": ["forroCargaDer"], "pos": (-146, 84, 57), "giro": (90, 0, 0)},
        "sensorReversa*": {"dibujo": "kySensorReversa"},
        **{f"sensorReversa{i}": {"args": (q,)} for i, q in enumerate((-78, -30, 30, 78), 1)},
        "camaraReversa": {"pos": (-195, 57.8, 0)},
        "antena": {"dibujo": "kyAntena"},
        "arnesPiso": {"args": [[[74, 56, -61], [74, 29.6, -65], [40, 28.4, -66], [-30, 28.4, -66], [-52, 32, -64], [-62, 46, -58], [-100, 46, -50], [-150, 46, -50], [-172, 52, -51], [-174, 72, 0], [-172, 56, 51]],
                               [[[-172, 52, -51], [-172, 88, -60]], [[-172, 56, 51], [-172, 88, 60]], [[-62, 46, -58], [-74, 45, -30], [-79, 44, -11]], [[-174, 72, 0], [-184, 64, 0], [-191, 58, 0]]]], "uso": "Lleva corriente a los faroles, la bomba de gasolina y la zona de carga."},
        "arnesTecho": {"args": [[[88, 99, -66], [54, 118, -58], [20, 135, -44], [6, 139.6, -14], [-46, 142.4, -6], [-96, 140.6, -3], [-133, 137.4, -2]], [[[6, 139.6, -14], [11, 138.4, -4]], [[-46, 142.4, -6], [-46, 141.6, -1]]]]},
    })
