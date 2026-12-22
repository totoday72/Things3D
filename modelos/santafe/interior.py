"""Interior: tablero, asientos, cinturones, bolsas de aire y tapizados."""
from ._santafe import ARRIBA, cable, forma, par, pieza, varias

I = {"grupos": "interior"}
IE = {"grupos": ("interior", "electrico")}
HACIA_TABLERO = (-1, 0.6, 0.3)
T = {"mira": HACIA_TABLERO}

# ---------- Alfombra ----------
S = "Piso y alfombra"
for clave, tramo, nom, ap in (("alfombraDel", "del", "delantera", "pisoDel"), ("alfombraCen", "cen", "central", "piso"), ("alfombraTras", "tras", "de la zona de carga", "pisoTras")):
    pieza(clave, f"Alfombra {nom}", "sfAlfombra", S, ("Alfombra moldeada con base aislante.", "Reduce el ruido y el calor.", "Va pegada a la forma del piso."), [ap], args=(tramo,), mira=ARRIBA, sujeta="grapas y tapizados", **I)
pieza("aislanteTablero", "Aislante de la pared cortafuego", "sfAislanteTablero", S, ("Manta gruesa con cara de alfombra.", "Detiene el ruido y el calor del motor.", "Va por dentro de la pared cortafuego."), ["cortafuego"], mira=(-1, 0.6, 0.3), sujeta="grapas", **I)
varias("tapete", "Tapete de piso", "sfTapete", S, ("Tapete de hule.", "Protege la alfombra del agua y el lodo.", "Va a los pies de cada asiento."),
       [(66, 33, -40), (66, 33, 40), (-48, 32.8, -40), (-48, 32.8, 40)], lambda i: ["alfombraDel" if i < 2 else "alfombraCen"], args=(38, 40), mira=ARRIBA, **I)
forma("reposapie", "Apoyo del pie izquierdo", [["caja", "hule", [1.6, 24, 9], [0, 0, 0], 0.6, [0, 0, 36]]], S, ("Placa de hule.", "Descansa el pie izquierdo.", "Va junto a los pedales."), ["alfombraDel"], pos=(88, 44, -60), **I)

# ---------- Tablero ----------
S = "Tablero"
forma("vigaTablero", "Viga del tablero", [["z", "chasis", 2.4, 138], ["caja", "chasis", [6, 10, 1.4], [0, 0, 69], 0.3], ["caja", "chasis", [6, 10, 1.4], [0, 0, -69], 0.3], ["caja", "chasis", [3, 34, 2], [-2, -18, 11], 0.3], ["caja", "chasis", [3, 34, 2], [-2, -18, -11], 0.3], ["caja", "chasis", [10, 4, 12], [0, -4, -36], 0.4]], S,
      ("Tubo de acero de lado a lado.", "Sostiene el tablero y la columna de dirección.", "Va entre los dos pilares delanteros."), ["cortafuego"], pos=(78, 86, 0), sujeta="4 pernos", **T, **I)
