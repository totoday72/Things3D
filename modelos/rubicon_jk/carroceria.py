"""Puertas traseras, techo largo y los accesorios de las fotos: parrilla, snorkel, defensas y estribos."""
from ._base import L, cable, cambiar, forma, par, pieza, varias
from .._vehiculo import ARRIBA, ATRAS, DERECHA, FRENTE, IZQUIERDA, LADOS

K = {"grupos": "carroceria"}
KE = {"grupos": ("carroceria", "electrico")}
RUGOSO = "recubrimiento negro rugoso"
HULE = ("Tira de hule.", "No deja entrar agua, polvo ni ruido.")

# ---------- Tina ----------
S = "Tina"
par("zocalo", "Estribo de la tina", "rkZocalo", S, ("Viga hueca de acero.", "Une el frente con la parte trasera de la tina.", "Va debajo de las dos puertas."), ["piso", "costadoCabina*"], sujeta="soldadura", **K)
par("pilar", "Pilar central", "rkPilar", S, ("Poste hueco de acero.", "Sostiene las bisagras de la puerta trasera y recibe la cerradura de la delantera.", "Va entre las dos puertas."), ["piso", "zocalo*"], sujeta="soldadura", grupos=("carroceria", "interior"))
for suf, s in LADOS:
    pieza(f"costado{suf}", f"Panel trasero {'derecho' if s > 0 else 'izquierdo'}", "rkCostado", S, ("Panel de acero con el hueco de la rueda" + ("." if s > 0 else " y la boca de la gasolina."), "Forma el costado trasero de la carrocería.", "Va detrás de la puerta trasera."), [f"costadoInt{suf}", f"zocalo{suf}"], args=(s < 0, s), sujeta="soldadura", mira=DERECHA if s > 0 else IZQUIERDA, **K)
par("aletaDel", "Aleta delantera", "rkAletaDel", "Parrilla y cofre", (f"Pieza ancha de plástico con {RUGOSO}.", "Cubre la llanta para que no salpique.", "Va sobre la rueda delantera."), ["guardapolvoDel*"], genero="a", sujeta="tornillos y grapas", **K)
forma("tapaGasolinaExt", "Boca de la gasolina", [["torno", "textura", [[8.6, 0.8], [7.6, 1.4], [6.8, 0.6], [6.2, -3], [3, -3.4], [0, -3.4]]], ["aro", "oro", 6.6, 0.45, [0, 0, 1]], ["pernos", "negroBrillante", 8, 7.8, 0.9, "+z", 0.3]], S, ("Copa negra con aro dorado.", "Rodea el tapón de la gasolina.", "Va en el costado izquierdo."), ["costadoIzq"], pos=(-160 - L, 106, -78.4), giro=(0, 180, 0), sujeta="tornillos", mira=IZQUIERDA, **K)
par("tetonPuerta", "Tetón de la cerradura delantera", [["caja", "zinc", [0.6, 7, 4], [0, 0, 0], 0.2], ["tubo", "acero", [[0, 2, 1], [3, 2, 1], [3, -2, 1], [0, -2, 1]], 0.5]], S, ("Aro de acero.", "Es donde engancha la cerradura.", "Va en el pilar central."), ["pilar*"], pos=(-38.6, 98, 71), igual=True, sujeta="2 tornillos", **K)

# ---------- Frente ----------
S = "Parrilla y cofre"
pieza("parrilla", "Parrilla de aspecto agresivo", "rkParrilla", S, (f"Pieza de plástico con {RUGOSO}, con una ceja sobre los faros. Reemplaza a la original de siete ranuras.", "Deja pasar el aire al radiador y sostiene los faros.", "Va al frente, sobre el soporte del radiador."), ["soporteRadiador"], sujeta="grapas y tornillos", mira=FRENTE, **K)
pieza("insertoParrilla", "Malla de la parrilla", "rkMalla", S, ("Malla negra.", "Detiene hojas e insectos antes del radiador.", "Va detrás de las láminas."), ["parrilla"], sujeta="grapas", mira=FRENTE, **K)
pieza("lamasParrilla", "Láminas de la parrilla", "rkLamas", S, ("Doce láminas verticales con quiebre.", "Dan la forma a la boca de la parrilla.", "Van delante de la malla."), ["insertoParrilla"], sujeta="tornillos", mira=FRENTE, **K)
varias("luzParrilla", "Luz ámbar de la parrilla", "rkLuzAmbar", S, ("Lámpara LED pequeña.", "Marca la presencia del vehículo de noche.", "Va debajo de la ceja de la parrilla."), [(178.2 - 0.0013 * z * z, 94.6, z) for z in (-24, -8, 8, 24)], ["parrilla"], sujeta="grapas", mira=FRENTE, **KE)
par("placaCubierta", "Placa diamantada", "rkPlacaCubierta", S, ("Lámina negra con relieve de diamantes.", "Protege la pintura de la esquina donde uno se apoya.", "Va entre el cofre y el parabrisas."), ["cubretablero", "costadoCabina*"], genero="a", sujeta="adhesivo y tornillos", mira=ARRIBA, **K)
par("soporteLuz", "Soporte de luz auxiliar", "rkSoporteLuz", "Parabrisas", ("Soporte de acero negro, sin faro montado.", "Permite agregar una luz junto al parabrisas.", "Va arriba, en cada esquina del marco."), ["marcoParabrisas"], sujeta="tornillos Torx", mira=FRENTE, **K)
cambiar("insignia4x4Izq", pos=[62, 97, -76.9])
cambiar("insignia4x4Der", pos=[62, 90, 77.2])

