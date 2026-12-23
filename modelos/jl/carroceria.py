"""Tina, frente, cuatro puertas, techo rigido negro de tres piezas, vidrios, defensas y ganchos."""
from ._jl import ARRIBA, ATRAS, DERECHA, FRENTE, IZQUIERDA, LADOS, cabina, forma, heredar, par, pieza, varias

K = {"grupos": "carroceria"}
KC = {"grupos": ("carroceria", "chasis")}
ADENTRO = (-1, 0.6, 0.3)
CIERRA = ("Tira de hule.", "No deja entrar agua, polvo ni ruido.")
COSTADO = ("Panel de acero con el hueco de la rueda", "Forma el costado trasero de la carrocería.", "Va detrás de la puerta trasera.")

# ---------- Tina ----------
S = "Tina"
heredar("piso", "soporteRadiador", mover=cabina, cambios={
    "piso": {"dibujo": "jlPiso", "args": [], "definicion": "Lámina de acero con túnel central y travesaños, hasta los pies de la segunda fila."},
    "cubretablero": {"dibujo": "jlCubretablero"},
    "zocalo*": {"dibujo": "jlZocalo", "conexion": "Va debajo de las dos puertas."},
    "costadoDer": {"dibujo": "jlCostado", "conexion": COSTADO[2]},
    "costadoIzq": {"dibujo": "jlCostado", "conexion": COSTADO[2]},
})
par("pilarCentral", "Poste entre las puertas", "jlPilarCentral", S, ("Poste de acero con refuerzo por dentro.", "Sostiene las bisagras de la puerta trasera y recibe la cerradura de la delantera.", "Va entre las dos puertas, del estribo a la cintura."), ["piso", "zocalo*"], sujeta="soldadura", grupos=("carroceria", "interior"))