pieza("climatizador", "Unidad de aire y calefacción", "sfClimatizador", S, ("Caja plástica con ventilador, evaporador y radiador de calefacción.", "Enfría o calienta el aire de la cabina.", "Va detrás del tablero, al centro y del lado derecho."), ["cortafuego"], pos=(80, 76, 0), sujeta="pernos a la pared", **T, **IE)
pieza("tablero", "Tablero", "sfTableroMandos", S, ("Pieza grande de plástico acolchado.", "Sostiene instrumentos, radio, rejillas y bolsa de aire.", "Va de puerta a puerta, bajo el parabrisas."), ["vigaTablero"], sujeta="pernos y grapas", tapa=["vigaTablero", "climatizador"], **T, **I)
pieza("instrumentos", "Grupo de instrumentos", "sfInstrumentos", S, ("Velocímetro, tacómetro, temperatura y combustible.", "Informa al conductor.", "Va bajo la visera del tablero."), ["tablero"], pos=(56.6, 95, -36), giro=(0, 0, 14), sujeta="4 tornillos", **T, **IE)
pieza("micaInstrumentos", "Mica de los instrumentos", "sfMicaInstrumentos", S, ("Plástico transparente.", "Protege las agujas.", "Va frente al grupo de instrumentos."), ["instrumentos"], pos=(56, 95, -36), giro=(0, 0, 14), **T, **I)
pieza("panelRodillas", "Panel bajo la columna", "sfPanelRodillas", S, ("Panel plástico.", "Cubre la columna y protege las rodillas.", "Va bajo el volante."), ["tablero"], sujeta="tornillos", **T, **I)
pieza("guantera", "Guantera", "sfGuantera", S, ("Cajón con tapa y seguro.", "Guarda documentos y objetos.", "Va frente al acompañante."), ["tablero"], pos=(54.6, 72, 39), giro=(0, 0, -12), sujeta="2 topes y bisagra", **T, **I)
pieza("marcoCentral", "Marco central", "sfMarcoCentral", S, ("Marco plástico.", "Rodea las rejillas, la radio y los mandos del aire.", "Va al centro del tablero."), ["tablero"], pos=(50, 80, 0), giro=(0, 0, 4), sujeta="grapas", **T, **I)
varias("rejilla", "Rejilla de aire", "sfAireVentila", S, ("Rejilla con aletas que se orientan.", "Dirige el aire hacia los ocupantes.", "Va en el tablero."), [(49.8, 93, -5), (49.8, 93, 5), (55.6, 92, -63), (55.6, 92, 62)], lambda i: ["marcoCentral" if i < 2 else "tablero"], args=(10, 7.6), **T, **I)
pieza("radio", "Radio con lector de discos", "sfRadio", S, ("Radio AM/FM con CD.", "Reproduce música por los parlantes.", "Va al centro del tablero."), ["marcoCentral"], pos=(50, 82.4, 0), giro=(0, 0, 4), sujeta="4 tornillos", **T, **IE)
pieza("controlClima", "Mandos del aire y la calefacción", "sfControlClima", S, ("Tres perillas.", "Ajustan ventilador, temperatura y dirección del aire.", "Va debajo de la radio."), ["marcoCentral"], pos=(50.4, 73, 0), giro=(0, 0, 4), sujeta="4 tornillos", **T, **IE)
forma("botonEmergencia", "Botón de luces de emergencia", [["caja", "rojo", [1.4, 2.4, 3], [0, 0, 0], 0.4]], S, ("Botón rojo.", "Enciende las cuatro luces direccionales a la vez.", "Va arriba del marco central."), ["marcoCentral"], pos=(49.4, 99.4, 0), **T, **IE)
forma("rejillaDesempanador", "Rejilla del desempañador", [["caja", "plastico", [5, 0.8, 92], [0, 0, 0], 0.3], *[["caja", "negroMate", [4, 0.4, 1], [0, 0.4, -43 + i * 3.6], 0] for i in range(25)]], S, ("Rejilla larga.", "Sopla aire al parabrisas para quitar el vaho.", "Va sobre el tablero, junto al vidrio."), ["tablero"], pos=(84, 106, 4), **T, **I)
pieza("bolsaPasajero", "Bolsa de aire del acompañante", "sfBolsa", S, ("Bolsa plegada con generador de gas.", "Se infla en un choque de frente.", "Va dentro del tablero, frente al acompañante."), ["tablero"], pos=(68, 101, 39), giro=(0, 0, 4), sujeta="4 tuercas", **T, **IE)
forma("cenicero", "Portaobjetos y encendedor", [["caja", "interiorOscuro", [6, 5, 17], [0, 0, 0], 0.8], ["x", "cromo", 1.2, 1.4, [-3.2, 0.4, 5]], ["x", "negro", 1.3, 1, [-3.2, 0.4, -5]]], S, ("Cajón con toma de 12 voltios.", "Guarda objetos y alimenta accesorios.", "Va en la parte baja del centro."), ["marcoCentral"], pos=(52.4, 64, 0), **T, **IE)

