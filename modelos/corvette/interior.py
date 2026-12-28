"""Interior: tablero de dos cabinas, instrumentos, consola, asientos, cinturones y area de carga."""
from math import cos, radians, sin

from ._corvette import ARRIBA, cable, forma, par, pieza, varias

I = {"grupos": "interior"}
IE = {"grupos": ("interior", "electrico")}
HACIA_TABLERO = (-1, 0.6, 0.3)
T = {"mira": HACIA_TABLERO}

# ---------- Alfombra y pedales ----------
S = "Piso y pedales"
par("alfombra", "Alfombra delantera", "cvAlfombra", S, ("Alfombra moldeada con base aislante.", "Reduce el ruido y el calor.", "Cubre el piso y sube por la pared cortafuego."), ["piso", "cortafuego"], genero="a", mira=ARRIBA, sujeta="grapas", **I)
varias("tapete", "Tapete", "cvTapete", S, ("Tapete de alfombra con refuerzo de hule.", "Protege la alfombra.", "Va a los pies de cada asiento."), [(38, 18.6, 38.5), (38, 18.6, -38.5)], lambda i: ["alfombraDer" if i == 0 else "alfombraIzq"], mira=ARRIBA, **I)
pieza("pedalEmbrague", "Pedal del embrague", "sfPedal", S, ("Palanca de acero con hule.", "Desconecta el motor de la caja para cambiar de marcha.", "Es el de la izquierda."), ["cortafuego", "torpedo"], args=(True,), pos=(75, 51, -49), sujeta="4 tuercas", grupos=("interior", "transmision"), **T)
pieza("pedalAcel", "Pedal del acelerador electrónico", "sfPedal", S, ("Pedal con tres sensores de posición.", "Pide fuerza al motor sin usar cable.", "Es el de la derecha."), ["cortafuego"], args=(False,), pos=(75, 51, -24), sujeta="3 tuercas", **T, **IE)
forma("reposapie", "Apoyo del pie izquierdo", [["caja", "hule", [1.4, 18, 7], [0, 0, 0], 0.5, [0, 0, 32]]], S, ("Placa de hule.", "Descansa el pie izquierdo.", "Va junto al pedal del embrague."), ["alfombraIzq"], pos=(72, 31, -57.4), **T, **I)
forma("maestroEmbrague", "Cilindro maestro del embrague", [["x", "plastico", 1.5, 10], ["x", "aceroPulido", 0.5, 6, [-7.4, 0, 0]], ["caja", "plastico", [1.4, 7, 4], [-4.4, 0, 0], 0.4], ["y", "plastico", 1.6, 5, [1, 4, 0]]], S, ("Cilindro hidráulico con su depósito.", "Manda presión al cilindro esclavo cuando se pisa el embrague.", "Va en la pared cortafuego."), ["cortafuego", "pedalEmbrague"], pos=(92, 52, -52), sujeta="2 tuercas", mira=ARRIBA, grupos=("interior", "transmision"))
cable("lineaEmbrague", "Tubo hidráulico del embrague", "tuboAcero", S, [[97, 52, -52], [98, 50, -40], [92, 46, -24], [80, 52, -10], [76, 48, -2]], ("Tubo con manguera.", "Lleva el líquido hasta la campana.", "Va por la pared cortafuego."), ["maestroEmbrague"], "transmision", mira=ARRIBA)

