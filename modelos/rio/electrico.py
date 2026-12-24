"""Luces, bateria, computadoras, sensores, limpiadores, sonido y cableado."""
from ._rio import ARRIBA, ATRAS, FRENTE, LADOS, cable, forma, par, pieza, varias

E = {"grupos": "electrico"}
EC = {"grupos": ("electrico", "carroceria")}
HACIA_TABLERO = (-1, 0.6, 0.3)

# ---------- Luces ----------
S = "Luces delanteras"
FB = ("Bombillo de vidrio con filamento.",)
par("faro", "Faro delantero", "krFaro", S, ("Carcasa alargada con un reflector grande y un marco claro.", "Alumbra el camino y lleva la direccional.", "Va entre la parrilla y el guardabarros."), ["soporteRadiador"], sujeta="tornillos", mira=FRENTE, **EC)
par("focoPrincipal", "Bombillo principal del faro", "krFoco", S, (*FB, "Da la luz baja y la luz alta con dos filamentos.", "Va al centro del reflector grande."), ["faro*"], args=(False, 59, 74, 9.4, "claro"), sujeta="1 resorte", mira=FRENTE, **E)
par("focoDir", "Bombillo direccional delantero", "krFoco", S, (*FB, "Avisa los giros.", "Va en la punta interior del faro."), ["faro*"], args=(False, 45.6, 70, 6.4, "ambar"), sujeta="portalámparas", mira=FRENTE, **E)
par("focoPosicion", "Bombillo de posición", "krFoco", S, (*FB, "Marca el ancho del auto de noche.", "Va en la parte exterior del faro."), ["faro*"], args=(False, 66, 78, 9, "claro"), sujeta="portalámparas", mira=FRENTE, **E)
par("micaFaro", "Mica del faro", "krMicaFaro", S, ("Cubierta transparente de policarbonato.", "Protege los reflectores del agua y las piedras.", "Va al frente del faro."), ["faro*"], genero="a", mira=FRENTE, **EC)
par("antiniebla", "Faro antiniebla", "krAntiniebla", S, ("Faro redondo con aro cromado.", "Alumbra bajo la niebla.", "Va en la esquina de la defensa."), ["biselNiebla*"], sujeta="tornillos", mira=FRENTE, **EC)
S = "Luces traseras"
par("farolTras", "Farol trasero", "krFarolTras", S, ("Farol rojo con franja blanca que rodea la esquina.", "Señala frenado, giro y posición.", "Va en la esquina trasera, sobre la defensa."), ["costado*"], sujeta="tuercas", mira=ATRAS, **EC)
par("farolCajuela", "Farol de la tapa de la cajuela", "krFarolCajuela", S, ("Continuación roja del farol, con franja blanca.", "Alumbra al retroceder.", "Va en la tapa de la cajuela."), ["cajuela"], sujeta="tuercas", puerta="cajuela", mira=ATRAS, **EC)
par("focoFreno", "Bombillo de freno y posición", "krFoco", S, (*FB, "Se enciende al frenar y con las luces de noche.", "Va detrás del farol trasero."), ["farolTras*"], args=(True, 62, 91, 5.6, "claro"), sujeta="portalámparas", mira=(1, 0.3, 0.3), **E)
par("focoDirTras", "Bombillo direccional trasero", "krFoco", S, (*FB, "Avisa los giros.", "Va detrás del farol trasero."), ["farolTras*"], args=(True, 64, 99, 5.6, "ambar"), sujeta="portalámparas", mira=(1, 0.3, 0.3), **E)
par("focoReversa", "Bombillo de reversa", "krFoco", S, (*FB, "Alumbra al retroceder.", "Va detrás del farol de la tapa."), ["farolCajuela*"], args=(True, 45, 98, 5.4, "claro"), sujeta="portalámparas", puerta="cajuela", mira=(1, 0.3, 0.3), **E)
pieza("tercerStop", "Tercera luz de freno", "krTercerStop", S, ("Caja con luz roja.", "Hace visible el frenado desde más lejos.", "Va en la repisa trasera, pegada a la luneta."), ["bandeja"], sujeta="2 tornillos", mira=ATRAS, **EC)
varias("luzPlaca", "Luz de la placa", [["caja", "plastico", [2.4, 1.4, 5], [0, 0, 0], 0.4], ["caja", "luzCabina", [1.6, 0.6, 3.4], [0, -0.8, 0], 0.2]], S, ("Lámpara pequeña.", "Alumbra la placa.", "Va arriba de la placa, en la defensa."), [(-222.4, 53.4, 9), (-222.4, 53.4, -9)], ["defensaTras"], mira=ATRAS, sujeta="grapa", **EC)
S = "Luces interiores"
for clave, nom, p, ap, med in (("luzMapa", "Luz de lectura delantera", (12, 137, 0), "forroTecho", (12, 18)), ("luzTecho", "Luz central del techo", (-46, 140.4, 0), "forroTecho", (9, 13))):
    forma(clave, nom, [["caja", "techoTela", [med[0], 2, med[1]], [0, 0, 0], 0.8], ["caja", "luzCabina", [med[0] * 0.6, 0.8, med[1] * 0.72], [0, -1, 0], 0.4]], S, ("Lámpara con interruptor.", "Alumbra la cabina.", "Va en el tapizado del techo."), [ap], pos=p, mira=(0.4, -0.7, 0.6), grupos=("electrico", "interior"), sujeta="2 tornillos")