# ---------- Snorkel ----------
S = "Snorkel"
N = {"mira": (0.7, 0.4, 1), **K}
pieza("snorkelBase", "Cuerpo del snorkel", "rkSnorkel", S, (f"Ducto de plástico con {RUGOSO}.", "Lleva el aire desde arriba hasta la caja del filtro.", "Va del lado derecho, sobre el guardabarros y junto al cofre."), ["guardabarrosDer", "placaCubiertaDer"], args=(0,), sujeta="pernos con tuerca por dentro", **N)
pieza("snorkelTubo", "Tubo del snorkel", "rkSnorkel", S, ("Ducto vertical de plástico.", "Sube la toma de aire por encima del techo.", "Va pegado al pilar derecho del parabrisas."), ["snorkelBase", "marcoParabrisas"], args=(1,), sujeta="el soporte del pilar", **N)
pieza("snorkelSoporte", "Soporte del snorkel", "rkSoporteSnorkel", S, ("Lámina doblada.", "Sujeta el tubo al marco del parabrisas.", "Va arriba del pilar derecho."), ["snorkelTubo"], sujeta="tornillos", **N)
pieza("snorkelCabeza", "Cabeza del snorkel", "rkSnorkel", S, ("Toma de aire giratoria.", "Recibe el aire limpio y separa las gotas de lluvia.", "Va en la punta del tubo, sobre el techo."), ["snorkelTubo"], args=(2,), sujeta="1 abrazadera", **N)
pieza("snorkelRejilla", "Rejilla del snorkel", "rkSnorkel", S, ("Rejilla plástica.", "No deja entrar hojas ni insectos grandes.", "Va al frente de la cabeza."), ["snorkelCabeza"], args=(3,), sujeta="presión", **N)
cable("snorkelManguera", "Manguera del snorkel al filtro", "mangueraGruesa", S, [[138, 106, 66], [136, 102, 58], [131, 100, 50], [126, 99, 42]], ("Manguera corrugada.", "Une el snorkel con la caja del filtro de aire.", "Atraviesa el faldón derecho."), ["snorkelBase"], "carroceria", mira=ARRIBA)

# ---------- Puertas ----------
S = "Puertas"
par("manijaExt", "Manija exterior delantera", "rkManija", S, ("Manija negra con botón y cerradura.", "Abre la puerta desde afuera.", "Va atrás, en la parte alta de la puerta."), ["puerta*"], genero="a", args=(-26,), sujeta="2 tuercas", puerta="del*", **K)
par("molduraPuerta", "Moldura de la puerta delantera", "rkMoldura", S, (f"Tira plástica con {RUGOSO}.", "Protege la pintura de los golpes de otras puertas.", "Va a media altura, por fuera."), ["puerta*"], genero="a", sujeta="adhesivo", puerta="del*", **K)
D = {**K, "puerta": "tras*"}
for n, y in enumerate((103, 71)):
    alto = "superior" if not n else "inferior"
    for suf, s in LADOS:
        lado, O = "derecha" if s > 0 else "izquierda", {"pos": (-94, y, 0.9 * s), "mira": DERECHA if s > 0 else IZQUIERDA}
        for m, clave, nom, info, ap, o in (
            (0, "bisagraTrasFija", "mitad fija", ("Hoja de acero negra, a la vista.", "Recibe la puerta trasera, que se levanta para quitarla.", "Va atornillada al pilar central."), f"pilar{suf}", K),
            (1, "bisagraTrasMovil", "mitad de la puerta", ("Hoja de acero con pasador.", "Gira sobre la mitad fija.", "Va atornillada a la puerta trasera."), f"puertaTras{suf}", {**K, "puerta": f"tras{suf}"})):
            pieza(f"{clave}{n + 1}{suf}", f"Bisagra {alto} de la puerta trasera {lado}, {nom}", "rkAdaptada", S, info, [ap], args=("jpBisagraPuerta", [m, s], {"acabado": {"pintura": "textura"}}), sujeta="tornillos Torx", **O, **o)
