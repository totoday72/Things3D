"""Chasis, basculante, suspension Pro-Link, estribos, enfriamiento, admision, escape y protecciones."""
from math import atan2, degrees

from ._moto import AGUJAS, ARANDELA, BOLAS, BUJE, HULE, LADOS, ORING, RETEN, cable, en_cilindro, en_motor, girar, pieza, serie

C, CT, CE, CF = "chasis", ("chasis", "trasera"), ("chasis", "electrico"), ("chasis", "frontal")
PIV, ARRIBA, ABAJO = (-23.5, 42.5), (-20, 74), (-33, 37)
LINK_B, LINK_C, TIR = (-34.5, 34), (-28.8, 28.2), (-21, 29.4)
RUEDA = (-81.5, 33.2)

# ---------- Chasis ----------
S = "Chasis"
pieza("cuadro", "Chasis de semidoble cuna", "atChasis", S,
      ("Esqueleto de tubos de acero soldados, pintado de blanco. Un tubo baja del frente y se abre en dos por debajo del motor.",
       "Sostiene todas las piezas y mantiene alineadas las ruedas. El motor también le da rigidez.", "Es la base del armado: todo lo demás se fija a él."), grupos=C)
pieza("etiquetaVin", "Etiqueta del chasis", "atEtiqueta", S, ("Lámina adhesiva metálica.", "Lleva la marca y el código del modelo, CRF1100L4D.", "Va en el costado del tubo de dirección."), ["cuadro"], C, ("vin",), pos=(32.6, 90, 0.75))
pieza("subchasis", "Subchasis trasero", "atSubchasis", S, ("Estructura de tubos de aluminio.", "Sostiene los asientos, la parrilla y el equipaje. Va atornillada para poder cambiarla si se dobla.", "Se une al chasis detrás del motor."), ["cuadro"], CT, sujeta="4 pernos")
pieza("cruceta", "Travesaño delantero", "atCruceta", S, ("Pieza de acero.", "Une los dos tubos de adelante.", "Va al frente, debajo de los radiadores."), ["cuadro"], C, pos=(30.8, 52, 0), sujeta="4 pernos")
for i, (s, l, lf) in enumerate(LADOS, 1):
    for clave, nombre, cual, uso, donde in (("placaFr", "Placa delantera", "fr", "Une el frente del motor con el chasis.", "Va al frente, arriba de la cuna."), ("placaBajo", "Placa delantera inferior", "bajo", "Sostiene el motor por abajo.", "Va en la curva de la cuna."),
                                          ("placaCul", "Placa de la culata", "culata", "Une la culata con el chasis y le da firmeza.", "Va junto a la culata."), ("placaAtras", "Placa trasera superior", "atras", "Sujeta el motor por detrás.", "Va arriba del basculante.")):
        pieza(f"{clave}{i}", f"{nombre} {'derecha' if s > 0 else 'izquierda'} del motor", "atPlacaMotor", S, ("Placa de acero negra.", uso, donde), ["cuadro"], C, (cual, s), tipo=f"{clave}{i}", sujeta="2 pernos")
for i, (x, y, l, donde) in enumerate(((29, 56, 13, "delantero de arriba"), (21.6, 31, 26, "delantero de abajo"), (-17, 58, 28, "trasero de arriba"), (-21, 29.4, 29.4, "trasero de abajo")), 1):
    pieza(f"pernoMotor{i}", f"Perno {donde} del motor", "hPernoMotor", S, ("Perno largo de acero con tuerca.", "Fija el motor al chasis.", f"Atraviesa el motor, en el punto {donde}."), ["cuadro", "motorArmado", "placaFr1", "placaBajo1", "placaAtras1"], C, (l,), pos=(x, y, 0), sujeta="1 tuerca", tipo=f"pernoMotor{l}")
for clave, letra, pts, r in (("bujeC", "C", ((29, 56, 7.4), (29, 56, -8.6)), 0.95), ("bujeA", "A", ((-17, 58, 14.1), (-17, 58, -15.3)), 1.05), ("bujeD", "D", ((21.6, 31, 13.3), (21.6, 31, -14.5)), 0.95)):
    serie(2, clave, f"Separador {letra} del motor", "hAnillo", S, (BUJE, "Llena el espacio entre el motor y su placa.", "Va en el perno del motor."), ["cuadro"], C, args=lambda i, r=r: ("zinc", r, 0.6, 1.2), pos=lambda i, pts=pts: pts[i])
serie(2, "polvoPivote", "Guardapolvo del pivote", "reten", S, (RETEN, "No deja entrar agua al eje.", "Va en cada lado del pivote."), ["cuadro"], CT, args=lambda i: (2.2, 1.3, 0.5), pos=lambda i: (*PIV, (13.8, -14.3)[i]))
pieza("soporteProt", "Soporte del protector de cárter", "atCruceta", S, ("Pieza de acero.", "Sostiene el protector por delante.", "Va en la parte baja de la cuna."), ["cuadro"], C, pos=(22, 25.4, 0), sujeta="2 pernos")
pieza("huleGuarda", "Hule del subchasis", "hTope2", S, (HULE, "Evita que el guardabarros golpee el subchasis.", "Va en el travesaño trasero."), ["subchasis"], CT, (3, 1, 3), pos=(-74, 88.4, 0))

