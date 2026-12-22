"""Carroceria: monocasco, paneles, vidrios, defensas, puertas, cofre y porton."""
from ._santafe import ARRIBA, ATRAS, DERECHA, FRENTE, forma, par, pieza, varias

C = {"grupos": "carroceria"}
CI = {"grupos": ("carroceria", "interior")}
SOLD = " En el vehículo real va soldado."

# ---------- Monocasco ----------
S = "Monocasco"
pieza("piso", "Panel del piso central", "sfPiso", S,
      ("Lámina de acero estampada con nervios y un túnel al centro.",
       "Es la base del vehículo: une los costados y soporta los asientos.",
       "Va entre las dos filas de puertas. Por el túnel pasan el escape y el eje cardán."), args=("cen",), mira=ARRIBA,
      grupos=("carroceria", "interior", "chasis"))
pieza("pisoDel", "Panel del piso delantero", "sfPiso", S,
      ("Continuación del piso hasta la pared del motor.", "Sostiene los pies del conductor y del acompañante.",
       "Va delante del piso central." + SOLD), ["piso"], args=("del",), mira=ARRIBA, **CI)
pieza("pisoTras", "Panel del piso trasero", "sfPiso", S,
      ("Piso elevado de la zona de carga.", "Soporta el asiento trasero y el equipaje. Debajo van el tanque y la llanta de repuesto.",
       "Va detrás del piso central." + SOLD), ["piso"], args=("tras",), mira=ARRIBA, **CI)
pieza("cortafuego", "Pared cortafuego", "sfTablero", S,
      ("Pared de acero con aislante contra el ruido y el calor.", "Separa el motor de la cabina.",
       "Va al frente del piso. La atraviesan la columna de dirección y los cables." + SOLD), ["pisoDel"], mira=FRENTE, **CI)
pieza("cubretablero", "Panel del vierteaguas", "sfCubretablero", S,
      ("Panel hueco bajo el parabrisas.", "Recoge el agua de lluvia y deja entrar aire a la cabina.",
       "Va sobre la pared cortafuego." + SOLD), ["cortafuego"], mira=ARRIBA, **C)
par("faldon", "Faldón interior delantero", "sfFaldon", S,
    ("Lateral del compartimiento del motor, con el larguero y la torre del amortiguador.",
     "Absorbe los choques de frente y recibe la carga de la suspensión delantera.",
     "Sale de la pared cortafuego hacia adelante." + SOLD), ["cortafuego"], **C)
pieza("soporteRadiador", "Soporte del radiador", "sfSoporteRadiador", S,
      ("Marco de acero al frente.", "Une los dos faldones y sostiene el radiador, los faros y el seguro del cofre.",
       "Cierra el frente del compartimiento del motor."), ["faldonDer", "faldonIzq"], mira=FRENTE, **C)
par("refuerzoEstribo", "Refuerzo del estribo", "sfRefuerzoEstribo", S,
    ("Viga cerrada de acero.", "Da rigidez al piso y protege en un choque lateral.", "Va dentro del estribo." + SOLD),
    ["piso"], tapa=(), **C)
par("lateral", "Panel lateral exterior", "sfLateral", S,
    ("Marco de acero con los pilares y el larguero del techo.", "Forma los huecos de las puertas y sostiene el techo.",
     "Va de la base del parabrisas a la parte trasera." + SOLD), ["piso", "cortafuego"], sujeta=None, **CI)
par("estribo", "Panel exterior del estribo", "sfEstribo", S,
    ("Lámina que cierra el costado por debajo de las puertas.", "Cubre el refuerzo y completa la viga lateral.",
     "Va bajo las dos puertas." + SOLD), ["refuerzoEstribo*", "lateral*"], tapa=["refuerzoEstribo*"], **C)
par("costadoInt", "Paso de rueda trasero", "sfCostadoInterior", S,
    ("Lámina en forma de arco con el asiento del amortiguador.", "Separa la rueda trasera de la zona de carga y recibe la carga del amortiguador.",
     "Va a cada lado del piso trasero." + SOLD), ["pisoTras"], **C)