# ---------- Volante ----------
S = "Columna y mandos"
forma("tapasColumna", "Cubiertas de la columna", [["caja", "interiorOscuro", [16, 6, 12], [0, 2, 0], 2, [0, 0, -34]], ["caja", "interiorOscuro", [16, 6, 12], [0, -3.4, 0], 2, [0, 0, -34]]], S, ("Dos cubiertas plásticas.", "Tapan los mandos y el cableado.", "Van detrás del volante."), ["columna"], pos=(48.6, 95.6, -36), sujeta="tornillos", cantidad=2, **T, **I)
for clave, nom, uso, z in (("mandoLuces", "Mando de luces y direccionales", "Enciende las luces y las direccionales.", -1), ("mandoLimpia", "Mando de los limpiaparabrisas", "Controla los limpiadores y el agua.", 1)):
    forma(clave, nom, [["tubo", "plastico", [[0, 0, 0], [-0.6, 1, z * 6], [-1, 2, z * 13]], 0.75], ["caja", "plastico", [2, 2, 4], [-1, 2, z * 14.6], 0.8]], S, ("Palanca plástica.", uso, "Va en la columna."), ["tapasColumna"], pos=(45.4, 98, -36 + z * 5), sujeta="2 tornillos", **T, **IE)
forma("interruptorEnc", "Interruptor de encendido", [["x", "acero", 1.7, 5], ["caja", "cromo", [3, 2.2, 0.4], [-3.6, 0, 0], 0.3], ["caja", "negro", [4, 3, 1], [-6, 0, 0], 0.8]], S, ("Cilindro con llave codificada.", "Enciende el vehículo y traba el volante.", "Va a la derecha de la columna."), ["columna"], pos=(48, 90, -28), **T, **IE)
pieza("bolsaConductor", "Bolsa de aire del conductor", "sfTapaVolante", S, ("Bolsa plegada bajo la tapa del volante.", "Se infla en un choque de frente. También acciona la bocina.", "Va al centro del volante."), ["volante"], pos=(35.4, 102.4, -36), giro=(0, -90, 0), sujeta="2 tornillos", **T, **IE)
forma("resorteReloj", "Contacto espiral del volante", [["x", "negro", 4.6, 2.2], ["x", "blanco", 2.6, 2.4]], S, ("Cinta eléctrica enrollada.", "Lleva corriente a la bolsa de aire aunque el volante gire.", "Va detrás del volante."), ["columna"], pos=(41.6, 100, -36), **T, **IE)
pieza("pedalAcel", "Pedal del acelerador", "sfPedal", S, ("Pedal con cable.", "Controla la entrada de aire al motor.", "Va a la derecha del pedal del freno."), ["cortafuego"], args=(False,), pos=(92, 66, -22), sujeta="2 pernos", **T, **I)

# ---------- Consola ----------
S = "Consola central"
pieza("consola", "Consola central", "sfConsola", S, ("Pieza plástica con dos portavasos.", "Cubre el túnel y separa los asientos.", "Va entre los asientos delanteros."), ["alfombraDel", "alfombraCen"], sujeta="tornillos", mira=ARRIBA, **I)
pieza("placaMarchas", "Indicador de marchas", "sfPlacaMarchas", S, ("Placa con las letras P R N D 2 L.", "Muestra la marcha elegida.", "Va sobre la consola."), ["consola"], pos=(28, 56.4, 0), mira=ARRIBA, **IE)
pieza("palanca", "Palanca de cambios", "sfPalanca", S, ("Palanca con botón de seguro.", "Selecciona la marcha.", "Va en la consola."), ["placaMarchas"], pos=(28, 57, 0.6), sujeta="4 pernos a la base", mira=ARRIBA, **I)
cable("cableCambios", "Cable de la palanca de cambios", "control", S, [[28, 48, 0], [50, 46, -2], [84, 48, -4], [102, 56, -8], [122, 62, -20], [145, 62, -25]], ("Cable de acero con funda.", "Mueve el selector de la caja automática.", "Va por el túnel y cruza la pared cortafuego."), ["palanca", "cajaAt"], "interior")
pieza("apoyabrazos", "Descansabrazos de la consola", "sfApoyabrazos", S, ("Tapa acolchada con caja debajo.", "Apoya el brazo y guarda objetos.", "Va atrás de la consola."), ["consola"], pos=(-42, 66, 0), sujeta="bisagra", mira=ARRIBA, **I)

