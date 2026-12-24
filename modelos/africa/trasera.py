"""Rueda trasera, transmision a la rueda, freno trasero y freno de estacionamiento."""
from math import cos, radians, sin

from ._moto import ARANDELA, BOLAS, BUJE, ORING, RETEN, cable, pieza, serie

T, TE = "trasera", ("trasera", "electrico")
RUEDA = (-81.5, 33.2, 0)


def eje(z):
    return (*RUEDA[:2], z)


S = "Rueda trasera"
pieza("mazaTras", "Maza trasera", "atMaza", S, ("Centro de aluminio negro.", "Une los rayos con el eje. A la izquierda recibe la fuerza de la cadena.", "Va en el centro de la rueda."), ["basculante"], T, ("tras",), pos=RUEDA)
for i, (l, c) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1)), 1):
    pieza(f"rayosT{i}", f"Rayos traseros, juego {i} de 4", "atRayos", S, ("Ocho rayos de acero inoxidable con su tuerca.", "Sostienen el aro y absorben golpes sin romperse.", "Van de la maza a la orilla del aro."), ["mazaTras"], T, ("tras", l, c), pos=RUEDA, tipo=f"rayosT{i}")
pieza("aroTras", "Aro trasero de 18 × 4.00", "atAro", S, ("Aro ancho de aluminio dorado.", "Sostiene la llanta sin necesidad de cámara.", "Rodea los rayos."), ["rayosT1", "rayosT2", "rayosT3", "rayosT4"], T, ("tras",), pos=RUEDA)
pieza("calcaAroT", "Calcomanía del aro trasero", "atCalcaAro", "Calcomanías", ("Tres rayas azul, blanca y roja.", "Dan los colores de la versión.", "Va en la orilla del aro."), ["aroTras"], T, ("tras",), pos=RUEDA)
pieza("valvulaTras", "Válvula de la llanta trasera", "hValvulaLlanta", S, ("Boquilla de hule con válvula.", "Por ella se infla la llanta.", "Va en el aro."), ["aroTras"], T, (22.7,), pos=RUEDA, giro=(0, 0, 100))
pieza("llantaTras", "Llanta trasera 150/70R18", "atLlanta", S, ("Llanta mixta sin cámara, ancha.", "Empuja la moto en asfalto y en tierra.", "Se monta en el aro."), ["aroTras", "valvulaTras"], T, (33.4, 15, 22.85), pos=RUEDA)
serie(2, "contrapesoT", "Contrapeso de la rueda trasera", "hContrapeso", S, ("Pieza pequeña de metal.", "Equilibra la rueda para que no vibre.", "Va en el aro, donde haga falta."), ["aroTras"], T, args=lambda i: (21.4, -0.9), pos=lambda i: RUEDA, giro=lambda i: (0, 0, (60, 215)[i]))
serie(2, "rodTras", "Rodamiento trasero (6204)", "rodamiento", S, (BOLAS, "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["mazaTras"], T, args=lambda i: (2.36, 1, 1.4), pos=lambda i: eje((3.6, -4.8)[i]))
pieza("bujeIntT", "Separador interior de la maza", "hAnillo", S, (BUJE, "Mantiene la distancia entre los rodamientos.", "Va dentro de la maza."), ["rodTras1"], T, ("acero", 1.35, 1.02, 7), pos=eje(-3.4))
pieza("oringMaza", "O-ring de la maza (55 mm)", "anilloO", S, (ORING, "No deja entrar agua entre la maza y el portacorona.", "Va en el lado izquierdo de la maza."), ["mazaTras"], T, (2.9, 0.15), pos=eje(-5.4), giro=(90, 0, 0))
S = "Transmisión final"
serie(5, "goma", "Goma amortiguadora de la maza", "atGoma", S, ("Cuña de hule.", "Suaviza los tirones de la cadena.", "Va dentro de la maza."), ["mazaTras"], T, pos=lambda i: RUEDA, giro=lambda i: (0, 0, 36 + i * 72))
pieza("portaCorona", "Portacorona", "atPortaCorona", S, ("Pieza de aluminio con aletas.", "Pasa la fuerza de la corona a la rueda por medio de las gomas.", "Va en el lado izquierdo de la maza."), [f"goma{i}" for i in range(1, 6)], T, pos=RUEDA, tapa=[*[f"goma{i}" for i in range(1, 6)], "rodTras2", "oringMaza"])
pieza("rodCorona", "Rodamiento del portacorona", "rodamiento", S, (BOLAS, "Mantiene centrada la corona.", "Va en el centro del portacorona."), ["portaCorona"], T, (3.1, 1.45, 1.4), pos=eje(-9))
pieza("collarCorona", "Separador del portacorona", "hAnillo", S, (BUJE, "Da apoyo interior al rodamiento.", "Va dentro del portacorona."), ["rodCorona"], T, ("acero", 1.42, 1.02, 4.4), pos=eje(-9.6))
pieza("polvoCorona", "Retén del portacorona (30×56)", "reten", S, (RETEN, "Protege el rodamiento del agua.", "Va por fuera del rodamiento."), ["rodCorona"], T, (3.05, 1.6, 0.4), pos=eje(-9.6))
pieza("corona", "Corona trasera (42 dientes)", "atCorona", S, ("Rueda dentada de acero.", "Recibe la fuerza de la cadena. Con el piñón de 16 multiplica la fuerza por 2.6.", "Va en el lado izquierdo de la rueda."), ["portaCorona"], T, pos=RUEDA)
for i in range(5):
    a = radians(i * 72 + 36)
    x, y = round(RUEDA[0] + 6.4 * cos(a), 3), round(RUEDA[1] + 6.4 * sin(a), 3)
    pieza(f"esparrC{i + 1}", f"Espárrago de la corona {i + 1}", "hEsparrago", S, ("Varilla con rosca.", "Sujeta la corona.", "Va en el portacorona."), ["portaCorona"], T, (3,), pos=(x, y, -8.6), giro=(-90, 0, 0), tipo="esparrC", cantidad=5)
    pieza(f"tuercaC{i + 1}", f"Tuerca de la corona {i + 1}", "hTuerca", S, ("Tuerca de seguridad.", "Aprieta la corona.", "Va en su espárrago."), ["corona", f"esparrC{i + 1}"], T, (0.85, 0.42, 0.7), pos=(x, y, -11.6), tipo="tuercaC", cantidad=5)
pieza("cadena", "Cadena 525 de 124 eslabones", "atCadena", S, ("Cadena de rodillos con sellos.", "Lleva la fuerza del motor a la rueda trasera.", "Une el piñón de salida con la corona."), ["corona", "pinon", "basculante", "motorArmado"], T)
pieza("maestro", "Eslabón maestro", "atCadena", S, ("Eslabón que se remacha.", "Cierra la cadena.", "Va en el tramo de abajo."), ["cadena"], T, (True,))
pieza("cubreCadena", "Cubrecadena", "atPatinCadena", S, ("Tapa de plástico.", "Evita que la cadena atrape ropa.", "Va encima de la cadena."), ["basculante"], T, ("cubre",), sujeta="2 pernos")
pieza("guiaCadena", "Guía de la cadena", "atPatinCadena", S, ("Caja de plástico duro.", "Mantiene la cadena alineada con la corona.", "Va debajo del basculante, junto a la corona."), ["basculante"], T, ("caja",), sujeta="2 pernos")
serie(2, "collarGuiaC", "Buje de la guía de la cadena", "hAnillo", S, (BUJE, "Da apoyo a los pernos.", "Va en la guía."), ["guiaCadena"], T, args=lambda i: ("zinc", 0.6, 0.36, 1), pos=lambda i: ((-68.6, 27.4, -11), (-71.4, 25.2, -11))[i])
S = "Freno trasero"
pieza("discoTras", "Disco trasero de 256 mm", "atDisco", S, ("Disco de acero con orilla ondulada.", "Las pastillas lo aprietan para detener la rueda. También lo usa el freno de estacionamiento.", "Se atornilla al lado derecho de la maza."), ["mazaTras"], T, ("tras",), pos=eje(8.85), sujeta="4 pernos con traba")
pieza("anilloAbsT", "Anillo del sensor trasero", "hAnilloAbs", S, ("Disco ranurado de acero.", "Sus ranuras pasan frente al sensor para medir la velocidad.", "Va junto al disco."), ["mazaTras"], TE, (6.4, 7.4), pos=RUEDA, sujeta="3 pernos")
S = "Rueda trasera"
pieza("polvoTras", "Retén derecho de la rueda (30×47)", "reten", S, (RETEN, "Protege el rodamiento del agua.", "Va en la maza."), ["rodTras1"], T, (2.36, 1.45, 0.4), pos=eje(5))
for i, (z, l, lado, a) in enumerate(((5.1, 4.4, "derecho", "polvoTras"), (-11.5, 1.9, "izquierdo", "polvoCorona")), 1):
    pieza(f"bujeT{i}", f"Separador {lado} del eje trasero", "hAnillo", S, (BUJE, "Centra la rueda en el basculante.", f"Va en el eje, del lado {lado}."), [a], T, ("aceroPulido", 1.42, 1.02, l), pos=eje(z))
pieza("soporteMordT", "Soporte de la mordaza trasera", "hSoporteMordaza", "Freno trasero", ("Placa de acero con guías.", "Sostiene la mordaza y la deja deslizarse.", "Va sobre el eje trasero, a la derecha."), ["discoTras", "basculante"], T, (1,), pos=(-76.3, 42.2, 8.85), giro=(0, 0, -30))
pieza("ejeTras", "Eje trasero", "hEje", S, ("Barra gruesa de acero.", "Es el centro donde gira la rueda.", "Atraviesa el basculante, la maza y la corona."), ["corona", "bujeT1", "bujeT2", "basculante"], T, (28.4, 0.98, 1.7), pos=eje(-1))
pieza("arandelaTras", "Arandela del eje trasero", "arandela", S, (ARANDELA, "Reparte la presión de la tuerca.", "Va en la punta izquierda del eje."), ["ejeTras"], T, (1.9, 1.02, 0.25), pos=eje(-14.3))
pieza("tuercaTras", "Tuerca del eje trasero (18 mm)", "hTuercaRueda", S, ("Tuerca de seguridad.", "Fija la rueda sin aflojarse.", "Va en la punta izquierda del eje."), ["arandelaTras"], T, (1.6, 0.98, 1), pos=eje(-14.5))

# ---------- Freno trasero ----------
S = "Freno trasero"


def marco(origen, giro):
    def m(x, y, z):
        a = radians(giro)
        return (round(origen[0] + x * cos(a) - y * sin(a), 3), round(origen[1] + x * sin(a) + y * cos(a), 3), round(origen[2] + z, 3))
    return m, (0, 0, giro)


m, GT = marco((-76.3, 42.2, 8.85), -30)
O = m(0, 0, 0)
pieza("pastillasT", "Pastillas traseras (juego)", "hPastillas", S, ("Dos placas con material de fricción.", "Rozan el disco para detener la rueda. Se cambian al gastarse.", "Van dentro de la mordaza."), ["soporteMordT"], T, (1,), pos=O, giro=GT)
pieza("resortePT", "Resorte de las pastillas traseras", "hResortePastilla", S, ("Lámina doblada.", "Evita que las pastillas suenen.", "Va arriba de las pastillas."), ["pastillasT"], T, (3.4,), pos=m(0, 1.9, 0), giro=GT)
pieza("retenedorT", "Retenedor de las pastillas", "hPlaquita", S, ("Lámina de acero.", "Guía la punta de las pastillas.", "Va en el soporte."), ["soporteMordT"], T, (2, 1), pos=m(-2.6, -1.6, 0.4), giro=GT)
pieza("pistonT", "Pistón de la mordaza trasera", "hPistonFreno", S, ("Vaso de acero.", "El líquido lo empuja y él empuja la pastilla.", "Va dentro de la mordaza."), ["pastillasT"], T, pos=m(0, 0, 1.5), giro=GT)
for clave, nombre, z, g, que in (("selloPT", "Sello del pistón trasero", 2.6, 0.16, "Evita la fuga de líquido y regresa el pistón."), ("polvoPT", "Guardapolvo del pistón trasero", 2, 0.12, "No deja entrar polvo al cilindro.")):
    pieza(clave, nombre, "hSello", S, ("Aro de hule.", que, "Va en una ranura de la mordaza."), ["pistonT"], T, (1.6, g), pos=m(0, 0, z), giro=GT)
pieza("mordazaT", "Mordaza trasera", "hMordaza", S, ("Pinza de aluminio negro.", "Aprieta las pastillas contra el disco.", "Se desliza en su soporte."), ["soporteMordT", "pastillasT", "resortePT", "selloPT", "polvoPT"], T, (1,), pos=O, giro=GT, tapa=["pistonT", "selloPT", "polvoPT"])
pieza("pasadorPT", "Pasador de las pastillas traseras", "hPerno", S, ("Barra de acero con rosca.", "Cuelga las pastillas.", "Atraviesa la mordaza."), ["mordazaT"], T, (5.6, 0.24), pos=m(0, 1.9, 1.2), giro=GT)
pieza("pinGuiaT", "Pin guía de la mordaza", "hPerno", S, ("Perno liso.", "La mordaza se desliza sobre él.", "Va en el soporte de la mordaza."), ["soporteMordT"], T, (3.6, 0.34), pos=m(3.5, 0.6, 2.9), giro=GT)
pieza("mangaT", "Manga de la mordaza", "hAnillo", S, (BUJE, "Guía el otro lado de la mordaza.", "Va en el soporte."), ["soporteMordT"], T, ("aceroPulido", 0.5, 0.3, 2.4), pos=m(-3.5, 0.6, 1.4))
serie(2, "fuelleT", "Fuelle de la guía trasera", "hFuelle", S, ("Fuelle de hule.", "Protege la grasa de la guía.", "Va entre la mordaza y su soporte."), ["pinGuiaT", "mangaT"], T, args=lambda i: (0.72, 0.9), pos=lambda i: m((3.5, -3.5)[i], 0.6, 0.6), giro=lambda i: GT)
pieza("anilloTopeT", "Anillo de tope de la mordaza", "hAroMuelle", S, ("Aro elástico.", "Traba el pasador.", "Va en la punta del pasador."), ["pasadorPT"], T, (0.4, 0.26, 0.05), pos=m(0, 1.9, -1.8))
pieza("purgadorT", "Purgador trasero", "hPurgador", S, ("Tornillo hueco.", "Se abre para sacar el aire del líquido.", "Va en lo alto de la mordaza."), ["mordazaT"], T, pos=m(1.6, 3.6, 3), giro=GT)
pieza("tapaPurT", "Tapón del purgador trasero", "hTaponPurga", S, ("Capucha de hule.", "No deja entrar suciedad.", "Cubre el purgador."), ["purgadorT"], T, pos=m(1.6, 5.2, 3), giro=GT)
S = "Freno de estacionamiento"
p, GP = marco((-88.2, 41.2, 8.85), 40)
for clave, nombre, parte, que, uso, donde, pos, a in (
        ("pastillasFE", "Pastillas de estacionamiento", "pastillas", "Dos placas pequeñas de fricción.", "Traban el disco trasero con la moto detenida.", "Van en la mordaza de estacionamiento.", (0, 0, 0), "discoTras"),
        ("mordazaFE", "Mordaza de estacionamiento", "cuerpo", "Pinza de aluminio sin líquido.", "Aprieta el disco por la fuerza de un cable. Solo la lleva la versión DCT.", "Va detrás de la mordaza trasera.", (0, 0, 0), "pastillasFE"),
        ("ejeFE", "Eje de la mordaza de estacionamiento", "eje", "Tornillo de rosca gruesa.", "Al girar empuja las pastillas.", "Va dentro de la mordaza.", (0, 0, 3), "mordazaFE"),
        ("fuelleFE", "Guardapolvo de estacionamiento", "fuelle", "Funda de hule.", "Protege la rosca del lodo.", "Va en la salida del eje.", (0, 0, 3.6), "ejeFE"),
        ("brazoFE", "Brazo de estacionamiento", "brazo", "Palanca de acero.", "El cable la jala y ella gira el eje.", "Va en la punta del eje.", (0, 0, 4.8), "fuelleFE")):
    pieza(clave, nombre, "atMordazaPark", S, (que, uso, donde), [a], T, (parte,), pos=p(*pos), giro=GP, sujeta="2 pernos" if parte == "cuerpo" else None)
pieza("resorteBFE", "Resorte del brazo de estacionamiento", "resorteTension", S, ("Resorte de acero.", "Suelta el freno al bajar la palanca.", "Va entre el brazo y la mordaza."), ["brazoFE"], T, (4, 0.3), pos=p(-1.8, 1.4, 5.2), giro=(0, 0, 80))
S = "Freno trasero"
BM = (-28.6, 43.6, 19)
pieza("bombaT", "Bomba del freno trasero", "hBombaTrasera", S, ("Cilindro de aluminio.", "Convierte la fuerza del pie en presión de líquido.", "Va en el soporte del estribo derecho."), ["soportePie1"], T, ("cuerpo",), pos=BM, sujeta="2 pernos")
for clave, nombre, parte, que, uso, donde, apoyo in (
        ("pistonBT", "Pistón de la bomba trasera", "piston", "Pistón con copas de hule y resorte.", "Empuja el líquido hacia la mordaza.", "Va dentro de la bomba.", "bombaT"),
        ("varillaBT", "Varilla de la bomba", "varilla", "Barra con rosca.", "Pasa el movimiento del pedal al pistón.", "Va debajo de la bomba.", "pistonBT"),
        ("seguroBT", "Seguro de la bomba", "seguro", "Aro elástico.", "Mantiene la varilla en su lugar.", "Va en la boca de la bomba.", "varillaBT"),
        ("fuelleBT", "Guardapolvo de la bomba", "fuelle", "Funda de hule.", "Evita que entre agua a la bomba.", "Va en la parte de abajo.", "seguroBT"),
        ("horquillaBT", "Unión de la varilla", "horquilla", "Pieza de acero en forma de U.", "Une la varilla con el pedal.", "Va en la punta de la varilla.", "varillaBT"),
        ("pasadorBT", "Pasador de la unión", "pasador", "Eje corto con pin de seguridad.", "Articula la varilla y el pedal.", "Atraviesa la unión.", "horquillaBT"),
        ("conectorBT", "Conector de la bomba", "conector", "Codo de plástico.", "Recibe el líquido del depósito.", "Va a un lado de la bomba.", "bombaT"),
        ("oringBT", "O-ring del conector", "oring", "Aro de hule.", "Sella el conector.", "Va entre el conector y la bomba.", "bombaT")):
    pieza(clave, nombre, "hBombaTrasera", S, (que, uso, donde), [apoyo], T, (parte,), pos=BM)
DEP = (-37, 60.4, 15.8)
pieza("depositoT", "Depósito del freno trasero", "hDepositoTrasero", S, ("Vaso de plástico translúcido con marcas de nivel.", "Guarda el líquido de frenos.", "Va del lado derecho, detrás del estribo."), ["subchasis"], T, ("vaso",), pos=DEP, sujeta="1 perno")
for clave, nombre, parte, que, uso, donde, apoyo in (
        ("diafragmaT", "Diafragma del depósito trasero", "diafragma", "Lámina de hule.", "Separa el líquido del aire.", "Va dentro del depósito.", "depositoT"),
        ("placaDiaT", "Placa del diafragma trasero", "placa", "Lámina de plástico.", "Aprieta el diafragma.", "Va sobre el diafragma.", "diafragmaT"),
        ("tapaDepT", "Tapa del depósito trasero", "tapa", "Tapa de plástico.", "Cierra el depósito.", "Va arriba del depósito.", "placaDiaT")):
    pieza(clave, nombre, "hDepositoTrasero", S, (que, uso, donde), [apoyo], T, (parte,), pos=DEP, tapa=["diafragmaT", "placaDiaT"] if parte == "tapa" else ())
con = (BM[0] - 2.4, BM[1] + 2.4, BM[2])
cable("mangDep", "Manguera del depósito", "manguera", S, [(-37, 57.4, 15.8), (-36, 53, 17), (-33.6, 48, 18.6), con], ("Manguera de hule.", "Baja el líquido del depósito a la bomba.", "Va del depósito a la bomba."), ["depositoT", "conectorBT"], T)
serie(2, "clipDep", "Seguro de la manguera del depósito", "hAroMuelle", S, ("Aro elástico.", "Sujeta la manguera.", "Va en cada punta."), ["mangDep"], T, args=lambda i: (0.56, 0.42, 0.3), pos=lambda i: ((-37, 57, 15.8), (con[0] - 0.5, con[1] + 0.3, con[2]))[i], giro=lambda i: ((90, 0, 0), (0, 90, 0))[i])
BA, BB, MB = (BM[0], BM[1] + 6.6, BM[2]), (-19, 90, 8), m(-1.4, 3, 3)
cable("mangTrasA", "Manguera A del freno trasero", "manguera", S, [BA, (-29, 53, 17.4), (-27, 62, 15.2), (-16, 76, 12), (0, 90, 10), (18, 92, 6), (23, 93, 3)], ("Manguera reforzada.", "Lleva la presión de la bomba al módulo ABS.", "Sube por el lado derecho del chasis."), ["bombaT", "modulador", "cuadro"], T)
cable("mangTrasB", "Manguera B del freno trasero", "manguera", S, [(23, 93, 2), (16, 92, 4), (-2, 88, 9), (-20, 72, 11), (-29, 56, 11.6), (-36, 46, 13), (-56, 41.4, 13), MB], ("Manguera reforzada.", "Lleva la presión del módulo ABS a la mordaza trasera.", "Baja por el basculante."), ["modulador", "mordazaT", "basculante"], T)
serie(3, "pernoHuecoT", "Perno hueco del freno trasero", "hPerno", S, ("Perno con un agujero por dentro.", "Une la manguera y deja pasar el líquido.", "Va en cada punta de las mangueras."), ["mangTrasA", "mangTrasB"], T, args=lambda i: (1.8, 0.38), pos=lambda i: (BA, MB, (23, 93, 3))[i])
serie(6, "cobreT", "Arandela de cobre del freno trasero", "arandela", S, ("Aro de cobre.", "Sella la unión de la manguera.", "Va a cada lado del conector."), ["mangTrasA", "mangTrasB"], T, args=lambda i: (0.72, 0.4, 0.12, "cobre"), pos=lambda i: (*(BA, MB, (23, 93, 3))[i // 2][:2], round((BA, MB, (23, 93, 3))[i // 2][2] - 0.35 + 0.7 * (i % 2), 2)))
serie(2, "guiaMangT", "Guía de la manguera trasera", "hGrapaCable", S, ("Grapa de acero.", "Sujeta la manguera al basculante.", "Va en el brazo derecho."), ["mangTrasB"], T, pos=lambda i: ((-44, 43.4, 12.6), (-60, 41.6, 12.6))[i], sujeta="1 perno")
cable("tuboAbsB", "Tubo B del módulo ABS", "tuboAcero", S, [(24, 92.6, 2.6), (25, 95, 3), (27, 95.4, 1.4), (27, 92.4, 1)], ("Tubo de acero.", "Une el módulo con la manguera.", "Va sobre el módulo ABS."), ["modulador"], T)
cable("tuboAbsC", "Tubo C del módulo ABS", "tuboAcero", S, [(24, 92.6, -2.6), (25, 95, -3), (27, 95.4, -1.4), (27, 92.4, -1)], ("Tubo de acero.", "Une el módulo con la manguera.", "Va sobre el módulo ABS."), ["modulador"], T)
