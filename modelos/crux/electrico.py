"""Sistema electrico de 12 voltios."""
from ._moto import cable, en_direccion as d, en_motor, pieza

E, EF, ET = "electrico", ("electrico", "frontal"), ("electrico", "trasera")
CAJA = (-26, 55, -5.8)

S = "Carga y encendido"
pieza("bateria", "Batería 12 V 5 Ah", "bateria", S,
      ("Acumulador de plomo de seis celdas.", "Guarda la energía para el arranque, las luces y la bocina.",
       "Va en su caja, detrás del panel izquierdo."), ["cajaBateria"], E, pos=(-26, 54, -5.8))
pieza("bandaBateria", "Banda de la batería", "bandaBateria", S,
      ("Tira de hule con ganchos.", "Sujeta la batería para que no se mueva.", "Pasa por encima de la batería."),
      ["bateria"], E, pos=(-26, 54, -5.8))
pieza("regulador", "Regulador y rectificador", "regulador", S,
      ("Bloque de aluminio con aletas.",
       "Convierte la corriente alterna del magneto en continua y limita el voltaje para no dañar la batería.",
       "Se atornilla al cuadro, bajo el asiento."), ["cuadro"], E, pos=(-32, 64, 4), giro=(-90, 0, 0), sujeta="1 perno")
pieza("tci", "Unidad de encendido TCI", "encendedor", S,
      ("Módulo electrónico sellado.", "Decide el momento exacto de la chispa según la señal del magneto.",
       "Va bajo el asiento."), ["cuadro"], E, pos=(-45, 67.6, 0))
pieza("bandaTci", "Banda de la unidad TCI", "bandaHule", S,
      ("Funda de hule.", "Sostiene la unidad y la protege de la vibración.", "Rodea la unidad TCI."),
      ["tci"], E, (7.2, 3.6), pos=(-45, 67.6, 0), acostar="z")
pieza("bobina", "Bobina de encendido", "bobina", S,
      ("Transformador con dos devanados de cobre.", "Eleva los 12 voltios a miles de voltios para la bujía.",
       "Va bajo el tanque."), ["cuadro"], E, pos=(20, 61, 4.6), sujeta="2 pernos")
cable("cableBujia", "Cable de bujía", "manguera", S,
      [(20, 58.6, 5), (19.6, 57, 7), (18, 54.4, 11.6), (15.6, 50.6, 14.4), (12.6, 48.8, 13.6)],
      ("Cable grueso con mucho aislante.", "Lleva la alta tensión de la bobina a la bujía.",
       "Va de la bobina al capuchón."), ["bobina", "capuchon"], E, rollo=(9, 1.8, 8))
pieza("capuchon", "Capuchón de la bujía", "capuchon", S,
      ("Conector de hule con resistencia.", "Conecta el cable con la bujía y evita interferencias.",
       "Se presiona sobre la bujía."), ["bujia"], E, marco="cil", pos=(1.2, 16.4, 5.6), giro=(90, 0, 0))

S = "Arranque y protección"
pieza("releArranque", "Relé de arranque", "releArranque", S,
      ("Interruptor electromagnético.", "Deja pasar la corriente fuerte de la batería al motor de arranque.",
       "Va junto a la batería."), ["cuadro"], E, pos=(-38, 61.4, -6))
pieza("portafusible", "Portafusibles", "portafusible", S,
      ("Caja pequeña de plástico con su banda.", "Contiene el fusible principal y uno de repuesto.",
       "Va detrás del panel izquierdo."), ["cuadro"], E, pos=(-37.4, 56.6, -8.8), sujeta="1 banda de hule")
for i, uso in ((1, "Se quema si hay un cortocircuito y protege toda la instalación."),
               (2, "Es el repuesto, por si el principal se quema.")):
    pieza(f"fusible{i}", f"Fusible de 10 A {i}", "fusible", S,
          ("Lámina delgada dentro de plástico transparente.", uso, "Entra en el portafusibles."),
          ["portafusible"], E, pos=(-38.8 + i * 1.1 - 1, 57.2, -8.8), tipo="fusible", cantidad=2)