# ---------- Asientos delanteros ----------
S = "Asientos delanteros"
for suf, s, quien in (("Der", 1, "acompañante"), ("Izq", -1, "conductor")):
    m = {"mira": (0.5, 0.6, s)}
    z = 37 * s
    for n, dz in enumerate((-18, 18)):
        pieza(f"riel{suf}{n + 1}", f"Riel {n + 1} del asiento del {quien}", "sfRiel", S, ("Dos perfiles de acero que se deslizan.", "Permite mover el asiento adelante y atrás.", "Va atornillado al piso."), ["alfombraCen", "alfombraDel"], pos=(-13, 38, z + dz), sujeta="2 pernos al piso", tipo="rielAsiento", cantidad=4, **m, **I)
    forma(f"base{suf}", f"Estructura del asiento del {quien}", [["caja", "chasis", [46, 5, 2], [0, 0, 18], 0.4], ["caja", "chasis", [46, 5, 2], [0, 0, -18], 0.4], ["z", "chasis", 1.3, 38, [19, 0, 0]], ["z", "chasis", 1.3, 38, [-19, 0, 0]], *[["x", "acero", 0.3, 40, [0, 2, -12 + i * 6]] for i in range(5)]], S, ("Marco de acero con alambres.", "Soporta el cojín.", "Va sobre los rieles."), [f"riel{suf}1", f"riel{suf}2"], pos=(-13, 46, z), sujeta="4 pernos", **m, **I)
    pieza(f"cojin{suf}", f"Cojín del asiento del {quien}", "sfCojin", S, ("Espuma con tapizado de tela.", "Es la parte donde se sienta la persona.", "Va sobre la estructura."), [f"base{suf}"], args=(52, 52, 14, 4), pos=(-38, 56, z), giro=(0, 0, 5), **m, **I)
    pieza(f"armazon{suf}", f"Armazón del respaldo del {quien}", "sfArmazonRespaldo", S, ("Marco de tubo de acero.", "Da fuerza al respaldo.", "Va dentro del respaldo."), [f"base{suf}"], args=(54, 40), pos=(-36, 56, z), giro=(0, 0, 112), sujeta="4 pernos", **m, **I)
    pieza(f"respaldo{suf}", f"Respaldo del asiento del {quien}", "sfCojin", S, ("Espuma con tapizado y soportes laterales.", "Sostiene la espalda.", "Va en el armazón. Se reclina."), [f"armazon{suf}", f"cojin{suf}"], args=(62, 51, 13, 4.6, 0.16), pos=(-37, 58, z), giro=(180, 0, -112), tapa=[f"armazon{suf}"], **m, **I)
    pieza(f"cabecera{suf}", f"Apoyacabezas del {quien}", "sfApoyacabezas", S, ("Cojín con dos varillas.", "Protege el cuello en un choque por detrás.", "Va arriba del respaldo."), [f"respaldo{suf}"], args=(27,), pos=(-62.6, 122, z), giro=(0, 0, 106), tipo="cabeceraDel", cantidad=2, **m, **I)
    forma(f"tapaAsiento{suf}", f"Cubierta lateral del asiento del {quien}", [["caja", "interiorOscuro", [44, 9, 2], [0, 0, 0], 0.9], ["caja", "interiorOscuro", [13, 2, 2], [4, 1, s * 1.6], 0.8], ["z", "interiorOscuro", 3, 2, [-17, 1, s * 1.6]]], S, ("Cubierta plástica con palancas.", "Tapa la estructura; sus mandos reclinan el asiento y ajustan la altura.", "Va del lado de la puerta."), [f"base{suf}"], pos=(-13, 48, z + s * 23), sujeta="tornillos", **m, **I)

