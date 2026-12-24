"""Sistema electrico: bateria de litio, computadoras, encendido, ABS, conectividad y luces."""
from ._moto import BUJE, HULE, LADOS, cable, en_cilindro, en_direccion as d, en_motor, foto, pieza, serie

E, EF, ET, EC = "electrico", ("electrico", "frontal"), ("electrico", "trasera"), ("electrico", "chasis")
BAT = (-50, 72.6, 0)

S = "Batería y arranque"
pieza("cajaBat", "Caja inferior de la batería", "atCajaBateria", S, ("Caja de plástico.", "Sostiene la batería y las computadoras.", "Va debajo del asiento, en el subchasis."), ["subchasis"], E, ("caja",), pos=BAT, sujeta="4 pernos")
pieza("bateria", "Batería de litio (12 V, 6 Ah)", "atBateria", S, ("Batería de iones de litio. Pesa casi la tercera parte que una de plomo.", "Guarda la energía para el arranque, las computadoras y las luces.", "Va en su caja, debajo del asiento."), ["cajaBat"], E, pos=BAT)
pieza("tapaBat", "Tapa de la caja de la batería", "atCajaBateria", S, ("Tapa de plástico.", "Protege los bornes.", "Va sobre la batería."), ["bateria"], E, ("tapa",), pos=(-50, 78, 0), sujeta="2 pernos")
pieza("soporteBat", "Soporte derecho de la caja", "atCajaBateria", S, ("Placa de acero.", "Refuerza la caja.", "Va del lado derecho."), ["cajaBat"], E, ("soporte",), pos=(-50, 71, 7.4), giro=(0, 90, 0), sujeta="2 pernos")
pieza("ojalBat", "Ojal del cable", "hTaponGoma", S, (HULE, "Protege los cables de la orilla.", "Va en la caja."), ["cajaBat"], E, pos=(-45.4, 72, 4), giro=(0, 90, 0))
pieza("releArr", "Interruptor magnético de arranque", "hReleArranque", S, ("Interruptor electromagnético.", "Deja pasar la corriente fuerte de la batería al motor de arranque.", "Va junto a la batería."), ["cajaBat"], E, pos=(-59, 74.6, -6))
pieza("tapaRele", "Tapa del interruptor de arranque", "atTapaRele", S, ("Capucha de hule.", "Aísla los bornes.", "Va arriba del interruptor."), ["releArr"], E, pos=(-59, 78.4, -6))
pieza("huleRele", "Hule del interruptor de arranque", "bandaHule", S, ("Funda de hule.", "Sostiene el interruptor.", "Rodea el interruptor."), ["releArr"], E, (4.1, 5.2), pos=(-59, 74.6, -6), acostar="z")
S = "Fusibles y relés"
CF = (-59.6, 77, 5.4)
pieza("cajaFus", "Caja de fusibles", "hCajaFusibles", S, ("Caja de plástico con tapa.", "Guarda los fusibles y sus repuestos.", "Va debajo del asiento, a la derecha."), ["subchasis"], E, pos=CF)
for i, (a, x, n, uso) in enumerate(((10, 0, 10, "Protegen las luces, la pantalla y las computadoras."), (15, 0, 4, "Protegen los ventiladores y los puños calientes."), (20, 0, 3, "Protegen la inyección y la caja DCT."), (30, 0, 4, "Protegen el ABS y toda la instalación.")), 1):
    pieza(f"fusible{a}", f"Fusible de {a} A", "atFusible", S, ("Lámina delgada dentro de plástico de color.", uso, f"Va en la caja de fusibles. La moto trae {n}; aquí va uno de cada tipo."), ["cajaFus"], E, (a,), pos=(round(CF[0] - 3 + i * 1.2, 2), CF[1] + 1.8, CF[2]), cantidad=n)
