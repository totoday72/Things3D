"""Sistema electrico de 12 voltios: bateria, inyeccion, encendido, ABS y luces."""
from ._moto import cable, en_direccion as d, pieza, serie

E, EF, ET = "electrico", ("electrico", "frontal"), ("electrico", "trasera")
BAT = (-37, 63, -4)

S = "Batería y arranque"
pieza("bandeja", "Bandeja de la batería", "hBandeja", S, ("Base de plástico.", "Sostiene la caja de la batería.", "Va en el cuadro, detrás del filtro de aire."), ["cuadro"], E, pos=(-37, 56.4, -4))
pieza("espaciadorBat", "Espaciador de la caja", "hBloque", S, ("Pieza de espuma dura.", "Evita que la caja se mueva.", "Va entre la bandeja y la caja."), ["bandeja"], E, (7, 0.4, 10, "espuma"), pos=(-37, 56.85, -4))
pieza("cajaBateria", "Caja de la batería", "hCajaBateria", S, ("Caja de plástico.", "Protege la batería.", "Va detrás de la tapa izquierda."), ["bandeja", "espaciadorBat"], E, pos=BAT, sujeta="1 collarín y 1 goma")
pieza("huleBat", "Hule de la caja", "hBloque", S, ("Lámina de hule.", "Amortigua la batería.", "Va en el fondo de la caja."), ["cajaBateria"], E, (6.6, 0.4, 11, "hule"), pos=(-37, 57.6, -4))
pieza("bateria", "Batería YTZ7S (12 V, 6 Ah)", "hBateria", S, ("Batería sellada, sin mantenimiento.", "Guarda la energía para el arranque, la inyección y las luces.", "Va en su caja, detrás de la tapa izquierda."), ["cajaBateria", "huleBat"], E, pos=(-37, 63, -4))
pieza("bandaBat", "Banda de la batería", "hBanda", S, ("Tira de hule con gancho.", "Sujeta la batería.", "Pasa por encima de la batería."), ["bateria"], E, (12.4, 13.6), pos=(-39, 62.8, -4))
pieza("tapaBat", "Banda de la caja", "hBloque", S, ("Tira de hule.", "Asegura la caja a la bandeja.", "Va a un lado de la caja."), ["cajaBateria"], E, (0.35, 9, 2, "hule"), pos=(-32.7, 62, -5))
pieza("gomaBat", "Goma de la caja", "hTaponGoma", S, ("Aro de hule.", "Quita la vibración.", "Va en la oreja de la caja."), ["cajaBateria"], E, pos=(-41.8, 68.2, -1), giro=(90, 0, 0))
pieza("collarBat", "Collarín de la caja", "hAnillo", S, ("Tubo corto de acero.", "Impide que el perno aplaste el plástico.", "Va dentro de la goma."), ["gomaBat"], E, ("zinc", 0.4, 0.25, 0.9), pos=(-41.8, 68.4, -1), giro=(90, 0, 0))
pieza("releArr", "Relé de arranque", "hReleArranque", S, ("Interruptor electromagnético.", "Deja pasar la corriente fuerte de la batería al motor de arranque.", "Va junto a la batería."), ["cuadro"], E, pos=(-46.4, 67, -7.4))
pieza("huleRele", "Hule del relé", "bandaHule", S, ("Funda de hule.", "Sostiene el relé y quita la vibración.", "Rodea el relé."), ["releArr"], E, (4.1, 5.2), pos=(-46.4, 67, -7.4), acostar="z")
pieza("fusible30", "Fusible principal de 30 A", "hFusible", S, ("Lámina delgada dentro de plástico verde.", "Protege toda la instalación.", "Va en el relé de arranque."), ["releArr"], E, (30,), pos=(-46.4, 69.8, -7.4))
S = "Fusibles"
pieza("cajaFus", "Caja de fusibles", "hCajaFusibles", S, ("Caja de plástico con tapa.", "Guarda los fusibles y sus repuestos.", "Va detrás de la tapa derecha."), ["cuadro"], E, pos=(-45.4, 67.4, 9.6))
for i, (a, x, uso) in enumerate(((7.5, -47.6, "Protege la bomba de gasolina y la inyección."), (10, -45.4, "Protege las luces y la bocina."), (20, -43.2, "Protege el sistema ABS.")), 1):
    pieza(f"fusible{i}", f"Fusible de {a} A", "hFusible", S, ("Lámina delgada dentro de plástico de color.", uso, "Va en la caja de fusibles. La moto trae más de uno; aquí va uno de cada tipo."), ["cajaFus"], E, (a,), pos=(x, 69.2, 9.6))

