"""Carroceria del Rio: monocasco, paneles, vidrios, defensas, puertas, cofre y cajuela."""
from ._rio import ARRIBA, ATRAS, DERECHA, FRENTE, forma, par, pieza, varias

C = {"grupos": "carroceria"}
CI = {"grupos": ("carroceria", "interior")}
SOLD = " En el vehículo real va soldado."

# ---------- Monocasco ----------
S = "Monocasco"
pieza("piso", "Panel del piso central", "krPiso", S,
      ("Lámina de acero estampada con nervios y un túnel al centro.",
       "Es la base del vehículo: une los costados y soporta los asientos.",
       "Va entre las dos filas de puertas. Por el túnel pasan el escape y los cables del freno de mano."), args=("cen",), mira=ARRIBA,
      grupos=("carroceria", "interior", "chasis"))
pieza("pisoDel", "Panel del piso delantero", "krPiso", S,
      ("Continuación del piso hasta la pared del motor.", "Sostiene los pies del conductor y del acompañante.",
       "Va delante del piso central." + SOLD), ["piso"], args=("del",), mira=ARRIBA, **CI)
pieza("pisoTras", "Panel del piso trasero", "krPiso", S,
      ("Piso elevado de la cajuela, con un pozo redondo para la llanta de repuesto.",
       "Soporta el asiento trasero y el equipaje. Debajo van el tanque y el eje trasero.",
       "Va detrás del piso central." + SOLD), ["piso"], args=("tras",), mira=ARRIBA, **CI)
pieza("cortafuego", "Pared cortafuego", "krTablero", S,
      ("Pared de acero con aislante contra el ruido y el calor.", "Separa el motor de la cabina.",
       "Va al frente del piso. La atraviesan la columna de dirección, los pedales y los cables." + SOLD), ["pisoDel"], mira=FRENTE, **CI)
pieza("cubretablero", "Panel del vierteaguas", "krCubretablero", S,
      ("Panel hueco bajo el parabrisas.", "Recoge el agua de lluvia y deja entrar aire a la cabina.",
       "Va sobre la pared cortafuego." + SOLD), ["cortafuego"], mira=ARRIBA, **C)
par("faldon", "Faldón interior delantero", "krFaldon", S,
    ("Lateral del compartimiento del motor, con el larguero y la torre del amortiguador.",
     "Absorbe los choques de frente y recibe la carga de la suspensión delantera.",
     "Sale de la pared cortafuego hacia adelante." + SOLD), ["cortafuego"], **C)
pieza("soporteRadiador", "Soporte del radiador", "krSoporteRadiador", S,
      ("Marco plástico reforzado al frente.", "Une los dos faldones y sostiene el radiador, los faros y el seguro del cofre.",
       "Cierra el frente del compartimiento del motor."), ["faldonDer", "faldonIzq"], sujeta="pernos a los faldones", mira=FRENTE, **C)
par("refuerzoEstribo", "Refuerzo del estribo", "krRefuerzoEstribo", S,
    ("Viga cerrada de acero de alta resistencia.", "Da rigidez al piso y protege en un choque lateral.", "Va dentro del estribo." + SOLD),
    ["piso"], **C)
par("lateral", "Panel lateral con pilares", "krLateral", S,
    ("Marco de acero con los pilares y el larguero del techo.", "Forma los huecos de las puertas y sostiene el techo.",
     "Va de la base del parabrisas a la luneta." + SOLD), ["piso", "cortafuego"], **CI)
par("estribo", "Panel exterior del estribo", "krEstribo", S,
    ("Lámina del color de la carrocería que cierra el costado por debajo de las puertas.", "Cubre el refuerzo y completa la viga lateral.",
     "Va bajo las dos puertas." + SOLD), ["refuerzoEstribo*", "lateral*"], tapa=["refuerzoEstribo*"], **C)
par("costadoInt", "Paso de rueda trasero", "krCostadoInt", S,
    ("Lámina en forma de arco con el asiento del amortiguador.", "Separa la rueda trasera de la cajuela y recibe la carga del amortiguador.",
     "Va a cada lado del piso trasero." + SOLD), ["pisoTras"], **C)
