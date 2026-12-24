"""Interior: tablero, asientos, cinturones, bolsas de aire, pedales y tapizados."""
from math import cos, radians, sin

from ._rio import ARRIBA, cable, forma, par, pieza, varias

I = {"grupos": "interior"}
IE = {"grupos": ("interior", "electrico")}
HACIA_TABLERO = (-1, 0.6, 0.3)
T = {"mira": HACIA_TABLERO}

# ---------- Alfombra ----------
S = "Piso y alfombra"
for clave, tramo, nom, ap in (("alfombraDel", "del", "delantera", "pisoDel"), ("alfombraCen", "cen", "central", "piso")):
    pieza(clave, f"Alfombra {nom}", "krAlfombra", S, ("Alfombra moldeada con base aislante.", "Reduce el ruido y el calor.", "Va pegada a la forma del piso."), [ap], args=(tramo,), mira=ARRIBA, sujeta="grapas y tapizados", **I)
pieza("aislanteTablero", "Aislante de la pared cortafuego", "krAislante", S, ("Manta gruesa con cara de alfombra.", "Detiene el ruido y el calor del motor.", "Va por dentro de la pared cortafuego."), ["cortafuego"], sujeta="grapas", **T, **I)
varias("tapete", "Tapete de piso", "krTapeteDel", S, ("Tapete de hule con canales curvos.", "Protege la alfombra del agua y el lodo.", "Va a los pies de cada asiento."),
       [(60, 26.4, -40), (60, 26.4, 40), (-44, 26.4, -40), (-44, 26.4, 40)], lambda i: ["alfombraDel" if i < 2 else "alfombraCen"], args=(42, 44), mira=ARRIBA, **I)
forma("reposapie", "Apoyo del pie izquierdo", [["caja", "hule", [1.6, 22, 8], [0, 0, 0], 0.6, [0, 0, 36]]], S, ("Placa de hule.", "Descansa el pie izquierdo.", "Va junto al pedal del embrague."), ["alfombraDel"], pos=(82, 36, -62), **I)

# ---------- Pedales ----------
S = "Pedales"
pieza("pedalEmbrague", "Pedal del embrague", "sfPedal", S, ("Palanca de acero con hule.", "Desconecta el motor de la caja para cambiar de marcha.", "Es el de la izquierda."), ["cortafuego"], args=(True,), pos=(86, 60, -50), sujeta="4 tuercas", grupos=("interior", "transmision"), **T)
forma("cilindroMaestroEmb", "Cilindro maestro del embrague", [["x", "plastico", 1.5, 11], ["x", "aceroPulido", 0.5, 5, [-7.4, 0, 0]], ["caja", "plastico", [1.4, 7, 4], [-3, 0, 0], 0.4], ["y", "plastico", 0.8, 3, [2, 2.4, 0]]], S, ("Cilindro hidráulico pequeño.", "Manda presión al cilindro esclavo cuando se pisa el embrague.", "Va en la pared cortafuego."), ["pedalEmbrague"], pos=(103, 62, -52), sujeta="2 tuercas", grupos="transmision", mira=ARRIBA)
cable("lineaEmbrague", "Tubo hidráulico del embrague", "tuboAcero", S, [[108.6, 62, -52], [114, 62, -46], [124, 61, -34], [138, 61, -27], [142, 60.6, -24.5]], ("Tubo de acero con manguera.", "Lleva el líquido del pedal a la caja.", "Va por el compartimiento del motor."), ["cilindroMaestroEmb"], "transmision", mira=ARRIBA)
pieza("pedalAcel", "Pedal del acelerador", "sfPedal", S, ("Pedal con sensor electrónico.", "Pide más o menos fuerza al motor, sin cable.", "Es el de la derecha."), ["cortafuego"], args=(False,), pos=(86, 60, -23), sujeta="2 tuercas", **T, **IE)