# ---------- Frente ----------
S = "Parrilla y cofre"
pieza("parrilla", "Parrilla", "jlParrilla", S, ("Pieza pintada con siete ranuras. Las de los extremos quedan recortadas por los faros.", "Deja pasar el aire al radiador. Es el rostro de los Jeep.", "Va al frente, sobre el soporte del radiador."), ["soporteRadiador"], sujeta="grapas y tornillos", mira=FRENTE, **K)
pieza("insertoParrilla", "Inserto de la parrilla", "jlInsertoParrilla", S, ("Siete paneles negros con textura de panal.", "Detiene hojas e insectos antes del radiador.", "Va detrás de las ranuras."), ["parrilla"], sujeta="grapas", mira=FRENTE, **K)
pieza("biselParrilla", "Biseles de la parrilla", "jlBiselParrilla", S, ("Siete marcos de color gris neutro.", "Adorno propio de la Rubicon.", "Va en el borde de cada ranura."), ["parrilla"], sujeta="grapas", mira=FRENTE, **K)
forma("selloParrilla", "Sello de la parrilla al cofre", [["tubo", "hule", [[164, 104, -50], [167, 106, -25], [168, 106.6, 0], [167, 106, 25], [164, 104, 50]], 0.7]], S, (*CIERRA, "Va detrás del borde de la parrilla."), ["parrilla"], sujeta="grapas", mira=FRENTE, **K)
par("guardabarros", "Panel del guardabarros", "jlGuardabarros", S, ("Panel de acero junto al cofre y detrás de la rueda.", "Cierra el costado del motor y sostiene la aleta.", "Va entre la parrilla y el pilar delantero."), ["faldon*", "costadoCabina*", "parrilla"], sujeta="pernos", **K)
par("salidaGuarda", "Salida de aire del guardabarros", "jlSalidaGuarda", S, ("Rejilla de plástico negro.", "Deja salir el aire caliente del motor y baja la presión bajo el cofre.", "Va detrás de la rueda delantera."), ["guardabarros*"], genero="a", sujeta="grapas", **K)
LODO = ("Plástico negro moldeado.", "Detiene el lodo y las piedras que lanza la llanta.")
ALETA = ("Pieza ancha de plástico negro texturizado, de perfil alto.", "Cubre la llanta para que no salpique y deja más recorrido a la suspensión.")
par("guardapolvoDel", "Guardapolvo delantero", "jlGuardapolvo", S, (*LODO, "Va debajo de la aleta delantera."), ["guardabarros*"], args=(False,), sujeta="grapas y tornillos", **K)
par("aletaDel", "Aleta delantera", "jlAletaDel", S, (*ALETA, "Va sobre la rueda delantera."), ["guardapolvoDel*"], genero="a", sujeta="tornillos y grapas", **K)
par("guardapolvoTras", "Guardapolvo trasero", "jlGuardapolvo", "Tina", (*LODO, "Va debajo de la aleta trasera."), ["costado*"], args=(True,), sujeta="grapas y tornillos", **K)
par("aletaTras", "Aleta trasera", "jlAletaTras", "Tina", (*ALETA, "Va sobre la rueda trasera."), ["guardapolvoTras*"], genero="a", sujeta="tornillos y grapas", **K)
heredar("bisagraCofreDer", "bisagraCofreIzq")
H = {"puerta": "cofre", "mira": ARRIBA, **K}
pieza("cofre", "Cofre", "jlCofre", S, ("Tapa de aluminio con un domo central y dos salidas de aire.", "Cubre el motor y deja escapar el calor.", "Va entre la parrilla y el parabrisas. Se abre hacia atrás."), ["bisagraCofreDer", "bisagraCofreIzq", "parrilla"], sujeta="las bisagras y 2 broches", **H)
par("salidaCofre", "Salida de aire del cofre", "jlSalidaCofre", S, ("Rejilla negra con aletas.", "Deja salir el aire caliente del motor.", "Va a cada lado del domo."), ["cofre"], genero="a", sujeta="grapas", puerta="cofre", mira=ARRIBA, **K)
par("calcaCofre", "Calcomanía RUBICON", "jlCalcaCofre", S, ("Calcomanía negra con filo rojo.", "Indica la versión del vehículo.", "Va en el costado del domo del cofre."), ["cofre"], genero="a", sujeta="adhesivo", puerta="cofre", mira=ARRIBA, **K)
pieza("silenciadorCofre", "Aislante del cofre", "jlSilenciadorCofre", S, ("Manta de fibra.", "Absorbe el ruido y el calor del motor.", "Va por dentro del cofre."), ["cofre"], sujeta="grapas", **H)
heredar("brocheCofreDer", "boquillaAguaIzq", sin=("lazoCofre", "topeParabrisas*"))
for suf, s in LADOS:
    m = {"mira": DERECHA if s > 0 else IZQUIERDA, "giro": (0, 0 if s > 0 else 180, 0), **K}
    pieza(f"insigniaJeep{suf}", f"Emblema Jeep {'derecho' if s > 0 else 'izquierdo'}", "jpEmblema", S, ("Letras metálicas.", "Identifica la marca.", "Va en el pilar, delante de la puerta."), [f"costadoCabina{suf}"], args=("Jeep", 9.6, 4), pos=(59.4, 94, s * 77.4), sujeta="adhesivo", tipo="insigniaJeep", cantidad=2, **m)
    pieza(f"insignia4x4{suf}", f"Insignia Trail Rated {'derecha' if s > 0 else 'izquierda'}", "jpInsignia4x4", S, ("Medalla metálica.", "Indica que el vehículo pasó las pruebas de todo terreno de la marca.", "Va en el pilar, delante de la puerta."), [f"costadoCabina{suf}"], pos=(60, 84, s * 77.4), sujeta="adhesivo", tipo="insignia4x4", cantidad=2, **m)