pieza("bandeja", "Panel de la bandeja trasera", "krBandeja", S,
      ("Lámina horizontal con dos huecos redondos para las bocinas.", "Une los dos costados y separa la cabina de la cajuela.",
       "Va detrás del respaldo trasero, bajo la luneta." + SOLD), ["costadoIntDer", "costadoIntIzq"], mira=ARRIBA, **CI)
pieza("panelTras", "Panel trasero", "krPanelTras", S,
      ("Panel vertical bajo la tapa de la cajuela.", "Cierra la parte trasera y recibe el seguro de la cajuela.",
       "Va al final del piso trasero." + SOLD), ["pisoTras"], mira=ATRAS, **C)
par("costado", "Guardafango trasero", "krCostado", S,
    ("Panel exterior que rodea la rueda trasera y llega hasta el farol.", "Da forma al costado y une el techo con el piso.",
     "Va detrás de la puerta trasera." + SOLD), ["costadoInt*", "lateral*", "panelTras"], tapa=["costadoInt*"], **C)
for i, x in enumerate((6, -30, -68)):
    pieza(f"travesanoTecho{i + 1}", f"Travesaño del techo {i + 1}", "krTravesanoTecho", S,
          ("Tira de acero curva.", "Evita que el techo se hunda.", "Va de lado a lado, debajo del techo." + SOLD),
          ["lateralDer", "lateralIzq"], args=(x,), cantidad=3, mira=ARRIBA, **C)
pieza("techo", "Panel del techo", "krTecho", S,
      ("Lámina grande con una moldura de hule a cada lado.", "Cubre la cabina y da rigidez a todo el conjunto.",
       "Va sobre los largueros laterales." + SOLD), ["lateralDer", "lateralIzq", "travesanoTecho1", "travesanoTecho2", "travesanoTecho3"],
      tapa=["travesanoTecho1", "travesanoTecho2", "travesanoTecho3"], mira=ARRIBA, **C)

# ---------- Frente ----------
S = "Frente"
pieza("viga", "Viga de la defensa delantera", "krViga", S,
      ("Travesaño de acero curvo.", "Recibe el golpe en un choque de frente y lo reparte a los largueros.",
       "Va detrás de la cubierta de la defensa."), ["soporteRadiador"], args=(False,), sujeta="pernos a los largueros", mira=FRENTE, **C)
pieza("absorbedor", "Absorbedor de la defensa delantera", "krAbsorbedor", S,
      ("Bloque de espuma rígida.", "Se aplasta y absorbe los golpes leves.", "Va pegado al frente de la viga."),
      ["viga"], args=(False,), mira=FRENTE, **C)
par("salpicadera", "Guardapolvo delantero", "krSalpicadera", S,
    ("Forro de plástico en forma de arco.", "Evita que la rueda lance agua y piedras al motor.", "Va dentro del arco de la rueda delantera."),
    ["faldon*"], args=(False,), sujeta="tornillos y grapas", **C)
par("guardabarros", "Guardabarros delantero", "krGuardabarros", S,
    ("Panel exterior de lámina, con la punta que baja entre el faro y la rueda.", "Cubre la rueda delantera.",
     "Va entre el faro y la puerta."), ["faldon*", "salpicadera*", "soporteRadiador"], sujeta="pernos por arriba, por dentro y abajo", **C)
pieza("defensaDel", "Cubierta de la defensa delantera", "krDefensaDel", S,
      ("Cubierta plástica del color de la carrocería, con la parrilla arriba y una toma de aire ancha abajo.",
       "Da forma al frente, tapa la viga y protege de golpes leves.", "Va de una rueda delantera a la otra, bajo los faros."),
      ["viga", "absorbedor", "guardabarrosDer", "guardabarrosIzq"], tapa=["viga", "absorbedor"],
      sujeta="pernos, tornillos y grapas", mira=FRENTE, **C)
pieza("tomaInferior", "Rejilla inferior de la defensa", "krTomaInferior", S,
      ("Rejilla negra de barras horizontales.", "Deja pasar aire al radiador y detiene hojas y piedras.",
       "Va en la abertura baja de la defensa."), ["defensaDel"], mira=FRENTE, **C)
par("biselNiebla", "Bisel del antiniebla", "krBiselNiebla", S,
    ("Panel plástico negro con un hueco redondo.", "Rodea el faro antiniebla y cierra la esquina de la defensa.",
     "Va a cada lado de la rejilla inferior."), ["defensaDel"], sujeta="grapas", mira=FRENTE, **C)