cable("cableTierra", "Cable negativo de la batería", "tierra", S,
      [(-21.2, 61.4, -7.6), (-19.6, 62.4, -6), (-17.4, 58, -3.4), (-15, 48, -2.4), en_motor(-17, 5.4, -1.6)],
      ("Cable grueso de color negro.", "Cierra el circuito uniendo la batería con el motor y el cuadro.",
       "Va del polo negativo al cárter."), ["bateria", "carterIzq"], E, rollo=(10, 1.8, 9))
cable("cablePositivo", "Cable del motor de arranque", "tierra", S,
      [(-36.7, 64.2, -6), (-34, 65.8, -5), (-26, 63.8, -3), (-14, 60, -3.4), (-6, 51, -3), en_motor(-7, 12.2, 1.6)],
      ("Cable grueso de cobre.", "Alimenta el motor de arranque al presionar el botón.",
       "Va del relé al motor de arranque."), ["releArranque", "motorArranque"], E, rollo=(11, 1.8, 9))

S = "Interruptores"
pieza("switchPrincipal", "Interruptor principal con llave", "interruptorPrincipal", S,
      ("Chapa de contacto con seguro de dirección.", "Conecta la electricidad (ON), la corta (OFF) y traba el manubrio (LOCK).",
       "Se atornilla al puente superior."), ["puenteSuperior"], EF, (), "dir", (6.8, 87.4, 0), sujeta="2 pernos")
for s, clave, lado, uso in (
        (-1, "mandoIzq", "izquierdos", "Manejan la luz alta y baja, las direccionales y la bocina."),
        (1, "mandoDer", "derechos", "Llevan el botón verde que arranca el motor.")):
    pieza(clave, f"Interruptores {lado}", "interruptores", S,
          ("Caja de plástico con botones.", uso, "Se aprieta en el manubrio, junto al puño."),
          ["manubrio"], EF, (s,), "dir", sujeta="2 tornillos")
pieza("frenoSwitchDel", "Interruptor del freno delantero", "interruptorFreno", S,
      ("Botón pequeño.", "Enciende la luz de freno al apretar la palanca derecha.",
       "Va en el soporte de la palanca de freno."), ["soportePalanca1"], EF, ("delantero",), "dir", (-1.6, 103.6, 19.6))
pieza("frenoSwitchTras", "Interruptor del freno trasero", "interruptorFreno", S,
      ("Interruptor de tiro con un resorte.", "Enciende la luz de freno al pisar el pedal.",
       "Va en el cuadro, encima del pedal de freno."), ["cuadro"], E, ("trasero",), pos=(-14.6, 36, 9.2))
for i, z in enumerate((14.6, -14.6), 1):
    pieza(f"cintaCables{i}", f"Banda de cables {i}", "cintaCables", S,
          ("Cincho de hule.", "Sujeta los cables al manubrio para que no cuelguen.",
           "Va en la parte inclinada del manubrio."), ["manubrio"], EF, (), "dir", (-0.4, 96, z),
          (-53 if z > 0 else 53, 0, 0), tipo="cintaCables", cantidad=2)

S = "Faro y tablero"
pieza("cuerpoFaro", "Cuerpo del faro", "cuerpoFaro", S,
      ("Carcasa de plástico con máscara pintada.", "Protege la parte trasera del faro y sus conexiones.",
       "Se atornilla al soporte del faro."), ["soporteFaro"], EF, (), "dir", sujeta="2 pernos, 2 tuercas de corona y 2 gomas")
pieza("focoFaro", "Foco del faro HS1 35/35 W", "foco", S,
      ("Bombilla halógena con dos filamentos.", "Un filamento da la luz baja y el otro la alta.",
       "Entra por detrás de la unidad del faro."), ["unidadFaro"], EF, ("faro",), "dir", (13.6, 82.9, 0), (0, 0, -116), acostar="y",
      sujeta="1 resorte y 1 tapa")
pieza("unidadFaro", "Unidad del faro", "unidadFaro", S,
      ("Reflector con lente transparente.", "Dirige la luz del foco hacia el camino.",
       "Va en el frente del cuerpo del faro."), ["cuerpoFaro"], EF, (), "dir")
pieza("aroFaro", "Aro del faro", "aroFaro", S,
      ("Marco cromado.", "Sujeta la unidad del faro a su cuerpo.", "Rodea el lente por el frente."),
      ["unidadFaro"], EF, (), "dir", sujeta="1 tornillo")
