"""Tanque de gasolina, paneles, asientos, cola, parrilla, guardabarros trasero y calcomanias."""
from ._moto import BUJE, CLIP, HULE, LADOS, cable, en_cilindro, foto, pieza, serie

C, CE, CF, CT, T = "chasis", ("chasis", "electrico"), ("chasis", "frontal"), ("chasis", "trasera"), "trasera"

# ---------- Tanque ----------
S = "Tanque de gasolina"
serie(2, "huleTanque", "Hule delantero del tanque", "hTope2", S, (HULE, "Aísla el tanque de la vibración.", "Va en el chasis, debajo del tanque."), ["cuadro"], C, args=lambda i: (3, 1.4, 2), pos=lambda i: (26, 96.4, (5, -5)[i]))
serie(2, "cojinTanque", "Cojín del tanque", "hBloque", S, (HULE, "Evita que el tanque roce el chasis.", "Va en los tubos de arriba."), ["cuadro"], C, args=lambda i: (4, 0.8, 2, "hule"), pos=lambda i: (12, 91.6, (10.4, -10.4)[i]))
pieza("cojinTanqueT", "Cojín trasero del tanque", "hBloque", S, (HULE, "Apoya la parte de atrás del tanque.", "Va debajo del soporte trasero."), ["cuadro"], C, (4, 0.8, 6, "hule"), pos=(-11, 86.8, 0))
pieza("tanque", "Tanque de gasolina de 24.8 litros", "atTanque", S, ("Depósito de lámina de acero.", "Guarda gasolina para más de 400 kilómetros.", "Va sobre el chasis, delante del asiento."), ["huleTanque1", "huleTanque2", "cojinTanqueT", "cajaAire"], C, sujeta="2 pernos con hule")
pieza("empBomba", "Empaque de la bomba de gasolina", "hEmpaque", S, (HULE, "Sella la base de la bomba.", "Va debajo del tanque."), ["tanque"], C, (4.4, 3.8, 0.3), pos=(4, 90, 0), giro=(90, 0, 0))
pieza("bombaGas", "Bomba de gasolina", "hBombaGasolina", S, ("Bomba eléctrica sumergida en la gasolina.", "Manda la gasolina a presión a los inyectores.", "Va dentro del tanque, desde abajo."), ["empBomba"], CE, pos=(4, 91, 0))
pieza("filtroGas", "Filtro de gasolina", "hFiltroGasolina", S, ("Malla fina.", "Detiene la suciedad del fondo.", "Va en la entrada de la bomba."), ["bombaGas"], C, pos=(8.4, 92.4, 0))
pieza("placaBombaG", "Placa de la bomba de gasolina", "hPlacaBomba", S, ("Aro de acero.", "Aprieta la bomba contra el tanque.", "Va debajo de la bomba."), ["bombaGas"], C, pos=(4, 90.2, 0), sujeta="10 tuercas")
pieza("guardaBomba", "Protector de la bomba", "hCubierta", S, ("Tapa de plástico.", "Protege los conectores.", "Va debajo del tanque."), ["placaBombaG"], C, (5, 1, 5), pos=(4, 89.2, 0))
pieza("nivel", "Medidor de gasolina", "hNivel", S, ("Flotador en un brazo.", "Dice a la pantalla cuánta gasolina queda.", "Va dentro del tanque."), ["bombaGas"], CE, pos=(12, 93, 9))
pieza("cubiertaTanque", "Cubierta central del tanque", "atCubiertaTanque", S, ("Panel de plástico negro.", "Protege la pintura y rodea la tapa.", "Va en el centro del tanque."), ["tanque"], C, sujeta="4 pernos")
TT = (15, 109, 0)
pieza("selloTapa", "Sello de respiración de la tapa", "atRespiradero", S, (HULE, "Deja entrar aire y no deja salir gasolina.", "Va debajo de la tapa."), ["tanque"], C, pos=(TT[0], TT[1] - 0.5, 0), giro=(0, 0, 0))
pieza("tapaTanque", "Tapa del tanque con llave", "atTapaTanque", S, ("Tapa metálica con cerradura.", "Cierra el tanque.", "Va arriba del tanque."), ["selloTapa", "cubiertaTanque"], C, pos=TT, sujeta="4 pernos")
cable("mangGas", "Manguera de gasolina", "manguera", S, [(4, 88.4, 1), (0, 88.8, 4), (-9, 84, 9), (-13, 78, 6), en_cilindro(-18, 30, 0)], ("Manguera de alta presión.", "Lleva la gasolina a los inyectores.", "Va del tanque al motor."), ["bombaGas", "uneT", "motorArmado"], C)
cable("drenTanque", "Tubo de drenaje del tanque", "manguera", S, [(11, 98, -6), (4, 89.6, -13), (-10, 74, -14.6), (-16, 50, -14.4), (-17, 24, -12)], ("Tubo delgado de hule.", "Saca el agua que se junta en la tapa.", "Baja hasta debajo del motor."), ["tanque"], C)
for i, (s, l, _) in enumerate(LADOS, 1):
    pieza(f"calcaTanque{i}", f"Franja {'derecha' if s > 0 else 'izquierda'} del tanque", "atCalcaTanque", "Calcomanías", ("Franja adhesiva roja.", "Da los colores de la versión.", "Va en la parte de atrás del tanque."), ["tanque"], C, (s,))
