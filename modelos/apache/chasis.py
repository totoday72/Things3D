"""Chasis, brazo oscilante, apoyos, tanque, sillines, tapas, filtro de aire, radiador y escape."""
from math import atan2, degrees

from ._moto import cable, en_cilindro, en_motor, pieza, serie

C, CT, CE, CF = "chasis", ("chasis", "trasera"), ("chasis", "electrico"), ("chasis", "frontal")
LADOS = ((1, "derecho", "derecha", "der"), (-1, "izquierdo", "izquierda", "izq"))
PIV = (-22, 35.5)
CAUCHO = "Pieza de hule."
BUJE = "Tubo corto de acero."
RETEN = "Aro de hule con un labio que abraza el eje."
ORING = "Aro de hule de sección redonda."


def goma(cuantas, clave, nombre, seccion, uso, donde, apoyos, medidas, puntos, giro=(0, 0, 0), grupos=C):
    """Antivibrantes: topes de hule que separan una pieza del chasis."""
    serie(cuantas, clave, nombre, "hTope2", seccion, (CAUCHO, uso, donde), apoyos, grupos, args=lambda i: medidas,
          pos=lambda i: puntos[i], giro=lambda i: giro)


# ---------- Chasis ----------
S = "Chasis"
pieza("cuadro", "Chasis de doble cuna", "aChasis", S,
      ("Esqueleto de tubos de acero soldados. Dos tubos bajan del frente y pasan por debajo del motor.",
       "Sostiene todas las piezas y mantiene alineadas las dos ruedas.",
       "Es la base del armado: todo lo demás se fija a él."), grupos=C)
pieza("rotuloVin", "Etiqueta del chasis", "aRotuloChasis", S, ("Etiqueta metálica.", "Lleva la marca y los datos de la moto.", "Va en el refuerzo del tubo delantero."), ["cuadro"], C, pos=(33, 78, 0.6))
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"soporteMotorD{i}", f"Soporte delantero {l} del motor", "aSoporteMotor", S,
          ("Placa de acero.", "Une el frente del motor con el chasis.", f"Va delante del motor, del lado de la mano {lf}."), ["cuadro"], C, (s, "frente"), cantidad=2, sujeta="2 tornillos M8")
    pieza(f"soporteMotorS{i}", f"Soporte superior {l} del motor", "aSoporteMotor", S,
          ("Placa de acero.", "Sujeta la parte alta del motor para que no vibre.", "Une el tubo superior del chasis con la culata."), ["cuadro"], C, (s, "arriba"), cantidad=2, sujeta="2 tornillos M8")
for i, (x, y, l, donde) in enumerate(((16.4, 38.7, 8.4, "delantero de arriba"), (16, 29.9, 8.4, "delantero de abajo"), (-18.6, 38.9, 25.6, "trasero de arriba"), (-18, 28.5, 25.6, "trasero de abajo")), 1):
    pieza(f"pasadorMotor{i}", f"Tornillo pasador {donde} del motor", "hPernoMotor", S,
          ("Perno largo de acero con tuerca.", "Fija el motor al chasis.", f"Atraviesa la carcasa, en el punto {donde}."),
          ["cuadro", "motorArmado", *(["soporteMotorD1", "soporteMotorD2"] if i < 3 else [])], C, (l,), pos=(x, y, 0), sujeta="1 tuerca")
goma(1, "antiChasis", "Antivibrante del chasis", S, "Evita que los cables golpeen el chasis.", "Va sobre el tubo superior.", ["cuadro"], (3, 1, 3), ((0, 78, 0),))
for i, z in enumerate((14, -14), 1):
    pieza(f"taponChasis{i}", f"Tapón del chasis {i}", "hTaponCuadro", S, (CAUCHO, "Tapa el hueco del tubo para que no entre lodo.", "Va en la placa del brazo oscilante."),
          ["cuadro"], C, (1.3,), pos=(-20.4, 27, z), giro=(0, 0 if z > 0 else 180, 0), tipo="taponChasis", cantidad=2)
pieza("soporteFiltro", "Soporte del filtro de aire", "hPlaquita", S, ("Placa de acero.", "Sostiene la caja del filtro.", "Se atornilla al tubo de atrás del motor."), ["cuadro"], C, (5, 2.2), pos=(-17, 71.4, 2), giro=(0, 0, 0))
serie(2, "jebe", "Jebe del soporte", "hAnillo", S, (CAUCHO, "Quita la vibración de la caja del filtro.", "Va en su soporte."), ["soporteFiltro"], C, args=lambda i: ("hule", 0.8, 0.35, 0.6), pos=lambda i: ((-18.7, -15.3)[i], 71.4, 1.3))
serie(2, "planaJebe", "Plana del jebe", "arandela", S, ("Anillo plano de acero.", "Reparte la presión del tornillo.", "Va sobre el jebe."), ["jebe1", "jebe2"], C, args=lambda i: (0.8, 0.35, 0.14), pos=lambda i: ((-18.7, -15.3)[i], 71.4, 1.12))
pieza("guiaCableChasis", "Guía del cable", "hGuiaAlambre", S, ("Alambre doblado.", "Mantiene los cables en su lugar.", "Va al frente del chasis."), ["cuadro"], C, (1.2,), pos=(36, 68, 4.6))
serie(2, "planaSillin", "Plana del soporte del sillín", "arandela", S, ("Anillo plano de acero.", "Da apoyo al seguro del sillín.", "Va en la parte de atrás del chasis."), ["cuadro"], C, args=lambda i: (1.2, 0.45, 0.2), pos=lambda i: (-52, 80.6, (4, -4)[i]), giro=lambda i: (90, 0, 0))
pieza("guiaCadenaCh", "Guía tensora de la cadena", "aGuiaCadenaChasis", S, ("Patín de hule duro.", "Guía el tramo de abajo de la cadena.", "Va detrás del motor, a la izquierda."), ["cuadro"], CT, sujeta="1 tornillo")

