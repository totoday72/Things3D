"""Luces, bateria, computadoras, sensores, limpiadores, sonido y cableado."""
from ._corvette import ARRIBA, ATRAS, DEBAJO, FRENTE, LADOS, cable, forma, par, pieza, varias

E = {"grupos": "electrico"}
EC = {"grupos": ("electrico", "carroceria")}
HACIA_TABLERO = (-1, 0.6, 0.3)


def foco(tono="blancoLente", eje="x"):
    """Bombillo pequeño con su portalamparas."""
    return [[eje, "plastico", 1.3, 2], [eje, tono, 0.9, 2.4, {"x": [2, 0, 0], "z": [0, 0, 2]}[eje]]]


# ---------- Luces ----------
S = "Luces delanteras"
FB = ("Bombillo de vidrio con filamento.",)
par("faro", "Faro escamoteable", "cvFaro", S, ("Faro rectangular con reflector.", "Alumbra el camino. Sube al encender las luces.", "Va dentro de la tapa que gira."), ["marcoFaro*"], sujeta="4 tornillos", puerta="faro*", mira=FRENTE, **EC)
par("focoFaro", "Bombillo del faro", "cvForma", S, (*FB, "Da la luz baja y la luz alta.", "Va detrás del reflector."), ["faro*"], args=([["x", "plastico", 1.5, 2.4], ["x", "blancoLente", 0.8, 3, [2.4, 0, 0]]], {}), pos=(166.4, 58, 52), giro=(0, 0, -42), sujeta="1 seguro", puerta="faro*", mira=FRENTE, **E)
par("motorFaro", "Motor del faro", "cvMotorFaro", S, ("Motor eléctrico con engranes y una perilla.", "Sube y baja el faro. La perilla permite moverlo a mano.", "Va junto al faro."), ["marcoFaro*"], sujeta="3 pernos", mira=FRENTE, **E)
par("luzPosicion", "Luz direccional y de posición", "cvLuzPosicion", S, ("Lámpara con mica clara y ámbar.", "Avisa los giros y marca el ancho del vehículo.", "Va en la esquina de la nariz."), ["defensaDel"], genero="a", sujeta="tornillos", mira=FRENTE, **EC)
par("focoDir", "Bombillo direccional", foco("ambarLente"), S, (*FB, "Avisa los giros.", "Va detrás de la lámpara de esquina."), ["luzPosicion*"], pos=(186, 40, 57), sujeta="portalámparas", mira=FRENTE, igual=True, **E)
par("antiniebla", "Faro antiniebla", "cvAntiniebla", S, ("Faro pequeño.", "Alumbra bajo la niebla.", "Va en la toma baja de la nariz."), ["defensaDel"], sujeta="2 tornillos", mira=FRENTE, **EC)
par("luzLateralDel", "Luz lateral delantera", "cvLuzLateral", S, ("Lámpara ámbar.", "Hace visible el costado de noche.", "Va en el costado de la nariz."), ["defensaDel"], args=(False,), genero="a", sujeta="1 seguro", **EC)
S = "Luces traseras"
for i, (nom, uso) in enumerate((("exterior", "Señala giro, frenado y posición."), ("interior", "Señala frenado y posición."))):
    par(f"farol{i + 1}", f"Farol {nom}", "cvFarol", S, ("Farol redondo rojo, típico del Corvette.", uso, "Va en la cola. Son cuatro en total."), ["defensaTras"], args=(i,), sujeta="2 tornillos", mira=ATRAS, **EC)
    par(f"focoFarol{i + 1}", f"Bombillo del farol {nom}", foco("rojoLente"), S, (*FB, uso, "Va detrás del farol."), [f"farol{i + 1}*"], pos=(-208 + 6 * (1 - i), 58, 62 - 17 * i), sujeta="portalámparas", mira=(1, 0.3, 0.3), igual=True, **E)