# ---------- Parabrisas ----------
S = "Parabrisas"
pieza("marcoParabrisas", "Marco del parabrisas", "jlMarcoParabrisas", S, ("Marco de aluminio abatible, más inclinado que el del modelo anterior.", "Sostiene el vidrio y el frente del techo. Puede acostarse sobre el cofre.", "Va sobre el panel, unido por dos bisagras."), ["cubretablero", "costadoCabinaDer", "costadoCabinaIzq"], sujeta="2 bisagras y 4 pernos superiores", mira=FRENTE, grupos=("carroceria", "interior"))
par("bisagraParabrisas", "Bisagra del parabrisas", "jlBisagraParabrisas", S, ("Dos hojas pintadas, a la vista.", "Deja abatir el marco hacia adelante.", "Va en cada esquina inferior del marco."), ["marcoParabrisas"], genero="a", sujeta="tornillos Torx", **K)
pieza("parabrisas", "Parabrisas", "jlParabrisas", S, ("Vidrio reforzado Gorilla Glass con borde negro y la cámara delantera al centro.", "Protege del viento y resiste mejor los golpes de piedras.", "Va pegado al marco."), ["marcoParabrisas"], sujeta="adhesivo", mira=FRENTE, **K)
forma("burleteParabrisas", "Empaque inferior del marco", [["tubo", "hule", [[60.6, 118.4, -70], [65.4, 118.4, -40], [66.8, 118.4, 0], [65.4, 118.4, 40], [60.6, 118.4, 70]], 0.8]], S, (*CIERRA, "Va entre el marco y la carrocería."), ["marcoParabrisas"], mira=FRENTE, **K)

# ---------- Puertas delanteras ----------
D = {"seccion": "Puertas delanteras"}
heredar("bisagraFija1Der", "vidrioEspejoIzq", mover=lambda x: x, cambios={  # la puerta delantera mide lo mismo que la del JK
    **{f"{c}*": D for c in ("bisagraFija1", "bisagraFija2", "bisagraMovil1", "bisagraMovil2", "elevador", "manijaExt", "chapaPuerta", "varillaPuerta", "correaPuerta")},
    "puerta*": {**D, "dibujo": "jlPuerta", "args": lambda p: [False, p["args"][-1]], "nombre": lambda p: p["nombre"].replace("Puerta", "Puerta delantera"),
                "definicion": "Puerta de aluminio desmontable con marco para el vidrio.", "conexion": "Va entre el pilar delantero y el poste central."},
    "vidrioPuerta*": {**D, "dibujo": "jlVidrioPuerta", "args": lambda p: [False, p["args"][-1]], "nombre": lambda p: p["nombre"].replace("la puerta", "la puerta delantera")},
    "canalVidrio*": {**D, "dibujo": "jlBurletePuerta", "args": lambda p: [2, False, p["args"][-1]]},
    "burleteVidrio*": {**D, "dibujo": "jlBurletePuerta", "args": lambda p: [1, False, p["args"][-1]]},
    "burletePuerta*": {**D, "dibujo": "jlBurletePuerta", "args": lambda p: [0, False, p["args"][-1]]},
    "tetonPuerta*": {**D, "apoyos": ["pilarCentral*"], "conexion": "Va en el poste central."},
    "espejo*": {**D, "definicion": "Carcasa negra con brazo y luz de punto ciego."},
    "vidrioEspejo*": D,
})

# ---------- Puertas traseras ----------
S = "Puertas traseras"
D = {**K, "puerta": "tras*"}
for n, y in enumerate((103, 71)):
    par(f"bisagraTrasFija{n + 1}", f"Bisagra trasera {'superior' if not n else 'inferior'}, mitad fija", "jlBisagraTras", S, ("Hoja de aluminio pintada, a la vista.", "Recibe la puerta, que se levanta para quitarla.", "Va atornillada al poste central."), ["pilarCentral*"], genero="a", args=(0,), pos=(0, y, 0), sujeta="2 tornillos Torx", **K)
par("puertaTras", "Puerta trasera", "jlPuerta", S, ("Puerta de aluminio desmontable con marco para el vidrio.", "Da entrada a la segunda fila. Se puede quitar para manejar al aire libre.", "Va entre el poste central y el panel trasero."), ["bisagraTrasFija1*", "bisagraTrasFija2*", "zocalo*"], genero="a", args=(True,), sujeta="2 tornillos en las bisagras y 1 en la correa", grupos=("carroceria", "interior"), puerta="tras*")
for n, y in enumerate((103, 71)):
    par(f"bisagraTrasMovil{n + 1}", f"Bisagra trasera {'superior' if not n else 'inferior'}, mitad de la puerta", "jlBisagraTras", S, ("Hoja de aluminio con pasador.", "Gira sobre la mitad fija.", "Va atornillada a la puerta."), ["puertaTras*"], genero="a", args=(1,), pos=(0, y, 0), sujeta="2 tornillos Torx", **D)
