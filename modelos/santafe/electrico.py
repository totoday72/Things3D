"""Luces, bateria, computadoras, sensores, limpiadores, sonido y cableado."""
from ._santafe import ARRIBA, ATRAS, FRENTE, LADOS, cable, forma, par, pieza, varias

E = {"grupos": "electrico"}
EC = {"grupos": ("electrico", "carroceria")}
HACIA_TABLERO = (-1, 0.6, 0.3)

# ---------- Luces ----------
S = "Luces delanteras"
FB = ("Bombillo de vidrio con filamento.",)
par("faro", "Faro delantero", "sfFaro", S, ("Carcasa ovalada con un reflector principal y uno para la direccional.", "Alumbra el camino y lleva la luz direccional.", "Va entre la parrilla y el guardabarros."), ["soporteRadiador"], sujeta="4 pernos", mira=FRENTE, **EC)
for clave, nom, q, y, uso, amb in (("focoPrincipal", "Bombillo principal de dos filamentos", 62.4, 78.6, "Un filamento da la luz baja y el otro la alta.", False), ("focoDir", "Bombillo direccional y de posición", 86.6, 81.4, "Avisa los giros y marca el ancho del vehículo.", True)):
    par(clave, nom, "sfFoco", S, (*FB, uso, "Va dentro del faro."), ["faro*"], args=("frente", q, y, 9.4, amb), sujeta="portalámparas", mira=FRENTE, **E)
par("micaFaro", "Mica del faro", "sfMicaFaro", S, ("Cubierta transparente de policarbonato.", "Protege los reflectores del agua y las piedras.", "Va al frente del faro."), ["faro*"], genero="a", mira=FRENTE, **EC)
par("antiniebla", "Faro antiniebla", "sfAntiniebla", S, ("Faro redondo y bajo.", "Alumbra bajo la niebla.", "Va en la defensa, al lado de la toma de aire."), ["defensaDel"], sujeta="2 tornillos", mira=FRENTE, **EC)
par("luzLateral", "Luz lateral delantera", "sfLuzLateral", S, ("Lámpara ámbar rectangular.", "Hace visible el vehículo desde el costado.", "Va en la defensa, delante de la rueda."), ["defensaDel"], genero="a", **EC)
S = "Luces traseras"
par("farolTras", "Farol trasero", "sfFarolTrasero", S, ("Farol rojo con una franja transparente abajo.", "Señala frenado, giro y reversa.", "Va en la esquina trasera."), ["costado*"], sujeta="3 tuercas", mira=ATRAS, **EC)
for clave, nom, q, y, uso, amb in (("focoFreno", "Bombillo de freno y posición", 96, 89, "Se enciende al frenar y con las luces de noche.", False), ("focoDirTras", "Bombillo direccional trasero", 101, 72, "Avisa los giros.", True), ("focoReversa", "Bombillo de reversa", 80, 72, "Alumbra al retroceder.", False)):
    par(clave, nom, "sfFoco", S, (*FB, uso, "Va detrás del farol trasero."), ["farolTras*"], args=("cola", q, y, 6, amb), sujeta="portalámparas", mira=(1, 0.3, 0.3), tapa=(), **E)
par("nieblaTras", "Luz antiniebla trasera", "sfNieblaTrasera", S, ("Lámpara roja ovalada.", "Hace visible el vehículo por detrás cuando hay niebla.", "Va en la esquina de la defensa trasera."), ["defensaTras"], genero="a", sujeta="2 tornillos", mira=ATRAS, **EC)
pieza("tercerStop", "Tercera luz de freno", "sfTercerStop", S, ("Tira de luz roja.", "Hace visible el frenado desde más lejos.", "Va arriba del portón."), ["porton"], sujeta="2 tornillos", puerta="porton", mira=ATRAS, **EC)
varias("luzPlaca", "Luz de la placa", [["caja", "plastico", [3, 1.4, 6], [0, 0, 0], 0.4], ["caja", "luzCabina", [2, 0.6, 4], [0, -0.8, 0], 0.2]], S, ("Lámpara pequeña.", "Alumbra la placa.", "Va bajo el adorno del portón."), [(-215.4, 90.6, 14), (-215.4, 90.6, -14)], ["molduraPorton"], puerta="porton", mira=ATRAS, sujeta="2 tornillos", **EC)
S = "Luces interiores"
for clave, nom, p, ap in (("luzMapa", "Luz de lectura delantera", (12, 153.4, 0), "forroTecho"), ("luzTecho", "Luz central del techo", (-60, 157, 0), "forroTecho"), ("luzCarga", "Luz de la zona de carga", (-150, 154.6, 0), "forroTecho")):
    forma(clave, nom, [["caja", "interior", [10, 2, 16], [0, 0, 0], 0.8], ["caja", "luzCabina", [6.6, 0.8, 12], [0, -1, 0], 0.4]], S, ("Lámpara con interruptor.", "Alumbra la cabina.", "Va en el tapizado del techo."), [ap], pos=p, mira=(0.4, -0.7, 0.6), grupos=("electrico", "interior"), sujeta="2 tornillos")