par("cromoNiebla", "Moldura cromada del antiniebla", "krCromoNiebla", S,
    ("Tira cromada que sube hacia el costado.", "Adorna la defensa y remata el borde del bisel.", "Va sobre el faro antiniebla."),
    ["biselNiebla*"], genero="a", sujeta="grapas", mira=FRENTE, **C)
pieza("portaPlaca", "Soporte de la placa delantera", "krPortaPlaca", S,
      ("Base plástica negra.", "Sostiene la placa delantera.", "Va al centro de la defensa, entre la parrilla y la rejilla."),
      ["defensaDel"], sujeta="tornillos", mira=FRENTE, **C)
pieza("mallaParrilla", "Malla de la parrilla", "krMallaParrilla", "Parrilla",
      ("Malla plástica negra con dibujo de panal.", "Deja entrar el aire que enfría el radiador.",
       "Va detrás del marco cromado."), ["defensaDel"], mira=FRENTE, **C)
pieza("parrilla", "Marco cromado de la parrilla", "krParrilla", "Parrilla",
      ("Marco con el estrechamiento al centro que Kia llama «nariz de tigre».", "Da la cara típica de la marca y sujeta la malla.",
       "Va entre los dos faros."), ["mallaParrilla"], sujeta="grapas y tornillos", mira=FRENTE, **C)
pieza("emblemaDel", "Emblema delantero", "krEmblema", "Parrilla",
      ("Óvalo cromado con las letras KIA.", "Identifica la marca.", "Va al centro, entre la parrilla y el cofre."),
      ["defensaDel"], args=(5.6,), pos=(200.4, 78, 0), giro=(0, 0, 34), mira=FRENTE, **C)

# ---------- Cofre ----------
S = "Cofre"
par("bisagraCofre", "Bisagra del cofre", "krBisagra", S,
    ("Bisagra de acero.", "Permite que el cofre gire hacia arriba.", "Va entre el faldón y el cofre."),
    ["cubretablero"], args=(116, 95.6, 58, 0), genero="a", sujeta="2 pernos", **C)
pieza("cofre", "Cofre", "krCofre", S,
      ("Tapa de acero sobre el motor, con un refuerzo soldado por dentro.", "Da acceso al motor y dirige el aire hacia el parabrisas.",
       "Gira sobre dos bisagras junto al parabrisas."), ["bisagraCofreDer", "bisagraCofreIzq", "soporteRadiador"], puerta="cofre", mira=ARRIBA, **C)
pieza("aislanteCofre", "Aislante del cofre", "krAislanteCofre", S,
      ("Manta de fibra.", "Reduce el ruido y protege la pintura del calor del motor.", "Va por dentro del cofre."),
      ["cofre"], sujeta="grapas plásticas", puerta="cofre", mira=(0.6, -0.5, 0.6), **C)
forma("seguroCofre", "Seguro del cofre", [["caja", "galvanizado", [4, 6, 8], [0, 0, 0], 0.5], ["caja", "acero", [2.6, 4, 1], [2, 2, 0], 0.3],
      ["resorte", "oscuroMetal", 0.9, -3, 3, 6, 0.16]], S,
      ("Cerradura con gancho y resorte.", "Mantiene cerrado el cofre. Se libera con la palanca de la cabina.",
       "Va al centro del soporte del radiador."), ["soporteRadiador"], pos=(190.6, 77, 0), sujeta="3 pernos", mira=FRENTE, **C)
varias("topeCofre", "Tope del cofre", [["y", "hule", 1.4, 2], ["y", "hule", 0.7, 3, [0, -1.6, 0]]], S,
       ("Tope de hule.", "Evita que el cofre vibre o golpee al cerrar.", "Va en las esquinas del soporte del radiador."),
       [(186, 79.6, 38), (186, 79.6, -38)], ["soporteRadiador"], mira=FRENTE, **C)
