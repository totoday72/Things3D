"""Sistema electrico de 12 voltios: bateria, encendido TCI, carga, pitos y luces."""
from ._moto import cable, en_cilindro, en_direccion as d, en_motor, pieza, serie

E, EF, ET = "electrico", ("electrico", "frontal"), ("electrico", "trasera")
CAUCHO = "Pieza de hule."
BAT = (-42, 72.6, 0)

S = "Batería y arranque"
pieza("soporteBat", "Soporte de la batería", "aSoporteBateria", S, ("Caja de plástico.", "Protege y sostiene la batería.", "Va debajo del sillín, en el chasis."), ["cuadro"], E, pos=BAT, sujeta="2 tornillos")
pieza("bateria", "Batería de 12 V y 9 Ah", "aBateria", S, ("Batería sellada, sin mantenimiento.", "Guarda la energía para el arranque, el encendido y las luces.", "Va en su soporte, debajo del sillín."), ["soporteBat"], E, pos=BAT)
pieza("platinaBat", "Platina de la batería", "aPlatinaBateria", S, ("Banda de acero.", "Sujeta la batería para que no salte.", "Pasa por encima de la batería."), ["bateria"], E, pos=BAT, sujeta="1 tornillo M6")
pieza("relayArr", "Relay de arranque", "hReleArranque", S, ("Interruptor electromagnético.", "Deja pasar la corriente fuerte de la batería al motor de arranque.", "Va detrás de la tapa izquierda."), ["cuadro"], E, pos=(-31.4, 68, -8.4))
pieza("cauchoRelay", "Caucho del relay", "bandaHule", S, ("Funda de hule.", "Sostiene el relay y quita la vibración.", "Rodea el relay."), ["relayArr"], E, (4.1, 5.2), pos=(-31.4, 68, -8.4), acostar="z")
S = "Fusibles y relays"
for i, (a, z, uso) in enumerate(((15, 6.6, "Protege la carga y el arranque."), (10, 9, "Protege las luces, el pito y el tablero.")), 1):
    pieza(f"fusible{i}", f"Fusible de {a} A con su base", "aPortaFusible", S, ("Lámina delgada dentro de una base de plástico.", uso + " Se quema antes que los cables.", "Va detrás de la tapa derecha."), ["cuadro"], E, (a,), pos=(-31, 69, z))
pieza("relayPaso", "Relay de paso", "hReleDir", S, ("Interruptor electromagnético pequeño.", "Alimenta la luz alta sin cargar el comando.", "Va detrás de la tapa derecha."), ["cuadro"], E, pos=(-35.4, 74.4, 8.4))
pieza("flasher", "Flasher", "hReleDir", S, ("Módulo electrónico pequeño.", "Hace parpadear las direccionales.", "Va debajo del sillín."), ["cuadro"], E, pos=(-49.6, 77.8, -5.4))

S = "Encendido"
pieza("tci", "TCI (unidad de encendido)", "aTci", S, ("Módulo electrónico sellado.", "Decide el momento exacto de la chispa según la velocidad del motor.", "Va debajo del sillín, detrás de la batería."), ["cuadro"], E, pos=(-54.4, 77, 0), giro=(0, 0, 20), sujeta="2 tornillos")
pieza("bobina", "Bobina de encendido", "aBobina", S, ("Transformador con dos devanados de cobre.", "Eleva los 12 voltios a miles de voltios para la bujía.", "Va bajo el tanque, a la izquierda."), ["cuadro"], E, pos=(16, 75, -4.6), giro=(0, 180, 0), sujeta="2 tornillos M6")
pieza("capuchon", "Capuchón de la bujía", "hCapuchon", S, ("Conector de hule con resistencia.", "Conecta el cable con la bujía y evita interferencias.", "Se presiona sobre la bujía."), ["bujia", "motorArmado"], E, marco="aCil", pos=(0, 18.9, 6.2), giro=(62, 0, 0))
pieza("polvoBujia", "Guardapolvo del capuchón", "hAnillo", S, ("Aro de hule.", "Evita que entre agua a la bujía.", "Va en la punta del capuchón."), ["capuchon"], E, ("hule", 1.4, 0.95, 0.5, "y"), marco="aCil", pos=(0, 19.1, 6.6), giro=(62, 0, 0))
cable("cableBujia", "Cable de alta", "manguera", S, [(16, 72.8, -4.6), (19, 70.6, -2), (20, 69, 6), (17, 64, 13), en_cilindro(0, 22, 12.6)], ("Cable grueso con mucho aislante.", "Lleva la alta tensión de la bobina a la bujía.", "Va de la bobina al capuchón."), ["bobina", "capuchon"], E, rollo=(9, 1.8, 8))
serie(2, "antiBujia", "Antivibrante del cable de bujía", "hAnillo", S, (CAUCHO, "Evita que el cable roce el motor.", "Rodea el cable de alta."), ["cableBujia"], E, args=lambda i: ("hule", 0.9, 0.5, 0.8), pos=lambda i: ((19.6, 69.6, 2.4), (18.6, 66.6, 9.8))[i], giro=lambda i: ((0, 0, 0), (30, 0, 0))[i])
S = "Carga"
pieza("regulador", "Regulador rectificador", "hRegulador", S, ("Bloque de aluminio con aletas.", "Convierte la corriente alterna del generador en continua y limita el voltaje.", "Va detrás de la tapa izquierda, donde le da el aire."), ["cuadro"], E, pos=(-24.6, 60, -10.2), giro=(0, 180, 0), sujeta="2 tornillos M6")
S = "Señales"
for i, (s, l, tono) in enumerate(((1, "derecho", "agudo"), (-1, "izquierdo", "grave")), 1):
    pieza(f"pito{i}", f"Pito {l}", "aPito", S, ("Disco metálico con una membrana.", f"Da el aviso sonoro. Es el de tono {tono}.", f"Va al frente, del lado {l} del chasis."), ["cuadro"], E, (s,), pos=(44, 69.4, s * 5.4), giro=(0, 0, 0), sujeta="1 tornillo M6")