# ---------- Tablero ----------
S = "Tablero"
forma("vigaTablero", "Viga del tablero", [["z", "chasis", 2.3, 138], ["caja", "chasis", [6, 10, 1.4], [0, 0, 69], 0.3], ["caja", "chasis", [6, 10, 1.4], [0, 0, -69], 0.3], ["caja", "chasis", [3, 40, 2], [-2, -20, 10], 0.3], ["caja", "chasis", [3, 40, 2], [-2, -20, -10], 0.3], ["caja", "chasis", [10, 4, 12], [0, -4, -36], 0.4]], S,
      ("Tubo de acero de lado a lado.", "Sostiene el tablero y la columna de dirección.", "Va entre los dos pilares delanteros."), ["cortafuego"], pos=(76, 83, 0), sujeta="pernos", **T, **I)
pieza("climatizador", "Unidad de aire y calefacción", "sfClimatizador", S, ("Caja plástica con evaporador, calefactor y ventilador.", "Enfría o calienta el aire de la cabina.", "Va detrás del tablero, al centro y del lado derecho."), ["cortafuego"], pos=(80, 70, 0), sujeta="pernos a la pared", **T, **IE)
pieza("tablero", "Tablero", "krTableroMandos", S, ("Pieza grande de plástico.", "Sostiene instrumentos, pantalla, rejillas y bolsa de aire.", "Va de puerta a puerta, bajo el parabrisas."), ["vigaTablero"], sujeta="pernos y grapas", tapa=["vigaTablero", "climatizador"], **T, **I)
pieza("instrumentos", "Grupo de instrumentos", "krInstrumentos", S, ("Tacómetro, velocímetro y pantalla con gasolina y temperatura.", "Informa al conductor.", "Va bajo la visera del tablero."), ["tablero"], pos=(60, 90.6, -36), giro=(0, 0, 16), sujeta="4 tornillos", **T, **IE)
pieza("micaInstrumentos", "Mica de los instrumentos", "krMicaInstrumentos", S, ("Plástico transparente.", "Protege las agujas.", "Va frente al grupo de instrumentos."), ["instrumentos"], pos=(59.4, 90.6, -36), giro=(0, 0, 16), **T, **I)
pieza("panelRodillas", "Panel bajo la columna", "krPanelRodillas", S, ("Panel plástico.", "Cubre la columna y protege las rodillas.", "Va bajo el volante."), ["tablero"], sujeta="tornillos", **T, **I)
pieza("guantera", "Guantera", "krGuantera", S, ("Cajón con tapa y manija.", "Guarda documentos y objetos.", "Va frente al acompañante."), ["tablero"], pos=(54.6, 67.4, 39.6), giro=(0, 0, -14), sujeta="2 topes y bisagra", **T, **I)
pieza("marcoRejillas", "Marco de las rejillas centrales", "krMarcoRejillas", S, ("Marco plástico plateado.", "Rodea las dos rejillas del centro.", "Va arriba de la pantalla."), ["tablero"], sujeta="grapas", **T, **I)
varias("rejilla", "Rejilla central de aire", "krRejilla", S, ("Rejilla con aletas que se orientan.", "Dirige el aire hacia los ocupantes.", "Va en el centro del tablero."), [(52.2, 90.9, -8.2), (52.2, 90.9, 8.2)], ["marcoRejillas"], args=(11, 5.6), **T, **I)
par("rejillaLado", "Rejilla lateral de aire", "krRejillaLado", S, ("Rejilla alta con marco plateado.", "Dirige el aire hacia los ocupantes y las ventanas.", "Va en la esquina del tablero."), ["tablero"], genero="a", pos=(57, 87, 62.4), **I)
forma("botonEmergencia", "Botón de luces de emergencia", [["caja", "negroPiano", [1.4, 3, 3.6], [0, 0, 0], 0.4], ["tubo", "rojo", [[-0.75, -0.8, -1], [-0.75, -0.8, 1], [-0.75, 0.9, 0], [-0.75, -0.8, -1]], 0.1]], S, ("Botón con un triángulo rojo.", "Enciende las cuatro luces direccionales a la vez.", "Va entre las dos rejillas centrales."), ["marcoRejillas"], pos=(52, 91.4, 0), **T, **IE)
pieza("panelRadio", "Panel de la pantalla", "krPanelRadio", S, ("Marco negro brillante.", "Rodea la pantalla.", "Va en el centro del tablero."), ["tablero"], sujeta="grapas", **T, **I)
pieza("radio", "Radio con pantalla de 7 pulgadas", "krRadio", S, ("Pantalla táctil con teclas a los lados.", "Controla la música y el teléfono, y muestra la cámara trasera.", "Va en el centro del tablero."), ["panelRadio"], sujeta="4 tornillos", **T, **IE)
forma("botonEncendido", "Botón de encendido", [["x", "plataInt", 2, 1.2], ["x", "negroPiano", 1.7, 1.6, [-0.1, 0, 0]], ["aro", "blanco", 0.7, 0.1, [-0.95, 0, 0], "x"], ["caja", "blanco", [0.1, 0.9, 0.16], [-0.95, 0.5, 0], 0]], S, ("Botón redondo.", "Enciende o apaga el motor con el pie en el embrague, si la llave está cerca.", "Va a la izquierda de la pantalla."), ["tablero"], pos=(54.2, 81, -17.4), giro=(0, 10, 0), **T, **IE)
pieza("controlClima", "Mandos del aire y la calefacción", "krControlClima", S, ("Panel plateado con tres perillas y cuatro botones.", "Ajustan ventilador, temperatura y dirección del aire.", "Va debajo de la pantalla."), ["tablero"], sujeta="4 tornillos", **T, **IE)
pieza("portaObjetos", "Portaobjetos con tomas", "krPortaObjetos", S, ("Hueco con toma de 12 voltios, USB y entrada auxiliar.", "Guarda el teléfono y lo carga.", "Va en la parte baja del centro."), ["tablero"], sujeta="4 tornillos", **T, **IE)
forma("rejillaDesempanador", "Rejilla del desempañador", [["caja", "plastico", [4, 0.8, 92], [0, 0, 0], 0.3], *[["caja", "negroMate", [3, 0.4, 1], [0, 0.4, -43 + i * 3.6], 0] for i in range(25)]], S, ("Rejilla larga.", "Sopla aire al parabrisas para quitar el vaho.", "Va sobre el tablero, junto al vidrio."), ["tablero"], pos=(88, 98.9, 0), mira=(-1, 1, 0.3), **I)
pieza("bolsaPasajero", "Bolsa de aire del acompañante", "sfBolsa", S, ("Bolsa plegada con generador de gas.", "Se infla en un choque de frente.", "Va dentro del tablero, frente al acompañante."), ["tablero"], pos=(74, 94.2, 39), sujeta="tuercas", **T, **IE)