S = "Control de vapores"
pieza("huleCan", "Hule del cánister", "bandaHule", S, ("Funda de hule.", "Sostiene el cánister.", "Rodea el cánister."), ["canister"], C, (3, 6), pos=(8, 54, 17.4))
pieza("canister", "Cánister", "hCanister", S, ("Bote con carbón activado.", "Atrapa los vapores de gasolina para quemarlos después.", "Va al lado derecho del motor."), ["cuadro"], C, pos=(-28, 60, -18), sujeta="1 soporte")
pieza("purga", "Solenoide de purga", "hSolenoide", S, ("Válvula eléctrica.", "Envía los vapores guardados al motor.", "Va cerca de los cuerpos de aceleración."), ["cuadro"], CE, pos=(-16, 78, -11))
V = {"canA": ([(11, 98, 6), (0, 90, 13), (-14, 77, -13), (-26, 64, -17)], "del tanque al cánister", ["tanque", "canister"]), "canB": ([(-26, 62, -18), (-20, 70, -14), (-16, 76, -11)], "del cánister a la purga", ["canister", "purga"]),
     "canC": ([(-15, 79.4, -10), (-10, 78, -7), en_cilindro(-10, 32.6, -3)], "de la purga a los cuerpos de aceleración", ["purga", "cuerpos"]), "canD": ([(-30, 57, -18), (-29, 46, -17.4), (-26, 24, -13)], "del cánister al suelo", ["canister"])}
for clave, (r, de, a) in V.items():
    cable(clave, f"Tubo {clave[-1]} de vapores", "manguera", S, r, ("Tubo delgado de hule.", f"Lleva los vapores {de}.", "Va del lado izquierdo."), a, C)
serie(2, "uneCan", "Unión de los tubos de vapor", "hAnillo", S, ("Pieza de plástico.", "Une dos tubos.", "Va a medio camino."), ["canA", "canB"], C, args=lambda i: ("negro", 0.5, 0.3, 1.4), pos=lambda i: ((-14, 77, -13.7), (-20, 70, -14.7))[i])