# ---------- Suspension trasera ----------
S = "Suspensión trasera"
pieza("brazo", "Brazo oscilante", "aBrazo", S, ("Horquilla de acero con dos brazos de tubo rectangular.", "Sostiene la rueda trasera y la deja subir y bajar.", "Se articula en el chasis, detrás del motor."), ["cuadro"], CT)
serie(2, "rodBrazo", "Rodamiento del brazo oscilante", "hAnillo", S, ("Tubo con rodillos muy finos.", "Deja girar el brazo sin juego.", "Entra a presión en cada lado del eje."), ["brazo"], CT, args=lambda i: ("aceroPulido", 1.34, 1.05, 2.4), pos=lambda i: (*PIV, (9.6, -12)[i]))
serie(2, "bujeBrazo", "Buje del brazo oscilante", "hAnillo", S, (BUJE, "Es la superficie lisa donde gira el rodamiento.", "Va dentro del rodamiento."), ["rodBrazo1", "rodBrazo2"], CT, args=lambda i: ("acero", 1.04, 0.76, 4.4), pos=lambda i: (*PIV, (8.2, -12.6)[i]))
serie(2, "retenBrazo", "Retenedor del brazo oscilante", "reten", S, (RETEN, "Guarda la grasa y no deja entrar agua.", "Va en cada punta del eje del brazo."), ["rodBrazo1", "rodBrazo2"], CT, args=lambda i: (1.34, 1.05, 0.5), pos=lambda i: (*PIV, (12.3, -12.3)[i]))
pieza("ejeBrazo", "Eje del brazo oscilante", "hEje", S, ("Perno largo de acero.", "Es la bisagra donde gira el brazo.", "Atraviesa el chasis y el brazo."), ["bujeBrazo1", "bujeBrazo2", "retenBrazo1", "retenBrazo2"], CT, (28.4, 0.74), pos=(*PIV, 0), giro=(0, 180, 0), sujeta="1 tuerca")
serie(2, "arandelaBrazo", "Arandela del eje del brazo", "arandela", S, ("Disco de acero.", "Reparte la presión de la tuerca y de la cabeza.", "Va en cada punta del eje."), ["ejeBrazo"], CT, args=lambda i: (1.5, 0.76, 0.2), pos=lambda i: (*PIV, (13.85, -13.85)[i]))
pieza("deslizacadena", "Deslizacadena", "aDeslizador", S, ("Funda de hule duro.", "Evita que la cadena roce el metal del brazo.", "Rodea el inicio del brazo izquierdo."), ["brazo"], CT, sujeta="2 tornillos")
A, B = (-31.5, 39.5), (-29, 67.5)
GIRO = round(-degrees(atan2(B[0] - A[0], B[1] - A[1])), 2)
serie(2, "bujeAmort", "Buje del amortiguador", "aAmortiguador", S, ("Casquillo de hule con centro de acero.", "Deja mover el amortiguador sin ruido.", "Va en cada oreja del amortiguador."), ["amortiguador"], CT, args=lambda i: ("buje",), pos=lambda i: (*(A, B)[i], 0))
pieza("amortiguador", "Amortiguador trasero (monoshock)", "aAmortiguador", S, ("Un solo resorte rojo con un cilindro de aceite y gas.", "Absorbe los golpes del camino. La carga del resorte se ajusta con el anillo.", "Va en el centro, entre el brazo oscilante y el chasis."),
      ["brazo", "cuadro"], CT, ("cuerpo",), pos=(*A, 0), giro=(0, 0, GIRO), sujeta="2 tornillos M10")
pieza("guardaInterno", "Guardabarros interno del brazo", "aGuardaInterno", S, ("Hoja de hule y plástico.", "Protege el amortiguador del lodo que lanza la rueda.", "Va delante de la rueda trasera."), ["brazo", "cuadro"], CT, sujeta="2 tornillos")
pieza("guardaBrazo", "Guardabarros del brazo oscilante", "aGuardaBrazo", S, ("Lámina curva de plástico.", "Detiene el agua y el lodo cerca de la rueda.", "Se atornilla al brazo oscilante, sobre la rueda."), ["brazo"], CT, sujeta="4 tornillos")
S = "Transmisión final"
pieza("cubrecadena", "Cubierta de la cadena", "aCubrecadena", S, ("Tapa larga de plástico.", "Evita que la cadena atrape ropa o lance grasa.", "Va encima de la cadena, en el brazo izquierdo."), ["brazo"], CT, sujeta="2 tornillos")
pieza("pinon", "Piñón de salida (13 dientes)", "aPinonSalida", S, ("Rueda dentada pequeña.", "Pasa la fuerza de la caja a la cadena.", "Va en la punta izquierda del eje secundario."), ["motorArmado", "ejeSecundario", "retenSalida"], CT, marco="aMotor", pos=(-15.56, -2.6, 0), sujeta="1 platina con 2 tornillos M6")
pieza("tapaPinon", "Cubierta del piñón de salida", "aTapaPinon", S, ("Tapa negra de aluminio.", "Protege el pie de la cadena y del piñón.", "Va del lado izquierdo del motor."), ["motorArmado", "pinon", "cadena"], CT, marco="aMotor", sujeta="2 tornillos M6", tapa=["pinon"])

# ---------- Reposapies y pedales ----------
S = "Reposapiés delantero"
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"soportePie{i}", f"Soporte {l} del reposapiés", "aSoportePie", S, ("Placa de aluminio a la vista.", "Sostiene el reposapiés del conductor y el pedal de ese lado.", f"Se atornilla al chasis del lado {l}."), ["cuadro", "ejeBrazo"], C, (s,), sujeta="2 tornillos M8")
    pieza(f"reposapie{i}", f"Reposapiés {l}", "aBarraPie", S, ("Barra plegable de aluminio.", "Apoya el pie del conductor. Se dobla si toca el suelo.", "Se articula en su soporte."), [f"soportePie{i}"], C, (s,))
    pieza(f"pinPie{i}", f"Pin del reposapiés {l}", "hPasadorPie", S, ("Eje corto de acero.", "Es la bisagra del reposapiés.", "Atraviesa el soporte y la barra."), [f"reposapie{i}"], C, (4.4,), pos=(-19.6, 33.4, s * 16.2), tipo="pinPie", cantidad=2, sujeta="1 pin de seguridad")
    pieza(f"resortePie{i}", f"Resorte del reposapiés {l}", "hResorteRetorno", S, ("Resorte de alambre.", "Regresa el reposapiés a su lugar.", "Va en el pin."), [f"pinPie{i}"], C, pos=(-19.6, 33.4, s * 15.1), tipo="resortePie", cantidad=2)
    pieza(f"cauchoPie{i}", f"Caucho del reposapiés {l}", "aCauchoPie", S, ("Funda de hule con estrías.", "Da agarre a la bota y quita vibración.", "Va encima de la barra."), [f"reposapie{i}"], C, (s,), tipo="cauchoPie", cantidad=2)
    pieza(f"protectorPie{i}", f"Protector del soporte {l}", "aProtectorPie", S, ("Lámina delgada.", "Evita que la bota raye el soporte.", "Va por fuera del soporte."), [f"soportePie{i}"], C, (s,), tipo="protectorPie", cantidad=2)
    pieza(f"cubiertaPie{i}", f"Cubierta {lf} del reposapiés", "aCubiertaPie", S, ("Tapa de plástico.", "Esconde los tornillos del soporte.", "Va arriba del soporte."), [f"soportePie{i}"], C, (s,), sujeta="1 tornillo")