par("reversa", "Luz de reversa", "cvReversa", S, ("Lámpara blanca.", "Alumbra al retroceder.", "Va abajo, junto a las puntas del escape."), ["defensaTras"], genero="a", sujeta="tornillos", mira=ATRAS, **EC)
par("luzLateralTras", "Luz lateral trasera", "cvLuzLateral", S, ("Lámpara roja.", "Hace visible el costado de noche.", "Va en el costado de la cola."), ["defensaTras"], args=(True,), genero="a", sujeta="1 seguro", **EC)
pieza("tercerStop", "Tercera luz de freno", "cvTercerStop", S, ("Lámpara roja angosta.", "Hace visible el frenado desde más lejos.", "Va arriba de la cola, al centro."), ["defensaTras"], sujeta="2 tornillos", mira=ATRAS, **EC)
varias("luzPlaca", "Luz de la placa", [["caja", "plastico", [2, 1.2, 4], [0, 0, 0], 0.3], ["caja", "luzCabina", [1.4, 0.5, 3], [0, -0.7, 0], 0.2]], S, ("Lámpara pequeña.", "Alumbra la placa.", "Va arriba de la placa."), [(-218, 71.4, 8), (-218, 71.4, -8)], ["nicho"], mira=ATRAS, **EC)
S = "Luces interiores"
par("luzPuerta", "Luz de cortesía de la puerta", [["caja", "plastico", [6, 1.4, 2.6], [0, 0, 0], 0.4], ["caja", "luzCabina", [5, 0.6, 2], [0, -0.7, 0], 0.2]], S, ("Lámpara pequeña.", "Alumbra el piso al abrir la puerta.", "Va abajo del tapizado de la puerta."), ["forroPuerta*"], genero="a", pos=(-30, 31, 75), igual=True, puerta="puerta*", **E)
forma("luzMapa", "Luces de lectura", [["caja", "interior", [7, 2, 14], [0, 0, 0], 0.8], ["caja", "luzCabina", [4, 0.6, 4.4], [0, -1, 3.4], 0.3], ["caja", "luzCabina", [4, 0.6, 4.4], [0, -1, -3.4], 0.3]], S, ("Dos lámparas con botón.", "Alumbran la cabina.", "Van arriba del espejo."), ["marcoParabrisas"], pos=(2, 112, 0), mira=(-0.4, -0.7, 0.4), grupos=("electrico", "interior"))
varias("luzCarga", "Luz del área de carga", [["caja", "plastico", [6, 3, 1.2], [0, 0, 0], 0.4], ["caja", "luzCabina", [4.6, 2, 0.6], [0, 0, 0.6], 0.2]], S, ("Lámpara pequeña.", "Alumbra el equipaje al abrir la luneta.", "Va en el tapizado lateral."), [(-150, 82, 53), (-150, 82, -53)], lambda i: ["forroTraseroDer" if i == 0 else "forroTraseroIzq"], giros=[(0, 180, 0), (0, 0, 0)], mira=ATRAS, **E)

