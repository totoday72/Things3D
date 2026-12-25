"""Direccion, horquilla, rueda delantera, manubrio y controles."""
from ._moto import cable, en_direccion as d, en_motor, pieza, serie

F, DIR = "frontal", "dir"
RUEDA = (63.9, 28.4, 0)


def eje(z):
    return (63.9, 28.4, z)


S = "Dirección"
for clave, nombre, r, y, giro, apoyo, donde in (
        ("pista2", "Pista inferior del cuadro", 2.5, 67.6, 180, "cuadro", "Entra a presión abajo del tubo de dirección."),
        ("pista3", "Pista superior del cuadro", 2.5, 81.9, 0, "cuadro", "Entra a presión arriba del tubo de dirección.")):
    pieza(clave, nombre, "pista", S,
          ("Aro de acero endurecido con un canal curvo.", "Es el camino por donde ruedan las bolas de la dirección.",
           donde), [apoyo], F, (r,), DIR, (0, y, 0), (giro, 0, 0), tipo="pistaCuadro", cantidad=2)
pieza("pista1", "Pista del puente inferior", "pista", S,
      ("Aro de acero endurecido.", "Forma el rodamiento de abajo junto con las bolas.",
       "Va en la base del eje del puente inferior."), ["puenteInferior"], F, (2.4,), DIR, (0, 66.1, 0))
pieza("puenteInferior", "Puente inferior con eje de dirección", "puenteInferior", "Horquilla",
      ("Soporte de acero con un eje vertical.", "Une las dos barras de la horquilla y gira dentro del cuadro.",
       "Su eje entra por debajo del tubo de dirección."), ["cuadro"], F, (), DIR, sujeta="2 pernos con arandela")
serie(2, "canastilla", "Canastilla de bolas", "canastilla", S,
      ("Aro con bolas de acero.", "Deja que el manubrio gire suave a pesar de la carga.",
       "Van entre las pistas, una arriba y otra abajo."), ["puenteInferior", "pista2", "pista3"], F,
      marco=DIR, pos=lambda i: (0, (67.1, 82.9)[i], 0))
pieza("pista4", "Pista superior del eje", "pista", S,
      ("Aro de acero endurecido.", "Cierra el rodamiento de arriba.", "Se coloca sobre las bolas superiores."),
      ["canastilla2"], F, (2.4,), DIR, (0, 83.1, 0))
pieza("tapaPista", "Cubierta de la pista", "tapaPista", S,
      ("Tapa redonda de lámina.", "Protege las bolas del polvo y el agua.", "Va sobre la pista superior."),
      ["pista4"], F, (), DIR, (0, 83.3, 0))
serie(2, "tuercaDir", "Tuerca de dirección", "tuercaDireccion", S,
      ("Tuerca redonda con ranuras.", "Ajusta la dirección para que no tenga juego ni quede dura.",
       "Se enroscan en el eje, una contra otra."), ["tapaPista"], F, marco=DIR,
      pos=lambda i: (0, 83.6 + i * 0.75, 0), sujeta="arandelas especiales")

S = "Horquilla"
for i, (s, lado) in enumerate(((1, "derecha"), (-1, "izquierda")), 1):
    lado_o = lado[:-1] + "o"
    pieza(f"barra{i}", f"Barra interior {lado}", "barraInterior", S,
          ("Tubo de acero cromado.", "Se desliza dentro de la botella para absorber los golpes (120 mm de recorrido).",
           "Se aprieta en los dos puentes de la dirección."), ["puenteInferior"], F, (s,), DIR,
          tipo="barraInterior", cantidad=2)
    pieza(f"cilindroHorq{i}", f"Cilindro amortiguador {lado_o}", "cilindroHorquilla", S,
          ("Tubo perforado con un anillo y un resorte de rebote.",
           "Obliga al aceite a pasar por agujeros pequeños y así frena el rebote.",
           "Va dentro de la barra, atornillado al fondo de la botella."), [f"barra{i}"], F, (s,), DIR,
          tipo="cilindroHorq", cantidad=2, sujeta="1 perno hexagonal y 1 empaque")
    pieza(f"resorteHorq{i}", f"Resorte de horquilla {lado_o}", "resorteHorquilla", S,
          ("Resorte largo de acero.", "Sostiene el peso del frente y absorbe los baches.",
           "Va dentro de la barra interior."), [f"cilindroHorq{i}"], F, (s,), DIR,
          tipo="resorteHorq", cantidad=2)
    pieza(f"botella{i}", f"Botella {lado}", "botella", S,
          ("Tubo exterior de aluminio.", "Guarda el aceite y sostiene el eje de la rueda y el guardabarros.",
           "Se desliza sobre la barra interior."), [f"resorteHorq{i}"], F, (s,), DIR, cantidad=1,
          tapa=[f"cilindroHorq{i}", f"resorteHorq{i}"])
    pieza(f"retenHorq{i}", f"Retén de aceite {lado_o}", "retenHorquilla", S,
          ("Aro de hule con labio doble.", "Evita que se fugue el aceite de la horquilla.",
           "Entra a presión en la boca de la botella."), [f"botella{i}"], F, (s,), DIR, (0, 56.3, 0),
          tipo="retenHorq", cantidad=2)
    pieza(f"seguroHorq{i}", f"Seguro del retén {lado_o}", "seguroHorquilla", S,
          ("Aro de alambre.", "Traba el retén para que la presión no lo saque.",
           "Va en una ranura, encima del retén."), [f"retenHorq{i}"], F, (s,), DIR, (0, 57.4, 0),
          tipo="seguroHorq", cantidad=2)
    pieza(f"guardapolvo{i}", f"Guardapolvo {lado_o}", "guardapolvo", S,
          ("Tapa de hule.", "Impide que la tierra llegue al retén.",
           "Cubre la boca de la botella."), [f"seguroHorq{i}"], F, (s,), DIR, (0, 57.2, 0),
          tipo="guardapolvo", cantidad=2, tapa=[f"retenHorq{i}", f"seguroHorq{i}"])
