"""Carroceria del hatchback: monocasco, paneles, vidrios, defensas, puertas, cofre y porton."""
from ._rio_yb import ARRIBA, ATRAS, DERECHA, FRENTE, forma, heredar, par, pieza

C = {"grupos": "carroceria"}
CI = {"grupos": ("carroceria", "interior")}
P = {"puerta": "porton", **C}
SOLD = " En el vehículo real va soldado."


def techo_trasero():
    pieza("travesanoTecho4", "Travesaño del portón", "kyTravesanoTecho", "Monocasco",
          ("Tira de acero curva y gruesa.", "Cierra el techo por atrás y recibe las bisagras del portón.", "Va de lado a lado, al final del techo." + SOLD),
          ["lateralDer", "lateralIzq"], args=(-144,), cantidad=4, mira=ARRIBA, **C)


def labio():
    pieza("labioDel", "Labio inferior delantero", "kyLabioDel", "Frente",
          ("Faldón plástico negro.", "Dirige el aire por debajo del auto y recibe los roces.", "Va en el borde bajo de la defensa delantera."),
          ["defensaDel"], sujeta="tornillos y grapas", mira=FRENTE, **C)


def porton():
    s = "Portón"
    par("bisagraPorton", "Bisagra del portón", "kyBisagraPorton", s, ("Bisagra de acero.", "Permite que el portón gire hacia arriba.", "Va al final del techo."),
        ["travesanoTecho4", "lateral*"], genero="a", sujeta="2 pernos", mira=ATRAS, **C)
    pieza("porton", "Portón trasero", "kyPorton", s, ("Puerta de acero con el hueco del vidrio y refuerzos por dentro.", "Da acceso a la zona de carga, de 325 litros.", "Cuelga de dos bisagras en el techo."),
          ["bisagraPortonDer", "bisagraPortonIzq"], mira=ATRAS, **P)
    pieza("empaquePorton", "Empaque del portón", "kyEmpaquePorton", s, ("Perfil hueco de hule.", "Impide que entren agua y polvo.", "Rodea la boca de carga."), ["panelTras", "costadoDer", "costadoIzq"], mira=ATRAS, **C)
    par("gasPorton", "Amortiguador del portón", "sfAmortiguadorGas", s, ("Cilindro con gas a presión.", "Levanta el portón y lo mantiene abierto.", "Va a cada lado, entre el portón y el pilar trasero."),
        ["porton"], args=([-173, 104, 52.4], [-157, 129, 47.6]), sujeta="2 rótulas", mira=ATRAS, **P)
    pieza("luneta", "Vidrio trasero", "kyLuneta", s, ("Vidrio templado oscuro, casi vertical, con hilos calefactores.", "Deja ver hacia atrás; los hilos quitan el vaho.", "Va pegado al portón."), ["porton"], sujeta="adhesivo de uretano", mira=ATRAS, **P)
    pieza("molduraLuneta", "Moldura del vidrio trasero", "kyMolduraLuneta", s, ("Tira de hule.", "Tapa la unión del vidrio con el portón.", "Rodea el vidrio trasero."), ["luneta"], mira=ATRAS, **P)
    pieza("aleron", "Alerón del portón", "kyAleron", s, ("Pieza plástica del color de la carrocería.", "Alarga el techo y despega el aire del vidrio.", "Va arriba del portón, sobre el vidrio."), ["porton", "luneta"], sujeta="tuercas y grapas", mira=ATRAS, **P)
    pieza("manijaPorton", "Manija del portón", "kyManijaPorton", s, ("Hueco con un pulsador de hule.", "Abre el portón desde afuera.", "Va al centro, debajo del emblema."), ["porton"], sujeta="2 tuercas", mira=ATRAS, **P)
    forma("cerraduraPorton", "Cerradura del portón", [["caja", "galvanizado", [4, 7, 9], [0, 0, 0], 0.5], ["caja", "plastico", [4, 5, 6], [3, 2, 0], 0.6]], s,
          ("Mecanismo de cierre eléctrico.", "Traba el portón contra el panel trasero.", "Va abajo, al centro del portón."), ["porton"], pos=(-184, 79, 0), sujeta="3 pernos", mira=(1, 0.2, 0.4), **P)
    forma("cerrojoPorton", "Cerrojo del portón", [["caja", "galvanizado", [5, 0.6, 7], [0, 0, 0], 0.2], ["tubo", "aceroPulido", [[0, 0, -2], [-1, 3, -2], [-1, 3, 2], [0, 0, 2]], 0.45]], s,
          ("Aro de acero.", "Es donde se engancha la cerradura.", "Va arriba del panel trasero."), ["panelTras"], pos=(-177, 73.2, 0), sujeta="2 pernos", mira=ATRAS, **C)
    par("forroMarco", "Tapizado del marco del vidrio", "kyForroMarco", s, ("Moldura plástica.", "Cubre el marco del portón por dentro.", "Va a los lados del vidrio trasero."), ["porton"], sujeta="grapas", mira=(1, 0.2, 0.4), **P)
    pieza("forroPorton", "Tapizado del portón", "kyForroPorton", s, ("Panel plástico con un hueco para la mano.", "Cubre los cables y ayuda a cerrar el portón.", "Va por dentro del portón."), ["cerraduraPorton"], sujeta="grapas plásticas", mira=(1, -0.2, 0.4), **P)
    pieza("emblemaTras", "Emblema trasero", "krEmblema", s, ("Óvalo cromado con las letras KIA.", "Identifica la marca.", "Va al centro del portón, sobre la manija."), ["porton"], args=(5.6,), pos=(-189, 94.4, 0), giro=(0, 180, -10), mira=ATRAS, **P)
    pieza("letreroRio", "Letrero Rio", "krLetrero", s, ("Letras cromadas.", "Identifican el modelo.", "Van en la parte baja izquierda del portón."), ["porton"], args=("letreroRioYb", "Rio", 11, 5), pos=(-188.8, 82, -36), giro=(0, 5, 0), sujeta="adhesivo", mira=ATRAS, **P)
    pieza("bandeja", "Cubierta de la zona de carga", "kyBandeja", s, ("Repisa rígida desmontable, colgada de dos cordones.", "Tapa el equipaje y sube al abrir el portón.", "Va entre el respaldo trasero y el portón."), ["forroCargaDer", "forroCargaIzq"], mira=ARRIBA, **CI)


