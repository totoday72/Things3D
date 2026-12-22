"""Rueda trasera, freno, transmision por cadena y guardabarros."""
from ._moto import pieza, serie

T = "trasera"
RUEDA = (-61.6, 29.2, 0)


def eje(z):
    return (-61.6, 29.2, z)


S = "Rueda trasera"
pieza("rinTras", "Rin trasero de aleación (17 × 1.60)", "rin", S,
      ("Rueda de aluminio fundido de cinco brazos.",
       "Sostiene la llanta y recibe la fuerza del motor. Lleva el tambor de freno de 130 mm.",
       "Gira sobre el eje, entre los brazos del basculante."), ["basculante", "ejePivote"], T, (False,), pos=RUEDA)
pieza("camaraTras", "Cámara trasera", "camara", S,
      ("Tubo de hule con válvula.", "Guarda el aire: 225 kPa con una persona y 280 kPa con dos.",
       "Va entre el rin y la llanta."), ["rinTras"], T, (24.9, 2.7), pos=RUEDA)
pieza("llantaTras", "Llanta trasera 3.00-17", "llanta", S,
      ("Cubierta de hule con tacos.", "Empuja la moto contra el camino y soporta la mayor carga.",
       "Se monta en el rin, con la cámara adentro."), ["camaraTras"], T, (29.2, 7.6, True), pos=RUEDA, tapa=["camaraTras"])
serie(2, "rodTras", "Rodamiento trasero", "rodamiento", S,
      ("Rodamiento de bolas.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza del rin."),
      ["rinTras"], T, args=lambda i: (2.1, 0.75, 1.1), pos=lambda i: eje((0.6, -4.1)[i]))
pieza("espaciadorTras", "Separador de rodamientos trasero", "espaciador", S,
      ("Tubo de acero.", "Mantiene la distancia entre los dos rodamientos.", "Va dentro de la maza."),
      ["rodTras1"], T, (3.5,), pos=eje(-1.2))

S = "Freno trasero"
INV = (0, 0, 180)
pieza("platoFrenoTras", "Plato del freno trasero", "platoFreno", S,
      ("Tapa redonda de aluminio.", "Cierra el tambor y sostiene las zapatas.",
       "Va del lado derecho; un brazo la une al basculante para que no gire."), ["rinTras"], T, (1,), pos=RUEDA, giro=INV)
pieza("zapatasTras", "Zapatas traseras (juego)", "zapatas", S,
      ("Dos medias lunas forradas con material de fricción.",
       "Se abren contra el tambor y detienen la rueda.", "Van montadas en el plato de freno."),
      ["platoFrenoTras"], T, (1,), pos=RUEDA)
serie(2, "resorteFrenoTras", "Resorte de zapatas trasero", "resorteFreno", S,
      ("Resorte de tensión.", "Cierra las zapatas al soltar el pedal.", "Une las dos zapatas."),
      ["zapatasTras"], T, args=lambda i: (1,), pos=lambda i: (-61.6, 29.2 + (2.4, -2.4)[i], 0))
pieza("levaFrenoTras", "Leva del freno trasero", "levaFreno", S,
      ("Eje corto con la punta plana.", "Al girar separa las zapatas.", "Atraviesa el plato de freno."),
      ["platoFrenoTras"], T, (1,), pos=RUEDA, giro=INV)
pieza("indicadorTras", "Indicador de desgaste trasero", "indicadorFreno", S,
      ("Aguja de lámina.", "Muestra por fuera cuánto material les queda a las zapatas.",
       "Va en la leva, junto al plato."), ["levaFrenoTras"], T, (1,), pos=RUEDA, giro=INV)
pieza("palancaFrenoTras", "Brazo del freno trasero", "palancaFreno", S,
      ("Palanca corta de acero.", "La varilla del pedal la jala y hace girar la leva.",
       "Se aprieta en la punta de la leva."), ["indicadorTras"], T, (1, -30), pos=RUEDA, giro=INV,
      sujeta="1 perno y 1 tuerca")
pieza("brazoReaccion", "Brazo de reacción", "brazoReaccion", S,
      ("Barra plana de acero.", "Impide que el plato gire junto con la rueda al frenar.",
       "Une el plato de freno con el basculante."), ["platoFrenoTras", "basculante"], T, pos=(-55.4, 32.6, 6.7),
      giro=(0, 0, 163.5), sujeta="2 pernos, 2 tuercas y 2 chavetas")

