"""Cuadro, suspension trasera, apoyos, tanque, asiento, tapas, filtro de aire y escape."""
from math import atan2, degrees

from ._moto import cable, pieza, serie

C, CT, CE = "chasis", ("chasis", "trasera"), ("chasis", "electrico")
DER_IZQ = ((1, "derecho", "derecha"), (-1, "izquierdo", "izquierda"))
PIV = (-24.5, 35.5)
GOMA = "Pieza de hule."
COLLAR = "Tubo corto de acero."
RETEN = "Aro de hule con un labio que abraza el eje."

# ---------- Cuadro ----------
S = "Cuadro"
pieza("cuadro", "Cuadro (chasis de cuna)", "hCuadro", S,
      ("Esqueleto de tubos de acero soldados. Dos tubos rodean el motor por debajo, como una cuna.",
       "Sostiene todas las piezas y mantiene alineadas las dos ruedas.",
       "Es la base del armado: todo lo demás se fija a él."), grupos=C)
pieza("soporteDel", "Placas delanteras del motor", "hSoporteDelantero", S,
      ("Par de placas de acero.", "Unen el frente del motor con el tubo delantero.", "Van delante del cárter, una a cada lado."),
      ["cuadro"], C, sujeta="pernos con brida")
for s, nombre in ((1, "derecha"), (-1, "izquierda")):
    pieza(f"soporteCulata{'D' if s > 0 else 'I'}", f"Placa superior {nombre} del motor", "hSoporteCulata", S,
          ("Placa de acero.", "Sujeta la parte alta del motor para que no vibre.", "Une la espina del cuadro con la culata."),
          ["cuadro"], C, (s,), sujeta="pernos con brida")
pieza("collarMotor", "Collarín del motor", "hAnillo", S, (COLLAR, "Mantiene la distancia entre las placas del motor.", "Va entre las placas de arriba."),
      ["soporteCulataD", "soporteCulataI"], C, ("zinc", 0.85, 0.5, 4.4), pos=(-1.4, 72, -2.2))
for i, (x, y, l, donde) in enumerate(((20.4, 37.3, 9.4, "delantero"), (-16.8, 37.1, 19.4, "trasero de arriba"), (-15.2, 27.9, 19.4, "trasero de abajo")), 1):
    pieza(f"pernoMotor{i}", f"Perno largo {donde} del motor", "hPernoMotor", S,
          ("Perno largo de acero con tuerca.", "Fija el motor al cuadro.", f"Atraviesa el cárter, en el punto {donde}."),
          ["cuadro", "motorArmado"] + (["soporteDel"] if i == 1 else []), C, (l,), pos=(x, y, 0), sujeta="1 tuerca con brida")
for i, z in enumerate((13.75, -13.75), 1):
    pieza(f"taponPivote{i}", f"Tapón del pivote {i}", "hTaponCuadro", S, (GOMA, "Tapa el hueco del cuadro para que no entre lodo.", "Va sobre el eje del basculante."),
          ["pivote"], C, (1.7,), pos=(*PIV, z * 1.075), giro=(0, 0 if z > 0 else 180, 0), tipo="taponPivote", cantidad=2)
for clave, nombre, dib, args, pos, giro, uso in (
        ("guiaEmbrague", "Guía del cable del embrague", "hGuiaAlambre", (1,), (31, 60, 3), (0, 0, 0), "Mantiene el cable en su lugar para que no roce."),
        ("soporteBobina", "Soporte de la bobina", "hPlaquita", (6, 2.4), (30, 72.4, -3.4), (0, 180, 0), "Sostiene la bobina de encendido."),
        ("guiaArnes", "Guía del arnés", "hGuiaAlambre", (1.3,), (22, 75, 3.6), (0, 0, 0), "Ordena el mazo de cables bajo el tanque."),
        ("soporteBocina", "Soporte de la bocina", "hPlaquita", (4, 2), (37.6, 62, -3.2), (0, 180, 60), "Sostiene la bocina."),
        ("soporteInclina", "Soporte del sensor de caída", "hPlaquita", (6, 2.4), (-64, 73.6, 0), (-90, 0, 0), "Sostiene el sensor de inclinación.")):
    pieza(clave, nombre, dib, S, ("Pieza pequeña de acero.", uso, "Se atornilla al cuadro."), ["cuadro"], C, args, pos=pos, giro=giro)

# ---------- Suspension trasera ----------
S = "Suspensión trasera"
pieza("basculante", "Basculante (brazo trasero)", "hBasculante", S,
      ("Horquilla de acero con dos brazos de tubo rectangular de 60 × 30 mm.", "Sostiene la rueda trasera y la deja subir y bajar 120 mm.",
       "Se articula en el cuadro, detrás del motor."), ["cuadro"], CT)
pieza("rodAgujas", "Rodamiento de agujas del basculante (22×29×30)", "hAnillo", S,
      ("Tubo con rodillos muy finos.", "Deja girar el basculante sin juego.", "Entra a presión en el lado izquierdo del basculante."),
      ["basculante"], CT, ("aceroPulido", 1.45, 1.1, 3), pos=(*PIV, -11.6))
pieza("rodBasc", "Rodamiento de bolas del basculante (6202)", "rodamiento", S,
      ("Rodamiento de bolas de 15×35×11 mm.", "Fija la posición lateral del basculante y lo deja girar.", "Entra en el lado derecho del basculante."),
      ["basculante"], CT, (1.48, 0.8, 1.1), pos=(*PIV, 9.8))