pieza("panelTras", "Panel trasero", "sfPanelTrasero", S,
      ("Panel bajo el portón, con los pilares traseros.", "Cierra la parte trasera y recibe el seguro del portón.",
       "Va al final del piso trasero." + SOLD), ["pisoTras"], mira=ATRAS, **C)
par("costado", "Guardafango trasero", "sfCostado", S,
    ("Panel exterior que rodea la rueda trasera y la ventanilla.", "Da forma al costado y une el techo con el piso.",
     "Va detrás de la puerta trasera." + SOLD), ["costadoInt*", "lateral*", "panelTras"], tapa=["costadoInt*"], **C)
for i, x in enumerate((-22, -70, -122)):
    pieza(f"travesanoTecho{i + 1}", f"Travesaño del techo {i + 1}", "sfTravesanoTecho", S,
          ("Tira de acero curva.", "Evita que el techo se hunda.", "Va de lado a lado, debajo del techo." + SOLD),
          ["lateralDer", "lateralIzq"], args=(x,), cantidad=3, mira=ARRIBA, **C)
pieza("techo", "Panel del techo", "sfTecho", S,
      ("Lámina grande con dos canales a los lados.", "Cubre la cabina y da rigidez a todo el conjunto.",
       "Va sobre los largueros laterales." + SOLD), ["lateralDer", "lateralIzq", "travesanoTecho1", "travesanoTecho2", "travesanoTecho3"],
      tapa=["travesanoTecho1", "travesanoTecho2", "travesanoTecho3"], mira=ARRIBA, **C)

# ---------- Frente ----------
S = "Frente"
pieza("viga", "Viga de la defensa delantera", "sfTravesano", S,
      ("Travesaño de acero curvo.", "Recibe el golpe en un choque de frente y lo reparte a los largueros.",
       "Va detrás de la cubierta de la defensa."), ["soporteRadiador"], sujeta="pernos a los largueros", mira=FRENTE, **C)
pieza("absorbedor", "Absorbedor de la defensa delantera", "sfAbsorbedor", S,
      ("Bloque de espuma rígida.", "Se aplasta y absorbe los golpes leves.", "Va pegado al frente de la viga."),
      ["viga"], args=(False,), mira=FRENTE, **C)
par("salpicadera", "Guardapolvo delantero", "sfSalpicadera", S,
    ("Forro de plástico en forma de arco.", "Evita que la rueda lance agua y piedras al motor.", "Va dentro del arco de la rueda delantera."),
    ["faldon*"], args=(False,), sujeta="tornillos y grapas", **C)
par("guardabarros", "Guardabarros delantero", "sfGuardabarros", S,
    ("Panel exterior abultado, con la línea curva propia de este modelo.", "Cubre la rueda delantera.",
     "Va entre el faro y la puerta."), ["faldon*", "salpicadera*", "soporteRadiador"], sujeta="pernos por arriba, por dentro y abajo", **C)
par("molduraGuarda", "Moldura del guardabarros", "sfMolduraGuarda", S,
    ("Pieza de plástico del tono de las molduras.", "Protege la parte baja de los golpes de piedras.", "Va detrás de la rueda delantera."),
    ["guardabarros*"], sujeta="tornillos y grapas", **C)
pieza("defensaDel", "Cubierta de la defensa delantera", "sfDefensaDel", S,
      ("Cubierta de plástico pintada del color de la carrocería, con el porta placa.", "Da forma al frente y tapa la viga.",
       "Va entre los dos guardabarros."), ["viga", "absorbedor", "guardabarrosDer", "guardabarrosIzq"], tapa=["viga", "absorbedor"],
      sujeta="pernos, tornillos y grapas", mira=FRENTE, **C)
pieza("faldonDel", "Parte inferior de la defensa delantera", "sfFaldonDel", S,
      ("Parte baja de la defensa, en el tono de las molduras.", "Lleva la toma de aire y los huecos de los faros antiniebla.",
       "Va debajo de la cubierta."), ["defensaDel"], mira=FRENTE, **C)