par("vidrioPuertaTras", "Vidrio de la puerta trasera", "jlVidrioPuerta", S, ("Vidrio templado oscuro.", "Sube y baja.", "Va dentro del marco de la puerta."), ["puertaTras*"], args=(True,), sujeta="2 tornillos al elevador", **D)
for clave, nom, donde, gen, info in (("canalVidrioTras", "Canal del vidrio trasero", 2, "o", ("Hule con forma de canal.", "Guía el vidrio y lo sella.", "Va dentro del marco.")),
                                     ("burleteVidrioTras", "Moldura exterior del vidrio trasero", 1, "a", ("Tira negra de hule.", "Limpia el vidrio al bajar y no deja entrar agua.", "Va en la base de la ventana.")),
                                     ("burletePuertaTras", "Empaque de la puerta trasera", 0, "o", (*CIERRA, "Va en todo el borde interior de la puerta."))):
    par(clave, nom, "jlBurletePuerta", S, info, ["puertaTras*" if not donde else "vidrioPuertaTras*"], genero=gen, args=(donde, True), **D)
E = {"grupos": ("carroceria", "electrico"), "puerta": "tras*"}
par("elevadorTras", "Elevador del vidrio trasero", [["caja", "galvanizado", [3, 44, 1], [0, 0, 0], 0.3], ["caja", "galvanizado", [16, 4, 1.4], [0, 10, 0.4], 0.3], ["y", "acero", 0.2, 42, [1.8, 0, 0.8]], ["z", "negro", 3.4, 3, [3, -14, -1.6]], ["caja", "negro", [9, 5, 4], [8, -14, -2], 0.8]], S, ("Riel con cable y motor eléctrico.", "Sube y baja el vidrio.", "Va dentro de la puerta trasera."), ["puertaTras*"], pos=(-84, 88, 73.6), sujeta="5 tuercas", **E)
par("manijaExtTras", "Manija exterior trasera", "jpManija", S, ("Manija negra con botón.", "Abre la puerta desde afuera.", "Va atrás, en la parte alta de la puerta trasera."), ["puertaTras*"], genero="a", pos=(-74, 0, 0), sujeta="2 tuercas", **D)
par("chapaPuertaTras", "Cerradura de la puerta trasera", [["caja", "negro", [5, 12, 5], [0, 0, 0], 0.7], ["caja", "zinc", [0.8, 11, 4.4], [-2.8, 0, 0], 0.3], ["caja", "acero", [0.6, 3, 2], [-3.2, 0, 0], 0.2]], S, ("Gancho de acero con motor y seguro para niños.", "Mantiene la puerta cerrada.", "Va en el borde trasero de la puerta."), ["puertaTras*"], genero="a", pos=(-117.4, 98, 73.4), sujeta="3 tornillos", **E)
par("varillaPuertaTras", "Varillas de la cerradura trasera", [["tubo", "acero", [[-113, 99, 74], [-94, 99, 74], [-76, 101, 74], [-68, 101, 73.6]], 0.25], ["tubo", "acero", [[-113, 104, 74.6], [-111, 107, 75.6]], 0.25]], S, ("Dos varillas de acero.", "Unen las manijas con la cerradura.", "Van dentro de la puerta trasera."), ["chapaPuertaTras*"], **D)
par("tetonPuertaTras", "Tetón de la cerradura trasera", [["caja", "zinc", [0.6, 7, 4], [0, 0, 0], 0.2], ["tubo", "acero", [[0, 2, 1], [3, 2, 1], [3, -2, 1], [0, -2, 1]], 0.5]], S, ("Aro de acero.", "Es donde engancha la cerradura.", "Va en el borde del panel trasero."), ["costado*"], pos=(-123.6, 98, 73), igual=True, sujeta="2 tornillos", **K)
par("correaPuertaTras", "Correa límite de la puerta trasera", [["tubo", "negroMate", [[0, 0, 0], [-6, -1, -3], [-14, 0, 0]], 0.9], ["caja", "zinc", [2, 4, 1], [0.6, 0, 0], 0.3]], S, ("Correa de nylon.", "Evita que la puerta se abra de más.", "Va del poste central a la puerta trasera."), ["puertaTras*"], genero="a", pos=(-51.4, 86, 70), sujeta="1 perno y 1 gancho", **K)

