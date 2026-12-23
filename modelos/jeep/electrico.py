"""Luces, bateria, computadoras, sensores, limpiadores, sonido y cableado."""
from ._jeep import ARRIBA, ATRAS, FRENTE, LADOS, cable, forma, par, pieza, varias

E = {"grupos": "electrico"}
EC = {"grupos": ("electrico", "carroceria")}
TAB = (-1, 0.6, 0.3)
FOCO = ("Bombillo con portalámparas.",)


def foco(color, largo=3):
    return [["x", "negro", 1.5, 2], ["x", "acero", 0.9, 1.4, [1.4, 0, 0]], ["torno", color, [[0.8, 2], [0.9, 2 + largo * 0.6], [0.6, 2 + largo * 0.9], [0, 2 + largo]], [0, 0, 0], "x"]]


# ---------- Luces ----------
S = "Luces delanteras"
for suf, s in LADOS:
    d = "derecho" if s > 0 else "izquierdo"
    m = {"mira": FRENTE, "cantidad": 2}
    pieza(f"faro{suf}", f"Faro delantero {d}", "jpFaro", S, ("Cuerpo redondo con reflector.", "Dirige la luz hacia el camino.", "Va en la parrilla."), ["parrilla"], args=(0,), pos=(174, 92, s * 44.4), tipo="faro", numero=10, sujeta="3 tornillos de ajuste", **m, **EC)
    forma(f"focoFaro{suf}", f"Bombillo H13 del faro {d}", foco("mica", 5), S, (*FOCO, "Da la luz baja y la luz alta.", "Va por detrás del faro."), [f"faro{suf}"], pos=(163.6, 92, s * 44.4), tipo="focoFaro", numero=12, **m, **E)
    pieza(f"lenteFaro{suf}", f"Lente del faro {d}", "jpFaro", S, ("Cubierta transparente.", "Protege el reflector del agua y el polvo.", "Va al frente del faro."), [f"faro{suf}", f"focoFaro{suf}"], args=(1,), pos=(174.4, 92, s * 44.4), tipo="lenteFaro", **m, **EC)
    pieza(f"aroFaro{suf}", f"Aro del faro {d}", "jpFaro", S, ("Marco negro redondo.", "Sujeta y adorna el faro.", "Va alrededor del lente."), [f"lenteFaro{suf}"], args=(2,), pos=(175.2, 92, s * 44.4), giro=(0, -s * 9, 0), tipo="aroFaro", numero=2, sujeta="4 tornillos", **m, **EC)
    forma(f"direccional{suf}", f"Luz direccional delantera {'derecha' if s > 0 else 'izquierda'}", [["torno", "ambarLente", [[4.8, 0], [4.4, 0.9], [2.6, 1.6], [0, 1.8]], [0, 0, 0], "x"], ["torno", "negro", [[4.9, 0], [4.9, -1], [3.4, -4], [0, -4.4]], [0, 0, 0], "x"]], S, ("Lámpara ámbar redonda.", "Avisa los cambios de dirección y marca la posición.", "Va en la parrilla, debajo del faro."), ["parrilla"], pos=(174.4, 75.6, s * 51.4), giro=(0, -s * 9, 0), tipo="direccional", numero=6, sujeta="2 tornillos", **m, **EC)
    forma(f"focoDir{suf}", f"Bombillo 3157 de la direccional {'derecha' if s > 0 else 'izquierda'}", foco("micaAmbar"), S, (*FOCO, "Parpadea al doblar.", "Va detrás de la luz direccional."), [f"direccional{suf}"], pos=(169, 75.6, s * 51), tipo="focoDir", numero=7, **m, **E)
    forma(f"niebla{suf}", f"Luz antiniebla {'derecha' if s > 0 else 'izquierda'}", [["torno", "lente", [[5.2, 0], [4, 1], [0, 1.4]], [0, 0, 0], "x"], ["torno", "reflector", [[5.2, -0.2], [4, -2.6], [1.4, -4]], [0, 0, 0], "x"], ["torno", "negro", [[5.4, -0.2], [5, -3], [2, -5], [0, -5]], [0, 0, 0], "x"]], S, ("Lámpara redonda.", "Alumbra el suelo cerca del vehículo cuando hay niebla.", "Va en la defensa delantera."), ["defensaDel"], pos=(187.8, 56, s * 47), tipo="niebla", numero=17, sujeta="3 tornillos", **m, **EC)
    forma(f"focoNiebla{suf}", f"Bombillo PSX24W de la luz antiniebla {'derecha' if s > 0 else 'izquierda'}", foco("mica", 2.4), S, (*FOCO, "Enciende la luz antiniebla.", "Va por detrás de la lámpara."), [f"niebla{suf}"], pos=(181, 56, s * 47), tipo="focoNiebla", **m, **E)
    forma(f"lateral{suf}", f"Luz lateral {'derecha' if s > 0 else 'izquierda'}", [["caja", "ambarLente", [9, 3, 1.4], [0, 0, 0], 0.6], ["caja", "negro", [9.6, 3.6, 0.8], [0, 0, -s * 0.5], 0.4]], S, ("Lámpara ámbar pequeña.", "Hace visible el vehículo de lado.", "Va en la aleta delantera."), [f"aletaDel{suf}"], pos=(159, 93.6, s * 93.2), giro=(0, 0, -36), tipo="luzLateral", numero=3, sujeta="1 grapa", mira=(0.6, 0.3, s), cantidad=2, **EC)