for clave, nombre, r, ri, z, medida in (("retenBasc1", "Retén interior izquierdo", 1.48, 1.1, -8.4, "22×29×4"),
                                        ("retenBasc2", "Retén exterior izquierdo", 1.49, 1.1, -12.4, "22×31×5"),
                                        ("retenBasc3", "Retén derecho", 1.49, 1.1, 11.4, "22×35×7")):
    pieza(clave, f"{nombre} del basculante", "reten", S, (f"{RETEN} Medida: {medida} mm.", "Guarda la grasa y no deja entrar agua.", "Va junto al rodamiento del pivote."),
          ["rodAgujas" if z < 0 else "rodBasc"], CT, (r, ri, 0.5), pos=(*PIV, z))
pieza("seguroBasc", "Seguro de 35 mm", "hSeguro", S, ("Aro elástico de acero.", "Impide que el rodamiento de bolas se salga.", "Va en una ranura del basculante."),
      ["rodBasc"], CT, (1.42,), pos=(*PIV, 11.05))
for i, (z, l, lado) in enumerate(((9.6, 3.4, "derecho"), (-13, 5, "izquierdo")), 1):
    pieza(f"collarPiv{i}", f"Collarín {lado} del pivote", "hAnillo", S, (COLLAR, "Es la superficie lisa donde gira el rodamiento.", f"Va dentro del basculante, lado {lado}."),
          ["rodBasc" if i == 1 else "rodAgujas"], CT, ("aceroPulido", 1.08 if i == 2 else 0.79, 0.76, l), pos=(*PIV, z))
pieza("pivote", "Eje del basculante", "hEje", S, ("Perno largo de acero.", "Es la bisagra donde gira el basculante.", "Atraviesa el cuadro y el basculante."),
      ["collarPiv1", "collarPiv2"], CT, (28.6, 0.74), pos=(*PIV, 0), giro=(0, 180, 0))
pieza("arandelaPiv", "Arandela del pivote", "arandela", S, ("Disco de acero.", "Reparte la presión de la tuerca.", "Va del lado derecho del pivote."),
      ["pivote"], CT, (1.6, 0.76, 0.2), pos=(*PIV, 13.75))
pieza("tuercaPiv", "Tuerca U del pivote", "hTuercaRueda", S, ("Tuerca de seguridad.", "Fija el eje y no se afloja con la vibración.", "Va en la punta derecha del eje."),
      ["arandelaPiv"], CT, (1.25, 0.74, 1), pos=(*PIV, 14), giro=(0, 180, 0))
pieza("deslizador", "Guía de la cadena", "hDeslizador", S, ("Funda de hule duro.", "Evita que la cadena roce el metal del basculante.", "Rodea el inicio del brazo izquierdo."),
      ["basculante"], CT, sujeta="tornillos")
A, B = (-66.5, 37), (-59.5, 69)
GIRO = round(-degrees(atan2(B[0] - A[0], B[1] - A[1])), 2)
serie(2, "amortiguador", "Amortiguador trasero", "hAmortiguador", S,
      ("Resorte cromado con un cilindro de aceite por dentro.", "Absorbe los golpes del camino. La carga del resorte se ajusta girando el anillo de abajo.",
       "Une el basculante con el cuadro, uno a cada lado."), ["basculante", "cuadro"], CT,
      pos=lambda i: (*A, (14.6, -14.6)[i]), giro=lambda i: (0, 0, GIRO), sujeta="arandelas y tuercas de copa")
pieza("ganchoAmort", "Perno con gancho", "hPerno", S, ("Perno con una argolla.", "Fija el amortiguador y sirve para amarrar carga.", "Va arriba del amortiguador izquierdo."),
      ["amortiguador2"], CT, (2.4, 0.4), pos=(*B, -17.1), giro=(0, 180, 0))
S = "Transmisión final"
pieza("cubrecadena", "Cubrecadena", "hCubrecadena", S, ("Tapa larga de plástico.", "Evita que la cadena atrape ropa o lance grasa.", "Va encima de la cadena, en el basculante."),
      ["basculante"], CT, sujeta="tornillos y 1 collarín")
pieza("placaCubre", "Placa del cubrecadena", "hPlacaCubre", S, ("Lámina con dos agujeros.", "Refuerza el punto donde se atornilla la tapa.", "Va entre el cubrecadena y el basculante."),
      ["cubrecadena"], CT, pos=(-38, 39.6, -10.4))
pieza("collarCubre", "Collarín del cubrecadena", "hAnillo", S, (COLLAR, "Impide que el tornillo aplaste el plástico.", "Va en el agujero del cubrecadena."),
      ["cubrecadena"], CT, ("zinc", 0.6, 0.35, 0.9), pos=(-70, 42, -11.4))