# ---------- Energia ----------
S = "Energía"
XB, ZB = 97, 47
forma("bandejaBateria", "Bandeja de la batería", [["caja", "plastico", [20, 1.4, 27], [0, 0, 0], 0.5], ["caja", "chasis", [10, 5, 14], [0, -3, 0], 0.5]], S, ("Base plástica.", "Sostiene la batería. Debajo van dos computadoras.", "Va atrás del compartimiento del motor, del lado derecho."), ["cortafuego", "rielDer"], pos=(XB, 47, ZB), sujeta="3 pernos", mira=ARRIBA, **E)
pieza("bateria", "Batería", "sfBateria", S, ("Batería de 12 voltios.", "Arranca el motor y alimenta el vehículo.", "Va en su bandeja."), ["bandejaBateria"], pos=(XB, 47.8, ZB), giro=(0, 90, 0), mira=ARRIBA, **E)
forma("sujetaBateria", "Sujetador de la batería", [["caja", "zinc", [3, 3, 5], [0, 0, 0], 0.4], ["perno", "zinc", [0, 1.5, 0], "+y", 0.8]], S, ("Cuña de acero.", "Evita que la batería se mueva.", "Va al pie de la batería."), ["bateria"], pos=(XB + 10.4, 49, ZB), sujeta="1 perno", mira=ARRIBA, **E)
pieza("cajaFusiblesMotor", "Centro eléctrico del motor", "sfCajaFusibles", S, ("Caja con fusibles y relevadores.", "Protege los circuitos: si hay demasiada corriente, el fusible se corta.", "Va delante de la batería."), ["pasoRuedaDelDer"], args=(14, 12, 8, 20), pos=(114, 63, 48), sujeta="pernos", mira=ARRIBA, **E)
forma("tapaFusiblesMotor", "Tapa del centro eléctrico", [["caja", "plastico", [14.6, 4, 12.6], [0, 0, 0], 0.9]], S, ("Tapa con el mapa de fusibles por dentro.", "Protege del agua.", "Va sobre la caja."), ["cajaFusiblesMotor"], pos=(114, 69, 48), tapa=["cajaFusiblesMotor"], mira=ARRIBA, **E)
pieza("cajaFusiblesInt", "Centro eléctrico interior", "sfCajaFusibles", S, ("Caja con fusibles de la cabina.", "Protege luces, radio, vidrios y otros circuitos.", "Va en el piso, a los pies del acompañante."), ["alfombraDer"], args=(16, 13, 6, 28), pos=(66, 26, 44), giro=(0, 0, 50), sujeta="3 tuercas", mira=HACIA_TABLERO, **E)
cable("cablePositivo", "Cable positivo de la batería", "cableGrueso", S, [[92, 68, 40], [98, 72, 32], [102, 60, 30], [100, 40, 24], [98, 28, 17]], ("Cable de cobre grueso.", "Lleva corriente al motor de arranque y a los fusibles.", "Sale del borne rojo."), ["bateria", "cajaFusiblesMotor"], "electrico", mira=ARRIBA)
cable("cableNegativo", "Cable de tierra de la batería", "tierra", S, [[92, 68, 54], [88, 70, 58], [90, 54, 60], [96, 36, 58]], ("Cable de cobre grueso.", "Une la batería con el chasis.", "Sale del borne negro."), ["bateria"], "electrico", mira=ARRIBA)

# ---------- Computadoras ----------
S = "Computadoras"
M = ("Caja con circuitos.",)
for clave, nom, uso, donde, med, p, ap in (
    ("pcm", "Computadora del motor (PCM)", "Calcula la gasolina y la chispa según los sensores.", "Va bajo la batería.", (16, 4, 13), (98, 39.6, 50), "bandejaBateria"),
    ("tac", "Computadora del acelerador (TAC)", "Mueve la mariposa según el pedal y vigila que no falle.", "Va bajo la batería, junto a la del motor.", (11, 3, 9), (98, 33.4, 50), "bandejaBateria"),
    ("bcm", "Computadora de la carrocería (BCM)", "Maneja luces, seguros, alarma y avisos.", "Va a los pies del acompañante.", (13, 3.4, 15), (54, 20.6, 40), "alfombraDer"),
    ("sdm", "Computadora de las bolsas de aire (SDM)", "Mide el golpe y ordena inflar las bolsas.", "Va detrás del centro del tablero.", (10, 3.4, 9), (60, 57, 2), "torpedo"),
    ("rfa", "Receptor del control remoto (RFA)", "Escucha el control y los sensores de las llantas.", "Va detrás del tablero, del lado derecho.", (8, 3, 7), (62, 66, 52), "torpedo"),
    ("scm", "Computadora del asiento (SCM)", "Recuerda la posición del asiento, los espejos y el radio.", "Va bajo el asiento del acompañante.", (12, 3, 10), (-14, 20.6, 38.5), "alfombraDer"),
    ("esc", "Computadora de la suspensión", "Ajusta la dureza de los amortiguadores en los autos con esa opción.", "Va en el pozo trasero izquierdo.", (11, 3, 11), (-184, 58.6, -36), "pisoCarga")):
    pieza(clave, nom, "sfModulo", S, (*M, uso, donde), [ap], args=(*med, 60), pos=p, sujeta="pernos", mira=HACIA_TABLERO if 0 < p[0] < 80 else ARRIBA, **E)