S = "Dirección"
pieza("soporteFaro", "Soporte del faro", "soporteFaro", S,
      ("Par de orejas de lámina unidas a dos tubos.", "Sostiene el faro delante de la horquilla.",
       "Envuelve las barras, entre los dos puentes."), ["barra1", "barra2"], F, (), DIR)
pieza("puenteSuperior", "Puente superior", "puenteSuperior", S,
      ("Placa de aluminio con tres agujeros.", "Une por arriba las barras y el eje de dirección, y sostiene el manubrio.",
       "Va encima de todo el conjunto."), ["soporteFaro", "tuercaDir2"], F, (), DIR,
      sujeta="1 tuerca de corona y pernos", tapa=["tuercaDir1", "tuercaDir2", "tapaPista"])
pieza("guiaCable", "Guía de cables", "guiaCable", S,
      ("Aro de alambre.", "Ordena los cables para que no se atoren al girar.",
       "Se atornilla al frente del puente."), ["puenteSuperior"], F, (), DIR, (10, 86, 6), sujeta="1 tornillo con arandela")
for i, s in enumerate((1, -1), 1):
    pieza(f"mordazaAbajo{i}", f"Base del manubrio {i}", "soporteManubrio", S,
          ("Pieza de aluminio con media caña.", "Es la mitad inferior de la mordaza que sujeta el manubrio.",
           "Se atornilla al puente superior."), ["puenteSuperior"], F, ("abajo", s), DIR,
          tipo="mordazaAbajo", cantidad=2)
S = "Manubrio y controles"
pieza("manubrio", "Manubrio", "manubrio", S,
      ("Tubo de acero negro y doblado.", "Con él se dirige la moto. Sostiene los controles.",
       "Se apoya en las dos bases del puente superior."), ["mordazaAbajo1", "mordazaAbajo2"], F, (), DIR)
for i, s in enumerate((1, -1), 1):
    pieza(f"mordazaArriba{i}", f"Tapa del manubrio {i}", "soporteManubrio", "Dirección",
          ("Pieza de aluminio con media caña.", "Aprieta el manubrio contra su base.",
           "Va encima del manubrio."), ["manubrio"], F, ("arriba", s), DIR, tipo="mordazaArriba",
          cantidad=2, sujeta="2 pernos con brida")

# ---------- Rueda delantera ----------
S = "Rueda delantera"
pieza("rinDel", "Rin delantero de aleación (17 × 1.40)", "rin", S,
      ("Rueda de aluminio fundido de cinco brazos.",
       "Sostiene la llanta. Por dentro lleva el tambor de freno de 130 mm.",
       "Gira sobre el eje, entre las dos botellas."), ["botella1", "botella2"], F, (True,), pos=RUEDA)
pieza("camaraDel", "Cámara delantera", "camara", S,
      ("Tubo de hule con válvula.", "Guarda el aire a presión: 175 kPa en frío.",
       "Va entre el rin y la llanta."), ["rinDel"], F, (24.6, 2.5), pos=RUEDA)
pieza("llantaDel", "Llanta delantera 2.75-17", "llanta", S,
      ("Cubierta de hule con surcos a lo largo.", "Agarra el camino y da dirección a la moto.",
       "Se monta en el rin, con la cámara adentro."), ["camaraDel"], F, (28.4, 6.9, False), pos=RUEDA,
      tapa=["camaraDel"])
serie(2, "rodDel", "Rodamiento delantero", "rodamiento", S,
      ("Rodamiento de bolas.", "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza del rin."),
      ["rinDel"], F, args=lambda i: (2.1, 0.75, 1.1), pos=lambda i: eje((3, -1.6)[i]))