forma("luzCajuela", "Luz de la cajuela", [["caja", "plastico", [6, 1.4, 4], [0, 0, 0], 0.4], ["caja", "luzCabina", [4.4, 0.6, 3], [0, -0.7, 0], 0.2]], S, ("Lámpara pequeña.", "Alumbra la cajuela cuando se abre la tapa.", "Va debajo de la repisa trasera."), ["bandeja"], pos=(-150, 106.6, 14), mira=(-1, -0.4, 0.3), sujeta="a presión", **E)

# ---------- Energia ----------
S = "Energía"
XB, ZB = 164, -51
forma("bandejaBateria", "Bandeja de la batería", [["caja", "plastico", [26, 1.4, 19], [0, 0, 0], 0.5], ["caja", "chasis", [14, 5, 10], [0, -3, 0], 0.5]], S, ("Base plástica con soporte de acero.", "Sostiene la batería.", "Va del lado izquierdo del compartimiento del motor."), ["faldonIzq"], pos=(XB, 56.4, ZB), sujeta="pernos", mira=ARRIBA, **E)
pieza("bateria", "Batería", "sfBateria", S, ("Batería de plomo y ácido de 12 voltios.", "Arranca el motor y alimenta el vehículo.", "Va en su bandeja."), ["bandejaBateria"], pos=(XB, 65.6, ZB), giro=(0, 90, 0), mira=ARRIBA, **E)
forma("sujetaBateria", "Sujetador de la batería", [["caja", "zinc", [2.4, 1, 20], [0, 0, 0], 0.3], ["y", "zinc", 0.4, 18, [0, -8, 9.6]], ["y", "zinc", 0.4, 18, [0, -8, -9.6]]], S, ("Barra con dos varillas.", "Evita que la batería se mueva.", "Cruza por encima de la batería."), ["bateria"], pos=(XB, 75.6, ZB), sujeta="2 tuercas", mira=ARRIBA, **E)
pieza("cajaFusiblesMotor", "Caja de fusibles del motor", "sfCajaFusibles", S, ("Caja con fusibles y relevadores.", "Protege los circuitos: si hay demasiada corriente, el fusible se corta.", "Va junto a la batería."), ["faldonIzq"], args=(16, 13, 8, 24), pos=(142, 75, -52), sujeta="pernos", mira=ARRIBA, **E)
forma("tapaFusiblesMotor", "Tapa de la caja de fusibles", [["caja", "plastico", [16.6, 4, 13.6], [0, 0, 0], 0.9]], S, ("Tapa con el mapa de fusibles por dentro.", "Protege del agua.", "Va sobre la caja."), ["cajaFusiblesMotor"], pos=(142, 81.2, -52), tapa=["cajaFusiblesMotor"], mira=ARRIBA, **E)
pieza("cajaFusiblesInt", "Caja de fusibles interior", "sfCajaFusibles", S, ("Caja con fusibles de la cabina.", "Protege luces, radio, vidrios y otros circuitos.", "Va a la izquierda del tablero, detrás de una tapa."), ["cortafuego"], args=(16, 12, 5, 24), pos=(74, 66, -59), giro=(0, 0, 90), sujeta="2 pernos", mira=HACIA_TABLERO, **E)
cable("cablePositivo", "Cable positivo de la batería", "cableGrueso", S, [[156, 76, -46], [150, 80, -42], [144, 70, -40], [150, 58, -30], [154, 46, -12]], ("Cable de cobre grueso.", "Lleva corriente al motor de arranque y a los fusibles.", "Sale del borne rojo."), ["bateria", "cajaFusiblesMotor"], "electrico", mira=ARRIBA)
cable("cableNegativo", "Cable de tierra de la batería", "tierra", S, [[172, 76, -46], [178, 73, -42], [179, 62, -44], [176, 52, -48]], ("Cable de cobre grueso con sensor de carga.", "Une la batería con la carrocería.", "Sale del borne negro."), ["bateria"], "electrico", mira=ARRIBA)