for n, y in enumerate((103, 71)):
    alto = "superior" if not n else "inferior"
    for clave, nom, pos, puerta, ap in (("Del", "delantera", (0, y, 0), "del*", f"bisagraMovil{n + 1}*"), ("Tras", "trasera", (-94, y, 0.9), "tras*", f"bisagraTrasMovil{n + 1}*")):
        par(f"cubreBisagra{clave}{n + 1}", f"Cubierta de la bisagra {alto} {nom}", "rkCubreBisagra", S, (f"Bloque de plástico con {RUGOSO}.", "Tapa las hojas y los tornillos de la bisagra.", f"Va a presión sobre la bisagra de la puerta {nom}."), [ap], genero="a", pos=pos, sujeta="presión y adhesivo", puerta=puerta, **K)
par("puertaTras", "Puerta trasera", "rkPuertaTras", S, ("Puerta de acero desmontable con marco para el vidrio.", "Da entrada al asiento trasero.", "Va entre el pilar central y el panel trasero."), ["bisagraTrasFija1*", "bisagraTrasFija2*", "zocalo*"], genero="a", sujeta="2 tuercas en las bisagras y 1 perno en la correa", grupos=("carroceria", "interior"), puerta="tras*")
par("vidrioTras", "Vidrio de la puerta trasera", "rkVidrioTras", S, ("Vidrio oscuro templado.", "Sube y baja.", "Va dentro del marco de la puerta."), ["puertaTras*"], args=(False,), sujeta="2 tornillos al elevador", **D)
par("vidrioFijoTras", "Vidrio fijo de la puerta trasera", "rkVidrioTras", S, ("Vidrio oscuro angosto.", "Completa la ventana donde el otro vidrio no cabe al bajar.", "Va en la parte de atrás del marco."), ["puertaTras*"], args=(True,), sujeta="el divisor", **D)
par("divisorTras", "Divisor de la ventana trasera", "rkBurleteTras", S, ("Barra vertical negra.", "Separa los dos vidrios y guía al que se mueve.", "Va dentro de la ventana."), ["vidrioFijoTras*"], args=(3,), sujeta="2 tornillos", **D)
par("canalTras", "Canal del vidrio trasero", "rkBurleteTras", S, ("Hule con forma de canal.", "Guía el vidrio y lo sella.", "Va dentro del marco."), ["vidrioTras*"], args=(2,), **D)
par("burleteVidrioTras", "Moldura exterior del vidrio trasero", "rkBurleteTras", S, ("Tira negra de hule.", "Limpia el vidrio al bajar y no deja entrar agua.", "Va en la base de la ventana."), ["vidrioTras*"], genero="a", args=(1,), **D)
par("burletePuertaTras", "Empaque de la puerta trasera", "rkBurleteTras", S, (*HULE, "Va en todo el borde interior de la puerta."), ["puertaTras*"], args=(0,), **D)
par("elevadorTras", "Elevador del vidrio trasero", [["caja", "galvanizado", [3, 42, 1], [0, 0, 0], 0.3], ["caja", "galvanizado", [16, 4, 1.4], [0, 10, 0.4], 0.3], ["y", "acero", 0.2, 40, [1.8, 0, 0.8]], ["z", "negro", 3.4, 3, [3, -14, -1.6]], ["caja", "negro", [9, 5, 4], [8, -14, -2], 0.8]], S, ("Riel con cable y motor eléctrico.", "Sube y baja el vidrio.", "Va dentro de la puerta trasera."), ["puertaTras*"], pos=(-72, 89, 73.6), sujeta="5 tuercas", grupos=("carroceria", "electrico"), puerta="tras*")
par("manijaExtTras", "Manija exterior trasera", "rkManija", S, ("Manija negra con botón.", "Abre la puerta desde afuera.", "Va atrás, en la parte alta de la puerta."), ["puertaTras*"], genero="a", args=(-105,), sujeta="2 tuercas", **D)
par("chapaPuertaTras", "Cerradura de la puerta trasera", [["caja", "negro", [5, 12, 5], [0, 0, 0], 0.7], ["caja", "zinc", [0.8, 11, 4.4], [-2.8, 0, 0], 0.3], ["caja", "acero", [0.6, 3, 2], [-3.2, 0, 0], 0.2]], S, ("Gancho de acero con motor.", "Mantiene la puerta cerrada.", "Va en el borde trasero de la puerta."), ["puertaTras*"], genero="a", pos=(-113.4, 98, 73.4), sujeta="3 tornillos", grupos=("carroceria", "electrico"), puerta="tras*")
par("varillaPuertaTras", "Varillas de la cerradura trasera", [["tubo", "acero", [[-109, 99, 74], [-92, 99, 74], [-76, 101, 74], [-66, 101, 73.6]], 0.25], ["tubo", "acero", [[-109, 104, 74.6], [-107, 107, 75.6]], 0.25]], S, ("Dos varillas de acero.", "Unen las manijas con la cerradura.", "Van dentro de la puerta."), ["chapaPuertaTras*"], **D)
par("tetonPuertaTras", "Tetón de la cerradura trasera", [["caja", "zinc", [0.6, 7, 4], [0, 0, 0], 0.2], ["tubo", "acero", [[0, 2, 1], [2.4, 2, 1], [2.4, -2, 1], [0, -2, 1]], 0.5]], S, ("Aro de acero.", "Es donde engancha la cerradura.", "Va en el panel trasero."), ["costado*"], pos=(-118.6, 98, 73), igual=True, sujeta="2 tornillos", **K)
par("correaPuertaTras", "Correa límite de la puerta trasera", [["tubo", "negroMate", [[0, 0, 0], [-6, -1, -3], [-14, 0, 0]], 0.9], ["caja", "zinc", [2, 4, 1], [0.6, 0, 0], 0.3]], S, ("Correa de nylon.", "Evita que la puerta se abra de más.", "Va del pilar central a la puerta."), ["puertaTras*"], genero="a", pos=(-41, 86, 70), sujeta="1 perno y 1 gancho", **K)

