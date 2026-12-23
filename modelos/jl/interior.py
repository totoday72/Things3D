"""Interior: tablero con pantalla de 12.3 pulgadas, dos filas de asientos, barra antivuelco larga y bolsas de aire."""
from ._jl import ARRIBA, LADOS, LARGO, cabina, forma, heredar, par, pieza, varias

I = {"grupos": "interior"}
IE = {"grupos": ("interior", "electrico")}
T = {"mira": (-1, 0.6, 0.3)}
CARA = (0, -90, 0)

S = "Piso y alfombra"
heredar("alfombraDel", "aislanteCorta", mover=cabina, cambios={
    "alfombraDel": {"dibujo": "jlAlfombra", "args": [], "nombre": "Alfombra de la cabina", "conexion": "Va sobre el piso, bajo las dos filas."},
    "reposapie": {"conexion": "Va a la izquierda del pedal del freno."},
})
varias("tapeteTras", "Tapete trasero", "jpTapete", S, ("Tapete de hule.", "Protege la alfombra del agua y el lodo.", "Va a los pies de la segunda fila."), [(-86, 62.2, -42), (-86, 62.2, 42)], ["alfombraDel"], args=(30, 38), mira=ARRIBA, **I)

# ---------- Tablero ----------
S = "Tablero"
heredar("vigaTablero", "climatizador")
pieza("tablero", "Tablero", "jlTablero", S, ("Pieza horizontal con una franja acolchada y costura roja.", "Sostiene instrumentos, pantalla, rejillas y bolsa de aire.", "Va de puerta a puerta, bajo el parabrisas."), ["vigaTablero", "climatizador"], sujeta="pernos y grapas", tapa=["climatizador"], **T, **I)
pieza("instrumentos", "Grupo de instrumentos", "jlInstrumentos", S, ("Tacómetro, velocímetro y una pantalla de 7 pulgadas entre los dos.", "Informa la velocidad, las vueltas del motor, la gasolina, el modo 4x4 y las fallas.", "Va bajo la visera, frente al conductor."), ["tablero"], args=(12,), pos=(42.4, 113.4, -36), giro=CARA, sujeta="4 tornillos", **T, **IE)
pieza("marcoCentral", "Marco central", "jlMarcoCentral", S, ("Marco plástico con huecos para rejillas y mandos.", "Rodea la pantalla, las rejillas y los mandos del aire.", "Va al centro del tablero."), ["tablero"], pos=(41.4, 98, 0), giro=CARA, sujeta="grapas", **T, **I)
pieza("radio", "Pantalla Uconnect 5 de 12.3 pulgadas", "jlPantalla", S, ("Pantalla táctil ancha.", "Muestra música, mapas, teléfono, cámaras y las páginas de manejo todo terreno.", "Va arriba, al centro del tablero."), ["marcoCentral"], pos=(39.4, 109.6, 0), giro=CARA, sujeta="4 tornillos", **T, **IE)
pieza("controlClima", "Mandos del aire y la calefacción", "jlControlClima", S, ("Tres perillas y una fila de botones.", "Ajustan la temperatura de cada lado, el volumen y el ventilador.", "Van debajo de las rejillas centrales."), ["marcoCentral"], pos=(40.6, 93, 0), giro=CARA, sujeta="4 tornillos", **T, **IE)
pieza("botonera", "Interruptores centrales", "jlBotonera", S, ("Dos filas de botones con luz.", "Manejan los vidrios, los bloqueos de los ejes, el desconector de la barra estabilizadora y cuatro accesorios.", "Van debajo de los mandos del aire."), ["marcoCentral"], pos=(40.6, 84, 0), giro=CARA, sujeta="tornillos", **T, **IE)
pieza("rejillaCentral", "Rejillas centrales de aire", "jlRejillaCentral", S, ("Dos rejillas rectangulares con aletas.", "Dirigen el aire hacia los ocupantes.", "Van debajo de la pantalla."), ["marcoCentral"], pos=(40.6, 100.2, 0), giro=CARA, sujeta="grapas", **T, **I)
varias("rejilla", "Rejilla lateral de aire", "jpRejillaAire", S, ("Rejilla redonda con aletas.", "Dirige el aire hacia los ocupantes.", "Va en cada punta del tablero."), [(44.4, 107, -60.6), (44.4, 107, 60.6)], ["tablero"], giros=[CARA] * 2, args=(4,), sujeta="grapas", **T, **I)
heredar("guantera", "parlanteTableroIzq", cambios={
    "guantera": {"pos": (47.4, 91, 37)}, "asaTablero": {"pos": (41, 107, 37)},
    "tomaCorriente": {"nombre": "Tomas USB y de 12 voltios", "pos": (40.8, 77.6, 0)}, "bolsaPasajero": {"pos": (54, 109, 37)},
})

