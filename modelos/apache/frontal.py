"""Direccion, horquilla, manubrio, freno y rueda delanteros, farola, velocimetro y guardabarros."""
from math import cos, radians, sin

from ._moto import cable, en_direccion as d, pieza, serie

F, EF, DIR = "frontal", ("frontal", "electrico"), "aDir"
RUEDA = (68.3, 29.7, 0)
X, Z = 4.12, 9.2
LADOS = ((1, "derecho", "derecha"), (-1, "izquierdo", "izquierda"))
CAUCHO = "Pieza de hule."
BUJE = "Tubo corto de acero."
TAPON = "Aro de hule con un labio."


def eje(z):
    return (*RUEDA[:2], z)


# ---------- Direccion ----------
S = "Dirección"
AZERO = "Aro de acero endurecido con un canal curvo."
pieza("cunaSup", "Cuna superior del chasis", "hPistaY", S, (AZERO, "Es el camino por donde ruedan los balines de arriba.", "Entra a presión arriba del tubo de dirección."), ["cuadro"], F, (2.75, 1.95), DIR, (0, 95.6, 0))
pieza("cunaInf", "Cuna inferior del chasis", "hPistaY", S, (AZERO, "Es el camino por donde ruedan los balines de abajo.", "Entra a presión abajo del tubo de dirección."), ["cuadro"], F, (2.75, 1.95), DIR, (0, 84, 0), (180, 0, 0))
pieza("espiga", "Espiga central con horquilla inferior", "aEspiga", S, ("Pieza de acero con un tubo vertical.", "Une las dos barras de la suspensión y gira dentro del chasis.", "Entra por debajo del tubo de dirección."), ["cuadro"], F, (), DIR, sujeta="4 tornillos M8")
pieza("polvoInf", "Guardapolvo inferior", "hAnillo", S, ("Aro de hule.", "Protege los balines de abajo del lodo.", "Va en la base de la espiga."), ["espiga"], F, ("hule", 2.9, 1.62, 0.35, "y"), DIR, (0, 81.9, 0))
pieza("pistaInf", "Pista inferior de la espiga", "hPistaY", S, (AZERO, "Forma el rodamiento de abajo junto con los balines.", "Va en la base de la espiga."), ["polvoInf"], F, (2.5, 1.32), DIR, (0, 82.3, 0))
serie(2, "balines", "Juego de balines (18)", "aBalines", S, ("Bolas de acero de 1/4 de pulgada. La moto lleva 36 en total.", "Dejan que el manubrio gire suave.", "Van entre las dos pistas, un juego arriba y otro abajo."), ["espiga", "pistaInf", "cunaInf", "cunaSup"], F, args=lambda i: (18,), marco=DIR, pos=lambda i: (0, (83.1, 96.6)[i], 0))
pieza("pistaSup", "Pista superior de la espiga", "hPistaY", S, (AZERO, "Cierra el rodamiento de arriba.", "Va sobre los balines."), ["balines2"], F, (2.5, 1.32), DIR, (0, 97.4, 0), (180, 0, 0))
pieza("polvoSup", "Guardapolvo superior", "hAnillo", S, ("Aro de hule y lámina.", "Protege los balines de arriba.", "Va sobre la pista superior."), ["pistaSup"], F, ("hule", 3, 1.32, 0.25, "y"), DIR, (0, 97.45, 0))
pieza("contratuerca", "Contratuerca de la dirección", "tuercaDireccion", S, ("Tuerca redonda con ranuras.", "Ajusta la dirección para que no tenga juego.", "Se enrosca en la espiga."), ["polvoSup"], F, (), DIR, (0, 97.75, 0))