# ---------- Volante ----------
S = "Columna y mandos"
forma("tapasColumna", "Cubiertas de la columna", [["caja", "interiorOscuro", [15, 5, 11], [0, 2, 0], 1.8, [0, 0, -30]], ["caja", "interiorOscuro", [15, 6, 11], [0, -2.6, 0], 1.8, [0, 0, -30]]], S, ("Dos cubiertas plásticas.", "Tapan los mandos y el cableado.", "Van detrás del volante."), ["columna"], pos=(48.6, 84, -36), sujeta="tornillos", **T, **I)
for clave, nom, uso, z in (("mandoLuces", "Mando de luces y direccionales", "Enciende las luces, los antinieblas y las direccionales.", -1), ("mandoLimpia", "Mando de los limpiaparabrisas", "Controla los limpiadores y el agua.", 1)):
    forma(clave, nom, [["tubo", "plastico", [[0, 0, 0], [-0.6, 0.6, z * 6], [-1, 1.4, z * 12]], 0.75], ["caja", "plastico", [2, 2, 4], [-1, 1.4, z * 13.4], 0.8]], S, ("Palanca plástica.", uso, "Va en la columna."), ["tapasColumna"], pos=(46, 86.6, -36 + z * 4.6), sujeta="2 tornillos", **T, **IE)
W = {"giro": (-90, -60, -90)}
pieza("bolsaConductor", "Bolsa de aire del conductor", "krTapaVolante", S, ("Bolsa plegada bajo la tapa del volante.", "Se infla en un choque de frente. También acciona la bocina.", "Va al centro del volante."), ["volante"], pos=(36.2, 91.2, -36), sujeta="2 seguros", acostar="z", **W, **T, **IE)
forma("resorteReloj", "Contacto espiral del volante", [["z", "negro", 4.4, 2], ["z", "blanco", 2.4, 2.2]], S, ("Cinta eléctrica enrollada.", "Lleva corriente a la bolsa de aire y a las teclas aunque el volante gire.", "Va detrás del volante."), ["columna"], pos=(41.6, 88, -36), **W, **T, **IE)