# ---------- Volante ----------
heredar("tapasColumna", "pedalAcel", cambios={
    "interruptorEnc": {"nombre": "Botón de encendido", "definicion": "Botón que reconoce la llave sin sacarla del bolsillo.", "uso": "Enciende y apaga el vehículo.", "conexion": "Va en el tablero, a la derecha del volante.", "apoyos": ["tablero"], "pos": (43, 101, -20), "sujeta": "1 seguro",
                       "args": [[["x", "negro", 2, 4, [1, 0, 0]], ["x", "plata", 2.2, 0.5, [-1, 0, 0]], ["x", "negroBrillante", 1.8, 0.5, [-1.3, 0, 0]], ["x", "ledAmbar", 0.4, 0.2, [-1.6, 0.9, 0]]], {}, 1]},
    "volante": {"definicion": "Aro forrado en cuero con tres brazos, costura y botones de audio y crucero."},
})

# ---------- Consola ----------
S = "Consola central"
pieza("consola", "Consola central", "jpConsola", S, ("Pieza plástica con dos portavasos.", "Cubre el túnel y separa los asientos.", "Va entre los asientos delanteros."), ["alfombraDel"], sujeta="tornillos", mira=ARRIBA, **I)
heredar("botaTransf", "tapaConsola", cambios={"botaTransf": {"pos": (33, 81, -8.6)}})
forma("salidaTras", "Rejillas y tomas para la segunda fila", [["caja", "interiorOscuro", [3, 18, 19], [0, 0, 0], 1.2], *[["caja", "negroMate", [1, 0.5, 7], [-1.4, 3 + i * 1.5, z], 0.1] for i in range(3) for z in (-4.4, 4.4)], *[["caja", "negro", [0.8, 1.4, 2.2], [-1.4, -3, z], 0.2] for z in (-6, -2, 2, 6)]], S, ("Panel con dos salidas de aire y puertos USB.", "Enfría y carga los aparatos de los pasajeros de atrás.", "Va atrás de la consola."), ["consola"], pos=(-42.4, 80, 0), mira=(-1, 0.6, 0.3), **IE)

# ---------- Asientos ----------
TELA = (("Espuma tapizada en cuero", "Espuma tapizada en tela negra con costura roja"), (" Se reclina y se pliega para pasar atrás.", " Se reclina."), ("cuero", "tela"))
heredar("rielDer1", "palancaAsientoIzq", mover=lambda x: x, textos=TELA)
S = "Asiento trasero"
R = {"mira": (0.8, 0.8, 0.5)}
forma("baseTras", "Estructura del asiento trasero", [["caja", "chasis", [40, 3, 2.4], [0, 0, z], 0.4] for z in (-50, 0, 50)] + [["z", "chasis", 1.4, 112, [x, 1, 0]] for x in (16, -16)] + [["caja", "chasis", [3, 6, 3], [x, -3.6, z], 0.4] for x in (16, -16) for z in (-50, 50)], S, ("Marco de acero.", "Sostiene el asiento.", "Va delante del eje trasero."), ["alfombraDel", "pisoTras"], pos=(-118, 71, 0), sujeta="pernos", **R, **I)
pieza("cojinTras", "Cojín trasero", "jpCojin", S, ("Espuma tapizada en tela negra con costura roja, para tres personas.", "Asiento de la segunda fila.", "Va sobre su estructura."), ["baseTras"], args=(48, 124, 13, 0, 0, 5), pos=(-142, 74, 0), giro=(0, 0, 5), **R, **I)
for clave, nom, ancho, z, n in (("Der", "derecha", 46, 38, 2), ("Izq", "izquierda", 66, -19, 3)):
    pieza(f"respaldoTras{clave}", f"Parte {nom} del respaldo trasero", "jpCojin", S, ("Espuma tapizada en tela sobre un panel de acero.", "Se pliega hacia adelante para ampliar la zona de carga. Está dividido 60/40.", "Va detrás del cojín."), ["cojinTras"], args=(58, ancho, 11, 0, 0, n), pos=(-142, 78, z), giro=(0, 180, 72), sujeta="1 seguro y 2 bisagras", **R, **I)
varias("cabeceraTras", "Apoyacabezas trasero", "jpCabecera", S, ("Cojín con dos varillas.", "Protege el cuello.", "Va arriba del respaldo trasero."), [(-158, 135.4, -38), (-158, 135.4, 0), (-158, 135.4, 38)], lambda i: [("respaldoTrasIzq", "respaldoTrasIzq", "respaldoTrasDer")[i]], giros=[(0, 180, 72)] * 3, args=(22,), **R, **I)