# ---------- Tablero ----------
S = "Tablero"
pieza("climatizador", "Unidad de aire y calefacción", "sfClimatizador", S, ("Caja plástica con evaporador, calefactor y ventilador.", "Enfría o calienta la cabina. Lleva una compuerta para cada lado.", "Va detrás del tablero, del lado derecho."), ["cortafuego"], pos=(70, 62, 20), sujeta="pernos a la pared", **T, **IE)
pieza("tablero", "Tablero", "cvTablero", S, ("Pieza grande con dos zonas curvas, una para cada ocupante.", "Sostiene los instrumentos, el radio y la bolsa de aire.", "Va de puerta a puerta, bajo el parabrisas."), ["torpedo", "marcoParabrisas"], sujeta="pernos y grapas", tapa=["torpedo", "climatizador"], **T, **I)
CL = {"giro": (0, 0, 10)}
pieza("instrumentos", "Grupo de instrumentos", "cvInstrumentos", S, ("Seis relojes de aguja y una pantalla de mensajes.", "Muestra vueltas, velocidad, aceite, temperatura, gasolina y voltaje.", "Va frente al conductor."), ["tablero"], pos=(50.6, 82.4, -36), sujeta="4 tornillos", **CL, **T, **IE)
pieza("micaInstrumentos", "Mica de los instrumentos", "cvMicaInstrumentos", S, ("Plástico transparente curvo.", "Protege las agujas.", "Va frente a los relojes."), ["instrumentos"], pos=(50.6, 82.4, -36), **CL, **T, **I)
pieza("marcoInstrumentos", "Marco de los instrumentos", "cvMarcoInstrumentos", S, ("Marco plástico negro.", "Rodea los relojes y evita reflejos.", "Va alrededor de la mica."), ["micaInstrumentos"], pos=(50.2, 82.4, -36), sujeta="tornillos", **CL, **T, **I)
pieza("bloqueCentral", "Marco central", "cvBloqueCentral", S, ("Marco plástico inclinado.", "Rodea el radio, el clima y las rejillas.", "Va al centro del tablero."), ["tablero"], sujeta="grapas", **T, **I)
pieza("radio", "Radio Bose con casete", "cvRadio", S, ("Radio AM/FM con casetera.", "Reproduce música y maneja el cambiador de discos.", "Va al centro."), ["bloqueCentral"], sujeta="4 tornillos", **T, **IE)
pieza("controlClima", "Mandos del clima", "cvControlClima", S, ("Panel electrónico con dos perillas.", "Ajusta una temperatura distinta para cada lado.", "Va bajo el radio."), ["bloqueCentral"], sujeta="4 tornillos", **T, **IE)
varias("rejilla", "Rejilla central de aire", "cvRejilla", S, ("Rejilla con aletas que se orientan.", "Dirige el aire.", "Va arriba del radio."), [(46.4, 83.3, -3.4), (46.4, 83.3, 7.4)], ["bloqueCentral"], args=(9.6, 4.8), giros=[(0, 0, -9)] * 2, **T, **I)
par("rejillaLado", "Rejilla lateral de aire", "cvForma", S, ("Rejilla con aletas.", "Dirige el aire hacia los ocupantes y las ventanas.", "Va en la esquina del tablero."), ["tablero"], genero="a", args=([["caja", "interiorOscuro", [1.6, 6, 8.6], [0, 0, 0], 0.7], *[["caja", "negroMate", [0.6, 0.5, 7], [-0.8, -1.8 + i * 1.2, 0], 0.1] for i in range(4)]], {}), pos=(46.4, 78, 59.6), sujeta="grapas", **T, **I)
pieza("guantera", "Guantera", "cvGuantera", S, ("Cajón con tapa y llave.", "Guarda documentos y objetos.", "Va frente al acompañante."), ["tablero"], pos=(44.6, 60, 39), giro=(0, 0, -8), sujeta="bisagra y 2 topes", **T, **I)
pieza("agarradera", "Agarradera del acompañante", "cvAgarradera", S, ("Barra forrada, típica del Corvette.", "Da apoyo al acompañante en las curvas.", "Va sobre la guantera."), ["tablero"], sujeta="2 pernos", **T, **I)
pieza("panelRodillas", "Panel bajo la columna", "cvPanelRodillas", S, ("Panel plástico con refuerzo.", "Cubre la columna y protege las rodillas.", "Va bajo el volante."), ["tablero"], sujeta="tornillos", **T, **I)
pieza("bolsaPasajero", "Bolsa de aire del acompañante", "sfBolsa", S, ("Bolsa plegada con generador de gas.", "Se infla en un choque de frente.", "Va dentro del tablero."), ["torpedo"], pos=(60, 77, 39), sujeta="tuercas", **T, **IE)
forma("tapaBolsa", "Tapa de la bolsa de aire", [["caja", "interior", [13, 0.8, 27], [0, 0, 0], 0.4]], S, ("Tapa plástica con línea de ruptura.", "Se abre cuando la bolsa se infla.", "Va arriba del tablero."), ["tablero", "bolsaPasajero"], pos=(56, 84.6, 39), giro=(0, 0, -4), mira=ARRIBA, **I)
forma("desempanador", "Rejilla del desempañador", [["caja", "plastico", [3.4, 0.8, 78], [0, 0, 0], 0.3], *[["caja", "negroMate", [2.6, 0.4, 1], [0, 0.4, -36 + i * 3.6], 0] for i in range(21)]], S, ("Rejilla larga.", "Sopla aire al parabrisas para quitar el vaho.", "Va sobre el tablero, junto al vidrio."), ["tablero"], pos=(66.4, 86.6, 0), mira=ARRIBA, **I)
forma("switchFaros", "Mandos de faros antiniebla y luneta", [["caja", "negroMate", [1.2, 3, 9], [0, 0, 0], 0.4], *[["caja", "interiorOscuro", [0.8, 2, 2.4], [-0.6, 0, -2.8 + i * 2.8], 0.3] for i in range(3)]], S, ("Tres botones.", "Encienden los antinieblas y abren la luneta.", "Van a la izquierda del volante."), ["tablero"], pos=(44.6, 69, -58.4), **T, **IE)
forma("espejoSol", "Sensor de luz", [["y", "negroPiano", 1.4, 0.8], ["y", "plastico", 1.8, 0.4, [0, -0.3, 0]]], S, ("Fotocelda.", "Enciende las luces cuando oscurece.", "Va arriba del tablero."), ["tablero"], pos=(60, 86.4, 0), mira=ARRIBA, **IE)