pieza("cubiertaBomba", "Cubierta de la bomba trasera", "aCubiertaBomba", S, ("Tapa de plástico.", "Protege la bomba del freno trasero.", "Va detrás del soporte derecho."), ["soportePie1", "bombaT", "fuelleBT"], CT, sujeta="1 tornillo", tapa=["bombaT", "fuelleBT"])
pieza("pedalFreno", "Pedal del freno trasero", "aPedalPie", S, ("Palanca de acero.", "Al pisarlo empuja la bomba del freno trasero.", "Gira en el soporte derecho del reposapiés."), ["soportePie1"], CT)
pieza("cauchoPedal", "Caucho del pedal de freno", "aCauchoPedal", S, (CAUCHO, "Evita que la bota resbale.", "Cubre la punta del pedal."), ["pedalFreno"], CT)
pieza("oringPedal", "O-ring de la leva de freno", "anilloO", S, (ORING, "Guarda la grasa del eje del pedal.", "Va en el buje del pedal."), ["pedalFreno"], CT, (0.95, 0.12), pos=(-19.6, 29.4, 17.1), giro=(90, 0, 0))
pieza("swicheStopT", "Swiche del stop trasero", "interruptorFreno", S, ("Interruptor de jalón.", "Enciende la luz de freno al pisar el pedal.", "Va en el soporte derecho."), ["soportePie1"], ("chasis", "trasera", "electrico"), ("trasero",), pos=(-24.6, 38.6, 15.8), sujeta="1 tuerca")
pieza("resorteStop", "Resorte del swiche del stop", "resorteTension", S, ("Resorte fino de tensión.", "Une el pedal con el swiche.", "Cuelga del swiche hasta el pedal."), ["swicheStopT", "pedalFreno"], CT, (5,), pos=(-24.6, 33.4, 15.8))
S = "Pedal de cambios"
pieza("pedalCambio", "Pedal de cambios", "aPedalCambio", S, ("Palanca de acero.", "Con el pie izquierdo se eligen las cinco velocidades.", "Gira en el soporte izquierdo del reposapiés."), ["soportePie2"], C)
pieza("pinPedal", "Eje del pedal de cambios", "hPerno", S, ("Perno con cuello liso.", "Es el centro donde gira el pedal.", "Atraviesa el pedal."), ["pedalCambio"], C, (2.8, 0.42), pos=(-19.6, 29.4, -17.2), giro=(0, 180, 0))
pieza("cauchoCambio", "Caucho del pedal de cambios", "hHulePedal", S, (CAUCHO, "Evita que la bota resbale.", "Cubre la punta del pedal."), ["pedalCambio"], C, pos=(-4.6, 29.6, -21))
pieza("levaCambio", "Leva del eje de cambios", "aLevaCambio", S, ("Brazo corto de acero.", "Mueve el eje de cambios del motor.", "Se aprieta en la punta del eje de cambios."), ["motorArmado", "ejeCambio"], C, sujeta="1 tornillo M6")
pieza("varillaCambio", "Varilla de cambios", "aVarilla", S, ("Barra con una rótula en cada punta.", "Lleva el movimiento del pedal al motor.", "Une el pedal con la leva."), ["levaCambio", "pedalCambio"], C)
S = "Reposapiés trasero"
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"soporteAcomp{i}", f"Soporte {l} del reposapiés trasero", "aSoporteAcomp", S, ("Brazo de aluminio a la vista.", "Sostiene el reposapiés del acompañante" + (" y el silenciador." if s > 0 else "."), f"Se atornilla al chasis del lado {l}."), ["cuadro"], C, (s,), sujeta="2 tornillos M8")
    pieza(f"platinaAcomp{i}", f"Plana guía {lf}", "hPlacaClic", S, ("Disco con muescas.", "Da el clic que mantiene el reposapiés abierto o cerrado.", "Va en la bisagra."), [f"soporteAcomp{i}"], C, pos=(-44, 49.75, s * 15.6), tipo="platinaAcomp", cantidad=2)
    pieza(f"balinAcomp{i}", f"Balín del reposapiés trasero {i}", "hBola", S, ("Bola pequeña de acero.", "Entra en las muescas de la plana.", "Va entre la plana y la barra."), [f"platinaAcomp{i}"], C, (0.3,), pos=(-43.2, 49.7, s * 16.4), tipo="balinAcomp", cantidad=2)
    pieza(f"resorteAcomp{i}", f"Resorte del balín {i}", "hResorte", S, ("Resorte muy corto.", "Empuja el balín contra la plana.", "Va debajo del balín."), [f"platinaAcomp{i}"], C, (0.28, 0.9, 5, 0.06), pos=(-43.2, 48.6, s * 16.4), giro=(-90, 0, 0), tipo="resorteAcomp", cantidad=2)
    pieza(f"reposaAcomp{i}", f"Reposapiés trasero {l}", "aBarraPie", S, ("Barra plegable de aluminio.", "Apoya el pie del acompañante.", "Se articula en su soporte."), [f"balinAcomp{i}", f"resorteAcomp{i}"], C, (s, True))
    pieza(f"pinAcomp{i}", f"Pin del reposapiés trasero {l}", "hPasadorPie", S, ("Eje corto de acero.", "Es la bisagra del reposapiés.", "Atraviesa el soporte y la barra."), [f"reposaAcomp{i}"], C, (4.2,), pos=(-44, 48.6, s * 15.6), tipo="pinAcomp", cantidad=2, sujeta="1 pin de seguridad")

