"""Bastidor largo, suspension con desconexion de la barra, direccion electrohidraulica, frenos, ruedas de 17 y escape."""
from math import cos, pi, sin

from ._jl import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, JL, X, XT, Y, cable, forma, heredar, par, pieza

C = {"grupos": "chasis"}
B = {"grupos": "chasis", "mira": DEBAJO}

# ---------- Bastidor ----------
S = "Bastidor"
pieza("chasis", "Bastidor", "jlChasis", S, ("Escalera de acero con dos largueros cerrados, travesaños y enganche de remolque.", "Es la base del vehículo: sostiene la carrocería, el motor y los ejes.", "Va de defensa a defensa, debajo de la carrocería."), grupos=("chasis", "transmision", "carroceria"), mira=DEBAJO)
APOYOS = ((158, 60, 42), (62, 52.8, 48), (-12, 52.4, 48), (-96, 52.6, 48), (-230.5, 61.2, 44))
heredar("travesanoCaja", "protectorCalorIzq", cambios={
    "travesanoCaja": {"pos": (16, 38.4, 0), "conexion": "Va debajo de la unión de la caja con la transferencia."},
    **{f"apoyoCuerpo{i + 1}*": {"pos": lambda p, q=q: [q[0], q[1], q[2] if p["pos"][2] > 0 else -q[2]]} for i, q in enumerate(APOYOS)},
})
PLACA = ("Placa de acero.", "Protege esta parte de los golpes contra las rocas.")
forma("placaTransf", "Placa protectora de la transferencia", [["caja", "chasis", [34, 0.6, 38], [0, 0, 0], 0.2], ["caja", "chasis", [34, 5, 0.6], [0, 2.4, 19], 0.2, [18, 0, 0]], ["caja", "chasis", [34, 5, 0.6], [0, 2.4, -19], 0.2, [-18, 0, 0]], *[["caja", "chasis", [26, 1, 1.4], [0, -0.5, z], 0.3] for z in (-10, 0, 10)], *[["perno", "zinc", [x, -0.4, z], "-y", 0.7] for x in (-14, 14) for z in (-16, 16)]], S, (*PLACA, "Va debajo de la transferencia."), ["travesanoCaja"], pos=(-7, 35.4, -6), sujeta="4 pernos", **B)

# ---------- Suspension ----------
GAS = "Cilindro de un solo tubo con aceite y gas a alta presión."
heredar("brazoInfDelDer", "bieletaTrasIzq", sin=("estabDel",), cambios={
    "amortDel*": {"definicion": GAS}, "amortTras*": {"definicion": GAS},
    "bujeEstDel*": {"apoyos": ["estabDel*"]}, "bieletaDel*": {"apoyos": ["estabDel*", "carcasaEjeDel"]},
})
S = "Suspensión delantera"
par("estabDel", "Mitad de la barra estabilizadora delantera", [["tubo", "chasis", [[134, 66, 58], [150, 67, 57], [162, 67.4, 53], [165, 67.4, 46], [165, 67.4, 20], [165, 67.4, 8]], 1.4], ["z", "aceroPulido", 1.6, 2, [165, 67.4, 8]]], S, ("Barra de acero de resorte partida en dos.", "Reduce la inclinación en las curvas.", "Va adelante, sobre el bastidor, y entra al desconector."), ["chasis"], genero="a", sujeta="1 abrazadera", mira=FRENTE, **C)
forma("desconectorEstab", "Desconector electrónico de la barra estabilizadora", [["z", "fundicionClara", 4, 14], ["z", "fundicionClara", 4.6, 1.2, [0, 0, 7]], ["z", "fundicionClara", 4.6, 1.2, [0, 0, -7]], ["x", "negro", 2.6, 7, [-5.4, 1, 0]], ["caja", "negro", [4, 2.4, 3], [-8, 3, 0], 0.5], *[["perno", "zinc", [round(3.9 * cos(a * pi / 2), 2), round(3.9 * sin(a * pi / 2), 2), z], e, 0.4] for a in range(4) for z, e in ((7.6, "+z"), (-7.6, "-z"))]], S,
      ("Caja de aluminio con un motor y un manguito dentado.", "Al oprimir un botón separa las dos mitades de la barra, para que cada rueda suba y baje libre en terreno difícil.", "Va al centro de la barra delantera."), ["estabDelDer", "estabDelIzq"], pos=(165, 67.4, 0), sujeta="las estrías de las dos mitades", grupos=("chasis", "electrico"), mira=ARRIBA)
heredar("rotulaSupDer", "tuercaMazaIzq", textos=(("Dana 30", "Dana 44"),))

