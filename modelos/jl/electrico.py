"""Luces LED, baterias, computadoras, camaras, sensores, limpiadores, sonido y cableado."""
from ._jl import ARRIBA, ATRAS, FRENTE, LADOS, LARGO, XT, cable, forma, heredar, par, pieza, varias

E = {"grupos": "electrico"}
EC = {"grupos": ("electrico", "carroceria")}
TAB = (-1, 0.6, 0.3)
LED = "No usa bombillos: los LED duran la vida del vehículo."

# ---------- Luces ----------
S = "Luces delanteras"
for suf, s in LADOS:
    d, a = ("derecho", "derecha") if s > 0 else ("izquierdo", "izquierda")
    m = {"mira": FRENTE, "cantidad": 2}
    p = lambda x: (x, 90.6, s * 41)  # noqa: E731
    pieza(f"faro{suf}", f"Faro LED {d}", "jlFaro", S, ("Cuerpo redondo con dos proyectores y disipador de calor.", f"Da la luz baja y la alta. {LED}", "Va en la parrilla."), ["parrilla"], args=(0,), pos=p(174.6), tipo="faro", sujeta="3 tornillos de ajuste", **m, **EC)
    pieza(f"anilloFaro{suf}", f"Anillo de luz del faro {d}", "jlFaro", S, ("Guía de luz circular.", "Dibuja el contorno del faro y hace visible el vehículo de día.", "Va dentro del faro."), [f"faro{suf}"], args=(3,), pos=p(174.8), tipo="anilloFaro", **m, **EC)
    pieza(f"lenteFaro{suf}", f"Lente del faro {d}", "jlFaro", S, ("Cubierta transparente.", "Protege el faro del agua y el polvo.", "Va al frente del faro."), [f"anilloFaro{suf}"], args=(1,), pos=p(175), tipo="lenteFaro", **m, **EC)
    pieza(f"aroFaro{suf}", f"Aro del faro {d}", "jlFaro", S, ("Marco negro redondo.", "Sujeta y adorna el faro.", "Va alrededor del lente."), [f"lenteFaro{suf}"], args=(2,), pos=p(175.4), giro=(0, -s * 9, 0), tipo="aroFaro", sujeta="4 tornillos", **m, **EC)
    forma(f"niebla{suf}", f"Luz antiniebla LED {a}", [["torno", "lente", [[5.6, 0], [4.4, 1], [0, 1.4]], [0, 0, 0], "x"], ["torno", "cromo", [[2, -0.6], [1.6, -2], [0, -2.2]], [0, 2, 0], "x"], ["torno", "cromo", [[2, -0.6], [1.6, -2], [0, -2.2]], [0, -2, 0], "x"], ["torno", "negro", [[5.9, 0], [5.6, -3], [2, -5], [0, -5]], [0, 0, 0], "x"], ["torno", "negroMate", [[5.4, -2.4], [0, -2.4]], [0, 0, 0], "x"]], S, ("Lámpara redonda con dos LED.", "Alumbra el suelo cerca del vehículo cuando hay niebla.", "Va en la defensa delantera."), ["defensaDel"], pos=(193.6, 55.2, s * 51), giro=(0, -s * 9, 0), tipo="niebla", sujeta="3 tornillos", **m, **EC)
for parte, clave, nom, gen, info, ap in ((0, "baseLuzAleta", "Base de la luz de la aleta", "a", ("Caja negra con conector.", "Sostiene las luces.", "Va al frente de la aleta delantera."), "aletaDel*"), (1, "luzDiurna", "Luz diurna de la aleta", "a", ("Dos barras de luz blanca LED.", "Hace visible el vehículo de día.", "Va al frente de la aleta."), "baseLuzAleta*"), (2, "direccional", "Luz direccional delantera", "a", ("Lámpara ámbar LED.", "Avisa los cambios de dirección.", "Va entre las dos barras de luz diurna."), "baseLuzAleta*")):
    par(clave, nom, "jlLuzAleta", S, info, [ap], args=(parte,), genero=gen, sujeta="2 tornillos" if not parte else None, mira=FRENTE, **EC)