# ---------- Gatos ----------
S = "Gato central y lateral"
pieza("gatoCentral", "Gato central", "aGatoCentral", S, ("Soporte de dos patas, recogido.", "Mantiene la moto derecha y con la rueda trasera en el aire.", "Se articula debajo del chasis."), ["cuadro"], C)
pieza("ejeGato", "Eje del gato central", "hEje", S, ("Barra de acero.", "Es la bisagra del gato central.", "Atraviesa las orejas del chasis."), ["gatoCentral"], C, (18.4, 0.68), pos=(-14, 17.6, 0), sujeta="1 pin de seguridad")
pieza("resorteGato", "Resorte del gato central", "resorteTension", S, ("Resorte fuerte de tensión.", "Mantiene el gato arriba o abajo.", "Une el gato con el chasis."), ["gatoCentral"], C, (8,), pos=(-21, 17.6, 9.8), giro=(0, 0, -55))
goma(1, "topeGato", "Antivibrante del gato central", S, "Amortigua el gato al recogerse.", "Va en el travesaño del gato.", ["gatoCentral"], (2.4, 1.4, 2.4), ((-22, 15.6, 3),))
pieza("gatoLateral", "Gato lateral", "aGatoLateral", S, ("Pata de acero, recogida.", "Sostiene la moto inclinada hacia la izquierda.", "Se articula abajo, del lado izquierdo."), ["cuadro"], C)
pieza("bujeGatoLat", "Buje del gato lateral", "hPerno", S, ("Perno con cuello liso.", "Es la bisagra del gato lateral.", "Atraviesa el gato y el chasis."), ["gatoLateral"], C, (1.7, 0.48), pos=(0.6, 17, -12.2), giro=(0, 180, 0), sujeta="1 tuerca")
serie(2, "resorteGatoLat", "Resorte del gato lateral", "resorteTension", S, ("Resorte de tensión.", "Mantiene la pata recogida o extendida. Van dos juntos.", "Une la pata con el chasis."), ["gatoLateral"], C, args=lambda i: (7,), pos=lambda i: (-5.4, 15.6, (-10.8, -12.4)[i]), giro=lambda i: (0, 0, -68))

# ---------- Filtro de aire ----------
S = "Filtro de aire"
CY = 61.6
pieza("cajaAire", "Caja del filtro de aire", "aCajaAire", S, ("Caja de plástico.", "Guarda el filtro y aire en calma para el motor.", "Va detrás del carburador, entre las tapas laterales."), ["cuadro", "motorArmado", "jebe1", "jebe2"], C, sujeta="2 tornillos M6")
pieza("elementoAire", "Elemento del filtro", "aElementoAire", S, ("Papel plegado en un marco.", "Atrapa el polvo antes de que llegue al motor. Se cambia, no se lava.", "Va dentro de la caja."), ["cajaAire"], C, pos=(-19.6, 61.6, 5.6))
serie(2, "selloAire", "Sello de la cubierta", "aSelloAire", S, ("Cordón de espuma.", "Cierra la caja para que todo el aire pase por el filtro.", "Va en la orilla de la tapa."), ["elementoAire"], C, args=lambda i: ((0, 0.35)[i],), pos=lambda i: (0, 0, (6.75, 6.5)[i]))
pieza("tapaAire", "Cubierta del filtro de aire", "aTapaAire", S, ("Tapa de plástico.", "Cierra la caja y aprieta el elemento.", "Va del lado derecho."), ["elementoAire", "selloAire1", "selloAire2"], C, sujeta="4 tornillos", tapa=["elementoAire", "selloAire1", "selloAire2"])
pieza("botaAire", "Manguera del filtro al carburador", "aBotaAire", S, ("Fuelle de hule.", "Lleva el aire limpio al carburador.", "Une la caja con el carburador."), ["cajaAire", "carburador", "motorArmado"], C, pos=(-13.2, CY, 0))
serie(2, "abrazaAire", "Abrazadera de la manguera de aire", "hAbrazadera", S, ("Aro de acero con tornillo.", "Aprieta la manguera para que no entre polvo.", "Va en cada punta de la manguera."), ["botaAire"], C, args=lambda i: (2.62,), pos=lambda i: ((-12.85, -11.2)[i], CY, 0), giro=lambda i: (0, 90, 0))
pieza("resonador", "Resonador", "aResonador", S, ("Cámara vacía de plástico.", "Baja el ruido del aire al entrar.", "Va detrás de la caja del filtro."), ["cajaAire"], C, pos=(-29.8, 65, -4.6))
pieza("tuboEntrada", "Tubo de entrada de aire", "aTuboEntrada", S, ("Boca de plástico.", "Toma el aire fresco de debajo del sillín.", "Va arriba de la caja."), ["cajaAire"], C, pos=(-22, 70, -2))
pieza("mangDesfogue1", "Manguera de desfogue del motor", "hManguera", S, ("Manguera de hule.", "Lleva los gases del motor al filtro para volver a quemarlos.", "Va del motor a la caja."), ["cajaAire", "motorArmado"], C, ("hule", [(-13, 58.4, -6.6), (-9.6, 56, -7.4), (-8, 50.4, -7), (-8.4, 45.6, -5.6)], 0.62))
pieza("mangDesfogue2", "Manguera de drenaje de la caja", "hManguera", S, ("Manguera de hule con tapón.", "Junta el agua y el aceite que quedan en la caja.", "Cuelga debajo de la caja."), ["cajaAire"], C, ("hule", [(-20, 53.4, -5), (-20, 50, -5.8), (-20.4, 46.4, -6.6)], 0.5))
pieza("complementoDes", "Complemento del desfogue", "hAnillo", S, ("Tubo corto de plástico.", "Une la manguera con la caja.", "Va en la salida de la caja."), ["mangDesfogue1"], C, ("negro", 0.8, 0.5, 1.4), pos=(-13.4, 58.7, -6.6), giro=(0, 90, 0))
serie(3, "seguroMang", "Seguro de la manguera", "hGrapa2", S, ("Aro de alambre.", "Sujeta la manguera.", "Va en las puntas de las mangueras."), ["mangDesfogue1", "mangDesfogue2"], C, args=lambda i: ((0.72, 0.72, 0.6)[i],), pos=lambda i: ((-11, 57.2, -7.1), (-8.2, 47.2, -6.1), (-20, 52.2, -5.2))[i], giro=lambda i: ((0, 60, 40), (90, 0, 0), (90, 0, 0))[i])

# ---------- Inyeccion de aire secundario ----------
S = "Aire secundario"
VA = (22, 73.4, -5)
pieza("valvulaAire", "Válvula de aire secundario", "aValvulaAire", S, ("Válvula de membrana.", "Mete aire limpio al escape para terminar de quemar los gases. Contamina menos.", "Va delante del motor, bajo el tanque."), ["cuadro", "bujeSec1", "bujeSec2"], C, pos=VA, sujeta="2 tornillos")
serie(2, "bujeSec", "Buje de la válvula", "hAnillo", S, (BUJE, "Impide que el tornillo aplaste la goma.", "Va en el soporte de la válvula."), ["cuadro"], C, args=lambda i: ("zinc", 0.5, 0.3, 1.1, "y"), pos=lambda i: ((20.4, 23.6)[i], 74.3, -5))
serie(2, "antiSec", "Antivibrante de la válvula", "hAnillo", S, (CAUCHO, "Quita la vibración de la válvula.", "Rodea cada buje."), ["bujeSec1", "bujeSec2"], C, args=lambda i: ("hule", 0.85, 0.52, 0.8, "y"), pos=lambda i: ((20.4, 23.6)[i], 74.45, -5))
P1, P2 = en_cilindro(5.4, 21.4, -3.4), en_cilindro(5.4, 21.4, 3.4)
for i, p in enumerate((P1, P2), 1):
    pieza(f"tuboSec{i}", f"Tubo conector {i}", "aConectorAire", S, ("Tubo corto de acero con una placa.", "Lleva el aire al puerto de escape.", "Se atornilla a la culata."), ["motorArmado", "culata"], C, pos=p, giro=(0, 76, 0), tipo="tuboSec", cantidad=2)