# ---------- Suspension delantera ----------
S = "Suspensión delantera"
for i, (s, l, lf) in enumerate(LADOS, 1):
    def dentro(clave, nombre, que, y, info, apoyos, **kw):
        pieza(f"{clave}{i}", f"{nombre} ({lf})", "aEnBarra", S, info, [a if a in ("espiga", "horquillaSup") else f"{a}{i}" for a in apoyos], F, (que,), DIR, (X, y, s * Z), tipo=clave, cantidad=2, **kw)
    pieza(f"barra{i}", f"Tubo telescópico {l}", "aBarra", S, ("Tubo de acero cromado de 37 mm de grueso.", "Se desliza dentro de la botella para absorber los golpes.", "Se aprieta en las dos horquillas de la dirección."), ["espiga"], F, (s,), DIR, tipo="barra", cantidad=2)
    dentro("bujeBarra", "Buje de la barra", "buje", 53, ("Casquillo de metal suave.", "Guía el tubo dentro de la botella.", "Va en la boca de la botella."), ["barra"])
    dentro("pistonBarra", "Pistón de la barra", "piston", 30, ("Tubo perforado.", "El aceite pasa por sus agujeros y frena el movimiento.", "Va dentro del tubo telescópico."), ["barra"])
    dentro("aroPiston", "Anillo del pistón", "aro", 51.2, ("Aro delgado.", "Obliga al aceite a pasar por los agujeros.", "Va en la cabeza del pistón."), ["pistonBarra"])
    dentro("resortePiston", "Resorte del pistón", "resortePiston", 47.4, ("Resorte corto.", "Suaviza el tope cuando la suspensión se estira.", "Va en el pistón de la barra."), ["pistonBarra"])
    dentro("taponPiston", "Tapón del pistón", "tapon", 29.4, ("Cono de aluminio.", "Frena el final del recorrido con un colchón de aceite.", "Va en el fondo de la botella."), ["pistonBarra"])
    dentro("resorteBarra", "Resorte de la barra", "resorte", 53.4, ("Resorte largo de acero.", "Sostiene el peso del frente y absorbe los baches.", "Va dentro del tubo telescópico."), ["pistonBarra", "resortePiston"])
    pieza(f"botella{i}", f"Botella {lf}", "aBotella", S, ("Tubo exterior de aluminio color bronce, marca KYB.", "Guarda el aceite y sostiene el eje de la rueda" + (" y la mordaza del freno." if s > 0 else "."), "Se desliza sobre el tubo telescópico."),
          [f"pistonBarra{i}", f"taponPiston{i}"], F, (s,), DIR, sujeta="1 tornillo allen M10", tapa=[f"{c}{i}" for c in ("pistonBarra", "aroPiston", "resortePiston", "taponPiston", "bujeBarra")])
    dentro("cobreBarra", "Arandela de cobre", "cobre", 27.2, ("Aro de cobre.", "Sella el tornillo de abajo de la botella.", "Va en el fondo de la botella."), ["botella"])
    dentro("arandelaBarra", "Arandela del retén", "arandela", 55, ("Aro plano de acero.", "Apoya el retén de aceite.", "Va debajo del retén."), ["botella", "bujeBarra"])
    dentro("retenBarra", "Retén de aceite", "reten", 55.25, ("Aro de hule con labio doble.", "Evita que se fugue el aceite.", "Entra a presión en la botella."), ["arandelaBarra"])
    dentro("anilloBarra", "Anillo retenedor", "anillo", 56.5, ("Aro de alambre.", "Traba el retén para que la presión no lo saque.", "Va en una ranura, encima del retén."), ["retenBarra"])
    dentro("polvoBarra", "Guardapolvo", "guardapolvo", 56.7, ("Tapa de hule.", "Impide que la tierra llegue al retén.", "Cubre la boca de la botella."), ["anilloBarra"], tapa=[f"arandelaBarra{i}", f"retenBarra{i}", f"anilloBarra{i}"])
    dentro("protectorBarra", "Protector de la barra", "protector", 54.4, ("Aro de plástico negro.", "Protege el guardapolvo de las piedras.", "Va por fuera, en la boca de la botella."), ["polvoBarra"], tapa=[f"polvoBarra{i}"])
S = "Dirección"
pieza("horquillaSup", "Horquilla superior", "aHorquillaSup", S, ("Placa de aluminio negra.", "Une por arriba los tubos telescópicos y la espiga.", "Va encima de todo el conjunto."), ["barra1", "barra2", "contratuerca", "soporteFarola"], F, (), DIR, sujeta="2 tornillos M8", tapa=["polvoSup", "contratuerca"])
pieza("arandelaEsp2", "Arandela de la espiga", "hArandelaY", S, ("Disco de acero.", "Reparte la presión de la tuerca.", "Va sobre la horquilla superior."), ["horquillaSup"], F, (2, 1.32, 0.22), DIR, (0, 101.25, 0))
pieza("tuercaEsp", "Tuerca de la espiga", "aTuercaEspiga", S, ("Tuerca grande negra.", "Aprieta la horquilla superior contra la espiga.", "Va en el centro de la horquilla."), ["arandelaEsp2"], F, (), DIR, (0, 101.5, 0))
pieza("taponEspiga", "Tapón de la espiga", "hTaponPerno", S, ("Tapón de hule.", "Evita que entre agua a la espiga.", "Va en la punta de la espiga."), ["tuercaEsp"], F, marco=DIR, pos=(0, 103.2, 0))
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"oringBarra{i}", f"O-ring del buje tapón {i}", "anilloO", "Suspensión delantera", ("Aro de hule.", "Sella la tapa del tubo telescópico.", "Va en la rosca de la tapa."), [f"barra{i}", "horquillaSup"], F, (1.55, 0.13), DIR, (X, 101.6, s * Z), tipo="oringBarra", cantidad=2)
    pieza(f"bujeTapon{i}", f"Buje tapón {i}", "aEnBarra", "Suspensión delantera", ("Tapa con rosca.", "Cierra el tubo y aprieta el resorte.", "Va en la punta de arriba del tubo telescópico."), [f"oringBarra{i}", f"resorteBarra{i}"], F, ("tapa",), DIR, (X, 101.7, s * Z), tipo="bujeTapon", cantidad=2)