# ---------- Techo ----------
S = "Techo rígido"
T = {"mira": ARRIBA, **K}
pieza("techoRigido", "Techo rígido trasero", "jlTechoRigido", S, ("Casco de fibra negra, en una sola pieza.", "Cubre la segunda fila y la zona de carga. Se quita con ocho pernos.", "Va sobre los costados traseros."), ["costadoDer", "costadoIzq", "umbralTras", "barraLateralDer", "barraLateralIzq"], sujeta="8 tornillos y 2 seguros", **T)
par("panelLibre", "Panel desmontable del techo", "jlPanelLibre", S, ("Panel de fibra negra con aislante.", "Se quita a mano para abrir el techo sobre los asientos delanteros.", "Va entre el parabrisas y el techo trasero."), ["techoRigido", "marcoParabrisas"], sujeta="perillas y seguros", mira=ARRIBA, **K)
forma("selloPaneles", "Sello central de los paneles", [["tubo", "hule", [[22, 174.6, 0], [0, 178.6, 0], [-37, 181.2, 0]], 0.8], ["tubo", "hule", [[-38.4, 172, -61], [-38.4, 179.4, -50], [-38.4, 181.2, 0], [-38.4, 179.4, 50], [-38.4, 172, 61]], 0.8]], S, (*CIERRA, "Va entre los dos paneles y el techo trasero."), ["techoRigido"], **T)
forma("selloFrontal", "Sello frontal del techo", [["tubo", "hule", [[20.6, 173, -58], [22, 174.8, -30], [22.4, 175.2, 0], [22, 174.8, 30], [20.6, 173, 58]], 0.8]], S, (*CIERRA, "Va sobre el marco del parabrisas."), ["marcoParabrisas"], mira=FRENTE, **K)
heredar("perillaTecho1", "seguroTechoIzq", cambios={"seguroTecho*": {"pos": lambda p: [14, 172, p["pos"][2]]}})
varias("tornilloTecho", "Tornillo del techo rígido", [["y", "zinc", 0.6, 5, [0, 2, 0]], ["y", "zinc", 1.4, 0.8, [0, -0.6, 0]], ["y", "acero", 1.8, 0.2, [0, -0.1, 0]]], S, ("Tornillo Torx largo.", "Une el techo rígido con la tina.", "Va por dentro, bajo el borde del costado."), [(x, 114.6, s * 71.6) for x in (-130, -159, -188, -217) for s in (1, -1)], ["techoRigido"], mira=ADENTRO, **K)
par("ventanaTecho", "Ventana lateral", "jlVentana", S, ("Vidrio oscuro fijo con empaque.", "Da luz a la zona de carga.", "Va pegada al techo rígido."), ["techoRigido"], genero="a", sujeta="adhesivo", **K)
heredar("bisagraLuneta1", "selloLuneta")

# ---------- Porton ----------
S = "Portón"
P = {"puerta": "porton", "mira": ATRAS, **K}
heredar("bisagraPortonFija1", "burletePorton", cambios={"porton": {"definicion": "Puerta trasera de aluminio y magnesio."}})
pieza("soporteRepuesto", "Soporte de la llanta de repuesto", "jlSoporteRepuesto", S, ("Base de aluminio con tres espárragos y un brazo para la luz de freno.", "Carga la llanta de repuesto de 33 pulgadas.", "Va al centro del portón."), ["porton"], sujeta="4 pernos", puerta="porton", mira=ATRAS, **KC)
varias("topeRepuesto", "Tope de la llanta de repuesto", [["x", "hule", 2.4, 6], ["x", "hule", 3, 1, [3, 0, 0]]], S, ("Taco de hule.", "Evita que la llanta vibre contra el portón.", "Va en el portón, detrás de la llanta."), [(-243, 84, 30), (-243, 84, -30)], ["soporteRepuesto"], **P)