pieza("oringSec", "O-ring del tubo conector", "anilloO", S, (ORING, "Sella la unión con la culata.", "Va debajo del tubo conector."), ["motorArmado", "culata"], C, (0.55, 0.1), pos=(round(P1[0] - 0.1, 2), P1[1], P1[2]), giro=(0, 0, 90))
MS = ([(24.8, 73.2, -5), (26.4, 70.4, -5.2), (22, 62.6, -4.6), (P1[0] + 2.6, P1[1] + 1, P1[2])], [(24.8, 73.2, -5), (27, 70, -3), (24, 62.6, 1.6), (P2[0] + 2.6, P2[1] + 1, P2[2])], [(19.2, 73.2, -5), (12, 74, -5.6), (-4, 72.6, -6.4), (-14, 69.4, -6)])
for i, (ruta, donde) in enumerate(zip(MS, ("al tubo izquierdo", "al tubo derecho", "al filtro de aire")), 1):
    pieza(f"mangSec{i}", f"Manguera de la válvula {donde}", "hManguera", S, ("Manguera de hule.", "Deja pasar el aire de la válvula.", f"Va de la válvula {donde}."), ["valvulaAire", *([f"tuboSec{i}"] if i < 3 else ["cajaAire"])], C, ("hule", ruta, 0.6))
puntas = [MS[0][0], MS[0][3], MS[1][1], MS[1][3], MS[2][0], MS[2][3]]
serie(6, "abrazaSec", "Abrazadera de la manguera de aire secundario", "hGrapa2", S, ("Aro de alambre.", "Aprieta la manguera.", "Va en las puntas de las tres mangueras."), ["mangSec1", "mangSec2", "mangSec3"], C, args=lambda i: (0.7,), pos=lambda i: puntas[i], giro=lambda i: ((0, 90, 20), (0, 60, 0), (90, 0, 0), (0, 60, 0), (0, 90, 0), (0, 80, 0))[i])

# ---------- Radiador de aceite ----------
S = "Radiador de aceite"
RAD, GR = (39.6, 56, 0), (0, 0, 14)
serie(2, "antiRad", "Antivibrante del radiador", "hAnillo", S, (CAUCHO, "Quita la vibración del radiador.", "Va en cada oreja de arriba."), ["cuadro"], C, args=lambda i: ("hule", 0.9, 0.4, 0.8), pos=lambda i: (37.8, 63, (5, -5.8)[i]), giro=lambda i: (0, 90, 0))
pieza("radiador", "Radiador de aceite", "aRadiador", S, ("Panel de aluminio con tubos y aletas.", "Enfría el aceite del motor con el aire de la marcha.", "Va al frente, detrás de la rueda delantera."), ["cuadro", "antiRad1", "antiRad2"], C, pos=RAD, giro=GR, sujeta="2 tornillos M6")
pieza("protRad", "Protector del radiador", "aProtectorRadiador", S, ("Rejilla de plástico.", "Detiene las piedras que lanza la rueda.", "Va delante del radiador."), ["radiador"], C, pos=RAD, giro=GR, sujeta="2 tornillos")
for i, (s, nombre, ruta) in enumerate(((1, "de entrada", [(37.2, 59.6, 8), (34, 58, 9), (28, 50, 9.6), (22, 44.6, 9.6), (15.6, 41, 9.4)]), (-1, "de salida", [(38.8, 51.8, -8), (35.4, 50, -8.8), (27, 45, -8.4), (20, 43, -6.4), (15.2, 43.4, -3.4)])), 1):
    pieza(f"tuboRad{i}", f"Tubo {nombre} de aceite", "hManguera", S, ("Manguera con puntas de metal.", "Lleva el aceite caliente al radiador." if i == 1 else "Regresa el aceite frío al motor.", "Une el motor con el radiador."), ["radiador", "motorArmado"], C, ("negroMate", ruta, 0.6))
    serie_p = (ruta[0], ruta[-1])
    for j, p in enumerate(serie_p):
        pieza(f"oringRad{2 * i - 1 + j}", f"O-ring del tubo de aceite {2 * i - 1 + j}", "anilloO", S, (ORING, "Sella la unión del tubo.", "Va en cada punta de los dos tubos."), ["radiador", "motorArmado"], C, (0.75, 0.13), pos=p, giro=(0, 0, 90) if j == 0 else (90, 0, 0), tipo="oringRad", cantidad=4)

# ---------- Escape ----------
S = "Escape"
pieza("empaqueEsc", "Empaque del escape", "hEmpaque", S, ("Aro de metal blando.", "Impide que se escape gas en la unión con el motor.", "Va en el puerto de escape."), ["cuadro", "motorArmado", "culata"], C, (2, 1.6, 0.4), pos=(15.2, 54.7, 0), giro=(0, 90, 0))
pieza("tuboEscape", "Tubo de escape", "aTuboEscape", S, ("Tubo de acero de color bronce.", "Lleva los gases calientes del motor al silenciador.", "Baja por el frente y pasa por la derecha."), ["empaqueEsc"], C, sujeta="2 tuercas M8")
pieza("antiSil", "Antivibrante del silenciador", "hAnillo", S, (CAUCHO, "Quita la vibración entre el escape y el chasis.", "Va en el soporte trasero derecho."), ["soporteAcomp1"], C, ("hule", 1.1, 0.5, 1.6), pos=(-43.6, 45.4, 13.2))
pieza("silenciador", "Silenciador de doble salida", "aSilenciador", S, ("Cámara ovalada negra con dos salidas.", "Baja el ruido de los gases y limpia parte de ellos.", "Va del lado derecho, junto a la rueda trasera."), ["tuboEscape", "soporteAcomp1", "antiSil"], C, sujeta="1 tornillo M8 y 1 abrazadera")
pieza("cubiertaSil", "Cubierta del silenciador", "aCubiertaSil", S, ("Media caña negra.", "Protege la pierna del calor.", "Cubre el lado de afuera del silenciador."), ["silenciador"], C, sujeta="2 tornillos M6")