# ---------- Reposapies ----------
S = "Reposapiés"
for s, lado, lado_f in DER_IZQ:
    i = 1 if s > 0 else 2
    pieza(f"soportePie{i}", f"Soporte {lado} del reposapiés", "hSoportePie", S,
          ("Placa gruesa de acero negro.", "Sostiene el reposapiés del conductor." + (" También lleva el freno trasero." if s > 0 else ""),
           f"Se atornilla al cuadro del lado {lado}."), ["cuadro", "pivote"], C, (s,), sujeta="2 pernos con brida")
    pieza(f"barraPie{i}", f"Barra {lado_f} del reposapiés", "hBarraPie", S, ("Barra de acero plegable con un aviso de inclinación.", "Se dobla hacia arriba si toca el suelo en una curva.",
          "Se articula en su soporte."), [f"soportePie{i}"], C, (s,))
    pieza(f"pasadorPie{i}", f"Pasador del reposapiés {lado}", "hPasadorPie", S, ("Eje corto de acero.", "Es la bisagra del reposapiés.", "Atraviesa el soporte y la barra."),
          [f"barraPie{i}"], C, (4.8,), pos=(-18.6, 28.6, s * 16), tipo="pasadorPie", cantidad=2, sujeta="1 chaveta")
    pieza(f"resortePie{i}", f"Resorte {lado} del reposapiés", "hResorteRetorno", S, ("Resorte de alambre.", "Regresa el reposapiés a su lugar.", "Va en el pasador."),
          [f"pasadorPie{i}"], C, pos=(-18.6, 28.6, s * 14.9))
    pieza(f"hulePie{i}", f"Hule {lado} del reposapiés", "hHulePie", S, ("Funda de hule con estrías.", "Da agarre a la bota y quita vibración.", "Cubre la barra."),
          [f"barraPie{i}"], C, (s,), tipo="hulePie", cantidad=2, sujeta="1 placa con tornillos")
    pieza(f"placaPie{i}", f"Placa del hule {lado}", "hPlaca2", S, ("Lámina de acero.", "Aprieta el hule contra la barra.", "Va debajo del reposapiés."),
          [f"hulePie{i}"], C, (5, 1.8), pos=(-18.6, 27.25, s * 22), giro=(90, 90, 0), tipo="placaPie", cantidad=2)
    pieza(f"soporteAcomp{i}", f"Soporte {lado} del acompañante", "hSoporteAcomp", S,
          ("Pieza maciza de aluminio fundido con dos ventanas.", "Sostiene el reposapiés del acompañante" + (" y el silenciador." if s > 0 else "."),
           f"Se atornilla al cuadro del lado {lado}."), [f"soportePie{i}"], C, (s,), sujeta="2 pernos")
    pieza(f"barraAcomp{i}", f"Reposapiés {lado} del acompañante", "hBarraAcomp", S, ("Barra plegable de aluminio.", "Apoya el pie del acompañante. Se guarda cuando va solo el conductor.", "Se articula en su soporte."),
          [f"soporteAcomp{i}"], C, (s,))
    pieza(f"huleAcomp{i}", f"Hule {lado} del acompañante", "hHuleAcomp", S, ("Funda de hule.", "Da agarre a la bota.", "Cubre la barra del acompañante."), [f"barraAcomp{i}"], C, (s,), tipo="huleAcomp", cantidad=2)
    pieza(f"pasadorAcomp{i}", f"Pasador del acompañante {lado}", "hPasadorPie", S, ("Eje corto de acero.", "Es la bisagra del reposapiés.", "Atraviesa el soporte y la barra."),
          [f"barraAcomp{i}"], C, (4.6,), pos=(-48, 35, s * 17.2), tipo="pasadorAcomp", cantidad=2, sujeta="1 chaveta")
    pieza(f"placaClic{i}", f"Placa de retén {lado}", "hPlacaClic", S, ("Disco con muescas.", "Da el clic que mantiene el reposapiés abierto o cerrado.", "Va en la bisagra."),
          [f"soporteAcomp{i}"], C, pos=(-48, 36.25, s * 17.2), tipo="placaClic", cantidad=2)
    pieza(f"bolaClic{i}", f"Bola de acero {lado}", "hBola", S, ("Bola de 1/4 de pulgada (número 8).", "Entra en las muescas de la placa.", "Va entre la placa y la barra."),
          [f"placaClic{i}"], C, (0.32,), pos=(-47.2, 36.2, s * 18), tipo="bolaClic", cantidad=2)

# ---------- Pedales ----------
S = "Pedales"
pieza("pedalCambio", "Pedal de cambios", "hPedalCambio", S, ("Palanca de acero.", "Con el pie izquierdo se eligen las cinco velocidades.", "Se aprieta en el eje de cambios, a la izquierda del motor."),
      ["motorArmado", "ejeCambio"], C, sujeta="1 perno con brida")
pieza("hulePedal", "Hule del pedal de cambios", "hHulePedal", S, (GOMA, "Evita que la bota resbale.", "Cubre la punta del pedal."), ["pedalCambio"], C, pos=(17.6, 30, -20.4))
pieza("pedalFreno", "Pedal del freno trasero", "hPedalFreno", S, ("Palanca de acero.", "Al pisarlo empuja la bomba del freno trasero.", "Gira en el soporte derecho del reposapiés."), ["soportePie1"], CT)
for i, z in enumerate((14.65, 17.3), 1):
    pieza(f"retenPedal{i}", f"Guardapolvo del pedal {i} (17×20)", "reten", S, (RETEN, "Protege el eje del pedal del polvo.", "Va en el buje del pedal."),
          ["pedalFreno"], CT, (1.04, 0.85, 0.3), pos=(-14.6, 25.6, z), tipo="retenPedal", cantidad=2)