# ---------- Asiento trasero ----------
S = "Asiento trasero"
R = {"mira": (0.8, 0.7, 0.5)}
for n, (w, z, nom, div) in enumerate(((66, -21, "izquierdo (60 %)", 2), (43, 34, "derecho (40 %)", 1))):
    k = "IzqDer"[n * 3:n * 3 + 3]
    pieza(f"cojinTras{k}", f"Cojín trasero {nom}", "sfCojin", S, ("Espuma con tapizado de tela.", "Asiento de la segunda fila.", "Va sobre el piso elevado. Se levanta hacia adelante."), ["pisoTras"], args=(49, w, 14, 1.5, 0, div), pos=(-113, 57, z), giro=(0, 0, 5), sujeta="2 bisagras", **R, **I)
    pieza(f"respaldoTras{k}", f"Respaldo trasero {nom}", "sfCojin", S, ("Espuma con tapizado sobre un panel de acero.", "Se pliega para ampliar la zona de carga.", "Va detrás del cojín."), [f"cojinTras{k}"], args=(56, w, 11, 1.5, 0, div), pos=(-111, 60, z), giro=(180, 0, -108), sujeta="2 bisagras y 1 seguro", **R, **I)
    forma(f"panelRespaldo{k}", f"Panel trasero del respaldo {nom}", [["caja", "alfombra", [54, 1, w - 2], [27, 0, 0], 0.4], ["caja", "galvanizado", [6, 1.4, 4], [48, -0.6, 0], 0.4]], S, ("Lámina con alfombra y seguro.", "Cierra el respaldo por detrás.", "Va hacia la zona de carga."), [f"respaldoTras{k}"], pos=(-117, 60, z), giro=(0, 0, 108), mira=(-1, 0.6, 0.4), **I)
varias("cabeceraTras", "Apoyacabezas trasero", "sfApoyacabezas", S, ("Cojín con dos varillas.", "Protege el cuello.", "Va arriba del respaldo trasero."), [(-130.6, 117, -38), (-130.6, 117, 34)], lambda i: ["respaldoTrasIzq" if i == 0 else "respaldoTrasDer"], args=(25,), giros=[(0, 0, 104)] * 2, **R, **I)

# ---------- Cinturones ----------
S = "Cinturones de seguridad"
for pref, donde, x, zt, yt, za, ya, ap, ancla in (("Del", "delantero", -20, 65, 136, 69, 44, "lateral", 40), ("Tras", "trasero", -124, 57, 134, 56, 94, "costadoInt", 57)):
    par(f"retractor{pref}", f"Retractor del cinturón {donde}", "sfForma", S, ("Carrete con resorte y pretensor.", "Enrolla la cinta y la traba en un frenazo.", "Va en el pilar."), [f"{ap}*"], args=([["caja", "galvanizado", [9, 11, 5], [0, 0, 0], 0.5], ["x", "plastico", 4.2, 2, [5.4, 0, 0]], ["x", "negroMate", 3, 9.4, [0, 0, -1]], ["x", "acero", 0.9, 6, [-2, -4.6, -3]]], {}), pos=(x, ya, za), sujeta="1 perno", igual=False, **I)
    par(f"cinta{pref}", f"Cinturón {donde}", "sfCintaPar", S, ("Cinta de poliéster con lengüeta.", "Sujeta a la persona en un choque.", "Sale del pilar, pasa por el anillo superior y llega al piso."), [f"retractor{pref}*"], args=([[x, ya + 4, za - 2], [x, (ya + yt) / 2, zt + 1], [x, yt, zt - 1.4], [x - 1, yt - 14, zt - 3], [x - 5, (yt + ancla) / 2, za - 6], [x - 8, ancla, za - 4]],), **I)
    par(f"anillo{pref}", f"Anillo superior del cinturón {donde}", [["caja", "plastico", [7, 5, 1.6], [0, 0, 0], 0.7], ["z", "plastico", 1.7, 2.2, [0, 2.4, 0]]], S, ("Guía de acero con cubierta plástica.", "Pone la cinta a la altura del hombro.", "Va arriba en el pilar."), [f"cinta{pref}*"], pos=(x, yt + 1, zt), sujeta="1 perno", **I)