pieza("espaciadorDel", "Separador de rodamientos delantero", "espaciador", S,
      ("Tubo de acero.", "Mantiene la distancia entre los dos rodamientos.", "Va dentro de la maza."),
      ["rodDel1"], F, (3.4,), pos=eje(1.2))
pieza("retenDel", "Retén de la rueda delantera", "reten", S,
      ("Aro de hule.", "Protege el rodamiento del agua y el polvo.", "Va en el lado derecho de la maza."),
      ["rodDel1"], F, (2.1, 0.95, 0.5), pos=eje(4.1))
pieza("guardapolvoDel", "Tapa de la maza", "guardapolvoMaza", S,
      ("Tapa redonda de plástico.", "Cubre el centro de la rueda.", "Va del lado derecho del rin."),
      ["retenDel"], F, pos=eje(4.5), tapa=["retenDel"])
pieza("collarDel", "Buje lateral delantero", "espaciador", S,
      ("Tubo corto de acero.", "Separa la rueda de la botella.", "Va en el eje, del lado derecho."),
      ["guardapolvoDel"], F, (1.8,), pos=eje(6.4))
S = "Freno delantero"
pieza("platoFrenoDel", "Plato del freno delantero", "platoFreno", S,
      ("Tapa redonda de aluminio.", "Cierra el tambor y sostiene las zapatas.",
       "Va del lado izquierdo; una ranura la traba en la botella para que no gire."), ["rinDel"], F, (-1,), pos=RUEDA)
pieza("zapatasDel", "Zapatas delanteras (juego)", "zapatas", S,
      ("Dos medias lunas forradas con material de fricción.",
       "Se abren contra el tambor y detienen la rueda.", "Van montadas en el plato de freno."),
      ["platoFrenoDel"], F, (-1,), pos=RUEDA, tipo="zapatasDel")
serie(2, "resorteFrenoDel", "Resorte de zapatas delantero", "resorteFreno", S,
      ("Resorte de tensión.", "Cierra las zapatas al soltar el freno.", "Une las dos zapatas."),
      ["zapatasDel"], F, args=lambda i: (-1,), pos=lambda i: (63.9, 28.4 + (2.4, -2.4)[i], 0))
pieza("levaFrenoDel", "Leva del freno delantero", "levaFreno", S,
      ("Eje corto con la punta plana.", "Al girar separa las zapatas.", "Atraviesa el plato de freno."),
      ["platoFrenoDel"], F, (-1,), pos=RUEDA, sujeta="1 retén")
pieza("indicadorDel", "Indicador de desgaste delantero", "indicadorFreno", S,
      ("Aguja de lámina.", "Muestra por fuera cuánto material les queda a las zapatas.",
       "Va en la leva, junto al plato."), ["levaFrenoDel"], F, (-1,), pos=RUEDA)
pieza("palancaFrenoDel", "Brazo del freno delantero", "palancaFreno", S,
      ("Palanca corta de acero.", "El cable la jala y hace girar la leva.", "Se aprieta en la punta de la leva."),
      ["indicadorDel"], F, (-1, -60), pos=RUEDA, sujeta="1 perno y 1 tuerca")
S = "Rueda delantera"
pieza("engraneVel", "Engrane del velocímetro", "engraneVel", S,
      ("Rueda dentada de plástico.", "Gira con la rueda para medir la velocidad.", "Va dentro del plato de freno."),
      ["platoFrenoDel"], F, pos=eje(-4.6))
pieza("sinfinVel", "Piñón del velocímetro", "sinfinVel", S,
      ("Eje pequeño con rosca y su buje.", "Toma el giro del engrane y lo pasa al cable.",
       "Va en el plato de freno, de donde sale el cable."), ["engraneVel"], F, pos=(61.6, 28.6, -4.6), sujeta="1 buje y 1 arandela")
pieza("ejeDel", "Eje delantero", "ejeRueda", S,
      ("Perno largo de acero.", "Es el centro donde gira la rueda.", "Atraviesa las botellas, el freno y la maza."),
      ["rinDel", "platoFrenoDel", "collarDel"], F, (23,), pos=RUEDA)
pieza("tuercaDel", "Tuerca del eje delantero", "tuerca", S,
      ("Tuerca de seguridad con anillo de nylon.", "Fija el eje sin aflojarse con la vibración.",
       "Va en la punta izquierda del eje."), ["ejeDel"], F, pos=eje(-11), giro=(0, 180, 0), sujeta="1 arandela")
pieza("guardabarrosDel", "Guardabarros delantero", "guardabarrosDelantero", "Guardabarros",
      ("Lámina de plástico pintada.", "Evita que la rueda lance agua y lodo al motor y al conductor.",
       "Se atornilla entre las dos botellas."), ["botella1", "botella2"], F, sujeta="4 pernos con brida y 4 collarines")