# ---------- Tanque ----------
S = "Tanque de gasolina"
goma(2, "antiTanqueD", "Antivibrante delantero del tanque", S, "Apoya el frente del tanque sin ruido.", "Va en los topes del chasis.", ["cuadro"], (2.4, 1.6, 1.6), ((22, 81.6, 4.2), (22, 81.6, -4.2)))
goma(2, "antiTanqueL", "Antivibrante lateral del tanque", S, "Evita que el tanque roce el chasis.", "Va a cada lado del tubo superior.", ["cuadro"], (3, 1.4, 0.8), ((6, 78.4, 2.4), (6, 78.4, -2.4)))
goma(2, "antiTanqueT", "Antivibrante trasero del tanque", S, "Apoya la parte de atrás del tanque.", "Va debajo de la oreja trasera.", ["cuadro"], (2.4, 1, 2.4), ((-16.4, 78.6, 1.8), (-16.4, 78.6, -1.8)))
goma(2, "antiTanqueR", "Antivibrante redondo del tanque (6.5×24)", S, "Quita la vibración del tornillo.", "Va en el tornillo trasero.", ["antiTanqueT1", "antiTanqueT2"], (1.6, 0.6, 1.6), ((-17.2, 79.5, 1.8), (-17.2, 79.5, -1.8)))
pieza("tanque", "Tanque de gasolina (12 litros)", "aTanque", S, ("Depósito de lámina de acero, negro mate.", "Guarda 12 litros de gasolina.", "Va sobre el chasis, delante del sillín."),
      ["cuadro", "motorArmado", "cajaAire", *[f"antiTanque{k}{i}" for k in "DLTR" for i in (1, 2)]], C, sujeta="1 tornillo M8")
serie(2, "bujeTanque", "Buje del tanque", "hAnillo", S, (BUJE, "Impide que el tornillo aplaste las gomas.", "Va en la oreja trasera."), ["tanque"], C, args=lambda i: ("zinc", 0.6, 0.42, 0.8, "y"), pos=lambda i: (-17.4, 80.1, (1.8, -1.8)[i]))
pieza("medidorGas", "Medidor de gasolina", "hNivel", S, ("Flotador con una resistencia.", "Mide cuánta gasolina queda y lo dice en el velocímetro.", "Va debajo del tanque."), ["tanque"], CE, pos=(-1, 78, -7), giro=(0, 0, 0), sujeta="4 tornillos")
serie(2, "empaqueGrifo", "Empaque del grifo", "anilloO", S, (ORING, "Evita fugas de gasolina.", "Va entre el grifo y el tanque."), ["tanque"], C, args=lambda i: ((1.1, 0.9)[i], 0.14), pos=lambda i: (-6, (76.4, 76.15)[i], -8.4), giro=lambda i: (0, 0, 0))
pieza("grifo", "Grifo de gasolina", "aGrifo", S, ("Llave con filtro.", "Abre, cierra o pasa a la reserva de gasolina.", "Va debajo del tanque, a la izquierda."), ["empaqueGrifo1", "empaqueGrifo2"], C, pos=(-6, 73.6, -8.4), sujeta="2 tornillos")
pieza("mangGas", "Manguera de gasolina", "hManguera", S, ("Manguera de hule.", "Baja la gasolina del grifo al carburador.", "Une los dos."), ["grifo", "carburador", "motorArmado"], C, ("hule", [(-6, 70.6, -8.4), (-6, 67.6, -8), (-7, 64.4, -6.2), (-8, 62.4, -4.2)], 0.5))
serie(2, "abrazaGas", "Abrazadera de la manguera de gasolina", "hGrapa2", S, ("Aro de alambre.", "Aprieta la manguera.", "Va en cada punta."), ["mangGas"], C, args=lambda i: (0.58,), pos=lambda i: ((-6, 69.6, -8.4), (-7.6, 63, -5))[i], giro=lambda i: ((90, 0, 0), (40, 0, 40))[i])
pieza("drenTanque", "Manguera de drenaje del tanque", "hManguera", S, ("Manguera delgada.", "Saca el agua que cae junto a la tapa.", "Baja por detrás del motor."), ["tanque"], C, ("negroMate", [(2, 78, 6), (-6, 76, 7), (-11.4, 70, 7.4), (-16, 60, 11), (-16.6, 44, 14.2), (-16.4, 24, 14.6)], 0.3))
pieza("soporteTapaT", "Soporte de la tapa del tanque", "aSoporteTapa", S, ("Aro de acero.", "Sostiene la tapa y su cerradura.", "Va en la boca del tanque."), ["tanque"], C, pos=(8.6, 98.6, 0))
pieza("oringTapaT", "O-ring de la tapa del tanque", "anilloO", S, (ORING, "Impide que salga gasolina o entre agua.", "Va debajo de la tapa."), ["soporteTapaT"], C, (3, 0.16), pos=(8.6, 98.8, 0))
pieza("tapaTanque", "Tapa del tanque con llave", "aTapaTanque", S, ("Tapa de aluminio tipo avión.", "Cierra el tanque con la misma llave de la moto.", "Va arriba del tanque."), ["soporteTapaT", "oringTapaT"], C, pos=(8.6, 98.7, 0), sujeta="6 tornillos allen", tapa=["oringTapaT", "soporteTapaT"])

# ---------- Canister ----------
S = "Canister"
CAN = (-2, 71.4, 6.4)
pieza("cauchoCan", "Caucho del canister", "hAnillo", S, (CAUCHO, "Sostiene el canister sin vibración.", "Rodea el canister."), ["cuadro"], C, ("hule", 2.75, 2.52, 2.4), pos=(-3.2, 71.4, 6.4), giro=(0, 90, 0))
pieza("canister", "Canister", "aCanister", S, ("Bote de plástico lleno de carbón activo.", "Guarda los vapores del tanque para que el motor los queme.", "Va bajo el tanque, del lado derecho."), ["cauchoCan"], C, pos=CAN)
pieza("cubiertaCan", "Cubierta del canister", "aCubiertaCanister", S, ("Media caña de plástico.", "Protege el canister del calor.", "Va por fuera del canister."), ["canister"], C, pos=CAN, sujeta="1 tornillo")
pieza("purga", "Válvula de purga", "hSolenoide", S, ("Válvula pequeña.", "Deja pasar los vapores al carburador con el motor encendido.", "Va entre el canister y el carburador."), ["cuadro"], C, pos=(9.4, 70.8, 6.2), giro=(0, 0, 0))
for i, (nombre, uso, ruta) in enumerate((("del tanque al canister", "Lleva los vapores del tanque.", [(4.2, 72.4, 7.2), (7, 74.6, 7.6), (6, 77.6, 7.4)]), ("de drenaje del canister", "Deja salir el agua.", [(-8, 70.8, 6.4), (-11, 68, 7.4), (-15.4, 58, 11), (-17, 40, 14.6), (-17, 24, 15)]),
                                        ("de purga", "Une el canister con la válvula.", [(4.2, 71, 5.2), (5.6, 70.6, 5.6), (6.6, 70.8, 6.2)]), ("de la válvula al carburador", "Lleva los vapores al motor.", [(12.2, 70.8, 6.2), (13, 67.4, 7.6), (4, 64.6, 7.4), (-3, 62, 5), (-5.4, 61.8, 2.6)])), 1):
    pieza(f"mangCan{i}", f"Manguera {nombre}", "hManguera", S, ("Manguera de hule.", uso, "Va en el circuito del canister."), [("canister" if i < 4 else "purga"), *(["motorArmado"] if i == 4 else [])], C, ("hule", ruta, 0.38))