varias("hebilla", "Hebilla del cinturón", "sfHebilla", S, ("Caja con botón rojo.", "Traba la lengüeta del cinturón.", "Va junto al asiento."), [(-34, 53, -14), (-34, 53, 14), (-106, 60, -30), (-106, 60, 8), (-106, 60, 16)], lambda i: [("baseIzq", "baseDer", "pisoTras", "pisoTras", "pisoTras")[i]], mira=ARRIBA, **I)
forma("cintaCentral", "Cinturón trasero central", [["caja", "negroMate", [0.4, 4.8, 24], [0, 0, 0], 0.1, [0, 0, 60]], ["caja", "acero", [0.5, 5, 5], [0, 0, 14], 0.3, [0, 0, 60]]], S, ("Cinta de poliéster con lengüeta.", "Sujeta a la persona del centro.", "Va al centro del asiento trasero."), ["cojinTrasIzq"], pos=(-105, 67, -6), **I)

# ---------- Tapizados ----------
S = "Tapizados"
for cual, pref, nom in ((0, "Del", "delantera"), (1, "Tras", "trasera")):
    par(f"forro{pref}", f"Tapizado de la puerta {nom}", "sfForro", S, ("Panel con descansabrazos, manija, bolsillo y rejilla del parlante.", "Cubre el mecanismo de la puerta.", "Va por dentro de la puerta."), [f"puerta{pref}*"], args=(cual,), sujeta="tornillos y grapas", puerta=f"{pref.lower()}*", mira=None, **I)
    par(f"mandoVidrio{pref}", f"Mando del vidrio, puerta {nom}", [["caja", "plastico", [9, 1, 4], [0, 0, 0], 0.4], ["caja", "negroMate", [2.4, 0.8, 1.6], [2, 0.7, 0], 0.3], ["caja", "negroMate", [2.4, 0.8, 1.6], [-1.6, 0.7, 0], 0.3]], S, ("Interruptor eléctrico.", "Sube y baja el vidrio.", "Va en el descansabrazos."), [f"forro{pref}*"], pos=(38 if cual == 0 else -48, 79.4, 72 if cual == 0 else 73), puerta=f"{pref.lower()}*", **IE)
    par(f"forroEstribo{pref}", f"Moldura interior del estribo, puerta {nom}", "sfForroEstribo", S, ("Tira plástica.", "Sujeta el borde de la alfombra y protege el estribo.", "Va al pie de la puerta."), ["alfombraCen"], args=(cual,), genero="a", sujeta="grapas", **I)