pieza("tomaInferior", "Malla de la toma inferior", "sfTomaInferior", S,
      ("Malla plástica.", "Deja pasar aire al radiador y detiene hojas y piedras.", "Va en el hueco bajo de la defensa."),
      ["faldonDel"], mira=FRENTE, **C)
pieza("mallaParrilla", "Malla de la parrilla", "sfMallaParrilla", "Parrilla",
      ("Malla de rombos, introducida con el rediseño de 2005.", "Deja entrar el aire que enfría el radiador.",
       "Va detrás del marco de la parrilla."), ["soporteRadiador"], mira=FRENTE, **C)
for i, y in enumerate((74.2, 82.8)):
    pieza(f"refuerzoMalla{i + 1}", ("Refuerzo inferior", "Refuerzo superior")[i] + " de la malla", "sfRefuerzoMalla", "Parrilla",
          ("Tira de plástico.", "Mantiene la malla recta.", "Va detrás de la malla."), ["mallaParrilla"], args=(y,), mira=FRENTE, **C)
pieza("parrilla", "Marco de la parrilla", "sfParrilla", "Parrilla",
      ("Marco del color de la carrocería.", "Da forma a la boca de aire del frente.", "Va entre los dos faros, sobre la defensa."),
      ["mallaParrilla", "soporteRadiador"], sujeta="6 pernos", mira=FRENTE, **C)
pieza("barraParrilla", "Barra cromada de la parrilla", "sfBarraParrilla", "Parrilla",
      ("Tira cromada horizontal.", "Adorna la parrilla y sostiene el emblema.", "Cruza la parrilla de lado a lado."),
      ["parrilla"], mira=FRENTE, **C)
pieza("emblemaDel", "Emblema delantero", "sfEmblema", "Parrilla",
      ("Letra H inclinada dentro de un óvalo.", "Identifica la marca.", "Va al centro de la barra de la parrilla."),
      ["barraParrilla"], args=(7.4,), pos=(214.4, 79, 0), mira=FRENTE, **C)

# ---------- Cofre ----------
S = "Cofre"
par("bisagraCofre", "Bisagra del cofre", "sfBisagra", S,
    ("Bisagra de acero.", "Permite que el cofre gire hacia arriba.", "Va entre el vierteaguas y el cofre."),
    ["cubretablero"], args=(101, 100, 60, 0), sujeta="2 pernos", **C)
pieza("cofre", "Cofre", "sfCofre", S,
      ("Tapa de acero sobre el motor, con dos pliegues a lo largo.", "Da acceso al motor y dirige el aire hacia el parabrisas.",
       "Gira sobre dos bisagras junto al parabrisas."), ["bisagraCofreDer", "bisagraCofreIzq", "soporteRadiador"], puerta="cofre", mira=ARRIBA, **C)
pieza("aislanteCofre", "Aislante del cofre", "sfAislanteCofre", S,
      ("Manta de fibra.", "Reduce el ruido y protege la pintura del calor del motor.", "Va por dentro del cofre."),
      ["cofre"], sujeta="grapas plásticas", puerta="cofre", mira=(0.6, -0.5, 0.6), **C)
forma("seguroCofre", "Seguro del cofre", [["caja", "galvanizado", [5, 7, 9], [0, 0, 0], 0.5], ["caja", "acero", [3, 5, 1], [2, 3, 0], 0.3],
      ["resorte", "oscuroMetal", 0.9, -3, 3, 6, 0.16]], S,
      ("Cerradura con gancho y resorte.", "Mantiene cerrado el cofre. Se libera con la palanca de la cabina.",
       "Va al centro del soporte del radiador."), ["soporteRadiador"], pos=(203.6, 82, 0), sujeta="3 pernos", mira=FRENTE, **C)
varias("topeCofre", "Tope del cofre", [["y", "hule", 1.5, 2.4], ["y", "hule", 0.7, 3, [0, -2, 0]]], S,
       ("Tope de hule.", "Evita que el cofre vibre o golpee al cerrar.", "Va en las esquinas del soporte del radiador."),
       [(199, 87, 46), (199, 87, -46)], ["soporteRadiador"], mira=FRENTE, **C)