# ---------- Consola ----------
S = "Consola central"
pieza("consola", "Consola central", "krConsola", S, ("Pieza plástica con dos portavasos.", "Cubre el túnel y separa los asientos.", "Va entre los asientos delanteros."), ["alfombraDel", "alfombraCen"], sujeta="tornillos", mira=ARRIBA, **I)
pieza("palanca", "Palanca de cambios", "krPalancaCambios", S, ("Palanca con funda y pomo con el dibujo de las marchas.", "Selecciona una de las seis marchas o la reversa.", "Va en la consola."), ["consola"], pos=(28, 47.4, 0), sujeta="4 pernos a la base", mira=ARRIBA, grupos=("interior", "transmision"))
forma("basePalanca", "Base de la palanca de cambios", [["caja", "plastico", [18, 5, 11], [0, 0, 0], 0.8], ["y", "aceroPulido", 1.2, 6, [0, 3, 0]], ["caja", "zinc", [2, 5, 1], [3, -1, 5.6], 0.3], ["caja", "zinc", [2, 5, 1], [-3, -1, -5.6], 0.3]], S, ("Caja con una rótula.", "Convierte el movimiento de la palanca en el jalón de dos cables.", "Va atornillada al túnel, debajo de la consola."), ["alfombraDel"], pos=(28, 40.6, 0), sujeta="4 pernos", mira=ARRIBA, grupos=("interior", "transmision"))
for n, (nom, uso, dz, fin) in enumerate((("de selección", "Elige entre las filas de marchas.", 5.6, [133.6, 60, -27]), ("de cambio", "Mete la marcha elegida.", -5.6, [139, 58.6, -20.4]))):
    cable(f"cableCambios{n + 1}", f"Cable {nom} de marchas", "control", S, [[28 + (3 if n == 0 else -3), 38.4, dz], [48, 39, dz * 0.8], [76, 40, dz * 0.4], [97, 47, -8 + dz * 0.4], [112, 55, -17 + dz * 0.4], fin], ("Cable de acero con funda.", uso, "Va por el túnel y cruza la pared cortafuego hasta la caja."), ["basePalanca", "palancaSelector"], ("interior", "transmision"), mira=ARRIBA)
pieza("apoyabrazos", "Descansabrazos", "krApoyabrazos", S, ("Cojín largo con caja debajo.", "Apoya el brazo y guarda objetos.", "Va entre los asientos, atrás de la palanca."), ["consola"], pos=(-46, 58, 1), sujeta="bisagra", mira=ARRIBA, **I)