for clave, nombre, n, base, tot, uso in (("relePot", "Relé de potencia", 2, 0, 2, "Conecta las cargas fuertes, como la inyección y el ABS."), ("rele", "Relé", 4, 2, 4, "Conecta los ventiladores, los faros y la bomba de gasolina."), ("releSusp", "Relé de la suspensión", 2, 6, 2, "Alimenta la suspensión electrónica.")):
    serie(n, clave, nombre, "atRele", S, ("Interruptor que se mueve con un electroimán.", uso, "Va debajo del asiento trasero."), ["subchasis"], E, args=lambda i, b=base: (f"{b + i + 1}",), pos=lambda i, b=base: (round(-69 - (b + i) // 2 * 3, 2), round(83.4 + (b + i) // 2 * 1.0, 2), (5.6, 8.4)[(b + i) % 2]))
S = "Computadoras"
pieza("bandejaEcu", "Bandeja de las computadoras", "atBandejaBobinas", S, ("Bandeja de plástico.", "Sostiene las computadoras.", "Va debajo del asiento."), ["subchasis"], E, pos=(-70, 81.4, -2), giro=(0, 0, -20))
for clave, nombre, que, uso, pos in (("ecu", "Computadora del motor (PGM-FI)", "ecu", "Decide la gasolina, la chispa y el acelerador. También maneja la caja DCT y el control de tracción.", (-70, 83.2, -3)), ("bcu", "Computadora de la carrocería (BCU)", "bcu", "Maneja las luces, los mandos y el antirrobo.", (-81, 88.4, -2)), ("cpuSusp", "Computadora de la suspensión", "susp", "Ajusta la dureza de las dos suspensiones mientras la moto se mueve.", (-40, 77.4, -5.4))):
    pieza(clave, nombre, "atComputadora", S, ("Módulo electrónico sellado.", uso, "Va debajo del asiento."), ["bandejaEcu"] if que == "ecu" else ["subchasis"], E, (que,), pos=pos, giro=(0, 0, -20))
serie(2, "huleImu", "Hule de la unidad de inercia", "hTope2", S, (HULE, "Aísla la unidad de la vibración.", "Va debajo de la unidad."), ["subchasis"], E, args=lambda i: (1.6, 0.6, 1.6), pos=lambda i: (-31.4, 74.6, (2, -2)[i]))
pieza("imu", "Unidad de medición de inercia", "atImu", S, ("Sensor de seis ejes.", "Mide la inclinación de la moto para ajustar el ABS, la tracción y las luces de curva.", "Va cerca del centro de la moto."), ["huleImu1", "huleImu2"], E, pos=(-31.4, 76, 0), sujeta="2 pernos")
S = "Encendido"
pieza("bandejaBob", "Bandeja de las bobinas", "atBandejaBobinas", S, ("Bandeja de plástico.", "Sostiene las cuatro bobinas.", "Va debajo del tanque."), ["cuadro"], E, pos=(16, 87, 0), sujeta="2 pernos")
CZ = (-5.3, 5.3)
for k in range(4):
    c, z = k % 2 == 0, CZ[k // 2]
    x, zb = (18.2, z + 1.2) if c else (13.6, z - 1.2)
    lado = ("izquierdo", "derecho")[k // 2]
    pieza(f"bobina{k + 1}", f"Bobina {'central' if c else 'lateral'} del cilindro {lado}", "atBobina", S, ("Transformador con dos devanados de cobre.", "Eleva los 12 voltios a miles de voltios para la bujía.", "Va en la bandeja, debajo del tanque. Hay una por bujía."), ["bandejaBob"], E, (c,), pos=(x, 89.4, zb), tipo=f"bobina{int(c)}", cantidad=2)
    p = en_cilindro(0, 33.4, z) if c else en_cilindro(11.6, 25, z - 2.6)
    g = (0, 0, -10) if c else (0, 0, -72)
    pieza(f"capuchon{k + 1}", f"Capuchón de la bujía {k + 1}", "hCapuchon", S, ("Conector de hule con resistencia.", "Conecta el cable con la bujía y evita interferencias.", "Se presiona sobre la bujía."), [f"bujia{k + 1}", "motorArmado"], E, pos=p, giro=g, tipo="capuchon", cantidad=4)
    q = en_cilindro(0, 38, z) if c else en_cilindro(14.4, 27, z - 2.6)
    cable(f"cableBujia{k + 1}", f"Cable de bujía {k + 1}", "manguera", S, [(x, 86.4, zb), (x + (2 if c else 8), 84.6, zb), (q[0] + (2 if c else 1.4), q[1] + 1.4, q[2]), q], ("Cable grueso con mucho aislante.", "Lleva la alta tensión de la bobina a la bujía.", "Va de la bobina al capuchón."), [f"bobina{k + 1}", f"capuchon{k + 1}"], E)
serie(2, "huleBob", "Hule de los cables de bujía", "hBloque", S, (HULE, "Separa los cables del tanque.", "Va en la bandeja."), ["bandejaBob"], E, args=lambda i: (2, 0.8, 2, "hule"), pos=lambda i: (16, 87.8, (0, 7.4)[i]))
S = "Carga y señales"
pieza("regulador", "Regulador y rectificador", "hRegulador", S, ("Bloque de aluminio con aletas.", "Convierte la corriente alterna del generador en continua y limita el voltaje.", "Va al frente, donde le da el aire."), ["cuadro", "cruceta"], EC, pos=(34.6, 57.4, 0), giro=(0, 90, 0), sujeta="2 pernos")
pieza("diodo", "Diodo de tres vías", "hDiodo", S, ("Pieza electrónica pequeña.", "Deja pasar la corriente en un solo sentido, para el seguro de arranque.", "Va en el arnés."), ["arnes"], E, pos=(-64, 80.6, 1))
pieza("bocina", "Bocina", "hBocina", S, ("Disco metálico con una membrana.", "Da el aviso sonoro.", "Va al frente, debajo de la dirección."), ["cuadro"], E, pos=(37.4, 71, 0), sujeta="1 perno")
pieza("modulador", "Módulo ABS", "hModuloAbs", "Frenos ABS", ("Bloque de aluminio con válvulas, un motor y una computadora.", "Suelta y aplica el freno muchas veces por segundo para que la rueda no se trabe, aun en curva. El ABS trasero se puede apagar para tierra.", "Va debajo del tanque, al frente."), ["cajaAbs", "huleAbs1", "huleAbs2"], E, pos=(25.4, 88.4, 0), sujeta="2 pernos")
pieza("cajaAbs", "Caja del módulo ABS", "hBandeja", "Frenos ABS", ("Base de plástico.", "Sostiene el módulo.", "Va detrás del tubo de dirección."), ["cuadro"], E, pos=(25.4, 82.8, 0))
serie(2, "huleAbs", "Hule del módulo ABS", "hTope2", "Frenos ABS", (HULE, "Aísla el módulo de la vibración.", "Va debajo del módulo."), ["cajaAbs"], E, args=lambda i: (1.8, 0.8, 1.8), pos=lambda i: (25.4, 84, (3, -3)[i]))
serie(2, "collarAbs", "Buje del módulo ABS", "hAnillo", "Frenos ABS", (BUJE, "Impide aplastar el hule.", "Va dentro del hule."), ["huleAbs1", "huleAbs2"], E, args=lambda i: ("zinc", 0.45, 0.3, 1, "y"), pos=lambda i: (25.4, 83.6, (3, -3)[i]))
S = "Conectividad"
US = foto(39, 122.6, 11.4)
pieza("gps", "Antena de GPS", "atGps", S, ("Módulo pequeño con cable.", "Da la posición exacta para los mapas y la hora.", "Va delante de la pantalla."), ["soporteTft"], EF, pos=foto(49.6, 133, 0), giro=(0, 0, -30), sujeta="1 soporte")
pieza("usb", "Caja del puerto USB", "atUsb", S, ("Caja de plástico con conector.", "Carga el teléfono y lo une a la pantalla.", "Va a la derecha de la pantalla."), ["soporteTft"], EF, ("caja",), pos=US)
pieza("tapaUsb", "Tapa del puerto USB", "atUsb", S, ("Tapa de hule.", "No deja entrar agua al conector.", "Va sobre el puerto."), ["usb"], EF, ("tapa",), pos=(US[0], US[1] + 2, US[2]))
pieza("cableUsb", "Cable USB", "atUsb", S, ("Cable con conector.", "Lleva los datos del teléfono a la pantalla.", "Va debajo del puerto."), ["usb"], EF, ("cable",), pos=(US[0], US[1] - 2.2, US[2]))
S = "Direccionales"
DT = (-101, 78)
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"dirD{i}", f"Direccional delantera {lf}", "atDireccionalFaro", S, ("Tira de LED ámbar.", "Avisa hacia qué lado se va a girar. Se apaga sola después de la curva y parpadea rápido si se frena de golpe.", "Va dentro del faro, junto a la luz de día."), ["faro"], EF, (s,))
    pieza(f"dirT{i}", f"Direccional trasera {lf}", "atDireccional", S, ("Luz LED ámbar.", "Avisa hacia qué lado se va a girar.", "Va a un lado del guardabarros trasero."), ["guardaTrasA"], ET, (s, True), pos=(*DT, s * 5.4), sujeta="1 tuerca")
    pieza(f"huleDir{i}", f"Hule de la direccional {i}", "hAnillo", S, (HULE, "Deja que la luz se doble sin romperse.", "Va en la base de la direccional."), [f"dirT{i}"], ET, ("hule", 1.3, 0.7, 0.5), pos=(*DT, round(s * 4.8 - 0.25, 2)), tipo="huleDir", cantidad=2)
    pieza(f"collarDir{i}", f"Buje de la direccional {i}", "hAnillo", S, (BUJE, "Impide aplastar el hule.", "Va dentro del hule."), [f"huleDir{i}"], ET, ("zinc", 0.68, 0.4, 0.7), pos=(*DT, round(s * 4.7 - 0.35, 2)), tipo="collarDir", cantidad=2)
S = "Luz trasera"
LT = (-97.6, 90.4, 0)
serie(2, "huleStop", "Hule de la luz trasera", "hTope2", S, (HULE, "Quita la vibración.", "Va en los puntos de fijación."), ["subchasis", "guardaTrasA"], ET, args=lambda i: (1.4, 0.7, 1.4), pos=lambda i: (LT[0] + 3.4, LT[1] - 2, (4, -4)[i]))
serie(2, "collarStop", "Buje de la luz trasera", "hAnillo", S, (BUJE, "Impide aplastar el hule.", "Va dentro del hule."), ["huleStop1", "huleStop2"], ET, args=lambda i: ("zinc", 0.42, 0.28, 0.9, "y"), pos=lambda i: (LT[0] + 3.4, LT[1] - 2.4, (4, -4)[i]))
pieza("stop", "Luz trasera LED", "atStop", S, ("Barra de LED rojos.", "Marca la posición de noche y brilla más al frenar.", "Va en la punta de la cola."), ["huleStop1", "huleStop2"], ET, pos=LT, sujeta="2 pernos")
pieza("luzPlaca", "Luz de la placa", "atLuzPlaca", S, ("Lámpara pequeña.", "Ilumina la matrícula.", "Va encima de la placa."), ["guardaTrasA"], ET, pos=(-117.4, 71.6, 0), giro=(0, 0, 30))
pieza("tapaLuzPlaca", "Soporte de la luz de placa", "atPlaquita", S, ("Pieza de plástico.", "Sostiene la luz de la placa.", "Va en el guardabarros."), ["luzPlaca"], ET, (5, 3), pos=(-116.4, 72.4, 0), giro=(0, 90, 30))
pieza("swicheStopT", "Interruptor del freno trasero", "interruptorFreno", "Carga y señales", ("Interruptor con resorte.", "Enciende la luz al pisar el freno.", "Va en el soporte del estribo derecho."), ["soportePie1"], ET, pos=(-19.6, 40.8, 20.6))
pieza("sensorRuedaT", "Sensor de velocidad trasero", "hSensorRueda", "Frenos ABS", ("Sensor magnético.", "Le dice al ABS y al control de tracción a qué velocidad gira la rueda trasera.", "Va en el soporte de la mordaza trasera."), ["basculante"], ET, pos=(-77, 35.6, 8.3), giro=(0, 0, 30), sujeta="1 perno")

S = "Cables"
cable("cableTierra", "Cable negativo de la batería", "tierra", S, [(-47.8, 77.4, -4.9), (-45, 78.4, -8), (-36, 74.6, -10), (-26, 70, -11), (-20, 60, -10.6), en_motor(-26, 4, -9.6)], ("Cable grueso negro.", "Cierra el circuito uniendo la batería con el motor.", "Va del polo negativo al cárter."), ["bateria", "motorArmado", "carterSup"], E)
marcha = en_motor(-10.6, 12.4, -1)
cable("cablePositivo", "Cable del motor de arranque", "tierra", S, [(-58, 77, -6), (-52, 80, -8.4), (-40, 74.6, -11), (-28, 73, -11), (-16, 68, -7), (marcha[0], marcha[1] + 3, -1), marcha], ("Cable grueso de cobre.", "Alimenta el motor de arranque.", "Va del interruptor magnético al motor de arranque."), ["releArr", "motorArmado", "motorArr"], E)
cable("cableBatRele", "Cable positivo de la batería", "tierra", S, [(-47.8, 77.4, 4.9), (-48, 79.6, 2), (-54, 80.6, -4), (-59.6, 77, -6)], ("Cable grueso rojo.", "Lleva la corriente al interruptor de arranque.", "Va del polo positivo al interruptor magnético."), ["bateria", "releArr"], E)
P = (-66, 84, 2)
cable("arnes", "Arnés principal", "arnes", S, [
    (46, 110, -3), (40, 104, -5), (30, 95.4, -7), (18, 92.6, -9.4), (2, 90.4, -11), (-12, 80, -11.6), (-24, 76.6, -10), (-40, 79.6, -8.6), (-56, 82, -3), P, (-82, 90, 3), (-93, 91.4, 1.4), None,
    (40, 104, -5), (42, 112, -5), (41.6, 117, -2), None, (30, 95.4, -7), (31, 88, -4), (30, 87, -1), None, (30, 95.4, -7), (38, 82, -3), (37.6, 75, -1), (35, 62, 0), None,
    (18, 92.6, -9.4), (16.6, 91.4, -7), None, (-12, 80, -11.6), (-12, 74, -12), (-10, 64, -11), en_motor(-14, 10, -12), en_motor(-16, 2, -12.6), None,
    (-40, 79.6, -8.6), (-41, 79, -6), None, (-56, 82, -3), (-60, 80.6, 2), (-60, 79, 5), None, (-93, 91.4, 1.4), (-103, 84, 1), (-113, 74.6, 0.6)],
    ("Mazo de cables forrado, con ramales y conectores.", "Es el sistema nervioso de la moto: une las computadoras, los sensores y las luces.", "Recorre el chasis desde los faros hasta la luz trasera."), ["cuadro", "subchasis"], E, rollo=(26, 5, 20))
cable("arnesDel", "Arnés delantero", "arnesFino", S, [(46, 110, -3), foto(50, 112, -2), foto(54, 107, 0), None, foto(50, 112, -2), foto(52, 104, -7), foto(55, 100, -7), None, foto(50, 112, -2), foto(52, 104, 7), foto(55, 100, 7), None, (46, 110, -3), foto(45, 122, 0), foto(44, 126, 0)], ("Mazo de cables delgado.", "Une los faros, las direccionales y la pantalla.", "Va dentro del carenado."), ["soporteFrente", "arnes"], EF)
cable("arnesIny", "Arnés de la inyección", "arnesFino", S, [(-12, 80, -11.6), (-13, 75.6, -7), en_cilindro(-16.4, 32, -5.3), None, (-13, 75.6, -7), en_cilindro(-17, 34, 0), en_cilindro(-16.4, 32, 5.3), None, en_cilindro(-17, 34, 0), en_cilindro(-11, 36.6, -4), en_cilindro(-9.6, 35.4, -7.4)], ("Mazo de cables delgado.", "Une los inyectores y los sensores con la computadora.", "Va sobre los cuerpos de aceleración."), ["cuerpos", "motorArmado", "arnes"], E)
cable("arnesMandos", "Cables de los mandos", "arnesFino", S, [(40, 104, -5), d(8, 112, -6), d(8.6, 121, -10), d(4, 129.4, -18), d(-3.6, 130.4, -29), None, d(8, 112, -6), d(8.6, 121, 8), d(4, 129.4, 18), d(-3.6, 130.4, 27)], ("Dos mazos delgados.", "Llevan las señales de los botones y del acelerador electrónico.", "Van a lo largo del manubrio."), ["mando1", "mando2", "manubrio"], EF)
serie(4, "bandaArnes", "Banda del arnés", "cintaCables", S, ("Cinta de plástico.", "Sujeta los cables al chasis.", "Va a lo largo del arnés."), ["arnes"], E, pos=lambda i: ((24, 94, -8), (-18, 78.2, -10.6), (-48, 80.8, -6), (-74, 87, 2.4))[i], giro=lambda i: (0, 90, 0))