# ---------- Frenos ----------

def _freno(p, dr, g):
    """Discos mas grandes que los del JK: el radio crece dr y lo de afuera se corre con el."""
    if p["dibujo"] in ("sfDiscoFreno", "sfProtectorDisco", "sfPortaMordaza", "sfPastilla", "sfMordaza"):
        p["args"][0] = round(p["args"][0] + dr, 2)
    if p["dibujo"] == "sfDiscoFreno":
        p["args"][1] = g
    if p["clave"].startswith(("pistonFreno", "purga")):
        p["pos"][0] = round(p["pos"][0] - dr, 2)


inicio = len(JL.piezas)
heredar("protectorDelDer", "cableManoIzq", cambios={
    "discoDel*": {"definicion": "Disco de hierro ventilado de 33 cm."}, "discoTras*": {"definicion": "Disco de hierro macizo de 34.2 cm con tambor interior.", "apoyos": ["mazaTras*", "zapata*1", "zapata*2"]},
    "protectorTras*": {"apoyos": ["puntaTras*"]}, "zapata*1": {"apoyos": ["puntaTras*"]}, "zapata*2": {"apoyos": ["puntaTras*"]},
    "portaTras*": {"apoyos": ["discoTras*", "puntaTras*"]}, "sensorAbsTras*": {"apoyos": ["mazaTras*"]},
    "mordazaDel*": {"definicion": "Pinza de hierro con dos pistones."},
    "pistonFrenoDel*": {"nombre": lambda p: p["nombre"].replace("Pistón", "Pistón 1"), "definicion": "Cilindro de 51 mm con sello de hule.", "cantidad": 4},
    "pedalFreno": {"conexion": "Va bajo el tablero, a la izquierda del acelerador."},
})
for p in JL.piezas[inicio:]:
    if "Tras" in p["clave"]:
        _freno(p, 1.3, 1.4)
    elif "Del" in p["clave"]:
        _freno(p, 1.4, 2.8)
    if p["clave"].startswith("mordazaDel"):
        p["args"][2] = 2.55
for suf, s in (("Der", 1), ("Izq", -1)):
    p = next(q for q in JL.piezas if q["clave"] == f"pistonFrenoDel{suf}")
    p["pos"][1], z = Y + 3.4, p["pos"][2]
    p["args"][0][0][2] = [[0, -2.4], [2.55, -2.4], [2.55, 0.4], [2.05, 0.4], [2.05, -1.8], [0, -1.8]]
    p["args"][0][1][2] = 2.6
    forma(f"pistonFrenoDelB{suf}", f"Pistón 2 de la mordaza delantera {'derecha' if s > 0 else 'izquierda'}", p["args"][0], "Frenos", ("Cilindro de 51 mm con sello de hule.", "El líquido de frenos lo empuja contra la pastilla.", "Va dentro de la mordaza, debajo del otro pistón."), [f"mordazaDel{suf}"], pos=(p["pos"][0], Y - 3.4, z), giro=p["giro"], tipo="pistonFrenoDel", cantidad=4, mira=DERECHA if s > 0 else IZQUIERDA, **C)

# ---------- Direccion ----------
S = "Dirección"
heredar("cajaDireccion", "ejeIntermedio", cambios={
    "cajaDireccion": {"definicion": "Caja de aluminio de bolas recirculantes con asistencia electrohidráulica, relación 14.9:1."},
    "barraMando": {"conexion": "Va del brazo Pitman a la mangueta derecha."},
    "ejeIntermedio": {"clave": "ejeColumna", "tipo": "ejeColumna"},   # el motor ya tiene un ejeIntermedio
})
forma("bombaElectroDir", "Bomba eléctrica de la dirección", [["y", "fundicionClara", 5, 9, [0, -3, 0]], ["y", "negro", 5.4, 7, [0, 5, 0]], ["caja", "aluminio", [9, 6, 11], [-3, -3, 0], 0.8], *[["caja", "aluminio", [9, 0.4, 11.4], [-3, -5 + i * 1.3, 0], 0.1] for i in range(4)], ["y", "negro", 2.4, 1.8, [0, 9.4, 0]], ["x", "fundicionClara", 1.2, 4, [5, -4, 2]], ["x", "fundicionClara", 1.2, 4, [5, -4, -2]]], S,
      ("Motor eléctrico con bomba, computadora y depósito en una sola pieza.", "Da presión al aceite de la dirección solo cuando hace falta. Reemplaza la bomba movida por correa.", "Va adelante, a la derecha, junto al ventilador."), ["soporteRadiador"], pos=(152, 66, 31), sujeta="3 pernos sobre hule", grupos=("chasis", "electrico"), mira=(1, 0.8, 0.6))