par("moduloPuerta", "Computadora de la puerta", [["caja", "negro", [12, 9, 2.4], [0, 0, 0], 0.5], ["caja", "blanco", [6, 2, 1.4], [0, -4.6, 0], 0.2]], S, (*M, "Maneja el vidrio, el seguro y el espejo de su lado.", "Va dentro de la puerta."), ["puerta*"], genero="a", pos=(30, 56, 77), sujeta="3 tornillos", puerta="puerta*", **E)

# ---------- Sensores y bocinas ----------
S = "Sensores y bocina"
varias("bocina", "Bocina", "sfBocina", S, ("Bocina eléctrica de disco.", "Avisa con sonido. Una es aguda y la otra grave.", "Va detrás de la nariz."), [(200, 32, -34), (200, 32, -46)], ["soporteRadiador"], sujeta="1 perno", mira=FRENTE, **E)
forma("sensorChoque", "Sensor de choque delantero", [["caja", "negro", [5, 4, 4], [0, 0, 0], 0.6], ["caja", "zinc", [1, 7, 3], [-3, 0, 0], 0.2]], S, ("Sensor de golpe.", "Avisa a la computadora de las bolsas de aire.", "Va al frente, en el soporte del radiador."), ["soporteRadiador"], pos=(199, 57, 14), sujeta="2 pernos", mira=FRENTE, **E)
forma("sensorTempExt", "Sensor de temperatura exterior", [["x", "negro", 1, 3], ["x", "laton", 0.5, 1.6, [2, 0, 0]]], S, ("Sensor pequeño.", "Mide la temperatura de afuera.", "Va delante del radiador."), ["soporteRadiador"], pos=(202, 24, 8), mira=FRENTE, **E)
forma("sensorVolante", "Sensor de giro del volante", [["torno", "negro", [[2.4, -0.8], [4.4, -0.8], [4.4, 0.8], [2.4, 0.8], [2.4, -0.8]], [0, 0, 0], "x"], ["caja", "negro", [1.6, 3, 3], [0, -5, 0], 0.4]], S, ("Anillo con sensor.", "Dice cuánto gira el volante para ajustar la asistencia.", "Va en la columna."), ["columna"], pos=(64, 56, -36), giro=(0, 0, -23), mira=HACIA_TABLERO, **E)
for clave, nom, z, ped, uso in (("interruptorFreno", "Interruptor de la luz de freno", -36, "pedalFreno", "Enciende las luces de freno al pisar el pedal."), ("interruptorEmb", "Interruptor del embrague", -49, "pedalEmbrague", "Permite encender el motor solo con el embrague pisado.")):
    forma(clave, nom, [["x", "negro", 1.2, 5], ["x", "blanco", 0.5, 2, [-3, 0, 0]]], S, ("Interruptor de botón.", uso, "Va junto al pedal."), [ped], pos=(80, 47, z), mira=HACIA_TABLERO, sujeta="1 tuerca", **E)
forma("sirena", "Sirena de la alarma", [["z", "negroMate", 3, 4], ["torno", "negroMate", [[3, 2], [4.4, 5], [4.2, 5], [2.8, 2.2]]]], S, ("Bocina electrónica.", "Suena si alguien fuerza el vehículo.", "Va atrás, bajo el área de carga."), ["rielDer"], pos=(-180, 40, 46), sujeta="1 perno", mira=DEBAJO, **E)

# ---------- Limpiadores ----------
S = "Limpiadores"
pieza("motorLimpia", "Motor y varillaje de los limpiadores", "sfMotorLimpia", S, ("Motor eléctrico con barras articuladas.", "Mueve los dos limpiadores al mismo tiempo.", "Va bajo la rejilla del parabrisas."), ["cortafuego"], pos=(82, 74, -4), sujeta="pernos", mira=ARRIBA, **E)
for i, (z, largo, nom) in enumerate(((-50, 56, "del conductor"), (-2, 50, "del acompañante"))):
    pieza(f"plumilla{i + 1}", f"Limpiador {nom}", "cvPlumilla", S, ("Brazo con resorte y hule.", "Barre el agua del parabrisas.", "Va al pie del parabrisas."), ["motorLimpia", "parabrisas", "toldilla"], args=(z, largo, 1), sujeta="1 tuerca", mira=FRENTE, **EC)
