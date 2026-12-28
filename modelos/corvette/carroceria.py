"""Bastidor hidroformado, piso, paneles compuestos, vidrios, puertas, cofre, techo y luneta."""
from ._corvette import ARRIBA, ATRAS, DEBAJO, FRENTE, forma, par, pieza, varias

C = {"grupos": "carroceria"}
CI = {"grupos": ("carroceria", "interior")}
SMC = "Panel de material compuesto con fibra de vidrio"
SOLD = " En el vehículo real va soldado."

# ---------- Bastidor ----------
S = "Bastidor"
pieza("piso", "Piso con núcleo de balsa", "cvPiso", S, ("Dos láminas de material compuesto con madera de balsa en medio.", "Es la base de la cabina: pesa poco, es rígido y no transmite ruido.", "Va entre los dos largueros. Tu armado empieza con esta pieza."), mira=ARRIBA, grupos=("carroceria", "interior", "chasis"))
par("riel", "Larguero hidroformado", "cvRiel", S, ("Tubo de acero de una sola pieza, moldeado con agua a presión.", "Es el elemento que más rigidez da al vehículo.", "Va de defensa a defensa, junto al piso."), ["piso"], grupos=("carroceria", "chasis"))
pieza("tunel", "Túnel central", "cvTunel", S, ("Canal de acero en el centro.", "Trabaja como columna vertebral y aloja el tubo de torsión y el escape.", "Va entre los dos asientos." + SOLD), ["piso"], mira=ARRIBA, grupos=("carroceria", "interior", "chasis"))
pieza("cortafuego", "Pared cortafuego", "cvCortafuego", S, ("Pared compuesta con aislante.", "Separa el motor de la cabina.", "Va al frente del piso."), ["piso", "tunel"], mira=FRENTE, **CI)
pieza("torpedo", "Viga del tablero", "cvTorpedo", S, ("Viga de aluminio detrás del tablero.", "Une los dos costados y sostiene la columna de dirección.", "Va de lado a lado, bajo el parabrisas."), ["cortafuego"], sujeta="pernos", **CI)
pieza("marcoParabrisas", "Marco del parabrisas", "cvMarcoParabrisas", S, ("Marco de acero reforzado.", "Sostiene el parabrisas y el frente del panel del techo.", "Sube desde la pared cortafuego." + SOLD), ["cortafuego", "torpedo"], mira=FRENTE, **CI)
pieza("arcoInt", "Arco trasero interior", "cvArcoTraseroInt", S, ("Arco de tubo de acero.", "Protege la cabina y sostiene la parte trasera del techo.", "Va detrás de los asientos." + SOLD), ["rielDer", "rielIzq", "piso"], mira=ARRIBA, **CI)
pieza("pisoCarga", "Piso del área de carga", "cvPisoCarga", S, ("Bandeja de material compuesto con tres pozos.", "Lleva el equipaje. Debajo van el diferencial y los tanques.", "Va detrás de los asientos, sobre los largueros."), ["rielDer", "rielIzq", "arcoInt"], mira=ARRIBA, **CI)
varias("soporteRiel", "Punto de apoyo para gato", [["caja", "hule", [9, 2, 6], [0, 0, 0], 0.6], ["y", "zinc", 1, 2, [0, 1, 0]]], S, ("Taco de hule.", "Marca el punto donde se levanta el vehículo.", "Va bajo el larguero."), [(62, 11.4, 58), (-60, 11.4, 58), (62, 11.4, -58), (-60, 11.4, -58)], lambda i: ["rielDer" if i < 2 else "rielIzq"], mira=DEBAJO, **C)
pieza("tapaTunel", "Tapa inferior del túnel", "cvTapaTunel", S, ("Lámina de aluminio con muchos pernos.", "Cierra el túnel por debajo y aumenta la rigidez a la torsión.", "Va debajo del tubo de torsión."), ["tunel"], sujeta="36 pernos", mira=DEBAJO, grupos=("carroceria", "chasis"))
par("pasoRuedaDel", "Paso de rueda delantero", "cvPasoRuedaDel", S, ("Forro plástico en forma de arco.", "Evita que la llanta lance agua y piedras al motor.", "Va sobre la rueda delantera."), ["riel*"], sujeta="tornillos y grapas", **C)
par("pasoRuedaTras", "Paso de rueda trasero", "cvPasoRuedaTras", S, ("Panel en forma de arco.", "Separa la rueda trasera del área de carga.", "Va sobre la rueda trasera."), ["riel*", "pisoCarga"], sujeta="tornillos", **C)