par("lateral", "Luz lateral", "jlLateral", S, ("Lámpara ámbar pequeña.", "Hace visible el vehículo de lado.", "Va en el canto de la aleta delantera."), ["aletaDel*"], genero="a", sujeta="1 grapa", **EC)
S = "Luces traseras"
for parte, clave, nom, info in ((0, "baseLuzTras", "Base del farol trasero", ("Caja negra con conectores y sensor de punto ciego.", "Sostiene los lentes y las placas de LED.", "Va en la esquina trasera.")), (1, "lenteRojo", "Lente rojo del farol trasero", ("Plástico rojo con un anillo de luz.", "Muestra la luz de posición, de freno y la direccional.", "Va en todo el borde del farol.")), (2, "lenteReversa", "Lente blanco del farol trasero", ("Plástico blanco.", "Deja pasar la luz de reversa.", "Va en la parte baja del farol."))):
    par(clave, nom, "jlLuzTras", S, info, ["costado*"] if not parte else ["baseLuzTras*"], args=(parte,), sujeta="4 tornillos" if not parte else None, mira=ATRAS, **EC)
forma("tercerStop", "Tercera luz de freno", [["caja", "negroBrillante", [4, 5, 20], [0, 0, 0], 1.2], ["caja", "ledRojo", [1, 3, 17.6], [-2, 0, 0], 0.4]], S, ("Lámpara roja LED en un brazo.", "Hace visible el frenado por encima de la llanta de repuesto.", "Va en el soporte de la llanta."), ["soporteRepuesto"], pos=(-254, 158, 0), sujeta="2 tornillos", puerta="porton", mira=ATRAS, **EC)
forma("luzPlaca", "Luz de la placa", [["caja", "negro", [4, 1.6, 7], [0, 0, 0], 0.5], ["caja", "luzCabina", [2.4, 0.5, 5], [-0.6, -0.8, 0], 0.2]], S, ("Lámpara LED pequeña.", "Alumbra la placa.", "Va arriba de la placa."), ["defensaTras"], pos=(-257.8, 64.8, -42), sujeta="2 tornillos", mira=ATRAS, **EC)

# ---------- Energia ----------
S = "Energía"
heredar("bandejaBateria", "cableNegativo", cambios={"bateria": {"definicion": "Batería sellada de 12 voltios y 700 amperios de arranque."}})
forma("bateriaAux", "Batería auxiliar", [["caja", "negro", [15, 13, 8.7], [0, 0, 0], 0.7], ["caja", "plastico", [15.2, 1.6, 8.9], [0, 6, 0], 0.4], ["y", "acero", 0.8, 1.4, [5, 7.4, 0]], ["y", "acero", 0.8, 1.4, [-5, 7.4, 0]]], S, ("Batería pequeña.", "Alimenta luces y radio mientras el motor se apaga solo en los semáforos.", "Va debajo del módulo de potencia."), ["faldonDer"], pos=(132, 80, 44), sujeta="1 correa", mira=ARRIBA, **E)

# ---------- Computadoras ----------
heredar("ecu", "moduloTransf")
S = "Computadoras"
for clave, nom, uso, donde, med, p, g, ap, mira in (
    ("moduloDireccionE", "Computadora de los ejes y la barra", "Manda los bloqueos de los dos ejes y el desconector de la barra estabilizadora.", "Va bajo la consola.", (10, 3, 8), (16, 77.6, 0), (0, 0, 0), "piso", ARRIBA),
    ("moduloRadio", "Computadora del sistema Uconnect", "Procesa la pantalla, el teléfono y la conexión a internet.", "Va detrás del tablero, a la derecha.", (16, 5, 18), (60, 101, 38), (0, 0, 0), "vigaTablero", TAB)):
    pieza(clave, nom, "sfModulo", S, ("Caja metálica con circuitos.", uso, donde), [ap], args=(*med, 60), pos=p, giro=g, sujeta="pernos", mira=mira, **E)