# ---------- Basculante ----------
S = "Basculante"
pieza("basculante", "Basculante de aluminio", "atBasculante", S, ("Brazo doble de aluminio fundido en una pieza.", "Sostiene la rueda trasera y la deja subir y bajar.", "Se articula en el chasis, detrás del motor."), ["cuadro"], CT)
pieza("collarPiv", "Tubo del pivote", "hAnillo", S, ("Tubo largo de acero pulido.", "Es la superficie donde giran los rodamientos.", "Va dentro del basculante."), ["basculante"], CT, ("aceroPulido", 1.35, 1.02, 25), pos=(*PIV, -12.5))
serie(2, "agujasPiv", "Rodamiento de agujas del basculante", "hAgujas", S, (AGUJAS, "Deja girar el basculante sin juego.", "Entra a presión en cada lado."), ["collarPiv"], CT, args=lambda i: (1.37, 1.78, 2.4), pos=lambda i: (*PIV, (11, -9.6)[i]))
pieza("bolasPiv", "Rodamiento de bolas del basculante (6003)", "rodamiento", S, (BOLAS, "Fija la posición del basculante de lado a lado.", "Va en el lado derecho."), ["collarPiv"], CT, (1.78, 1.36, 0.8), pos=(*PIV, 8.6))
pieza("seguroPiv", "Seguro interno del rodamiento", "hSeguro", S, ("Aro elástico.", "Impide que el rodamiento se salga.", "Va en una ranura del basculante."), ["bolasPiv"], CT, (1.74,), pos=(*PIV, 9.8))
serie(3, "polvoBasc", "Guardapolvo del basculante", "reten", S, (RETEN, "Guarda la grasa de los rodamientos.", "Va en las orillas del pivote."), ["agujasPiv1", "agujasPiv2"], CT, args=lambda i: (1.78, 1.36, 0.4), pos=lambda i: (*PIV, (13.2, -13.6, -8)[i]))
pieza("retenBasc", "Retén del basculante", "reten", S, (RETEN, "Sella el lado de la cadena.", "Va en el lado izquierdo."), ["agujasPiv2"], CT, (1.78, 1.36, 0.35), pos=(*PIV, -13.2))
serie(2, "collarLado", "Separador lateral del pivote", "hAnillo", S, (BUJE, "Centra el basculante en el chasis.", "Va en cada punta del tubo del pivote."), ["collarPiv"], CT, args=lambda i: ("zinc", 1.6, 1.02, 0.8), pos=lambda i: (*PIV, (13.6, -14.4)[i]))
pieza("ejePiv", "Eje del basculante", "hEje", S, ("Perno largo y grueso de acero.", "Es la bisagra de la suspensión trasera.", "Atraviesa el chasis, el motor y el basculante."), ["collarLado1", "collarLado2", "polvoPivote1", "polvoPivote2", "motorArmado"], CT, (35.6, 1, 1.6), pos=(*PIV, 0), sujeta="1 tuerca de seguridad de 16 mm")
pieza("patin", "Patín de la cadena", "atPatinCadena", S, ("Funda de hule duro.", "Evita que la cadena desgaste el aluminio.", "Rodea el inicio del brazo izquierdo."), ["basculante"], CT, ("patin",), sujeta="2 tornillos con arandela")
serie(2, "arandelaPatin", "Arandela del patín", "arandela", S, (ARANDELA, "Reparte la presión del tornillo sobre el hule.", "Va en el patín."), ["patin"], CT, args=lambda i: (0.8, 0.35, 0.15), pos=lambda i: ((-30, -36)[i], 45.6, -14))
for i, (s, l, _) in enumerate(LADOS, 1):
    pieza(f"ajusteCad{i}", f"Perno ajustador {l} de la cadena", "atAjusteCadena", S, ("Perno largo.", "Mueve la rueda hacia atrás para tensar la cadena.", "Va en la punta del basculante."), ["basculante"], CT, (s, "perno"), tipo=f"ajusteCad{i}", cantidad=2)
    pieza(f"tuercaCad{i}", f"Tuerca del ajustador {l}", "atAjusteCadena", S, ("Tuerca de acero.", "Fija el perno ajustador.", "Va en el perno ajustador."), [f"ajusteCad{i}"], CT, (s, "tuerca"), tipo=f"tuercaCad{i}", cantidad=2)