S = "Transmisión final"
serie(4, "gomaMaza", "Goma de la maza", "amortiguadorMaza", S,
      ("Bloque de hule en forma de cuña.", "Suaviza los tirones entre la cadena y la rueda.",
       "Van dentro del lado izquierdo del rin."), ["rinTras"], T, pos=lambda i: RUEDA, giro=lambda i: (0, 0, i * 90))
pieza("portaCorona", "Porta corona", "portaCorona", S,
      ("Disco de aluminio con cuatro aletas.", "Recibe la fuerza de la corona y la pasa al rin por medio de las gomas.",
       "Entra entre las cuatro gomas de la maza."), [f"gomaMaza{i}" for i in range(1, 5)], T, pos=RUEDA, giro=(0, 0, 45),
      tapa=[f"gomaMaza{i}" for i in range(1, 5)])
pieza("rodCorona", "Rodamiento del porta corona", "rodamiento", S,
      ("Rodamiento de bolas.", "Mantiene centrada la corona.", "Va en el centro del porta corona."),
      ["portaCorona"], T, (2.05, 0.9, 1.1), pos=eje(-6))
pieza("retenCorona", "Retén del porta corona", "reten", S,
      ("Aro de hule.", "Protege el rodamiento del agua y el polvo.", "Va por fuera del rodamiento."),
      ["rodCorona"], T, (2.05, 1.05, 0.45), pos=eje(-6.5))
pieza("ejeCorona", "Buje de la corona", "espaciador", S,
      ("Tubo de acero.", "Da apoyo interior al rodamiento de la corona.", "Va dentro del porta corona."),
      ["rodCorona"], T, (3.4,), pos=eje(-6.2))
pieza("corona", "Corona trasera (42 dientes)", "corona", S,
      ("Rueda dentada de 42 dientes.",
       "Recibe la fuerza de la cadena. Con el piñón de 14, multiplica la fuerza por tres.",
       "Se atornilla al porta corona, del lado izquierdo."), ["portaCorona"], T, pos=RUEDA,
      sujeta="4 pernos y 4 tuercas")
pieza("cadena", "Cadena de transmisión (420, 113 eslabones)", "cadenaFinal", S,
      ("Cadena de rodillos DID 420AD.", "Lleva la fuerza del motor a la rueda trasera. Se lubrica seguido.",
       "Une el piñón del motor con la corona."), ["corona", "pinon"], T)
pieza("eslabon", "Eslabón de unión", "eslabon", S,
      ("Eslabón desmontable con seguro.", "Cierra la cadena y permite quitarla.",
       "Une los dos extremos de la cadena."), ["cadena"], T, pos=(-36, 37.58, -6.68), giro=(0, 0, -0.27))
S = "Rueda trasera"
serie(2, "collarTras", "Buje lateral trasero", "espaciador", S,
      ("Tubo corto de acero.", "Centra la rueda entre los brazos del basculante.", "Van en el eje, uno a cada lado."),
      ["rinTras"], T, args=lambda i: (2.6,), pos=lambda i: eje((8.2, -8.6)[i]))
serie(2, "tensorCadena", "Tensor de la cadena trasera", "tensorCadena", S,
      ("Placa con un tornillo largo.", "Mueve la rueda hacia atrás para templar la cadena (juego de 25 a 35 mm).",
       "Va en la punta de cada brazo del basculante."), ["basculante"], T, args=lambda i: ((1, -1)[i],),
      pos=lambda i: RUEDA)
pieza("ejeTras", "Eje trasero", "ejeRueda", S,
      ("Perno largo de acero.", "Es el centro donde gira la rueda.",
       "Atraviesa el basculante, el freno, la maza y la corona."),
      ["platoFrenoTras", "portaCorona", "collarTras1", "collarTras2", "tensorCadena1", "tensorCadena2"], T, (25,), pos=RUEDA)
pieza("tuercaTras", "Tuerca del eje trasero", "tuerca", S,
      ("Tuerca de seguridad con anillo de nylon.", "Fija la rueda sin aflojarse con la vibración.",
       "Va en la punta izquierda del eje."), ["ejeTras"], T, pos=eje(-11.9), giro=(0, 180, 0), sujeta="2 arandelas")
pieza("guardabarrosTras", "Guardabarros trasero", "guardabarrosTrasero", "Guardabarros",
      ("Cubierta de plástico negro con una cola larga.", "Detiene el agua y el lodo que lanza la rueda.",
       "Se atornilla al cuadro, encima de la rueda."), ["cuadro"], T, sujeta="3 pernos con brida y 3 collarines")