forma("depositoLimpia", "Depósito de agua de los limpiadores", [["caja", "tanqueC", [16, 14, 8], [0, 0, 0], 2.2], ["tubo", "tanqueC", [[-4, 6, 0], [-6, 12, 0], [-8, 17, 0]], 1.8], ["y", "azul", 2.3, 1.4, [-8, 17.6, 0]], ["z", "negro", 1.4, 4, [-3, -4, -5]]], S, ("Depósito plástico con bomba eléctrica.", "Guarda el agua para limpiar el vidrio.", "Va del lado izquierdo, delante de la rueda."), ["rielIzq"], pos=(166, 32, -46), sujeta="2 pernos", mira=FRENTE, **E)
cable("mangueraLimpia", "Manguera de los limpiadores", "manguera", S, [[163, 28, -51], [150, 58, -56], [120, 64, -58], [96, 72, -50], [80, 78, -30], [80, 80, 10]], ("Manguera delgada.", "Lleva el agua a las boquillas.", "Va por el borde del compartimiento del motor."), ["depositoLimpia"], "electrico", mira=ARRIBA)

# ---------- Sonido ----------
S = "Sonido Bose"


def parlante(r):
    return [["torno", "negroMate", [[r, 0], [r, 0.6], [r * 0.62, 3.6], [r * 0.45, 4.6]]], ["torno", "grafito", [[r - 1, 0.1], [r * 0.3, 2.1]]], ["z", "grafito", r * 0.3, 1, [0, 0, 1.5]], ["aro", "hule", r - 0.8, 0.34, [0, 0, 0]], ["z", "chasis", r * 0.46, 2.3, [0, 0, 5.6]]]


par("parlanteDel", "Parlante de la puerta", "cvForma", S, ("Parlante con amplificador propio.", "Reproduce los sonidos medios y graves.", "Va en la parte baja de la puerta."), ["puerta*"], args=(parlante(7.6), {}), pos=(36, 45, 73.4), sujeta="tornillos", puerta="puerta*", **E)
par("parlanteTras", "Parlante trasero", "cvForma", S, ("Parlante de 13 cm.", "Reproduce el sonido de la radio.", "Va detrás de los asientos, a un lado."), ["pisoCarga", "forroTrasero*"], args=(parlante(5.6), {}), pos=(-100, 78, 52), sujeta="tornillos", **E)
forma("cambiador", "Cambiador de discos", [["caja", "negro", [26, 9, 20], [0, 0, 0], 0.6], ["caja", "negroPiano", [0.6, 6, 16], [13, 0.4, 0], 0.2]], S, ("Caja para doce discos compactos.", "Cambia de disco solo.", "Va en el pozo trasero derecho."), ["pisoCarga"], pos=(-189, 56, 33), sujeta="4 tornillos", mira=ATRAS, **E)
pieza("antena", "Antena eléctrica", "cvAntena", S, ("Varilla que sube y baja con un motor.", "Recibe la señal de radio.", "Va atrás, del lado izquierdo."), ["aletaIzq"], sujeta="1 tuerca", mira=ARRIBA, **EC)
forma("motorAntena", "Motor de la antena", [["y", "negro", 1.8, 26, [0, -13, 0]], ["z", "negro", 5, 3, [0, -20, 0]], ["z", "negro", 2, 5, [0, -20, 4]]], S, ("Motor con un cable enrollado.", "Sube la antena al encender el radio.", "Va dentro del panel trasero."), ["antena"], pos=(-178, 80, -60), sujeta="1 perno", mira=(-0.4, 0.4, -1), **E)

# ---------- Cableado ----------
S = "Cableado"
H = ("Mazo de cables con conectores.",)


def arnes(clave, nombre, puntos, ramales, uso, donde, apoyos, **o):
    pieza(clave, nombre, "sfCableado", S, (*H, uso, donde), apoyos, args=(puntos, ramales), sujeta="grapas", **{**E, **o})