S = "Encendido e inyección"
pieza("ecu", "Computadora del motor (PGM-FI)", "hEcu", S, ("Módulo electrónico sellado.", "Decide cuánta gasolina inyectar y cuándo dar la chispa. También controla la tracción.", "Va debajo del asiento."), ["cuadro", "cojinEcu"], E, pos=(-53, 73.6, 0))
pieza("cojinEcu", "Cojín de la computadora", "hBloque", S, ("Lámina de espuma.", "Protege la computadora de la vibración.", "Va debajo de la computadora."), ["cuadro"], E, (11, 0.6, 8, "espuma"), pos=(-53, 72.2, 0))
pieza("bobina", "Bobina de encendido", "hBobinaEnc", S, ("Transformador con dos devanados de cobre.", "Eleva los 12 voltios a miles de voltios para la bujía.", "Va bajo el tanque, a la izquierda."), ["soporteBobina"], E, pos=(30, 71, -5.6), sujeta="pernos con brida")
pieza("espacBobina", "Espaciador de la bobina", "hAnillo", S, ("Tubo corto de acero.", "Separa la bobina de su soporte.", "Va detrás de la bobina."), ["bobina"], E, ("zinc", 0.7, 0.4, 0.9), pos=(26.1, 71, -4.9))
pieza("capuchon", "Capuchón de la bujía", "hCapuchon", S, ("Conector de hule con resistencia.", "Conecta el cable con la bujía y evita interferencias.", "Se presiona sobre la bujía."), ["bujia", "motorArmado"], E, pos=(8.2, 65.8, 8.9), giro=(48, 0, 0))
cable("cableBujia", "Cable de bujía", "manguera", S, [(30, 68, -5.4), (29, 65.6, -3), (26, 72, 0), (17, 74.4, 5), (11, 73.6, 10), (8.4, 70.6, 13.6)], ("Cable grueso con mucho aislante.", "Lleva la alta tensión de la bobina a la bujía.", "Va de la bobina al capuchón."), ["bobina", "capuchon"], E, rollo=(9, 1.8, 8))
S = "Carga y sensores"
pieza("regulador", "Regulador y rectificador", "hRegulador", S, ("Bloque de aluminio con aletas.", "Convierte la corriente alterna del generador en continua y limita el voltaje.", "Va al frente, bajo el tubo de dirección, donde le da el aire."), ["cuadro"], E, pos=(39.6, 66.4, 4), giro=(-28, 62, 0), sujeta="2 pernos")
pieza("sensorCaida", "Sensor de inclinación", "hSensorInclinacion", S, ("Sensor con un péndulo interno.", "Apaga el motor si la moto se cae.", "Va bajo el asiento."), ["soporteInclina"], E, pos=(-64, 75.4, 0), giro=(0, 90, 0), sujeta="1 perno")
pieza("gomaCaida", "Goma del sensor", "hTaponGoma", S, ("Aro de hule.", "Quita la vibración del sensor.", "Va en su oreja."), ["sensorCaida"], E, pos=(-64, 73.9, 3), giro=(90, 0, 0))
pieza("collarCaida", "Collarín del sensor", "hAnillo", S, ("Tubo corto de acero.", "Impide que el perno aplaste la goma.", "Va dentro de la goma."), ["gomaCaida"], E, ("zinc", 0.4, 0.25, 0.8), pos=(-64, 74, 3), giro=(90, 0, 0))
pieza("diodo", "Diodo", "hDiodo", S, ("Pieza electrónica de tres patas.", "Deja pasar la corriente en un solo sentido, para el seguro de arranque.", "Va en el arnés."), ["arnes"], E, pos=(-44, 72.6, 5.4))
pieza("huleArnes", "Hule del arnés", "hBloque", S, ("Pieza de hule.", "Separa los conectores para que no suenen.", "Va bajo el asiento."), ["cuadro"], E, (3, 1.2, 3, "hule"), pos=(-40, 73.4, 0))
S = "Señales"
pieza("releDir", "Relé de direccionales", "hReleDir", S, ("Módulo electrónico pequeño.", "Hace parpadear las direccionales y las luces de emergencia.", "Va bajo el asiento."), ["cuadro"], E, pos=(-47, 74.6, -7))
pieza("huleReleDir", "Hule del relé de direccionales", "bandaHule", S, ("Funda de hule.", "Sostiene el relé.", "Rodea el relé."), ["releDir"], E, (2.9, 4.4), pos=(-47, 74.6, -7), acostar="z")
pieza("bocina", "Bocina", "hBocina", S, ("Disco metálico con una membrana.", "Da el aviso sonoro.", "Va al frente, junto al tubo delantero."), ["soporteBocina"], E, pos=(41, 57, -7.4), sujeta="1 perno y 1 collarín")
pieza("collarBocina", "Collarín de la bocina", "hAnillo", S, ("Tubo corto de acero.", "Separa la bocina de su soporte.", "Va en el perno de la bocina."), ["bocina"], E, ("zinc", 0.6, 0.35, 0.8), pos=(37.4, 63, -7.4), giro=(0, 90, 0))