S = "Direccionales"
for i, (s, l) in enumerate(((1, "derecha"), (-1, "izquierda")), 1):
    for zona, nombre, pos, giro, apoyo, grupos, sentido in (("D", "delantera", (47, 82, s * 13.6), (0, 0, 0), f"cubFarola{i}", EF, s), ("T", "trasera", (-91, 73.6, s * 8.4), (0, 180, 0), "portaPlaca", ET, -s)):
        def en(z, x=0, y=0):
            return (pos[0] + (x if zona == "D" else -x), pos[1] + y, pos[2] + s * z)
        pieza(f"dir{zona}{i}", f"Direccional {nombre} {l}", "aDireccional", S, ("Caja de plástico con brazo flexible.", "Avisa hacia qué lado se va a girar.", f"Va {'al frente' if zona == 'D' else 'atrás'}, del lado de la mano {l}."), [apoyo], grupos, (sentido,), pos=pos, giro=giro, sujeta="1 tuerca")
        pieza(f"bombilloDir{zona}{i}", f"Bombillo de la direccional {nombre} {l}", "aBombilloAmbar", S, ("Bombillo ámbar de 10 W.", "Es la luz que parpadea.", "Va dentro de la direccional."), [f"dir{zona}{i}"], grupos, pos=en(5.6, 0.4, 0.3), giro=(0, 0 if s > 0 else 180, 0), tipo="bombilloDir", cantidad=4)
        pieza(f"lenteDir{zona}{i}", f"Lente de la direccional {nombre} {l}", "aLenteDir", S, ("Mica de plástico.", "Protege el bombillo y reparte la luz.", "Cierra la direccional."), [f"bombilloDir{zona}{i}"], grupos, (sentido, zona == "T"), pos=pos, giro=giro, sujeta="1 tornillo", tapa=[f"bombilloDir{zona}{i}"])
serie(4, "antiDir", "Antivibrante de la direccional", "hAnillo", S, (CAUCHO, "Deja que la direccional se doble sin romperse.", "Va en la base de cada direccional delantera."), ["platinaDir1", "platinaDir2"], EF, args=lambda i: ("hule", 1.2, 0.75, 0.5), pos=lambda i: (47, 82, (12.4, 13, -12.9, -13.5)[i]))

S = "Luz trasera"
STOP = (-86.8, 90.6, 0)
pieza("platinaStop", "Platina del stop", "hPlacaMontaje", S, ("Lámina de acero.", "Sostiene la luz trasera.", "Va dentro de la cola."), ["cuadro"], ET, (6, 2.4), pos=(-82.4, 89.6, 0), giro=(0, 90, 0), sujeta="2 tornillos")
serie(2, "antiStop", "Antivibrante del stop", "hAnillo", S, (CAUCHO, "Quita la vibración de la luz.", "Va entre la luz y su platina."), ["platinaStop"], ET, args=lambda i: ("hule", 0.8, 0.45, 0.7), pos=lambda i: (-83.4, 89.6, (1.5, -1.5)[i]), giro=lambda i: (0, 90, 0))
serie(2, "bujeStop", "Buje del stop", "hAnillo", S, ("Tubo corto de acero.", "Impide que el tornillo aplaste la goma.", "Va dentro del antivibrante."), ["antiStop1", "antiStop2"], ET, args=lambda i: ("zinc", 0.44, 0.28, 0.8), pos=lambda i: (-83.4, 89.6, (1.5, -1.5)[i]), giro=lambda i: (0, 90, 0))
pieza("stop", "Stop LED", "aStop", S, ("Luz roja de diodos LED.", "Marca la posición de noche y brilla más al frenar.", "Va en la punta de la cola."), ["platinaStop", "bujeStop1", "bujeStop2"], ET, pos=STOP, giro=(0, 0, 12), sujeta="2 tuercas")
pieza("luzPlaca", "Luz de la placa", "aLuzPlaca", S, ("Lámpara pequeña.", "Ilumina la matrícula.", "Va encima de la placa."), ["portaPlaca", "bombilloPlaca"], ET, pos=(-101.4, 71.6, 0), giro=(0, 0, 40), sujeta="2 tornillos", tapa=["bombilloPlaca"])
pieza("bombilloPlaca", "Bombillo de la placa (5 W)", "aBombilloPlaca", S, ("Bombillo pequeño.", "Da la luz blanca de la placa.", "Va dentro de su lámpara."), ["portaPlaca"], ET, pos=(-101.4, 71.6, 0), giro=(0, 0, 40))