# ---------- Paneles ----------
S = "Paneles laterales"
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"panelMedio{i}", f"Panel {l} del tanque", "atPanelMedio", S, ("Panel de plástico pintado.", "Cubre el tanque y da apoyo a la rodilla.", f"Va del lado {l}, delante del asiento."), ["tanque"], C, (s,), sujeta="3 pernos")
    pieza(f"calcaMedio{i}", f"Gráficos del panel {l} del tanque", "atCalcaMedio", "Calcomanías", ("Franjas adhesivas.", "Dan los colores de la versión.", "Van en el panel del tanque."), [f"panelMedio{i}"], C, (s,))
    pieza(f"columna{i}", f"Panel {l} del radiador", "atColumna", S, ("Panel de plástico negro.", "Deja salir el aire caliente del radiador.", "Va entre los dos paneles pintados."), ["cuadro", f"radiador{i}"], C, (s,), sujeta="3 pernos allen")
    pieza(f"ala{i}", f"Emblema del ala {l}", "atAla", "Calcomanías", ("Emblema redondo rojo con el ala de Honda.", "Identifica la marca.", "Va en el panel del radiador."), [f"columna{i}"], C, (s,), tipo=f"ala{i}", cantidad=2)
    pieza(f"panelLat{i}", f"Carenado lateral {l}", "atPanelLateral", S, ("Panel grande de plástico pintado.", "Desvía el viento de las piernas y protege el radiador.", f"Va del lado {l}, delante del radiador."), [f"columna{i}", f"radiador{i}"], CF, (s,), sujeta="4 pernos y 2 clips")
    pieza(f"calcaLat{i}", f"Gráficos «Africa Twin» {l}", "atCalcaLateral", "Calcomanías", ("Lámina adhesiva con el nombre de la moto.", "Da los colores de la versión.", "Va en el carenado lateral."), [f"panelLat{i}"], CF, (s,))
    pieza(f"panelBajo{i}", f"Panel inferior {l}", "atPanelBajo", S, ("Panel de plástico negro.", "Cierra el carenado por debajo.", "Va debajo de los paneles pintados."), [f"panelLat{i}", f"panelMedio{i}"], C, (s,), sujeta="2 pernos")
    pieza(f"rejillaLat{i}", f"Moldura {'derecha' if s > 0 else 'izquierda'} del carenado", "atRejillaLateral", S, ("Tira de plástico negro.", "Remata la orilla de adelante.", "Va en el borde del carenado."), [f"panelLat{i}"], CF, (s,))