# ---------- Defensas y estribos ----------
S = "Defensas y estribos"
F = {"mira": FRENTE, **K}
B = {"mira": ATRAS, **K}
pieza("refuerzoDef", "Refuerzo de la defensa delantera", "jlDefensa", S, ("Viga de acero.", "Absorbe un choque de frente y recibe los ganchos.", "Va atornillada a la punta de los largueros."), ["chasis"], args=(2,), sujeta="8 pernos", **F)
pieza("defensaDel", "Defensa delantera", "jlDefensa", S, ("Cubierta de plástico negro texturizado con punta alta.", "Protege el frente y aloja las luces antiniebla. Sus esquinas suben para librar las rocas.", "Va sobre el refuerzo."), ["refuerzoDef"], args=(0,), sujeta="8 tornillos y grapas", **F)
pieza("biselDef", "Biseles de la defensa", "jlDefensa", S, ("Tres marcos de color gris neutro.", "Adorno propio de la Rubicon.", "Va al frente de la defensa."), ["defensaDel"], args=(1,), sujeta="grapas", **F)
pieza("rejillaDef", "Rejilla central de la defensa", "jlDefensa", S, ("Rejilla negra con cuatro barras.", "Deja pasar aire al radiador.", "Va al centro de la defensa."), ["defensaDel"], args=(4,), sujeta="grapas", **F)
pieza("placaDeslizante", "Placa deslizante delantera", "jlDefensa", S, ("Placa de acero.", "Protege la barra estabilizadora y la dirección de los golpes contra las rocas.", "Va debajo de la defensa."), ["refuerzoDef"], args=(3,), sujeta="pernos", **F)
varias("gancho", "Gancho de arrastre", "jlGancho", S, ("Gancho de acero forjado, pintado de rojo.", "Sirve para jalar el vehículo si se atasca.", "Va unido al bastidor: dos adelante y uno atrás."), [(190, 68, 34), (190, 68, -34), (-254, 66.6, 36)], lambda i: ["defensaDel" if i < 2 else "defensaTras"], giros=[(0, 0, 0), (0, 0, 0), (0, 180, 0)], sujeta="2 pernos", mira=(1, 0.8, 0.5), **K)
pieza("refuerzoDefTras", "Refuerzo de la defensa trasera", "jlDefensaTras", S, ("Viga de acero.", "Absorbe un choque por detrás.", "Va en la punta de los largueros."), ["chasis"], args=(1,), sujeta="8 pernos", **B)
pieza("defensaTras", "Defensa trasera", "jlDefensaTras", S, ("Cubierta de plástico negro texturizado con escalón.", "Protege la parte de atrás.", "Va sobre el refuerzo."), ["refuerzoDefTras"], args=(0,), sujeta="tornillos y grapas", **B)
pieza("biselDefTras", "Biseles y reflectores de la defensa trasera", "jlDefensaTras", S, ("Dos marcos grises con reflector rojo.", "Hacen visible el vehículo de noche aunque esté apagado.", "Van en las puntas de la defensa."), ["defensaTras"], args=(2,), sujeta="grapas", **B)
par("estribo", "Riel de roca", "jlEstribo", S, ("Riel de acero grueso.", "Protege el costado cuando el vehículo se apoya en una roca. Es de serie en la Rubicon.", "Va debajo de las puertas."), ["chasis", "zocalo*"], sujeta="pernos", **K)
pieza("placa", "Placa", "jpPlaca", S, ("Placa de muestra.", "Identifica al vehículo.", "Va a la izquierda de la defensa trasera."), ["defensaTras"], pos=(-258.2, 56, -42), sujeta="2 tornillos", **B)
pieza("tapaGasolinaExt", "Puerta de la gasolina", "jlTapaGasolina", S, ("Puerta de plástico negro con bisagra.", "Cubre la boca de llenado, que no lleva tapón de rosca.", "Va en el costado izquierdo."), ["costadoIzq"], pos=(-218, 105, -76.4), giro=(0, 180, 0), sujeta="tornillos", mira=IZQUIERDA, **KC)