par("forroPilarA", "Tapizado del pilar delantero", "sfForroPilarA", S, ("Cubierta plástica.", "Tapa el pilar junto al parabrisas.", "Va entre el parabrisas y la puerta."), ["lateral*"], sujeta="grapas", **I)
par("forroPilarBInf", "Tapizado inferior del pilar central", "sfForroPilarB", S, ("Cubierta plástica.", "Tapa el pilar y el retractor del cinturón.", "Va entre las dos puertas."), ["lateral*"], args=(False,), sujeta="grapas", **I)
par("forroPilarBSup", "Tapizado superior del pilar central", "sfForroPilarB", S, ("Cubierta plástica con ranura para el cinturón.", "Tapa el pilar.", "Va entre las dos puertas."), ["lateral*"], args=(True,), sujeta="grapas", **I)
par("forroPilarC", "Tapizado del pilar trasero", "sfForroPilarC", S, ("Marco plástico de la ventanilla.", "Tapa la lámina.", "Va alrededor de la ventanilla trasera."), ["costado*"], sujeta="grapas", **I)
par("forroCostado", "Tapizado lateral de la zona de carga", "sfForroCostado", S, ("Panel plástico con compartimiento.", "Cubre el paso de rueda.", "Va a cada lado de la zona de carga."), ["costadoInt*", "alfombraTras"], sujeta="tornillos y grapas", **I)
pieza("forroPorton", "Tapizado del portón", "sfForroPorton", S, ("Panel plástico con agarradera.", "Cubre la cerradura y el motor del limpiador.", "Va por dentro del portón."), ["porton"], sujeta="grapas", puerta="porton", mira=(1, 0.3, 0.4), **I)
pieza("forroTecho", "Tapizado del techo", "sfForroTecho", S, ("Panel moldeado con tela.", "Aísla del calor y del ruido.", "Va bajo el techo."), ["techo", "lateralDer", "lateralIzq"], sujeta="agarraderas, viseras y grapas", mira=(0.4, -0.7, 0.6), **I)
par("visera", "Visera", "sfVisera", S, ("Panel acolchado que gira.", "Tapa el sol.", "Va arriba del parabrisas."), ["forroTecho"], genero="a", sujeta="2 tornillos", mira=HACIA_TABLERO, **I)
forma("retrovisor", "Espejo retrovisor interior", [["caja", "plastico", [2.4, 6.4, 25], [0, 0, 0], 1.1], ["caja", "espejoVidrio", [0.3, 5.2, 23], [-1.25, 0, 0], 0.1], ["tubo", "plastico", [[1, 0, 0], [4, 3, 0], [9, 6, 0]], 0.8]], S, ("Espejo con posición para la noche.", "Deja ver hacia atrás.", "Va pegado al parabrisas."), ["parabrisas"], pos=(27, 143, 0), giro=(0, -8, 0), mira=HACIA_TABLERO, **I)
varias("agarradera", "Agarradera del techo", [["tubo", "interior", [[-9, 1.4, 1], [-8, -0.6, 0], [0, -2.4, -1], [8, -0.6, 0], [9, 1.4, 1]], 0.8]], S, ("Manija plegable.", "Ayuda a subir y a sostenerse.", "Va sobre las puertas."), [(14, 150, 52), (-74, 153, 52), (-74, 153, -52)], ["forroTecho"], sujeta="2 tornillos", mira=(0.2, -0.3, 1), **I)
pieza("cubreCarga", "Cubierta retráctil del equipaje", "sfCubreCarga", "Zona de carga", ("Lona que se enrolla.", "Oculta el equipaje.", "Va detrás del asiento trasero."), ["forroCostadoDer", "forroCostadoIzq"], pos=(-138, 101, 0), mira=(-1, 0.8, 0.4), **I)
forma("gato", "Gato", [["caja", "chasis", [16, 2, 6], [0, -4, 0], 0.4], ["caja", "chasis", [12, 1.6, 4], [0, 0, 0], 0.4, [0, 0, 28]], ["caja", "chasis", [12, 1.6, 4], [0, 0, 0], 0.4, [0, 0, -28]], ["caja", "chasis", [6, 1.6, 5], [0, 3.8, 0], 0.4], ["x", "zinc", 0.7, 22]], "Zona de carga", ("Gato de tijera.", "Levanta el vehículo para cambiar una rueda.", "Va en el costado de la zona de carga."), ["pisoTras"], pos=(-190, 57, 48.4), tapa=(), **I)
forma("llaveRueda", "Llave de ruedas y manivela", [["tubo", "chasis", [[0, 0, 0], [22, 0, 0], [26, -3, 0], [27, -8, 0]], 0.8], ["y", "chasis", 1.5, 3, [27, -9, 0]], ["tubo", "zinc", [[0, 2, 2], [24, 2, 2]], 0.5]], "Zona de carga", ("Llave en L y varilla.", "Afloja las tuercas y baja la llanta de repuesto.", "Va junto al gato."), ["pisoTras"], pos=(-172, 60, 47), **I)