forma("varillaCofre", "Varilla del cofre", [["tubo", "acero", [[0, 0, -42], [0, 0.6, 0], [0, 0, 34], [0, 2, 40]], 0.4], ["z", "hule", 0.8, 3, [0, 0, -30]]], S,
      ("Varilla de acero.", "Sostiene el cofre abierto.", "Descansa sobre el soporte del radiador."), ["soporteRadiador"], pos=(188, 79.6, 0), mira=FRENTE, **C)

# ---------- Vidrios ----------
S = "Vidrios"
pieza("parabrisas", "Parabrisas", "krParabrisas", S,
      ("Vidrio laminado: dos hojas con una película plástica en medio.", "Protege del viento. Si se rompe, no se deshace en pedazos.",
       "Va pegado al marco delantero."), ["lateralDer", "lateralIzq", "techo", "cubretablero"], sujeta="adhesivo de uretano", mira=FRENTE, **C)
pieza("molduraParabrisas", "Moldura del parabrisas", "krMolduraParabrisas", S,
      ("Tira de hule.", "Tapa la unión del vidrio con la carrocería.", "Rodea el parabrisas."), ["parabrisas"], mira=FRENTE, **C)
pieza("toldilla", "Rejilla del vierteaguas", "krToldilla", S,
      ("Cubierta plástica con rejillas.", "Deja entrar aire a la cabina y detiene las hojas.", "Va entre el cofre y el parabrisas."),
      ["parabrisas", "cubretablero"], mira=ARRIBA, **C)
pieza("luneta", "Vidrio trasero", "krLuneta", S,
      ("Vidrio templado con hilos calefactores.", "Deja ver hacia atrás; los hilos quitan el vaho.",
       "Va pegado entre el techo y la cajuela."), ["techo", "costadoDer", "costadoIzq", "bandeja"], sujeta="adhesivo de uretano", mira=ATRAS, **C)
pieza("molduraLuneta", "Moldura del vidrio trasero", "krMolduraLuneta", S,
      ("Tira de hule.", "Tapa la unión del vidrio con la carrocería.", "Rodea el vidrio trasero."), ["luneta"], mira=ATRAS, **C)

