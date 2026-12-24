"""Interior del hatchback: tablero con pantalla flotante, asientos, cinturones, bolsas de aire y zona de carga."""
from ._rio_yb import forma, heredar, par, pieza

I = {"grupos": "interior"}
IE = {"grupos": ("interior", "electrico")}
T = {"mira": (-1, 0.6, 0.3)}


def pantalla():
    s = "Tablero"
    pieza("radio", "Radio con pantalla flotante de 7 pulgadas", "kyPantalla", s, ("Pantalla táctil que sobresale del tablero, con teclas a los lados.", "Controla la música, el mapa y el teléfono, y muestra la cámara trasera.", "Va arriba, al centro del tablero."),
          ["tablero"], pos=(52, 95.4, 0), giro=(0, 0, -9), sujeta="4 tornillos", **T, **IE)
    pieza("botonera", "Teclas del centro del tablero", "kyBotones", s, ("Fila de teclas sobre negro brillante.", "Manejan la pantalla y otras funciones.", "Va debajo de las rejillas."), ["tablero"], sujeta="grapas", **T, **IE)


def carga():
    s = "Zona de carga"
    par("forroCarga", "Tapizado lateral de la zona de carga", "kyForroCarga", s, ("Panel plástico moldeado.", "Cubre el paso de rueda y sostiene la cubierta del equipaje.", "Va a cada lado de la zona de carga."), ["costadoInt*"], sujeta="grapas", **I)


heredar(
    "alfombraDel", "llaveRueda",
    sin=("panelRadio", "radio", "forroBandeja", "forroCajuelaLado*"),
    despues={"radio": pantalla, "bolsaCortinaIzq": carga},
    textos=(("Tapa del repuesto", "Piso de la zona de carga"), ("ampliar la cajuela", "ampliar la zona de carga"), ("hacia la cajuela", "hacia la zona de carga"), ("borde de la cajuela", "borde de carga"), ("fondo de la cajuela", "fondo de la zona de carga")),
    cambios={
        "tablero": {"dibujo": "kyTablero", "definicion": "Pieza grande y horizontal, con una franja negra brillante."},
        "instrumentos": {"dibujo": "kyInstrumentos", "definicion": "Dos relojes, tacómetro y velocímetro, con una pantalla al centro."},
        "marcoRejillas": {"dibujo": "kyMarcoRejillas", "conexion": "Va debajo de la pantalla."},
        "rejilla1": {"args": (13, 4), "pos": (52.9, 85.6, -7.65)}, "rejilla2": {"args": (13, 4), "pos": (52.9, 85.6, 7.65)},
        "rejillaLado*": {"dibujo": "krRejilla", "args": (12, 5.4), "definicion": "Rejilla horizontal con aletas."},
        "rejillaLadoDer": {"pos": (56.6, 86, 62)}, "rejillaLadoIzq": {"pos": (56.6, 86, -62)},
        "botonEmergencia": {"pos": (51.9, 80.1, 0), "apoyos": ["botonera"], "conexion": "Va al centro de la fila de teclas."},
        "controlClima": {"dibujo": "kyClima", "definicion": "Panel oscuro con tres perillas y cuatro botones.", "conexion": "Va debajo de las teclas."},
        "portaObjetos": {"pos": (1, 0, 0)},
        "retractorTras*": {"apoyos": lambda p: [f"costadoInt{p['clave'][-3:]}"], "conexion": "Va dentro del pilar trasero."},
        **{f"{c}Tras{k}": v for k, s in (("Der", 1), ("Izq", -1)) for c, v in (
            ("retractor", {"pos": (-128, 88, 61 * s)}),
            ("cinta", {"args": [[[-128, 92, 59], [-124, 108, 58.4], [-119, 120, 55.4], [-115, 112, 54.4], [-109, 92, 52], [-101, 72, 53], [-102, 58, 55]], s]}),
            ("anillo", {"pos": (-119, 121, 57 * s), "conexion": "Va arriba en el pilar trasero."}))},
        "forroDel*": {"dibujo": "kyForro", "definicion": "Panel con hombro oscuro, descansabrazos, manija cromada, bolsillo y rejilla de la bocina."},
        "forroTras*": {"dibujo": "kyForro", "definicion": "Panel con hombro oscuro, descansabrazos, manija cromada, bolsillo y rejilla de la bocina."},
        "mandoVidrioDelDer": {"pos": (28, 71.2, 69)}, "mandoVidrioDelIzq": {"pos": (28, 71.2, -69)}, "mandoVidrioTrasDer": {"pos": (-60, 71.2, 69)}, "mandoVidrioTrasIzq": {"pos": (-60, 71.2, -69)},
        "forroPilarA*": {"dibujo": "kyForroPilarA"},
        "forroPilarC*": {"dibujo": "kyForroPilarC", "uso": "Tapa la lámina y el retractor del cinturón.", "conexion": "Va entre la puerta trasera y el portón."},
        "forroTecho": {"dibujo": "kyForroTecho"},
        "bolsaCortina*": {"dibujo": "kyBolsaCortina"},
        "pisoCajuela": {"dibujo": "kyPisoCarga", "seccion": "Zona de carga"},
        "forroUmbral": {"dibujo": "kyForroUmbral", "seccion": "Zona de carga"},
        "gato": {"pos": (-151, 36.6, 8), "seccion": "Zona de carga"}, "llaveRueda": {"pos": (-163, 36, -8), "seccion": "Zona de carga"},
    })