forma("varillaCofre", "Varilla del cofre", [["tubo", "acero", [[0, 0, -54], [0, 0.8, 0], [0, 0, 40], [0, 3, 46]], 0.45], ["z", "hule", 0.8, 3, [0, 0, -40]]], S,
      ("Varilla de acero.", "Sostiene el cofre abierto.", "Descansa sobre el soporte del radiador."), ["soporteRadiador"], pos=(196, 86, 0), mira=FRENTE, **C)

# ---------- Vidrios ----------
S = "Vidrios"
pieza("parabrisas", "Parabrisas", "sfParabrisas", S,
      ("Vidrio laminado: dos hojas con una película plástica en medio.", "Protege del viento. Si se rompe, no se deshace en pedazos.",
       "Va pegado al marco delantero."), ["lateralDer", "lateralIzq", "techo", "cubretablero"], sujeta="adhesivo de uretano", mira=FRENTE, **C)
pieza("molduraParabrisas", "Moldura del parabrisas", "sfMolduraParabrisas", S,
      ("Tira de hule.", "Tapa la unión del vidrio con la carrocería.", "Rodea el parabrisas."), ["parabrisas"], mira=FRENTE, **C)
pieza("toldilla", "Rejilla del vierteaguas", "sfToldilla", S,
      ("Cubierta plástica con rejillas.", "Deja entrar aire a la cabina y detiene las hojas.", "Va entre el cofre y el parabrisas."),
      ["parabrisas", "cubretablero"], mira=ARRIBA, **C)
par("ventanilla", "Ventanilla trasera", "sfVentanilla", S,
    ("Vidrio templado fijo y oscurecido.", "Da luz a la zona de carga.", "Va en el guardafango trasero."), ["costado*"], genero="a", sujeta="adhesivo", **C)

