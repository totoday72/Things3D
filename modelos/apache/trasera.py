"""Rueda trasera, freno de disco, transmision por cadena, guardabarros y porta placa."""
from math import cos, radians, sin

from ._moto import cable, pieza, serie

T = "trasera"
RUEDA = (-67, 30.7, 0)
CAUCHO = "Pieza de hule."


def eje(z):
    return (*RUEDA[:2], z)


S = "Rueda trasera"
pieza("rinTras", "Rin trasero de aluminio (17 pulgadas)", "aRin", S, ("Rueda negra de aluminio con brazos delgados y un filete de color.", "Sostiene la llanta y recibe la fuerza del motor.", "Gira sobre el eje, entre los brazos del brazo oscilante."), ["brazo", "ejeBrazo"], T, (False,), pos=RUEDA)
pieza("valvulaTras", "Válvula de la llanta trasera", "hValvulaLlanta", S, ("Boquilla de hule con válvula.", "Por ella se infla la llanta.", "Va en el aro del rin."), ["rinTras"], T, (20.1,), pos=RUEDA, giro=(0, 0, 126))
pieza("llantaTras", "Llanta trasera 130/70-17 sin neumático", "hLlanta", S, ("Cubierta ancha de hule. No usa neumático: el aire queda entre la llanta y el rin.", "Empuja la moto contra el camino y soporta la mayor carga.", "Se monta en el rin."), ["rinTras", "valvulaTras"], T, (30.7, 13, 21.6), pos=RUEDA)
pieza("rodTras1", "Rodamiento derecho del rin (15×42×13)", "rodamiento", S, ("Rodamiento de bolas.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["rinTras"], T, (2.1, 0.76, 1.3), pos=eje(5.9))
pieza("rodTras2", "Rodamiento izquierdo del rin (15×35×11)", "rodamiento", S, ("Rodamiento de bolas.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["rinTras"], T, (1.75, 0.76, 1.1), pos=eje(-1.9))
pieza("bujeIntT", "Buje interno del rin trasero", "hAnillo", S, ("Tubo de acero.", "Mantiene la distancia entre los rodamientos.", "Va dentro de la maza."), ["rodTras1"], T, ("acero", 1.1, 0.76, 6.6), pos=eje(-0.75))
pieza("polvoTras", "Guardapolvo de la rueda trasera", "reten", S, ("Aro de hule con labio.", "Protege el rodamiento del agua.", "Va en el lado derecho de la maza."), ["rodTras1"], T, (2.1, 1.2, 0.45), pos=eje(7.25))
pieza("discoTras", "Disco trasero de 240 mm", "aDisco", "Freno trasero", ("Disco de acero con borde de pétalos y agujeros.", "Las pastillas lo aprietan para detener la rueda.", "Se atornilla al lado derecho del rin."), ["rinTras"], T, (False,), pos=RUEDA, sujeta="5 tornillos M8")

S = "Transmisión final"
pieza("cauchoMaza", "Caucho antivibrante de la maza (juego)", "aCauchoMaza", S, ("Cinco cuñas de hule.", "Suavizan los tirones entre la cadena y la rueda.", "Van dentro del lado izquierdo del rin."), ["rinTras"], T, pos=RUEDA)
pieza("portaSprocket", "Porta sprocket", "aPortaCorona", S, ("Pieza de aluminio con cinco aletas.", "Pasa la fuerza del sprocket al rin por medio de los cauchos.", "Entra entre los cauchos."), ["cauchoMaza", "rodTras2"], T, pos=RUEDA, giro=(0, 0, 36), tapa=["cauchoMaza", "rodTras2"])
pieza("rodSprocket", "Rodamiento del porta sprocket (25×52×15)", "rodamiento", S, ("Rodamiento de bolas.", "Mantiene centrado el sprocket.", "Va en el centro del porta sprocket."), ["portaSprocket"], T, (2.6, 1.26, 1.5), pos=eje(-8.2))
pieza("bujeSprocket", "Buje del porta sprocket", "hAnillo", S, ("Tubo corto de acero.", "Da apoyo interior al rodamiento.", "Va dentro del porta sprocket."), ["rodSprocket"], T, ("acero", 1.25, 0.76, 5), pos=eje(-7))
pieza("retenSprocket", "Retenedor del porta sprocket", "reten", S, ("Aro de hule con labio.", "Protege el rodamiento del agua.", "Va por fuera del rodamiento."), ["rodSprocket"], T, (2.55, 1.3, 0.4), pos=eje(-8.75))
pieza("sprocket", "Sprocket trasero (43 dientes)", "aCorona", S, ("Rueda dentada de acero de 43 dientes.", "Recibe la fuerza de la cadena. Con el piñón de 13, multiplica la fuerza por 3.3.", "Va en el lado izquierdo de la rueda."), ["portaSprocket"], T, pos=RUEDA, giro=(0, 0, -36), sujeta="5 tornillos M8")
pieza("cadena", "Cadena de 116 eslabones", "aCadena", S, ("Cadena de rodillos de acero.", "Lleva la fuerza del motor a la rueda trasera.", "Une el piñón de salida con el sprocket."), ["sprocket", "pinon", "motorArmado"], T, sujeta="1 candado")
S = "Rueda trasera"
serie(2, "tensor", "Tensor de la cadena", "aTensorCadena", S, ("Placa de acero con un tornillo largo.", "Mueve la rueda hacia atrás para templar la cadena.", "Va en la punta de cada brazo."), ["brazo"], T, args=lambda i: ((1, -1)[i],), pos=lambda i: RUEDA)
serie(2, "platicaTensor", "Platina del tensor", "arandela", S, ("Placa de acero.", "Reparte la presión de la tuerca del eje.", "Va por fuera de cada tensor."), ["tensor1", "tensor2"], T, args=lambda i: (1.7, 0.78, 0.2), pos=lambda i: eje((13.1, -13.3)[i]))
for i, (z, l, lado) in enumerate(((7.7, 2.2, "derecho"), (-9.95, 1.0, "izquierdo")), 1):
    pieza(f"bujeT{i}", f"Buje {lado} del eje trasero", "hAnillo", S, ("Tubo corto de acero.", "Centra la rueda entre los brazos.", f"Va en el eje, del lado {lado}."), ["polvoTras" if i == 1 else "retenSprocket"], T, ("aceroPulido", 1.2, 0.76, l), pos=eje(z))
pieza("ejeTras", "Eje trasero", "hEje", S, ("Perno grueso de acero.", "Es el centro donde gira la rueda.", "Atraviesa el brazo oscilante, la maza y el sprocket."), ["sprocket", "bujeT1", "bujeT2", "platicaTensor1", "platicaTensor2", "soporteMordT"], T, (27.6, 0.74), pos=eje(0), giro=(0, 180, 0))
pieza("tuercaTras", "Tuerca del eje trasero", "hTuercaRueda", S, ("Tuerca de seguridad.", "Fija la rueda sin aflojarse.", "Va en la punta derecha del eje."), ["ejeTras"], T, (1.3, 0.75, 1), pos=eje(13.35), giro=(0, 180, 0))

# ---------- Freno trasero ----------
S = "Freno trasero"
G = 35
MT, GT = (-73, 39.2, 8.52), (0, 0, G)


def mt(x, y, z):
    a = radians(G)
    return (round(MT[0] + x * cos(a) - y * sin(a), 3), round(MT[1] + x * sin(a) + y * cos(a), 3), round(MT[2] + z, 3))


pieza("soporteMordT", "Soporte de la mordaza trasera", "hSoporteMordaza", S, ("Placa de acero con dos guías.", "Sostiene la mordaza y la deja deslizarse.", "Va en el eje trasero, a la derecha."), ["discoTras", "brazo"], T, (1,), pos=MT, giro=GT)
pieza("pastillasT", "Pastillas traseras (juego)", "hPastillas", S, ("Dos placas con material de fricción.", "Rozan el disco para detener la rueda. Se cambian al gastarse.", "Van dentro de la mordaza."), ["soporteMordT"], T, (1,), pos=MT, giro=GT)
pieza("resortePastT", "Resorte de las pastillas traseras", "hResortePastilla", S, ("Lámina doblada.", "Evita que las pastillas suenen.", "Va arriba de las pastillas."), ["pastillasT"], T, (3.4,), pos=mt(0, 1.9, 0), giro=GT)
pieza("pistonT", "Pistón de la mordaza trasera", "hPistonFreno", S, ("Vaso de acero.", "El líquido lo empuja y él empuja la pastilla.", "Va dentro de la mordaza."), ["pastillasT"], T, pos=mt(0, 0, 1.5), giro=GT)
pieza("retenPistT", "Retén del pistón trasero", "hSello", S, ("Aro de hule.", "Evita la fuga de líquido y regresa el pistón.", "Va en una ranura de la mordaza."), ["pistonT"], T, (1.6,), pos=mt(0, 0, 2.6), giro=GT)
pieza("polvoPistT", "Guardapolvo del pistón trasero", "hSello", S, ("Aro de hule.", "No deja entrar polvo al cilindro.", "Va en la boca del cilindro."), ["pistonT"], T, (1.6,), pos=mt(0, 0, 2), giro=GT)
pieza("mordazaT", "Mordaza trasera (caliper)", "hMordaza", S, ("Pinza de aluminio con un pistón.", "Aprieta las pastillas contra el disco.", "Se desliza en su soporte."), ["soporteMordT", "pastillasT", "resortePastT", "retenPistT", "polvoPistT"], T, (1,), pos=MT, giro=GT, tapa=["pistonT", "retenPistT", "polvoPistT"])
pieza("pasadorPastT", "Pasador de las pastillas traseras", "hPerno", S, ("Barra de acero con rosca.", "Cuelga las pastillas.", "Atraviesa la mordaza."), ["mordazaT"], T, (5.6, 0.24), pos=mt(0, 1.9, 1.2), giro=GT)
serie(2, "fuelleT", "Guardapolvo del pin guía trasero", "hFuelle", S, ("Fuelle de hule.", "Protege la grasa de la guía.", "Va entre la mordaza y su soporte."), ["soporteMordT"], T, args=lambda i: (0.72, 0.9), pos=lambda i: mt((3.5, -3.5)[i], 0.6, 0.6), giro=lambda i: GT)
pieza("purgadorT", "Purgador trasero", "hPurgador", S, ("Tornillo hueco.", "Se abre para sacar el aire del líquido.", "Va en lo alto de la mordaza."), ["mordazaT"], T, pos=mt(1.6, 3.6, 3), giro=GT)
pieza("tapaPurgaT", "Tapón del purgador trasero", "hTaponPurga", S, ("Capucha de hule.", "No deja entrar suciedad.", "Cubre el purgador."), ["purgadorT"], T, pos=mt(1.6, 5.2, 3), giro=GT)
BM = (-24.2, 44.6, 15.7)
pieza("bombaT", "Bomba del freno trasero", "hBombaTrasera", S, ("Cilindro de aluminio.", "Convierte la fuerza del pie en presión de líquido.", "Va en el soporte derecho del reposapiés."), ["soportePie1"], T, ("cuerpo",), pos=BM, sujeta="2 tornillos M6")
for clave, nombre, parte, que, uso, donde, apoyo in (
        ("pistonBT", "Pistón de la bomba trasera", "piston", "Pistón con copas de hule y resorte.", "Empuja el líquido hacia la mordaza.", "Va dentro de la bomba.", "bombaT"),
        ("varillaBT", "Varilla de la bomba", "varilla", "Barra con rosca.", "Pasa el movimiento del pedal al pistón.", "Va debajo de la bomba.", "pistonBT"),
        ("seguroBT", "Anillo retenedor de la bomba", "seguro", "Aro elástico.", "Mantiene la varilla en su lugar.", "Va en la boca de la bomba.", "varillaBT"),
        ("fuelleBT", "Guardapolvo de la bomba", "fuelle", "Funda de hule.", "Evita que entre agua a la bomba.", "Va en la parte de abajo.", "seguroBT"),
        ("horquillaBT", "Horquilla de la varilla", "horquilla", "Pieza de acero en forma de U.", "Une la varilla con el pedal.", "Va en la punta de la varilla.", "varillaBT"),
        ("pasadorBT", "Pasador de la horquilla", "pasador", "Eje corto con pin de seguridad.", "Articula la varilla y el pedal.", "Atraviesa la horquilla.", "horquillaBT"),
        ("conectorBT", "Conector de la bomba", "conector", "Codo de plástico.", "Recibe el líquido del reservorio.", "Va a un lado de la bomba.", "bombaT"),
        ("oringBT", "O-ring del conector", "oring", "Aro de hule.", "Sella el conector.", "Va entre el conector y la bomba.", "bombaT")):
    pieza(clave, nombre, "hBombaTrasera", S, (que, uso, donde), [apoyo], T, (parte,), pos=BM)
DEP = (-31.6, 58.4, 14.4)
pieza("soporteDep", "Platina del reservorio", "hPlacaMontaje", S, ("Placa de acero.", "Sostiene el reservorio de líquido.", "Se atornilla al chasis."), ["cuadro"], T, (4, 2), pos=(-31.6, 61.4, 12.6), sujeta="1 tornillo M6")
pieza("reservorioT", "Reservorio del freno trasero", "hDepositoTrasero", S, ("Vaso de plástico translúcido con marcas de nivel.", "Guarda el líquido de frenos.", "Va del lado derecho, debajo de la cola."), ["soporteDep"], T, ("vaso",), pos=DEP)
for clave, nombre, parte, que, uso, donde, apoyo in (
        ("diafragmaT", "Diafragma del reservorio", "diafragma", "Lámina de hule.", "Separa el líquido del aire.", "Va dentro del reservorio.", "reservorioT"),
        ("platinaDiafT", "Platina del diafragma trasero", "placa", "Lámina de plástico.", "Aprieta el diafragma.", "Va sobre el diafragma.", "diafragmaT"),
        ("tapaDepT", "Tapa del reservorio", "tapa", "Tapa de plástico.", "Cierra el reservorio.", "Va arriba del reservorio.", "platinaDiafT")):
    pieza(clave, nombre, "hDepositoTrasero", S, (que, uso, donde), [apoyo], T, (parte,), pos=DEP, tapa=["diafragmaT", "platinaDiafT"] if parte == "tapa" else ())
pieza("mangDepT", "Manguera del reservorio", "hManguera", S, ("Manguera de hule.", "Baja el líquido del reservorio a la bomba.", "Une los dos."), ["reservorioT", "conectorBT"], T, ("hule", [(-31.6, 55.8, 14.4), (-31, 53.4, 14.8), (-28, 52, 15.4), (-26.5, 50, 15.7)], 0.45))
serie(2, "grapaDepT", "Seguro de la manguera del reservorio", "hGrapa2", S, ("Aro de alambre.", "Aprieta la manguera.", "Va en cada punta."), ["mangDepT"], T, args=lambda i: (0.52,), pos=lambda i: ((-31.55, 55.2, 14.45), (-26.8, 50.6, 15.65))[i], giro=lambda i: ((90, 0, 0), (60, 0, 30))[i])
PM = ((-24.2, 50.6, 16.2), mt(-0.6, 3.6, 4.4))
cable("mangFrenoT", "Manguera del freno trasero", "manguera", S, [PM[0], (-26, 53, 14.4), (-29, 47, 12.4), (-34, 40.4, 12.8), (-50, 37.6, 12.6), (-62, 38, 12.8), (-70, 45.4, 13.4), PM[1]], ("Manguera reforzada.", "Lleva la presión de la bomba a la mordaza.", "Corre sobre el brazo oscilante derecho."), ["bombaT", "mordazaT", "brazo"], T, rollo=(11, 1.8, 10))
serie(2, "tornHuecoT", "Tornillo hueco trasero", "hPerno", S, ("Perno con un agujero por dentro.", "Une la manguera y deja pasar el líquido.", "Va en cada punta de la manguera."), ["mangFrenoT"], T, args=lambda i: (1.8, 0.38), pos=lambda i: PM[i])
serie(4, "cobreT", "Arandela de cobre trasera", "arandela", S, ("Aro de cobre.", "Sella la unión de la manguera.", "Va a cada lado del conector."), ["mangFrenoT"], T, args=lambda i: (0.72, 0.4, 0.12, "cobre"), pos=lambda i: (PM[i // 2][0], PM[i // 2][1], round(PM[i // 2][2] - 0.35 + 0.7 * (i % 2), 2)))
pieza("guiaMangT", "Guía de la manguera trasera", "hGrapaCable", S, ("Grapa de acero.", "Aleja la manguera de la rueda.", "Va en el brazo oscilante."), ["brazo"], T, pos=(-46, 37.8, 12.6), giro=(0, 90, 0), sujeta="1 tornillo")

# ---------- Guardabarros y placa ----------
S = "Guardabarros trasero"
pieza("soporteGuardaT", "Soporte del guardabarros trasero", "hPlacaMontaje", S, ("Placa de acero.", "Sostiene el brazo de la placa.", "Se atornilla al chasis."), ["cuadro"], T, (8, 5), pos=(-74, 84.2, 0), giro=(-90, 0, 0), sujeta="4 tornillos M6")
pieza("antiGuardaT", "Antivibrante del guardabarros", "hTope2", S, (CAUCHO, "Quita la vibración del guardabarros.", "Va en el soporte."), ["soporteGuardaT"], T, (4, 0.8, 4), pos=(-74, 83.6, 0))
pieza("guardaTras", "Guardabarros trasero", "aGuardaTrasero", S, ("Brazo de plástico negro.", "Detiene el agua y sostiene la placa y las direccionales.", "Baja desde la cola, detrás de la rueda."), ["antiGuardaT", "soporteGuardaT"], T, sujeta="4 tornillos")
pieza("portaPlaca", "Porta placa", "aPortaPlaca", S, ("Placa de plástico.", "Ahí se atornilla la matrícula.", "Va en la punta del guardabarros."), ["guardaTras"], T, sujeta="2 tornillos")
pieza("reflectivoT", "Reflectivo trasero", "hReflector", S, ("Pieza roja reflectante.", "Hace visible la moto de noche.", "Va debajo de la placa."), ["portaPlaca"], T, (6, 2.2), pos=(-107.2, 60.4, 0), giro=(0, 0, -24))
serie(2, "reflectivoLat", "Reflectivo lateral", "aReflectivoLateral", S, ("Pieza ámbar reflectante.", "Hace visible la moto de lado.", "Va a cada lado del guardabarros."), ["guardaTras"], T, pos=lambda i: (-88, 79.4, (5.2, -5.2)[i]), giro=lambda i: (0, 0, 40))