pieza("resortePedal", "Resorte de retorno del pedal", "hResorteRetorno", S, ("Resorte de alambre.", "Regresa el pedal al soltarlo.", "Va en el eje del pedal."), ["pedalFreno"], CT, pos=(-14.6, 25.6, 18))
pieza("soporteResorte", "Soporte del resorte", "hSoporteResorte", S, ("Escuadra de acero.", "Es el punto fijo del resorte.", "Se atornilla al soporte del reposapiés."), ["soportePie1"], CT, pos=(-20.6, 34, 15.4), sujeta="1 perno")

# ---------- Caballetes ----------
S = "Caballetes"
pieza("caballete", "Caballete central", "hCaballete", S, ("Soporte de dos patas.", "Mantiene la moto derecha y con la rueda trasera en el aire.", "Se articula debajo del cuadro."), ["cuadro"], C)
pieza("ejeCab", "Eje del caballete central", "hEje", S, ("Barra de acero.", "Es la bisagra del caballete central.", "Atraviesa las orejas del cuadro."), ["caballete"], C, (20, 0.72), pos=(-17.6, 22, 0), sujeta="1 chaveta y 1 arandela")
pieza("resorteCab", "Resorte del caballete central", "resorteTension", S, ("Resorte fuerte de tensión.", "Mantiene el caballete arriba o abajo.", "Une el caballete con el cuadro."), ["caballete"], C, (9,), pos=(-19.8, 13, 10.6), giro=(0, 0, -8))
pieza("caballeteLat", "Caballete lateral", "hCaballeteLateral", S, ("Pata de acero.", "Sostiene la moto inclinada hacia la izquierda.", "Se articula abajo, del lado izquierdo."), ["cuadro"], C)
pieza("pernoLat", "Perno del caballete lateral", "hPerno", S, ("Perno con cuello liso.", "Es la bisagra del caballete lateral.", "Atraviesa el caballete y el cuadro."), ["caballeteLat"], C, (1.8, 0.5), pos=(-5.6, 20, -11.6), giro=(0, 180, 0), sujeta="1 tuerca")
pieza("resorteLat", "Resorte del caballete lateral", "resorteTension", S, ("Resorte doble de tensión.", "Mantiene la pata recogida o extendida.", "Une la pata con el cuadro."), ["caballeteLat"], C, (9,), pos=(-13, 16.4, -12.9), giro=(0, 0, -62))
pieza("interruptorCab", "Interruptor del caballete lateral", "hInterruptorCab", S, ("Interruptor redondo.", "Apaga el motor si se mete una velocidad con la pata abajo.", "Va sobre la bisagra del caballete lateral."),
      ["pernoLat"], CE, pos=(-5.6, 20, -14.3), sujeta="1 perno")
pieza("topeCab", "Tope de hule del caballete", "hTope2", S, (GOMA, "Amortigua el caballete al recogerse.", "Va en el caballete central."), ["caballete"], C, (2.4, 1.4, 2.4), pos=(-19.4, 14.6, 4))

# ---------- Escape ----------
S = "Escape"
pieza("empaqueEsc", "Empaque del escape", "hEmpaque", S, ("Aro de metal blando.", "Impide que se escape gas en la unión con el motor.", "Va en el puerto de escape."), ["cuadro", "motorArmado", "culata"], C, (2.1, 1.7, 0.4), pos=(19, 62.9, 0), giro=(0, 90, 0))
pieza("tuboEscape", "Tubo de escape", "hTuboEscape", S, ("Tubo cromado de doble pared, que no se pone azul con el calor.", "Lleva los gases calientes del motor al silenciador.", "Baja por el frente y pasa por la derecha."),
      ["empaqueEsc"], C, sujeta="2 tuercas")
pieza("sensorO2", "Sensor de oxígeno", "hSensorOxigeno", S, ("Sonda de cerámica dentro de un cuerpo de acero.", "Mide el oxígeno de los gases para que la computadora ajuste la mezcla.", "Se enrosca en el tubo de escape."), ["tuboEscape"], CE, pos=(27.7, 51.8, 6.8), giro=(0, 0, -62))
pieza("empaqueSil", "Empaque del silenciador", "hEmpaque", S, ("Aro de fibra comprimida.", "Sella la unión del tubo con el silenciador.", "Va entre los dos."), ["tuboEscape"], C, (2.35, 2.17, 1.8), pos=(-20.6, 23.9, 16.8), giro=(-3.4, -90, 0))
pieza("silenciador", "Silenciador", "hSilenciador", S, ("Cono cromado con cámaras internas.", "Baja el ruido y da a la H'ness su sonido grave. Lleva el catalizador.", "Va del lado derecho, hasta la rueda trasera."),
      ["empaqueSil", "soporteAcomp1"], C, sujeta="pernos de 8×35 y 8×50")
pieza("abrazaEsc", "Abrazadera del silenciador", "hAbrazaEscape", S, ("Banda de acero con tornillo.", "Aprieta el silenciador sobre el tubo.", "Va en la unión."), ["silenciador"], C, sujeta="1 perno")
for i, z in enumerate((14.4, 15.5), 1):
    pieza(f"gomaSil{i}", f"Goma del silenciador {i}", "hAnillo", S, (GOMA, "Quita la vibración entre el escape y el cuadro.", "Va en el soporte del silenciador."), ["silenciador"], C, ("hule", 1.2, 0.55, 0.6),
          pos=(-46.4, 33.6, z), tipo="gomaSil", cantidad=2)