# ---------- Computadoras ----------
S = "Computadoras"
M = ("Caja con circuitos.",)
for clave, nom, uso, med, p in (("ecu", "Computadora del motor", "Calcula la gasolina y la chispa según los sensores.", (13, 3, 16), (84, 50, 24)), ("moduloAirbag", "Computadora de las bolsas de aire", "Mide el golpe y ordena inflar las bolsas.", (9, 3, 9), (56, 38, 0)), ("bcm", "Módulo de la carrocería", "Controla seguros, luces, alarma y vidrios.", (10, 2.6, 12), (80, 76, -50)), ("moduloLlave", "Módulo de la llave inteligente", "Reconoce la llave y permite encender con el botón.", (8, 2.4, 11), (80, 78, 26))):
    pieza(clave, nom, "sfModulo", S, (*M, uso, "Va detrás del tablero." if p[0] > 70 else "Va sobre el túnel, bajo la consola."), ["cortafuego" if p[0] > 70 else "pisoDel"], args=(*med, 60), pos=p, sujeta="pernos", mira=HACIA_TABLERO, **E)

# ---------- Sensores y bocinas ----------
S = "Sensores y bocina"
for suf, s in LADOS:
    forma(f"sensorChoque{suf}", f"Sensor de choque {'derecho' if s > 0 else 'izquierdo'}", [["caja", "negro", [5, 4, 4], [0, 0, 0], 0.6], ["caja", "zinc", [1, 7, 3], [-3, 0, 0], 0.2]], S, ("Sensor de golpe.", "Avisa a la computadora de las bolsas de aire.", "Va al frente, en el soporte del radiador."), ["soporteRadiador"], pos=(196.4, 62, 40 * s), sujeta="2 pernos", tipo="sensorChoque", cantidad=2, mira=FRENTE, **E)
varias("bocina", "Bocina", "sfBocina", S, ("Bocina eléctrica de disco.", "Avisa con sonido. Una es aguda y la otra grave.", "Va detrás de la parrilla."), [(197.4, 66, 20), (197.4, 66, -20)], ["soporteRadiador"], sujeta="1 perno", mira=FRENTE, **E)
for i, z in enumerate((-58, -21, 21, 58)):
    pieza(f"sensorReversa{i + 1}", f"Sensor de reversa {i + 1}", "krSensorReversa", S, ("Sensor de ultrasonido.", "Mide la distancia a los objetos y avisa con pitidos al retroceder.", "Va en la defensa trasera."), ["defensaTras"], args=(z,), sujeta="a presión", tipo="sensorReversa", cantidad=4, mira=(1, 0.3, 0.3), **E)