S = "Luces traseras"
for parte, clave, nom, info in ((0, "baseLuzTras", "Base del farol trasero", ("Caja negra con conectores.", "Sostiene los lentes y los bombillos.", "Va en la esquina trasera.")), (1, "lenteRojo", "Lente rojo del farol trasero", ("Plástico rojo con reflectores.", "Muestra la luz de posición, de freno y la direccional.", "Va en la parte alta del farol.")), (2, "lenteReversa", "Lente blanco del farol trasero", ("Plástico blanco.", "Deja pasar la luz de reversa.", "Va en la parte baja del farol."))):
    par(clave, nom, "jpLuzTras", S, info, ["costado*"] if not parte else ["baseLuzTras*"], args=(parte,), sujeta="4 tornillos" if not parte else None, mira=ATRAS, **EC)
for clave, nom, y, uso, col in (("focoFreno", "Bombillo de freno y posición", 103, "Brilla más al frenar.", "micaRoja"), ("focoReversa", "Bombillo de reversa", 88, "Se enciende al meter reversa.", "mica")):
    par(clave, nom, foco(col, 2), S, (*FOCO, uso, "Va dentro del farol trasero."), ["baseLuzTras*"], pos=(-179.4, y, 69.4), giro=(0, 180, 0), igual=True, mira=ATRAS, **E)
forma("tercerStop", "Tercera luz de freno", [["caja", "negroBrillante", [4, 5, 18], [0, 0, 0], 1.2], ["caja", "rojoLente", [1, 3.4, 15.6], [-2, 0, 0], 0.4]], S, ("Lámpara roja en un brazo.", "Hace visible el frenado por encima de la llanta de repuesto.", "Va en el soporte de la llanta."), ["soporteRepuesto"], pos=(-200, 154, 0), sujeta="2 tornillos", puerta="porton", mira=ATRAS, **EC)
forma("luzPlaca", "Luz de la placa", [["caja", "negro", [4, 1.6, 7], [0, 0, 0], 0.5], ["caja", "luzCabina", [2.4, 0.5, 5], [-0.6, -0.8, 0], 0.2]], S, ("Lámpara pequeña.", "Alumbra la placa.", "Va arriba de la placa."), ["defensaTras"], pos=(-199.4, 64.6, -58), sujeta="2 tornillos", mira=ATRAS, **EC)