S = "Frenos ABS"
MOD = (-36.5, 62.8, 8)
serie(3, "gomaAbs", "Goma del modulador", "hAnillo", S, ("Aro de hule.", "Aísla el modulador de la vibración.", "Va en su soporte."), ["soporteAbs"], ET, args=lambda i: ("hule", 0.8, 0.45, 0.6, "y"), pos=lambda i: ((-34.9, 58.4, 10), (-38.1, 58.4, 10), (-36.5, 58.4, 5.6))[i])
pieza("soporteAbs", "Soporte del modulador", "hSoporteAbs", S, ("Placa de acero.", "Sostiene el modulador.", "Se atornilla al cuadro."), ["cuadro"], ET, pos=MOD, sujeta="pernos y 2 collarines")
serie(2, "collarAbs", "Collarín del modulador", "hAnillo", S, ("Tubo corto de acero.", "Impide que el perno aplaste la goma.", "Va dentro de las gomas."), ["gomaAbs1", "gomaAbs2"], ET, args=lambda i: ("zinc", 0.44, 0.3, 0.8, "y"), pos=lambda i: ((-34.9, -38.1)[i], 58.3, 10))
pieza("modulador", "Modulador ABS de dos canales", "hModuloAbs", S, ("Bloque de aluminio con válvulas, un motor y una computadora.", "Suelta y aplica el freno muchas veces por segundo para que la rueda no se trabe.", "Va detrás del filtro de aire, a la derecha."), ["soporteAbs", "gomaAbs1", "gomaAbs2", "gomaAbs3"], ET, pos=MOD, giro=(0, 0, 0))
pieza("cubiertaAbs", "Cubierta del modulador", "hCubiertaAbs", S, ("Tapa de plástico.", "Protege el modulador.", "Va encima del modulador."), ["modulador"], ET, pos=(-36.5, 63.4, 8))

S = "Direccionales"
for i, (s, lado) in enumerate(((1, "derecha"), (-1, "izquierda")), 1):
    pieza(f"soporteDirD{i}", f"Soporte de la direccional delantera {lado}", "hSoporteDir", S, ("Abrazadera de aluminio negra.", "Sostiene la luz.", "Abraza la barra de la horquilla."), [f"barra{i}"], EF, (s,), "hDir", (4.64, 88, s * 9.6), sujeta="1 perno")
    pieza(f"dirD{i}", f"Direccional delantera {lado}", "hDireccional", S, ("Luz LED redonda con aro cromado.", "Avisa hacia qué lado se va a girar. También alumbra como luz de posición.", f"Va al frente, del lado de la mano {lado}."), [f"soporteDirD{i}"], EF, (s, False), "hDir", (5.6, 89.1, s * 14.6), (0, 0, -27.5))
    pieza(f"dirT{i}", f"Direccional trasera {lado}", "hDireccional", S, ("Luz LED redonda.", "Avisa hacia qué lado se va a girar.", f"Va atrás, del lado de la mano {lado}."), ["soporteDirT"], ET, (-s, True), pos=(-104, 60.6, s * 12.5), giro=(0, 180, 0))