# ---------- Puertas ----------
for cual, pref, donde, x, xs in ((0, "del", "delantera", 88, (82, 50)), (1, "tras", "trasera", -21, (82, 54))):
    S = f"Puerta {donde}"
    P, T = f"{pref}*", pref.title()
    par(f"empaque{T}", f"Empaque de la puerta {donde}", "krEmpaquePuerta", S,
        ("Perfil hueco de hule.", "Impide que entren agua, polvo y ruido.", "Va en el borde del hueco de la puerta."),
        ["lateral*"], args=(cual,), **C)
    for n, (y, txt) in enumerate(zip(xs, ("superior", "inferior"))):
        par(f"bisagra{T}{n + 1}", f"Bisagra {txt} de la puerta {donde}", "krBisagra", S,
            ("Bisagra de acero con pasador.", "Permite que la puerta gire.", "Une la puerta con el pilar."), ["lateral*"],
            args=(x + 1, y, 75 if not cual else 78, 1), genero="a", sujeta="4 pernos", **C)
    par(f"puerta{T}", f"Puerta {donde}", "krPanelPuerta", S,
        ("Dos láminas de acero unidas, con el marco negro de la ventana.", "Da acceso a la cabina y protege en un choque lateral.",
         "Cuelga de dos bisagras."), [f"bisagra{T}1*", f"bisagra{T}2*"], args=(cual,), genero="a", puerta=P, **C)
    par(f"elevador{T}", f"Elevador del vidrio de la puerta {donde}",
        [["caja", "galvanizado", [3, 42, 1], [-9, 0, 0], 0.3], ["caja", "galvanizado", [3, 42, 1], [12, 0, 0], 0.3],
         ["tubo", "negro", [[-9, 20, 0.8], [2, 4, 0.8], [12, 20, 0.8]], 0.2], ["tubo", "negro", [[-9, -20, 0.8], [2, -4, 0.8], [12, -20, 0.8]], 0.2],
         ["z", "galvanizado", 4.4, 1.6, [2, -2, 0]], ["caja", "plastico", [5, 3, 1.6], [-9, 8, 0.6], 0.3], ["caja", "plastico", [5, 3, 1.6], [12, 8, 0.6], 0.3]], S,
        ("Dos rieles con cable de acero y poleas.", "Sube y baja el vidrio.", "Va dentro de la puerta."), [f"puerta{T}*"],
        pos=(32 if not cual else -58, 70, 79.4), sujeta="6 pernos", puerta=P, **C)
    par(f"motorVidrio{T}", f"Motor del elevador de la puerta {donde}",
        [["caja", "negro", [6, 6, 3.4], [0, 0, 0], 0.8], ["x", "acero", 2, 9, [6.6, 0.6, 0]], ["caja", "negro", [2.4, 2.4, 2.4], [-3, -3, 0], 0.3]], S,
        ("Motor eléctrico pequeño con engrane sin fin.", "Mueve el cable del elevador.", "Va atornillado al elevador."), [f"elevador{T}*"],
        pos=(34 if not cual else -56, 68, 76.4), sujeta="3 tornillos", puerta=P, grupos=("carroceria", "electrico"))
    par(f"vidrio{T}", f"Vidrio de la puerta {donde}", "krVidrioPuerta", S,
        ("Vidrio templado curvo. Al romperse se vuelve granos sin filo.", "Cierra la ventana.", "Sube y baja por los canales de la puerta."),
        [f"puerta{T}*", f"elevador{T}*"], args=(cual,), puerta=P, **C)
    par(f"vidrioFijo{T}", f"Vidrio fijo de la puerta {donde}", "krVidrioFijo", S,
        ("Vidrio templado pequeño que no se mueve.", "Completa la ventana donde el vidrio grande no puede bajar.",
         "Va en la esquina " + ("delantera" if not cual else "trasera") + " de la ventana."), [f"puerta{T}*"], args=(cual,), puerta=P, **C)
    par(f"varilla{T}", f"Burlete exterior de la puerta {donde}", "krVarillaVidrio", S,
        ("Tira de hule con felpa.", "Seca el vidrio y no deja entrar agua a la puerta.", "Va al pie de la ventana."), [f"puerta{T}*"],
        args=(cual,), puerta=P, **C)
    par(f"manija{T}", f"Manija exterior de la puerta {donde}", "krManija", S,
        ("Manija del color de la carrocería sobre un hueco ovalado.", "Abre la puerta desde afuera.", "Va arriba, en el borde trasero de la puerta."), [f"puerta{T}*"],
        args=(cual,), genero="a", sujeta="2 pernos", puerta=P, **C)
    par(f"cerradura{T}", f"Cerradura de la puerta {donde}",
        [["caja", "galvanizado", [3, 10, 6], [0, 0, 0], 0.5], ["caja", "plastico", [6, 8, 3], [4, -1, -1], 0.6], ["caja", "negroMate", [0.4, 3, 3.6], [-1.6, 0, 0], 0]], S,
        ("Mecanismo de cierre con actuador eléctrico.", "Traba la puerta contra el pilar.", "Va en el canto trasero de la puerta."), [f"puerta{T}*"],
        pos=(-16 if not cual else -101, 74 if not cual else 84, 78), sujeta="3 tornillos", genero="a", puerta=P, **C)
    par(f"freno{T}", f"Freno de la puerta {donde}",
        [["caja", "acero", [9, 1.6, 0.5], [0, 0, 0], 0.1], ["caja", "plastico", [2.6, 4, 3], [-1, 0, 0], 0.4], ["y", "acero", 0.4, 3, [4.4, 0, 0]]], S,
        ("Brazo de acero con muescas.", "Mantiene la puerta abierta en su posición.", "Va entre las dos bisagras."), [f"puerta{T}*"],
        pos=(82 if not cual else -27, 66, 76), sujeta="1 perno y 2 tuercas", puerta=P, **C)

par("vela", "Esquinero del espejo", "krVela", "Puerta delantera",
    ("Triángulo plástico negro.", "Alarga la línea de la ventana y tapa la unión con el pilar.", "Va delante de la puerta, sobre el guardabarros."),
    ["guardabarros*"], args=(0,), sujeta="grapas", **C)
par("velaTras", "Esquinero trasero de la ventana", "krVela", "Puerta trasera",
    ("Pieza plástica negra en punta.", "Alarga hacia atrás la línea de las ventanas.", "Va detrás de la puerta trasera, sobre el guardafango."),
    ["costado*"], args=(1,), sujeta="grapas", **C)
