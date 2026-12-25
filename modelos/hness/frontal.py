"""Direccion, horquilla, rueda y freno delanteros, manubrio, mandos, faro y tablero."""
from math import cos, radians, sin

from ._moto import cable, en_direccion as d, pieza, serie

F, EF, DIR = "frontal", ("frontal", "electrico"), "hDir"
RUEDA = (72.1, 33.1, 0)
X, Z = 4.64, 9.6
DER_IZQ = ((1, "derecho", "derecha"), (-1, "izquierdo", "izquierda"))


def eje(z):
    return (72.1, 33.1, z)


# ---------- Direccion ----------
S = "Dirección"
AZERO = "Aro de acero endurecido con un canal curvo."
pieza("pistaInfCuadro", "Pista inferior del cuadro", "hPistaY", S, (AZERO, "Es el camino por donde ruedan las bolas de abajo.", "Entra a presión abajo del tubo de dirección."), ["cuadro"], F, (2.85, 2.05), DIR, (0, 86.2, 0), (180, 0, 0))
pieza("pistaSupCuadro", "Pista superior del cuadro", "hPistaY", S, (AZERO, "Es el camino por donde ruedan las bolas de arriba.", "Entra a presión arriba del tubo de dirección."), ["cuadro"], F, (2.85, 2.05), DIR, (0, 100, 0))
pieza("puenteInf", "Puente inferior con eje de dirección", "hPuenteInferior", S, ("Pieza de acero con un tubo vertical.", "Une las dos barras de la horquilla y gira dentro del cuadro.", "Su eje entra por debajo del tubo de dirección."), ["cuadro"], F, (), DIR, sujeta="4 pernos con brida")
pieza("retenDir", "Guardapolvo inferior", "hAnillo", S, ("Aro de hule.", "Protege las bolas de abajo del lodo.", "Va en la base del eje."), ["puenteInf"], F, ("hule", 3, 1.72, 0.4, "y"), DIR, (0, 84.2, 0))
pieza("pistaInfEje", "Pista del puente inferior", "hPistaY", S, (AZERO, "Forma el rodamiento de abajo junto con las bolas.", "Va en la base del eje."), ["puenteInf"], F, (2.6, 1.42), DIR, (0, 84.6, 0))
pieza("bolasInf", "Bolas de acero inferiores (23)", "hBolas", S, ("Juego de bolas de acero.", "Dejan que el manubrio gire suave.", "Van entre las dos pistas de abajo."), ["pistaInfEje", "pistaInfCuadro"], F, (23,), DIR, (0, 85.4, 0))
pieza("bolasSup", "Bolas de acero superiores (23)", "hBolas", S, ("Juego de bolas de acero.", "Dejan que el manubrio gire suave.", "Van entre las dos pistas de arriba."), ["puenteInf", "pistaSupCuadro"], F, (23,), DIR, (0, 101.1, 0))
pieza("pistaSupEje", "Pista superior del eje", "hPistaY", S, (AZERO, "Cierra el rodamiento de arriba.", "Va sobre las bolas."), ["bolasSup"], F, (2.6, 1.42), DIR, (0, 101.9, 0), (180, 0, 0))
pieza("tapaPolvo", "Guardapolvo superior", "hAnillo", S, ("Aro de hule y lámina.", "Protege las bolas de arriba.", "Va sobre la pista superior."), ["pistaSupEje"], F, ("hule", 3.2, 1.42, 0.3, "y"), DIR, (0, 101.95, 0))
pieza("tuercaAjuste", "Tuerca de ajuste de la dirección", "tuercaDireccion", S, ("Tuerca redonda con ranuras.", "Ajusta la dirección para que no tenga juego.", "Se enrosca en el eje."), ["tapaPolvo"], F, (), DIR, (0, 102.3, 0))
pieza("seguroDir", "Arandela de seguridad", "hSeguroDir", S, ("Arandela con pestañas que se doblan.", "Traba las dos tuercas.", "Va entre las dos tuercas."), ["tuercaAjuste"], F, (), DIR, (0, 103.02, 0))
pieza("tuercaB", "Contratuerca de la dirección", "tuercaDireccion", S, ("Tuerca redonda con ranuras.", "Impide que la tuerca de ajuste se mueva.", "Va encima de la arandela."), ["seguroDir"], F, (), DIR, (0, 103.16, 0))