# ---------- Frente ----------
S = "Frente"
pieza("vigaDel", "Viga de la defensa delantera", "cvVigaDef", S, ("Barra de aluminio curva.", "Recibe el golpe en un choque de frente.", "Va en la punta de los largueros."), ["rielDer", "rielIzq"], args=(False,), sujeta="pernos", mira=FRENTE, **C)
pieza("absorbedorDel", "Absorbedor delantero", "cvAbsorbedor", S, ("Bloque de espuma rígida.", "Se aplasta con los golpes leves.", "Va delante de la viga."), ["vigaDel"], args=(False,), mira=FRENTE, **C)
pieza("soporteRadiador", "Soporte del radiador", "cvSoporteRadiador", S, ("Marco compuesto.", "Sostiene el radiador, el condensador y las bocinas.", "Va entre las puntas de los largueros."), ["rielDer", "rielIzq"], sujeta="pernos", mira=FRENTE, **C)
par("guardabarros", "Guardabarros delantero", "cvGuardabarros", S, (SMC + ".", "Cubre la rueda delantera. No se oxida y resiste golpes leves.", "Va entre la nariz y la puerta."), ["pasoRuedaDel*", "cortafuego"], sujeta="pernos", **C)
par("ventila", "Salida de aire lateral", "cvVentila", S, ("Pieza plástica negra hundida.", "Deja salir el aire caliente del motor. Es un rasgo del Corvette.", "Va detrás de la rueda delantera."), ["guardabarros*"], genero="a", sujeta="tornillos", **C)
par("panelSalida", "Panel de la salida lateral", "cvPanelSalida", S, (SMC + ".", "Forma el canal curvo que sigue por la puerta.", "Va entre la salida de aire y la puerta."), ["guardabarros*", "ventila*"], sujeta="pernos", **C)
pieza("defensaDel", "Cubierta de la nariz", "cvDefensaDel", S, ("Cubierta flexible del color de la carrocería.", "Da forma al frente. No lleva parrilla: el aire entra por debajo.", "Va de un guardabarros al otro."), ["vigaDel", "absorbedorDel", "guardabarrosDer", "guardabarrosIzq"], tapa=["vigaDel", "absorbedorDel"], sujeta="pernos y grapas", mira=FRENTE, **C)
par("rejillaToma", "Rejilla de la toma de aire", "cvRejillaToma", S, ("Rejilla plástica negra.", "Lleva aire a los frenos y al motor.", "Va en la abertura baja de la nariz."), ["defensaDel"], genero="a", sujeta="grapas", mira=FRENTE, **C)
pieza("portaPlacaDel", "Panel del frente de la nariz", "cvPortaPlacaDel", S, ("Panel del color de la carrocería.", "Cubre el espacio de la placa delantera.", "Va al centro de la nariz."), ["defensaDel"], sujeta="tornillos", mira=FRENTE, **C)
pieza("emblemaDel", "Emblema delantero", "cvEmblema", S, ("Dos banderas cruzadas: la de cuadros y la de Chevrolet.", "Identifica al Corvette.", "Va al frente, sobre la nariz."), ["defensaDel"], args=(False,), mira=FRENTE, **C)
pieza("deflector", "Deflector de aire delantero", "cvDeflector", S, ("Faldón de hule.", "Empuja el aire hacia el radiador y reduce la elevación.", "Va bajo la nariz, muy cerca del piso."), ["soporteRadiador"], sujeta="tornillos", mira=FRENTE, **C)

# ---------- Faros escamoteables ----------
S = "Faros escamoteables"
G = {"puerta": "faro*", "mira": FRENTE}
par("marcoFaro", "Marco del faro", "cvMarcoFaro", S, ("Marco de tubo con un eje.", "Gira para subir o esconder el faro.", "Va dentro de la nariz."), ["defensaDel"], sujeta="pernos", **G, **C)
par("tapaFaro", "Tapa del faro", "cvTapaFaro", S, (SMC + ".", "Esconde el faro cuando está apagado.", "Queda al ras de la nariz."), ["marcoFaro*"], genero="a", sujeta="tornillos", **G, **C)