# ---------- Manubrio ----------
S = "Manubrio"
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"manubrio{i}", f"Manubrio {l}", "aMediaBarra", S, ("Media barra de aluminio y acero, tipo deportivo.", "Con ella se dirige la moto y sostiene los mandos.", f"Abraza el tubo telescópico {l}, sobre la horquilla superior."), ["horquillaSup", f"barra{i}"], F, (s,), DIR, sujeta="1 tornillo allen M8")
    pieza(f"tuboPesa{i}", f"Tubo del balanceador {l}", "aTuboPesa", S, ("Tubo macizo de acero.", "Da peso a la punta del manubrio.", "Va dentro del manubrio."), [f"manubrio{i}"], F, (s,), DIR, tipo=f"tuboPesa{i}", cantidad=2)
    pieza(f"cauchoPesa{i}", f"Caucho del balanceador {l}", "aCauchoPesa", S, (CAUCHO, "Absorbe la vibración del tubo.", "Rodea el tubo del balanceador."), [f"tuboPesa{i}"], F, (s,), DIR, tipo=f"cauchoPesa{i}", cantidad=2)
    pieza(f"manilar{i}", f"Manilar {l}" + (" (acelerador)" if s > 0 else ""), "aPuno", S, ("Puño de hule con relieve.", "Al girarlo, abre el paso de la mezcla al motor." if s > 0 else "Da agarre a la mano izquierda.", f"Va en el manubrio {l}."), [f"manubrio{i}", f"cauchoPesa{i}"], F, (s,), DIR, tapa=[f"tuboPesa{i}", f"cauchoPesa{i}"])
    pieza(f"bujeTope{i}", f"Buje tope {l}", "aBujeTope", S, (BUJE, "Separa el manilar del balanceador.", "Va en la punta del manubrio."), [f"manilar{i}"], F, (s,), DIR, tipo=f"bujeTope{i}", cantidad=2)
    pieza(f"balanceadorM{i}", f"Balanceador {l}", "aPesaManubrio", S, ("Pieza maciza de acero.", "Reduce la vibración en las manos.", "Va en la punta del manubrio."), [f"bujeTope{i}"], F, (s,), DIR, tipo=f"balanceadorM{i}", cantidad=2, sujeta="1 tornillo M6")
pieza("comandoDer", "Comando derecho", "aComando", S, ("Caja de plástico con botones.", "Arranca y apaga el motor.", "Va junto al acelerador."), ["manubrio1"], EF, (1,), DIR, sujeta="2 tornillos")
pieza("comandoIzq", "Comando izquierdo", "aComando", S, ("Caja de plástico con botones.", "Maneja la luz alta y baja, las direccionales, el pito y la luz de paso.", "Va junto al manilar izquierdo."), ["manubrio2"], EF, (-1,), DIR, sujeta="2 tornillos")
pieza("soporteLeva", "Soporte de la leva de clutch", "aBaseLeva", S, ("Abrazadera de aluminio.", "Sostiene la leva, el cable y el espejo.", "Se aprieta en el manubrio izquierdo."), ["manubrio2"], F, (), DIR, sujeta="1 tornillo M6")
pieza("levaMano", "Leva de clutch", "aLeva", S, ("Palanca de aluminio.", "Desconecta el motor de la caja para arrancar y cambiar de velocidad.", "Se articula en su soporte."), ["soporteLeva"], F, (-1,), DIR, sujeta="1 tornillo con tuerca")
pieza("swicheClutch", "Swiche del clutch", "aSwicheClutch", S, ("Botón pequeño.", "Solo deja arrancar con velocidad puesta si la leva está apretada.", "Va en el soporte de la leva."), ["soporteLeva"], EF, (), DIR)
S = "Espejos"
for i, (s, l, _) in enumerate(LADOS, 1):
    pieza(f"espejo{i}", f"Espejo {l}", "aEspejo", S, ("Espejo angular de plástico negro.", "Permite ver el tráfico de atrás.", f"Se enrosca en el lado {l} del manubrio."), ["bombaDel" if s > 0 else "soporteLeva"], F, (s,), DIR, sujeta="1 tuerca")