# ---------- Horquilla ----------
S = "Horquilla"
for i, (s, lado, lado_f) in enumerate(DER_IZQ, 1):
    def dentro(clave, nombre, que, y, info, apoyos, giro=(0, 0, 0), nombre_j=i, z=s * Z, cantidad=2, **kw):
        pieza(f"{clave}{nombre_j}", f"{nombre} ({lado_f})", "hEnBarra", S, info, [a if a in ("puenteInf", "puenteSup") else f"{a}{nombre_j}" for a in apoyos], F, (que,), DIR, (X, y, z), giro, tipo=clave, cantidad=cantidad, **kw)
    pieza(f"barra{i}", f"Barra interior {lado_f}", "hBarra", S, ("Tubo de acero cromado de 41 mm de grueso.", "Se desliza dentro de la botella para absorber los golpes: 120 mm de recorrido.", "Se aprieta en los dos puentes."), ["puenteInf"], F, (s,), DIR, tipo="barra", cantidad=2)
    dentro("bujeGuia", "Buje guía", "guia", 63, ("Aro partido con forro de teflón.", "Guía la barra dentro de la botella.", "Va en la boca de la botella."), ["barra"])
    dentro("bujeDesl", "Buje deslizante", "deslizante", 45.4, ("Aro partido con forro de teflón.", "Reduce el roce de la barra.", "Va en la punta de la barra."), ["barra"])
    dentro("aroPiston", "Anillo del pistón", "aro", 48.8, ("Aro delgado.", "Obliga al aceite a pasar por los agujeros.", "Va en la cabeza del tubo interior."), ["cilindroH"])
    dentro("cilindroH", "Tubo del amortiguador", "cilindro", 33, ("Tubo perforado.", "El aceite pasa por sus agujeros y frena el movimiento.", "Va dentro de la barra."), ["barra"])
    dentro("resorteReb", "Resorte de rebote", "rebote", 52.6, ("Resorte corto.", "Suaviza el tope cuando la horquilla se estira.", "Va en el tubo del amortiguador."), ["cilindroH"])
    dentro("topeAceite", "Tope de aceite", "tope", 32.2, ("Cono de aluminio.", "Frena el final del recorrido con un colchón de aceite.", "Va en el fondo de la botella."), ["cilindroH"])
    dentro("resorteH", "Resorte de la horquilla", "resorte", 56.4, ("Resorte largo de acero.", "Sostiene el peso del frente y absorbe los baches.", "Va dentro de la barra."), ["cilindroH", "resorteReb"])
    dentro("collarH", "Separador del resorte", "collar", 92.4, ("Tubo de acero.", "Aprieta el resorte a la medida correcta.", "Va encima del resorte."), ["resorteH"])
    pieza(f"botella{i}", f"Botella {lado_f}", "hBotella", S, ("Tubo exterior de aluminio, pintado de negro.", "Guarda el aceite y sostiene el eje de la rueda" + (" y la mordaza del freno." if s > 0 else "."), "Se desliza sobre la barra."),
          [f"cilindroH{i}", f"topeAceite{i}", f"bujeDesl{i}"], F, (s,), DIR, sujeta="1 tornillo hexagonal con arandela", tapa=[f"cilindroH{i}", f"topeAceite{i}", f"bujeDesl{i}", f"bujeGuia{i}", f"resorteReb{i}", f"aroPiston{i}"])
    dentro("respaldo", "Aro de respaldo", "respaldo", 65, ("Arandela de acero.", "Apoya el retén de aceite.", "Va debajo del retén."), ["botella", "bujeGuia"])
    dentro("retenH", "Retén de aceite", "reten", 65.3, ("Aro de hule con labio doble.", "Evita que se fugue el aceite.", "Entra a presión en la botella."), ["respaldo"])
    dentro("seguroH", "Seguro del retén", "seguro", 66.5, ("Aro de alambre.", "Traba el retén para que la presión no lo saque.", "Va en una ranura, encima del retén."), ["retenH"])
    dentro("polvoH", "Guardapolvo", "guardapolvo", 66.7, ("Tapa de hule.", "Impide que la tierra llegue al retén.", "Cubre la boca de la botella."), ["seguroH"], tapa=[f"respaldo{i}", f"retenH{i}", f"seguroH{i}"])
for i, s in enumerate((1, -1), 1):
    pieza(f"soporteFaro{i}", f"Soporte {'derecho' if s > 0 else 'izquierdo'} del faro", "hSoporteFaro", "Faro", ("Placa negra con dos abrazaderas.", "Sostiene el faro delante de la horquilla.", "Abraza la barra, entre los dos puentes."), [f"barra{i}"], EF, (s,), DIR)
S = "Dirección"
pieza("puenteSup", "Puente superior", "hPuenteSuperior", S, ("Pieza de aluminio fundido, plateada.", "Une por arriba las barras y el eje. También sostiene el manubrio y el interruptor de la llave.", "Va encima de todo el conjunto."), ["barra1", "barra2", "tuercaB", "soporteFaro1", "soporteFaro2"], F, (), DIR, sujeta="pernos con brida",
      tapa=["tapaPolvo", "tuercaAjuste", "seguroDir", "tuercaB"])
pieza("arandelaPoste", "Arandela del poste", "hArandelaY", S, ("Disco de acero.", "Reparte la presión de la tuerca.", "Va sobre el puente superior."), ["puenteSup"], F, (2.2, 1.42, 0.25), DIR, (0, 106.6, 0))
pieza("tuercaPoste", "Tuerca del poste", "hTuercaPoste", S, ("Tuerca grande cromada.", "Aprieta el puente superior contra el eje.", "Va en el centro del puente."), ["arandelaPoste"], F, (), DIR, (0, 106.85, 0))
for i, s in enumerate((1, -1), 1):
    pieza(f"oringBarra{i}", f"Anillo O de la barra {i}", "anilloO", "Horquilla", ("Aro de hule.", "Sella la tapa de la barra.", "Va en la rosca de la tapa."), [f"barra{i}", "puenteSup"], F, (1.72, 0.14), DIR, (X, 106.4, s * Z), tipo="oringBarra", cantidad=2)
    pieza(f"tapaBarra{i}", f"Tapa de la barra {i}", "hEnBarra", "Horquilla", ("Tapa cromada con rosca y un hexágono hundido.", "Cierra la barra y aprieta el resorte.", "Va en la punta de arriba de la barra."), [f"oringBarra{i}", f"collarH{i}"], F, ("tapa",), DIR, (X, 106.5, s * Z), tipo="tapaBarra", cantidad=2)