# ---------- Puertas ----------
for cual, pref, donde, x, xs in ((0, "del", "delantera", 82, (90, 60)), (1, "tras", "trasera", -20, (88, 60))):
    S = f"Puerta {donde}"
    P = f"{pref}*"
    par(f"empaque{pref.title()}", f"Empaque de la puerta {donde}", "sfEmpaquePuerta", S,
        ("Perfil hueco de hule.", "Impide que entren agua, polvo y ruido.", "Va en el borde del hueco de la puerta."),
        ["lateral*"], args=(cual,), **C)
    for n, (y, txt) in enumerate(zip(xs, ("superior", "inferior"))):
        par(f"bisagra{pref.title()}{n + 1}", f"Bisagra {txt} de la puerta {donde}", "sfBisagra", S,
            ("Bisagra de acero con pasador.", "Permite que la puerta gire.", "Une la puerta con el pilar."), ["lateral*"],
            args=(x + 2, y, 77 if not cual else 78, 1), genero="a", sujeta="4 pernos", **C)
    par(f"puerta{pref.title()}", f"Puerta {donde}", "sfPanelPuerta", S,
        ("Dos láminas de acero unidas, con el marco de la ventana.", "Da acceso a la cabina y protege en un choque lateral.",
         "Cuelga de dos bisagras."), [f"bisagra{pref.title()}1*", f"bisagra{pref.title()}2*"], args=(cual,), genero="a", puerta=P, **C)
    par(f"elevador{pref.title()}", f"Elevador del vidrio de la puerta {donde}",
        [["caja", "galvanizado", [3, 42, 1], [-9, 0, 0], 0.3], ["caja", "galvanizado", [3, 42, 1], [12, 0, 0], 0.3],
         ["tubo", "negro", [[-9, 20, 0.8], [2, 4, 0.8], [12, 20, 0.8]], 0.2], ["tubo", "negro", [[-9, -20, 0.8], [2, -4, 0.8], [12, -20, 0.8]], 0.2],
         ["z", "galvanizado", 4.4, 1.6, [2, -2, 0]], ["caja", "plastico", [5, 3, 1.6], [-9, 8, 0.6], 0.3], ["caja", "plastico", [5, 3, 1.6], [12, 8, 0.6], 0.3]], S,
        ("Dos rieles con cable de acero y poleas.", "Sube y baja el vidrio.", "Va dentro de la puerta."), [f"puerta{pref.title()}*"],
        pos=(28 if not cual else -58, 74, 77), sujeta="6 pernos", puerta=P, tapa=(), **C)
    par(f"motorVidrio{pref.title()}", f"Motor del elevador de la puerta {donde}",
        [["caja", "negro", [6, 6, 3.4], [0, 0, 0], 0.8], ["x", "acero", 2, 9, [6.6, 0.6, 0]], ["caja", "negro", [2.4, 2.4, 2.4], [-3, -3, 0], 0.3]], S,
        ("Motor eléctrico pequeño con engrane sin fin.", "Mueve el cable del elevador.", "Va atornillado al elevador."), [f"elevador{pref.title()}*"],
        pos=(30 if not cual else -56, 72, 73.4), sujeta="3 tornillos", puerta=P, grupos=("carroceria", "electrico"))
    par(f"vidrio{pref.title()}", f"Vidrio de la puerta {donde}", "sfVidrioPuerta", S,
        ("Vidrio templado curvo. Al romperse se vuelve granos sin filo.", "Cierra la ventana.", "Sube y baja por los canales de la puerta."),
        [f"puerta{pref.title()}*", f"elevador{pref.title()}*"], args=(cual,), puerta=P, **C)
    par(f"varilla{pref.title()}", f"Burlete exterior de la puerta {donde}", "sfVarillaVidrio", S,
        ("Tira de hule con felpa.", "Seca el vidrio y no deja entrar agua a la puerta.", "Va al pie de la ventana."), [f"puerta{pref.title()}*"],
        args=(cual,), puerta=P, **C)
    par(f"moldura{pref.title()}", f"Moldura de la puerta {donde}", "sfMolduraPuerta", S,
        ("Revestimiento plástico acanalado, del tono de las molduras.", "Protege la puerta de golpes y piedras.", "Va en la parte baja de la puerta."),
        [f"puerta{pref.title()}*"], args=(cual,), genero="a", sujeta="tornillos y grapas", puerta=P, **C)
    par(f"manija{pref.title()}", f"Manija exterior de la puerta {donde}", "sfManijaPuerta", S,
        ("Manija del color de la carrocería.", "Abre la puerta desde afuera.", "Va arriba, en el borde trasero de la puerta."), [f"puerta{pref.title()}*"],
        args=(cual,), genero="a", sujeta="2 pernos", puerta=P, **C)
    par(f"cerradura{pref.title()}", f"Cerradura de la puerta {donde}",
        [["caja", "galvanizado", [3, 10, 6], [0, 0, 0], 0.5], ["caja", "plastico", [6, 8, 3], [4, -1, -1], 0.6], ["caja", "negroMate", [0.4, 3, 3.6], [-1.6, 0, 0], 0]], S,
        ("Mecanismo de cierre con actuador eléctrico.", "Traba la puerta contra el pilar.", "Va en el canto trasero de la puerta."), [f"puerta{pref.title()}*"],
        pos=(-15 if not cual else -100.5, 86, 77), sujeta="3 tornillos", genero="a", puerta=P, **C)
    par(f"freno{pref.title()}", f"Freno de la puerta {donde}",
        [["caja", "acero", [9, 1.6, 0.5], [0, 0, 0], 0.1], ["caja", "plastico", [2.6, 4, 3], [-1, 0, 0], 0.4], ["y", "acero", 0.4, 3, [4.4, 0, 0]]], S,
        ("Brazo de acero con muescas.", "Mantiene la puerta abierta en su posición.", "Va entre las dos bisagras."), [f"puerta{pref.title()}*"],
        pos=(79 if not cual else -26, 74, 75), sujeta="1 perno y 2 tuercas", puerta=P, **C)

par("espejo", "Espejo lateral", "sfEspejo", "Puerta delantera",
    ("Carcasa del color de la carrocería con motor de ajuste.", "Deja ver hacia atrás por los costados.", "Va en la esquina delantera de la ventana."),
    ["puertaDel*"], sujeta="3 tornillos", puerta="del*", **C)