# ---------- Techo ----------
S = "Techo rígido"
pieza("techoRigido", "Techo rígido trasero", "rkTechoRigido", S, (f"Casco de fibra en una sola pieza, con {RUGOSO}.", "Cubre los asientos traseros y la zona de carga. Se quita con sus tornillos.", "Va sobre las puertas traseras y los costados."), ["costadoDer", "costadoIzq", "umbralTras", "barraLateralDer", "barraLateralIzq"], sujeta="tornillos Torx y 2 seguros", mira=ARRIBA, **K)
par("ventanaTecho", "Ventana lateral", "rkVentana", S, ("Vidrio oscuro fijo con empaque.", "Da luz a la zona de carga.", "Va pegada al techo rígido."), ["techoRigido"], genero="a", sujeta="adhesivo", **K)
varias("bisagraLuneta", "Bisagra del vidrio trasero", "rkBisagraLuneta", S, ("Hoja negra en forma de escudo.", "Deja levantar el vidrio.", "Va arriba del vidrio."), [(-168.6 - L, 172, 40), (-168.6 - L, 172, -40)], ["techoRigido"], mira=ATRAS, sujeta="2 pernos", **K)
forma("molduraLuneta", "Moldura sobre el vidrio trasero", [["caja", "textura", [4, 3, 26], [0, 0, 0], 1.4]], S, (f"Moldura con {RUGOSO}.", "Desvía el agua que baja del techo.", "Va al centro, arriba del vidrio trasero."), ["techoRigido"], pos=(-169.6 - L, 175.6, 0), sujeta="2 tornillos", mira=ATRAS, **K)

# ---------- Porton ----------
S = "Portón"
P = {"puerta": "porton", "mira": ATRAS, **K}
for n, y in enumerate((106, 76)):
    alto = "superior" if not n else "inferior"
    pieza(f"bisagraPortonFija{n + 1}", f"Bisagra {alto} del portón, mitad fija", "rkBisagraPorton", S, ("Hoja de acero negra, a la vista.", "Sostiene el portón y la llanta de repuesto.", "Va en la esquina derecha."), ["costadoDer", "umbralTras"], args=(0,), pos=(-L, y, 0), sujeta="2 tornillos", mira=ATRAS, **K)
    pieza(f"bisagraPortonMovil{n + 1}", f"Bisagra {alto} del portón, mitad móvil", "rkBisagraPorton", S, ("Brazo largo de acero con pasador.", "Reparte el peso de la llanta de repuesto y gira sobre la mitad fija.", "Va atornillado al portón."), ["porton"], args=(1,), pos=(-L, y, 0), sujeta="tornillos", **P)
pieza("banderaPorton", "Calcomanía de bandera", "rkBandera", S, ("Adhesivo en grises.", "Es un adorno.", "Va a la derecha del portón, entre las bisagras."), ["porton"], pos=(-182.4 - L, 91, 45), sujeta="adhesivo", **P)