arnes("arnesFrente", "Cableado del frente", [[114, 62, 54], [140, 62, 58], [164, 56, 58], [184, 48, 44], [190, 55, 30], [190, 55, -30], [184, 48, -44], [164, 46, -56]],
      [[[164, 56, 58], [165, 50, 52]], [[164, 46, -56], [165, 49, -52]], [[184, 48, 44], [186, 42, 54]], [[184, 48, -44], [186, 42, -54]], [[190, 55, 6], [182, 46, 14]], [[190, 55, -30], [199, 38, -34]]],
      "Alimenta los faros, sus motores, las bocinas y los ventiladores.", "Va del centro eléctrico a las dos esquinas del frente.", ["cajaFusiblesMotor", "soporteRadiador"], mira=ARRIBA)
arnes("arnesMotor", "Cableado del motor", [[100, 44, 46], [92, 58, 34], [94, 74, 16], [100, 76, 0], [118, 73, 1], [134, 72, 2]],
      [[[94, 74, 16], [104, 70, 19], [130, 70, 19]], [[100, 76, 0], [104, 70, -19], [130, 70, -19]], [[94, 74, 16], [92, 60, 6]], [[134, 72, 2], [141, 70, 6]]],
      "Une la computadora con los inyectores, las bobinas y los sensores del motor.", "Va por detrás y a los lados del múltiple.", ["pcm", "cajaFusiblesMotor"], mira=ARRIBA)
arnes("arnesTablero", "Cableado del tablero", [[64, 60, -58], [62, 76, -50], [60, 78, -30], [60, 74, 0], [62, 74, 30], [64, 62, 56], [66, 34, 46]],
      [[[60, 78, -30], [55, 82, -36]], [[60, 74, 0], [55, 76, 2]], [[60, 74, 0], [58, 60, 2]], [[60, 78, -30], [48, 70, -34]], [[62, 74, 30], [60, 76, 38]]],
      "Conecta instrumentos, radio, mandos y computadoras.", "Va detrás del tablero.", ["cajaFusiblesInt", "torpedo"], mira=HACIA_TABLERO)
arnes("arnesPiso", "Cableado del piso", [[64, 27, 50], [40, 18.6, 58], [-40, 18.6, 58], [-62, 30, 54], [-80, 62, 48], [-130, 66, 46], [-176, 62, 44], [-196, 60, 40], [-198, 60, -40]],
      [[[-198, 60, 40], [-204, 58, 58]], [[-198, 60, -40], [-204, 58, -58]], [[-80, 62, 48], [-81, 59, 34]], [[-198, 60, 0], [-206, 68, 2]], [[-198, 60, 24], [-204, 34, 32]], [[-40, 18.6, 58], [-16, 20, 46]]],
      "Lleva corriente a las luces traseras, las bombas de gasolina y el ABS.", "Va por el estribo derecho hasta la cola.", ["cajaFusiblesInt", "pisoCarga"], mira=ARRIBA)
arnes("arnesCaja", "Cableado de la caja y el diferencial", [[84, 44, 8], [60, 43, 9], [-20, 42, 9], [-70, 46, 10], [-130, 50, 10], [-168, 54, -14]], [[[-130, 50, 10], [-134, 44, 12]], [[-70, 46, 10], [-90, 46, 4]]],
      "Conecta los sensores de la caja, el solenoide de salto y el ABS.", "Va por el túnel.", ["tunel", "abs"], mira=DEBAJO)
for suf, s in LADOS:
    arnes(f"arnesPuerta{suf}", f"Cableado de la puerta {'derecha' if s > 0 else 'izquierda'}", [[57, 50, s * 72], [50, 52, s * 77], [30, 60, s * 77.6], [0, 62, s * 77.6], [-44, 58, s * 78.6]], [[[30, 60, s * 77.6], [36, 50, s * 77]], [[0, 62, s * 77.6], [-2, 46, s * 77]], [[50, 52, s * 77], [52, 76, s * 80]]],
          "Alimenta el vidrio, el seguro, el espejo y el parlante.", "Va dentro de la puerta.", [f"puerta{suf}", f"moduloPuerta{suf}"], puerta=f"puerta{suf}", mira=(0.35, 0.35, s))