pieza("collarSil", "Collarín del silenciador", "hAnillo", S, (COLLAR, "Impide que el perno aplaste las gomas.", "Va dentro de las gomas."), ["gomaSil1", "gomaSil2"], C, ("zinc", 0.54, 0.4, 1.8), pos=(-46.4, 33.6, 14.4))
serie(4, "empaqueProt", "Hule del protector", "hAnillo", S, (GOMA, "Aísla el protector para que no se caliente ni suene.", "Va bajo los tornillos de los protectores."), ["tuboEscape", "silenciador"], C,
      args=lambda i: ("hule", 0.7, 0.35, 0.35), pos=lambda i: ((13, 21.9, 17.1), (4, 20.6, 17.7), (-27.6, 25.6, 20.9), (-60.6, 31.6, 24.9))[i])
pieza("huleProt", "Goma del protector", "hTope2", S, (GOMA, "Evita que el protector golpee el silenciador.", "Va debajo del protector."), ["silenciador"], C, (1.6, 0.6, 1.6), pos=(-44, 28.5, 22.5), giro=(90, 0, 0))
pieza("cubreTubo", "Protector del tubo", "hCubreTubo", S, ("Media caña cromada.", "Protege la pierna del calor.", "Cubre el tramo bajo del tubo de escape."), ["tuboEscape", "empaqueProt1", "empaqueProt2"], C, sujeta="tornillos")
pieza("cubreSil", "Protector del silenciador", "hCubreSilenciador", S, ("Media caña cromada.", "Protege el pie del acompañante del calor.", "Cubre el lado visible del silenciador."), ["silenciador", "empaqueProt3", "empaqueProt4", "huleProt"], C, sujeta="tornillos")

# ---------- Filtro de aire ----------
S = "Filtro de aire"
pieza("cajaAire", "Caja del filtro de aire", "hCajaAire", S, ("Caja de plástico.", "Guarda el filtro y aire en calma para el motor.", "Va detrás del motor, entre las tapas laterales."), ["cuadro", "motorArmado"], C, sujeta="pernos y 3 collarines")
serie(3, "collarAire", "Collarín de la caja", "hAnillo", S, (COLLAR, "Impide que el perno aplaste el plástico.", "Va en los puntos de fijación de la caja."), ["cajaAire"], C,
      args=lambda i: ("zinc", 0.6, 0.35, 0.9), pos=lambda i: ((-20, 69.6, -5), (-28, 68.8, 4), (-26, 49, 0))[i], giro=lambda i: (90, 0, 0))
pieza("botaAire", "Tubo de conexión", "hBotaAire", S, ("Fuelle de hule.", "Lleva el aire limpio al cuerpo de aceleración.", "Une la caja con la inyección."), ["cajaAire"], C, pos=(-13.4, 65.2, 0), giro=(0, 0, 0))
pieza("bandaAire", "Abrazadera del tubo", "hAbrazadera", S, ("Banda de acero con tornillo.", "Aprieta el tubo para que no entre polvo.", "Rodea el tubo de conexión."), ["botaAire"], C, (2.9,), pos=(-11.2, 65.2, 0), giro=(0, 90, 0))
pieza("elemento", "Elemento del filtro", "hElemento", S, ("Papel plegado en un marco.", "Atrapa el polvo antes de que llegue al motor. Se cambia, no se lava.", "Va dentro de la caja."), ["cajaAire"], C, pos=(-26.3, 59.4, 6))
for i, z in enumerate((7.1, 7.4), 1):
    pieza(f"selloAire{i}", f"Sello de la caja {i}", "hAnillo", S, ("Cordón de hule espuma.", "Cierra la caja para que todo el aire pase por el filtro.", "Va en el borde de la tapa."), ["elemento"], C, ("espuma", 8.3, 8, 0.25), pos=(-26.2, 59.6, z), tipo="selloAire", cantidad=2)
pieza("tapaAire", "Tapa del filtro de aire", "hTapaAire", S, ("Tapa de plástico.", "Cierra la caja y sostiene el elemento.", "Va del lado derecho."), ["elemento", "selloAire1", "selloAire2"], C, sujeta="6 tornillos", tapa=["elemento", "selloAire1", "selloAire2"])
pieza("ducto", "Ducto de entrada", "hDucto", S, ("Boca de plástico.", "Toma el aire fresco de debajo del asiento.", "Va arriba de la caja."), ["cajaAire"], C, pos=(-25, 70.6, 0))
pieza("respiradero", "Manguera del respiradero", "hManguera", S, ("Manguera de hule.", "Lleva los gases del cárter a la caja para volver a quemarlos.", "Va del motor a la caja."), ["cajaAire"], C, ("hule", [(-13.6, 61, -5), (-9, 60, -7), (-6, 54, -8), (-6, 49, -7.6)], 0.75))
serie(2, "grapaResp", "Grapa del respiradero", "hGrapa2", S, ("Aro de alambre.", "Sujeta la manguera.", "Va en cada punta de la manguera."), ["respiradero"], C, args=lambda i: (0.85,), pos=lambda i: ((-11.4, 60.7, -6), (-6.05, 50.6, -7.8))[i], giro=lambda i: ((0, 90, 0), (90, 0, 0))[i])
pieza("drenAire", "Tubo de drenaje", "hManguera", S, ("Manguera transparente.", "Junta el agua y el aceite que quedan en la caja.", "Cuelga debajo de la caja."), ["cajaAire"], C, ("plastico", [(-22, 48.6, -4), (-22, 44, -5), (-22.4, 40, -6)], 0.55))
pieza("taponDren", "Tapón del drenaje", "hTaponCuadro", S, (GOMA, "Se quita para vaciar el tubo.", "Va en la punta del tubo de drenaje."), ["drenAire"], C, (0.75,), pos=(-22.45, 39.6, -6.1), giro=(90, 0, 0))
pieza("vinilAire", "Tubo de vinilo", "hManguera", S, ("Manguera delgada.", "Deja salir el agua sin mojar el motor.", "Va junto a la caja."), ["cajaAire"], C, ("negroMate", [(-28, 49.6, 5), (-28, 44, 7), (-27, 38, 8)], 0.35))