# ---------- Energia ----------
S = "Energía"
forma("bandejaBateria", "Bandeja de la batería", [["caja", "negro", [28, 1.6, 20], [0, 0, 0], 0.5], ["caja", "chasis", [16, 2, 12], [0, -1.6, 4], 0.4]], S, ("Base de plástico y acero.", "Sostiene la batería.", "Va del lado derecho, junto a la pared cortafuego."), ["faldonDer"], pos=(103, 82, 45), sujeta="3 pernos", mira=ARRIBA, **E)
pieza("bateria", "Batería", "sfBateria", S, ("Batería de plomo y ácido de 12 voltios y 600 amperios de arranque.", "Arranca el motor y alimenta el vehículo.", "Va en su bandeja."), ["bandejaBateria"], pos=(103, 91.6, 45), giro=(0, 90, 0), mira=ARRIBA, **E)
forma("sujetaBateria", "Sujetador de la batería", [["caja", "zinc", [27, 1, 2.4], [0, 0, 0], 0.3], ["y", "zinc", 0.4, 20, [13, -9, 0]], ["y", "zinc", 0.4, 20, [-13, -9, 0]]], S, ("Barra con dos varillas.", "Evita que la batería se mueva.", "Va sobre la batería."), ["bateria"], pos=(103, 101.4, 45), sujeta="2 tuercas", mira=ARRIBA, **E)
pieza("moduloPotencia", "Módulo de potencia y fusibles", "sfCajaFusibles", S, ("Caja con fusibles, relevadores y computadora.", "Reparte y protege la corriente de todo el vehículo.", "Va delante de la batería."), ["faldonDer"], args=(24, 17, 10, 30), pos=(132, 92, 48), sujeta="4 pernos", mira=ARRIBA, **E)
forma("tapaPotencia", "Tapa del módulo de potencia", [["caja", "plastico", [24.6, 5, 17.6], [0, 0, 0], 1], ["caja", "plastico", [18, 0.6, 12], [0, 2.6, 0], 0.2]], S, ("Tapa con el mapa de fusibles por dentro.", "Protege del agua.", "Va sobre el módulo."), ["moduloPotencia"], pos=(132, 98.6, 48), mira=ARRIBA, **E)
cable("cablePositivo", "Cable positivo de la batería", "cableGrueso", S, [[112, 102, 39], [118, 104, 34], [122, 98, 40]], ("Cable de cobre grueso.", "Lleva corriente al módulo de potencia y al motor de arranque.", "Sale del borne rojo."), ["bateria", "moduloPotencia"], "electrico", mira=ARRIBA)
cable("cableArranque", "Cable del motor de arranque", "cableGrueso", S, [[112, 102, 40], [108, 100, 32], [100, 82, 30], [96, 66, 22]], ("Cable de cobre grueso.", "Lleva la corriente fuerte que necesita el arranque.", "Baja por el lado derecho del motor."), ["bateria"], "electrico", mira=ARRIBA)
cable("cableNegativo", "Cable de tierra de la batería", "tierra", S, [[94, 102, 39], [88, 98, 44], [86, 88, 54]], ("Cable de cobre grueso.", "Une la batería con la carrocería.", "Sale del borne negro."), ["bateria"], "electrico", mira=ARRIBA)

# ---------- Computadoras ----------
S = "Computadoras"
M = ("Caja metálica con circuitos.",)
for clave, nom, uso, donde, med, p, g, ap, mira in (
    ("ecu", "Computadora del motor", "Calcula la gasolina, la chispa y la apertura de las válvulas.", "Va en la pared cortafuego, del lado del motor.", (18, 3, 16), (84.6, 101, 24), (0, 0, 90), "cortafuego", FRENTE),
    ("moduloFreno", "Computadora de estabilidad", "Ayuda a mantener la dirección en curvas y evita vuelcos.", "Va bajo la consola, en el centro del vehículo.", (10, 3, 9), (-22, 79.4, 0), (0, 0, 0), "piso", ARRIBA),
    ("moduloBolsas", "Computadora de las bolsas de aire", "Mide el golpe y decide cuándo inflarlas.", "Va sobre el túnel, bajo la consola.", (12, 3.4, 9), (2, 79.4, 0), (0, 0, 0), "piso", ARRIBA),
    ("moduloCabina", "Computadora de la cabina", "Controla luces, seguros, llave y alarma.", "Va detrás del tablero, a la izquierda.", (12, 3, 14), (66, 88, -56), (0, 0, 70), "cortafuego", TAB),
    ("moduloTransf", "Relevador del control remoto", "Recibe la señal de la llave para abrir los seguros.", "Va detrás del tablero.", (7, 2.4, 6), (68, 104, 48), (0, 0, 90), "cortafuego", TAB)):
    pieza(clave, nom, "sfModulo", S, (*M, uso, donde), [ap], args=(*med, 60), pos=p, giro=g, sujeta="pernos", mira=mira, **E)