serie(4, "abrazaCan", "Abrazadera del canister", "hGrapa2", S, ("Aro de alambre.", "Aprieta la manguera.", "Va en las puntas de las mangueras."), ["mangCan1", "mangCan2", "mangCan3", "mangCan4"], C, args=lambda i: (0.46,), pos=lambda i: ((4.8, 72.8, 7.3), (-8.6, 70.4, 6.5), (4.8, 70.8, 5.4), (12.5, 69.6, 6.6))[i], giro=lambda i: (0, 90, 0))

# ---------- Cubiertas del tanque ----------
S = "Cubiertas del tanque"
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"cubInterna{i}", f"Cubierta interna {lf} del tanque", "aCubiertaInterna", S, ("Panel de plástico negro.", "Sostiene la cubierta de afuera y guía el aire.", f"Va del lado {l}, por dentro."), ["tanque"], C, (s,), sujeta="2 tornillos")
    pieza(f"rejInterna{i}", f"Rejilla interna {lf}", "aRejillaInterna", S, ("Rejilla de plástico.", "Deja pasar el aire hacia el motor.", "Va al frente de la cubierta interna."), [f"cubInterna{i}"], C, (s,))
    pieza(f"cubTanque{i}", f"Cubierta {lf} del tanque", "aCubiertaCostado", S, ("Alerón de plástico negro mate.", "Lleva el aire al motor y da la forma agresiva de la Apache.", f"Va en el costado {l} del tanque."), [f"cubInterna{i}", f"rejInterna{i}"], C, (s,), sujeta="3 tornillos")
goma(3, "antiCub", "Antivibrante de la cubierta", S, "Evita que las cubiertas suenen.", "Va entre el tanque y las cubiertas.", ["tanque"], (1.6, 0.6, 1.6), ((18, 98.8, 5), (18, 98.8, -5), (-8, 90.4, 0)))
pieza("cubCentral", "Cubierta central del tanque", "aCubiertaCentral", S, ("Tapa de plástico gris.", "Une los dos costados por arriba.", "Va delante de la tapa del tanque."), ["tanque", "antiCub1", "antiCub2"], C, sujeta="2 tornillos")
pieza("cubTanque", "Cubierta trasera del tanque", "aCubiertaTanque", S, ("Tapa angosta de plástico gris.", "Protege la pintura del roce de la ropa.", "Va entre la tapa del tanque y el sillín."), ["tanque", "antiCub3"], C, sujeta="1 tornillo")
S = "Calcomanías"
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"logo{i}", f"Logo TVS {l}", "aLogoCaballo", S, ("Caballo plateado, emblema de TVS.", "Identifica la marca.", f"Va en el lado {l} del tanque."), ["tanque"], C, (s,), cantidad=2)
    pieza(f"calcaRTR{i}", f"Calcomanía RTR {lf}", "aCalcaRTR", S, ("Lámina adhesiva con el nombre RTR.", "RTR significa Racing Throttle Response: respuesta de acelerador de carreras.", f"Va en el lado {l} del tanque."), ["tanque"], C, (s,))
    pieza(f"calcaCub{i}", f"Calcomanía {lf} de la cubierta", "aCalcaCostado", S, ("Lámina adhesiva roja y gris.", "Da los colores de la versión Racing.", f"Va en la cubierta {lf} del tanque."), [f"cubTanque{i}"], C, (s,))

# ---------- Sillines ----------
S = "Sillines"
for cual, clave, nombre, uso, n1, apoyo, gomas in (
        ("del", "sillinDel", "delantero", "Ahí se sienta el conductor. Queda a 80 cm del suelo.", 4, ["cuadro", "tanque"], ((-20, 76.6, 6), (-20, 76.6, -6), (-38, 76, 7), (-38, 76, -7))),
        ("tras", "sillinTras", "trasero", "Ahí se sienta el acompañante.", 2, ["cuadro"], ((-52, 85.4, 4), (-66, 88, 0)))):
    pieza(f"base{clave[0].upper()}{clave[1:]}", f"Base del sillín {nombre}", "aBaseSillin", S, ("Placa de plástico duro.", "Da forma al sillín y lo une a la moto.", "Va debajo de la espuma."), apoyo, C, (cual,))
    goma(n1, f"antiS{cual}", f"Antivibrante del sillín {nombre}", S, "Apoya el sillín sobre el chasis sin ruido.", "Va debajo de la base.", [f"base{clave[0].upper()}{clave[1:]}"], (2.2, 0.8, 1.6), gomas)
    pieza(clave, f"Sillín {nombre}", "aSillin", S, ("Espuma forrada de vinilo negro.", uso, "Va sobre su base."), [f"base{clave[0].upper()}{clave[1:]}", *[f"antiS{cual}{i + 1}" for i in range(n1)]], C, (cual,))
goma(2, "antiSbase", "Antivibrante de la base", S, "Quita el juego entre los dos sillines.", "Va en la unión de los dos.", ["baseSillinTras"], (1.6, 0.6, 1.6), ((-49, 85, 3), (-49, 85, -3)))
serie(2, "seguroSillin", "Seguro del sillín", "aSeguroSillin", S, ("Gancho de acero con resorte.", "Traba el sillín. Se abre con la llave de la moto.", "Va en el chasis, debajo de cada sillín."), ["cuadro", "planaSillin1", "planaSillin2"], C, pos=lambda i: ((-50, 82, 0), (-71, 87.6, 0))[i])
for i, (ruta, nombre) in enumerate((([(-54, 80.4, -9.6), (-52, 81.6, -6), (-50.6, 81, -2)], "delantero"), ([(-54, 80.4, -9.6), (-60, 83, -7), (-68, 86, -4), (-71, 86.4, -2)], "trasero")), 1):
    cable(f"cableSillin{i}", f"Cable del seguro {nombre}", "control", S, ruta, ("Cable de acero con funda.", "Jala el seguro al girar la llave.", "Va de la cerradura al seguro."), [f"seguroSillin{i}"], C, rollo=(5, 1.2, 5))

