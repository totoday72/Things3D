"""Rueda trasera, freno de disco, transmision por cadena y guardabarros trasero."""
from ._moto import cable, pieza, serie

T = "trasera"
RUEDA = (-72, 32, 0)


def eje(z):
    return (-72, 32, z)


S = "Rueda trasera"
pieza("rinTras", "Rin trasero de aluminio (18 × 3.50)", "hRin", S,
      ("Rueda negra de aluminio fundido de 14 brazos.", "Sostiene la llanta y recibe la fuerza del motor.", "Gira sobre el eje, entre los brazos del basculante."), ["basculante", "pivote"], T, (False,), pos=RUEDA)
pieza("llantaTras", "Llanta trasera 130/70-18 sin cámara", "hLlanta", S,
      ("Cubierta ancha de hule. No usa cámara: el aire queda entre la llanta y el rin.", "Empuja la moto contra el camino y soporta la mayor carga.", "Se monta en el rin."), ["rinTras", "valvulaTras"], T, (32, 13, 22.85), pos=RUEDA)
pieza("valvulaTras", "Válvula trasera", "hValvulaLlanta", S, ("Boquilla de hule con válvula.", "Por ella se infla la llanta.", "Va en el aro del rin."), ["rinTras"], T, (21.4,), pos=RUEDA, giro=(0, 0, 77))
pieza("rodTras1", "Rodamiento trasero derecho (6303)", "rodamiento", S, ("Rodamiento de bolas de 17×47×14 mm.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["rinTras"], T, (2.35, 0.86, 1.4), pos=eje(5.8), tipo="rodTras", cantidad=2)
pieza("rodTras2", "Rodamiento trasero izquierdo (6303)", "rodamiento", S, ("Rodamiento de bolas de 17×47×14 mm.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["rinTras"], T, (2.35, 0.86, 1.4), pos=eje(-1.8), tipo="rodTras", cantidad=2)
pieza("collarDist", "Separador de rodamientos", "hAnillo", S, ("Tubo de acero.", "Mantiene la distancia entre los dos rodamientos.", "Va dentro de la maza."), ["rodTras1"], T, ("acero", 1.2, 0.86, 6.2), pos=eje(-0.4))
pieza("retenTras1", "Guardapolvo derecho", "reten", S, ("Aro de hule con labio.", "Protege el rodamiento del agua.", "Va en el lado derecho de la maza."), ["rodTras1"], T, (2.3, 1.3, 0.5), pos=eje(7.2))
serie(4, "tornilloAbsT", "Tornillo torx del anillo", "hPerno", "Rueda trasera", ("Tornillo de cabeza torx.", "Fija el anillo del sensor de velocidad.", "Va en la maza, del lado del disco."), ["anilloAbsT"], T,
      args=lambda i: (0.9, 0.18), pos=lambda i: (-72 + (2.75, 0, -2.75, 0)[i], 32 + (0, 2.75, 0, -2.75)[i], 7.9))
S = "Frenos ABS"
pieza("discoTras", "Disco trasero de 240 mm", "hDisco", "Freno trasero", ("Disco de acero inoxidable con agujeros que lo enfrían.", "Las pastillas lo aprietan para detener la rueda.", "Se atornilla al lado derecho del rin."), ["rinTras"], T, (False,), pos=RUEDA, sujeta="4 pernos")
pieza("anilloAbsT", "Anillo del sensor trasero", "hAnilloAbs", S, ("Aro de acero con ranuras.", "Al girar, sus ranuras le dicen al ABS a qué velocidad va la rueda.", "Va junto al disco."), ["rinTras"], T, (3.6, 7.75), pos=RUEDA)

S = "Transmisión final"
serie(5, "goma", "Goma de la maza", "hGoma", S, ("Bloque de hule en forma de cuña.", "Suaviza los tirones entre la cadena y la rueda. El juego trae cinco.", "Van dentro del lado izquierdo del rin."), ["rinTras"], T, pos=lambda i: RUEDA, giro=lambda i: (0, 0, i * 72))
pieza("portaCorona", "Porta corona", "hPortaCorona", S, ("Pieza de aluminio con cinco aletas.", "Pasa la fuerza de la corona al rin por medio de las gomas.", "Entra entre las cinco gomas."), [f"goma{i}" for i in range(1, 6)], T, pos=RUEDA, giro=(0, 0, 36), tapa=[f"goma{i}" for i in range(1, 6)] + ["oringMaza"])
pieza("oringMaza", "Anillo O de la maza (55×2 mm)", "anilloO", S, ("Aro de hule de sección redonda.", "Impide que entre agua a las gomas.", "Va entre la maza y el porta corona."), ["rinTras"], T, (2.85, 0.12), pos=eje(-6.35), giro=(90, 0, 0))
pieza("rodCorona", "Rodamiento del porta corona (6204)", "rodamiento", S, ("Rodamiento de bolas de 20×47×14 mm.", "Mantiene centrada la corona.", "Va en el centro del porta corona."), ["portaCorona"], T, (2.4, 1.0, 1.4), pos=eje(-8.5))
pieza("collarB", "Collarín B", "hAnillo", S, ("Tubo corto de acero.", "Da apoyo interior al rodamiento de la corona.", "Va dentro del porta corona."), ["rodCorona"], T, ("acero", 0.99, 0.86, 4.6), pos=eje(-7))
pieza("retenTras2", "Guardapolvo izquierdo", "reten", S, ("Aro de hule con labio.", "Protege el rodamiento de la corona.", "Va por fuera del rodamiento."), ["rodCorona"], T, (2.4, 1.3, 0.45), pos=eje(-9.05))
serie(5, "esparragoCor", "Espárrago de la corona", "hEsparragoRueda", S, ("Perno sin cabeza.", "Sostiene la corona.", "Se enrosca en el porta corona."), ["portaCorona"], T,
      pos=lambda i: (round(-72 + 6.2 * (1, 0.309, -0.809, -0.809, 0.309)[i], 3), round(32 + 6.2 * (0, 0.951, 0.588, -0.588, -0.951)[i], 3), -8.6))
pieza("corona", "Corona trasera (35 dientes)", "hCorona", S, ("Rueda dentada de acero de 35 dientes.", "Recibe la fuerza de la cadena. Con el piñón de 14, multiplica la fuerza por 2.5.", "Va en el lado izquierdo de la rueda."),
      [f"esparragoCor{i}" for i in range(1, 6)], T, pos=RUEDA, giro=(0, 0, -36))
serie(5, "tuercaCorona", "Tuerca de la corona", "hTuercaRueda", S, ("Tuerca de seguridad de 10 mm.", "Aprieta la corona contra su base.", "Va en cada espárrago."), ["corona"], T,
      args=lambda i: (0.85, 0.46, 0.8), pos=lambda i: (round(-72 + 6.2 * (1, 0.309, -0.809, -0.809, 0.309)[i], 3), round(32 + 6.2 * (0, 0.951, 0.588, -0.588, -0.951)[i], 3), -9.35))
pieza("cadena", "Cadena DID 520VF4 (104 eslabones)", "hCadena", S, ("Cadena de rodillos con sellos de hule que guardan la grasa.", "Lleva la fuerza del motor a la rueda trasera.", "Une el piñón del motor con la corona."), ["corona", "pinon", "motorArmado"], T)
S = "Rueda trasera"
serie(2, "ajustador", "Ajustador de la cadena", "hAjusteCadena", S, ("Placa de acero con marcas.", "Mueve la rueda hacia atrás para templar la cadena.", "Va en la punta de cada brazo del basculante."), ["basculante"], T, args=lambda i: ((1, -1)[i],), pos=lambda i: RUEDA)
serie(2, "pernoAjuste", "Perno de ajuste", "hPernoAjuste", S, ("Tornillo largo con dos tuercas.", "Al girarlo, tensa la cadena.", "Va en la punta del brazo."), ["ajustador1", "ajustador2"], T, pos=lambda i: (-76.6, 32, (12, -12)[i]))
for i, (z, l, lado) in enumerate(((7.75, 2.2, "derecho"), (-9.95, 1.0, "izquierdo")), 1):
    pieza(f"collarLatT{i}", f"Collarín lateral {lado}", "hAnillo", S, ("Tubo corto de acero.", "Centra la rueda entre los brazos.", f"Va en el eje, del lado {lado}."), ["retenTras1" if i == 1 else "retenTras2"], T, ("aceroPulido", 1.28, 0.86, l), pos=eje(z))
pieza("ejeTras", "Eje trasero", "hEje", S, ("Perno grueso de acero.", "Es el centro donde gira la rueda.", "Atraviesa el basculante, la maza y la corona."),
      ["portaCorona", "collarLatT1", "collarLatT2", "ajustador1", "ajustador2", "soporteMordazaT"], T, (28.6, 0.84), pos=eje(0), giro=(0, 180, 0))
pieza("tuercaTras", "Tuerca U del eje trasero", "hTuercaRueda", S, ("Tuerca de seguridad.", "Fija la rueda sin aflojarse.", "Va en la punta derecha del eje."), ["ejeTras"], T, (1.35, 0.85, 1.1), pos=eje(13.6), giro=(0, 180, 0), sujeta="1 arandela")

# ---------- Freno trasero ----------
S = "Freno trasero"
# La mordaza va arriba del disco. Su propio eje mira hacia el centro de la rueda.
MT, GT = (-78, 40.5, 8.52), (0, 0, 35)


def mt(x, y, z):
    from math import cos, radians, sin
    a = radians(GT[2])
    return (round(MT[0] + x * cos(a) - y * sin(a), 3), round(MT[1] + x * sin(a) + y * cos(a), 3), round(MT[2] + z, 3))


pieza("soporteMordazaT", "Soporte de la mordaza trasera", "hSoporteMordaza", S, ("Placa de acero con dos guías.", "Sostiene la mordaza y la deja deslizarse.", "Va en el eje trasero, a la derecha."), ["discoTras"], T, (1,), pos=MT, giro=GT)
pieza("mordazaT", "Mordaza trasera", "hMordaza", S, ("Pinza de aluminio con un pistón.", "Aprieta las pastillas contra el disco.", "Se desliza en su soporte."), ["soporteMordazaT", "pastillasT", "resortePastT"], T, (1,), pos=MT, giro=GT)
pieza("pastillasT", "Pastillas traseras (juego)", "hPastillas", S, ("Dos placas con material de fricción.", "Rozan el disco para detener la rueda. Se cambian al gastarse.", "Van dentro de la mordaza."), ["soporteMordazaT"], T, (1,), pos=MT, giro=GT)
pieza("resortePastT", "Resorte de las pastillas traseras", "hResortePastilla", S, ("Lámina doblada.", "Evita que las pastillas suenen.", "Va arriba de las pastillas."), ["pastillasT"], T, (3.4,), pos=mt(0, 1.9, 0), giro=GT)
pieza("pistonT", "Pistón trasero", "hPistonFreno", S, ("Vaso de acero.", "El líquido lo empuja y él empuja la pastilla.", "Va dentro de la mordaza."), ["pastillasT"], T, pos=mt(0, 0, 1.5), giro=GT)
for i, z in enumerate((2.0, 2.6), 1):
    pieza(f"selloPistonT{i}", "Sello del pistón" if i == 1 else "Guardapolvo del pistón", "hSello", S, ("Aro de hule.", "Evita la fuga de líquido y regresa el pistón." if i == 1 else "No deja entrar polvo al cilindro.", "Va en una ranura de la mordaza."), ["pistonT"], T, (1.6,), pos=mt(0, 0, z), giro=GT)
pieza("retenedorT", "Retenedor de pastillas traseras", "hLaminita", S, ("Lámina de acero inoxidable.", "Deja deslizar las pastillas sin ruido.", "Va en el soporte."), ["soporteMordazaT"], T, (1.4, 1.8), pos=mt(2.6, -0.8, -0.4), giro=GT)
pieza("pasadorPastT", "Pasador de las pastillas traseras", "hPerno", S, ("Barra de acero con rosca.", "Cuelga las pastillas.", "Atraviesa la mordaza."), ["mordazaT"], T, (5.6, 0.24), pos=mt(0, 1.9, 1.2), giro=GT)
pieza("taponPasT", "Tapón del pasador", "hTaponCuadro", S, ("Tapón de rosca.", "Protege la cabeza del pasador.", "Va encima del pasador."), ["pasadorPastT"], T, (0.42,), pos=mt(0, 1.9, 4.7), giro=GT)
pieza("purgadorT", "Purgador trasero", "hPurgador", S, ("Tornillo hueco.", "Se abre para sacar el aire del líquido.", "Va en lo alto de la mordaza."), ["mordazaT"], T, pos=mt(1.6, 3.6, 3), giro=GT)
pieza("tapaPurgaT", "Tapa del purgador trasero", "hTaponPurga", S, ("Capucha de hule.", "No deja entrar suciedad.", "Cubre el purgador."), ["purgadorT"], T, pos=mt(1.6, 5.2, 3), giro=GT)
for i, x in enumerate((3.5, -3.5), 1):
    pieza(f"fuelleT{i}", f"Fuelle de la guía trasera {i}", "hFuelle", S, ("Fuelle de hule.", "Protege la grasa de la guía.", "Va entre la mordaza y su soporte."), ["soporteMordazaT"], T, (0.72, 0.9), pos=mt(x, 0.6, 0.6), giro=GT)
S = "Frenos ABS"
pieza("sensorAbsT", "Sensor de velocidad trasero", "hSensorRueda", S, ("Sensor magnético.", "Lee el anillo ranurado y avisa si la rueda se va a trabar.", "Va en el soporte de la mordaza."), ["soporteMordazaT", "anilloAbsT"], T, pos=(-70.8, 35.1, 9.1), giro=(0, 0, 40), sujeta="1 perno")
serie(2, "guiaSensorT", "Guía del cable del sensor", "hGrapaCable", S, ("Grapa de acero.", "Sujeta el cable al basculante.", "Va en el brazo derecho."), ["basculante"], T, pos=lambda i: ((-54, 38.6, 12), (-38, 38.7, 12))[i], giro=lambda i: (0, 90, 0))

S = "Freno trasero"
BM = (-22, 45, 13)
pieza("bombaT", "Bomba del freno trasero", "hBombaTrasera", S, ("Cilindro de aluminio.", "Convierte la fuerza del pie en presión de líquido.", "Va en el soporte derecho del reposapiés."), ["soportePie1"], T, ("cuerpo",), pos=BM, sujeta="2 pernos")
for clave, nombre, parte, que, uso, donde, apoyo in (
        ("pistonBT", "Juego del pistón de la bomba", "piston", "Pistón con copas de hule y resorte.", "Empuja el líquido hacia la mordaza.", "Va dentro de la bomba.", "bombaT"),
        ("varillaBT", "Varilla de empuje", "varilla", "Barra con rosca.", "Pasa el movimiento del pedal al pistón.", "Va debajo de la bomba.", "pistonBT"),
        ("seguroBT", "Seguro de la bomba", "seguro", "Aro elástico.", "Mantiene la varilla en su lugar.", "Va en la boca de la bomba.", "varillaBT"),
        ("fuelleBT", "Fuelle de la bomba", "fuelle", "Funda de hule.", "Evita que entre agua a la bomba.", "Va en la parte de abajo.", "seguroBT"),
        ("horquillaBT", "Unión de la varilla", "horquilla", "Horquilla de acero.", "Une la varilla con el pedal.", "Va en la punta de la varilla.", "varillaBT"),
        ("pasadorBT", "Pasador de la unión", "pasador", "Eje corto con chaveta.", "Articula la varilla y el pedal.", "Atraviesa la horquilla.", "horquillaBT"),
        ("conectorBT", "Conector de la bomba", "conector", "Codo de plástico.", "Recibe el líquido del depósito.", "Va a un lado de la bomba.", "bombaT"),
        ("oringBT", "Anillo O del conector", "oring", "Aro de hule.", "Sella el conector.", "Va entre el conector y la bomba.", "bombaT")):
    pieza(clave, nombre, "hBombaTrasera", S, (que, uso, donde), [apoyo], T, (parte,), pos=BM)
DEP = (-21.6, 48.2, 16.3)
pieza("soporteDep", "Soporte del depósito", "hPlacaMontaje", S, ("Placa de acero.", "Sostiene el depósito de líquido.", "Se atornilla al cuadro."), ["cuadro"], T, (4, 2), pos=(-21.6, 50.6, 14.4), sujeta="1 perno y 1 collarín")
pieza("depositoT", "Depósito de líquido trasero", "hDepositoTrasero", S, ("Vaso de plástico translúcido con marcas de nivel.", "Guarda el líquido de frenos DOT 4.", "Va bajo la tapa lateral derecha, detrás del motor."), ["soporteDep"], T, ("vaso",), pos=DEP)
for clave, nombre, parte, que, uso, donde, apoyo in (
        ("diafragmaT", "Diafragma trasero", "diafragma", "Lámina de hule.", "Separa el líquido del aire.", "Va dentro del depósito.", "depositoT"),
        ("placaDiafT", "Placa del diafragma trasero", "placa", "Disco de plástico.", "Aprieta el diafragma.", "Va sobre el diafragma.", "diafragmaT"),
        ("tapaDepT", "Tapa del depósito trasero", "tapa", "Tapa de rosca.", "Cierra el depósito.", "Va arriba del depósito.", "placaDiafT"),
        ("cubreDepT", "Cubierta del depósito trasero", "cubierta", "Funda negra con una ventana para ver el nivel.", "Protege el depósito de los golpes.", "Va por fuera del depósito.", "depositoT")):
    pieza(clave, nombre, "hDepositoTrasero", S, (que, uso, donde), [apoyo], T, (parte,), pos=DEP, tapa=["diafragmaT"] if parte == "placa" else ())
pieza("mangDepT", "Manguera del depósito", "hManguera", S, ("Manguera de hule.", "Baja el líquido del depósito a la bomba.", "Une los dos."), ["depositoT", "conectorBT"], T, ("hule", [(-21.6, 45.6, 16.3), (-22.4, 44.4, 16.2), (-25.4, 44.8, 15.2), (-26.8, 48, 13.8), (-26, 51.4, 13), (-24.3, 50.6, 13)], 0.5))
serie(2, "grapaDepT", "Grapa de la manguera", "hGrapa2", S, ("Aro de alambre.", "Aprieta la manguera.", "Va en cada punta."), ["mangDepT"], T, args=lambda i: (0.58,), pos=lambda i: ((-21.7, 45.2, 16.3), (-25.2, 51.2, 13))[i], giro=lambda i: ((90, 0, 0), (60, 0, 30))[i])
ABS = (-36.5, 62.4, 8)
cable("mangA", "Manguera de freno trasera A", "manguera", S, [(-22, 51.2, 13.4), (-24, 55, 11.8), (-29, 60, 10.6), (-34, 67.4, 9.4), (-34.9, 66.6, 9.2)], ("Manguera reforzada.", "Lleva la presión de la bomba al ABS.", "Va de la bomba al modulador."), ["bombaT", "modulador"], T, rollo=(9, 1.8, 8))
cable("mangB", "Manguera de freno trasera B", "manguera", S, [(-38.1, 66.6, 9.2), (-41, 67, 10), (-44, 58, 11), (-45, 44, 11.6), (-55, 39.6, 11.6), (-64, 45.4, 10.2), (-73, 48, 10.8), (-79, 45.4, 11.8)], ("Manguera reforzada.", "Lleva la presión del ABS a la mordaza.", "Va del modulador a la mordaza trasera."), ["modulador", "mordazaT", "basculante"], T, rollo=(10, 1.8, 9))
pieza("guiaMangT", "Guía de la manguera trasera", "hGrapaCable", S, ("Grapa de acero.", "Aleja la manguera de la rueda.", "Va en el basculante."), ["basculante"], T, pos=(-46, 38.8, 11.8), giro=(0, 90, 0), sujeta="1 perno")
pernos = ((-22, 51.4, 14), (-34.9, 66.9, 9.2), (-38.1, 66.9, 9.2), (-79.2, 45.8, 11.8))
serie(4, "pernoOilT", "Perno de aceite trasero", "hPerno", S, ("Perno hueco.", "Une la manguera y deja pasar el líquido por dentro.", "Va en cada punta de las mangueras."), ["mangA", "mangB"], T, args=lambda i: (1.8, 0.38), pos=lambda i: pernos[i], giro=lambda i: (-90, 0, 0) if i else (0, 0, 0))
serie(8, "arandelaOilT", "Arandela de cobre trasera", "arandela", S, ("Aro de cobre.", "Sella la unión de la manguera.", "Va a cada lado del conector."), ["mangA", "mangB"], T, args=lambda i: (0.72, 0.4, 0.12, "cobre"),
      pos=lambda i: (pernos[i // 2][0], pernos[i // 2][1], round(pernos[i // 2][2] - 0.3 + 0.7 * (i % 2), 2)) if i < 2 else (pernos[i // 2][0], round(pernos[i // 2][1] - 0.3 + 0.7 * (i % 2), 2), pernos[i // 2][2]), giro=lambda i: (-90, 0, 0) if i > 1 else (0, 0, 0))

# ---------- Guardabarros ----------
S = "Guardabarros trasero"
pieza("guardaTras", "Guardabarros trasero", "hGuardaTrasero", S, ("Cubierta larga. Según la versión es negra, del color del tanque o cromada.", "Detiene el agua y el lodo que lanza la rueda.", "Se atornilla al cuadro, encima de la rueda."), ["cuadro"], T, sujeta="pernos y collarines")
for i, (x, z) in enumerate(((-58, 9.7), (-58, -10.5), (-64, 9.7), (-64, -10.5)), 1):
    pieza(f"collarGuarda{i}", f"Collarín del guardabarros {i}", "hAnillo", S, ("Tubo corto de acero.", "Impide que el perno aplaste el plástico.", "Va en los puntos de fijación."), ["guardaTras"], T, ("zinc", 0.7, 0.35, 0.8), pos=(x, 70, z), tipo="collarGuarda", cantidad=4)
for i, s in enumerate((1, -1), 1):
    pieza(f"gomaGuarda{i}", f"Goma del guardabarros {i}", "hTaponGoma", S, ("Aro de hule.", "Quita la vibración.", "Va en los puntos de fijación."), ["guardaTras"], T, pos=(-61, 69, s * 9.9 - 0.25), tipo="gomaGuarda", cantidad=2)
pieza("brazoPlaca", "Cubierta inferior", "hBrazoPlaca", S, ("Brazo de plástico.", "Sostiene la placa, su luz y las direccionales traseras.", "Va al final del guardabarros."), ["guardaTras"], T, sujeta="tuercas y placas")
pieza("placaA", "Placa de montaje A", "hPlacaMontaje", S, ("Lámina de acero.", "Refuerza la unión del brazo.", "Va por dentro del guardabarros."), ["guardaTras"], T, (6, 3), pos=(-98.6, 60, 5), giro=(-90, -45, 0))
pieza("placaB", "Placa de montaje B", "hPlacaMontaje", S, ("Lámina de acero.", "Refuerza la unión del brazo.", "Va por dentro del guardabarros."), ["guardaTras"], T, (5, 3), pos=(-98.6, 60, -5), giro=(-90, -45, 0))
pieza("soportePlaca", "Soporte de la placa", "hSoportePlaca", S, ("Placa de plástico.", "Ahí se atornilla la matrícula.", "Va en la punta del brazo."), ["brazoPlaca"], T, sujeta="tornillos")
pieza("reflectorTras", "Reflector trasero", "hReflector", S, ("Pieza roja reflectante.", "Hace visible la moto de noche.", "Va debajo de la placa."), ["soportePlaca"], T, (6.4, 2.6), pos=(-115.3, 41.8, 0), giro=(0, 0, -16))
pieza("basePiloto", "Base de la luz trasera", "hBasePiloto", S, ("Carcasa de plástico negro.", "Sostiene la luz trasera.", "Va encima del guardabarros."), ["guardaTras"], T, sujeta="tuercas")
pieza("huleBase", "Hule de la base", "hTope2", S, ("Pieza de hule.", "Quita la vibración de la luz trasera.", "Va entre la base y el guardabarros."), ["basePiloto"], T, (5, 0.8, 6), pos=(-96, 64.8, 0), giro=(0, 0, 40))
pieza("tapaBase", "Tapa de la base", "hTapaPiloto", S, ("Cubierta de plástico.", "Oculta los cables de la luz trasera.", "Va encima de la base."), ["basePiloto"], T, sujeta="tornillos")
pieza("cubreArnes", "Cubierta del arnés trasero", "hCubierta", S, ("Tapa de plástico.", "Protege los conectores del agua.", "Va bajo el asiento, sobre el guardabarros."), ["guardaTras"], T, (8, 1, 5), pos=(-78, 72, 0), sujeta="1 tornillo")
pieza("gromCable", "Goma pasacables", "hTaponGoma", S, ("Aro de hule.", "Protege los cables del borde del plástico.", "Va en el agujero del guardabarros."), ["guardaTras"], T, pos=(-90, 68.2, 0), giro=(90, 0, 0))