# ---------- Sensores ----------
S = "Sensores y bocina"
par("sensorChoque", "Sensor de choque", [["caja", "negro", [4, 4, 5], [0, 0, 0], 0.6], ["caja", "zinc", [1, 7, 3], [-2.4, 0, 0], 0.2]], S, ("Sensor de golpe.", "Avisa a la computadora de las bolsas de aire.", "Va en el travesaño delantero."), ["chasis"], pos=(172.6, 60, 24), igual=True, sujeta="1 perno", mira=FRENTE, **E)
varias("bocina", "Bocina", "sfBocina", S, ("Bocina eléctrica de disco.", "Avisa con sonido. Una es aguda y la otra grave.", "Va detrás de la defensa."), [(170, 63, 50), (170, 63, -50)], ["soporteRadiador"], sujeta="1 perno", mira=FRENTE, **E)
forma("sensorTempExt", "Sensor de temperatura exterior", [["x", "negro", 1, 3], ["x", "laton", 0.5, 1.6, [2, 0, 0]]], S, ("Sensor pequeño.", "Mide la temperatura de afuera.", "Va detrás de la parrilla."), ["soporteRadiador"], pos=(170, 70, -30), sujeta="1 grapa", mira=FRENTE, **E)
forma("interruptorFreno", "Interruptor de la luz de freno", [["x", "negro", 1.2, 5], ["x", "blanco", 0.5, 2, [-3, 0, 0]]], S, ("Interruptor de botón.", "Enciende las luces de freno al pisar el pedal.", "Va junto al pedal del freno."), ["pedalFreno"], pos=(77, 90, -38), mira=TAB, **E)
varias("sensorPresion", "Sensor de presión de la llanta", [["caja", "negro", [2.4, 1.4, 5], [0, 0, 0], 0.5], ["x", "zinc", 0.5, 3, [2, 0, 0]]], S, ("Sensor con batería y transmisor.", "Avisa en el tablero si una llanta pierde aire.", "Va dentro del rin, en la válvula."), [(121.15 + 20.4, 40, 78), (121.15 + 20.4, 40, -78), (-121.15 + 20.4, 40, 78), (-121.15 + 20.4, 40, -78)], lambda i: ["rin" + ("DelDer", "DelIzq", "TrasDer", "TrasIzq")[i]], mira=(0.4, 0.4, 1), grupos=("electrico", "chasis"))

# ---------- Limpiadores ----------
S = "Limpiadores"
pieza("motorLimpia", "Motor y varillaje de los limpiadores", "sfMotorLimpia", S, ("Motor eléctrico con barras articuladas.", "Mueve los dos limpiadores al mismo tiempo.", "Va bajo la rejilla negra, delante del parabrisas."), ["cubretablero"], pos=(74, 108.8, 12), sujeta="3 pernos", mira=FRENTE, **E)
for i, (z, nom) in enumerate(((-40, "del conductor"), (18, "del acompañante"))):
    pieza(f"plumilla{i + 1}", f"Limpiador {nom}", "jpPlumilla", S, ("Brazo con resorte y hule.", "Barre el agua del parabrisas.", "Va al pie del parabrisas."), ["motorLimpia", "parabrisas"], args=(z,), sujeta="1 tuerca", mira=FRENTE, **EC)