# ---------- Volante y mandos ----------
S = "Volante y mandos"
W = {"giro": (-90, -66, -90)}
forma("tapasColumna", "Cubiertas de la columna", [["caja", "interiorOscuro", [18, 5, 11], [0, 2, 0], 1.8, [0, 0, -23]], ["caja", "interiorOscuro", [18, 6, 11], [0, -2.6, 0], 1.8, [0, 0, -23]]], S, ("Dos cubiertas plásticas.", "Tapan el mecanismo y el cableado.", "Van detrás del volante."), ["columna"], pos=(40, 66.6, -36), sujeta="tornillos", **T, **I)
for clave, nom, uso, s in (("mandoLuces", "Mando de luces y direccionales", "Sube los faros, enciende las luces, las direccionales y el control de velocidad.", -1), ("mandoLimpia", "Mando de los limpiaparabrisas", "Controla los limpiadores y el agua.", 1)):
    forma(clave, nom, [["tubo", "plastico", [[0, 0, 0], [-0.6, 0.6, s * 6], [-1, 1.4, s * 11]], 0.75], ["caja", "plastico", [2, 2, 4.4], [-1, 1.4, s * 12.6], 0.8]], S, ("Palanca plástica.", uso, "Va en la columna."), ["tapasColumna"], pos=(35.6, 69.6, -36 + s * 4.6), sujeta="2 tornillos", **T, **IE)
forma("resorteReloj", "Contacto espiral del volante", [["z", "negro", 4.4, 1.6], ["z", "blanco", 2.4, 1.8]], S, ("Cinta eléctrica enrollada.", "Lleva corriente a la bolsa de aire aunque el volante gire.", "Va detrás del volante."), ["columna"], pos=(31.6, 70.4, -36), **W, **T, **IE)
pieza("bolsaConductor", "Bolsa de aire del conductor", "cvBolsaVolante", S, ("Bolsa plegada bajo la tapa del volante.", "Se infla en un choque de frente. También acciona la bocina.", "Va al centro del volante."), ["volante", "resorteReloj"], pos=(25.6, 72.8, -36), sujeta="2 pernos", acostar="z", **W, **T, **IE)
forma("encendido", "Cilindro de encendido", [["x", "acero", 1.7, 1], ["caja", "negroMate", [0.2, 1.6, 0.4], [-0.55, 0, 0], 0.05], ["x", "negroMate", 2.2, 0.6, [0.3, 0, 0]]], S, ("Cerradura con chip de seguridad.", "Enciende el motor y traba la columna.", "Va en el tablero, a la derecha del volante."), ["tablero"], pos=(44.4, 74, -16.4), **T, **IE)