# ---------- Energia ----------
S = "Energía"
forma("bandejaBateria", "Bandeja de la batería", [["caja", "chasis", [20, 1.4, 25], [0, 0, 0], 0.5], ["caja", "chasis", [3, 14, 12], [0, -7, -6], 0.5]], S, ("Base de acero.", "Sostiene la batería.", "Va del lado izquierdo del compartimiento del motor."), ["faldonIzq"], pos=(178, 63, -46), sujeta="4 pernos", mira=ARRIBA, **E)
pieza("bateria", "Batería", "sfBateria", S, ("Batería de plomo y ácido de 12 voltios.", "Arranca el motor y alimenta el vehículo.", "Va en su bandeja."), ["bandejaBateria"], pos=(178, 72.4, -46), mira=ARRIBA, **E)
forma("sujetaBateria", "Sujetador de la batería", [["caja", "zinc", [2.4, 1, 27], [0, 0, 0], 0.3], ["y", "zinc", 0.4, 18, [0, -8, 13]], ["y", "zinc", 0.4, 18, [0, -8, -13]]], S, ("Barra con dos varillas.", "Evita que la batería se mueva.", "Cruza por encima de la batería."), ["bateria"], pos=(176, 82, -46), sujeta="2 tuercas", mira=ARRIBA, **E)
pieza("cajaFusiblesMotor", "Caja de fusibles del motor", "sfCajaFusibles", S, ("Caja con fusibles y relevadores.", "Protege los circuitos: si hay demasiada corriente, el fusible se corta.", "Va junto a la batería."), ["faldonIzq"], args=(19, 13, 10, 24), pos=(152, 88, -62), sujeta="3 pernos", mira=ARRIBA, **E)
forma("tapaFusiblesMotor", "Tapa de la caja de fusibles", [["caja", "plastico", [19.6, 4, 13.6], [0, 0, 0], 0.9]], S, ("Tapa con el mapa de fusibles por dentro.", "Protege del agua.", "Va sobre la caja."), ["cajaFusiblesMotor"], pos=(152, 94.4, -62), tapa=["cajaFusiblesMotor"], mira=ARRIBA, **E)
pieza("cajaFusiblesInt", "Caja de fusibles interior", "sfCajaFusibles", S, ("Caja con fusibles de la cabina.", "Protege luces, radio, vidrios y otros circuitos.", "Va a la izquierda del tablero."), ["cortafuego"], args=(16, 12, 5, 24), pos=(80, 70, -60), giro=(0, 0, 90), sujeta="2 pernos", mira=HACIA_TABLERO, **E)
cable("cablePositivo", "Cable positivo de la batería", "cableGrueso", S, [[183, 83, -54], [176, 86, -58], [162, 88, -62], [150, 72, -48], [140, 50, -26]], ("Cable de cobre grueso.", "Lleva corriente al motor de arranque y a los fusibles.", "Sale del borne rojo."), ["bateria", "cajaFusiblesMotor"], "electrico", mira=ARRIBA)
cable("cableNegativo", "Cable de tierra de la batería", "tierra", S, [[183, 83, -38], [188, 78, -34], [184, 62, -34], [172, 52, -48]], ("Cable de cobre grueso.", "Une la batería con la carrocería.", "Sale del borne negro."), ["bateria"], "electrico", mira=ARRIBA)