pieza("soporteDirT", "Soporte de las direccionales traseras", "hPlacaMontaje", S, ("Placa de acero.", "Refuerza el brazo donde van las luces.", "Va dentro de la cubierta inferior."), ["brazoPlaca"], ET, (6, 2.4), pos=(-103.6, 58, 0), giro=(0, 90, 0))
pieza("clipDirT", "Clip del cable", "hGrapa2", S, ("Aro de alambre.", "Sujeta los cables de las direccionales.", "Va en la cubierta inferior."), ["brazoPlaca"], ET, (0.6,), pos=(-105, 58, 0), giro=(0, 90, 0))
S = "Luz trasera"
pieza("luzTras", "Luz trasera LED", "hLuzTrasera", S, ("Luz roja redonda con aro cromado.", "Marca la posición de noche y brilla más al frenar.", "Va en su base, encima del guardabarros."), ["basePiloto"], ET, pos=(-106.8, 67.6, 0), sujeta="2 tuercas")
pieza("luzPlaca", "Luz de la placa", "hLuzPlaca", S, ("Lámpara pequeña.", "Ilumina la matrícula.", "Va encima de la placa."), ["brazoPlaca"], ET, pos=(-110.6, 57, 0), giro=(0, 0, 40), sujeta="tornillos")
pieza("cubreLuzPlaca", "Tapa de la luz de placa", "hCubierta", S, ("Tapa de plástico.", "Protege la lámpara.", "Va sobre la luz de la placa."), ["luzPlaca"], ET, (2.8, 0.5, 4.8), pos=(-111.2, 57.8, 0), giro=(0, 0, 40))

S = "Cables"
cable("cableTierra", "Cable negativo de la batería", "tierra", S, [(-34.8, 68.6, -8.6), (-33, 71, -9.4), (-24, 71, -9.6), (-19, 60, -9.4), (-15, 50, -8), (-13.6, 45.4, -5.4)], ("Cable grueso de color negro.", "Cierra el circuito uniendo la batería con el motor.", "Va del polo negativo al cárter."), ["bateria", "carterIzq", "motorArmado"], E, rollo=(10, 1.8, 9))
cable("cablePositivo", "Cable del motor de arranque", "tierra", S, [(-45.2, 69.8, -7.4), (-43, 72, -8.6), (-30, 71.4, -9.6), (-18, 66, -9.4), (-10, 56, -8), (-3, 50, -2), (0, 47.6, 3)], ("Cable grueso de cobre.", "Alimenta el motor de arranque.", "Va del relé al motor de arranque."), ["releArr", "motorArranque", "motorArmado"], E, rollo=(11, 1.8, 9))
tronco = [d(9, 86, -3), d(5, 78, -4.4), (36, 77, -4), (22, 80.6, -3.4), (4, 79.6, -3.4), (-12, 77.6, -3.6), (-24, 74.4, -5), (-38, 72.6, 1.4), (-50, 71.4, 4), (-66, 73, 4), (-84, 72.6, 2), (-96, 69.8, 0)]
cable("arnes", "Arnés principal", "arnes", S,
      [*tronco, None,
       d(9, 86, -3), d(12, 91, -1.6), d(9.6, 90, -1), None,
       d(9, 86, -3), d(10, 98, -3), d(8.6, 104, -1), None,
       (36, 77, -4), (37, 68, -5.4), (38, 60, -7), None,
       (36, 77, -4), (38, 72, 0), (38, 69, 3), None,
       (22, 80.6, -3.4), (27, 76, -5), (29, 73.8, -5.6), None,
       (4, 79.6, -3.4), (-2, 76, -5), (-8, 70, -4), (-9.6, 66, -1.6), None,
       (-12, 77.6, -3.6), (-16, 70, -9.4), (-14, 56, -9.6), (-9, 48, -10), (0, 46.4, -11), None,
       (-38, 72.6, 1.4), (-39, 70, 3.6), (-38.6, 67, 4.2), None,
       (-50, 71.4, 4), (-46, 71, 8), (-45.6, 69.4, 9), None,
       (-50, 71.4, 4), (-47.6, 72.6, 2), (-46.6, 73.4, 0)],
      ("Mazo de cables forrado con ramales y conectores.", "Es el sistema nervioso de la moto: une la batería, la computadora, los mandos y las luces.", "Recorre el cuadro desde el faro hasta la luz trasera."), ["cuadro"], E, rollo=(24, 5, 20))