par("espejo", "Espejo lateral", "krEspejo", "Puerta delantera",
    ("Carcasa del color de la carrocería, abatible con motor, con direccional de luz LED.", "Deja ver hacia atrás por los costados y avisa los giros.",
     "Va sobre la puerta, con un brazo negro."),
    ["puertaDel*"], sujeta="3 tornillos", puerta="del*", grupos=("carroceria", "electrico"))
par("luna", "Luna del espejo", "krLunaEspejo", "Puerta delantera",
    ("Vidrio espejado con ajuste eléctrico.", "Refleja lo que viene detrás.", "Va dentro de la carcasa del espejo."),
    ["espejo*"], genero="a", puerta="del*", mira=(-1, 0.2, 0.7), **C)

# ---------- Cajuela ----------
S = "Cajuela"
par("bisagraCajuela", "Bisagra de la cajuela", "krBisagraCajuela", S,
    ("Brazo de acero en forma de cuello de cisne.", "Permite que la tapa gire hacia arriba.", "Va entre la bandeja trasera y la tapa."), ["bandeja"],
    genero="a", sujeta="2 pernos", puerta="cajuela", **C)
par("barraCajuela", "Barra de torsión de la cajuela",
    [["tubo", "acero", [[0, 0, 48], [0, 0.5, 20], [0, -0.5, -10], [0, 0, -44], [-3, -3, -46]], 0.35]], S,
    ("Varilla de acero que trabaja torcida, como un resorte.", "Compensa el peso de la tapa para que se quede abierta.", "Va de una bisagra a la otra, bajo la bandeja."),
    ["bisagraCajuela*"], genero="a", pos=(-150, 103, 0), mira=ATRAS, **C)
pieza("cajuela", "Tapa de la cajuela", "krCajuela", S,
      ("Tapa de acero con un labio en el borde que hace de alerón.", "Cierra la zona de equipaje, de 389 litros.", "Cuelga de dos bisagras bajo la luneta."),
      ["bisagraCajuelaDer", "bisagraCajuelaIzq"], puerta="cajuela", mira=ATRAS, **C)
pieza("forroCajuela", "Forro de la tapa de la cajuela", "krForroCajuela", S,
      ("Tapizado de fibra.", "Cubre los cables y el refuerzo por dentro.", "Va por dentro de la tapa."), ["cajuela"], sujeta="grapas plásticas",
      puerta="cajuela", mira=(1, -0.2, 0.4), **C)
forma("empaqueCajuela", "Empaque de la cajuela",
      [["tubo", "hule", [[-162, 107.6, 0], [-162, 106.6, 50], [-190, 105, 53], [-206, 100, 48], [-210, 72.4, 42], [-211, 71.8, 0], [-210, 72.4, -42], [-206, 100, -48], [-190, 105, -53], [-162, 106.6, -50], [-162, 107.6, 0]], 0.8]], S,
      ("Perfil hueco de hule.", "Impide que entren agua y polvo.", "Rodea la boca de la cajuela."), ["panelTras", "costadoDer", "costadoIzq"], mira=ATRAS, **C)
forma("cerraduraCajuela", "Cerradura de la cajuela", [["caja", "galvanizado", [4, 7, 9], [0, 0, 0], 0.5], ["caja", "plastico", [4, 5, 6], [3, 2, 0], 0.6]], S,
      ("Mecanismo de cierre eléctrico, con palanca de emergencia por dentro.", "Traba la tapa contra el panel trasero.", "Va abajo, al centro de la tapa."), ["cajuela"],
      pos=(-211, 77.5, 0), puerta="cajuela", sujeta="3 pernos", mira=(1, 0.2, 0.4), **C)
pieza("emblemaTras", "Emblema trasero", "krEmblema", S,
      ("Óvalo cromado con las letras KIA.", "Identifica la marca.", "Va al centro de la tapa."), ["cajuela"],
      args=(6.2,), pos=(-217.9, 98.6, 0), giro=(0, 180, -7), puerta="cajuela", mira=ATRAS, **C)