# ---------- Barra antivuelco ----------
S = "Barra antivuelco"
B = {"mira": (0.4, 0.8, 1), **I}
heredar("barraPrincipal", "asaTecho4", mover=lambda x: x, cambios={
    "barraPrincipal": {"apoyos": ["piso", "pilarCentralDer", "pilarCentralIzq"], "conexion": "Va entre las dos filas, de lado a lado."},
    "barraLateral*": {"dibujo": "jlLateralRollo"},
    "barraTras": {"args": [[[-196, 171.4, -54], [-197, 173, -30], [-197, 173.6, 0], [-197, 173, 30], [-196, 171.4, 54]], 2.8]},
    "barraSonido": {"definicion": "Caja con parlantes y luz de cabina."},
    "asaTecho3": {"pos": (-92, 169.4, 56)}, "asaTecho4": {"pos": (-92, 169.4, -56)},
})
pieza("barraMedia", "Travesaño sobre la segunda fila", "jpBarraRollo", S, ("Tubo de acero con forro.", "Une los dos tubos laterales sobre el asiento trasero.", "Va detrás de las cabezas de la segunda fila."), ["barraLateralDer", "barraLateralIzq"], args=([[-150, 172, -54], [-151, 173.8, -30], [-151, 174.4, 0], [-151, 173.8, 30], [-150, 172, 54]], 2.8), sujeta="pernos", **B)
par("bolsaCortina", "Bolsa de aire de cortina", [["tubo", "negroMate", [[14, 167.2, 58.4], [-20, 169.6, 59.6], [-90, 170.6, 59.8], [-140, 170.2, 59.6]], 1.7], *[["caja", "zinc", [3, 3, 0.6], [x, 171.4, 59.4], 0.2] for x in (-10, -60, -110)]], S, ("Bolsa larga enrollada con su generador de gas.", "Baja como una cortina para proteger la cabeza en un golpe de lado o un vuelco.", "Va por el borde del techo, sobre las dos filas."), ["barraLateral*"], genero="a", sujeta="grapas y pernos", **IE)

# ---------- Cinturones ----------
heredar("retractorDelDer", "hebilla4", mover=lambda x: x if x > -100 else round(x - LARGO + 24, 2), cambios={
    "hebilla3": {"pos": (-140, 84, -14), "apoyos": ["baseTras"]}, "hebilla4": {"pos": (-140, 84, 22), "apoyos": ["baseTras"]},
})
S = "Cinturones de seguridad"
varias("hebillaC", "Hebilla central", "sfHebilla", S, ("Caja con botón rojo.", "Traba la lengüeta del cinturón.", "Va junto al lugar del centro."), [(-140, 84, 14)], ["baseTras"], mira=ARRIBA, **IE)
for clave, nom, dib, pos, info in (("retractorCentral", "Retractor del cinturón central", [["caja", "galvanizado", [9, 7, 11], [0, 0, 0], 0.5], ["z", "negro", 3, 6]], (-172, 120, -8), ("Carrete con resorte.", "Enrolla la cinta y la traba en un frenazo.", "Va detrás del respaldo.")),):
    forma(clave, nom, dib, S, info, ["respaldoTrasIzq"], pos=pos, sujeta="1 perno", mira=ARRIBA, **I)
pieza("cintaCentral", "Cinturón central trasero", "sfCintaPar", S, ("Cinta de poliéster con lengüeta.", "Sujeta al pasajero del centro.", "Sale por arriba del respaldo."), ["retractorCentral", "cojinTras"], args=([[-170, 124, -8], [-166, 137.6, -8], [-157, 136, -7], [-148, 112, 0], [-141, 91, 12]], 1), mira=(0.8, 0.8, 0.5), **I)

# ---------- Tapizados ----------
S = "Tapizados"
heredar("forroPuertaDer", "manijaIntIzq", cambios={"forroPuerta*": {"nombre": lambda p: p["nombre"].replace("la puerta", "la puerta delantera")}})
par("forroPuertaTras", "Tapizado de la puerta trasera", "jlForroPuertaTras", S, ("Panel con descansabrazos y bolsa de red.", "Cubre el mecanismo de la puerta.", "Va por dentro de la puerta trasera."), ["puertaTras*", "elevadorTras*"], sujeta="tornillos y grapas", puerta="tras*", **I)
par("manijaIntTras", "Manija interior trasera", [["caja", "plata", [9, 2, 1], [0, 0, 0], 0.6], ["caja", "negroMate", [11, 4, 0.8], [0, 0, 0.7], 0.6]], S, ("Manija con marco.", "Abre la puerta desde adentro.", "Va adelante en el tapizado trasero."), ["forroPuertaTras*"], genero="a", pos=(-66, 104, 70), sujeta="1 tornillo", puerta="tras*", **I)
heredar("viseraDer", "forroPorton", mover=cabina, cambios={"visera*": {"pos": lambda p: [10, 169.4, p["pos"][2]]}, "retrovisor": {"pos": (22, 161, 0)}, "forroTecho*": {"dibujo": "jlForroTecho"}})
S = "Zona de carga"
heredar("gato", "llaveRueda")