MANG = "Manguera de hule reforzado."
cable("mangDirPresion", "Manguera de presión de la dirección", "manguera", S, [[158, 62, 29], [161, 60, 14], [160, 60, -24], [152, 71, -45]], (MANG, "Lleva aceite a presión de la bomba a la caja.", "Va al frente del motor."), ["cajaDireccion", "bombaElectroDir"], "chasis", mira=FRENTE)
cable("mangDirRetorno", "Manguera de retorno de la dirección", "manguera", S, [[158, 62, 33], [163, 57, 20], [162, 57, -28], [151, 71, -49]], (MANG, "Devuelve el aceite a la bomba.", "Va detrás del radiador."), ["cajaDireccion", "bombaElectroDir"], "chasis", mira=FRENTE)

# ---------- Ruedas ----------
S = "Ruedas"
NOM = ("delantera derecha", "delantera izquierda", "trasera derecha", "trasera izquierda", "de repuesto")
RIN = ("delantero derecho", "delantero izquierdo", "trasero derecho", "trasero izquierdo", "de repuesto")
for i, suf in enumerate(("DelDer", "DelIzq", "TrasDer", "TrasIzq", "Repuesto")):
    rep, s = i == 4, 1 if i % 2 == 0 else -1
    pos, giro = ((-265.6, 110, 0), (0, -90, 0)) if rep else ((X if i < 2 else XT, Y, 83 * s), (0, 0 if s > 0 else 180, 0))
    E = {"grupos": ("chasis", "carroceria") if rep else "chasis", "mira": ATRAS if rep else DERECHA if s > 0 else IZQUIERDA, **({"puerta": "porton"} if rep else {})}
    pieza(f"rin{suf}", f"Rin {RIN[i]}", "jlRin", S, ("Rin de aluminio de 17 x 7.5 pulgadas, maquinado, con cavidades negras.", "Sostiene la llanta y se une al vehículo con cinco tuercas.", "Va en el soporte del portón." if rep else "Va sobre el disco de freno."), ["soporteRepuesto" if rep else f"disco{suf}"], pos=pos, giro=giro, tipo="rin", cantidad=5, sujeta="3 tuercas" if rep else "5 tuercas", **E)
    pieza(f"llanta{suf}", f"Llanta {NOM[i]}", "jlLlanta", S, ("Llanta todo terreno LT285/70 R17, de 33 pulgadas.", "Agarra en lodo, arena y roca, y deja más altura libre.", "Va montada en el rin."), [f"rin{suf}"], pos=pos, giro=giro, tipo="llanta", cantidad=5, **E)
    if not rep:                                  # en el repuesto ese lugar lo ocupa la camara de reversa
        pieza(f"tapaRin{suf}", f"Tapa central {NOM[i]}", "jlTapaRin", S, ("Tapa plástica a presión.", "Cubre el centro del rin.", "Va en el agujero central."), [f"rin{suf}"], pos=pos, giro=giro, tipo="tapaRin", cantidad=4, **E)
    for n in range(3 if rep else 5):
        a = pi / 2 + pi / 5 + ((0, 2, 3)[n] if rep else n) * 2 * pi / 5
        u, v = 6.35 * cos(a), 6.35 * sin(a)
        p = (pos[0] - 1.6, pos[1] + v, pos[2] + u) if rep else (pos[0] + s * u, pos[1] + v, pos[2] + s * 1.6)
        pieza(f"tuerca{suf}{n + 1}", f"Tuerca de la rueda {NOM[i]} {n + 1}", "sfTuercaRueda", S, ("Tuerca cromada de punta cónica.", "Aprieta el rin contra la maza.", "Va en un espárrago."), [f"rin{suf}"], pos=p, giro=giro, tipo="tuercaRueda", cantidad=23, **E)

# ---------- Escape, combustible y refrigeracion ----------
heredar("tuboEscDer", "colganteEsc3")
heredar("tanque", "mangCanister", cambios={
    "tanque": {"definicion": "Depósito de plástico de 81 litros."},
    "bombaGasolina": {"pos": lambda p: [-40 - 58.5, *p["pos"][1:]]}, "anilloBomba": {"pos": lambda p: [-40 - 58.5, *p["pos"][1:]]},
    "tuboLlenado": {"definicion": "Tubo ancho con boca sin tapón: una compuerta con resorte la cierra."},
})
heredar("radiador", "condensador")