# ---------- Asientos delanteros ----------
S = "Asientos delanteros"
RD = 111
for suf, s, quien in (("Der", 1, "acompañante"), ("Izq", -1, "conductor")):
    m = {"mira": (0.5, 0.6, s)}
    z = 37 * s
    for n, dz in enumerate((-17, 17)):
        pieza(f"riel{suf}{n + 1}", f"Riel {n + 1} del asiento del {quien}", "sfRiel", S, ("Dos perfiles de acero que se deslizan.", "Permite mover el asiento adelante y atrás.", "Va atornillado al piso."), ["alfombraCen", "alfombraDel"], pos=(-10, 32.4, z + dz), sujeta="2 pernos al piso", tipo="rielAsiento", cantidad=4, **m, **I)
    forma(f"base{suf}", f"Estructura del asiento del {quien}", [["caja", "chasis", [44, 5, 2], [0, 0, 17], 0.4], ["caja", "chasis", [44, 5, 2], [0, 0, -17], 0.4], ["z", "chasis", 1.3, 36, [18, 0, 0]], ["z", "chasis", 1.3, 36, [-18, 0, 0]], *[["x", "acero", 0.3, 38, [0, 2, -12 + i * 6]] for i in range(5)]], S, ("Marco de acero con resortes.", "Sostiene el cojín y el respaldo.", "Va sobre los rieles."), [f"riel{suf}1", f"riel{suf}2"], pos=(-10, 37.4, z), sujeta="pernos", **m, **I)
    pieza(f"cojin{suf}", f"Cojín del asiento del {quien}", "krCojin", S, ("Espuma con tapizado de tela y centro acolchado en rombos.", "Es la parte donde se sienta la persona.", "Va sobre la estructura."), [f"base{suf}"], args=(52, 50, 13, 3.6), pos=(-36, 45, z), giro=(0, 0, 6), **m, **I)
    pieza(f"armazon{suf}", f"Armazón del respaldo del {quien}", "sfArmazonRespaldo", S, ("Marco de tubo de acero.", "Da fuerza al respaldo.", "Va dentro del respaldo."), [f"base{suf}"], args=(50, 38), pos=(-34, 44, z), giro=(0, 0, RD), sujeta="pernos", **m, **I)
    pieza(f"respaldo{suf}", f"Respaldo del asiento del {quien}", "krCojin", S, ("Espuma con tapizado y soportes laterales.", "Sostiene la espalda.", "Va en el armazón. Se reclina."), [f"armazon{suf}", f"cojin{suf}"], args=(60, 49, 12, 4.4, 0.16), pos=(-35, 46, z), giro=(180, 0, -RD), tapa=[f"armazon{suf}"], **m, **I)
    pieza(f"bolsaLado{suf}", f"Bolsa de aire lateral del {quien}", "krForma", S, ("Bolsa plegada con generador de gas.", "Protege el pecho en un choque de lado.", "Va dentro del costado del respaldo."), [f"armazon{suf}"], args=([["caja", "negroMate", [5, 24, 4], [0, 0, 0], 0.8], ["y", "galvanizado", 1.2, 16, [2, 0, 1.4]]], {}, 1), pos=(-46, 74, z + s * 19), giro=(0, 0, RD - 90), sujeta="2 tuercas", tipo="bolsaLado", cantidad=2, **m, **IE)
    pieza(f"cabecera{suf}", f"Apoyacabezas del {quien}", "krCabecera", S, ("Cojín con dos varillas.", "Protege el cuello en un choque por detrás.", "Va arriba del respaldo."), [f"respaldo{suf}"], args=(26,), pos=(-56.6, 102.6, z), giro=(180, 0, -104), tipo="cabeceraDel", cantidad=2, **m, **I)
    forma(f"tapaAsiento{suf}", f"Cubierta lateral del asiento del {quien}", [["caja", "interiorOscuro", [42, 9, 2], [0, 0, 0], 0.9], ["caja", "interiorOscuro", [13, 2, 2], [4, 1, s * 1.6], 0.8], ["z", "interiorOscuro", 3, 2, [-16, 1, s * 1.6]]], S, ("Cubierta plástica con palancas.", "Tapa la estructura. Sus mandos reclinan el respaldo" + (" y suben el asiento." if s < 0 else "."), "Va del lado de la puerta."), [f"base{suf}"], pos=(-12, 40.6, z + s * 25), sujeta="tornillos", **m, **I)

# ---------- Asiento trasero ----------
S = "Asiento trasero"
R = {"mira": (0.8, 0.7, 0.5)}
RT = 107
pieza("cojinTras", "Cojín trasero", "krCojin", S, ("Espuma con tapizado de tela, de una sola pieza.", "Asiento de la segunda fila, para tres personas.", "Va sobre el piso elevado."), ["pisoTras"], args=(50, 120, 13, 1.4, 0, 3), pos=(-107, 50, 0), giro=(0, 0, 5), sujeta="ganchos y 2 pernos", **R, **I)
for k, w, z, nom, div in (("Izq", 70, -21, "izquierdo (60 %)", 2), ("Der", 42, 35, "derecho (40 %)", 1)):
    pieza(f"respaldoTras{k}", f"Respaldo trasero {nom}", "krCojin", S, ("Espuma con tapizado sobre un panel de acero.", "Se pliega para ampliar la cajuela.", "Va detrás del cojín."), ["cojinTras"], args=(54, w, 11, 1.4, 0, div), pos=(-104, 52, z), giro=(180, 0, -RT), sujeta="2 bisagras y 1 seguro", **R, **I)
    a = radians(RT)
    forma(f"panelRespaldo{k}", f"Panel trasero del respaldo {nom}", [["caja", "alfombra", [50, 1, w - 2], [27, 0, 0], 0.4], ["caja", "galvanizado", [6, 1.4, 4], [46, -0.6, 0], 0.4]], S, ("Lámina con alfombra y seguro.", "Cierra el respaldo por detrás.", "Va hacia la cajuela."), [f"respaldoTras{k}"], pos=(-104 - 6 * sin(a), 52 + 6 * cos(a), z), giro=(0, 0, RT), sujeta="tornillos", mira=(-1, 0.6, 0.4), **I)