# ---------- Canister ----------
S = "Canister (vapores de gasolina)"
CAN = (-14.7, 54.6, 3.6)
pieza("soporteCan", "Soporte del canister", "hSoporteCanister", S, ("Placa de acero.", "Sostiene el canister.", "Rodea el canister y se atornilla a la caja del filtro."), ["cuadro", "cajaAire"], C, pos=CAN, sujeta="pernos con brida")
serie(2, "gomaCan", "Goma del canister", "hAnillo", S, (GOMA, "Quita la vibración.", "Rodea el canister."), ["soporteCan"], C, args=lambda i: ("hule", 4.14, 3.92, 0.7),
      pos=lambda i: (CAN[0], CAN[1], CAN[2] + (-1.95, -0.95)[i]))
pieza("canister", "Canister", "hCanister", S, ("Bote de plástico lleno de carbón activo.", "Guarda los vapores de gasolina del tanque para que el motor los queme.", "Va detrás del cilindro, del lado derecho."), ["soporteCan", "gomaCan1"], C, pos=CAN)
pieza("solenoide", "Válvula de purga", "hSolenoide", S, ("Válvula eléctrica.", "Abre el paso de los vapores hacia el motor cuando la computadora lo ordena.", "Va entre el canister y la inyección."), ["cuadro"], CE, pos=(24, 74.6, 4.4))
pieza("unionCan", "Unión de mangueras", "hAnillo", S, ("Tubo corto de plástico.", "Une dos mangueras de purga.", "Va cerca de la inyección."), ["solenoide"], C, ("plastico", 0.42, 0.25, 2.4), pos=(3, 75.3, 3.9), giro=(0, 90, 0))
for clave, nombre, ruta in (
        ("purgaA", "Manguera de purga A", [(-17.6, 57.5, 8.6), (-19.4, 60.4, 8), (-17.4, 67, 5.4), (-10, 73.4, -2.8), (10, 75.6, -3.4), (24, 77, -1), (29, 76, 3), (27, 74.6, 4.4)]),
        ("purgaB", "Manguera de purga B", [(21, 74.6, 4.4), (14, 75.2, 4.2), (5.4, 75.3, 3.9)]),
        ("purgaC", "Manguera de purga C", [(3, 75.3, 3.9), (-3, 74, 3.6), (-8, 71.4, 2.4)]),
        ("aireCan", "Manguera de aire", [(-18.8, 56, 8.6), (-20.8, 59, 7.6), (-18.6, 66.4, 3.4), (-11, 74, -3.8), (0, 77, -4.2), (12, 78.4, -4)]),
        ("drenCan", "Manguera de drenaje del canister", [(-14.3, 50.2, 2.6), (-15, 47.6, 1.6), (-17.6, 43, 0), (-18, 34, -1), (-18, 27, -1.4)])):
    pieza(clave, nombre, "hManguera", S, ("Manguera de hule.", "Lleva los vapores de gasolina." if clave != "drenCan" else "Deja salir el agua al suelo.", "Va sujeta con grapas."),
          ["canister", "solenoide"], C, ("hule", ruta, 0.45))
serie(4, "grapaCan", "Grapa de manguera", "hGrapa2", S, ("Aro de alambre.", "Sujeta la manguera a su boquilla.", "Va en las puntas de las mangueras de purga."), ["purgaA", "purgaB", "purgaC"], C,
      args=lambda i: (0.52,), pos=lambda i: ((-18, 58, 8.5), (27.8, 74.4, 4.4), (20, 74.7, 4.4), (4.4, 75.3, 3.9))[i], giro=lambda i: ((60, 0, 40), (0, 90, 0), (0, 90, 0), (0, 90, 0))[i])

# ---------- Tanque ----------
S = "Tanque de gasolina"
serie(2, "cojinDel", "Cojín delantero del tanque", "hAnillo", S, (GOMA, "Apoya el tanque sin que vibre.", "Va en el tubo cruzado del cuadro."), ["cuadro"], C, args=lambda i: ("hule", 1.5, 0.72, 1.6), pos=lambda i: (27, 82, (3.6, -5.2)[i]))
pieza("cojinTras", "Cojín trasero del tanque", "hTope2", S, (GOMA, "Apoya la parte de atrás del tanque.", "Va sobre la espina del cuadro."), ["cuadro"], C, (4, 1.6, 4), pos=(-17, 78, 0))
pieza("protTanque", "Protector del tanque", "hTope2", S, ("Lámina de hule.", "Evita que el tanque roce el cuadro.", "Va bajo el tanque."), ["cuadro"], C, (5, 0.7, 3.4), pos=(8, 79.8, 0))
pieza("tanque", "Tanque de gasolina (15 litros)", "hTanque", S, ("Depósito de acero pintado de rojo, en forma de gota.", "Guarda 15 litros de gasolina.", "Va montado sobre la espina del cuadro."),
      ["cojinDel1", "cojinDel2", "cojinTras", "protTanque"], C, sujeta="1 perno de 8×25 y 1 collarín")