pieza("cajaTableroAbajo", "Caja inferior del tablero", "cajaTablero", S,
      ("Base de plástico negro.", "Protege el velocímetro por debajo.", "Se atornilla al puente superior."),
      ["puenteSuperior"], EF, ("abajo",), "dir", sujeta="2 pernos con brida")
pieza("velocimetro", "Velocímetro con odómetro", "velocimetro", S,
      ("Reloj de aguja con contador de kilómetros y luces testigo.",
       "Muestra la velocidad, el recorrido, el neutro, la luz alta y las direccionales.",
       "Va dentro de la caja del tablero."), ["cajaTableroAbajo"], EF, (), "dir")
for i in range(4):
    x, z = -2 + i * 0.4, -4 + i * 2.6
    pieza(f"focoTablero{i + 1}", f"Foco del tablero {i + 1} (1.7 W)", "foco", S,
          ("Bombilla muy pequeña.", "Ilumina la carátula o una de las luces testigo.",
           "Entra por debajo del velocímetro."), ["velocimetro"], EF, ("tablero",), "dir",
          (11.6 + x * 0.99, 98 + x * 0.1 - 1.7, z), (0, 0, 6), tipo="focoTablero", cantidad=4, acostar="x")
pieza("arnesTablero", "Arnés del tablero", "arnesTablero", S,
      ("Grupo de cables con cuatro portafocos.", "Lleva corriente a los focos del tablero.",
       "Va por debajo del velocímetro."), ["velocimetro"], EF, (), "dir")
pieza("cajaTableroArriba", "Caja superior del tablero", "cajaTablero", S,
      ("Marco con mica transparente.", "Protege la carátula de la lluvia y el polvo.",
       "Cierra el tablero por arriba."), ["velocimetro"], EF, ("arriba",), "dir", sujeta="2 tornillos")

S = "Direccionales"
for clave, zona, x, y, apoyo, grupos, volteo in (
        ("Del", "delantera", 47, 74, "soporteFaro", EF, 0), ("Tras", "trasera", -85, 68.6, "guardabarrosTras", ET, 180)):
    for lado, s in (("derecha", 1), ("izquierda", -1)):
        c = f"{clave}{'D' if s > 0 else 'I'}"
        q = s if not volteo else -s                      # al voltearla cambia de lado
        giro, z = (0, volteo, 0), s * (10.9 if clave == "Del" else 8.4)
        x_mica = 0.4 if not volteo else -0.4
        pieza(f"soporteDir{c}", f"Soporte de direccional {zona} {lado}", "soporteDireccional", S,
              ("Placa de acero.", "Refuerza el punto donde se fija la luz.", f"Va en la zona {zona}, lado de la mano {lado}."),
              [apoyo], grupos, (q,), pos=(x, y, z), giro=giro, tipo=f"soporteDir{clave}{q}", cantidad=2)
        pieza(f"dir{c}", f"Direccional {zona} {lado}", "direccional", S,
              ("Luz ámbar con brazo flexible.", "Avisa hacia qué lado se va a girar.",
               f"Va en la parte {zona}, lado de la mano {lado}."), [f"soporteDir{c}"], grupos, (q,), pos=(x, y, z), giro=giro,
              sujeta="placa y tornillos propios")
        pieza(f"focoDir{c}", f"Foco de direccional {zona} {lado} (10 W)", "foco", S,
              ("Bombilla de 12 voltios y 10 watts.", "Produce la luz intermitente.", "Entra en el portafoco de la direccional."),
              [f"dir{c}"], grupos, ("dir",), pos=(x + x_mica, y, z + s * 9.6), giro=(0, 0, -90 if not volteo else 90),
              tipo="focoDir", cantidad=4, acostar="x")
        pieza(f"mica{c}", f"Mica de direccional {zona} {lado}", "micaDireccional", S,
              ("Tapa de plástico ámbar.", "Da color a la luz y protege el foco.", "Cierra la direccional."),
              [f"focoDir{c}"], grupos, (q,), pos=(x, y, z), giro=giro, sujeta="1 tornillo",
              tapa=[f"focoDir{c}"])