varias("cabeceraTras", "Apoyacabezas trasero", "krCabecera", S, ("Cojín con dos varillas.", "Protege el cuello.", "Va arriba del respaldo trasero."), [(-121, 106, -38), (-121, 106, 0), (-121, 106, 36)], lambda i: ["respaldoTrasDer" if i == 2 else "respaldoTrasIzq"], args=(22,), giros=[(180, 0, -103)] * 3, **R, **I)

# ---------- Cinturones ----------
S = "Cinturones de seguridad"
for pref, donde, x, zt, yt, za, ya, ap, ancla, yb, xb in (("Del", "delantero", -20, 57.6, 122, 64, 38, "lateral", 63, 30, -14), ("Tras", "trasero", -126, 48, 111, 46, 101, "bandeja", 56, 54, -104)):
    a = f"{ap}*" if pref == "Del" else ap
    par(f"retractor{pref}", f"Retractor del cinturón {donde}", "krForma", S, ("Carrete con resorte" + (" y pretensor." if pref == "Del" else "."), "Enrolla la cinta y la traba en un frenazo.", "Va dentro del pilar." if pref == "Del" else "Va debajo de la repisa trasera."), [a], args=([["caja", "galvanizado", [9, 10, 5], [0, 0, 0], 0.5], ["x", "plastico", 4, 2, [5.4, 0, 0]], ["x", "negroMate", 2.8, 9.4, [0, 0, -1]]], {}), pos=(x, ya, za), sujeta="1 perno", **IE)
    ruta = [[x, ya + 4, za - 2], [x, (ya + yt) / 2, za - 3.4], [x, yt, zt], [x + 1, yt - 16, zt - 0.6], [x + (xb - x) * 0.5, (yt + yb) / 2, (zt + ancla) / 2], [xb, yb + 2, ancla]] if pref == "Del" else [[x, ya + 4, za], [x, yt, zt], [x + 4, yt - 1.4, zt], [-109, 92, 50], [-101, 72, 53], [xb + 2, 58, ancla - 1]]
    par(f"cinta{pref}", f"Cinturón {donde}", "sfCintaPar", S, ("Cinta de poliéster con lengüeta.", "Sujeta a la persona en un choque.", "Pasa por la guía superior y termina junto al asiento."), [f"retractor{pref}*"], args=(ruta,), sujeta="1 perno al piso", **I)
    par(f"anillo{pref}", f"Guía superior del cinturón {donde}", [["caja", "plastico", [7, 5, 1.6], [0, 0, 0], 0.7], ["z", "plastico", 1.7, 2.2, [0, 2.4, 0]]] if pref == "Del" else [["caja", "plastico", [4, 1.4, 8], [0, 0, 0], 0.5]], S, ("Guía de acero con cubierta plástica." if pref == "Del" else "Guía plástica.", "Pone la cinta a la altura del hombro.", "Va arriba en el pilar." if pref == "Del" else "Va en la repisa trasera."), [f"cinta{pref}*"], genero="a", pos=(x, yt + 1, zt + 1.4) if pref == "Del" else (x, 110, zt), sujeta="1 perno", **I)