forma("camaraReversa", "Cámara de reversa", [["caja", "negro", [3, 2.4, 3], [0, 0, 0], 0.5], ["x", "vidrioOsc", 0.7, 0.8, [-1.7, -0.2, 0]]], S, ("Cámara pequeña.", "Muestra en la pantalla lo que hay detrás.", "Va arriba de la placa."), ["difusor"], pos=(-223.4, 52.6, 0), giro=(0, 0, 20), sujeta="2 tornillos", mira=ATRAS, **EC)
forma("sensorTempExt", "Sensor de temperatura exterior", [["x", "negro", 1, 3], ["x", "laton", 0.5, 1.6, [2, 0, 0]]], S, ("Sensor pequeño.", "Mide la temperatura de afuera.", "Va delante del radiador."), ["soporteRadiador"], pos=(198, 38, 8), mira=FRENTE, **E)
for clave, nom, z, ped, uso in (("interruptorFreno", "Interruptor de la luz de freno", -36, "pedalFreno", "Enciende las luces de freno al pisar el pedal."), ("interruptorEmb", "Interruptor del embrague", -50, "pedalEmbrague", "Permite encender el motor solo con el embrague pisado.")):
    forma(clave, nom, [["x", "negro", 1.2, 5], ["x", "blanco", 0.5, 2, [-3, 0, 0]]], S, ("Interruptor de botón.", uso, "Va junto al pedal."), [ped], pos=(90, 58, z), mira=HACIA_TABLERO, sujeta="1 tuerca", **E)

# ---------- Limpiadores ----------
S = "Limpiadores"
pieza("motorLimpia", "Motor y varillaje de los limpiadores", "sfMotorLimpia", S, ("Motor eléctrico con barras articuladas.", "Mueve los dos limpiadores al mismo tiempo.", "Va dentro del vierteaguas, al pie del parabrisas."), ["cubretablero"], pos=(112, 92.4, 0), sujeta="pernos", mira=ARRIBA, **E)
for i, (z, largo, nom) in enumerate(((-54, 60, "del conductor"), (8, 40, "del acompañante"))):
    pieza(f"plumilla{i + 1}", f"Limpiador {nom}", "krPlumilla", S, ("Brazo con resorte y hule.", "Barre el agua del parabrisas.", "Va al pie del parabrisas."), ["motorLimpia", "parabrisas"], args=(z, largo), sujeta="1 tuerca", mira=FRENTE, **EC)
varias("boquillaAgua", "Boquilla de agua", [["caja", "negro", [2.4, 1, 3], [0, 0, 0], 0.4], ["y", "negro", 0.4, 2, [0, -1.2, 0]]], S, ("Boquilla plástica.", "Rocía agua en el parabrisas.", "Va en el cofre."), [(119, 99.6, 24), (119, 99.6, -24)], ["cofre"], puerta="cofre", mira=ARRIBA, sujeta="a presión", **EC)
forma("depositoLimpia", "Depósito de agua de los limpiadores", [["caja", "tanqueC", [15, 16, 8], [0, 0, 0], 2.2], ["tubo", "tanqueC", [[-4, 7, -1], [-6, 14, -4], [-9, 23, -8]], 1.8], ["y", "azul", 2.3, 1.4, [-9, 23.6, -8]], ["z", "negro", 1.4, 4, [-3, -5, -5]]], S, ("Depósito plástico con bomba eléctrica.", "Guarda el agua para limpiar el parabrisas.", "Va delante de la rueda derecha, detrás de la defensa."), ["faldonDer"], pos=(180, 50, 60), sujeta="pernos", mira=(0.6, 0.4, 1), **E)
cable("mangueraLimpia", "Manguera de los limpiadores", "manguera", S, [[177, 45, 54], [168, 64, 56], [150, 82, 58], [126, 91, 54], [116, 95, 26], [116, 95, -24]], ("Manguera delgada.", "Lleva el agua a las boquillas.", "Va por el borde del compartimiento del motor."), ["depositoLimpia"], "electrico", mira=ARRIBA)