# ---------- Cofre ----------
S = "Cofre"
par("bisagraCofre", "Bisagra del cofre", "cvBisagraCofre", S, ("Bisagra de acero.", "Permite levantar el cofre.", "Va junto a la pared cortafuego."), ["cortafuego"], genero="a", sujeta="2 pernos", **C)
pieza("cofre", "Cofre", "cvCofre", S, (SMC + ", con dos lomos suaves.", "Cubre el motor.", "Va entre los dos guardabarros."), ["bisagraCofreDer", "bisagraCofreIzq", "guardabarrosDer", "guardabarrosIzq"], puerta="cofre", sujeta="4 pernos", mira=ARRIBA, **C)
pieza("aislanteCofre", "Aislante del cofre", "cvAislanteCofre", S, ("Manta de fibra.", "Reduce el ruido y protege la pintura del calor.", "Va por debajo del cofre."), ["cofre"], puerta="cofre", sujeta="grapas", mira=(0.5, -0.5, 0.6), **C)
par("amortiguadorCofre", "Amortiguador del cofre", "cvAmortiguador", S, ("Cilindro con gas a presión.", "Sostiene el cofre abierto.", "Va a cada lado del motor."), ["bisagraCofre*"], args=(22,), pos=(88, 58, 52), giro=(0, 0, -64), sujeta="2 rótulas", **C)
par("cerraduraCofre", "Cerradura del cofre", [["caja", "galvanizado", [5, 5, 3], [0, 0, 0], 0.4], ["y", "zinc", 0.6, 4, [0, 3, 0]], ["resorte", "acero", 0.9, 1, 4.4, 5, 0.14]], S, ("Cerradura con resorte.", "Mantiene cerrado el cofre.", "Va cerca de la pared cortafuego."), ["riel*"], genero="a", pos=(108, 62, 50), sujeta="2 pernos", **C)
varias("topeCofre", "Tope del cofre", [["y", "hule", 1.2, 1.8], ["y", "zinc", 0.5, 2.4, [0, -1.4, 0]]], S, ("Tope de hule que se ajusta girándolo.", "Evita que el cofre vibre.", "Va al frente del compartimiento del motor."), [(182, 61, 28), (182, 61, -28)], ["soporteRadiador"], mira=ARRIBA, **C)