# ---------- Consola ----------
S = "Consola central"
pieza("consola", "Consola central", "cvConsola", S, ("Pieza larga con cenicero y portavasos.", "Cubre el túnel y separa los asientos.", "Va del tablero al área de carga."), ["alfombraDer", "alfombraIzq", "tunel"], sujeta="tornillos", mira=ARRIBA, **I)
pieza("placaConsola", "Placa de la palanca", "cvPlacaConsola", S, ("Placa negra brillante con cenicero y botones.", "Rodea la palanca de cambios.", "Va arriba de la consola."), ["consola"], sujeta="grapas", mira=ARRIBA, **I)
pieza("fundaPalanca", "Funda de la palanca", "cvFundaPalanca", S, ("Funda de cuero con marco.", "Cubre la base de la palanca.", "Va en la placa de la consola."), ["placaConsola", "palanca"], pos=(12, 51.2, 0), sujeta="grapas", mira=ARRIBA, grupos=("interior", "transmision"))
pieza("apoyabrazos", "Descansabrazos", "cvApoyabrazos", S, ("Tapa acolchada con una caja debajo.", "Apoya el brazo y guarda objetos.", "Va atrás de la palanca."), ["consola"], pos=(-50, 58, 0), sujeta="bisagra", mira=ARRIBA, **I)
forma("tomaPoder", "Encendedor", [["y", "cromo", 1.4, 1.4], ["y", "negroMate", 1.2, 1, [0, 1, 0]]], S, ("Toma de 12 voltios.", "Enciende cigarros o alimenta aparatos.", "Va en la consola."), ["placaConsola"], pos=(24, 52, 4.4), mira=ARRIBA, **IE)
forma("botonTraccion", "Botón del control de tracción", [["caja", "negroMate", [3, 1, 4], [0, 0, 0], 0.3], ["caja", "ambarLente", [0.4, 0.2, 1.6], [0.8, 0.5, 0], 0.05]], S, ("Botón.", "Apaga o enciende el control de tracción.", "Va junto a la palanca."), ["placaConsola"], pos=(0, 52.2, -5.4), mira=ARRIBA, **IE)

# ---------- Asientos ----------
S = "Asientos"
RD = 112
for suf, s, quien in (("Der", 1, "acompañante"), ("Izq", -1, "conductor")):
    m, z = {"mira": (0.5, 0.6, s)}, 38.5 * s
    for n, dz in enumerate((-16, 16)):
        pieza(f"rielAsiento{suf}{n + 1}", f"Riel {n + 1} del asiento del {quien}", "sfRiel", S, ("Dos perfiles de acero que se deslizan.", "Permite mover el asiento adelante y atrás.", "Va atornillado al piso."), [f"alfombra{suf}"], pos=(-12, 20.6, z + dz), sujeta="2 pernos al piso", tipo="rielAsiento", cantidad=4, **m, **I)
    forma(f"base{suf}", f"Estructura del asiento del {quien}", [["caja", "chasis", [44, 3.4, 2], [0, 0, 16], 0.4], ["caja", "chasis", [44, 3.4, 2], [0, 0, -16], 0.4], ["z", "chasis", 1.2, 34, [18, 0, 0]], ["z", "chasis", 1.2, 34, [-18, 0, 0]], *[["x", "acero", 0.3, 38, [0, 1.4, -10 + i * 5]] for i in range(5)]], S, ("Marco de acero con alambres.", "Sostiene el cojín.", "Va sobre los rieles."), [f"rielAsiento{suf}1", f"rielAsiento{suf}2"], pos=(-12, 24.8, z), sujeta="4 pernos", **m, **I)
    pieza(f"cojin{suf}", f"Cojín del asiento del {quien}", "cvCojin", S, ("Espuma con tapizado de cuero y costados altos.", "Es la parte donde se sienta la persona.", "Va sobre la estructura."), [f"base{suf}"], args=(50, 46, 12, 3.6), pos=(-36, 31, z), giro=(0, 0, 7), sujeta="ganchos", **m, **I)
    pieza(f"armazon{suf}", f"Armazón del respaldo del {quien}", "sfArmazonRespaldo", S, ("Marco de tubo de acero.", "Da fuerza al respaldo.", "Va dentro del respaldo."), [f"base{suf}"], args=(60, 34), pos=(-37, 32, z), giro=(0, 0, RD), sujeta="pernos", **m, **I)
    pieza(f"respaldo{suf}", f"Respaldo del asiento del {quien}", "cvRespaldo", S, ("Espuma con cuero, de una pieza con el apoyacabezas.", "Sostiene la espalda y la cabeza.", "Va en el armazón. Se reclina."), [f"armazon{suf}", f"cojin{suf}"], args=(70, 46, 11), pos=(-37, 33, z), giro=(180, 0, -RD), tapa=[f"armazon{suf}"], **m, **I)
    a = radians(RD)
    forma(f"panelRespaldo{suf}", f"Tapa trasera del respaldo del {quien}", [["caja", "interiorOscuro", [50, 1, 34], [30, 0, 0], 0.5]], S, ("Panel plástico.", "Cubre el respaldo por detrás.", "Va detrás del asiento."), [f"respaldo{suf}"], pos=(round(-37 - 6 * sin(a), 2), round(33 + 6 * cos(a), 2), z), giro=(0, 0, RD), sujeta="grapas", mira=(-1, 0.6, 0.3), **I)
    forma(f"tapaAsiento{suf}", f"Cubierta lateral del asiento del {quien}", [["caja", "interiorOscuro", [40, 7, 2], [0, 0, 0], 0.9], *([["caja", "negroMate", [8, 1.4, 1.4], [6, 1, s * 1.4], 0.5], ["y", "negroMate", 1, 3, [-2, 1.4, s * 1.4]]] if s < 0 else [["caja", "negroMate", [12, 1.6, 1.4], [4, 1, s * 1.4], 0.5]])], S, ("Cubierta plástica con los mandos.", "Tapa la estructura. " + ("Mueve el asiento con motores." if s < 0 else "Reclina el respaldo."), "Va por fuera del asiento."), [f"base{suf}"], pos=(-12, 27, 38.5 * s + s * 22.6), sujeta="3 tornillos", **m, **(IE if s < 0 else I))