serie(4, "ojalPanel", "Ojal de los paneles", "hTaponGoma", S, (HULE, "Recibe los pines de los paneles sin ruido.", "Va en el tanque y en el chasis."), ["tanque"], C, pos=lambda i: (*foto(*((0, 94), (12, 104))[i % 2]), (17.4, -17.4)[i // 2]))
serie(4, "clipPanel", "Clip de los paneles", "hGrapa2", S, (CLIP, "Une los paneles sin tornillos.", "Va en las orillas."), ["panelLat1", "panelLat2"], C, args=lambda i: (0.4,), pos=lambda i: (*foto(*((31, 107), (32, 74))[i % 2]), (20, -20)[i // 2]))

# ---------- Cola y guardabarros trasero ----------
S = "Guardabarros trasero"
pieza("guardaTrasB", "Guardabarros trasero B", "atGuardaTrasero", S, ("Piso de plástico negro.", "Cubre lo que va debajo del asiento y detiene el lodo.", "Va dentro del subchasis."), ["subchasis"], T, ("b",), sujeta="4 pernos")
pieza("guardaTrasA", "Guardabarros trasero A", "atGuardaTrasero", S, ("Brazo largo de plástico negro.", "Aleja el agua de la espalda y sostiene la placa.", "Va en la punta de la cola."), ["subchasis", "guardaTrasB"], T, ("a",), sujeta="4 pernos")
serie(2, "tapaGuarda", "Cubierta del guardabarros trasero", "atGuardaTrasero", S, ("Tapa de plástico.", "Da acceso a los cables.", "Va a un lado del brazo."), ["guardaTrasA"], T, args=lambda i: ("tapa",), pos=lambda i: (-108, 80, (5.8, -5.8)[i]))
serie(4, "collarGT", "Buje del guardabarros trasero", "hAnillo", S, (BUJE, "Impide aplastar el plástico.", "Va en cada perno."), ["guardaTrasA"], T, args=lambda i: ("zinc", 0.6, 0.36, 0.7, "y"), pos=lambda i: ((-92, -80)[i // 2], (89, 84)[i // 2], (4, -4)[i % 2]))
pieza("guardaRueda", "Salpicadera del basculante", "atGuardaTrasero", S, ("Lámina curva de plástico.", "Detiene el lodo cerca de la rueda.", "Se atornilla al basculante."), ["basculante"], T, ("brazo",), sujeta="4 pernos")
pieza("hojaGoma", "Hoja de hule", "atHojaGoma", S, ("Lámina de hule.", "Protege el amortiguador del lodo.", "Cuelga delante de la rueda trasera."), ["subchasis"], T, sujeta="2 tornillos")
pieza("portaPlaca", "Portaplaca", "atGuardaTrasero", S, ("Placa de plástico.", "Sostiene la matrícula. Aquí va sin número.", "Va en la punta del guardabarros."), ["guardaTrasA"], T, ("placa",), sujeta="2 pernos")
serie(2, "huleGT", "Hule del portaplaca", "hTope2", S, (HULE, "Quita la vibración.", "Va detrás del portaplaca."), ["guardaTrasA"], T, args=lambda i: (0.8, 1.2, 1.2), pos=lambda i: (-117.4, 66, (5, -5)[i]))
pieza("reflectorT", "Reflector trasero", "atReflector", S, ("Plástico rojo.", "Devuelve la luz de otros carros.", "Va arriba de la placa."), ["guardaTrasA"], T, (6, 2.4, "micaRoja"), pos=(-115.6, 74.4, 0), giro=(0, -90, 30))
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"soporteRef{i}", f"Soporte del reflector lateral {l}", "hPlaquita", S, ("Placa de acero.", "Sostiene el reflector.", "Va en el guardabarros."), ["guardaTrasA"], T, (3, 1.4), pos=(-104, 82.4, s * 6), tipo="soporteRef", cantidad=2)
    pieza(f"reflectorL{i}", f"Reflector lateral {l}", "atReflector", S, ("Plástico rojo.", "Hace visible la moto de lado.", "Va a un lado del guardabarros."), [f"soporteRef{i}"], T, (4, 1.6, "micaRoja"), pos=(-104, 82.4, s * 6.6), giro=(0, 0 if s > 0 else 180, 0), tipo="reflectorL", cantidad=2)
S = "Cola"
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"colaInt{i}", f"Cubierta interior {'derecha' if s > 0 else 'izquierda'} de la cola", "atColaInterior", S, ("Panel de plástico negro.", "Tapa los cables y el subchasis.", "Va por dentro del panel pintado."), ["subchasis"], T, (s,), sujeta="2 clips")
    pieza(f"cola{i}", f"Panel {l} de la cola", "atCola", S, ("Panel de plástico pintado.", "Cubre el subchasis debajo del asiento.", f"Va del lado {l}."), [f"colaInt{i}"], CT, (s,), sujeta="2 pernos y 2 clips")
    pieza(f"calcaCola{i}", f"Gráficos «Adventure Sports» {l}", "atCalcaCola", "Calcomanías", ("Lámina adhesiva con el nombre de la versión.", "Da los colores de la versión.", "Va en el panel de la cola."), [f"cola{i}"], CT, (s,))
    pieza(f"colaBaja{i}", f"Panel bajo {l} de la cola", "atColaBaja", S, ("Panel de plástico negro.", "Remata la cola por debajo.", "Va debajo del panel pintado."), [f"cola{i}"], T, (s,), sujeta="2 clips")
    pieza(f"tapaCola{i}", f"Tapa de la cola {i}", "atTapaCola", S, ("Tapa de plástico.", "Cubre el perno de la parrilla.", "Va arriba de la cola."), ["colaCentral"], T, (s,), tipo="tapaCola", cantidad=2)
    pieza(f"clipCola{i}", f"Seguro de giro {i}", "hGrapa2", S, (CLIP, "Se gira con la mano para quitar el panel.", "Va en la orilla de la cola."), [f"cola{i}"], T, (0.5,), pos=(-34, 72, s * 16.2), tipo="clipCola", cantidad=2)
pieza("colaCentral", "Panel central de la cola", "atColaCentral", S, ("Panel de plástico negro.", "Une los dos lados de la cola.", "Va arriba de la luz trasera."), ["cola1", "cola2"], T, sujeta="2 pernos")
pieza("parrilla", "Parrilla trasera de aluminio", "atParrilla", S, ("Pieza de aluminio fundido con agarraderas.", "Lleva equipaje o una maleta, y da agarre al pasajero.", "Va detrás del asiento, atornillada al subchasis."), ["subchasis", "colaCentral"], CT, sujeta="6 pernos allen")

# ---------- Asientos ----------
S = "Asientos"
pieza("seguroAs", "Seguro del asiento", "atSeguroAsiento", S, ("Cerradura de acero.", "Suelta el asiento con la llave.", "Va en el subchasis."), ["subchasis"], CT, ("placa",), pos=(-60, 84.4, 0), sujeta="2 pernos")
cable("cableAs", "Cable del seguro del asiento", "control", S, [(-60, 84, 1), (-66, 83.6, 7), (-60, 78, 12), (-52, 76, 13.4)], ("Cable de acero con funda.", "Une la cerradura con el seguro.", "Va debajo del asiento."), ["seguroAs"], CT)
pieza("ganchoAs", "Gancho del asiento", "atSeguroAsiento", S, ("Alambre grueso de acero.", "Es donde agarra el seguro.", "Va debajo del asiento trasero."), ["seguroAs"], CT, ("gancho",), pos=(-60, 85.4, 0))
serie(8, "huleAs", "Hule del asiento", "hBloque", S, (HULE, "Apoya el asiento sin ruido.", "Va debajo de los asientos."), ["subchasis"], C, args=lambda i: (2.4, 1, 2, "hule"), pos=lambda i: ((-26, -36, -54, -72)[i // 2], (77.6, 77.2, 83.4, 87.6)[i // 2], (8, -8)[i % 2]))
serie(2, "soporteAs", "Soporte de altura del asiento", "hPlacaMontaje", S, ("Pieza de acero.", "Se cambia de lugar para dejar el asiento a 835 o a 855 mm.", "Va debajo del asiento delantero."), ["cuadro"], C, args=lambda i: (4, 2), pos=lambda i: ((-20, 79, 0), (-43, 79.6, 0))[i], giro=lambda i: (90, 0, 0))
pieza("alambreCasco", "Cable para el casco", "hGuiaAlambre", S, ("Lazo de acero.", "Asegura el casco con la moto estacionada.", "Va debajo del asiento."), ["subchasis"], CT, (1.6,), pos=(-66, 85, -8))
for clave, nombre, que, uso, x, y in (("herrMango", "Mango", "mango", "Da agarre a las herramientas.", -74, 86.4), ("herrDest", "Destornillador", "destornillador", "Quita los tornillos de los paneles.", -74, 86.4), ("herrLlave", "Llave allen", "llave", "Quita los pernos allen.", -74, 87), ("herrFus", "Sacafusibles", "sacafusibles", "Saca los fusibles sin dañarlos.", -78, 87.6), ("herrCorrea", "Correa de las herramientas", "correa", "Sujeta las herramientas.", -76, 87.4)):
    z = {"mango": -8.6, "destornillador": -6.8, "llave": -5, "sacafusibles": -7, "correa": -7}[que]
    pieza(clave, nombre, "atHerramienta", "Herramientas", ("Viene con la moto.", uso, "Va debajo del asiento trasero."), ["guardaTrasB"], CT, (que,), pos=(x, y, z), giro=(0, 0, -20))
for cual, nombre, l in (("del", "del conductor", "delantero"), ("tras", "del pasajero", "trasero")):
    pieza(f"baseAs{cual}", f"Base del asiento {nombre}", "atAsiento", S, ("Base rígida de plástico.", "Da forma al asiento y se engancha al chasis.", "Va debajo del cojín."), ["subchasis", "huleAs1", "huleAs5"], CT if cual == "tras" else C, (cual, "base"))
    pieza(f"asiento{cual}", f"Asiento {nombre}", "atAsiento", S, ("Espuma con forro impermeable azul y negro.", "Da comodidad. El del conductor se ajusta en dos alturas." if cual == "del" else "Lleva al pasajero. Se quita con la llave.", f"Es el asiento {l}."), [f"baseAs{cual}"], CT if cual == "tras" else C, (cual,))
serie(2, "cubAs", "Cubierta debajo del asiento", "hCubierta", S, ("Pieza de plástico.", "Tapa el espacio entre el asiento y los paneles.", "Va a cada lado, debajo del asiento."), ["subchasis"], C, args=lambda i: (8, 0.6, 2), pos=lambda i: (-24, 78.6, (12.4, -12.4)[i]))