# ---------- Camaras y sensores ----------
S = "Cámaras y sensores"
forma("camaraFrontal", "Cámara del parabrisas", [["caja", "negro", [6, 4, 11], [0, 0, 0], 1], ["x", "lente", 1, 1, [3.2, 0.4, 0]], ["caja", "negroMate", [4, 1, 7], [2.4, -1.6, 0], 0.3]], S, ("Cámara con procesador.", "Ve los vehículos y peatones de adelante para avisar o frenar.", "Va arriba del parabrisas, detrás del espejo."), ["parabrisas"], pos=(27, 165.4, 0), giro=(0, 0, -20), mira=TAB, **E)
forma("camaraTrail", "Cámara delantera de terreno", [["caja", "negro", [3, 3, 4], [0, 0, 0], 0.7], ["x", "lente", 0.9, 0.6, [1.7, 0, 0]]], S, ("Cámara pequeña con boquilla de lavado.", "Muestra en la pantalla lo que hay justo delante, para no golpear rocas.", "Va en la ranura central de la parrilla."), ["insertoParrilla"], pos=(178.6, 80.6, 0), sujeta="2 tornillos", mira=FRENTE, **EC)
forma("camaraReversa", "Cámara de reversa", [["x", "negroBrillante", 3.4, 3], ["x", "lente", 1, 0.5, [-1.7, 0, 0]], ["aro", "negro", 1.4, 0.3, [-1.5, 0, 0], "x"]], S, ("Cámara de ángulo ancho.", "Muestra en la pantalla lo que hay detrás.", "Va al centro de la llanta de repuesto."), ["rinRepuesto"], pos=(-271, 110, 0), sujeta="2 tornillos", puerta="porton", mira=ATRAS, **EC)
par("sensorParqueo", "Sensor de estacionamiento", [["x", "negro", 1.2, 2.4], ["x", "negroMate", 0.9, 0.3, [-1.3, 0, 0]]], S, ("Sensor de ultrasonido.", "Mide la distancia a lo que hay detrás y avisa con un sonido.", "Va en la defensa trasera."), ["defensaTras"], pos=(-257, 57.6, 20), igual=True, sujeta="1 grapa", mira=ATRAS, **EC)
S = "Sensores y bocina"
heredar("sensorChoqueDer", "sensorPresion4", cambios={
    "sensorTempExt": {"pos": (171, 74, -30)}, **{f"sensorPresion{i + 1}": {"pos": lambda p: [p["pos"][0] - 1.2, 40, p["pos"][2]]} for i in range(4)},
})

# ---------- Limpiadores ----------
heredar("motorLimpia", "mangueraLimpia", sin=("plumilla1", "plumilla2"))
S = "Limpiadores"
for i, (z, nom) in enumerate(((-40, "del conductor"), (14, "del acompañante"))):
    pieza(f"plumilla{i + 1}", f"Limpiador {nom}", "jlPlumilla", S, ("Brazo con resorte y hule.", "Barre el agua del parabrisas.", "Va al pie del parabrisas."), ["motorLimpia", "parabrisas"], args=(z,), sujeta="1 tuerca", mira=FRENTE, **EC)

# ---------- Sonido ----------
S = "Sonido"
pieza("antena", "Antena dentro del parabrisas", "jlAntena", S, ("Hilos muy finos con un amplificador.", "Recibe la señal de radio sin una varilla que se enganche en las ramas.", "Va dentro del vidrio, arriba a la derecha."), ["parabrisas"], mira=FRENTE, **EC)
heredar("subwoofer", "subwoofer")

# ---------- Cableado ----------
S = "Cableado"
heredar("arnesFrente", "arnesPuertaIzq", cambios={
    "arnesMotor": {"clave": "arnesComputadora", "tipo": "arnesComputadora"},   # el motor tiene su propio arnesMotor
    "arnesFrente": {"args": [[[142, 88, 52], [158, 80, 55], [166, 74, 50], [169, 68, 30], [169, 68, -30], [166, 74, -50], [158, 82, -55], [126, 82, -52]],
                             [[[166, 74, 50], [165, 84, 46], [164, 90, 41]], [[166, 74, -50], [165, 84, -46], [164, 90, -41]], [[169, 68, 30], [181, 58, 44], [187, 55, 50]], [[169, 68, -30], [181, 58, -44], [187, 55, -50]], [[158, 80, 55], [164, 90, 66], [166, 95, 78]], [[158, 82, -55], [164, 90, -66], [166, 95, -78]]]],
                    "uso": "Alimenta faros, luces de las aletas, bocinas, sensores y luces antiniebla."},
    "arnesPorton": {"args": lambda p: [p["args"][0], [p["args"][1][0], [[-233.5, 98, 10], [-242, 112, 3], [-252, 132, 1.6], [-252, 155, 1.6]], [[-242, 112, 3], [-256, 110, 1], [-263, 110, 0]]]], "uso": "Alimenta la cámara de reversa, la tercera luz de freno y la cerradura."},
}, mover=lambda x: x if x >= -20 else round(x - LARGO, 2) if x <= -60 else round(-20 - (-20 - x) * 98.5 / 40, 2))
for suf, s in LADOS:
    pieza(f"arnesPuertaTras{suf}", f"Cableado de la puerta trasera {'derecha' if s > 0 else 'izquierda'}", "sfCableado", S, ("Mazo de cables con conectores.", "Alimenta el vidrio eléctrico y el seguro.", "Va dentro de la puerta trasera."), [f"puertaTras{suf}"], args=([[-52, 92, s * 70], [-62, 88, s * 72], [-78, 84, s * 72.6], [-100, 92, s * 72.6], [-113, 96, s * 72]], [[[-78, 84, s * 72.6], [-78, 76, s * 72]]]), sujeta="grapas", puerta=f"tras{suf}", mira=(0.35, 0.35, s), **E)