pieza("collarTanque", "Collarín del tanque", "hAnillo", S, (COLLAR, "Impide que el perno aplaste la goma.", "Va en el punto de atrás del tanque."), ["tanque"], C, ("zinc", 0.8, 0.45, 1.8, "y"), pos=(-20.8, 78.2, 0))
pieza("filtroGas", "Filtro de la bomba", "hFiltroGasolina", S, ("Bolsa de malla fina.", "Detiene la suciedad de la gasolina.", "Va en la boca de la bomba, dentro del tanque."), ["bomba"], CE, pos=(-3, 78.9, 6.2))
pieza("empaqueBomba", "Empaque de la bomba", "anilloO", S, ("Aro de hule.", "Evita fugas de gasolina.", "Va entre la bomba y el tanque."), ["tanque"], CE, (3.1, 0.18), pos=(-2, 76.7, 8))
pieza("guardaBomba", "Guardapolvo de la bomba", "hAnillo", S, ("Aro de hule.", "Protege la unión del lodo.", "Rodea la brida de la bomba."), ["bomba"], CE, ("hule", 3.7, 3.42, 0.5, "y"), pos=(-2, 75.6, 8))
pieza("bomba", "Bomba de gasolina", "hBombaGasolina", S, ("Bomba eléctrica con regulador de presión.", "Manda la gasolina a presión constante al inyector.", "Entra por debajo del tanque."), ["empaqueBomba"], CE, pos=(-2, 76, 8))
pieza("placaBomba", "Placa de la bomba", "hPlacaBomba", S, ("Aro de acero.", "Aprieta la bomba contra el tanque.", "Va debajo de la bomba."), ["bomba"], CE, pos=(-2, 75.4, 8), sujeta="4 tuercas")
pieza("mangueraGas", "Manguera de gasolina", "hManguera", S, ("Manguera reforzada con conectores rápidos.", "Lleva la gasolina a presión de la bomba al inyector.", "Va de la bomba al inyector."), ["bomba", "unionInyector", "motorArmado"], CE,
      ("negroMate", [(0.4, 73.8, 8), (3, 72.6, 9), (1, 71, 9.4), (-3.4, 71, 5), (-5.6, 71.4, 1)], 0.5))
serie(2, "clipGas", "Seguro de la manguera", "hAnillo", S, ("Clip de plástico.", "Traba el conector para que no se suelte con la presión.", "Va en cada punta de la manguera."), ["mangueraGas"], CE,
      args=lambda i: ("naranja", 0.8, 0.52, 0.7), pos=lambda i: ((1.4, 73.3, 8.4), (-4.8, 71.2, 2.6))[i], giro=lambda i: ((0, 70, 0), (0, 25, 0))[i])
pieza("bandaGas", "Banda de la manguera", "hGrapa2", S, ("Cincho.", "Sujeta la manguera y su cable.", "Va a media manguera."), ["mangueraGas"], CE, (0.6,), pos=(-1.4, 71, 7.4), giro=(0, 60, 0))
pieza("nivel", "Medidor de nivel", "hNivel", S, ("Flotador con un sensor.", "Dice al tablero cuánta gasolina queda.", "Entra por debajo del tanque, a la derecha."), ["tanque"], CE, pos=(12, 75.2, 8.6), sujeta="tuercas")
pieza("tubocarga", "Tubo de carga", "hManguera", S, ("Tubo delgado.", "Lleva los vapores de la boca del tanque al canister.", "Va dentro del túnel del tanque."), ["tanque"], C, ("negroMate", [(12, 79.4, -4), (6, 79.8, -4.2), (-2, 79.6, -4.4), (-8, 79, -4.4)], 0.4))
pieza("tapaTanque", "Tapón del tanque", "hTapaTanque", S, ("Tapa cromada con llave.", "Cierra el tanque y deja entrar aire a medida que baja la gasolina.", "Va arriba del tanque."), ["tanque"], C, pos=(15, 97.2, 0), sujeta="tornillos")
for i, (s, _, lado) in enumerate(DER_IZQ, 1):
    pieza(f"rotulo{i}", f"Rótulo HONDA {lado}", "hRotuloTanque", S, ("Letras plateadas con remates rectos.", "Es la marca del fabricante.", "Va a los lados del tanque."), ["tanque"], C, (s,))
pieza("pelicula", "Película protectora", "hPelicula", S, ("Lámina transparente adhesiva.", "Cuida la pintura del roce del pantalón.", "Va en la parte de atrás del tanque."), ["tanque"], C, (5, 3), pos=(-13, 89.1, 0), giro=(-90, -30, 90))