varias("hebilla", "Hebilla del cinturón", "sfHebilla", S, ("Caja con botón rojo.", "Traba la lengüeta del cinturón.", "Va junto al asiento."), [(-32, 45, -12.4), (-32, 45, 12.4), (-100, 53, -26), (-100, 53, 10), (-100, 53, 18)], lambda i: [("baseIzq", "baseDer", "pisoTras", "pisoTras", "pisoTras")[i]], mira=ARRIBA, sujeta="1 perno", **I)
forma("cintaCentral", "Cinturón trasero central", [["caja", "negroMate", [0.4, 4.6, 22], [0, 0, 0], 0.1, [0, 0, 60]], ["caja", "acero", [0.5, 5, 5], [0, 0, 13], 0.3, [0, 0, 60]]], S, ("Cinta de poliéster con lengüeta.", "Sujeta a la persona del centro.", "Va al centro del asiento trasero."), ["cojinTras"], pos=(-97, 59, -4), mira=ARRIBA, **I)

# ---------- Tapizados ----------
S = "Tapizados"
for cual, pref, nom in ((0, "Del", "delantera"), (1, "Tras", "trasera")):
    par(f"forro{pref}", f"Tapizado de la puerta {nom}", "krForro", S, ("Panel con descansabrazos curvo, manija, bolsillo y rejilla de la bocina.", "Cubre el mecanismo de la puerta.", "Va por dentro de la puerta."), [f"puerta{pref}*"], args=(cual,), sujeta="tornillos y grapas", puerta=f"{pref.lower()}*", mira=None, **I)
    par(f"forroEstribo{pref}", f"Moldura interior del estribo, puerta {nom}", "krForroEstribo", S, ("Tira plástica.", "Sujeta el borde de la alfombra y protege el estribo.", "Va al pie de la puerta."), ["alfombraCen"], args=(cual,), genero="a", sujeta="grapas", **I)
    for suf, s in (("Der", 1), ("Izq", -1)):
        n = 4 if (cual == 0 and s < 0) else 1
        fig = [["caja", "plastico", [11 if n > 1 else 6, 0.8, 5 if n > 1 else 3.4], [0, 0, 0], 0.3]]
        fig += [["caja", "negroMate", [2.4, 0.8, 1.6], [(i // 2) * 3.6 - 1.8, 0.6, (i % 2) * 2.2 - 1.1], 0.3] for i in range(4)] if n > 1 else [["caja", "negroMate", [2.6, 0.8, 1.6], [0, 0.6, 0], 0.3]]
        forma(f"mandoVidrio{pref}{suf}", f"Mando de vidrios, puerta {nom} {'derecha' if s > 0 else 'izquierda'}", fig, S, ("Cuatro interruptores." if n > 1 else "Interruptor eléctrico.", "Suben y bajan los cuatro vidrios." if n > 1 else "Sube y baja el vidrio de esa puerta.", "Va en el descansabrazos."), [f"forro{pref}{suf}"], pos=(34 if cual == 0 else -46, 70, s * 69), puerta=f"{pref.lower()}{suf}", mira=(0, 0.8, -s), **IE)
par("forroPilarA", "Tapizado del pilar delantero", "krForroPilarA", S, ("Cubierta plástica gris claro.", "Tapa el pilar junto al parabrisas.", "Va entre el parabrisas y la puerta."), ["lateral*"], sujeta="grapas", **I)
par("forroPilarBInf", "Tapizado inferior del pilar central", "krForroPilarB", S, ("Cubierta plástica.", "Tapa el pilar y el retractor del cinturón.", "Va entre las dos puertas."), ["lateral*"], args=(False,), sujeta="grapas", **I)
par("forroPilarBSup", "Tapizado superior del pilar central", "krForroPilarB", S, ("Cubierta plástica con ranura para el cinturón.", "Tapa el pilar.", "Va entre las dos puertas."), ["lateral*"], args=(True,), sujeta="grapas", **I)
par("forroPilarC", "Tapizado del pilar trasero", "krForroPilarC", S, ("Cubierta plástica.", "Tapa la lámina junto a la luneta.", "Va a los lados de la luneta."), ["costado*"], sujeta="grapas", **I)
pieza("forroTecho", "Tapizado del techo", "krForroTecho", S, ("Panel moldeado con tela gris claro.", "Aísla del calor y del ruido.", "Va bajo el techo."), ["techo", "lateralDer", "lateralIzq"], sujeta="agarraderas, viseras y grapas", mira=(0.4, -0.7, 0.6), **I)
pieza("forroBandeja", "Repisa trasera", "krForroRespaldo", S, ("Panel forrado.", "Cubre la lámina detrás del asiento.", "Va bajo la luneta."), ["bandeja"], sujeta="grapas", mira=(1, 0.8, 0.3), **I)
par("visera", "Visera", "krVisera", S, ("Panel que gira.", "Tapa el sol.", "Va arriba del parabrisas."), ["forroTecho"], genero="a", sujeta="2 tornillos", mira=HACIA_TABLERO, **I)
forma("retrovisor", "Espejo retrovisor interior", [["caja", "plastico", [2.4, 6, 24], [0, 0, 0], 1.1], ["caja", "espejoVidrio", [0.3, 5, 22], [-1.25, 0, 0], 0.1], ["tubo", "plastico", [[1, 0, 0], [4, 2.4, 0], [9, 4.6, 0]], 0.8]], S, ("Espejo con posición para la noche.", "Deja ver hacia atrás.", "Va pegado al parabrisas."), ["parabrisas"], pos=(24, 128, 0), giro=(0, 0, 6), **T, **I)
varias("agarradera", "Agarradera del techo", [["tubo", "techoTela", [[-9, 1.4, 1], [-8, -0.6, 0], [0, -2.4, -1], [8, -0.6, 0], [9, 1.4, 1]], 0.8]], S, ("Manija plegable.", "Ayuda a subir y a sostenerse.", "Va sobre las puertas."), [(8, 134.6, 48), (-66, 135.4, 48), (-66, 135.4, -48)], ["forroTecho"], sujeta="2 tornillos", mira=(0.2, -0.6, -1), **I)
par("bolsaCortina", "Bolsa de aire de cortina", "krBolsaCortina", S, ("Bolsa larga enrollada.", "Baja sobre las ventanas en un choque de lado.", "Va en el borde del techo, detrás del tapizado."), ["lateral*"], genero="a", sujeta="pernos", **IE)

# ---------- Cajuela ----------
S = "Cajuela"
A = {"mira": (-1, 0.8, 0.4)}
par("forroCajuelaLado", "Tapizado lateral de la cajuela", "krForroCajuelaLado", S, ("Panel de alfombra moldeada.", "Cubre el paso de rueda.", "Va a cada lado de la cajuela."), ["costadoInt*"], sujeta="grapas", **I)
pieza("pisoCajuela", "Tapa del repuesto", "krPisoCajuela", S, ("Panel rígido con alfombra.", "Cubre la llanta de repuesto y sirve de piso.", "Va en el fondo de la cajuela."), ["pisoTras"], tapa=["rinRep", "llantaRep", "mariposaRep", "gato", "llaveRueda"], **A, **I)
pieza("forroUmbral", "Moldura del borde de la cajuela", "krForroUmbral", S, ("Moldura plástica.", "Protege el borde al meter equipaje.", "Va detrás, bajo la cerradura."), ["panelTras"], sujeta="grapas", **A, **I)
forma("gato", "Gato", [["caja", "chasis", [16, 2, 6], [0, -4, 0], 0.4], ["caja", "chasis", [12, 1.6, 4], [0, 0, 0], 0.4, [0, 0, 28]], ["caja", "chasis", [12, 1.6, 4], [0, 0, 0], 0.4, [0, 0, -28]], ["caja", "chasis", [6, 1.6, 5], [0, 3, 0], 0.4], ["x", "zinc", 0.7, 20]], S, ("Gato de tijera.", "Levanta el auto para cambiar una rueda.", "Va dentro del rin de repuesto."), ["rinRep"], pos=(-176, 36.6, 8), **A, **I)
forma("llaveRueda", "Llave de ruedas", [["tubo", "chasis", [[0, 0, 0], [20, 0, 0], [23, 1, 0], [24, 4, 0]], 0.7], ["y", "chasis", 1.4, 2.4, [24, 5, 0]]], S, ("Llave en L.", "Afloja las tuercas de las ruedas.", "Va junto al gato."), ["rinRep"], pos=(-188, 36, -8), **A, **I)