# ---------- Costados y puertas ----------
S = "Puertas"
par("bisagraSup", "Bisagra superior de la puerta", "cvBisagraPuerta", S, ("Bisagra de acero.", "Permite que la puerta gire.", "Va arriba, en el pilar."), ["torpedo", "riel*"], args=(62,), genero="a", sujeta="4 pernos", **C)
par("bisagraInf", "Bisagra inferior de la puerta", "cvBisagraPuerta", S, ("Bisagra de acero.", "Permite que la puerta gire.", "Va abajo, en el pilar."), ["torpedo", "riel*"], args=(34,), genero="a", sujeta="4 pernos", **C)
P = {"puerta": "puerta*"}
par("puerta", "Estructura de la puerta", "cvEstructuraPuerta", S, ("Marco de acero con una barra de impacto.", "Sostiene el vidrio y protege en un choque de lado.", "Cuelga de las dos bisagras."), ["bisagraSup*", "bisagraInf*"], genero="a", sujeta="pernos a las bisagras", **P, **CI)
par("elevador", "Elevador del vidrio", [["caja", "galvanizado", [3, 42, 1], [18, 0, 0], 0.3], ["caja", "galvanizado", [3, 42, 1], [-18, 0, 0], 0.3], ["tubo", "acero", [[18, 19, 0.6], [-18, -19, 0.6]], 0.2], ["tubo", "acero", [[-18, 19, 0.6], [18, -19, 0.6]], 0.2], ["caja", "zinc", [40, 3, 0.8], [0, 4, 1], 0.3]], S, ("Dos rieles con cable.", "Sube y baja el vidrio.", "Va dentro de la puerta."), ["puerta*"], pos=(-6, 50, 78), sujeta="4 tuercas", **P, **C)
par("motorVidrio", "Motor del vidrio", [["y", "negro", 2.2, 8, [0, 3, 0]], ["z", "fundicionClara", 3.6, 2.6, [0, -3, 0]], ["caja", "negro", [3, 3, 2.4], [3.4, 0, 0], 0.4]], S, ("Motor eléctrico con engrane sin fin.", "Mueve el elevador.", "Va atornillado al elevador."), ["elevador*"], pos=(-2, 40, 76.4), sujeta="3 tornillos", puerta="puerta*", grupos=("carroceria", "electrico"))
par("cerradura", "Cerradura de la puerta", [["caja", "galvanizado", [3, 9, 7], [0, 0, 0], 0.5], ["caja", "plastico", [5, 7, 3.4], [3.6, 0, -1], 0.5], ["y", "zinc", 0.3, 12, [2, 8, 0]]], S, ("Gancho de acero con motor de seguro.", "Mantiene cerrada la puerta.", "Va en el borde trasero de la puerta."), ["puerta*"], genero="a", pos=(-50, 56, 80), sujeta="3 tornillos", puerta="puerta*", grupos=("carroceria", "electrico"))
par("gancho", "Gancho de cierre de la puerta", [["caja", "zinc", [1, 6, 4], [0, 0, 0], 0.4], ["tubo", "aceroPulido", [[0.6, 1.8, 0], [3, 1.8, 0], [3, -1.8, 0], [0.6, -1.8, 0]], 0.5]], S, ("Barra de acero en forma de U.", "La cerradura la abraza al cerrar.", "Va en el pilar trasero."), ["arcoInt"], pos=(-62, 56, 78), sujeta="2 tornillos", **C)
par("limitador", "Limitador de apertura", [["caja", "zinc", [14, 2, 0.6], [0, 0, 0], 0.3], ["caja", "plastico", [4, 4, 3], [-5, 0, 0], 0.5]], S, ("Tira de acero con dos muescas.", "Detiene la puerta para que no golpee el guardabarros.", "Va entre las dos bisagras."), ["bisagraSup*"], pos=(52, 48, 74), sujeta="1 perno", **P, **C)
par("vidrioPuerta", "Vidrio de la puerta", "cvVidrioPuerta", S, ("Vidrio templado sin marco.", "Cierra la ventana. Baja un poco al abrir la puerta.", "Corre por el elevador."), ["elevador*"], sujeta="tuercas al elevador", **P, **C)
par("panelPuerta", "Panel exterior de la puerta", "cvPanelPuerta", S, (SMC + ".", "Continúa el canal hundido que nace tras la rueda.", "Va sobre la estructura de la puerta."), ["puerta*"], sujeta="remaches y adhesivo", tapa=["elevador*", "motorVidrio*"], **P, **C)
par("varillaVidrio", "Sello exterior del vidrio", "cvVarillaVidrio", S, ("Tira de hule.", "Limpia el vidrio y detiene el agua.", "Va al pie de la ventana."), ["panelPuerta*"], sujeta="grapas", **P, **C)
par("manija", "Manija exterior", "cvManija", S, ("Manija hundida del color de la carrocería.", "Abre la puerta.", "Va en la parte trasera de la puerta."), ["panelPuerta*"], genero="a", sujeta="2 tuercas", **P, **C)
par("chapa", "Cilindro de la llave", "cvCerraduraExt", S, ("Cilindro para la llave.", "Abre la puerta si falla el control remoto.", "Va bajo la manija."), ["panelPuerta*"], sujeta="1 seguro", **P, **C)
par("espejo", "Espejo exterior", "cvEspejo", S, ("Carcasa del color de la carrocería con un motor.", "Deja ver hacia atrás.", "Va en la esquina delantera de la puerta."), ["panelPuerta*"], sujeta="3 tuercas", puerta="puerta*", grupos=("carroceria", "electrico"))
par("lunaEspejo", "Vidrio del espejo", "cvLunaEspejo", S, ("Espejo con calefacción.", "Refleja lo que hay detrás.", "Va a presión en la carcasa."), ["espejo*"], mira=ATRAS, **P, **C)
par("empaquePuerta", "Empaque de la puerta", "cvEmpaquePuerta", S, ("Hule hueco.", "Sella contra el agua y el ruido.", "Va alrededor del hueco de la puerta."), ["arcoInt", "marcoParabrisas"], **C)
par("estribo", "Moldura del estribo", "cvEstribo", S, ("Pieza larga del color de la carrocería.", "Cubre el larguero.", "Va bajo la puerta."), ["riel*"], sujeta="tornillos y grapas", **C)