# ---------- Computadoras ----------
S = "Computadoras"
M = ("Caja metálica con circuitos.",)
for clave, nom, uso, med, p in (("ecu", "Computadora del motor", "Calcula la gasolina y la chispa según los sensores.", (13, 3, 16), (86, 62, 20)), ("tcu", "Computadora de la caja automática", "Decide cuándo cambiar de marcha.", (11, 2.8, 13), (86, 56, 40)), ("moduloAirbag", "Computadora de las bolsas de aire", "Mide el golpe y ordena inflar las bolsas.", (9, 3, 9), (62, 48, 0)), ("bcm", "Módulo de la carrocería", "Controla seguros, luces interiores y alarma.", (10, 2.6, 12), (84, 80, -56))):
    pieza(clave, nom, "sfModulo", S, (*M, uso, "Va detrás del tablero." if p[0] > 70 else "Va sobre el túnel, bajo la consola."), ["cortafuego" if p[0] > 70 else "piso"], args=(*med, 60), pos=p, sujeta="pernos", mira=HACIA_TABLERO, **E)

# ---------- Sensores y bocinas ----------
S = "Sensores y bocina"
for suf, s in LADOS:
    forma(f"sensorChoque{suf}", f"Sensor de choque {'derecho' if s > 0 else 'izquierdo'}", [["caja", "negro", [5, 4, 4], [0, 0, 0], 0.6], ["caja", "zinc", [1, 7, 3], [-3, 0, 0], 0.2]], S, ("Sensor de golpe.", "Avisa a la computadora de las bolsas de aire.", "Va al frente, en el soporte del radiador."), ["soporteRadiador"], pos=(199, 60, 44 * s), sujeta="2 pernos", tipo="sensorChoque", cantidad=2, mira=FRENTE, **E)
varias("bocina", "Bocina", "sfBocina", S, ("Bocina eléctrica de disco.", "Avisa con sonido. Una es aguda y la otra grave.", "Va detrás de la parrilla."), [(203.6, 66, 20), (203.6, 66, -20)], ["soporteRadiador"], sujeta="1 perno", mira=FRENTE, **E)
forma("sensorLuz", "Sensor de luz exterior", [["y", "plastico", 1.8, 1], ["y", "lente", 1.2, 1, [0, 0.8, 0], 0.7]], S, ("Celda sensible a la luz.", "Enciende los faros al oscurecer.", "Va sobre el tablero."), ["tablero"], pos=(74, 106.4, 20), mira=HACIA_TABLERO, **E)
forma("sensorTempExt", "Sensor de temperatura exterior", [["x", "negro", 1, 3], ["x", "laton", 0.5, 1.6, [2, 0, 0]]], S, ("Sensor pequeño.", "Mide la temperatura de afuera.", "Va delante del radiador."), ["soporteRadiador"], pos=(206, 50, 8), mira=FRENTE, **E)
forma("interruptorFreno", "Interruptor de la luz de freno", [["x", "negro", 1.2, 5], ["x", "blanco", 0.5, 2, [-3, 0, 0]]], S, ("Interruptor de botón.", "Enciende las luces de freno al pisar el pedal.", "Va junto al pedal del freno."), ["pedalFreno"], pos=(96, 64, -37), mira=HACIA_TABLERO, **E)

# ---------- Limpiadores ----------
S = "Limpiadores"
pieza("motorLimpia", "Motor y varillaje de los limpiadores", "sfMotorLimpia", S, ("Motor eléctrico con barras articuladas.", "Mueve los dos limpiadores al mismo tiempo.", "Va dentro del vierteaguas."), ["cubretablero"], pos=(98.4, 97.6, 0), sujeta="4 pernos", mira=ARRIBA, **E)
for i, (z, nom) in enumerate(((-52, "del conductor"), (6, "del acompañante"))):
    pieza(f"plumilla{i + 1}", f"Limpiador {nom}", "sfPlumilla", S, ("Brazo con resorte y hule.", "Barre el agua del parabrisas.", "Va al pie del parabrisas."), ["motorLimpia", "parabrisas"], args=(z,), sujeta="1 tuerca", mira=FRENTE, **EC)