L = {"puerta": "luneta", "mira": ATRAS}
forma("motorLimpiaTras", "Motor del limpiador trasero", [["caja", "negro", [4.6, 8, 24], [0, 0, 0], 1.8], ["x", "zinc", 0.8, 7, [-4, 0, 0]]], S, ("Motor eléctrico con cubierta.", "Mueve el limpiador del vidrio trasero.", "Va por dentro, abajo del vidrio."), ["luneta"], pos=(-174, 126, 0), sujeta="3 tuercas", **L, **E)
forma("limpiadorTras", "Limpiador trasero", [["x", "negroMate", 1.7, 2.4, [-0.6, 0, 0]], ["tubo", "negroMate", [[-1.4, 0, 0], [-1.6, 6, 11], [-0.8, 9, 18]], 0.7], ["tubo", "hule", [[-0.4, 3, 6], [-0.2, 9.4, 19], [0.4, 16, 32]], 0.6]], S, ("Brazo con hule.", "Limpia el vidrio trasero.", "Va abajo del vidrio trasero."), ["motorLimpiaTras"], pos=(-180.4, 126, 0), sujeta="1 tuerca", **L, **EC)
forma("depositoLimpia", "Depósito de agua de los limpiadores", [["caja", "tanqueC", [15, 16, 12], [0, 0, 0], 2.4], ["y", "azul", 2.6, 1.6, [2, 9, 0]], ["x", "negro", 1.6, 3, [8, -5, 3]], ["x", "negro", 1.6, 3, [8, -5, -2]]], S, ("Botella con dos bombas eléctricas.", "Guarda el agua para limpiar los vidrios.", "Va adelante, a la derecha."), ["faldonDer"], pos=(153, 90, 46), sujeta="3 tornillos", mira=ARRIBA, **E)
cable("mangueraLimpia", "Manguera de los limpiadores", "manguera", S, [[160, 84, 46], [150, 80, 54], [120, 102, 56], [98, 108, 40], [94, 114, 24]], ("Manguera delgada.", "Lleva el agua a las boquillas.", "Va por el borde del compartimiento del motor."), ["depositoLimpia"], "electrico", mira=ARRIBA)

# ---------- Sonido ----------
S = "Sonido"
forma("antena", "Antena", [["tubo", "negroMate", [[0, 0, 0], [-4, 24, 0.6], [-9, 60, 1.4]], 0.28], ["torno", "negro", [[1.9, 0], [1.4, 1.4], [0.8, 3], [0.4, 3]], [0, 0, 0], "y"]], S, ("Varilla larga y flexible.", "Recibe la señal de radio.", "Va en el pilar delantero derecho, junto al cofre."), ["costadoCabinaDer"], pos=(70, 115.6, 73), sujeta="1 tuerca", mira=(0.6, 0.4, 1), **EC)
forma("subwoofer", "Altavoz de graves", [["caja", "negroMate", [16, 24, 13], [0, 0, 0], 2], ["torno", "grafito", [[8, 0], [7.4, 0.6], [3, -1], [0, -0.6]], [0, 0, -6.8]]], S, ("Caja con un parlante grande.", "Reproduce los sonidos graves. Es equipo opcional.", "Va atrás, en el lado derecho."), ["costadoIntDer"], pos=(-150, 105, 45), sujeta="3 tornillos", mira=(0.5, 0.5, -1), grupos=("electrico", "interior"))

# ---------- Cableado ----------
S = "Cableado"
H = ("Mazo de cables con conectores.",)


def arnes(clave, nombre, puntos, ramales, uso, donde, apoyos, **o):
    pieza(clave, nombre, "sfCableado", S, (*H, uso, donde), apoyos, args=(puntos, ramales), sujeta="grapas", **{**E, **o})