par("luna", "Luna del espejo", "sfLunaEspejo", "Puerta delantera",
    ("Vidrio espejado con resistencia para desempañar.", "Refleja lo que viene detrás.", "Va dentro de la carcasa del espejo."),
    ["espejo*"], genero="a", puerta="del*", mira=(-1, 0.2, 0.7), **C)

# ---------- Porton ----------
S = "Portón"
par("bisagraPorton", "Bisagra del portón", "sfBisagra", S,
    ("Bisagra de acero.", "Permite que el portón gire hacia arriba.", "Va en el borde trasero del techo."), ["techo"],
    args=(-172, 154, 36, 0), genero="a", sujeta="2 pernos", **C)
pieza("porton", "Portón trasero", "sfPorton", S,
      ("Tapa trasera de acero con el hueco de la luneta y de la placa.", "Da acceso a la zona de carga.", "Cuelga de dos bisagras en el techo."),
      ["bisagraPortonDer", "bisagraPortonIzq"], puerta="porton", mira=ATRAS, **C)
par("gasPorton", "Amortiguador del portón", "sfAmortiguadorGas", S,
    ("Cilindro con gas a presión.", "Levanta el portón y lo mantiene abierto.", "Va a cada lado, entre el portón y el pilar trasero."),
    ["porton"], args=([-192, 110, 53], [-172, 147, 47]), sujeta="2 rótulas", puerta="porton", **C)
pieza("luneta", "Vidrio trasero", "sfLuneta", S,
      ("Vidrio templado oscuro con hilos calefactores. Abre por separado del portón.", "Deja ver hacia atrás; los hilos quitan el vaho.",
       "Va en la parte alta del portón."), ["porton"], puerta="porton", mira=ATRAS, **C)
par("gasLuneta", "Amortiguador del vidrio trasero", "sfAmortiguadorGas", S,
    ("Cilindro de gas pequeño.", "Levanta el vidrio trasero cuando se abre solo.", "Va por dentro, a los lados del vidrio."), ["luneta"],
    args=([-198, 113, 43], [-182, 142, 37]), puerta="porton", **C)
pieza("molduraPorton", "Adorno del portón", "sfMolduraPorton", S,
      ("Moldura con las luces de la placa por debajo.", "Tapa el hueco de la placa por arriba.", "Va sobre la placa trasera."), ["porton"],
      puerta="porton", sujeta="tuercas por dentro", mira=ATRAS, **C)
pieza("manijaPorton", "Manija del portón", "sfManijaPorton", S,
      ("Manija con cilindro de llave.", "Abre el portón o solo el vidrio.", "Va entre el vidrio y la placa."), ["porton"],
      puerta="porton", sujeta="tuercas por dentro", mira=ATRAS, **C)
forma("cerraduraPorton", "Cerradura del portón", [["caja", "galvanizado", [4, 7, 9], [0, 0, 0], 0.5], ["caja", "plastico", [4, 5, 6], [3, 2, 0], 0.6]], S,
      ("Mecanismo de cierre.", "Traba el portón contra el panel trasero.", "Va abajo, al centro del portón."), ["porton"],
      pos=(-212, 72.5, 0), puerta="porton", sujeta="3 pernos", mira=(1, 0.2, 0.4), **C)
pieza("emblemaTras", "Emblema trasero", "sfEmblema", S,
      ("Letra H inclinada dentro de un óvalo.", "Identifica la marca.", "Va al centro del portón."), ["porton"],
      args=(5,), pos=(-212.4, 104.4, 0), giro=(0, 180, 0), puerta="porton", mira=ATRAS, **C)
for clave, texto, w, z, y in (("letreroSanta", "SANTA FE", 26, 38, 99.6), ("letreroMarca", "HYUNDAI", 22, -38, 99.6), ("letreroV6", "V6", 8, 48, 75), ("letrero4x4", "4WD", 11, -47, 75)):
    pieza(clave, f"Letrero {texto}", "sfEmblemaTexto", S, ("Letras cromadas.", "Identifican el modelo y su versión.", "Van sobre el portón."),
          ["porton"], args=(clave, texto, w, 3.6), pos=(-214.8 if y > 90 else -218, y, z), giro=(0, 180, 0), puerta="porton", mira=ATRAS, **C)