# ---------- Pro-Link ----------
S = "Suspensión Pro-Link"
pieza("palancaLink", "Palanca de la suspensión", "atPalancaLink", S, ("Triángulo de aluminio.", "Multiplica el movimiento: la suspensión es suave al inicio y firme al final.", "Une el basculante, el amortiguador y el tirante."), ["basculante"], CT, sujeta="1 perno con tuerca")
pieza("tiranteLink", "Tirante de la suspensión", "atTiranteLink", S, ("Par de brazos de aluminio.", "Une la palanca con el chasis.", "Va debajo del basculante."), ["palancaLink", "cuadro"], CT, sujeta="2 pernos con tuerca")
serie(4, "agujasLink", "Rodamiento de agujas (17×24×30)", "hAgujas", S, (AGUJAS, "Deja girar la articulación bajo mucha carga.", "Va dentro de la palanca."), ["palancaLink"], CT, args=lambda i: (0.86, 1.2, 1.5), pos=lambda i: (*(LINK_B, LINK_C)[i // 2], (1.6, -1.6)[i % 2]))
pieza("agujasTir", "Rodamiento de agujas (17×24×17)", "hAgujas", S, (AGUJAS, "Deja girar el tirante en el chasis.", "Va en la punta del tirante."), ["tiranteLink"], CT, (0.86, 1.2, 1.7), pos=(*TIR, 0))
serie(2, "agujasAmort", "Rodamiento de agujas (20×26×20)", "hAgujas", S, (AGUJAS, "Deja mover el amortiguador sin fricción.", "Va en el ojo de arriba del amortiguador."), ["amortiguador"], CT, args=lambda i: (0.86, 1.08, 1.4), pos=lambda i: (*ARRIBA, (0.8, -0.8)[i]))
serie(4, "polvoLink", "Guardapolvo de la articulación", "reten", S, (RETEN, "Protege los rodamientos del lodo.", "Va a los lados de cada rodamiento."), ["palancaLink"], CT, args=lambda i: (1.35, 0.86, 0.3), pos=lambda i: (*(LINK_B, LINK_C)[i // 2], (2.9, -3.2)[i % 2]))
for clave, nombre, p, l, a in (("collarLinkB1", "Buje B de la palanca (1)", LINK_B, 6, "agujasLink1"), ("collarLinkB2", "Buje B de la palanca (2)", LINK_C, 6, "agujasLink3"), ("collarLinkC", "Buje C del tirante", TIR, 5, "agujasTir"), ("collarLinkD", "Buje D del amortiguador", ARRIBA, 3.6, "agujasAmort1")):
    pieza(clave, nombre, "hAnillo", S, (BUJE, "Es la superficie lisa donde rueda el rodamiento.", "Va dentro del rodamiento."), [a], CT, ("aceroPulido", 0.84, 0.55, l), pos=(*p, -l / 2), **({"tipo": "collarLinkB", "cantidad": 2} if "B" in clave[-2:] else {}))
GIRO = round(-degrees(atan2(ARRIBA[0] - ABAJO[0], ARRIBA[1] - ABAJO[1])), 2)
pieza("amortiguador", "Amortiguador trasero Showa EERA", "atAmortiguador", S, ("Cilindro de aceite y gas con depósito aparte. Una válvula eléctrica cambia su dureza.", "Absorbe los golpes. La computadora lo ajusta mientras se maneja.", "Va en el centro, entre la palanca y el chasis."),
      ["palancaLink", "cuadro"], CT, ("cuerpo",), pos=(*ABAJO, 0), giro=(0, 0, GIRO), sujeta="2 pernos con tuerca")
pieza("resorteAmort", "Resorte trasero", "atAmortiguador", S, ("Resorte grueso de acero rojo.", "Sostiene el peso de atrás.", "Rodea el amortiguador."), ["amortiguador"], CT, ("resorte",), pos=(*ABAJO, 0), giro=(0, 0, GIRO))
pieza("precarga", "Ajustador eléctrico de precarga", "atAmortiguador", S, ("Anillo hidráulico.", "Comprime el resorte según el peso que lleva la moto.", "Va arriba del resorte."), ["resorteAmort"], CT, ("precarga",), pos=(*ABAJO, 0), giro=(0, 0, GIRO))
pieza("etiquetaAm", "Etiqueta del amortiguador", "atEtiqueta", S, ("Lámina adhesiva.", "Indica la marca y las advertencias del gas a presión.", "Va en el depósito de gas."), ["amortiguador"], CT, ("gas",), pos=(-19, 66, 2.3), giro=(0, 0, 70))
pieza("motorPrecarga", "Motor de la precarga", "atMotorPrecarga", S, ("Motor eléctrico pequeño con bomba.", "Mueve el ajustador al elegir en la pantalla: solo, con equipaje o con pasajero.", "Va en el lado izquierdo del subchasis."), ["subchasis", "precarga"], ("chasis", "trasera", "electrico"), pos=(-33, 68.4, -8.6), sujeta="2 tornillos")

# ---------- Transmision final ----------
S = "Transmisión final"
pieza("pinon", "Piñón de salida (16 dientes)", "atPinonSalida", S, ("Rueda dentada pequeña de acero.", "Pasa la fuerza de la caja a la cadena.", "Va en la punta izquierda del eje secundario."), ["motorArmado", "ejeSec", "collarSal"], CT, marco="atMotor", pos=(-20.2, -1.2, 0), sujeta="1 perno especial de 10 mm")
pieza("araPinon", "Arandela del piñón (10.2 mm)", "arandela", S, (ARANDELA, "Reparte la presión del perno.", "Va por fuera del piñón."), ["pinon"], CT, (1.7, 0.52, 0.3), "atMotor", (-20.2, -1.2, -11.4))
pieza("guiaPinon", "Guía de la cadena en el piñón", "hPlaquita", S, ("Placa de plástico.", "Evita que la cadena se enrede si se sale.", "Va detrás de la tapa del piñón."), ["motorArmado"], CT, (7, 2), "atMotor", (-20.2, -7.6, -10.6))
pieza("tapaPinon", "Cubierta del piñón", "atTapaPinon", S, ("Tapa de plástico negro.", "Protege la bota de la cadena.", "Va en el lado izquierdo, detrás de la tapa del generador."), ["motorArmado", "pinon", "cadena"], CT, marco="atMotor", sujeta="2 pernos", tapa=["pinon", "araPinon", "guiaPinon"])

# ---------- Estribos y pedal ----------
S = "Estribos y pedal"
PIE, PIE2 = (-24, 33.6), (-47, 47)
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"soportePie{i}", f"Soporte {l} del estribo", "atSoportePie", S, ("Placa de aluminio fundido.", "Sostiene el estribo y, a la derecha, el pedal del freno.", f"Se atornilla al chasis del lado {l}."), ["cuadro", "ejePiv"], C, (s,), sujeta="2 pernos allen")
    pieza(f"talonera{i}", f"Protector de talón {l}", "atTaloneraPie", S, ("Placa gris.", "Evita que la bota toque las piezas de atrás.", "Va por fuera del soporte."), [f"soportePie{i}"], C, (s,), sujeta="2 tornillos")
    pieza(f"estribo{i}", f"Estribo {l} del conductor", "atEstribo", S, ("Plataforma de aluminio con dientes.", "Apoya el pie. Los dientes agarran la bota mojada o con lodo.", "Se articula en su soporte."), [f"soportePie{i}"], C, (s, False))
    pieza(f"huleEst{i}", f"Hule del estribo {l}", "atHuleEstribo", S, (HULE, "Da comodidad y quita vibración. Se puede retirar para usar los dientes.", "Va encima del estribo."), [f"estribo{i}"], C, (s, False), sujeta="1 placa con tornillos")
    pieza(f"pinEst{i}", f"Pasador del estribo {l}", "hPasadorPie", S, ("Eje corto de acero.", "Es la bisagra del estribo.", "Atraviesa el soporte."), [f"estribo{i}"], C, (4.4,), pos=(*PIE, s * 18.8), giro=(90, 0, 0), tipo="pinEst", cantidad=2, sujeta="1 pin de seguridad")
    pieza(f"resorteEst{i}", f"Resorte del estribo {l}", "hResorteRetorno", S, ("Resorte de alambre.", "Regresa el estribo si algo lo dobla.", "Va en el pasador."), [f"pinEst{i}"], C, pos=(-24, 33.6, s * 18.4), giro=(90, 0, 0), tipo="resorteEst", cantidad=2)
    pieza(f"soporteAc{i}", f"Soporte {l} del estribo trasero", "atSoporteAcomp", S, ("Brazo de aluminio.", "Sostiene el estribo del pasajero.", "Se atornilla al subchasis."), ["subchasis"], CT, (s,), sujeta="2 pernos allen")
    pieza(f"estriboAc{i}", f"Estribo {l} del pasajero", "atEstribo", S, ("Barra plegable de aluminio.", "Apoya el pie del pasajero.", "Se dobla cuando no se usa."), [f"soporteAc{i}"], CT, (s, True))
    pieza(f"huleAc{i}", f"Hule del estribo trasero {l}", "atHuleEstribo", S, (HULE, "Da agarre y quita vibración.", "Va encima del estribo."), [f"estriboAc{i}"], CT, (s, True))
    pieza(f"pinAc{i}", f"Pasador del estribo trasero {l}", "hPasadorPie", S, ("Eje corto de acero.", "Es la bisagra del estribo.", "Atraviesa su soporte."), [f"estriboAc{i}"], CT, (4.2,), pos=(*PIE2, s * 15.6), giro=(90, 0, 0), tipo="pinAc", cantidad=2)
    pieza(f"clicAc{i}", f"Placa de posición {l}", "hPlacaClic", S, ("Lámina de acero con una muesca.", "Junto con la bola mantiene el estribo abierto o cerrado.", "Va dentro del soporte."), [f"soporteAc{i}"], CT, pos=(-47, 45.4, s * 15.8), tipo="clicAc", cantidad=2)
    pieza(f"bolaAc{i}", f"Bola del estribo trasero {l}", "hBola", S, ("Bola de acero.", "Entra en la muesca y se siente un clic.", "Va sobre la placa."), [f"clicAc{i}"], CT, (0.3,), pos=(-47, 45.9, s * 15.8), tipo="bolaAc", cantidad=2)
    pieza(f"resorteAc{i}", f"Resorte de la bola {l}", "hResorte", S, ("Resorte pequeño.", "Aprieta la bola contra la muesca.", "Va dentro del soporte."), [f"bolaAc{i}"], CT, (0.26, 0.8, 4, 0.05), pos=(-47, 46.6, s * 15.8), giro=(90, 0, 0), tipo="resorteAc", cantidad=2)
serie(2, "polvoPedal", "Guardapolvo del pedal", "reten", S, (RETEN, "Guarda la grasa del pedal.", "Va a cada lado del eje del pedal."), ["pedalFreno"], C, args=lambda i: (1.3, 0.76, 0.3), pos=lambda i: (-22, 30, (20.4, 17.6)[i]))
pieza("pedalFreno", "Pedal del freno trasero", "atPedalFreno", S, ("Palanca de aluminio.", "Al pisarla frena la rueda de atrás.", "Va del lado derecho, delante del estribo."), ["soportePie1"], CT, ("pedal",))
pieza("pernoPedal", "Eje del pedal", "hEje", S, ("Perno liso.", "Es donde gira el pedal.", "Entra en el soporte derecho."), ["pedalFreno"], CT, (4.4, 0.7, 1.1), pos=(-22, 30, 19), giro=(0, 0, 0))
pieza("brazoFreno", "Brazo intermedio del freno", "atPedalFreno", S, ("Placa de acero.", "Pasa el movimiento del pedal a la varilla.", "Va en el eje del pedal."), ["pedalFreno"], CT, ("brazo",))
pieza("varillaFreno", "Varilla del freno", "atPedalFreno", S, ("Varilla de acero.", "Empuja la bomba del freno trasero.", "Une el brazo con la bomba."), ["brazoFreno"], CT, ("varilla",))
pieza("resortePedal", "Resorte del pedal", "resorteTension", S, ("Resorte de acero.", "Regresa el pedal a su lugar.", "Va entre el brazo y el soporte."), ["brazoFreno"], CT, (4, 0.45), pos=(-24.4, 37.6, 21), giro=(0, 0, 30))
pieza("resorteStop", "Resorte del interruptor de freno", "resorteTension", S, ("Resorte delgado.", "Jala el interruptor de la luz de freno.", "Va del pedal al interruptor."), ["pedalFreno", "swicheStopT"], CT, (4, 0.25), pos=(-19.6, 34.6, 20.8))
pieza("taponCambio", "Tapón del eje de cambios", "atPedalCambio", S, ("Tapón de hule.", "Cierra el lugar del pedal de cambios. En la versión DCT ese pedal es un accesorio.", "Va en el lado izquierdo del motor."), ["motorArmado"], C, pos=(-9.6, 32.6, -15.6), giro=(0, 180, 0))
S = "Pata lateral"
pieza("pata", "Pata lateral", "atPataLateral", S, ("Brazo de acero con base plana.", "Sostiene la moto estacionada, inclinada a la izquierda.", "Se articula debajo del chasis."), ["cuadro"], C)
pieza("collarPata", "Buje de la pata", "hAnillo", S, (BUJE, "Es donde gira la pata.", "Va en el perno."), ["pata"], C, ("aceroPulido", 0.75, 0.52, 1.6), pos=(-2.4, 23.4, -16.8))
pieza("pernoPata", "Perno de la pata", "hEje", S, ("Perno de acero.", "Es la bisagra de la pata.", "Atraviesa el chasis y la pata."), ["pata"], C, (4, 0.5, 0.9), pos=(-2.4, 23.4, -15.6), sujeta="1 tuerca de seguridad")
pieza("resortePata", "Resorte de la pata", "resorteTension", S, ("Resorte fuerte.", "Mantiene la pata arriba o abajo.", "Va entre el chasis y la pata."), ["pata"], C, (8, 0.7), pos=(-7.6, 23, -17.6), giro=(0, 0, -80))
pieza("swichePata", "Interruptor de la pata", "atSwichePata", S, ("Interruptor giratorio.", "Apaga el motor si se mete velocidad con la pata abajo.", "Va en el eje de la pata."), ["pernoPata"], CE, pos=(-2.4, 23.4, -17.6), giro=(0, 180, 0))

# ---------- Enfriamiento ----------
S = "Enfriamiento"
RG = 16


def rad_(s, x, y, z):
    a, b = girar(x, y, RG)
    return (round(24 + a, 2), round(78 + b, 2), round(s * 13.6 + z, 2))


for i, (s, l, _) in enumerate(LADOS, 1):
    n = i * 2 - 2
    serie_pos = [rad_(s, -0.4, y, s * 6.2) for y in (8, -8)]
    for k in (0, 1):
        pieza(f"huleRad{n + k + 1}", f"Hule del radiador {n + k + 1}", "hTope2", S, (HULE, "Aísla el radiador de la vibración.", "Va en cada punto de fijación."), ["cuadro"], C, (1.8, 1.8, 0.9), pos=serie_pos[k], tipo="huleRad", cantidad=4)
        pieza(f"collarRad{n + k + 1}", f"Buje del radiador {n + k + 1}", "hAnillo", S, (BUJE, "Impide aplastar el hule.", "Va dentro del hule."), [f"huleRad{n + k + 1}"], C, ("zinc", 0.5, 0.32, 1.1), pos=(*serie_pos[k][:2], serie_pos[k][2] - 0.55), tipo="collarRad", cantidad=4)
    pieza(f"radiador{i}", f"Radiador {l}", "atRadiador", S, ("Panal de aluminio con tubos y aletas.", "Enfría el agua del motor con el aire de la marcha. Son dos, uno a cada lado, para que la moto sea angosta al centro.", f"Va del lado {l}, detrás del carenado."), ["cuadro", f"huleRad{n + 1}", f"huleRad{n + 2}"], C, (s,), sujeta="2 pernos con buje")
    pieza(f"aroVent{i}", f"Marco del ventilador {l}", "atVentilador", S, ("Marco de plástico.", "Dirige el aire y sostiene el ventilador.", "Va detrás del radiador."), [f"radiador{i}"], CE, (s, "aro"), sujeta="3 tornillos")
    pieza(f"motorVent{i}", f"Motor del ventilador {l}", "atVentilador", S, ("Motor eléctrico.", "Mueve las aspas cuando la moto va despacio.", "Va en el centro del marco."), [f"aroVent{i}"], CE, (s, "motor"), sujeta="3 tornillos")
    pieza(f"aspas{i}", f"Aspas del ventilador {l}", "atVentilador", S, ("Rueda de plástico con siete aspas.", "Hace pasar el aire por el radiador.", "Va en el eje del motor."), [f"motorVent{i}"], CE, (s, "aspas"), sujeta="1 tuerca")
    pieza(f"rejaRad{i}", f"Rejilla del radiador {l}", "atRejaRadiador", S, ("Malla metálica.", "Protege el panal de las piedras.", "Va delante del radiador."), [f"radiador{i}"], C, (s,), sujeta="2 tornillos")
    pieza(f"desviador{i}", f"Desviador de aire {l}", "atDesviador", S, ("Panel de plástico.", "Lleva el aire caliente lejos de las piernas.", "Va por fuera del radiador."), [f"radiador{i}"], C, (s,), sujeta="2 tornillos")
pieza("tapaRad", "Tapa del radiador", "atTapaRadiador", S, ("Tapa metálica con válvula.", "Mantiene el agua a presión para que no hierva.", "Va arriba del radiador derecho."), ["radiador1"], C)
pieza("avisoRad", "Etiqueta de precaución", "hPelicula", S, ("Lámina adhesiva.", "Advierte que no se abra con el motor caliente.", "Va junto a la tapa."), ["radiador1"], C, (3, 1.2), pos=rad_(1, -1.6, 13.6, 0), giro=(0, 0, RG))
termo = en_cilindro(13.4, 28.2, -10)
bomba = en_motor(12.6, -8.4, 22.6)
MANG = {
    "mangSup": ("Manguera superior del radiador", [termo, (30, 72, -9.6), (29, 82, -7), (24.6, 90.6, -4), rad_(1, -3.6, 14, -3)], "Lleva el agua caliente del motor al radiador derecho.", ["radiador1", "tapaTermo", "motorArmado"]),
    "mangA": ("Manguera de unión A", [rad_(1, -3.4, -14, -3), (24, 63, 6), (24, 64, -6), rad_(-1, -3.4, 14, 3)], "Lleva el agua de un radiador al otro.", ["radiador1", "radiador2"]),
    "mangInf": ("Manguera inferior del radiador", [rad_(-1, -3.4, -14, 3), (25, 58, -4), (29.6, 50, 2), (30, 43, 6)], "Baja el agua fría hacia la bomba.", ["radiador2"]),
    "mangB": ("Manguera de la bomba de agua", [(30, 43, 6.4), (29.6, 41, 11), (27, 38.4, 17), bomba], "Entrega el agua fría a la bomba.", ["mangInf", "bombaAgua", "motorArmado"]),
}
MANG["mangA"] = ("Manguera de unión A", [rad_(1, -3.4, -14, -3), (25.4, 60, 5), (26.8, 62, -1), (26, 78, -3), rad_(-1, -3.4, 14, 3)], *MANG["mangA"][2:])
for clave, (nombre, ruta, uso, ap) in MANG.items():
    cable(clave, nombre, "mangueraGruesa", S, ruta, ("Manguera gruesa de hule.", uso, "Va al frente del motor."), ap, C, rollo=(12, 3, 6))
pieza("tuboAguaInf", "Tubo de agua", "hAnillo", S, ("Tubo corto de acero.", "Une dos mangueras.", "Va al frente del motor, abajo."), ["mangInf"], C, ("zinc", 1.05, 0.85, 3), pos=(30, 43, 4.6))
pieza("oringAgua", "O-ring del tubo de agua (17.4×2.6)", "anilloO", S, (ORING, "Sella el tubo.", "Va en la punta del tubo."), ["tuboAguaInf"], C, (1.02, 0.12), pos=(30, 43, 4.7), giro=(90, 0, 0))
PTS = [termo, rad_(1, -4, 14, -3), rad_(1, -3.4, -14, -3), rad_(-1, -3.4, 14, 3), rad_(-1, -3.4, -14, 3), (30, 43, 5), (30, 43, 7.2), bomba]
serie(8, "abrazaAgua", "Abrazadera de manguera", "hAbrazadera", S, ("Aro de acero con tornillo.", "Aprieta la manguera para que no gotee.", "Va en cada punta de las mangueras."), list(MANG), C, args=lambda i: (1.55,), pos=lambda i: PTS[i], giro=lambda i: (0, 90, 0) if i < 5 else (0, 0, 0))
pieza("deposito", "Depósito de refrigerante", "atDeposito", S, ("Vaso de plástico blanco.", "Recibe el agua que se expande y la devuelve al enfriarse.", "Va del lado izquierdo, junto a la culata."), ["cuadro", "soporteDep"], C, ("vaso",), pos=(1.4, 66, -20), sujeta="2 pernos")
pieza("soporteDep", "Soporte del depósito", "atDeposito", S, ("Placa de acero.", "Sostiene el depósito.", "Se atornilla al chasis."), ["cuadro"], C, ("soporte",), pos=(1.4, 66, -17.4), giro=(0, 180, 0), sujeta="2 pernos")
pieza("empDep", "Empaque de la tapa del depósito", "hEmpaque", S, (HULE, "Sella la tapa.", "Va en la boca del depósito."), ["deposito"], C, (1.3, 1, 0.2), pos=(0.4, 71.3, -20), giro=(90, 0, 0))
pieza("tapaDep", "Tapa del depósito", "atDeposito", S, ("Tapa negra.", "Por ahí se agrega refrigerante.", "Va arriba del depósito."), ["empDep"], C, ("tapa",), pos=(0.4, 71.8, -20))
cable("tuboRes", "Tubo del radiador al depósito", "manguera", S, [rad_(1, 0, 16.8, 3.6), (16, 95, 9), (12, 90, -10), (6, 76, -15.6), (3.4, 60.6, -20)], ("Tubo delgado de hule.", "Lleva el sobrante de agua al depósito.", "Va del cuello del radiador al depósito."), ["radiador1", "deposito"], C)
cable("tuboDesb", "Tubo de desahogo del depósito", "manguera", S, [(1.8, 71.8, -20), (3, 74, -19.4), (6, 66, -18.6), (8, 46, -16.8)], ("Tubo delgado de hule.", "Saca el exceso hacia el suelo.", "Baja del depósito."), ["tapaDep"], C)
serie(2, "clipRes", "Seguro del tubo del depósito", "hAroMuelle", S, ("Aro elástico de alambre.", "Sujeta el tubo.", "Va en cada punta del tubo."), ["tuboRes"], C, args=lambda i: (0.52, 0.4, 0.2), pos=lambda i: (rad_(1, 0, 16.8, 3.8), (3.4, 61, -20))[i], giro=lambda i: (90, 0, 0))

# ---------- Admision ----------
S = "Caja de aire"
pieza("cajaAire", "Caja del filtro de aire", "atCajaAire", S, ("Caja de plástico con dos alas.", "Guarda aire quieto y limpio para el motor.", "Va debajo del tanque, sobre los cuerpos de aceleración."), ["cuadro", "conector1", "conector2"], C, ("caja",), sujeta="3 pernos con buje y hule")
serie(2, "conector", "Conector de admisión", "atConector", S, (HULE, "Une la caja de aire con el cuerpo de aceleración.", "Va uno por cilindro."), ["cuadro", "cuerpos"], C, pos=lambda i: (-2.6, 74, (-5.3, 5.3)[i]), giro=lambda i: (0, 0, 14))
serie(2, "bandaCon", "Abrazadera del conector", "hAbrazadera", S, ("Aro de acero con tornillo.", "Aprieta el conector.", "Va abajo del conector."), ["conector1", "conector2"], C, args=lambda i: (3.1,), pos=lambda i: (-2.7, 74.4, (-5.3, 5.3)[i]), giro=lambda i: (90, 0, 14))
serie(3, "collarCaja", "Buje de la caja de aire", "hAnillo", S, (BUJE, "Impide aplastar el plástico.", "Va en los puntos de fijación."), ["cajaAire"], C, args=lambda i: ("zinc", 0.6, 0.35, 1.2, "y"), pos=lambda i: ((-11.4, 82.4, 0), (9.4, 89.6, 4), (9.4, 89.6, -4))[i])
serie(2, "huleCaja", "Hule de la caja de aire", "hTope2", S, (HULE, "Quita la vibración.", "Va en el soporte de la caja."), ["cajaAire"], C, args=lambda i: (1.8, 0.9, 1.8), pos=lambda i: ((9.4, 88.8, 4), (9.4, 88.8, -4))[i])
for i, (s, l, _) in enumerate(LADOS, 1):
    pieza(f"filtroAire{i}", f"Filtro de aire {l}", "atCajaAire", S, ("Papel plegado con marco.", "Detiene el polvo. Hay uno por lado y se cambian sin quitar el tanque.", f"Va en el ala {'derecha' if s > 0 else 'izquierda'} de la caja."), ["cajaAire"], C, ("elemento", s), tipo=f"filtroAire{i}", cantidad=2)
    pieza(f"selloFiltro{i}", f"Sello del filtro {l}", "atCajaAire", S, ("Cordón de espuma.", "No deja pasar aire sucio por la orilla.", "Rodea la tapa."), [f"filtroAire{i}"], C, ("sello", s), tipo=f"selloFiltro{i}", cantidad=2)
    pieza(f"tapaFiltro{i}", f"Tapa del filtro {l}", "atCajaAire", S, ("Tapa de plástico.", "Cierra la caja y sujeta el filtro.", "Va por fuera, detrás del panel lateral."), [f"selloFiltro{i}"], C, ("tapa", s), sujeta="4 tornillos")
    pieza(f"tomaCaja{i}", f"Ducto de aire {l}", "atCajaAire", S, ("Tubo de plástico.", "Trae aire fresco desde el frente de la moto.", "Va del carenado a la caja de aire."), ["cajaAire"], C, ("toma", s))
serie(3, "taponCaja", "Tapón de drenaje de la caja", "hTaponGoma", S, (HULE, "Se quita para sacar agua o aceite.", "Va en el fondo de la caja."), ["cajaAire"], C, pos=lambda i: ((-10, 79.2, -4), (-4, 79.2, 0), (4, 82.2, 0))[i], giro=lambda i: (90, 0, 0))
pieza("sensorAire", "Sensor de temperatura del aire", "hSensorTemp", S, ("Sensor pequeño.", "Mide la temperatura del aire que entra.", "Va en la caja de aire."), ["cajaAire"], CE, pos=(-11.6, 84, -3), giro=(0, 0, 90))
cable("respiroMotor", "Manguera de respiración del motor", "manguera", S, [(-10, 80, 4), (-10.4, 76, 4), (-9, 70, 5), en_cilindro(-9, 33.6, 7)], ("Manguera de hule.", "Lleva los vapores de aceite a la caja de aire para quemarlos.", "Va de la tapa de culata a la caja de aire."), ["cajaAire", "tapaCulata", "motorArmado"], C)
S = "Aire secundario"
pieza("huleAI", "Hule del solenoide de aire", "hTope2", S, (HULE, "Quita la vibración.", "Va en el soporte del solenoide."), ["cuadro"], C, (2.4, 0.8, 2.4), pos=(20, 82, 0))
pieza("soporteAI", "Soporte del solenoide de aire", "hPlaquita", S, ("Placa de acero.", "Sostiene el solenoide.", "Va al frente de la culata."), ["huleAI"], C, (5, 2), pos=(20, 80.6, 1.6))
pieza("solenoideAI", "Solenoide de aire secundario", "hSolenoide", S, ("Válvula eléctrica.", "Decide cuándo entra aire limpio al escape.", "Va sobre la tapa de culata, al frente."), ["soporteAI"], CE, pos=(20, 80.4, -1))
lam = en_cilindro(2.4, 39.4, 0)
cable("tuboAI1", "Tubo de aire secundario 1", "manguera", S, [(9.6, 84.6, 1), (13, 84.4, 1), (17, 82.6, 0)], ("Tubo de hule.", "Trae aire limpio de la caja.", "Va de la caja de aire al solenoide."), ["solenoideAI", "cajaAire"], C)
cable("tuboAI2", "Tubo de aire secundario 2", "manguera", S, [(20, 79, -1.6), (20.6, 82.6, -3.6), (20.4, 83.2, -1.4), lam], ("Tubo de hule.", "Lleva el aire a las válvulas de láminas.", "Va del solenoide a la tapa de culata."), ["solenoideAI", "tapaLamina", "motorArmado"], C)
serie(4, "clipAI", "Seguro del tubo de aire", "hAroMuelle", S, ("Aro elástico.", "Sujeta el tubo.", "Va en cada punta de los tubos."), ["tuboAI1", "tuboAI2"], C, args=lambda i: (0.56, 0.42, 0.3), pos=lambda i: ((10.4, 84.6, 1), (16.2, 83, 0.2), (20, 79.4, -1.8), (lam[0], lam[1] + 0.4, 0))[i], giro=lambda i: ((0, 90, 0), (0, 90, 0), (90, 0, 0), (90, 0, 0))[i])
pieza("tapaAI", "Tapón del soporte de aire", "hTaponPerno", S, (HULE, "Cubre el perno.", "Va en el soporte."), ["soporteAI"], C, pos=(22, 81.8, 1.6))

# ---------- Escape ----------
S = "Escape"
serie(2, "juntaEsc", "Empaque del escape", "hAnillo", S, ("Aro de cobre y fibra.", "Sella los gases calientes.", "Va en cada salida de la culata."), ["cuadro", "culata"], C, args=lambda i: ("cobre", 2.15, 1.75, 0.35, "x"), marco="atCil", pos=lambda i: (11, 24, (-5.3, 5.3)[i]))
pieza("codos", "Tubos de escape con catalizador", "atCodos", S, ("Dos tubos de acero inoxidable que se unen en uno, con un catalizador adentro.", "Sacan los gases del motor y los limpian.", "Salen por delante, bajan y pasan debajo del motor."), ["juntaEsc1", "juntaEsc2", "motorArmado", "cuadro"], C, sujeta="4 tuercas")
serie(2, "sensorOx", "Sensor de mezcla", "hSensorOxigeno", S, ("Sensor que mide el oxígeno de los gases.", "Con él la computadora ajusta la gasolina.", "Se enrosca en cada tubo de escape."), ["codos"], CE, pos=lambda i: (31.5, 45, (8.4, -8.4)[i]), giro=lambda i: ((90, 0, 0), (-90, 0, 0))[i])
pieza("tuboMedio", "Tubo intermedio del escape", "atTuboMedio", S, ("Tubo de acero, azulado por el calor.", "Lleva los gases al mofle.", "Va del lado derecho, detrás del motor."), ["codos"], CT)
pieza("mofle", "Mofle", "atMofle", S, ("Cámara ovalada de acero inoxidable.", "Baja el ruido del motor.", "Va levantado, del lado derecho, para no tocar el agua ni las piedras."), ["tuboMedio", "subchasis"], CT, sujeta="2 pernos con hule")
pieza("juntaMof", "Empaque del mofle", "hAnillo", S, ("Aro de grafito.", "Sella la unión del mofle.", "Va entre el tubo y el mofle."), ["tuboMedio"], CT, ("grafito", 2.65, 2.35, 2.2, "x"), pos=(-39.8, 34.2, 19.6), giro=(0, 0, -25))
pieza("bandaMof", "Abrazadera del mofle", "atBandaMofle", S, ("Aro de acero con perno.", "Aprieta el mofle al tubo.", "Va en la entrada del mofle."), ["mofle", "juntaMof"], CT, sujeta="1 perno")
for k in (0, 1):
    pieza(f"chispas{k + 1}", f"Apagachispas {'AB'[k]}", "atChispas", S, ("Malla fina de acero.", "Detiene las chispas, para no encender hierba seca.", "Va dentro de la salida del mofle."), ["mofle"], CT, (k,), pos=(-89.6, 58.1, 21.4), giro=(0, 0, 65))
pieza("tapaMof", "Tapa del mofle", "atTapaMofle", S, ("Tapa negra con salida cromada.", "Cierra el mofle por detrás.", "Va en la punta del mofle."), ["mofle", "chispas1", "chispas2"], CT, sujeta="3 pernos allen", tapa=["chispas1", "chispas2"])
serie(5, "huleMof", "Hule del protector del mofle", "hTope2", S, ("Taco de hule para calor.", "Separa el protector del metal caliente.", "Va debajo del protector."), ["mofle"], CT, args=lambda i: (1, 1, 0.8), pos=lambda i: ((-46, 40, 25), (-52, 42.6, 25.8), (-58, 46, 26.2), (-49, 36.6, 24.6), (-40, 37.4, 23.4))[i])
for clave, nombre, que, info, a, dz in (("cubMof", "Protector del mofle", "mofle", ("Cubierta negra.", "Evita quemaduras en la pierna.", "Va por fuera del mofle."), "mofle", 0), ("cubMedio", "Protector del tubo intermedio", "medio", ("Cubierta negra.", "Aísla el calor del tubo.", "Va detrás del estribo derecho."), "tuboMedio", 0),
                                      ("cubCat", "Protector del catalizador", "catalizador", ("Lámina de aluminio.", "Aísla el calor del catalizador.", "Va debajo del motor, a la derecha."), "codos", 0)):
    pieza(clave, nombre, "atCubreMofle", S, info, [a], CT if clave != "cubCat" else C, (que,), sujeta="2 pernos con hule")
serie(4, "huleCub", "Hule de los protectores", "hTope2", S, ("Taco de hule para calor.", "Quita el ruido de los protectores.", "Va en los puntos de fijación."), ["tuboMedio", "codos"], C, args=lambda i: (0.9, 0.9, 0.6), pos=lambda i: ((-24, 31, 19), (-33, 34.6, 20.8), (-2, 22.8, 16), (8, 23.2, 14.8))[i])
serie(2, "collarMof", "Buje del mofle", "hAnillo", S, (BUJE, "Da apoyo al perno.", "Va en el soporte del mofle."), ["mofle"], CT, args=lambda i: ("zinc", 0.8, 0.5, 1.4), pos=lambda i: ((-55.4, 60, 13.4), (-70, 58, 13.6))[i])
pieza("motorValv", "Motor de la válvula de escape", "atValvulaEscape", S, ("Motor eléctrico con reductor.", "Abre y cierra una válvula en el escape: suena distinto y respira mejor a altas vueltas.", "Va debajo del asiento."), ["subchasis"], CE, ("motor",), pos=(-40, 69, 4), sujeta="2 pernos")
pieza("poleaValv", "Polea de la válvula de escape", "atValvulaEscape", S, ("Rueda de acero con dos ranuras.", "Jala los cables de la válvula.", "Va en el eje del motor."), ["motorValv"], CE, ("polea",), pos=(-40, 69, 6.8), sujeta="1 perno")
serie(2, "huleValv", "Hule del motor de la válvula", "hTope2", S, (HULE, "Quita la vibración.", "Va debajo del motor."), ["subchasis"], CE, args=lambda i: (1.6, 0.8, 1.6), pos=lambda i: ((-42, -38)[i], 65.4, 4))
pieza("tapaValv", "Tapa de la polea", "atValvulaEscape", S, ("Tapa de plástico.", "Protege la polea del lodo.", "Va sobre la polea."), ["poleaValv", "cableValv1"], CE, ("tapa",), pos=(-40, 69, 8.2), sujeta="2 tornillos")
cable("cableValv1", "Cable A de la válvula de escape", "control", S, [(-40, 70.6, 7.2), (-34, 68, 9), (-30, 54, 12), (-28, 34, 16.6), (-25, 29.4, 18)], ("Cable de acero con funda.", "Abre la válvula.", "Va del motor de la válvula al escape."), ["poleaValv", "tuboMedio"], C)
cable("cableValv2", "Cable B de la válvula de escape", "control", S, [(-40, 67.4, 7.2), (-35, 64, 9.6), (-31.4, 50, 12.4), (-29.6, 34, 16.8), (-27, 30, 18.6)], ("Cable de acero con funda.", "Cierra la válvula.", "Va del motor de la válvula al escape."), ["poleaValv", "tuboMedio"], C)
pieza("guiaValv", "Guía de los cables de escape", "hGuiaAlambre", S, ("Alambre doblado.", "Mantiene los cables lejos del calor.", "Va en el subchasis."), ["cableValv1"], C, (1,), pos=(-31, 57, 11.4))
pieza("resorteValv", "Resorte de la válvula de escape", "hResorteRetorno", S, ("Resorte de alambre.", "Ayuda a cerrar la válvula.", "Va en el eje de la válvula."), ["tuboMedio"], C, pos=(-25.4, 29, 19), giro=(0, 0, 30))
pieza("candadoValv", "Arandela de seguro de la válvula", "hArandelaEstriada", S, (ARANDELA, "Impide que la tuerca se afloje.", "Va en el eje de la válvula."), ["resorteValv"], C, (0.9, 0.4), pos=(-25.4, 29, 20.4))

# ---------- Protecciones ----------
S = "Protecciones"
pieza("protector", "Protector de cárter de aluminio", "atProtectorCarter", S, ("Plancha gruesa de aluminio.", "Defiende el motor y el escape de piedras y troncos.", "Va debajo y al frente del motor."), ["cuadro", "soporteProt", "codos"], C, sujeta="6 pernos con hule")
HP = [(-2.4, 25, 16), (-2.4, 25, -16), (25.4, 44, 22), (25.4, 44, -22), (27, 30, 5), (27, 30, -5)]
serie(6, "huleProt", "Hule del protector", "hTope2", S, (HULE, "Apaga el golpe de las piedras.", "Va en cada perno del protector."), ["cuadro"], C, args=lambda i: (1.6, 1.6, 0.8), pos=lambda i: HP[i])
serie(3, "collarProt", "Buje del protector", "hAnillo", S, (BUJE, "Impide aplastar el hule.", "Va en los pernos."), ["huleProt1"], C, args=lambda i: ("zinc", 0.6, 0.4, 0.9), pos=lambda i: (*HP[i][:2], round(HP[i][2] - 0.45, 2)))
serie(3, "arandelaProt", "Arandela del protector", "arandela", S, (ARANDELA, "Reparte la presión del perno.", "Va por fuera del protector."), ["protector"], C, args=lambda i: (1.1, 0.5, 0.2), pos=lambda i: ((-2.4, 25, 16.8), (-2.4, 25, -17), (25.4, 44, 23.2))[i])
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"barraMotor{i}", f"Barra protectora {lf}", "atBarraMotor", S, ("Tubo de acero inoxidable.", "Protege el motor y el carenado si la moto se cae.", f"Va del lado {l}."), ["cuadro", "protector"], C, (s,), sujeta="3 pernos")