S = "Cables"
cable("cableTierra", "Cable negativo de la batería", "tierra", S, [(-39.6, 77.4, -5.4), (-34, 76, -8), (-24, 71, -8.4), (-20, 60, -8.8), (-16, 50, -7), (-15, 46, -4.4)], ("Cable grueso de color negro.", "Cierra el circuito uniendo la batería con el motor.", "Va del polo negativo al motor."), ["bateria", "motorArmado", "carterIzq"], E, rollo=(10, 1.8, 9))
cable("cablePositivo", "Cable positivo de la batería", "tierra", S, [(-39.6, 77.4, 5.4), (-36, 77, 2), (-33.4, 74, -6), (-32.4, 71.4, -8.4)], ("Cable grueso de cobre.", "Lleva la corriente de la batería al relay.", "Va del polo positivo al relay de arranque."), ["bateria", "relayArr"], E, rollo=(7, 1.8, 6))
ARR = en_motor(-8, 12.4, 2.6)
cable("cableArr", "Cable del motor de arranque", "tierra", S, [(-30.4, 71, -8.4), (-24, 69, -9.2), (-15, 60, -8.6), (-9.6, 54, -4), ARR], ("Cable grueso de cobre.", "Alimenta el motor de arranque.", "Va del relay al motor de arranque."), ["relayArr", "motorArmado", "arranque"], E, rollo=(8, 1.8, 7))
T = [d(10, 88, -3), d(6, 80, -3.6), (38, 77, -3.6), (22, 80.6, -3.6), (2, 78, -3.8), (-12, 75.6, -4.8), (-24, 73.6, -7.4), (-34, 76, -6), (-48, 79.6, -3), (-66, 83, 0), (-82, 86.6, 0)]
cable("instalacion", "Instalación eléctrica", "arnes", S,
      [*T, None,
       d(10, 88, -3), (50, 78, -2), (52, 79, 0), None,
       d(10, 88, -3), d(8.6, 97, -3), (42, 95, 0), None,
       d(10, 88, -3), (46, 80, 6), (47, 82, 11.4), None,
       d(10, 88, -3), (46, 80, -8), (47, 82, -11.4), None,
       (38, 77, -3.6), (40, 73, -4.4), (42, 71, -5), None,
       (22, 80.6, -3.6), (18, 78, -4.4), (15, 77, -4.6), None,
       (-12, 75.6, -4.8), (-14, 66, -9.6), (-12, 54, -9.6), (-6, 47, -11), None,
       (-24, 73.6, -7.4), (-25, 67, -8.6), (-24.6, 64.6, -9.6), None,
       (-34, 76, -6), (-33, 75.4, 4), (-31.4, 71.6, 7.6), None,
       (-48, 79.6, -3), (-50, 79, 0), (-51, 78, 0), None,
       (-82, 86.6, 0), (-88, 80, 0), (-98, 73.4, 0)],
      ("Mazo de cables forrado con ramales y conectores.", "Une la batería, el encendido, los comandos y las luces.", "Recorre el chasis desde la farola hasta el stop."), ["cuadro"], E, rollo=(24, 5, 20))
serie(4, "abrazaRamal", "Abrazadera del ramal", "cintaCables", S, ("Cincho de hule.", "Sujeta los cables al chasis.", "Va en varios puntos de la instalación."), ["instalacion"], E, pos=lambda i: ((28, 79.4, -3.6), (8, 78.8, -3.7), (-18, 74.6, -6), (-58, 81.4, -1.5))[i], giro=lambda i: ((0, 90, 0), (0, 90, 0), (0, 70, 0), (0, 100, 0))[i])
pieza("guiaRamal", "Guía del ramal", "hGuiaAlambre", S, ("Alambre doblado.", "Separa los cables de la dirección.", "Va al frente del chasis."), ["cuadro"], E, (1.2,), pos=(38, 77.6, -3.6), giro=(0, 0, 60))