# ---------- Parte trasera ----------
S = "Defensa trasera"
pieza("vigaTras", "Viga de la defensa trasera", "sfTravesanoTras", S,
      ("Travesaño de acero.", "Recibe el golpe en un choque por detrás.", "Va atornillada a los largueros traseros."), ["panelTras"],
      sujeta="pernos a los largueros", mira=ATRAS, **C)
pieza("absorbedorTras", "Absorbedor de la defensa trasera", "sfAbsorbedor", S,
      ("Bloque de espuma rígida.", "Absorbe los golpes leves.", "Va detrás de la cubierta."), ["vigaTras"], args=(True,), mira=ATRAS, **C)
pieza("defensaTras", "Cubierta de la defensa trasera", "sfDefensaTras", S,
      ("Cubierta de plástico del color de la carrocería, con escalón.", "Tapa la viga y sirve de apoyo para cargar.",
       "Va debajo del portón, entre los guardafangos."), ["vigaTras", "absorbedorTras", "costadoDer", "costadoIzq"], tapa=["vigaTras", "absorbedorTras"],
      sujeta="tornillos y grapas", mira=ATRAS, **C)
pieza("faldonTras", "Parte inferior de la defensa trasera", "sfFaldonTras", S,
      ("Parte baja de la defensa, en el tono de las molduras.", "Protege de golpes y piedras.", "Va debajo de la cubierta."), ["defensaTras"], mira=ATRAS, **C)
par("reflectivo", "Reflector trasero", "sfReflectivo", S,
    ("Pieza roja que devuelve la luz.", "Hace visible el vehículo de noche aunque esté apagado.", "Va en la parte baja de la defensa."), ["faldonTras"], mira=ATRAS, **C)
par("salpicaderaTras", "Guardapolvo trasero", "sfSalpicadera", S,
    ("Forro de plástico en forma de arco.", "Protege el paso de rueda del agua y las piedras.", "Va dentro del arco de la rueda trasera."),
    ["costadoInt*"], args=(True,), sujeta="tornillos y grapas", **C)
pieza("puertaGasolina", "Puerta del tanque de combustible", "sfTapaCombustible", S,
      ("Tapa pequeña con bisagra.", "Cubre la boca del tanque.", "Va en el guardafango izquierdo. Se abre desde la cabina."),
      ["costadoIzq"], args=(-1,), mira=(-0.35, 0.35, -1), **C)

# ---------- Exterior ----------
S = "Exterior"
par("molduraEstribo", "Moldura del estribo", "sfMolduraEstribo", S,
    ("Revestimiento largo de plástico.", "Protege el estribo de las piedras.", "Va debajo de las puertas."), ["estribo*"],
    genero="a", sujeta="7 ojales, 9 grapas y tornillos", tapa=[], **C)
par("riel", "Barra del portaequipaje", "sfRielTecho", S,
    ("Barra negra con tres apoyos.", "Permite amarrar carga en el techo.", "Va a lo largo del techo."), ["techo"], genero="a", sujeta="tornillos en cada apoyo", mira=ARRIBA, **C)
for i, x in enumerate((-44, -118)):
    pieza(f"travesanoCarga{i + 1}", f"Travesaño del portaequipaje {i + 1}", "sfTravesanoPortaequipaje", S,
          ("Barra que cruza el techo.", "Sostiene el equipaje.", "Va de una barra lateral a la otra."), ["rielDer", "rielIzq"],
          args=(x,), cantidad=2, mira=ARRIBA, **C)
par("guardafangoDel", "Faldilla delantera", "sfGuardafango", S,
    ("Lámina de hule.", "Evita que la rueda lance lodo hacia atrás.", "Va detrás de la rueda delantera."), ["guardabarros*"], args=(87,), genero="a", mira=DERECHA, **C)
par("guardafangoTras", "Faldilla trasera", "sfGuardafango", S,
    ("Lámina de hule.", "Evita que la rueda lance lodo hacia atrás.", "Va detrás de la rueda trasera."), ["costado*"], args=(-175,), genero="a", **C)