for clave, texto, w, h, z, y in (("letreroRio", "RIO", 13, 4.4, -33, 80), ("letreroVersion", "EX", 6.4, 3.2, 36, 80)):
    pieza(clave, f"Letrero {texto}", "krLetrero", S, ("Letras cromadas.", "Identifican el modelo y su versión.", "Van sobre la tapa de la cajuela."),
          ["cajuela"], args=(clave, texto, w, h), pos=(-218.2, y, z), giro=(0, 0, 0), puerta="cajuela", mira=ATRAS, sujeta="adhesivo", **C)

forma("chapaCajuela", "Chapa de la cajuela", [["x", "plataInt", 1.5, 1.4], ["caja", "negroMate", [0.2, 1.4, 0.4], [-0.72, 0, 0], 0.05]], S, ("Cilindro para llave.", "Abre la cajuela si la batería se descarga.", "Va debajo del emblema."),
      ["cajuela"], pos=(-217.4, 90.4, 0), sujeta="1 seguro", puerta="cajuela", mira=ATRAS, **C)

# ---------- Parte trasera ----------
S = "Defensa trasera"
pieza("vigaTras", "Viga de la defensa trasera", "krViga", S,
      ("Travesaño de acero.", "Recibe el golpe en un choque por detrás.", "Va atornillada a los largueros traseros."), ["panelTras"],
      args=(True,), sujeta="pernos a los largueros", mira=ATRAS, **C)
pieza("absorbedorTras", "Absorbedor de la defensa trasera", "krAbsorbedor", S,
      ("Bloque de espuma rígida.", "Absorbe los golpes leves.", "Va detrás de la cubierta."), ["vigaTras"], args=(True,), mira=ATRAS, **C)
pieza("defensaTras", "Cubierta de la defensa trasera", "krDefensaTras", S,
      ("Cubierta plástica del color de la carrocería, con cuatro sensores de reversa.", "Tapa la viga y sirve de apoyo para cargar.",
       "Va debajo de la tapa de la cajuela, de una rueda trasera a la otra."), ["vigaTras", "absorbedorTras", "costadoDer", "costadoIzq"], tapa=["vigaTras", "absorbedorTras"],
      sujeta="tornillos y grapas", mira=ATRAS, **C)
pieza("difusor", "Faldón inferior trasero", "krDifusor", S,
      ("Pieza plástica negra que sube al centro para rodear la placa.", "Protege la parte baja y disimula el escape.", "Va en la parte baja de la defensa trasera."),
      ["defensaTras"], sujeta="tornillos y grapas", mira=ATRAS, **C)
pieza("placa", "Placa trasera", "krPlaca", S,
      ("Placa de muestra con el nombre del programa.", "En el vehículo real identifica al dueño.", "Va al centro de la defensa trasera."),
      ["difusor"], sujeta="2 tornillos", mira=ATRAS, **C)
par("reflector", "Reflector trasero", "krReflector", S,
    ("Franja de plástico rojo reflejante.", "Hace visible el vehículo de noche aunque esté apagado.", "Va en las esquinas bajas de la defensa trasera."),
    ["defensaTras"], sujeta="grapas", mira=ATRAS, **C)
par("salpicaderaTras", "Guardapolvo trasero", "krSalpicadera", S,
    ("Forro de plástico en forma de arco.", "Protege el paso de rueda del agua y las piedras.", "Va dentro del arco de la rueda trasera."),
    ["costadoInt*"], args=(True,), sujeta="tornillos y grapas", **C)
pieza("puertaGasolina", "Puerta del tanque de combustible", "krTapaGasolina", S,
      ("Tapa redonda con bisagra.", "Cubre la boca del tanque.", "Va en el guardafango izquierdo. Se abre desde la cabina."),
      ["costadoIzq"], args=(-1,), mira=(-0.35, 0.35, -1), **C)

# ---------- Exterior ----------
S = "Exterior"
par("faldillaDel", "Faldilla delantera", "krFaldilla", S,
    ("Lámina de hule.", "Evita que la rueda lance lodo hacia atrás.", "Va detrás de la rueda delantera."), ["guardabarros*"], args=(91,), genero="a",
    sujeta="tornillos", mira=DERECHA, **C)
par("faldillaTras", "Faldilla trasera", "krFaldilla", S,
    ("Lámina de hule.", "Evita que la rueda lance lodo hacia atrás.", "Va detrás de la rueda trasera."), ["defensaTras"], args=(-166,), genero="a", sujeta="tornillos", **C)