forma("motorAsiento", "Motores del asiento del conductor", [["x", "negro", 1.9, 9, [6, 0, 0]], ["x", "negro", 1.9, 9, [-6, 0, 0]], ["caja", "zinc", [4, 4, 5], [0, 0, 0], 0.4]], S, ("Motores eléctricos con tornillo sin fin.", "Mueven el asiento en seis direcciones.", "Van bajo el cojín."), ["baseIzq"], pos=(-10, 21.6, -38.5), sujeta="4 pernos", mira=(0.5, 0.6, -1), **IE)

# ---------- Cinturones ----------
S = "Cinturones de seguridad"
par("retractor", "Retractor del cinturón", [["caja", "galvanizado", [8, 10, 5], [0, 0, 0], 0.6], ["z", "negroMate", 3.4, 4.4, [0, -1, 0]]], S, ("Carrete con resorte.", "Enrolla la cinta y la traba en un frenazo.", "Va detrás del asiento, junto al arco."), ["arcoInt"], pos=(-70, 74, 56), sujeta="1 perno", **I)
RUTA = [[-70, 80, 55], [-66, 92, 52], [-58, 93, 50], [-48, 80, 44], [-36, 58, 34], [-24, 44, 22], [-22, 40, 18]]
par("cinta", "Cinturón de seguridad", "sfCintaPar", S, ("Cinta de poliéster con lengüeta.", "Sujeta a la persona en un choque.", "Cruza del arco a la hebilla."), ["retractor*"], args=(RUTA,), sujeta="1 perno al piso", **I)
par("anilloCinta", "Guía del cinturón", [["caja", "plastico", [5, 3, 8], [0, 0, 0], 0.9], ["caja", "negroMate", [1, 1, 5.4], [2.2, 0.4, 0], 0.2]], S, ("Guía plástica.", "Pone la cinta a la altura del hombro.", "Va en el pilar trasero."), ["arcoInt"], genero="a", pos=(-64, 92.4, 51.4), sujeta="1 perno", **I)
varias("hebilla", "Hebilla del cinturón", "sfHebilla", S, ("Caja con botón rojo.", "Traba la lengüeta del cinturón.", "Va junto al asiento."), [(-24, 31, 15.6), (-24, 31, -15.6)], lambda i: ["baseDer" if i == 0 else "baseIzq"], mira=ARRIBA, sujeta="1 perno", **I)