forma("motorLimpiaTras", "Motor del limpiador trasero", [["caja", "fundicionClara", [4, 7, 9], [0, 0, 0], 1], ["z", "negro", 2.6, 9, [0.6, 0, 8]], ["x", "zinc", 0.8, 7, [-4, 0, 0]]], S, ("Motor eléctrico pequeño.", "Mueve el limpiador del vidrio trasero.", "Va dentro del portón."), ["porton"], pos=(-203, 101, 0), sujeta="3 pernos", puerta="porton", mira=(1, 0.3, 0.4), **E)
pieza("limpiadorTras", "Limpiador trasero", "sfLimpiador", S, ("Brazo con hule.", "Limpia el vidrio trasero.", "Va al pie del vidrio trasero."), ["motorLimpiaTras", "luneta"], args=(True, 1), sujeta="1 tuerca", puerta="porton", mira=ATRAS, **EC)
forma("depositoLimpia", "Depósito de agua de los limpiadores", [["caja", "tanqueC", [17, 17, 10], [0, 0, 0], 2.4], ["tubo", "tanqueC", [[-4, 7, -2], [-6, 14, -5], [-8, 25, -8]], 2], ["y", "azul", 2.6, 1.6, [-8, 25.6, -8]], ["z", "negro", 1.5, 4, [-4, -6, -6]], ["z", "negro", 1.5, 4, [2, -6, -6]]], S, ("Depósito plástico con dos bombas eléctricas.", "Guarda el agua para limpiar los vidrios.", "Va detrás del guardabarros derecho."), ["faldonDer"], pos=(183, 56, 66), sujeta="3 pernos", mira=(0.6, 0.4, 1), **E)
cable("mangueraLimpia", "Manguera de los limpiadores", "manguera", S, [[181, 50, 58], [172, 70, 60], [150, 92, 64], [110, 102, 50], [104, 106, 20]], ("Manguera delgada.", "Lleva el agua a las boquillas.", "Va por el borde del compartimiento del motor."), ["depositoLimpia"], "electrico", mira=ARRIBA)

# ---------- Sonido ----------
S = "Sonido"
par("parlanteDel", "Parlante delantero", "sfForma", S, ("Parlante de 16 cm.", "Reproduce el sonido de la radio.", "Va en la parte baja de la puerta delantera."), ["puertaDel*"], args=([["torno", "negroMate", [[8, 0], [8, 0.6], [5, 4], [3.6, 5]]], ["torno", "grafito", [[7, 0.1], [2.4, 2.2]]], ["z", "grafito", 2.4, 1, [0, 0, 1.6]], ["aro", "hule", 7.2, 0.35, [0, 0, 0]], ["z", "chasis", 3.7, 2.4, [0, 0, 6]]], {}), pos=(58, 55, 76.5), sujeta="4 tornillos", puerta="del*", **E)
par("parlanteTras", "Parlante trasero", "sfForma", S, ("Parlante de 13 cm.", "Reproduce el sonido de la radio.", "Va en la puerta trasera."), ["puertaTras*"], args=([["torno", "negroMate", [[7, 0], [7, 0.6], [4.4, 3.4], [3.2, 4.4]]], ["torno", "grafito", [[6, 0.1], [2, 2]]], ["z", "grafito", 2, 1, [0, 0, 1.4]], ["aro", "hule", 6.2, 0.32, [0, 0, 0]], ["z", "chasis", 3.3, 2.2, [0, 0, 5.4]]], {}), pos=(-52, 55, 76.5), sujeta="4 tornillos", puerta="tras*", **E)
forma("antena", "Antena", [["tubo", "negroMate", [[0, 0, 0], [-4, 10, 0], [-14, 34, 0]], 0.3], ["y", "plastico", 1.6, 2], ["y", "negro", 0.8, 3, [-0.4, 2, 0]]], S, ("Varilla flexible.", "Recibe la señal de radio.", "Va en la parte trasera del techo."), ["techo"], pos=(-162, 155, -30), sujeta="1 tuerca", mira=ARRIBA, **EC)

# ---------- Cableado ----------
S = "Cableado"
H = ("Mazo de cables con conectores.",)
def arnes(clave, nombre, puntos, ramales, uso, donde, apoyos, **o):
    pieza(clave, nombre, "sfCableado", S, (*H, uso, donde), apoyos, args=(puntos, ramales), sujeta="grapas", **{**E, **o})