S = "Luz trasera"
COLA = (-89.4, 73.6, 0)
pieza("cubiertaTras", "Cubierta de la luz trasera", "cubiertaTrasera", S,
      ("Cola de plástico pintada.", "Une el asiento con la luz trasera y cubre el cuadro.",
       "Va debajo del asiento, hasta la punta."), ["cuadro"], ET, sujeta="tornillos y 3 gomas pasacables")
pieza("baseTrasera", "Luz trasera (base)", "baseTrasera", S,
      ("Carcasa con reflector cromado.", "Sostiene el foco y refleja su luz hacia atrás.",
       "Se fija al final de la cola."), ["cubiertaTras"], ET, pos=COLA, sujeta="2 tuercas con brida")
pieza("focoTrasero", "Foco trasero 21/5 W", "foco", S,
      ("Bombilla con dos filamentos.", "El de 5 W es la luz de posición; el de 21 W, la de freno.",
       "Entra en el centro del reflector."), ["baseTrasera"], ET, ("cola",), pos=(-89.8, 73.6, 0), giro=(0, 0, 90), acostar="x")
pieza("juntaTrasera", "Empaque de la luz trasera", "juntaTrasera", S,
      ("Aro de hule.", "Evita que entre agua a la luz.", "Va entre la base y la mica roja."),
      ["baseTrasera"], ET, pos=(-90.05, 73.6, 0))
pieza("micaTrasera", "Mica trasera roja", "micaTrasera", S,
      ("Tapa de plástico rojo con una ventana inferior.", "Da el color rojo e ilumina la placa.",
       "Cierra la luz trasera."), ["focoTrasero", "juntaTrasera"], ET, pos=COLA, sujeta="2 tornillos",
      tapa=["focoTrasero", "juntaTrasera"])
pieza("cableTrasero", "Cable de la luz trasera", "cableLuz", S,
      ("Tres cables con conector.", "Lleva corriente al foco trasero.", "Va de la luz trasera al arnés principal."),
      ["baseTrasera"], ET, ([(-83.4, 73, 0), (-80, 71.6, 0.4), (-74, 71, 1), (-68, 70.4, 0.6)],))

S = "Señales y arnés"
pieza("releDir", "Relé de direccionales", "releDireccionales", S,
      ("Cápsula pequeña con dos terminales.", "Corta y conecta la corriente para que las direccionales parpadeen.",
       "Va bajo el asiento."), ["cuadro"], E, pos=(-54, 69.4, 5.6))
pieza("bocina", "Bocina", "bocina", S,
      ("Disco metálico con una membrana.", "Da el aviso sonoro al presionar el botón amarillo.",
       "Va al frente, junto al tubo de dirección."), ["cuadro"], E, pos=(43.4, 56, -9.6), sujeta="1 perno con brida")
cable("arnes", "Arnés principal", "arnes", S,
      [d(10, 80, 0), d(6, 76, 3.4), (36, 68, 4), (20, 69, 3.4), (4, 65, 3.2), (-12, 63.8, 3.6), (-30, 67, 1.6), (-50, 69.6, 3), (-66, 70.6, 1), None,
       d(6, 76, 3.4), d(9, 84, 4), d(9, 89, 3), None,
       (36, 68, 4), (40, 62, -4), (40.8, 56.6, -8.8), None,
       (20, 69, 3.4), (21, 66, 5.4), (21.6, 63.4, 4.8), None,
       (-12, 63.8, 3.6), (-13, 58, -2), (-10, 50, -7), en_motor(-8.4, 13, -9), en_motor(-6, 9.6, -10.4), None,
       (-12, 63.8, 3.6), (-14, 56, 8.8), (-14, 47, 9.6), (-13, 42, 9.6), None,
       (-30, 67, 1.6), (-32, 63, 3), (-32, 61.6, 3.8), None,
       (-30, 67, 1.6), (-35, 64, -3), (-37.6, 60, -5.8), None,
       (-30, 67, 1.6), (-37, 67.8, 0.8), (-41, 67.6, 0)],
      ("Mazo de cables forrado con ramales y conectores.",
       "Es el sistema nervioso de la moto: une la batería, los interruptores, las luces y el encendido.",
       "Recorre el cuadro desde el faro hasta la luz trasera."), ["cuadro"], E, rollo=(22, 5, 18))