# ---------- Tapizados ----------
S = "Tapizados"
P = {"puerta": "puerta*"}
par("forroPuerta", "Tapizado de la puerta", "cvForro", S, ("Panel con descansabrazos curvo, manija cromada y bolsillo.", "Cubre el mecanismo de la puerta.", "Va por dentro de la puerta."), ["puerta*"], sujeta="tornillos y grapas", tapa=["elevador*", "motorVidrio*"], **P, **I)
par("mandoVidrio", "Mando del vidrio y del seguro", [["caja", "plastico", [12, 0.8, 4.4], [0, 0, 0], 0.3], ["caja", "negroMate", [3, 0.8, 1.6], [2.6, 0.6, 0], 0.3], ["caja", "negroMate", [3, 0.8, 1.6], [-2.6, 0.6, 0], 0.3]], S, ("Dos interruptores.", "Suben y bajan el vidrio y traban las puertas.", "Va en el descansabrazos."), ["forroPuerta*"], pos=(20, 64, 71), sujeta="grapas", puerta="puerta*", grupos=("interior", "electrico"))
par("forroPilar", "Tapizado del pilar delantero", "cvForroPilar", S, ("Cubierta plástica.", "Tapa el pilar junto al parabrisas.", "Va entre el parabrisas y la puerta."), ["marcoParabrisas"], sujeta="grapas", **I)
par("forroPilarB", "Tapizado del pilar trasero", "cvForroPilarB", S, ("Cubierta plástica.", "Tapa el arco y el retractor del cinturón.", "Va detrás de la puerta."), ["arcoInt", "retractor*"], sujeta="grapas", **I)
pieza("forroArco", "Tapizado del arco", "cvForroArco", S, ("Cubierta con tela.", "Tapa el arco del techo por dentro.", "Va detrás de los asientos."), ["arcoInt", "arco"], sujeta="grapas", mira=(0.4, -0.7, 0.6), **I)
par("forroEstribo", "Moldura interior del estribo", "cvForroEstribo", S, ("Tira plástica con placa de aluminio.", "Protege el estribo y sujeta la alfombra.", "Va al pie de la puerta."), ["alfombra*"], genero="a", sujeta="grapas", mira=ARRIBA, **I)
par("visera", "Visera", "cvVisera", S, ("Panel que gira, con espejo.", "Tapa el sol.", "Va arriba del parabrisas."), ["marcoParabrisas"], genero="a", sujeta="2 tornillos", **T, **I)
forma("retrovisor", "Espejo retrovisor interior", [["caja", "plastico", [2.4, 5.6, 22], [0, 0, 0], 1.1], ["caja", "espejoVidrio", [0.3, 4.6, 20], [-1.2, 0, 0], 0.1], ["tubo", "plastico", [[1, 0, 0], [5, 2, 0], [9, 3, 0]], 0.8]], S, ("Espejo que se oscurece solo de noche.", "Deja ver hacia atrás.", "Va pegado al parabrisas."), ["parabrisas"], pos=(3, 106, 0), giro=(0, 6, 0), **T, **IE)

# ---------- Area de carga ----------
S = "Área de carga"
A = {"mira": (-1, 0.8, 0.4)}
pieza("alfombraCarga", "Alfombra del área de carga", "cvAlfombraCarga", S, ("Alfombra moldeada.", "Protege el equipaje y reduce el ruido.", "Va sobre el piso de carga."), ["pisoCarga"], sujeta="tornillos", **A, **I)
par("forroTrasero", "Tapizado lateral de carga", "cvForroTrasero", S, ("Panel con alfombra.", "Cubre el paso de rueda.", "Va a cada lado del área de carga."), ["pisoCarga", "pasoRuedaTras*"], sujeta="grapas", **I)
for i, (z, w, que) in enumerate(((-33, 26, "la herramienta"), (0, 28, "objetos pequeños"), (33, 26, "el cambiador de discos"))):
    pieza(f"tapaPozo{i + 1}", f"Tapa del compartimiento {('izquierdo', 'central', 'derecho')[i]}", "cvTapaCompartimiento", S, ("Tapa con alfombra y jaladera.", f"Cierra el pozo para {que}.", "Va al final del área de carga."), ["pisoCarga"], args=(w,), pos=(-189, 63.8, z), sujeta="bisagra", **A, **I)
pieza("cortinaCarga", "Cortina del área de carga", "cvCortinaCarga", S, ("Tela enrollable.", "Oculta el equipaje.", "Va detrás de los asientos."), ["pisoCarga", "forroTraseroDer", "forroTraseroIzq"], sujeta="ganchos", **A, **I)
varias("ganchoCarga", "Argolla de carga", [["aro", "cromo", 1.6, 0.3, [0, 1.2, 0]], ["caja", "zinc", [3, 0.6, 2.4], [0, 0, 0], 0.2]], S, ("Argolla de acero.", "Sirve para amarrar el equipaje.", "Va en el piso de carga."), [(-84, 67.4, 44), (-84, 67.4, -44), (-160, 67.4, 44), (-160, 67.4, -44)], ["alfombraCarga"], sujeta="1 perno", **A, **I)