arnes("arnesFrente", "Cableado del frente", [[142, 88, 52], [158, 80, 55], [167, 74, 50], [170, 68, 30], [170, 68, -30], [167, 74, -50], [158, 82, -55], [126, 82, -52]],
      [[[167, 74, 50], [166, 84, 47], [163, 91, 45]], [[167, 74, -50], [166, 84, -47], [163, 91, -45]], [[170, 68, 30], [178, 58, 42], [181, 56, 46]], [[170, 68, -30], [178, 58, -42], [181, 56, -46]], [[170, 68, 30], [168, 64, 46]], [[170, 68, -30], [168, 64, -46]]],
      "Alimenta faros, bocinas, sensores y luces antiniebla.", "Va del módulo de potencia a los dos faros.", ["moduloPotencia", "soporteRadiador"], mira=ARRIBA)
arnes("arnesDelMotor", "Cableado del motor", [[86, 101, 18], [90, 104, 8], [86, 106, -10], [88, 104, -20]],
      [[[90, 104, 8], [96, 102, 15], [100, 100, 18]], [[88, 104, -20], [98, 101, -20]], [[86, 101, 18], [90, 78, 24], [94, 68, 20]]],
      "Une la computadora con los inyectores, bobinas y sensores del motor.", "Va por detrás del motor.", ["ecu"], mira=ARRIBA)
arnes("arnesTablero", "Cableado del tablero", [[72, 92, -60], [62, 106, -50], [58, 107, -30], [57, 106, 0], [58, 107, 30], [66, 104, 58]],
      [[[58, 107, -30], [48, 111, -36]], [[57, 106, 0], [52, 103, 0]], [[57, 106, 0], [51, 90, 3]], [[58, 107, 30], [54, 106, 38]], [[57, 106, 0], [62, 84, 0], [40, 81, 0], [6, 82, 0]]],
      "Conecta instrumentos, radio, mandos y computadoras.", "Va detrás del tablero.", ["cortafuego", "moduloCabina"], mira=TAB)
arnes("arnesChasis", "Cableado del chasis", [[80, 66, -34], [60, 57, -33.6], [0, 57, -33.6], [-40, 58, -33.6], [-90, 63, -33.6], [-150, 67, -33], [-177, 58, -40], [-177, 58, 40]],
      [[[0, 57, -33.6], [4, 72, -14], [12, 72, -8]], [[-40, 58, -33.6], [-40, 57, -22]], [[-177, 58, -40], [-174, 76, -66], [-176, 92, -69]], [[-177, 58, 40], [-174, 76, 66], [-176, 92, 69]]],
      "Lleva corriente a los faroles, la bomba de gasolina, la caja y la transferencia.", "Va por el larguero izquierdo.", ["chasis"], mira=ARRIBA)
arnes("arnesBarra", "Cableado de la barra de sonido", [[64, 108, -62], [60, 119, -66], [30, 164, -57], [6, 170, -52], [-30, 171, -51], [-50, 170, -40]], [[[-50, 170, -40], [-54, 168, -10]]],
      "Alimenta los parlantes superiores y la luz de cabina.", "Va por dentro del forro de la barra.", ["barraLateralIzq"], mira=TAB)
arnes("arnesPorton", "Cableado del portón", [[-176, 78, 57], [-175, 88, 40], [-175, 98, 10], [-175, 99, -40]], [[[-175, 99, -40], [-175, 98, -52]], [[-175, 98, 10], [-184, 112, 3], [-196, 126, 1.6], [-199, 146, 1.6]]],
      "Alimenta la tercera luz de freno y la cerradura.", "Va dentro del portón.", ["porton"], puerta="porton", mira=(1, 0.4, 0.4))
for suf, s in LADOS:
    arnes(f"arnesPuerta{suf}", f"Cableado de la puerta {'derecha' if s > 0 else 'izquierda'}", [[50, 92, s * 70], [36, 88, s * 72], [16, 84, s * 72.6], [-20, 92, s * 72.6], [-38, 96, s * 72]], [[[36, 88, s * 72], [42, 114, s * 73.6]], [[16, 84, s * 72.6], [16, 76, s * 72]]],
          "Alimenta el vidrio eléctrico, el seguro y el espejo.", "Va dentro de la puerta.", [f"puerta{suf}"], puerta=f"del{suf}", mira=(0.35, 0.35, s))