# ---------- Controles ----------
S = "Manubrio y controles"
pieza("punoAcelerador", "Acelerador", "puno", S,
      ("Puño de hule sobre un tubo que gira.", "Al girarlo jala el cable que abre el carburador.",
       "Va en el lado derecho del manubrio."), ["manubrio"], F, (1,), DIR)
pieza("punoIzq", "Puño izquierdo", "puno", S,
      ("Funda de hule con estrías.", "Da agarre a la mano izquierda.", "Va en el lado izquierdo del manubrio."),
      ["manubrio"], F, (-1,), DIR)
for i, (s, lado, que, uso) in enumerate((
        (1, "derecha", "freno", "Acciona el freno delantero."),
        (-1, "izquierda", "embrague", "Desconecta el motor de la caja para arrancar y cambiar de velocidad.")), 1):
    pieza(f"soportePalanca{i}", f"Soporte de la palanca {lado}", "soportePalanca", S,
          ("Abrazadera de aluminio.", f"Sostiene la palanca de {que}, el cable y el espejo.",
           f"Se aprieta en el lado de la mano {lado}."), ["manubrio"], F, (s,), DIR, sujeta="1 perno con arandela")
    pieza(f"palanca{i}", f"Palanca de {que}", "palanca", S,
          ("Palanca de aluminio.", uso, f"Se articula en el soporte de la mano {lado}."),
          [f"soportePalanca{i}"], F, (s,), DIR, sujeta="1 perno y 1 tuerca con brida")
    pieza(f"cubrePalanca{i}", f"Funda de la palanca {lado}", "cubrePalanca", S,
          ("Capuchón de hule.", "Protege del agua la entrada del cable.", "Cubre el soporte de la palanca."),
          [f"palanca{i}"], F, (s,), DIR, cantidad=2)
    pieza(f"espejo{i}", f"Espejo {'derecho' if s > 0 else 'izquierdo'}", "espejo", S,
          ("Retrovisor con brazo de acero.", "Permite ver el tráfico de atrás sin voltear.",
           "Se enrosca en el soporte de la palanca."), [f"soportePalanca{i}"], F, (s,), DIR)

# ---------- Cables de control ----------
S = "Cables de control"
cable("cableAcelerador", "Cable del acelerador", "control", S,
      [d(-5.6, 105.4, 24), d(0, 104, 17), d(4, 96, 13), d(5, 86, 12.4), (36, 72, 8), (28, 65.4, 5.4),
       (10, 62.4, 4), (0, 63.4, 2), (-3.4, 63.2, 0.4), en_motor(-8.7, 26.6)],
      ("Cable de acero dentro de una funda.", "Une el puño con la cortina del carburador.",
       "Va del puño derecho al carburador, por debajo del tanque."), ["punoAcelerador", "carburador"], F)
cable("cableEmbrague", "Cable del embrague", "control", S,
      [d(-2.6, 105.4, -19.6), d(2, 102, -16), d(5, 94, -12.8), d(6, 84, -12.6), (36, 70, -8), (30, 62.6, -5),
       (25, 57.5, 3), (20, 54, 9), (8, 48.4, 9), en_motor(-5.6, 13.3, 6), en_motor(-6, 13.2, 4.6)],
      ("Cable de acero dentro de una funda.", "Lleva el movimiento de la palanca al embrague.",
       "Va de la palanca izquierda a la tapa derecha del motor."), ["palanca2", "tapaEmbrague"], F)
cable("cableFreno", "Cable del freno delantero", "control", S,
      [d(-2.6, 105.4, 19.6), d(2, 101, 15), d(4, 92, 13), d(6.5, 80, 12.8), d(10.4, 70, 9), d(10.8, 66, 0), d(10, 58, -10.6),
       d(9.6, 46, -11.4), (69.6, 42, -8.6), (69.2, 36.8, -7.4)],
      ("Cable de acero con resorte, pasador y tuerca de ajuste.", "Lleva la fuerza de la mano al freno delantero.",
       "Va de la palanca derecha al brazo del freno."), ["palanca1", "palancaFrenoDel"], F)
cable("cableVel", "Cable del velocímetro", "control", S,
      [d(14.8, 95, -5.4), d(10.6, 90.4, -8.2), d(8.4, 80, -12), d(6, 70, -12.4), d(3, 62, -12), d(2, 48, -11.8), (60.6, 36, -8), (61.6, 30.6, -4.8)],
      ("Cable que gira dentro de una funda.", "Lleva el giro de la rueda hasta el velocímetro.",
       "Va del plato del freno delantero al tablero."), ["sinfinVel", "velocimetro"], F)