# ---------- Parte trasera ----------
S = "Parte trasera"
pieza("arco", "Arco exterior del techo", "cvArco", S, (SMC + ".", "Une los dos costados por detrás del panel del techo.", "Va sobre el arco interior."), ["arcoInt"], sujeta="adhesivo", mira=ARRIBA, **C)
pieza("vigaTras", "Viga de la defensa trasera", "cvVigaDef", S, ("Barra de aluminio curva.", "Recibe el golpe en un choque por detrás.", "Va en la punta de los largueros."), ["rielDer", "rielIzq"], args=(True,), sujeta="pernos", mira=ATRAS, **C)
pieza("absorbedorTras", "Absorbedor trasero", "cvAbsorbedor", S, ("Bloque de espuma rígida.", "Se aplasta con los golpes leves.", "Va detrás de la viga."), ["vigaTras"], args=(True,), mira=ATRAS, **C)
par("aleta", "Panel lateral trasero", "cvAleta", S, (SMC + ".", "Forma la cadera ancha del Corvette y cubre la rueda.", "Va de la puerta a la cola."), ["pasoRuedaTras*", "arco"], sujeta="pernos y adhesivo", **C)
pieza("defensaTras", "Cubierta trasera", "cvDefensaTras", S, ("Cubierta flexible con los huecos de los cuatro faroles redondos.", "Da forma a la cola y tapa la viga.", "Va de un lado al otro, detrás de las ruedas."), ["vigaTras", "absorbedorTras", "aletaDer", "aletaIzq"], tapa=["vigaTras", "absorbedorTras"], sujeta="pernos y grapas", mira=ATRAS, **C)
pieza("nicho", "Hueco de la placa", "cvNicho", S, ("Marco hundido.", "Aloja la placa y sus luces.", "Va al centro de la cola."), ["defensaTras"], sujeta="tornillos", mira=ATRAS, **C)
pieza("placa", "Placa trasera", "cvPlaca", S, ("Lámina de aluminio. Aquí lleva un texto inventado.", "Identifica al vehículo.", "Va en su hueco."), ["nicho"], sujeta="4 tornillos", mira=ATRAS, **C)
pieza("letrasTras", "Letras CORVETTE", "cvLetrasTras", S, ("Letras hundidas en la cubierta.", "Llevan el nombre del modelo.", "Van bajo la placa."), ["defensaTras"], mira=ATRAS, **C)
pieza("emblemaTras", "Emblema trasero", "cvEmblema", S, ("Dos banderas cruzadas.", "Identifica al Corvette.", "Va sobre la placa."), ["defensaTras"], args=(True,), mira=ATRAS, **C)
par("ranuras", "Ranuras de la cola", "cvRanuras", S, ("Ranuras de salida de aire.", "Dejan escapar el aire que se junta en la cola.", "Van bajo los faroles."), ["defensaTras"], genero="a", mira=ATRAS, **C)
pieza("difusor", "Panel inferior trasero", "cvDifusor", S, ("Panel plástico negro.", "Ordena el aire que sale por debajo.", "Va bajo la cola."), ["defensaTras"], sujeta="tornillos", mira=ATRAS, **C)
pieza("tapaGasolina", "Tapa de la boca de gasolina", "cvTapaGasolina", S, ("Tapa del color de la carrocería.", "Cubre el tapón del tanque.", "Va en el panel lateral izquierdo."), ["aletaIzq"], args=(-1,), sujeta="1 bisagra", mira=(-0.3, 0.8, -0.8), **C)