# ---------- Defensas y estribos ----------
S = "Defensas y estribos"
F = {"mira": FRENTE, **K}
B = {"mira": ATRAS, **K}
pieza("defensaDel", "Defensa delantera", "rkDefensa", S, (f"Defensa ancha con {RUGOSO} y dos cajones para los ganchos.", "Protege el frente y aloja las luces antiniebla.", "Va sobre el refuerzo."), ["refuerzoDef"], sujeta="8 pernos", **F)
pieza("defensaTras", "Defensa trasera", "rkDefensaTras", S, (f"Defensa ancha con {RUGOSO} y un cajón en cada extremo.", "Protege la parte de atrás.", "Va sobre el refuerzo."), ["refuerzoDefTras"], pos=(-L, 0, 0), sujeta="tornillos y grapas", **B)
cambiar("gancho1", pos=[186.4, 69.4, 39])
cambiar("gancho2", pos=[186.4, 69.4, -39])
cambiar("gancho3", pos=[-194 - L, 42.6, -56])
pieza("placaDel", "Placa delantera", "rkPlaca", S, ("Placa de muestra con porta placa negro.", "Identifica al vehículo.", "Va al centro de la defensa delantera."), ["defensaDel"], args=(False,), pos=(190.4, 56, 0), sujeta="2 tornillos", **F)
forma("soportePlaca", "Soporte de la placa trasera", [["caja", "negroBrillante", [2, 3, 30], [0, 0, 0], 0.4], ["caja", "negroBrillante", [6, 3, 6], [3, 0, 2], 0.4], ["caja", "negroBrillante", [6, 2.4, 9], [-2.4, 9.6, -1], 0.8]], S, ("Brazo de acero negro.", "Mueve la placa a un lado para que la llanta de repuesto no la tape.", "Va en la esquina izquierda, debajo del farol."), ["costadoIzq"], pos=(-184.4 - L, 76, -69), sujeta="2 pernos", **B)
pieza("placa", "Placa trasera", "rkPlaca", S, ("Placa de muestra con porta placa negro.", "Identifica al vehículo.", "Va debajo del farol izquierdo."), ["soportePlaca"], args=(True,), pos=(-186.4 - L, 74.6, -70), sujeta="2 tornillos", **B)
forma("luzPlaca", "Luz de la placa", [["caja", "negro", [4, 1.6, 7], [0, 0, 0], 0.5], ["caja", "luzCabina", [2.4, 0.5, 5], [-0.6, -0.8, 0], 0.2]], "Luces traseras", ("Lámpara pequeña.", "Alumbra la placa.", "Va arriba de la placa."), ["soportePlaca"], pos=(-189 - L, 85, -70), sujeta="2 tornillos", mira=ATRAS, **KE)
pieza("enganche", "Enganche de remolque", "rkEnganche", S, ("Travesaño de acero con un tubo cuadrado de 2 pulgadas.", "Recibe la bola para jalar un remolque.", "Va debajo de la defensa trasera."), ["chasis", "refuerzoDefTras"], pos=(-192 - L, 40.6, 0), sujeta="pernos al bastidor", **B)
forma("luzEnganche", "Luz de freno del enganche", [["caja", "negroBrillante", [3, 6, 15], [0.6, 0, 0], 0.5], ["caja", "rojoLente", [2, 4.8, 13.4], [-1, 0, 0], 0.5]], S, ("Lámpara roja.", "Repite la luz de freno a la altura de la defensa.", "Va sobre el enganche."), ["enganche"], pos=(-201.4 - L, 48.4, 0), sujeta="2 tornillos", mira=ATRAS, **KE)
par("estribo", "Estribo tubular con escalones", "rkEstribo", S, (f"Tubo de acero con {RUGOSO} y dos escalones que cuelgan.", "Ayuda a subir y protege la parte baja de las puertas.", "Va debajo de las dos puertas."), ["chasis", "zocalo*"], sujeta="pernos al bastidor", **K)
forma("soporteAntena", "Soporte de antena", [["caja", "negroBrillante", [4, 9, 1], [0, 0, 0], 0.3], ["caja", "negroBrillante", [4, 1, 5], [0, 4, 2.2], 0.3], ["y", "negroBrillante", 1.3, 3, [0, 5.6, 2.6]]], "Tina", ("Escuadra de acero negra, sin antena montada.", "Permite poner una antena de radio.", "Va en la esquina trasera derecha."), ["costadoDer"], pos=(-172.6 - L, 113, 78.6), sujeta="2 tornillos", mira=(-0.6, 0.4, 1), **K)