arnes("arnesFrente", "Cableado del frente", [[150, 84, -64], [172, 84, -66], [184, 78, -58], [196, 72, -30], [196, 72, 30], [184, 78, 58], [168, 84, 66]],
      [[[184, 78, -58], [187, 79, -60], [189, 80, -62]], [[184, 78, 58], [187, 79, 60], [189, 80, 62]], [[196, 72, -18], [200, 68, -20]], [[196, 72, 18], [200, 68, 20]], [[196, 72, -30], [190, 62, -26]], [[196, 72, 30], [190, 62, 26]]],
      "Alimenta faros, bocinas, ventiladores y sensores.", "Va de la caja de fusibles a los dos faros.", ["cajaFusiblesMotor", "soporteRadiador"], mira=ARRIBA)
arnes("arnesMotor", "Cableado del motor", [[90, 64, 22], [99, 76, 22], [108, 90, 20], [122, 93, 4], [134, 92, -20], [148, 86, -52]],
      [[[122, 93, 4], [132, 94, 8]], [[134, 92, -20], [140, 74, -26]], [[108, 90, 20], [112, 84, 30], [112, 70, 40]], [[134, 92, -20], [133, 90, -34]]],
      "Une la computadora con los inyectores, bobinas y sensores del motor.", "Cruza la pared cortafuego.", ["ecu", "cajaFusiblesMotor"], mira=ARRIBA)
arnes("arnesTablero", "Cableado del tablero", [[80, 78, -58], [72, 90, -50], [70, 90, -30], [72, 88, 0], [72, 88, 30], [76, 84, 58]],
      [[[70, 90, -30], [63, 95, -36]], [[72, 88, 0], [66, 83, 0]], [[72, 88, 0], [62, 74, 4]], [[72, 88, 0], [82, 64, 18]], [[70, 90, -30], [54, 94, -34]], [[72, 88, 30], [70, 96, 38]]],
      "Conecta instrumentos, radio, mandos y computadoras.", "Va detrás del tablero.", ["cajaFusiblesInt"], mira=HACIA_TABLERO)
arnes("arnesPiso", "Cableado del piso", [[80, 60, -62], [78, 36, -67], [40, 33, -66], [-30, 33, -66], [-60, 42, -64], [-86, 52, -54], [-150, 51, -52], [-205, 60, -56], [-208, 66, 0], [-205, 64, 56]],
      [[[-205, 60, -56], [-208, 82, -62]], [[-205, 64, 56], [-208, 82, 62]], [[-86, 52, -54], [-84, 50, 10], [-82, 47, 22]]],
      "Lleva corriente a los faroles, la bomba de gasolina y la zona de carga.", "Va por el estribo izquierdo hasta atrás.", ["cajaFusiblesInt", "piso", "pisoTras"], mira=ARRIBA)
arnes("arnesTecho", "Cableado del techo", [[84, 98, -70], [44, 134, -63], [14, 153, -40], [-20, 157, -10], [-60, 158.4, -6], [-150, 156, -6]], [[[14, 153, -40], [13, 154, -6]], [[-150, 156, -6], [-150, 155, -2]]],
      "Alimenta las luces interiores.", "Va sobre el tapizado del techo.", ["techo"], mira=ARRIBA)
arnes("arnesPorton", "Cableado del portón", [[-172, 153, 30], [-184, 146, 46], [-196, 126, 50], [-203, 106, 40], [-206, 96, 12]], [[[-206, 96, 12], [-203, 100, 6]], [[-206, 96, 12], [-208, 78, 4]], [[-184, 146, 46], [-182, 151, 14]]],
      "Alimenta la luz de freno, el limpiador, la placa y la cerradura.", "Va dentro del portón.", ["porton"], puerta="porton", mira=(1, 0.3, 0.4))
for pref, x, xc in (("Del", 82, 50), ("Tras", -24, -60)):
    for suf, s in LADOS:
        arnes(f"arnesPuerta{pref}{suf}", f"Cableado de la puerta {'delantera' if pref == 'Del' else 'trasera'} {'derecha' if s > 0 else 'izquierda'}",
              [[x, 78, s * 74], [x - 8, 72, s * 75], [xc, 68, s * 75.4], [xc - 40 + (10 if pref == "Tras" else 0), 74, s * 75.4]], [[[xc, 68, s * 75.4], [xc + 4, 60, s * 75.4]], [[xc, 68, s * 75.4], [xc - 12, 78, s * 73]]],
              "Alimenta el vidrio eléctrico, el seguro y el parlante.", "Va dentro de la puerta.", [f"puerta{pref}{suf}"], puerta=f"{pref.lower()}{suf}", mira=(0.35, 0.35, s))