# ---------- Asiento ----------
S = "Asiento"
for i, (x, z) in enumerate(((-34, 8), (-34, -8), (-62, 8), (-62, -8)), 1):
    pieza(f"gomaAsiento{i}", f"Goma del asiento {i}", "hTope2", S, (GOMA, "Apoya el asiento en el cuadro sin ruido.", "Va debajo del asiento."), ["cuadro"], C, (3, 1, 2.6), pos=(x, 73.7 if x > -50 else 74.6, z * 1.3), tipo="gomaAsiento", cantidad=4)
pieza("agarradera", "Agarradera trasera", "hAgarradera", S, ("Tubo de acero negro.", "El acompañante se sujeta de ella.", "Rodea la parte de atrás del asiento."), ["cuadro"], C, sujeta="4 pernos de 8×18")
serie(2, "taponAgarre", "Tapón de la agarradera", "hTaponCuadro", S, (GOMA, "Tapa la punta del tubo.", "Va en cada punta de la agarradera."), ["agarradera"], C, args=lambda i: (1.05,), pos=lambda i: (-59.4, 75.6, (12.6, -12.6)[i]), giro=lambda i: (0, 90, 0))
pieza("asiento", "Asiento de una pieza", "hAsiento", S, ("Espuma forrada de vinilo, con dos niveles.", "Lleva al conductor a 80 cm del suelo y al acompañante un poco más alto.", "Va detrás del tanque, hasta la agarradera."),
      ["cuadro", "tanque"] + [f"gomaAsiento{i}" for i in range(1, 5)], C, sujeta="2 pernos de 6×30 y 2 collarines", tapa=["cojinTras", "collarTanque"] + [f"gomaAsiento{i}" for i in range(1, 5)])
serie(2, "collarAsiento", "Collarín del asiento", "hAnillo", S, (COLLAR, "Impide que el perno aplaste la base.", "Va en los puntos de fijación del asiento."), ["agarradera"], C, args=lambda i: ("zinc", 0.7, 0.35, 0.9), pos=lambda i: (-70, 77.4, (11.3, -12.2)[i]))
pieza("ganchoCasco", "Portacascos", "hCasco", S, ("Gancho de acero.", "Permite colgar el casco y dejarlo con llave bajo el asiento.", "Va bajo el asiento, a la izquierda."), ["cuadro"], C, pos=(-55, 74.6, -12.4))

# ---------- Tapas laterales ----------
S = "Tapas laterales"
for clave, x, y, s in (("gromTapaA", -24, 66.6, 1), ("gromTapaB", -46, 67, 1), ("gromTapa1", -24, 66.6, -1), ("gromTapa2", -46, 67, -1)):
    pieza(clave, "Goma de la tapa " + {"gromTapaA": "A", "gromTapaB": "B", "gromTapa1": "izquierda 1", "gromTapa2": "izquierda 2"}[clave], "hAnillo", S, (GOMA, "Recibe el poste de la tapa y la sostiene a presión.", "Va en el cuadro."),
          ["cuadro"], C, ("hule", 1, 0.52, 0.9), pos=(x, y, s * 12.4 - 0.45), tipo="gromTapa" if clave[-1] in "12" else clave, cantidad=2 if clave[-1] in "12" else 1)
pieza("tapaInterior", "Tapa interior derecha", "hTapaInterior", S, ("Lámina de plástico.", "Separa el depósito del freno y los cables de la tapa pintada.", "Va detrás de la tapa derecha."), ["cuadro", "cajaAire"], C)
pieza("chapa", "Cerradura de la tapa", "hChapa", S, ("Cilindro con llave.", "Cierra con llave el acceso a los fusibles y al asiento.", "Va en la tapa derecha."), ["tapaLat1"], C, pos=(-27.6, 54, 14), sujeta="1 resorte plano y 1 placa")
pieza("resorteChapa", "Resorte de la cerradura", "hResorteChapa", S, ("Lámina en forma de U.", "Traba la cerradura en la tapa.", "Va detrás de la tapa."), ["chapa"], C, pos=(-27.6, 54, 13.2))
pieza("placaChapa", "Placa de la cerradura", "hPlacaMontaje", S, ("Lámina de acero.", "Es donde engancha la cerradura.", "Va en el cuadro."), ["cuadro"], C, (3, 2.4), pos=(-26.4, 53, 11.8))
pieza("collarTapa", "Collarín de la tapa", "hAnillo", S, (COLLAR, "Da un apoyo firme a la tapa.", "Va en el punto de abajo."), ["cuadro"], C, ("zinc", 0.8, 0.52, 1), pos=(-29, 55, 11.9))
for i, (s, _, lado) in enumerate(DER_IZQ, 1):
    pieza(f"tapaLat{i}", f"Tapa lateral {lado}", "hTapaLateral", S, ("Panel de plástico pintado del color de la moto.", "Cubre el filtro de aire y la batería.", f"Va bajo el asiento, del lado {lado[:-1]}o."),
          ["cuadro"] + (["gromTapaA", "gromTapaB", "tapaInterior"] if s > 0 else ["gromTapa1", "gromTapa2"]), C, (s,))
    pieza(f"insignia{i}", f"Insignia H'ness {lado}", "hInsignia", S, ("Placa metálica con el nombre del modelo en relieve.", "Identifica la moto: H'ness CB350.", "Va al centro de la tapa lateral."), [f"tapaLat{i}"], C, (s,),
          pos=(-34.6, 63.4, s * 16.12), giro=(0, 0, 0))