# ---------- Vidrios ----------
S = "Vidrios"
pieza("parabrisas", "Parabrisas", "cvParabrisas", S, ("Vidrio laminado curvo.", "Protege del viento y no se rompe en pedazos.", "Va pegado a su marco."), ["marcoParabrisas"], sujeta="adhesivo de uretano", mira=FRENTE, **C)
pieza("molduraParabrisas", "Moldura del parabrisas", "cvMolduraParabrisas", S, ("Tira de hule.", "Cubre la unión del vidrio.", "Va alrededor del parabrisas."), ["parabrisas"], mira=FRENTE, **C)
par("molduraPilar", "Moldura del pilar", "cvMolduraPilar", S, ("Moldura del color de la carrocería.", "Cubre el pilar y guía el agua.", "Va a los lados del parabrisas."), ["marcoParabrisas"], genero="a", sujeta="grapas", **C)
pieza("toldilla", "Rejilla del parabrisas", "cvToldilla", S, ("Rejilla plástica negra.", "Deja entrar aire a la cabina y cubre los limpiadores.", "Va entre el cofre y el parabrisas."), ["parabrisas"], sujeta="tornillos", mira=ARRIBA, **C)

# ---------- Techo ----------
S = "Techo desmontable"
pieza("panelTecho", "Panel del techo", "cvPanelTecho", S, (SMC + ", con marco ligero.", "Cubre la cabina. Se quita con la mano y se guarda atrás.", "Va entre el parabrisas y el arco trasero."), ["marcoParabrisas", "arco"], sujeta="2 seguros adelante y 1 atrás", mira=ARRIBA, **C)
par("selloTecho", "Sello del techo", "cvSelloTecho", S, ("Hule largo.", "Evita que entre agua y sella el vidrio de la puerta.", "Va en el borde del panel."), ["panelTecho"], **C)
par("seguroTecho", "Seguro del techo", "cvSeguroTecho", S, ("Palanca con gancho.", "Traba el panel contra el marco del parabrisas.", "Va adelante, por dentro."), ["panelTecho"], mira=(-0.6, -0.4, 0.4), **CI)
pieza("forroPanel", "Tapizado del panel del techo", "cvForroPanel", S, ("Forro rígido con tela.", "Cubre el panel por dentro.", "Va bajo el panel del techo."), ["panelTecho"], sujeta="grapas", mira=(0.4, -0.7, 0.6), **CI)

# ---------- Luneta ----------
S = "Puerta trasera de vidrio"
L = {"puerta": "luneta", "mira": ATRAS}
par("bisagraLuneta", "Bisagra de la luneta", "cvBisagraLuneta", S, ("Bisagra de acero.", "Permite levantar la luneta.", "Va en el arco del techo."), ["arco"], genero="a", sujeta="2 pernos", mira=ARRIBA, **C)
pieza("luneta", "Luneta trasera", "cvLuneta", S, ("Vidrio grande que rodea los lados, con líneas de calefacción.", "Es la puerta del área de carga y deja ver hacia atrás.", "Va del arco del techo a la cola."), ["bisagraLunetaDer", "bisagraLunetaIzq"], sujeta="4 tornillos", **L, **C)
pieza("molduraLuneta", "Moldura de la luneta", "cvMolduraLuneta", S, ("Marco negro.", "Protege el borde del vidrio.", "Va alrededor de la luneta."), ["luneta"], **L, **C)
pieza("tapaTras", "Remate de la luneta", "cvTapaTras", S, (SMC + ".", "Une la luneta con la cola y lleva la cerradura.", "Va en el borde trasero del vidrio."), ["luneta"], sujeta="pernos", **L, **C)
par("amortiguadorLuneta", "Amortiguador de la luneta", "cvAmortiguador", S, ("Cilindro con gas a presión.", "Sostiene la luneta abierta.", "Va a cada lado del área de carga."), ["pisoCarga", "luneta"], args=(34,), pos=(-150, 78, 52), giro=(0, 0, -76), sujeta="2 rótulas", **C)
forma("cerraduraLuneta", "Cerradura de la luneta", [["caja", "galvanizado", [5, 6, 8], [0, 0, 0], 0.5], ["caja", "plastico", [4, 4, 6], [3, 0, 0], 0.6]], S, ("Cerradura eléctrica.", "Mantiene cerrada la luneta. Se abre con un botón.", "Va al centro del borde trasero."), ["pisoCarga"], pos=(-190, 76, 0), sujeta="2 pernos", mira=ATRAS, grupos=("carroceria", "electrico"))