# ---------- Freno delantero ----------
S = "Freno delantero"
pieza("bombaDel", "Bomba del freno delantero", "aBombaFreno", S, ("Cilindro de aluminio con depósito.", "Convierte la fuerza de la mano en presión de líquido.", "Va en el manubrio derecho."), ["manubrio1"], F, ("cuerpo",), DIR)
for clave, nombre, parte, info, apoyo in (
        ("abrazaBomba", "Abrazadera de la bomba", "abrazadera", ("Media luna de aluminio.", "Aprieta la bomba al manubrio.", "Va detrás del manubrio."), "bombaDel"),
        ("resorteBD", "Resorte de la bomba", "resorte", ("Resorte corto.", "Regresa el pistón al soltar la leva.", "Va en el fondo de la bomba."), "bombaDel"),
        ("pistonBD", "Pistón de la bomba", "piston", ("Pistón con copas de hule.", "Empuja el líquido hacia el freno.", "Va dentro de la bomba."), "resorteBD"),
        ("polvoBD", "Guardapolvo de la bomba", "guardapolvo", ("Funda de hule.", "No deja entrar polvo.", "Va en la punta del pistón."), "pistonBD"),
        ("diafragmaD", "Diafragma del depósito", "diafragma", ("Lámina de hule.", "Separa el líquido del aire.", "Va dentro del depósito."), "bombaDel"),
        ("platinaDiafD", "Platina del diafragma", "platina", ("Lámina de plástico.", "Aprieta el diafragma.", "Va sobre el diafragma."), "diafragmaD"),
        ("tapaBombaDel", "Tapa del depósito", "tapa", ("Tapa de aluminio.", "Cierra el depósito de líquido de frenos.", "Va arriba de la bomba."), "platinaDiafD")):
    pieza(clave, nombre, "aBombaFreno", S, info, [apoyo], F, (parte,), DIR, sujeta="2 tornillos" if parte in ("tapa", "abrazadera") else None, tapa=["diafragmaD", "platinaDiafD"] if parte == "tapa" else ())
pieza("swicheStopD", "Swiche del stop delantero", "aBombaFreno", S, ("Botón pequeño.", "Enciende la luz de freno al apretar la leva.", "Va debajo de la bomba."), ["bombaDel"], EF, ("swiche",), DIR, sujeta="1 tornillo")
pieza("levaFreno", "Leva del freno delantero", "aLeva", S, ("Palanca de aluminio.", "Al apretarla frena la rueda delantera.", "Se articula en la bomba."), ["bombaDel", "polvoBD"], F, (1,), DIR, sujeta="1 tornillo con tuerca")