# ---------- Cubiertas del motor y defensa ----------
S = "Cubiertas del motor"
pieza("defensa", "Defensa delantera", "aDefensa", S, ("Barra de acero negra que rodea el motor.", "Protege el motor y las piernas si la moto se cae.", "Se atornilla al frente del chasis."), ["cuadro", "soporteMotorD1", "soporteMotorD2"], C, sujeta="4 tornillos M8")
serie(2, "protDefensa", "Protector del tubo", "aTuboDefensa", S, ("Funda de hule.", "Se raspa ella en vez de la barra.", "Va en la curva de la defensa."), ["defensa"], C, args=lambda i: ((1, -1)[i],))
serie(2, "soporteQuilla", "Soporte de la cubierta del motor", "hPlaquita", S, ("Placa de acero.", "Sostiene la cubierta de abajo.", "Se atornilla al chasis."), ["cuadro"], C, args=lambda i: (5, 2), pos=lambda i: (20, 21, (9.4, -9.4)[i]), giro=lambda i: (0, 0 if i == 0 else 180, 0))
goma(3, "antiQuilla", "Antivibrante de la cubierta del motor", S, "Quita la vibración de la cubierta.", "Va en los puntos de apoyo.", ["soporteQuilla1", "soporteQuilla2"], (1.6, 0.7, 1.6), ((20, 19.4, 9.4), (20, 19.4, -9.4), (-8, 18.6, 0)))
pieza("quillaCentral", "Cubierta central del motor", "aQuillaCentral", S, ("Panel de plástico.", "Cierra la parte de abajo y une los dos costados.", "Va debajo del motor."), ["antiQuilla1", "antiQuilla2", "antiQuilla3"], C, sujeta="2 tornillos")
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"quilla{i}", f"Cubierta {lf} del motor", "aQuilla", S, ("Panel de plástico negro mate.", "Protege la parte baja del motor de piedras y lodo.", f"Va abajo, del lado {l}."), ["quillaCentral", "tuboEscape"], C, (s,), sujeta="3 tornillos")
    pieza(f"calcaQuilla{i}", f"Calcomanía {lf} de la quilla", "aCalcaQuilla", "Calcomanías", ("Franja adhesiva roja.", "Da los colores de la versión Racing.", "Va en la cubierta del motor."), [f"quilla{i}"], C, (s,))

# ---------- Tapas laterales y cola ----------
S = "Tapas laterales"
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"tapaInf{i}", f"Tapa lateral inferior {lf}", "aTapaInferior", S, ("Panel de plástico negro mate.", "Cubre el espacio detrás del motor.", f"Va del lado {l}, debajo de la tapa lateral."), ["cuadro"], C, (s,), sujeta="2 tornillos")
    pieza(f"tapaLat{i}", f"Tapa lateral {lf}", "aTapaLateral", S, ("Panel de plástico negro brillante.", "Protege el filtro de aire y la parte eléctrica.", f"Va del lado {l}, debajo del sillín."), ["cuadro", "tanque", "tapaAire"] if s > 0 else ["cuadro", "tanque", "cajaAire"], C, (s,), sujeta="2 tornillos y 1 jebe")
    pieza(f"rejTapa{i}", f"Rejilla de la tapa {lf}", "aRejillaTapa", S, ("Malla de plástico.", "Deja pasar aire al filtro.", "Va en la parte alta de la tapa."), [f"tapaLat{i}"], C, (s,))
    pieza(f"calcaApache{i}", f"Emblema Apache {l}", "aCalcaApache", "Calcomanías", ("Letras plateadas con el nombre del modelo.", "Identifican la moto.", f"Va en la tapa lateral {lf}."), [f"tapaLat{i}"], C, (s,))
S = "Cola"
goma(4, "antiCola", "Antivibrante de la cola", S, "Evita que los paneles suenen.", "Va entre el chasis y las cubiertas.", ["cuadro"], (1.4, 0.7, 1.4), ((-44, 78.4, 9), (-44, 78.4, -9), (-70, 87.4, 6.6), (-70, 87.4, -6.6)))
pieza("cubChasisTras", "Cubierta trasera del chasis", "aFondoCola", S, ("Panel de plástico.", "Cierra la cola por debajo.", "Va encima de la rueda trasera."), ["cuadro"], C, sujeta="4 tornillos")
pieza("guantera", "Guantera", "aGuantera", S, ("Bandeja de plástico.", "Guarda la herramienta y los papeles.", "Va debajo del sillín trasero."), ["cuadro", "cubChasisTras"], C, sujeta="2 tornillos")
pieza("herramienta", "Herramienta", "aHerramienta", S, ("Estuche con llaves y destornillador.", "Sirve para ajustes sencillos en el camino.", "Va en la guantera."), ["guantera"], C, pos=(-61, 84.8, 0), giro=(0, 90, -20))
for i, (s, l, lf, _) in enumerate(LADOS, 1):
    pieza(f"cola{i}", f"Cubierta {lf} del sillín", "aCola", S, ("Panel de plástico negro brillante.", "Da forma a la cola y esconde el chasis.", f"Va del lado {l}, debajo de los sillines."), ["cuadro", "antiCola1", "antiCola2", "antiCola3", "antiCola4", "cubChasisTras"], C, (s,), sujeta="3 tornillos")
    pieza(f"rejCola{i}", f"Rejilla de la cola {lf}", "aRejillaCola", S, ("Rejilla de plástico.", "Es un adorno que imita una salida de aire.", "Va en la cubierta del sillín."), [f"cola{i}"], C, (s,))
    for parte, nombre in (("sup", "superior"), ("inf", "inferior")):
        pieza(f"calcaCola{parte}{i}", f"Calcomanía {nombre} {lf} de la cola", "aCalcaCola", "Calcomanías", ("Lámina adhesiva.", "Lleva el nombre RTR 200." if parte == "sup" else "Es la franja roja de la versión Racing.", "Va en la cubierta del sillín."), [f"cola{i}"], C, (s, parte))
pieza("colaCentral", "Cubierta central del sillín", "aColaCentral", S, ("Tapa de plástico.", "Une los dos costados de la cola.", "Va detrás del sillín trasero."), ["cola1", "cola2"], C, sujeta="2 tornillos")
pieza("agarradera", "Agarradera del acompañante", "aAgarradera", S, ("Barra de aluminio negra.", "De ella se sujeta el acompañante.", "Rodea el sillín trasero."), ["cuadro", "cola1", "cola2"], C, sujeta="4 tornillos M8")