# ---------- Manubrio ----------
S = "Manubrio"
pieza("manubrio", "Manubrio", "hManubrio", S, ("Tubo de acero cromado, alto y ancho.", "Con él se dirige la moto. Sostiene los mandos.", "Se apoya en el puente superior."), ["puenteSup"], F, (), DIR)
pieza("tapaManubrio", "Sujetador superior del manubrio", "hTapaManubrio", S, ("Pieza de aluminio plateada, con cuatro puntas redondeadas.", "Aprieta el manubrio.", "Va encima del manubrio."), ["manubrio"], F, (), DIR, sujeta="4 pernos hexagonales")
serie(4, "taponPerno", "Tapa de perno", "hTaponPerno", S, ("Tapón redondo cromado.", "Tapa la cabeza del perno para que no se llene de agua.", "Va sobre cada perno del sujetador."), ["tapaManubrio"], F, marco=DIR, pos=lambda i: ((-1.5, 2.3)[i % 2], 111.45, (5, -5)[i // 2]))
pieza("emblemaSup", "Emblema del manubrio", "hEmblemaAla", S, ("Placa cuadrada negra con el ala y el nombre de Honda.", "Es un adorno con la marca.", "Va en el centro del sujetador del manubrio."), ["tapaManubrio"], F, (), DIR, (0.4, 111.08, 0))
for i, (s, lado, lado_f) in enumerate(DER_IZQ, 1):
    pieza(f"puno{i}", f"Puño {lado}" + (" (acelerador)" if s > 0 else ""), "hPuno", S, ("Puño de hule con relieve.", "Al girarlo, abre el paso del aire al motor." if s > 0 else "Da agarre a la mano izquierda.", f"Va en el lado {lado} del manubrio."), ["manubrio"], F, (s,), DIR)
    pieza(f"pesa{i}", f"Contrapeso {lado}", "hContrapesoManubrio", S, ("Pieza maciza de acero.", "Reduce la vibración en las manos.", "Va en la punta del manubrio."), [f"puno{i}"], F, (s,), DIR, tipo=f"pesa{i}", cantidad=2, sujeta="1 tornillo")
pieza("mandoDer", "Interruptor de arranque, paro y emergencia", "hMando", S, ("Caja de plástico con botones.", "Arranca y apaga el motor. También enciende las luces de emergencia.", "Va junto al acelerador."), ["manubrio"], EF, (1,), DIR, sujeta="2 tornillos")
pieza("mandoIzq", "Interruptor de luces, direccionales y bocina", "hMando", S, ("Caja de plástico con botones.", "Maneja la luz alta y baja, las direccionales, la bocina y el menú del tablero.", "Va junto al puño izquierdo."), ["manubrio"], EF, (-1,), DIR)
pieza("tapaMando", "Tapa del interruptor izquierdo", "hTapaMando", S, ("Tapa de plástico.", "Cierra la caja de botones y la aprieta al manubrio.", "Va del lado del frente."), ["mandoIzq"], EF, (), DIR, sujeta="2 tornillos")
pieza("basePalanca", "Soporte de la palanca de embrague", "hBasePalanca", S, ("Abrazadera de aluminio.", "Sostiene la palanca, el cable y el espejo.", "Se aprieta en el lado izquierdo."), ["manubrio"], F, (), DIR, sujeta="1 perno")
pieza("palancaMano", "Palanca de embrague", "hPalanca", S, ("Palanca de aluminio.", "Desconecta el motor de la caja para arrancar y cambiar de velocidad.", "Se articula en su soporte."), ["basePalanca"], F, (-1,), DIR)
pieza("pernoPalEmb", "Perno de la palanca de embrague", "hPernoPalanca", S, ("Perno con cuello liso.", "Es la bisagra de la palanca.", "Atraviesa el soporte."), ["palancaMano"], F, (-1,), DIR, sujeta="1 tuerca")
pieza("ajusteCable", "Ajuste del cable del embrague", "hAjusteCable", S, ("Tornillo hueco con tuerca.", "Ajusta el juego de la palanca.", "Va donde el cable entra al soporte."), ["basePalanca"], F, (), DIR)
pieza("cubrePalanca", "Funda del soporte", "hCubrePalanca", S, ("Capuchón de hule.", "Protege del agua la entrada del cable.", "Cubre el soporte de la palanca."), ["palancaMano", "pernoPalEmb"], F, (), DIR)
pieza("switchEmb", "Interruptor del embrague", "hInterruptorEmbrague", S, ("Botón pequeño.", "Solo deja arrancar con velocidad puesta si la palanca está apretada.", "Va en el soporte de la palanca."), ["basePalanca"], EF, (), DIR)
serie(4, "cinta", "Banda de cables", "cintaCables", S, ("Cincho de hule.", "Sujeta los cables al manubrio.", "Van en los tramos inclinados del manubrio."), ["manubrio"], EF, marco=DIR,
      pos=lambda i: (1.2 - 0.3 * (i % 2), (113, 116.6)[i % 2], (13.8, 18.4)[i % 2] * (1 if i < 2 else -1)), giro=lambda i: ((-50, 0, 0) if i < 2 else (50, 0, 0)))
S = "Espejos"
for i, (s, lado, _) in enumerate(DER_IZQ, 1):
    base = "bombaDel" if s > 0 else "basePalanca"
    pieza(f"adaptador{i}", f"Adaptador del espejo {lado}", "hPartEspejo", S, ("Tornillo de doble rosca.", "Deja que el espejo gire sin romperse si recibe un golpe.", "Se enrosca en el soporte de la palanca."), [base], F, (s, "adaptador"), DIR, cantidad=2)
    pieza(f"tuercaEsp{i}", f"Tuerca del espejo {lado}", "hPartEspejo", S, ("Tuerca hexagonal.", "Fija el espejo en su posición.", "Va sobre el adaptador."), [f"adaptador{i}"], F, (s, "tuerca"), DIR, cantidad=2)
    pieza(f"espejo{i}", f"Espejo {lado}", "hEspejo", S, ("Espejo redondo cromado.", "Permite ver el tráfico de atrás.", f"Va en el lado {lado} del manubrio."), [f"tuercaEsp{i}"], F, (s,), DIR)
    pieza(f"gomaEsp{i}", f"Tapa de la tuerca {lado}", "hPartEspejo", S, ("Capucha de hule.", "Cubre la tuerca y la protege del óxido.", "Va en la base del espejo."), [f"espejo{i}"], F, (s, "tapa"), DIR, cantidad=2)

# ---------- Bomba del freno delantero ----------
S = "Freno delantero"
pieza("bombaDel", "Bomba del freno delantero", "hCilindroMaestro", S, ("Cilindro de aluminio con depósito.", "Convierte la fuerza de la mano en presión de líquido.", "Va en el lado derecho del manubrio."), ["manubrio"], F, ("cuerpo",), DIR)
for clave, nombre, parte, info, apoyo in (
        ("abrazaBomba", "Abrazadera de la bomba", "abrazadera", ("Media luna de aluminio.", "Aprieta la bomba al manubrio.", "Va detrás del manubrio."), "bombaDel"),
        ("pistonBD", "Juego del pistón delantero", "piston", ("Pistón con copas de hule.", "Empuja el líquido hacia el freno.", "Va dentro de la bomba."), "bombaDel"),
        ("seguroBD", "Seguro del pistón", "seguro", ("Aro elástico.", "Mantiene el pistón en su lugar.", "Va en la boca de la bomba."), "pistonBD"),
        ("fuelleBD", "Fuelle del pistón", "fuelle", ("Funda de hule.", "No deja entrar polvo.", "Va en la punta del pistón."), "seguroBD"),
        ("diafragmaD", "Diafragma del depósito", "diafragma", ("Lámina de hule.", "Separa el líquido del aire.", "Va dentro del depósito."), "bombaDel"),
        ("placaDiafD", "Placa del diafragma", "placa", ("Lámina de plástico.", "Aprieta el diafragma.", "Va sobre el diafragma."), "diafragmaD"),
        ("tapaBombaDel", "Tapa del depósito", "tapa", ("Tapa de aluminio.", "Cierra el depósito de líquido DOT 4.", "Va arriba de la bomba."), "placaDiafD"),
        ("protectorBD", "Protector de la manguera", "protector", ("Pieza de hule.", "Cubre la unión de la manguera.", "Va en la punta de la bomba."), "bombaDel")):
    pieza(clave, nombre, "hCilindroMaestro", S, info, [apoyo], F, (parte,), DIR, sujeta="2 tornillos" if parte in ("tapa", "abrazadera") else None, tapa=["diafragmaD", "placaDiafD"] if parte == "tapa" else ())
pieza("switchFrenoD", "Interruptor del freno delantero", "hCilindroMaestro", S, ("Botón pequeño.", "Enciende la luz de freno al apretar la palanca.", "Va debajo de la bomba."), ["bombaDel"], EF, ("interruptor",), DIR, sujeta="1 tornillo")
pieza("palancaFreno", "Palanca del freno delantero", "hPalanca", S, ("Palanca de aluminio.", "Al apretarla frena la rueda delantera.", "Se articula en la bomba."), ["bombaDel", "fuelleBD"], F, (1,), DIR)
pieza("pernoPalFreno", "Perno de la palanca de freno", "hPernoPalanca", S, ("Perno con cuello liso.", "Es la bisagra de la palanca.", "Atraviesa la bomba."), ["palancaFreno"], F, (1,), DIR, sujeta="1 tuerca")

# ---------- Rueda delantera ----------
S = "Rueda delantera"
pieza("rinDel", "Rin delantero de aluminio (19 × 2.50)", "hRin", S, ("Rueda negra de aluminio fundido de 14 brazos.", "Sostiene la llanta y el disco de freno.", "Gira sobre el eje, entre las dos botellas."), ["botella1", "botella2"], F, (True,), pos=RUEDA)
pieza("valvulaDel", "Válvula delantera", "hValvulaLlanta", S, ("Boquilla de hule con válvula.", "Por ella se infla la llanta.", "Va en el aro del rin."), ["rinDel"], F, (22.6,), pos=RUEDA, giro=(0, 0, 77))
pieza("llantaDel", "Llanta delantera 100/90-19 sin cámara", "hLlanta", S, ("Cubierta de hule. No usa cámara: el aire queda entre la llanta y el rin.", "Agarra el camino y da dirección a la moto.", "Se monta en el rin."), ["rinDel", "valvulaDel"], F, (33.1, 10, 24.1), pos=RUEDA)
for i, g in enumerate((30, 150, 265), 1):
    pieza(f"plomo{i}", f"Contrapeso de balanceo {i}", "hContrapeso", S, ("Plomo o acero de pocos gramos.", "Equilibra la rueda para que no vibre a velocidad.", "Va en el borde del rin; la cantidad depende de cada rueda."), ["rinDel"], F, (22, -0.9), pos=RUEDA, giro=(0, 0, g), tipo="plomo", cantidad=3)
serie(2, "rodDel", "Rodamiento delantero (6203)", "rodamiento", S, ("Rodamiento de bolas de 17×40×12 mm.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["rinDel"], F, args=lambda i: (2, 0.86, 1.2), pos=lambda i: eje((3.2, -4.4)[i]))
pieza("collarDistD", "Separador de rodamientos delantero", "hAnillo", S, ("Tubo de acero.", "Mantiene la distancia entre los rodamientos.", "Va dentro de la maza."), ["rodDel1"], F, ("acero", 1.2, 0.86, 6.4), pos=eje(-3.2))
for i, (z, zc, lado) in enumerate(((4.45, 5, "derecho"), (-4.9, -7, "izquierdo")), 1):
    pieza(f"retenDel{i}", f"Guardapolvo {lado}", "reten", S, ("Aro de hule con labio.", "Protege el rodamiento del agua.", "Va en la maza."), [f"rodDel{i}"], F, (2, 1.25, 0.45), pos=eje(z), tipo="retenDel", cantidad=2)
    pieza(f"collarDel{i}", f"Collarín lateral {lado}", "hAnillo", S, ("Tubo corto de acero.", "Separa la rueda de la botella.", "Va en el eje."), [f"retenDel{i}"], F, ("aceroPulido", 1.25, 0.86, 2), pos=eje(zc), tipo="collarDel", cantidad=2)
pieza("discoDel", "Disco delantero de 310 mm", "hDisco", "Freno delantero", ("Disco de acero inoxidable con agujeros que lo enfrían.", "Las pastillas lo aprietan para detener la rueda.", "Se atornilla al lado derecho del rin."), ["rinDel"], F, (True,), pos=RUEDA, sujeta="7 pernos de 8×24")
pieza("anilloAbsD", "Anillo del sensor delantero", "hAnilloAbs", "Frenos ABS", ("Aro de acero con ranuras.", "Al girar, sus ranuras le dicen al ABS a qué velocidad va la rueda.", "Va en la maza, lado derecho."), ["rinDel"], F, (4.8, 4.7), pos=RUEDA)
serie(3, "tornilloAbsD", "Tornillo torx del anillo delantero", "hPerno", "Frenos ABS", ("Tornillo de cabeza torx.", "Fija el anillo del sensor.", "Va en la maza."), ["anilloAbsD"], F, args=lambda i: (0.8, 0.18),
      pos=lambda i: (round(72.1 + 3.35 * cos(radians(120 * i)), 3), round(33.1 + 3.35 * sin(radians(120 * i)), 3), 4.75))
pieza("ejeDel", "Eje delantero", "hEje", S, ("Perno grueso de acero.", "Es el centro donde gira la rueda.", "Atraviesa las dos botellas y la maza."), ["rinDel", "collarDel1", "collarDel2"], F, (24.4, 0.84), pos=eje(0), sujeta="1 perno de apriete")

# ---------- Mordaza delantera ----------
S = "Freno delantero"
MD, GD = (X - 9.7, 44.6, 5.83), (0, 0, 45)


def md(x, y, z):
    a = radians(45)
    return (round(MD[0] + x * cos(a) - y * sin(a), 3), round(MD[1] + x * sin(a) + y * cos(a), 3), round(MD[2] + z, 3))


pieza("soporteMordD", "Soporte de la mordaza delantera", "hSoporteMordaza", S, ("Placa de acero con dos guías.", "Sostiene la mordaza y la deja deslizarse.", "Se atornilla a la botella derecha."), ["botella1", "discoDel"], F, (2,), DIR, MD, GD, sujeta="2 pernos de 8×32")
pieza("pastillasD", "Pastillas delanteras (juego)", "hPastillas", S, ("Dos placas con material de fricción.", "Rozan el disco para detener la rueda. Se cambian al gastarse.", "Van dentro de la mordaza."), ["soporteMordD"], F, (2,), DIR, MD, GD)
pieza("resortePastD", "Resorte de las pastillas delanteras", "hResortePastilla", S, ("Lámina doblada.", "Evita que las pastillas suenen.", "Va arriba de las pastillas."), ["pastillasD"], F, (6,), DIR, md(0, 1.9, 0), GD)
for i, x in enumerate((1.7, -1.7), 1):
    pieza(f"pistonD{i}", f"Pistón delantero {i}", "hPistonFreno", S, ("Vaso de acero.", "El líquido lo empuja y él empuja la pastilla.", "Va dentro de la mordaza."), ["pastillasD"], F, (), DIR, md(x, 0, 1.5), GD, tipo="pistonD", cantidad=2)
    pieza(f"selloD{i}", f"Sellos del pistón {i}", "hSello", S, ("Aros de hule de aceite y de polvo.", "Evitan la fuga de líquido y regresan el pistón.", "Van en ranuras de la mordaza."), [f"pistonD{i}"], F, (1.6, 0.3), DIR, md(x, 0, 2.1), GD, tipo="selloD", cantidad=2)
pieza("mordazaD", "Mordaza delantera", "hMordaza", S, ("Pinza de aluminio negro con dos pistones.", "Aprieta las pastillas contra el disco.", "Se desliza en su soporte."), ["soporteMordD", "pastillasD", "resortePastD", "selloD1", "selloD2"], F, (2,), DIR, MD, GD, tapa=["pistonD1", "pistonD2", "selloD1", "selloD2"])
pieza("pasadorPastD", "Pasador de las pastillas", "hPerno", S, ("Barra de acero con rosca.", "Cuelga las pastillas.", "Atraviesa la mordaza."), ["mordazaD"], F, (5.6, 0.24), DIR, md(0, 1.9, 1.2), GD)
pieza("retenedorD", "Retenedor de pastillas delanteras", "hLaminita", S, ("Lámina de acero inoxidable.", "Deja deslizar las pastillas sin ruido.", "Va en el soporte."), ["soporteMordD"], F, (1.4, 1.8), DIR, md(4.4, -0.8, -0.4), GD)
pieza("topeAnillo", "Tope de anillo", "hSello", S, ("Aro pequeño.", "Impide que el pasador se salga.", "Va en el pasador."), ["pasadorPastD"], F, (0.36, 0.1), DIR, md(0, 1.9, -1), GD)
for i, (x, nombre) in enumerate(((5.2, "A"), (-5.2, "B")), 1):
    pieza(f"pernoGuiaD{i}", f"Perno guía {nombre}", "hPerno", S, ("Perno liso.", "La mordaza se desliza sobre él.", "Va en el soporte de la mordaza."), ["soporteMordD"], F, (3.6, 0.34), DIR, md(x, 0.6, 2.9), GD)
    pieza(f"fuelleD{i}", f"Fuelle de la guía {nombre}", "hFuelle", S, ("Fuelle de hule.", "Protege la grasa de la guía.", "Va entre la mordaza y su soporte."), [f"pernoGuiaD{i}"], F, (0.72, 0.9), DIR, md(x, 0.6, 0.6), GD)
pieza("purgadorD", "Purgador delantero", "hPurgador", S, ("Tornillo hueco.", "Se abre para sacar el aire del líquido.", "Va en lo alto de la mordaza."), ["mordazaD"], F, (), DIR, md(3, 3.6, 3), GD)
pieza("tapaPurgaD", "Tapa del purgador delantero", "hTaponPurga", S, ("Capucha de hule.", "No deja entrar suciedad.", "Cubre el purgador."), ["purgadorD"], F, (), DIR, md(3, 5.2, 3), GD)
S = "Frenos ABS"
pieza("sensorAbsD", "Sensor de velocidad delantero", "hSensorRueda", S, ("Sensor magnético.", "Lee el anillo ranurado y avisa si la rueda se va a trabar.", "Va en la botella derecha."), ["botella1", "anilloAbsD"], EF, (), DIR, (X - 3.4, 37.2, 5.9), (0, 0, -30), sujeta="1 perno")
for i, y in enumerate((42, 58), 1):
    pieza(f"guiaSensorD{i}", f"Guía del cable del sensor {i}", "hGrapaCable", S, ("Grapa de acero.", "Sujeta el cable a la botella.", "Va en la botella derecha."), ["botella1"], F, (), DIR, (X - 3.2, y, 9.6), (90, 0, 180), tipo="guiaSensorD", cantidad=2)
ABS = (-36.5, 62.4, 8)
S = "Freno delantero"
cable("mangD", "Manguera del freno delantero D", "manguera", S, [d(1.4, 119, 18.6), d(5, 115, 14), d(8.6, 105, 10), d(7, 92, 6), (41, 72, 4), (33, 74.6, 3.6), (18, 81, 2.8)],
      ("Manguera reforzada.", "Lleva la presión de la bomba hacia el ABS.", "Va del manubrio a los tubos de freno."), ["bombaDel", "tuboB"], F, rollo=(11, 1.8, 10))
cable("mangFA", "Manguera del freno delantero A", "manguera", S, [(18, 81, -2.8), (32, 75, -4), (42, 72, -5), d(8, 84, 0), d(9, 76, 6), d(0.6, 66, 12.6), d(-1, 56, 12.4), d(-5.4, 51.4, 9.4)],
      ("Manguera reforzada.", "Lleva la presión del ABS a la mordaza.", "Va de los tubos de freno a la mordaza delantera."), ["mordazaD", "tuboC"], F, rollo=(11, 1.8, 10))
for clave, nombre, s in (("tuboB", "Tubo de freno B", 1), ("tuboC", "Tubo de freno C", -1)):
    pieza(clave, nombre, "hManguera", "Frenos ABS", ("Tubo delgado de acero.", "Lleva el líquido entre el frente y el ABS sin inflarse.", "Va bajo el tanque, junto a la espina del cuadro."), ["cuadro", "modulador"], F,
          ("acero", [(18, 81, s * 2.8), (4, 80.2, s * 2.8), (-12, 78.4, s * 2.8), (-22, 75.4, 3.4 + s * 1), (-34 - s * 1.6, 71, 5 + s * 1), (-36.5 - s * 1.6, 67, 6.8)], 0.24))
serie(3, "clipTubo", "Clip de los tubos", "hGrapaCable", "Frenos ABS", ("Clip de plástico.", "Sujeta los tubos de freno al cuadro.", "Van en la espina del cuadro."), ["tuboB", "tuboC"], F, pos=lambda i: ((12, 80.8, 2.8), (12, 80.8, -2.8), (-6, 79.2, 2.8))[i], giro=lambda i: (0, 90, 0))
PO = (d(1.4, 119, 18.6), d(-5.6, 51.6, 9.8))
serie(2, "pernoOilD", "Perno de aceite delantero", "hPerno", S, ("Perno hueco.", "Une la manguera y deja pasar el líquido por dentro.", "Va en cada punta de las mangueras."), ["mangD", "mangFA"], F, args=lambda i: (1.8, 0.38), pos=lambda i: PO[i], giro=lambda i: (0, 180 if i == 0 else 0, 0))
serie(4, "arandelaOilD", "Arandela de cobre delantera", "arandela", S, ("Aro de cobre.", "Sella la unión de la manguera.", "Va a cada lado del conector."), ["mangD", "mangFA"], F, args=lambda i: (0.72, 0.4, 0.12, "cobre"), pos=lambda i: (PO[i // 2][0], PO[i // 2][1], round(PO[i // 2][2] - 0.35 + 0.7 * (i % 2), 2)))
pieza("grapaMangD", "Abrazadera de la manguera", "hGrapaCable", S, ("Grapa de acero.", "Guía la manguera junto a la horquilla.", "Va en el puente inferior."), ["puenteInf"], F, (), DIR, (9.4, 80.6, 5.6), (0, 0, 0))
pieza("guiaMangD", "Guía de la manguera delantera", "hGuiaAlambre", S, ("Aro de alambre.", "Evita que la manguera se atore al girar.", "Va en el puente superior."), ["puenteSup"], F, (1.1,), DIR, (9.6, 105, 9.6))
pieza("soporteMangD", "Soporte de la manguera", "hPlacaMontaje", S, ("Placa de acero.", "Sostiene la unión de la manguera con el tubo.", "Va en el cuadro."), ["cuadro"], F, (4, 1.8), pos=(17, 79.8, 2.4), sujeta="1 perno")

# ---------- Guardabarros delantero ----------
S = "Guardabarros delantero"
pieza("tiranteGuarda", "Tirante del guardabarros", "hTiranteGuarda", S, ("Arco de acero.", "Une las dos botellas y sostiene el guardabarros.", "Se atornilla por dentro de las botellas."), ["botella1", "botella2"], F, sujeta="4 pernos")
pieza("guardaDel", "Guardabarros delantero", "hGuardaDelantero", S, ("Lámina curva. Según la versión es oscura, del color del tanque o cromada.", "Evita que la rueda lance agua y lodo.", "Se atornilla al tirante, encima de la rueda."), ["tiranteGuarda"], F, sujeta="4 tuercas de copa y 2 tuercas U")
for i, (s, lado, _) in enumerate(DER_IZQ, 1):
    pieza(f"baseReflector{i}", f"Soporte del reflector {lado}", "hReflectorHorq", S, ("Placa de plástico.", "Sostiene el reflector lateral.", f"Va en la botella del lado {lado}."), [f"botella{i}"], F, (s, "soporte"), DIR, sujeta="tornillos")
    pieza(f"reflector{i}", f"Reflector lateral {lado}", "hReflectorHorq", S, ("Pieza ámbar reflectante.", "Hace visible la moto de lado en la noche.", "Va en su soporte."), [f"baseReflector{i}"], F, (s, "reflector"), DIR, tipo="reflector", cantidad=2)

# ---------- Faro ----------
S = "Faro"
pieza("baseFaro", "Soporte inferior del faro", "hBaseFaro", S, ("Aro de acero.", "Apoya el faro por debajo.", "Se atornilla al puente inferior."), ["puenteInf"], EF, (), DIR)


def faro(u, v, z):
    """Punto del faro, que mira derecho al frente, en el marco inclinado de la dirección."""
    a = radians(27.5)
    return (round(16.6 + u * cos(a) + v * sin(a), 3), round(90 - u * sin(a) + v * cos(a), 3), round(z, 3))


serie(4, "gomaFaro", "Goma del faro", "hAnillo", S, ("Aro de hule.", "Quita la vibración para que la luz no tiemble.", "Va en los puntos de fijación."), ["soporteFaro1", "soporteFaro2"], EF, args=lambda i: ("hule", 1.1, 0.55, 0.5), marco=DIR, pos=lambda i: (14.0, 91.2, (10.6, 11.1, -11.1, -11.6)[i]))
serie(2, "collarFaro", "Collarín del faro", "hAnillo", S, ("Tubo corto de acero.", "Impide que el perno aplaste la goma.", "Va dentro de las gomas."), ["gomaFaro1", "gomaFaro3"], EF, args=lambda i: ("zinc", 0.54, 0.42, 1.2), marco=DIR, pos=lambda i: (14.0, 91.2, (10.5, -11.7)[i]))
pieza("cajaFaro", "Carcasa del faro", "hLunaFaro", S, ("Copa negra.", "Protege el faro por detrás y guarda los conectores.", "Se atornilla a los soportes."), ["soporteFaro1", "soporteFaro2", "gomaFaro1", "gomaFaro3", "baseFaro"], EF, ("caja",), DIR, sujeta="2 pernos de 8×12, 2 de 6 mm y 2 tuercas de copa")
pieza("faro", "Faro LED", "hLunaFaro", S, ("Faro redondo con cuatro luces LED y un aro de posición.", "Alumbra el camino con luz alta y baja.", "Va en el frente de la carcasa."), ["cajaFaro"], EF, ("faro",), DIR)
serie(3, "fijadorFaro", "Fijador del aro", "hAnillo", S, ("Grapa de acero.", "Une el faro con el aro.", "Va en el borde del faro."), ["faro"], EF, args=lambda i: ("zinc", 0.5, 0.2, 0.9), marco=DIR,
      pos=lambda i: faro(0.4, 8.6 * cos(radians(90 + i * 120)), 8.6 * sin(radians(90 + i * 120))), giro=lambda i: (0, 90, 0))
pieza("aroFaro", "Aro cromado del faro", "hLunaFaro", S, ("Marco redondo cromado.", "Sujeta el faro a la carcasa.", "Rodea el lente."), ["faro", "fijadorFaro1", "fijadorFaro2", "fijadorFaro3"], EF, ("aro",), DIR, sujeta="2 tornillos de 5×11")
S = "Tablero"
for clave, nombre, parte, info, apoyos in (
        ("soporteTab", "Soporte del tablero", "soporte", ("Placa de acero.", "Sostiene el tablero.", "Se atornilla al puente superior."), ["puenteSup"]),
        ("gomaTab", "Goma del tablero", "goma", ("Pieza de hule.", "Quita la vibración para leer bien.", "Va entre el soporte y la caja."), ["soporteTab"]),
        ("cajaTabAbajo", "Caja inferior del tablero", "abajo", ("Plástico negro: una copa para el reloj y, a la derecha, la caja de los testigos.", "Protege el tablero por debajo.", "Va sobre el soporte."), ["gomaTab"]),
        ("tablero", "Velocímetro con pantalla digital", "reloj", ("Reloj con aguja roja de 0 a 160 km/h, pantalla azul y testigos de colores a la derecha.", "La aguja marca la rapidez. La pantalla muestra kilómetros, gasolina, hora y velocidad puesta. Los testigos avisan del control de tracción, el motor, el neutro y el ABS.", "Va dentro de la caja."), ["cajaTabAbajo"]),
        ("cajaTabArriba", "Caja superior del tablero", "arriba", ("Aro cromado con mica transparente, unido al marco negro de los testigos.", "Protege la carátula del agua.", "Cierra el tablero por arriba."), ["tablero"]),
        ("guiaTab", "Guía de cables del tablero", "guia", ("Alambre doblado.", "Ordena los cables detrás del faro.", "Va debajo del tablero."), ["soporteTab"])):
    pieza(clave, nombre, "hMedidor", S, info, apoyos, EF, (parte,), DIR, sujeta={"soporte": "2 pernos y 3 arandelas", "abajo": "3 tornillos", "arriba": "6 tornillos"}.get(parte))
S = "Llave y cerraduras"
pieza("switchLlave", "Interruptor principal", "hInterruptorLlave", S, ("Cerradura eléctrica con seguro de manubrio.", "Conecta la electricidad, la corta y traba la dirección.", "Entra en el collar del puente superior, detrás del tablero."), ["puenteSup"], EF, (), DIR, (6.9, 107.9, 2.9), sujeta="2 pernos")
pieza("baseContacto", "Base de contactos", "hAnillo", S, ("Disco de plástico con contactos de cobre.", "Cierra el circuito al girar la llave.", "Va debajo del interruptor principal."), ["switchLlave"], EF, ("plastico", 1.5, 0.3, 1.2, "y"), DIR, (6.9, 100.8, 2.9), sujeta="tornillos")
pieza("llaves", "Llave", "hLlaves", S, ("Llave de acero con cabeza de plástico.", "Abre el tanque, la tapa lateral y el encendido.", "Entra en el interruptor principal."), ["switchLlave"], EF, (), DIR, (6.9, 107.9, 2.9))
pieza("emblemaLlave", "Emblema de la llave", "hEmblemaRedondo", S, ("Placa pequeña.", "Lleva la marca.", "Va en la cabeza de la llave."), ["llaves"], EF, (0.55, "H"), DIR, (6.9, 112.4, 3.3), (90, 0, 0))
pieza("usb", "Toma USB", "hUsb", "Tablero", ("Conector tipo C con tapa.", "Carga el teléfono con la moto encendida.", "Va a la derecha del tablero."), ["cajaTabAbajo"], EF, (), DIR, (14.9, 108.6, 7.7))

# ---------- Cables de control ----------
S = "Cables de control"
for k, (letra, uso) in enumerate((("A", "Abre la mariposa de aire al acelerar."), ("B", "Cierra la mariposa al soltar el puño."))):
    q = k * 0.8
    cable(f"cableAcel{letra}", f"Cable del acelerador {letra}", "control", S, [d(-1.6 + q, 117.4, 23), d(3, 113, 16 - q), d(7 + q, 104, 9), d(6.4 + q, 92, 6.8), (41, 75, 4.4 + q), (30, 76.6, 4.6 + q), (14, 76.4, 4.6 + q), (2, 74.6, 2), (-5, 71.6, -2 - q), (-7.6, 69.6, -3.4 - q)],
          ("Cable de acero dentro de una funda.", uso, "Va del puño derecho al cuerpo de aceleración."), ["puno1", "cuerpoAcel", "motorArmado"], F)
cable("cableEmb", "Cable del embrague", "control", S, [d(0.8, 119, -15.4), d(4.4, 114, -12), d(8, 104, -8.6), d(7, 90, -7.6), (41.6, 72, -4), (34, 62, -4), (27, 57.6, -9.4), (14, 55.4, -11.4), (2, 54.6, -10.4), (-3, 53, -4), (-3.6, 51.4, 3), (-4, 50.5, 9)],
      ("Cable de acero dentro de una funda.", "Lleva el movimiento de la palanca al embrague.", "Va de la palanca izquierda a la tapa derecha del motor."), ["palancaMano", "ajusteCable", "motorArmado", "guiaEmbrague"], F)