# ---------- Rueda delantera ----------
S = "Rueda delantera"
pieza("rinDel", "Rin delantero de aluminio (17 pulgadas)", "aRin", S, ("Rueda negra de aluminio con brazos delgados y un filete de color.", "Sostiene la llanta y el disco de freno.", "Gira sobre el eje, entre las dos botellas."), ["botella1", "botella2"], F, (True,), pos=RUEDA)
pieza("valvulaDel", "Válvula de la llanta delantera", "hValvulaLlanta", S, ("Boquilla de hule con válvula.", "Por ella se infla la llanta.", "Va en el aro del rin."), ["rinDel"], F, (20.1,), pos=RUEDA, giro=(0, 0, 126))
pieza("llantaDel", "Llanta delantera 90/90-17 sin neumático", "hLlanta", S, ("Cubierta de hule. No usa neumático: el aire queda entre la llanta y el rin.", "Agarra el camino y da dirección a la moto.", "Se monta en el rin."), ["rinDel", "valvulaDel"], F, (29.7, 9, 21.6), pos=RUEDA)
serie(2, "rodDel", "Rodamiento delantero (6302)", "rodamiento", S, ("Rodamiento de bolas de 15×42×13 mm.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["rinDel"], F, args=lambda i: (2.1, 0.76, 1.3), pos=lambda i: eje((3.1, -4.4)[i]))
pieza("bujeIntD", "Buje interno del rin", "hAnillo", S, ("Tubo de acero.", "Mantiene la distancia entre los rodamientos.", "Va dentro de la maza."), ["rodDel1"], F, ("acero", 1.1, 0.76, 6.2), pos=eje(-3.1))
for i, (z, zc, l) in enumerate(((4.4, 4.9, "derecho"), (-4.8, -6.8, "izquierdo")), 1):
    pieza(f"polvoDel{i}", f"Guardapolvo {l} de la rueda", "reten", S, (TAPON, "Protege el rodamiento del agua.", "Va en la maza."), [f"rodDel{i}"], F, (2.1, 1.2, 0.4), pos=eje(z), tipo="polvoDel", cantidad=2)
    pieza(f"bujeDel{i}", f"Buje {l} del eje", "hAnillo", S, (BUJE, "Separa la rueda de la botella.", "Va en el eje."), [f"polvoDel{i}"], F, ("aceroPulido", 1.2, 0.76, 1.9), pos=eje(zc), tipo="bujeDel", cantidad=2)
pieza("discoDel", "Disco delantero de 270 mm", "aDisco", "Freno delantero", ("Disco de acero con borde de pétalos y agujeros.", "Las pastillas lo aprietan para detener la rueda. Los pétalos lo enfrían y limpian.", "Se atornilla al lado derecho del rin."), ["rinDel"], F, (True,), pos=RUEDA, sujeta="5 tornillos M8")
pieza("ejeDel", "Eje delantero (15×250)", "hEje", S, ("Perno grueso de acero.", "Es el centro donde gira la rueda.", "Atraviesa las dos botellas y la maza."), ["rinDel", "bujeDel1", "bujeDel2"], F, (23.4, 0.74), pos=eje(0))
pieza("tuercaDel", "Tuerca del eje delantero", "hTuercaRueda", S, ("Tuerca de seguridad.", "Fija la rueda sin aflojarse.", "Va en la punta izquierda del eje."), ["ejeDel"], F, (1.25, 0.75, 1), pos=eje(-11.7), giro=(0, 0, 0))

# ---------- Mordaza delantera ----------
S = "Freno delantero"
G = 58
MD, GD = (round(X - 9.6, 2), 38.6, 5.52), (0, 0, G)


def md(x, y, z):
    a = radians(G)
    return (round(MD[0] + x * cos(a) - y * sin(a), 3), round(MD[1] + x * sin(a) + y * cos(a), 3), round(MD[2] + z, 3))


pieza("soporteMordD", "Soporte de la mordaza delantera", "hSoporteMordaza", S, ("Placa de acero con dos guías.", "Sostiene la mordaza y la deja deslizarse.", "Se atornilla a la botella derecha."), ["botella1", "discoDel"], F, (2,), DIR, MD, GD, sujeta="2 tornillos M8")
pieza("pastillasD", "Pastillas delanteras (juego)", "hPastillas", S, ("Dos placas con material de fricción.", "Rozan el disco para detener la rueda. Se cambian al gastarse.", "Van dentro de la mordaza."), ["soporteMordD"], F, (2,), DIR, MD, GD)
pieza("resortePastD", "Resorte de las pastillas", "hResortePastilla", S, ("Lámina doblada.", "Evita que las pastillas suenen.", "Va arriba de las pastillas."), ["pastillasD"], F, (6,), DIR, md(0, 1.9, 0), GD)
for i, x in enumerate((1.7, -1.7), 1):
    pieza(f"pistonD{i}", f"Pistón de la mordaza {i}", "hPistonFreno", S, ("Vaso de acero.", "El líquido lo empuja y él empuja la pastilla.", "Va dentro de la mordaza."), ["pastillasD"], F, (), DIR, md(x, 0, 1.5), GD, tipo="pistonD", cantidad=2)
    pieza(f"retenD{i}", f"Retén del pistón {i}", "hSello", S, ("Aro de hule.", "Evita la fuga de líquido y regresa el pistón.", "Va en una ranura de la mordaza."), [f"pistonD{i}"], F, (1.6, 0.15), DIR, md(x, 0, 2.2), GD, tipo="retenD", cantidad=2)
    pieza(f"polvoD{i}", f"Guardapolvo del pistón {i}", "hSello", S, ("Aro de hule.", "No deja entrar polvo al cilindro.", "Va en la boca del cilindro."), [f"pistonD{i}"], F, (1.6, 0.1), DIR, md(x, 0, 1.7), GD, tipo="polvoD", cantidad=2)
pieza("mordazaD", "Mordaza delantera (caliper)", "hMordaza", S, ("Pinza de aluminio negro con dos pistones.", "Aprieta las pastillas contra el disco.", "Se desliza en su soporte."), ["soporteMordD", "pastillasD", "resortePastD", "retenD1", "retenD2", "polvoD1", "polvoD2"], F, (2,), DIR, MD, GD, tapa=[f"{c}{i}" for c in ("pistonD", "retenD", "polvoD") for i in (1, 2)])
pieza("pasadorPastD", "Pasador de las pastillas", "hPerno", S, ("Barra de acero con rosca.", "Cuelga las pastillas.", "Atraviesa la mordaza."), ["mordazaD"], F, (5.6, 0.24), DIR, md(0, 1.9, 1.2), GD)
for i, x in enumerate((5.2, -5.2), 1):
    pieza(f"guiaMordD{i}", f"Pin guía de la mordaza {i}", "hPerno", S, ("Perno liso.", "La mordaza se desliza sobre él.", "Va en el soporte de la mordaza."), ["soporteMordD"], F, (3.6, 0.34), DIR, md(x, 0.6, 2.9), GD, tipo="guiaMordD", cantidad=2)
    pieza(f"fuelleD{i}", f"Guardapolvo del pin guía {i}", "hFuelle", S, ("Fuelle de hule.", "Protege la grasa de la guía.", "Va entre la mordaza y su soporte."), [f"guiaMordD{i}"], F, (0.72, 0.9), DIR, md(x, 0.6, 0.6), GD, tipo="fuelleD", cantidad=2)
pieza("purgadorD", "Purgador delantero", "hPurgador", S, ("Tornillo hueco.", "Se abre para sacar el aire del líquido.", "Va en lo alto de la mordaza."), ["mordazaD"], F, (), DIR, md(3, 3.6, 3), GD)
pieza("tapaPurgaD", "Tapón del purgador delantero", "hTaponPurga", S, ("Capucha de hule.", "No deja entrar suciedad.", "Cubre el purgador."), ["purgadorD"], F, (), DIR, md(3, 5.2, 3), GD)
PO = (d(-0.4, 109, 13.2), d(X - 5.6, 45.4, 9.2))
cable("mangFreno", "Manguera del freno delantero", "manguera", S, [PO[0], d(5, 107, 11.6), d(9.6, 98, 9.8), d(9.4, 82, 9), d(8.6, 66, 11.4), d(3, 56, 13), d(-1, 50, 12), PO[1]],
      ("Manguera reforzada.", "Lleva la presión de la bomba a la mordaza.", "Baja del manubrio a la rueda delantera."), ["bombaDel", "mordazaD"], F, rollo=(12, 1.8, 11))
serie(2, "tornilloHueco", "Tornillo hueco de la manguera", "hPerno", S, ("Perno con un agujero por dentro.", "Une la manguera y deja pasar el líquido.", "Va en cada punta de la manguera."), ["mangFreno"], F, args=lambda i: (1.8, 0.38), pos=lambda i: PO[i], giro=lambda i: (0, 180 if i == 0 else 0, 0))
serie(4, "cobreD", "Arandela de cobre del freno", "arandela", S, ("Aro de cobre.", "Sella la unión de la manguera.", "Va a cada lado del conector."), ["mangFreno"], F, args=lambda i: (0.72, 0.4, 0.12, "cobre"), pos=lambda i: (PO[i // 2][0], PO[i // 2][1], round(PO[i // 2][2] - 0.35 + 0.7 * (i % 2), 2)))
pieza("guiaMangD", "Guía de la manguera", "hGrapaCable", S, ("Grapa de acero.", "Guía la manguera junto a la suspensión.", "Va en la botella derecha."), ["botella1"], F, (), DIR, (X - 2.6, 49.4, 11.4), (90, 0, 180), sujeta="1 tornillo")

# ---------- Guardabarros delantero ----------
S = "Guardabarros delantero"
pieza("soporteGuarda", "Platina soporte del guardabarros", "aSoporteGuarda", S, ("Arco de acero.", "Une las dos botellas y sostiene el guardabarros.", "Se atornilla por dentro de las botellas."), ["botella1", "botella2"], F, (), DIR, sujeta="4 tornillos M6")
serie(4, "bujeGuarda", "Buje del guardabarros", "hAnillo", S, (BUJE, "Impide que el tornillo aplaste el plástico.", "Va en cada tornillo del guardabarros."), ["soporteGuarda"], F, args=lambda i: ("zinc", 0.6, 0.38, 0.6), marco=DIR, pos=lambda i: (X - 0.8, (46, 52)[i % 2], (6.2, -6.8)[i // 2]))
pieza("guardaDel", "Guardabarros delantero", "aGuardaDelantero", S, ("Lámina del color de la moto que termina en punta.", "Evita que la rueda lance agua y lodo.", "Va encima de la rueda delantera."), ["soporteGuarda"], F, (), DIR, sujeta="4 tornillos M6")
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"compGuarda{i}", f"Complemento {l} del guardabarros", "aComplementoGuarda", S, ("Panel de plástico del color de la moto.", "Cierra el costado y une el guardabarros con la botella.", f"Va del lado {l}."), ["guardaDel"], F, (s,), DIR, sujeta="2 tornillos")
pieza("calcaGuarda", "Calcomanía del guardabarros", "aCalcaGuarda", "Calcomanías", ("Lámina adhesiva con el emblema de TVS Racing.", "Da los colores de la versión Racing.", "Va en la punta del guardabarros."), ["guardaDel"], F, (), DIR)

# ---------- Farola ----------
S = "Farola"
pieza("soporteFarola", "Soporte de la farola", "aSoporteFarola", S, ("Estructura de tubo de acero.", "Sostiene la farola, el velocímetro y las cubiertas.", "Se atornilla a las horquillas de la dirección."), ["espiga"], EF, (), DIR, sujeta="4 tornillos M6")
serie(2, "antiFarola", "Antivibrante de la farola", "hAnillo", S, (CAUCHO, "Quita la vibración para que la luz no tiemble.", "Va en los puntos de fijación."), ["soporteFarola"], EF, args=lambda i: ("hule", 0.9, 0.5, 0.7), marco=DIR, pos=lambda i: (X + 9, 90, (7.4, -8.1)[i]))
pieza("cajaFarola", "Carcasa de la farola", "aFarola", S, ("Copa de plástico negro.", "Protege la óptica por detrás y recibe el bombillo.", "Se atornilla a su soporte."), ["antiFarola1", "antiFarola2"], EF, ("caja",), DIR, sujeta="4 tornillos")
pieza("farola", "Farola", "aFarola", S, ("Óptica con reflector y mica transparente. A los lados lleva dos guías de luz.", "Alumbra el camino con luz alta y baja.", "Va al frente de la carcasa."), ["cajaFarola"], EF, ("optica",), DIR)
pieza("bombilloFarola", "Bombillo H4 de 60/55 W", "aBombilloH4", S, ("Bombillo halógeno de dos filamentos.", "Uno da la luz baja y el otro la alta.", "Entra por detrás de la farola."), ["farola"], EF, pos=(52.8, 79.4, 0), giro=(0, 0, 17), sujeta="1 abrazadera")
pieza("abrazaFarola", "Abrazadera del bombillo", "aFarola", S, ("Alambre de acero.", "Aprieta el bombillo en su lugar.", "Va detrás de la carcasa."), ["cajaFarola", "bombilloFarola"], EF, ("abrazadera",), DIR)
pieza("compFarola", "Complemento de la farola", "aComplementoFarola", S, ("Panel de plástico.", "Cierra la farola por debajo.", "Va debajo de la óptica."), ["cajaFarola"], F, (), DIR, sujeta="2 tornillos")
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"posicion{i}", f"Luz de posición {lf}", "aPosicion", S, ("Luz pequeña alargada.", "Hace visible la moto aunque la farola esté apagada.", "Va arriba de la farola."), ["farola"], EF, (s,), DIR)
    pieza(f"cubFarola{i}", f"Cubierta {lf} de la farola", "aCubiertaFarola", S, ("Panel de plástico negro mate.", "Da forma al frente y cubre los cables.", f"Va del lado {l} de la farola."), ["soporteFarola", "farola", f"platinaDir{i}"], F, (s,), DIR, sujeta="3 tornillos")
    pieza(f"calcaFarola{i}", f"Calcomanía {lf} del frente", "aCalcaFarola", "Calcomanías", ("Franjas adhesivas rojas y grises.", "Da los colores de la versión Racing.", "Va en la cubierta de la farola."), [f"cubFarola{i}"], F, (s,), DIR)
    pieza(f"platinaDir{i}", f"Platina de la direccional {lf}", "aPlatinaDir", "Direccionales", ("Placa de acero.", "Refuerza el punto donde va la direccional.", "Va por dentro de la cubierta."), ["soporteFarola"], EF, (s,), DIR, tipo="platinaDir", cantidad=2)
pieza("cubFrente", "Cubierta central frontal", "aCubiertaFrente", S, ("Panel de plástico negro brillante.", "Une las dos cubiertas por arriba.", "Va entre la farola y la cúpula."), ["cubFarola1", "cubFarola2"], F, (), DIR, sujeta="2 tornillos")
S = "Velocímetro"
for clave, nombre, parte, info, apoyos in (
        ("soporteVel", "Soporte del velocímetro", "soporte", ("Placa de acero.", "Sostiene el velocímetro.", "Se atornilla al soporte de la farola."), ["soporteFarola"]),
        ("velocimetro", "Velocímetro digital", "caja", ("Tablero con pantalla de cristal líquido.", "Muestra velocidad, vueltas del motor, velocidad puesta, gasolina, hora y tiempos de vuelta.", "Va delante del manubrio."), ["soporteVel", "antiVelA1", "antiVelA2", "antiVelA3"]),
        ("visorVel", "Visor del velocímetro", "visor", ("Lámina transparente.", "Protege la pantalla del agua.", "Va encima del velocímetro."), ["velocimetro"]),
        ("cubVel", "Cubierta del velocímetro", "cubierta", ("Marco de plástico.", "Aprieta el visor.", "Rodea la pantalla."), ["visorVel"]),
        ("soporteCupula", "Soporte de la cúpula", "soporteVisor", ("Panel de plástico.", "Sostiene la cúpula y tapa los cables.", "Va delante del velocímetro."), ["soporteVel"])):
    pieza(clave, nombre, "aReloj", S, info, apoyos, EF if parte == "caja" else F, (parte,), DIR, sujeta={"soporte": "2 tornillos", "caja": "3 tuercas", "cubierta": "4 tornillos"}.get(parte))
VEL = (43.2, 99.2)


def tablero(x, y, z):
    a = radians(34)
    p, q = VEL[0] + x * cos(a) - y * sin(a), VEL[1] + x * sin(a) + y * cos(a)
    return (round(p, 2), round(q, 2), z)


serie(3, "antiVelA", "Antivibrante del velocímetro", "hAnillo", S, (CAUCHO, "Quita la vibración para leer bien.", "Va entre el velocímetro y su soporte."), ["soporteVel"], F, args=lambda i: ("hule", 0.8, 0.35, 0.9, "y"), pos=lambda i: tablero((1.8, 1.8, -2)[i], -4.5, (4.6, -4.6, 0)[i]), giro=lambda i: (0, 0, 34))
serie(3, "antiVelB", "Antivibrante inferior del velocímetro", "hAnillo", S, (CAUCHO, "Aísla el tornillo de su soporte.", "Va debajo del soporte."), ["soporteVel"], F, args=lambda i: ("hule", 0.8, 0.35, 0.6, "y"), pos=lambda i: tablero((1.8, 1.8, -2)[i], -5.7, (4.6, -4.6, 0)[i]), giro=lambda i: (0, 0, 34))
serie(2, "platinaVel", "Platina del velocímetro", "hPlaquita", S, ("Placa pequeña de acero.", "Refuerza el soporte.", "Va a cada lado del soporte."), ["soporteVel"], F, args=lambda i: (3, 1.4), pos=lambda i: tablero(2.4, -6.6, (7, -7)[i]))
pieza("cupula", "Cúpula", "aCupula", S, ("Parabrisas corto de plástico ahumado.", "Desvía el viento del pecho.", "Va arriba de la farola."), ["cubFrente", "soporteCupula"], F, (), DIR, sujeta="4 tornillos con hule")
S = "Llave y cables"
pieza("swicheEnc", "Swiche de encendido", "aSwicheEncendido", S, ("Cerradura eléctrica con seguro de manubrio.", "Conecta la electricidad, la corta y traba la dirección.", "Va delante de la horquilla superior."), ["horquillaSup"], EF, (), DIR, (4.8, 101.6, 0), sujeta="2 tornillos de seguridad")
pieza("llaves", "Llaves (2)", "hLlaves", S, ("Dos llaves iguales; aquí se dibuja una.", "Abren el encendido, el tanque y el sillín.", "Entra en el swiche de encendido."), ["swicheEnc"], F, (), DIR, (4.8, 102.6, 0), giro=(0, 90, 0))
cable("cableAcel", "Cable del acelerador", "control", S, [d(-0.4, 108.4, 18.4), d(4, 107, 12), d(7.6, 98, 5), (38, 84, 5), (20, 76, 5), (2, 71, 4.6), (-5, 66, 3.6)], ("Cable de acero con funda.", "Abre el carburador al girar el manilar derecho.", "Va del manilar derecho al carburador."), ["manilar1", "carburador", "motorArmado"], ("frontal", "chasis"), rollo=(13, 1.8, 12))
cable("cableClutch", "Cable del clutch", "control", S, [d(0, 108.6, -14.4), d(5, 106.6, -11), d(7.6, 96, -5), (38, 82, -4.4), (30, 70, 2), (22, 58, 8), (8, 50, 10), (-2, 48, 9.6)], ("Cable de acero con funda.", "Suelta el clutch al apretar la leva izquierda.", "Va de la leva izquierda a la cubierta clutch."), ["levaMano", "levaClutch", "motorArmado"], ("frontal", "chasis"), rollo=(14, 1.8, 13))