heredar(
    "piso", "salpicaderaTrasIzq",
    sin=("bandeja", "cromoNiebla*", "luneta", "molduraLuneta", "velaTras*", "bisagraCajuela*", "barraCajuela*", "cajuela", "forroCajuela", "empaqueCajuela",
         "cerraduraCajuela", "emblemaTras", "letreroRio", "letreroVersion", "chapaCajuela"),
    despues={"travesanoTecho3": techo_trasero, "defensaDel": labio, "chapaCajuela": porton},
    cambios={
        "pisoTras": {"dibujo": "kyPisoTras", "definicion": "Piso elevado de la zona de carga, con un pozo redondo para la llanta de repuesto."},
        "lateral*": {"dibujo": "kyLateral", "conexion": "Va de la base del parabrisas al portón." + SOLD},
        "estribo*": {"dibujo": "kyEstribo"},
        "costadoInt*": {"dibujo": "kyCostadoInt", "definicion": "Lámina en forma de arco con el asiento del amortiguador y el refuerzo del pilar trasero.", "uso": "Separa la rueda trasera de la zona de carga y recibe la carga del amortiguador."},
        "panelTras": {"dibujo": "kyPanelTras", "definicion": "Panel vertical bajo el portón.", "uso": "Cierra la parte trasera y recibe el cerrojo del portón."},
        "costado???": {"dibujo": "kyCostado", "definicion": "Panel exterior que rodea la rueda trasera, forma el pilar trasero y llega hasta el farol."},
        "travesanoTecho*": {"dibujo": "kyTravesanoTecho", "cantidad": 4},
        "travesanoTecho2": {"args": (-36,)}, "travesanoTecho3": {"args": (-82,)},
        "techo": {"dibujo": "kyTecho", "apoyos": ["lateralDer", "lateralIzq", *[f"travesanoTecho{i}" for i in range(1, 5)]], "tapa": [f"travesanoTecho{i}" for i in range(1, 5)]},
        "absorbedor*": {"dibujo": "kyAbsorbedor"},
        "vigaTras": {"pos": (28, 0, 0)},
        "salpicadera*": {"dibujo": "kySalpicadera"},
        "guardabarros*": {"dibujo": "kyGuardabarros", "definicion": "Panel exterior de lámina, con la punta que baja entre el faro y la rueda y el hueco de la luz lateral."},
        "defensaDel": {"dibujo": "kyDefensaDel", "definicion": "Cubierta plástica del color de la carrocería, con la parrilla angosta arriba y una toma de aire ancha abajo."},
        "tomaInferior": {"dibujo": "kyTomaInferior", "definicion": "Panel negro con barras horizontales en la parte baja."},
        "biselNiebla*": {"dibujo": "kyBiselNiebla", "definicion": "Pieza negra vertical con un hueco redondo arriba y tres barras abajo.", "conexion": "Va en la esquina de la defensa, separada de la toma de aire."},
        "portaPlaca": {"dibujo": "kyPortaPlaca", "conexion": "Va al centro de la toma de aire baja."},
        "mallaParrilla": {"dibujo": "kyMallaParrilla"},
        "parrilla": {"dibujo": "kyParrilla", "nombre": "Marco de la parrilla", "definicion": "Marco negro brillante con filo cromado, ancho y bajo, con la forma que Kia llama «nariz de tigre»."},
        "emblemaDel": {"args": (4.7,), "pos": (203.2, 78.5, 0), "giro": (0, 0, 36), "conexion": "Va al centro, entre la parrilla y el cofre."},
        "cofre": {"dibujo": "kyCofre"},
        "aislanteCofre": {"dibujo": "kyAislanteCofre"},
        "empaqueDel*": {"dibujo": "kyEmpaquePuerta"}, "empaqueTras*": {"dibujo": "kyEmpaquePuerta"},
        "puertaDel*": {"dibujo": "kyPanelPuerta"}, "puertaTras*": {"dibujo": "kyPanelPuerta"},
        "vidrioDel*": {"dibujo": "kyVidrioPuerta"}, "vidrioTras*": {"dibujo": "kyVidrioPuerta"}, "vidrioFijo*": {"dibujo": "kyVidrioFijo"},
        "varillaDel*": {"dibujo": "kyVarillaVidrio"}, "varillaTras*": {"dibujo": "kyVarillaVidrio"},
        "manija*": {"dibujo": "kyManija"},
        "cerraduraTrasDer": {"pos": (-108, 84, 78)}, "cerraduraTrasIzq": {"pos": (-108, 84, -78)},
        "velaDer": {"dibujo": "kyVela", "args": (1,)}, "velaIzq": {"dibujo": "kyVela", "args": (-1,)},
        "espejo*": {"dibujo": "kyEspejo", "definicion": "Carcasa negra, abatible con motor.", "uso": "Deja ver hacia atrás por los costados."},
        "defensaTras": {"dibujo": "kyDefensaTras", "conexion": "Va debajo del portón, de una rueda trasera a la otra."},
        "difusor": {"dibujo": "kyDifusor"},
        "placa": {"dibujo": "kyPlaca"},
        "reflector*": {"dibujo": "kyReflector", "conexion": "Va en las esquinas de la defensa trasera, sobre la parte negra."},
    })
pieza("puertaGasolina", "Puerta del tanque de combustible", "kyTapaGasolina", "Defensa trasera",
      ("Tapa redonda con bisagra.", "Cubre la boca del tanque.", "Va en el guardafango izquierdo. Se abre desde la cabina."), ["costadoIzq"], args=(-1,), mira=(-0.35, 0.35, -1), **C)
