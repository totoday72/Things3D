"""Convertidor, caja automatica 850RE de 8 velocidades, transferencia Rock-Trac y ejes Dana 44 con bloqueo.

Los cuatro juegos planetarios, los cinco grupos de discos y que se aplica en cada marcha siguen la
informacion de servicio de la 850RE. Los dientes y las medidas interiores son aproximados.
"""
from math import atan2, cos, degrees, hypot, pi, sin

from ..jeep import transmision as jk
from ._jl import DEBAJO, DERECHA, IZQUIERDA, JL, X, XT, Y, forma, heredar, pieza, sin_lamina, varias

M = {"grupos": "transmision", "marco": "jMotor"}
G = {"grupos": ("transmision", "chasis"), "mira": DEBAJO}
RETEN, ROD, tubo = jk.RETEN, jk.ROD, jk.tubo


def armada(clave, nombre, dibujo, seccion, info, apoyos=(), **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, seccion, info, apoyos=(), **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


# ---------- Convertidor ----------
S = "Convertidor de par"
armada("tapaConvertidor", "Tapa del convertidor con embrague de bloqueo", "jlConvertidor", S, ("Tapa de acero con dos discos y resortes.", "Recibe el giro del motor. Al trabarse une el motor con la caja sin que el aceite patine.", "Va atornillada a la placa flexible."), ["placaFlexible"], args=(0,), sujeta="4 pernos")
armada("turbina", "Turbina del convertidor", "jlConvertidor", S, ("Rueda con aspas curvas.", "La empuja el aceite y mueve el eje de entrada de la caja.", "Va dentro del convertidor, del lado del motor."), ["tapaConvertidor"], args=(1,))
armada("estator", "Estator del convertidor", "jlConvertidor", S, ("Rueda pequeña con aspas y un embrague de un solo sentido.", "Redirige el aceite para multiplicar la fuerza al arrancar.", "Va entre la turbina y el impulsor."), ["turbina"], args=(2,))
armada("impulsor", "Impulsor del convertidor", "jlConvertidor", S, ("Casco de acero con aspas por dentro.", "Lanza el aceite contra la turbina y mueve la bomba de la caja.", "Cierra el convertidor por detrás."), ["estator"], args=(3,), tapa=["turbina", "estator"])

# ---------- Caja automatica ----------
S = "Caja automática 850RE"
LAM = "Discos de acero y discos con fricción, alternados, y un pistón."
simple("bombaCaja", "Bomba de aceite de la caja", [["torno", "fundicionClara", tubo(12.4, 2.8, -38.8, -36.6)], ["torno", "fundicionClara", tubo(5, 2.2, -36.6, -36)], ["engrane", "hierro", 31, 5.6, -36.8, -36.2, 4.6, 0.5], ["pernos", "zinc", 10, 11.2, -36.7, "+z", 0.42]], S,
       ("Bomba de paletas con su tapa de aluminio.", "Da la presión de aceite que mueve toda la caja.", "Va detrás del convertidor, que la hace girar."), ["impulsor"], sujeta="10 pernos")
armada("ejeEntradaAuto", "Eje de entrada", "jpEje", S, ("Eje hueco con estrías.", "Lleva el giro de la turbina al segundo planetario y al embrague E.", "Va al centro, atravesando la bomba."), ["bombaCaja"], args=([[1.5, 12], [1.7, 34]], -26, [[-27, 4, 1.62], [-56, 5, 1.85]]))
armada("retenBomba", "Retén de la bomba", "reten", S, (*RETEN, "Va al frente de la bomba, alrededor del convertidor."), ["bombaCaja"], args=(3.4, 2.7, 0.7), pos=(0, 0, -36))


def discos(re, ri, z0, z1, n):
    """Paquete de discos: acero liso y forro de friccion alternados, con su piston."""
    paso = (z1 - z0 - 1) / n
    f = [["torno", "aluminio", tubo(re, ri, z0, z0 + 0.7)]]
    for i in range(n):
        z = z0 + 1 + i * paso
        f.append(["torno", "aceroPulido" if i % 2 == 0 else "balata", tubo(re + (0.3 if i % 2 == 0 else -0.2), ri - (0 if i % 2 == 0 else 0.3), z, z + paso * 0.8)])
    return f


def tambor(re, ri, z0, z1):
    """Tambor con ranuras que abraza un paquete de discos."""
    f = [["torno", "acero", [[ri, z0], [re, z0], [re, z1], [re - 0.35, z1], [re - 0.35, z0 + 0.35], [ri, z0 + 0.35], [ri, z0]]]]
    return f + [["caja", "acero", [0.5, 0.9, z1 - z0 - 0.6], [round((re + 0.1) * cos(a * pi / 12), 2), round((re + 0.1) * sin(a * pi / 12), 2), (z0 + z1) / 2], 0, [0, 0, a * 15]] for a in range(24)]


MARCHAS = {"A": "primera, segunda, séptima, octava y reversa", "B": "primera a quinta y reversa", "C": "primera, tercera, quinta, sexta y séptima",
           "D": "de la cuarta a la octava y en reversa", "E": "segunda, tercera, cuarta, sexta y octava"}
FRENO = "Al apretarse deja quieta una parte de los planetarios contra la carcasa."
simple("frenoA", "Freno A", discos(11.6, 8.2, -44, -40, 6), S, (LAM, f"{FRENO} Trabaja en {MARCHAS['A']}.", "Va detrás de la bomba."), ["bombaCaja"])
simple("frenoB", "Freno B", discos(11.6, 8.6, -49, -44.6, 6), S, (LAM, f"{FRENO} Trabaja en {MARCHAS['B']}.", "Va detrás del freno A."), ["frenoA"])
PLAN = ((1, -50, 7.4, 3, 2.1, "La primera y la segunda corona comparten su engrane solar.", "frenoB"), (2, -54, 7.4, 3, 2.1, "Su portasatélites va unido al eje de entrada.", "corona1P"),
        (3, -71, 7.6, 3.2, 2.1, "Recibe el giro de los embragues C y D.", "embragueD"), (4, -75.6, 7.8, 2.8, 2.4, "Su portasatélites es la salida de la caja.", "corona3P"))
for n, z, rc, rs, rp, detalle, ap in PLAN:
    nom = ("primer", "segundo", "tercer", "cuarto")[n - 1]
    armada(f"solar{n}P", f"Engrane solar del {nom} planetario", "jpEngraneCaja", S, ("Engrane helicoidal hueco.", "Gira en el centro del juego y mueve los satélites, o queda quieto.", f"Va al centro del {nom} planetario."), [ap], args=(28, rs, 2.8, 1.9), pos=(0, 0, z - 0.2))
    armada(f"portasat{n}P", f"Portasatélites del {nom} planetario", "jpPortaSatelites", S, ("Jaula de acero con cuatro engranes pequeños.", f"Lleva los satélites alrededor del solar. {detalle}", "Va entre el solar y la corona."), [f"solar{n}P"], args=(rs, rp, 2.6, 4), pos=(0, 0, z - 0.3))
    armada(f"corona{n}P", f"Corona del {nom} planetario", "jpCorona", S, ("Aro con dientes por dentro.", "Rodea los satélites y suma o frena su giro.", f"Va por fuera del {nom} planetario."), [f"portasat{n}P"], args=(rc, 3), pos=(0, 0, z - 0.1))
    if n == 2:
        for k, z0, z1, re, sosten in (("E", -62, -58.2, 10.4, "corona2P"), ("C", -66.2, -62.4, 10.4, "embragueE"), ("D", -70.4, -66.6, 10.4, "embragueC")):
            simple(f"embrague{k}", f"Embrague {k}", discos(re - 0.5, 6.6, z0, z1, 6), S, (LAM, f"Une dos partes que giran para formar la marcha. Trabaja en {MARCHAS[k]}.", "Va al centro de la caja."), [sosten])
        simple("tamborEmbragues", "Tambor de los embragues", [*tambor(11.3, 3, -70.6, -58)], S, ("Tambor de acero con ranuras.", "Contiene los discos de los embragues C, D y E.", "Va al centro de la caja."), ["embragueD"], tapa=["embragueC", "embragueD", "embragueE"])
armada("ejeSalidaAuto", "Eje de salida", "jpEje", S, ("Eje de acero con estrías.", "Entrega el giro a la transferencia.", "Va unido al cuarto planetario."), ["corona4P"], args=([[2.2, 6], [1.7, 9.4]], -78.8, [[-89, 5, 1.85]]))
simple("ruedaParqueo", "Rueda y trinquete de estacionamiento", [["engrane", "hierro", 14, 5.8, -82, -80.4, 2.3, 1.4], ["caja", "hierro", [9, 2, 1.4], [6, -6.2, -81.2], 0.5, [0, 0, 20]], ["z", "aceroPulido", 0.7, 5, [10.4, -4.8, -81.6]]], S,
       ("Rueda con dientes grandes y una palanca que la traba.", "Impide que el vehículo ruede con la palanca en P.", "Va en el eje de salida."), ["ejeSalidaAuto"])
simple("rodSalidaAuto", "Rodamiento de salida", [["rodamiento", "acero", 4.6, 2.3, -0.9, 0.9]], S, (*ROD, "Va en la parte trasera de la carcasa."), ["ejeSalidaAuto"], pos=(0, 0, -84))
DENTRO = ["frenoA", "frenoB", "tamborEmbragues", "embragueC", "embragueD", "embragueE", "ejeEntradaAuto", "ejeSalidaAuto", "ruedaParqueo", "rodSalidaAuto", "bombaCaja", "retenBomba", "impulsor", "tapaConvertidor",
          *[f"{k}{n}P" for k in ("solar", "portasat", "corona") for n in (1, 2, 3, 4)]]
armada("carcasaCaja", "Carcasa de la caja automática", "jlCarcasaCaja", S, ("Pieza de aluminio con la campana incluida.", "Contiene el convertidor, los planetarios y los discos.", "Va atornillada detrás del motor."), ["rodSalidaAuto", "tamborEmbragues", "bloque"], sujeta="11 pernos al motor", tapa=DENTRO)
armada("retenSalidaCaja", "Retén de salida", "reten", S, (*RETEN, "Va atrás de la carcasa."), ["carcasaCaja"], args=(5.4, 1.9, 0.7), pos=(0, 0, -94.2))
B = {"mira": DEBAJO}
armada("cuerpoValvulas", "Cuerpo de válvulas", "jlValvulas", S, ("Bloque de aluminio con canales y válvulas.", "Dirige el aceite a cada freno y embrague.", "Va debajo de la caja, dentro del cárter."), ["carcasaCaja"], pos=(0, -14.7, -63), sujeta="10 pernos", **B)
varias("solenoideCaja", "Solenoide de la caja", "jlSolenoide", S, ("Válvula eléctrica.", "Abre o cierra el paso de aceite según lo pide la computadora.", "Va en el costado del cuerpo de válvulas."), [(10.6, -14.6, -78 + i * 4.4) for i in range(8)], ["cuerpoValvulas"], sujeta="1 seguro", **{**M, **B})
armada("moduloCaja", "Computadora de la caja", "jlModuloCaja", S, ("Computadora sellada con conector.", "Decide cuándo cambiar de marcha y manda los solenoides.", "Va fija al cuerpo de válvulas, dentro del aceite."), ["cuerpoValvulas"], pos=(-3, -16.5, -58), sujeta="tornillos", grupos=("transmision", "electrico"), **B)
simple("acumuladorCaja", "Acumulador de aceite", [["z", "aluminio", 2.5, 13], ["z", "aceroPulido", 2, 1, [0, 0, 7]], ["z", "negro", 1.4, 3, [0, 0, -8]]], S, ("Cilindro con pistón y resorte.", "Guarda aceite a presión para arrancar rápido después de una parada con el motor apagado.", "Va junto al cuerpo de válvulas."), ["cuerpoValvulas"], pos=(8.4, -17.2, -50), sujeta="3 pernos", **B)
armada("filtroCaja", "Filtro de la caja", "jlFiltroCaja", S, ("Filtro plano de plástico.", "Limpia el aceite antes de entrar a la bomba.", "Va sobre el cárter."), ["moduloCaja"], pos=(1.4, -18.3, -74), sujeta="2 tornillos", **B)
simple("juntaCarterCaja", "Junta del cárter de la caja", [["perfil", "hule", [[-14.4, -23.8], [14.4, -23.8], [14.4, 23.8], [-14.4, 23.8]], 0, 0.3, 3]], S, (*("Marco de hule.", "Evita fugas de aceite."), "Va entre la carcasa y el cárter."), ["filtroCaja"], pos=(0, -13.2, -63), giro=(90, 0, 0), **B)
varias("imanCaja", "Imán del cárter de la caja", [["y", "negroMate", 1.6, 0.6], ["y", "acero", 1.1, 0.2, [0, 0.4, 0]]], S, ("Imán redondo.", "Atrapa el polvo de metal del aceite.", "Va en el fondo del cárter."), [(3, -19.2, -44), (-9, -19.2, -44)], ["filtroCaja"], **{**M, **B})
armada("carterCaja", "Cárter de la caja", "jlCarterCaja", S, ("Bandeja de acero.", "Guarda el aceite y cierra la caja por debajo.", "Va hasta abajo de la caja."), ["juntaCarterCaja", "imanCaja1", "imanCaja2"], pos=(0, -13.5, -63), sujeta="13 tornillos", tapa=["cuerpoValvulas", "moduloCaja", "filtroCaja", "acumuladorCaja", "juntaCarterCaja", "imanCaja1", "imanCaja2", *[f"solenoideCaja{i}" for i in range(1, 9)]], **B)
simple("taponCarterCaja", "Tapón de drenaje de la caja", [["y", "zinc", 1.3, 0.4], ["y", "zinc", 0.9, 0.8, [0, -0.5, 0], 0.9, 6]], S, ("Tornillo con empaque.", "Deja salir el aceite usado.", "Va en el fondo del cárter."), ["carterCaja"], pos=(-6, -20.3, -50), **B)
P = {"grupos": ("transmision", "interior")}
pieza("palancaCambios", "Palanca de la caja automática", "jlSelector", S, ("Palanca con botón y posiciones P, R, N, D y M.", "Elige la marcha. En M el conductor sube y baja los cambios a mano.", "Va en la consola, a la derecha de la palanca del 4x4."), ["consola"], pos=(29, 82.6, 2.6), sujeta="4 pernos", **P)
varias("lineaEnfCaja", "Tubo del enfriador de la caja", [["tubo", "aluminio", [[62, 58, 12], [84, 53, 19.4], [120, 54, 21], [150, 60, 24], [166, 66, 24]], 0.6]], S, ("Tubo de aluminio.", "Lleva el aceite caliente de la caja al enfriador del frente.", "Va por debajo del motor, a la derecha."), [(0, 0, 0), (0, 2.4, 1.6)], ["carcasaCaja"], sujeta="2 conexiones rápidas", **G)
forma("enfriadorCaja", "Enfriador de aceite de la caja", [["caja", "aluminio", [2, 9, 44], [0, 0, 0], 0.3], *[["caja", "negroMate", [2.1, 0.3, 42], [0, -3.4 + i * 1.7, 0], 0] for i in range(5)], ["y", "aluminio", 1, 10, [0, 0, 22.4]], ["y", "aluminio", 1, 10, [0, 0, -22.4]]], S, ("Radiador pequeño.", "Enfría el aceite de la caja con el aire del frente.", "Va delante del radiador, abajo."), ["soporteRadiador"], pos=(172.4, 70.6, 0), sujeta="2 tornillos", grupos=("transmision", "chasis"), mira=(1, 0.5, 0.35))

# ---------- Transferencia ----------
SAL = jk.SAL
S = "Transferencia 4x4 Rock-Trac NV241OR"
heredar("transfDel", "varillaTransf", cambios={
    "transfDel": {"apoyos": ["carcasaCaja"], "sujeta": "6 tuercas"},
    "portaSatelites": {"uso": "Gira 4 veces más lento que la entrada: es la marcha baja de la Rubicon, con mucha más fuerza para subir rocas."},
    "palancaTransf": {"apoyos": ["consola"], "pos": (34, 76, -9), "sujeta": "2 pernos", "conexion": "Sale por la consola, a la izquierda de la palanca de cambios."},
    "varillaTransf": {"args": [[["tubo", "zinc", [[34, 74, -10.6], [26, 71, -13], [12, 69.8, -13.6]], 0.5]], {}, 1]},
}, textos=(("Transferencia 4x4 NV241", S), ("la palanca de cambios", "la palanca automática")))
for p in JL.piezas:
    if p["seccion"] == S and p["marco"] == "jMotor":
        p["marco"] = "jlTransf"
simple("adaptadorTransf", "Adaptador de la caja a la transferencia", [["torno", "fundicionClara", tubo(10.6, 6.4, -94.6, -90.4)], ["pernos", "zinc", 6, 9.6, -94.6, "-z", 0.5]], S, ("Aro de aluminio.", "Une la caja automática con la transferencia.", "Va entre las dos."), ["carcasaCaja"], sujeta="6 pernos")

# ---------- Cardanes ----------
S = "Ejes cardán"


def cardan(clave, nombre, a, b, r, info, apoyos):
    dx, dy, dz = (b[i] - a[i] for i in range(3))
    pieza(clave, nombre, "sfCardan", S, info, apoyos, args=(round(hypot(dx, dy, dz), 1), r, [1, 1]), pos=a, giro=(0, round(degrees(atan2(dz, -dx)), 2), round(degrees(atan2(-dy, -dx)), 2)), sujeta="4 pernos en cada punta", **G)


ACERO = "Tubo de acero con una cruceta en cada punta."
cardan("cardanDel", "Cardán delantero", (100, 41, -23), (19.5, 50.8, -17), 2.6, (ACERO, "Lleva el giro de la transferencia al eje delantero.", "Va por el lado izquierdo, junto a la caja."), ["bridaTransfDel"])
cardan("cardanTras", "Cardán trasero", (-19, 57, 0), (-159, 42.6, 0), 3.6, (ACERO, "Lleva el giro de la transferencia al eje trasero.", "Va por el centro."), ["bridaTransfTras"])

# ---------- Ejes ----------
jk.eje("Del", "delantero", "Dana 44", X, -23, -1, 12.8, 210, "4.10", 56, 3.4, True, pieza=pieza, forma=forma)
jk.eje("Tras", "trasero", "Dana 44 HD", XT, 0, 1, 14, 220, "4.10", 66, 3.6, False, pieza=pieza, forma=forma)
for p in JL.piezas:
    if p["seccion"].startswith("Eje "):
        sin_lamina(p)
heredar("semiejeDelDer", "retenEjeDelIzq", textos=(("Dana 30", "Dana 44"),))
for k, donde, x, zc, r in (("Del", "delantero", X, -23, 0.95), ("Tras", "trasero", XT, 0, 1.04)):
    S = f"Eje {donde} {'Dana 44' if k == 'Del' else 'Dana 44 HD'}"
    E = {"grupos": "transmision", "mira": (1 if k == "Del" else -1, 0.5, 0.6)}
    forma(f"bobinaBloqueo{k}", f"Bobina del bloqueo {donde}", [["torno", "negro", tubo(5.6, 3.6, -0.9, 0.9)], ["torno", "cobre", tubo(5.7, 5.5, -0.5, 0.5)], ["caja", "negro", [2, 3, 2], [0, 6, 0], 0.4]], S, ("Electroimán en forma de aro.", "Al oprimir el botón del tablero jala el anillo de bloqueo.", "Va junto a la caja de satélites."), [f"cajaDif{k}"], pos=(x, Y, round(zc + 6.4 * r, 2)), grupos=("transmision", "electrico"), mira=E["mira"])
    forma(f"anilloBloqueo{k}", f"Anillo de bloqueo {donde}", [["torno", "aceroPulido", tubo(4.6, 3.2, -0.4, 0.4)], *[["caja", "aceroPulido", [1.2, 0.8, 0.9], [round(3.9 * cos(a * pi / 4), 2), round(3.9 * sin(a * pi / 4), 2), -0.7], 0.15, [0, 0, a * 45]] for a in range(8)]], S, ("Aro de acero con ocho dientes.", "Traba el diferencial Tru-Lok para que las dos ruedas giren igual, aunque una esté en el aire.", "Va entre la bobina y el engrane lateral."), [f"bobinaBloqueo{k}"], pos=(x, Y, round(zc + 4.9 * r, 2)), **E)
    forma(f"sensorBloqueo{k}", f"Sensor del bloqueo {donde}", [["y", "zinc", 1, 1.4, [0, 0, 0], 1, 6], ["y", "negro", 0.9, 3, [0, 2, 0]], ["tubo", "negro", [[0, 3, 0], [0, 6, 1], [3, 8, 3]], 0.3]], S, ("Interruptor roscado.", "Avisa en el tablero que el eje quedó bloqueado.", "Va arriba de la carcasa."), [f"carcasaEje{k}"], pos=(x, round(Y + 13.2 * r, 1), zc + 4), grupos=("transmision", "electrico"), mira=DEBAJO)

S = "Eje trasero Dana 44 HD"
A = {"grupos": ("transmision", "chasis")}
for suf, s, lado, mira in (("Der", 1, "derecho", DERECHA), ("Izq", -1, "izquierdo", IZQUIERDA)):
    E = {**A, "mira": mira}
    la = "derecha" if s > 0 else "izquierda"
    giro = (0, 0 if s > 0 else 180, 0)
    pieza(f"puntaTras{suf}", f"Punta fija del eje trasero {la}", "jlPuntaTras", S, ("Tubo de acero pulido con brida.", "No gira. Carga el peso del vehículo, para que el semieje solo tenga que transmitir fuerza.", "Va atornillada a la punta de la carcasa."), ["carcasaEjeTras"], args=(s,), pos=(XT, Y, 0), sujeta="6 pernos", **E)
    forma(f"retenMaza{suf}", f"Retén de la maza trasera {la}", [["torno", "acero", tubo(4.6, 3.6, -0.5, 0.5)], ["aro", "hule", 3.7, 0.2]], S, (*RETEN, "Va por dentro de la maza."), [f"puntaTras{suf}"], pos=(XT, Y, s * 70.4), giro=giro, tipo="retenMaza", cantidad=2, **E)
    for n, (z, re, ri, nom) in enumerate(((72.2, 4.6, 3.1, "interior"), (80, 4, 2.8, "exterior"))):
        forma(f"rodMaza{suf}{n + 1}", f"Rodamiento {nom} de la maza trasera {la}", [["rodamiento", "acero", re, ri, -0.9, 0.9]], S, (*ROD, "Va entre la punta fija y la maza."), [f"puntaTras{suf}", *([f"retenMaza{suf}"] if not n else [f"rodMaza{suf}1"])], pos=(XT, Y, s * z), giro=giro, tipo=f"rodMaza{n + 1}", cantidad=2, **E)
    pieza(f"mazaTras{suf}", f"Maza trasera {la}", "jlMazaTras", S, ("Pieza de hierro con cinco espárragos.", "Une la rueda con el eje y gira sobre dos rodamientos.", "Va sobre la punta fija."), [f"rodMaza{suf}1", f"rodMaza{suf}2"], args=(s,), pos=(XT, Y, 0), tapa=[f"rodMaza{suf}1", f"rodMaza{suf}2", f"retenMaza{suf}"], **E)
    forma(f"tuercaMazaTras{suf}", f"Tuerca de la maza trasera {la}", [["torno", "zinc", tubo(3, 2.2, -0.6, 0.6)], *[["caja", "zinc", [0.9, 1, 1.2], [round(3 * cos(a * pi / 3), 2), round(3 * sin(a * pi / 3), 2), 0], 0.15, [0, 0, a * 60]] for a in range(6)]], S, ("Tuerca grande con ranuras.", "Ajusta los rodamientos y sujeta la maza.", "Va en la punta fija."), [f"mazaTras{suf}"], pos=(XT, Y, s * 83.4), giro=giro, tipo="tuercaMazaTras", cantidad=2, **E)
    pieza(f"semiejeTras{suf}", f"Semieje trasero {lado}", "jlSemiejeTras", S, ("Barra de acero con estrías y brida.", "Lleva el giro a la rueda. Como es flotante, se puede sacar sin quitar la rueda.", "Va dentro del tubo; su brida se atornilla a la maza."), ["planetaTras1", "planetaTras2", f"tuercaMazaTras{suf}"], args=(s,), pos=(XT, Y, 0), sujeta="6 pernos", tapa=[f"tuercaMazaTras{suf}"], **E)