# ---------- Sonido ----------
S = "Sonido"


def parlante(r):
    return [["torno", "negroMate", [[r, 0], [r, 0.6], [r * 0.62, 3.6], [r * 0.45, 4.6]]], ["torno", "grafito", [[r - 1, 0.1], [r * 0.3, 2.1]]], ["z", "grafito", r * 0.3, 1, [0, 0, 1.5]], ["aro", "hule", r - 0.8, 0.34, [0, 0, 0]], ["z", "chasis", r * 0.46, 2.3, [0, 0, 5.6]]]


par("parlanteDel", "Parlante delantero", "krForma", S, ("Parlante de 16 cm.", "Reproduce el sonido de la radio.", "Va en la parte baja de la puerta delantera."), ["puertaDel*"], args=(parlante(8), {}), pos=(66, 52, 73.4), sujeta="tornillos", puerta="del*", **E)
par("tweeter", "Parlante de agudos", [["torno", "negroMate", [[2.4, 0], [2.4, 0.8], [1.6, 1.8]], [0, 0, 0], "x"], ["x", "plataInt", 1.4, 0.6]], S, ("Parlante pequeño.", "Reproduce los sonidos agudos.", "Va en la esquina delantera de la puerta."), ["puertaDel*"], pos=(80, 96, 68), igual=True, puerta="del*", sujeta="1 grapa", **E)
par("parlanteTras", "Parlante trasero", "krForma", S, ("Parlante de 13 cm.", "Reproduce el sonido de la radio.", "Va en la puerta trasera."), ["puertaTras*"], args=(parlante(6.4), {}), pos=(-42, 53, 73.4), sujeta="tornillos", puerta="tras*", **E)
pieza("antena", "Antena", "krAntena", S, ("Varilla flexible corta.", "Recibe la señal de radio.", "Va atrás del techo."), ["techo"], sujeta="1 tuerca", mira=ARRIBA, **EC)

# ---------- Cableado ----------
S = "Cableado"
H = ("Mazo de cables con conectores.",)


def arnes(clave, nombre, puntos, ramales, uso, donde, apoyos, **o):
    pieza(clave, nombre, "sfCableado", S, (*H, uso, donde), apoyos, args=(puntos, ramales), sujeta="grapas", **{**E, **o})


arnes("arnesFrente", "Cableado del frente", [[142, 73, -59], [160, 76, -61], [174, 73, -58], [184, 72, -50], [188, 71, -30], [188, 71, 30], [184, 72, 50], [172, 77, 59]],
      [[[184, 72, -50], [187, 72, -56]], [[184, 72, 50], [187, 72, 56]], [[188, 71, -20], [195, 70, -20]], [[188, 71, 20], [195, 70, 20]], [[188, 71, -30], [182, 60, -14], [180, 56, 2]], [[184, 72, 50], [188, 50, 54], [190, 38, 54]], [[184, 72, -50], [188, 50, -54], [190, 38, -54]]],
      "Alimenta faros, antinieblas, bocinas, ventilador y sensores.", "Va de la caja de fusibles a los dos faros.", ["cajaFusiblesMotor", "soporteRadiador"], mira=ARRIBA)
arnes("arnesMotor", "Cableado del motor", [[88, 53, 24], [100, 64, 24], [112, 78, 20], [126, 82, 0], [136, 82, -20], [140, 79, -44]],
      [[[126, 82, 0], [134, 79, 4]], [[136, 82, -20], [146, 76, -12]], [[112, 78, 20], [122, 70, 22]], [[136, 82, -20], [140, 62, -22]]],
      "Une la computadora con los inyectores, bobinas y sensores del motor.", "Cruza la pared cortafuego.", ["ecu", "cajaFusiblesMotor"], mira=ARRIBA)
arnes("arnesTablero", "Cableado del tablero", [[76, 74, -57], [72, 86, -50], [70, 84, -30], [71, 82, 0], [71, 82, 30], [76, 78, 58]],
      [[[70, 84, -30], [66, 90, -36]], [[71, 82, 0], [66, 80, 0]], [[71, 82, 0], [60, 70, 4]], [[71, 82, 0], [82, 52, 20]], [[70, 84, -30], [54, 84, -34]], [[71, 82, 30], [74, 88, 38]]],
      "Conecta instrumentos, pantalla, mandos y computadoras.", "Va detrás del tablero.", ["cajaFusiblesInt"], mira=HACIA_TABLERO)
arnes("arnesPiso", "Cableado del piso", [[74, 56, -61], [74, 29.6, -65], [40, 28.4, -66], [-30, 28.4, -66], [-52, 32, -64], [-62, 46, -58], [-100, 46, -50], [-150, 46, -50], [-202, 54, -52], [-205, 72, 0], [-202, 58, 52]],
      [[[-202, 54, -52], [-204, 90, -58]], [[-202, 58, 52], [-204, 90, 58]], [[-62, 46, -58], [-74, 45, -30], [-79, 44, -11]], [[-205, 72, 0], [-212, 60, 0], [-219, 53, 0]]],
      "Lleva corriente a los faroles, la bomba de gasolina y la cajuela.", "Va por el estribo izquierdo hasta atrás.", ["cajaFusiblesInt", "piso", "pisoTras"], mira=ARRIBA)
arnes("arnesTecho", "Cableado del techo", [[88, 99, -66], [54, 118, -58], [20, 135, -44], [6, 139.6, -14], [-46, 142.4, -6], [-96, 139.6, -3]], [[[6, 139.6, -14], [11, 138.4, -4]], [[-46, 142.4, -6], [-46, 141.6, -1]]],
      "Alimenta las luces interiores y la antena.", "Va sobre el tapizado del techo.", ["techo"], mira=ARRIBA)
arnes("arnesCajuela", "Cableado de la cajuela", [[-156, 101, -44], [-168, 107, -45], [-190, 109, -44], [-208, 104, -40], [-211, 92, -20], [-211, 90, 20]], [[[-208, 104, -40], [-212, 98, -44]], [[-211, 90, 20], [-212, 98, 42]], [[-211, 92, -4], [-211, 82, 0]]],
      "Alimenta las luces de reversa y la cerradura.", "Va dentro de la tapa de la cajuela.", ["cajuela"], puerta="cajuela", mira=(1, 0.3, 0.4))
for pref, x, xc in (("Del", 82, 50), ("Tras", -26, -56)):
    for suf, s in LADOS:
        arnes(f"arnesPuerta{pref}{suf}", f"Cableado de la puerta {'delantera' if pref == 'Del' else 'trasera'} {'derecha' if s > 0 else 'izquierda'}",
              [[x, 74, s * 73], [x - 8, 68, s * 74], [xc, 64, s * 74.4], [xc - 40 + (12 if pref == "Tras" else 0), 74, s * 75]], [[[xc, 64, s * 74.4], [xc + 10, 56, s * 74.6]], [[xc, 64, s * 74.4], [xc - 12, 70, s * 72]]],
              "Alimenta el vidrio eléctrico, el seguro y el parlante.", "Va dentro de la puerta.", [f"puerta{pref}{suf}"], puerta=f"{pref.lower()}{suf}", mira=(0.35, 0.35, s))
