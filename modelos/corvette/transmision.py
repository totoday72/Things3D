"""Embrague, tubo de torsion, caja manual T56 (MN6) de 6 velocidades, diferencial y semiejes."""
from ._corvette import DEBAJO, forma, par, pieza, varias

M = {"grupos": "transmision", "marco": "vMotor"}
K = {"grupos": "transmision", "marco": "vCaja"}
T = 35.2                                          # corrimiento de las piezas de la caja, que comparte con el Jeep
EC = -8.2                                         # contraeje, debajo del eje principal
ROD = ("Rodamiento de bolas de acero.", "Sostiene el eje y lo deja girar casi sin fricción.")
RETEN = ("Aro de hule con labio y resorte.", "Evita que el aceite salga.")


def caja(clave, nombre, dibujo, seccion, info, apoyos=(), pos=(0, 0, 0), **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, pos=(pos[0], pos[1], round(pos[2] + T, 2)), **{**K, **o})


def simple(clave, nombre, figuras, seccion, info, apoyos=(), pos=(0, 0, 0), **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, pos=(pos[0], pos[1], round(pos[2] + T, 2)), **{**K, **o})


def tubo(re, ri, z0, z1):
    return [[ri, z0], [re, z0], [re, z1], [ri, z1], [ri, z0]]


# ---------- Embrague ----------
S = "Embrague"
pieza("discoEmbrague", "Disco del embrague", "jpDiscoEmbrague", S, ("Disco con forro de fricción y resortes.", "Al quedar apretado contra el volante, pasa el giro del motor al eje.", "Va entre el volante y el plato de presión."), ["volanteMotor", "cojinetePiloto"], pos=(0, 0, -29.4), **M)
pieza("platoEmbrague", "Plato de presión del embrague", "jpPlatoEmbrague", S, ("Cubierta de acero con un diafragma de dedos.", "Aprieta el disco contra el volante y lo suelta al pisar el pedal.", "Va atornillado al volante."), ["discoEmbrague"], pos=(0, 0, -29.8), sujeta="6 pernos", **M)
forma("cilindroEsclavo", "Cilindro esclavo con collarín", [["torno", "acero", tubo(4, 2.2, -36.4, -35.4)], ["torno", "aluminio", tubo(3.6, 2.4, -40.4, -36.4)], ["torno", "aluminio", tubo(5.4, 2.4, -41.4, -40.4)], ["tubo", "acero", [[0, 4.4, -40.8], [0, 9, -40.4], [2, 14, -38]], 0.35]], S, ("Cilindro hidráulico en forma de anillo, con el rodamiento al frente.", "Empuja los dedos del diafragma para soltar el embrague.", "Va dentro de la campana, alrededor del eje."), ["platoEmbrague"], sujeta="2 pernos", **M)
pieza("campana", "Campana del embrague", "cvCampana", S, ("Carcasa de aluminio en forma de campana.", "Une el motor con el tubo de torsión y cubre el embrague.", "Va atornillada detrás del motor."), ["platoEmbrague", "cilindroEsclavo", "bloque"], sujeta="8 pernos", tapa=["discoEmbrague", "platoEmbrague", "cilindroEsclavo"], **M)

# ---------- Tubo de torsion ----------
S = "Tubo de torsión"
pieza("flecha", "Eje de transmisión", "cvFlecha", S, ("Tubo ligero de aluminio con puntas de acero.", "Lleva el giro del embrague hasta la caja, que va atrás. Gira a la velocidad del motor.", "Va dentro del tubo de torsión."), ["discoEmbrague"], **K)
for i, z in enumerate((125.6, 8.4)):
    pieza(f"cople{i + 1}", f"Cople de hule {('delantero', 'trasero')[i]}", "cvCople", S, ("Disco de hule reforzado con seis casquillos.", "Absorbe vibraciones y pequeños desvíos.", "Va en una punta del eje."), ["flecha"], pos=(0, 0, z), sujeta="6 pernos", tipo="cople", cantidad=2, **K)
varias("rodTubo", "Rodamiento del tubo de torsión", [["rodamiento", "acero", 4.7, 3.1, -0.9, 0.9], ["aro", "hule", 4.85, 0.24]], S, (*ROD, "Va dentro del tubo, alrededor del eje."), [(0, 0, 112), (0, 0, 22)], ["flecha"], **K)
pieza("tuboTorsion", "Tubo de torsión", "cvTuboTorsion", S, ("Tubo rígido de aluminio.", "Une el motor con la caja como si fueran una sola pieza, para repartir el peso entre los dos ejes.", "Va por el túnel, entre los asientos."), ["campana", "cople1", "cople2", "rodTubo1", "rodTubo2"], tapa=["flecha", "cople1", "cople2", "rodTubo1", "rodTubo2"], sujeta="8 pernos en cada punta", mira=DEBAJO, **{**K, "grupos": ("transmision", "chasis")})
pieza("placaTras", "Placa de unión con la caja", "cvPlacaTras", S, ("Placa de aluminio.", "Centra la caja con el tubo.", "Va entre el tubo y la caja."), ["tuboTorsion"], pos=(0, 0, 0.7), sujeta="8 pernos", **K)

# ---------- Caja T56 ----------
S = "Caja manual T56 de 6 velocidades"
caja("cajaDel", "Mitad delantera de la caja", "jpCajaDel", S, ("Carcasa de aluminio con nervios.", "Sostiene la parte delantera de los ejes y guarda el aceite.", "Va detrás del tubo de torsión."), ["placaTras"], sujeta="pernos")
caja("retenEntrada", "Retén del eje de entrada", "reten", S, (*RETEN, "Va al frente de la caja."), ["cajaDel"], args=(2.4, 1.42, 0.7), pos=(0, 0, -35.6))
caja("ejeEntrada", "Eje de entrada", "jpEje", S, ("Eje corto con estrías.", "Recibe el giro del eje de transmisión y lo pasa al contraeje.", "Va al frente, en línea con el tubo de torsión."), ["cajaDel", "retenEntrada", "cople2"], args=([[0.9, 2], [1.35, 6.4], [1.7, 4]], -28, [[-29.6, 4, 1.4]]))
caja("engraneEntrada", "Engrane del eje de entrada", "jpEngraneCaja", S, ("Engrane helicoidal siempre conectado.", "Mueve el contraeje. En cuarta se une directo al eje principal: relación 1.00 a 1.", "Va en la punta trasera del eje de entrada."), ["ejeEntrada"], args=(31, 3.9, 2.4, 1.4, -1), pos=(0, 0, -39))
simple("rodEntrada", "Rodamiento del eje de entrada", [["rodamiento", "acero", 3.55, 1.72, -0.9, 0.9]], S, (*ROD, "Va en la pared delantera."), ["ejeEntrada"], pos=(0, 0, -37))
caja("ejePrincipal", "Eje principal", "jpEje", S, ("Eje largo de acero con estrías.", "Lleva los engranes libres y entrega el giro al diferencial.", "Va en línea con el eje de entrada."), ["cajaDel", "ejeEntrada"], args=([[1, 1.6], [1.6, 34.2], [1.5, 6]], -41, [[-43.4, 1.8, 1.76], [-53.7, 1.8, 1.76], [-63.9, 1.8, 1.76], [-71.3, 1.8, 1.76], [-79.4, 3.2, 1.6]]))
# Marcha, relacion, dientes, radio, z y lado del cono dentado: el sincronizador queda junto al engrane.
MARCHAS = (("3", "tercera", "1.30", 36, 4.44, -46, 1), ("2", "segunda", "1.78", 41, 5.07, -49.8, -1), ("1", "primera", "2.66", 46, 5.8, -56.4, 1),
           ("5", "quinta", "0.74", 27, 3.3, -60, -1), ("6", "sexta", "0.50", 21, 2.72, -66.6, 1), ("R", "reversa", "2.90", 44, 5.6, -73.6, 1))
CONTRA = [(34, 4.3, -39, 2.4)]
for k, nom, rel, n, r, z, lado in MARCHAS:
    largo = 2.3
    caja(f"engrane{k}", f"Engrane de {nom}", "jpEngraneCaja", S, (f"Engrane helicoidal con dientes de acople, relación {rel} a 1.", f"Da la {nom}{'' if k == 'R' else ' velocidad'} cuando el manguito lo une al eje.", "Gira libre sobre el eje principal."), ["ejePrincipal"], args=(n, r, largo, 1.95, lado), pos=(0, 0, z))
    simple(f"agujas{k}", f"Rodamiento de agujas de la {nom}", [["torno", "laton", tubo(1.92, 1.64, -0.95, 0.95)], *[["z", "aceroPulido", 0.14, 1.7, [round(1.78 * c, 3), round(1.78 * s, 3), 0], 0.14, 8] for c, s in ((1, 0), (0.707, 0.707), (0, 1), (-0.707, 0.707), (-1, 0), (-0.707, -0.707), (0, -1), (0.707, -0.707))]], S, ("Jaula con rodillos finos.", "Deja que el engrane gire libre cuando no está conectado.", "Va entre el engrane y el eje."), [f"engrane{k}"], pos=(0, 0, z - largo / 2), tipo="agujas", cantidad=6)
    CONTRA.append((round(n * (8.2 - r) / r) if k != "R" else 15, round(8.2 - r - (0.8 if k == "R" else 0), 2), z, largo))
SINCROS = (("34", "tercera y cuarta", -43.6), ("12", "primera y segunda", -54.2), ("56", "quinta y sexta", -64.4), ("R", "la reversa", -71.6))
for k, nom, z in SINCROS:
    caja(f"cubo{k}", f"Cubo del sincronizador de {nom}", "jpCubo", S, ("Disco estriado por dentro y por fuera.", "Une el manguito con el eje principal.", "Va fijo en el eje."), ["ejePrincipal"], pos=(0, 0, z), tipo="cubo", cantidad=4)
    caja(f"manguito{k}", f"Manguito de {nom}", "jpManguito", S, ("Anillo con ranura por fuera y estrías por dentro.", "Se desliza para conectar una marcha u otra.", "Va sobre el cubo."), [f"cubo{k}"], pos=(0, 0, z), tipo="manguito", cantidad=4)
    for j, s in enumerate((1, -1) if k != "R" else (-1,)):
        caja(f"anillo{k}{j}", f"Anillo sincronizador {j + 1} de {nom}", "jpAnilloSincro", S, ("Anillo de latón con dientes.", "Iguala las velocidades para que el cambio no rasque.", "Va entre el cubo y el engrane."), [f"cubo{k}"], pos=(0, 0, round(z + s * 1.15, 2)), giro=(0, 0 if s > 0 else 180, 0), tipo="anilloSincro", cantidad=7)
    simple(f"seguroCubo{k}", f"Seguro del cubo de {nom}", [["torno", "acero", tubo(1.95, 1.6, -0.09, 0.09)]], S, ("Aro elástico de acero.", "Impide que el cubo se mueva sobre el eje.", "Va en una ranura del eje."), [f"cubo{k}"], pos=(0, 0, z + 0.95), tipo="seguroCubo", cantidad=4)
caja("contraeje", "Contraeje", "jpContraeje", S, ("Eje con siete engranes tallados.", "Recibe el giro de la entrada y mueve los engranes de cada marcha.", "Va debajo del eje principal."), ["cajaDel", "engraneEntrada"], args=(CONTRA, -36, -79), pos=(0, EC, 0))
for i, z in enumerate((-36.2, -78.6)):
    simple(f"rodContra{i + 1}", f"Rodamiento {('delantero', 'trasero')[i]} del contraeje", [["rodamiento", "acero", 2.55, 1.5, -0.8, 0.8]], S, (*ROD, "Va en una punta del contraeje."), ["contraeje"], pos=(0, EC, z), tipo="rodContra", cantidad=2)
simple("ejeReversa", "Eje de la reversa", [["z", "aceroPulido", 0.8, 6]], S, ("Eje corto y fijo.", "Sostiene el engrane intermedio de reversa.", "Va a un costado del contraeje."), ["contraeje"], pos=(5.4, -7, -75.4))
caja("engraneReversa", "Engrane intermedio de reversa", "jpEngraneCaja", S, ("Engrane helicoidal pequeño.", "Al meterse entre dos engranes invierte el sentido de giro.", "Va en el eje de la reversa."), ["ejeReversa"], args=(20, 2.6, 2.3, 0.85), pos=(5.4, -7, -73.6))
simple("barraCambios", "Barra selectora", [["z", "aceroPulido", 0.78, 40, [3, 7, -57]], ["caja", "hierro", [1.6, 2, 2.6], [3, 8, -72], 0.3]], S, ("Barra de acero.", "Lleva el movimiento de la palanca a las horquillas.", "Va arriba de los ejes."), ["cajaDel"])
for k, nom, z in SINCROS:
    caja(f"horq{k}", f"Horquilla de {nom}", "jpHorquilla", S, ("Pieza de hierro con puntas de bronce.", "Empuja el manguito para meter o sacar una marcha.", "Corre sobre la barra selectora."), [f"manguito{k}", "barraCambios"], pos=(0, 0, z), tipo="horquilla", cantidad=4)
simple("rodPrincipal", "Rodamiento trasero del eje principal", [["rodamiento", "acero", 3.35, 1.62, -0.9, 0.9]], S, (*ROD, "Va en la pared trasera."), ["ejePrincipal"], pos=(0, 0, -78.2))
simple("selectorSalto", "Solenoide de salto de 1.ª a 4.ª", [["x", "negro", 1.5, 5, [2, 0, 0]], ["x", "zinc", 1.7, 1, [-1, 0, 0], 1.7, 6]], S, ("Electroimán.", "Con poco acelerador obliga a pasar de primera a cuarta, para gastar menos gasolina.", "Va en un costado de la caja."), ["cajaTras"], pos=(11, 2, -63), sujeta="su propia rosca", grupos=("transmision", "electrico"))
INTERIOR = ["ejeEntrada", "engraneEntrada", "rodEntrada", "ejePrincipal", "contraeje", "rodContra1", "rodContra2", "ejeReversa", "engraneReversa", "barraCambios", "rodPrincipal", "retenEntrada",
            *[f"{p}{m[0]}" for p in ("engrane", "agujas") for m in MARCHAS], *[f"{p}{m[0]}" for p in ("cubo", "manguito", "seguroCubo", "horq") for m in SINCROS], *[f"anillo{m[0]}{j}" for m in SINCROS for j in (0, 1) if not (m[0] == "R" and j)]]
caja("cajaTras", "Mitad trasera de la caja", "jpCajaTras", S, ("Carcasa de aluminio con nervios.", "Cierra la caja y se une con el diferencial.", "Va atornillada a la mitad delantera."), ["cajaDel", "rodPrincipal"], sujeta="pernos", tapa=INTERIOR)
simple("switchReversa", "Interruptor de reversa", [["x", "zinc", 1.1, 1.6, [0, 0, 0], 1.1, 6], ["x", "negro", 0.8, 2.6, [1.8, 0, 0]]], S, ("Interruptor roscado.", "Enciende las luces blancas al meter reversa.", "Va en un costado de la caja."), ["cajaTras"], pos=(11, 4, -72), grupos=("transmision", "electrico"))
simple("sensorVelocidad", "Sensor de velocidad", [["x", "negro", 1, 4, [1, 0, 0]], ["caja", "negro", [2, 2, 2.6], [3.4, 0, 0], 0.4]], S, ("Sensor magnético.", "Mide la velocidad del vehículo.", "Va atrás, en la caja."), ["cajaTras"], pos=(10.6, -3, -76), sujeta="1 perno", grupos=("transmision", "electrico"))
simple("taponesCaja", "Tapones de aceite de la caja", [["x", "zinc", 1.4, 1, [0, 4, 0], 1.4, 6], ["x", "zinc", 1.4, 1, [0, -4.6, 0], 1.4, 6]], S, ("Dos tornillos con empaque.", "Uno llena y el otro vacía el aceite.", "Van en el costado derecho."), ["cajaTras"], pos=(-9.6, -5, -62), cantidad=2)

# ---------- Mando de la palanca ----------
S = "Mando de cambios"
P = {"grupos": ("transmision", "interior")}
pieza("torreta", "Base de la palanca", "cvTorreta", S, ("Base de aluminio con una copa.", "Sostiene la palanca y la deja inclinarse.", "Va sobre el tubo de torsión, en el túnel."), ["tuboTorsion", "tunel"], pos=(5, 46.6, 0), sujeta="4 pernos", **P)
pieza("palanca", "Palanca de cambios", "cvPalanca", S, ("Palanca de acero con una esfera en la base.", "Con ella el conductor elige la marcha.", "Sale por la consola."), ["torreta"], pos=(11, 50, 0), **P)
pieza("pomo", "Pomo de la palanca", "cvPomo", S, ("Pomo de cuero con el dibujo de las seis marchas.", "Es donde se apoya la mano.", "Va en la punta de la palanca."), ["palanca"], pos=(6.7, 69.6, 0.4), sujeta="1 seguro", **P)
forma("varillaCambios", "Varilla de cambios", [["tubo", "aluminio", [[4, 47, 0], [-14, 45.4, 3], [-50, 44, 3], [-78, 43.4, 3]], 0.9], ["x", "hierro", 1.5, 3, [-79, 43.4, 3]]], S, ("Tubo ligero de aluminio.", "Lleva el movimiento de la palanca hasta la caja, que va atrás.", "Va sobre el tubo de torsión."), ["torreta", "cajaTras"], sujeta="1 abrazadera y 1 pasador", grupos="transmision")

# ---------- Diferencial ----------
S = "Diferencial trasero"
D = {"grupos": ("transmision", "chasis"), "marco": "vDif", "mira": DEBAJO}
I = {"grupos": "transmision", "marco": "vDif", "mira": (-1, 0.5, 0.6)}
R = 0.8
pieza("carcasaDif", "Carcasa del diferencial", "cvCarcasaDif", S, ("Carcasa de aluminio.", "Contiene los engranes que llevan el giro a las ruedas.", "Va atornillada detrás de la caja, entre las ruedas traseras."), ["cajaTras"], sujeta="pernos a la caja", **D)
pieza("pinon", "Piñón del diferencial", "jpPinon", S, ("Engrane cónico con su eje.", "Recibe el giro de la caja y mueve la corona.", "Va en la nariz de la carcasa."), ["carcasaDif"], args=(12, 2.7, 15), pos=(4.8, 0, 0), giro=(0, 90, 0), **I)
for i, (x, re) in enumerate(((9.4, 3.6), (15.4, 3.1))):
    forma(f"rodPinon{i + 1}", f"Rodamiento {('interior', 'exterior')[i]} del piñón", [["rodamiento", "acero", re, 1.7, -0.9, 0.9]], S, (*ROD, "Va en el eje del piñón."), ["pinon"], pos=(x, 0, 0), giro=(0, 90, 0), **I)
pieza("retenPinon", "Retén del piñón", "reten", S, (*RETEN, "Separa el aceite de la caja del aceite del diferencial."), ["rodPinon2"], args=(3.5, 1.7, 0.8), pos=(17.6, 0, 0), giro=(0, 90, 0), **I)
forma("copleSalida", "Cople de la caja con el piñón", [["torno", "acero", tubo(2.4, 1.6, 19, 27)], ["aro", "aceroPulido", 2.45, 0.2, [0, 0, 20]]], S, ("Manguito con estrías por dentro.", "Une el eje principal de la caja con el piñón.", "Va entre la caja y el diferencial."), ["pinon", "ejePrincipal"], giro=(0, 90, 0), **I)
pieza("cajaDif", "Caja de satélites", "jpCajaDif", S, ("Caja de hierro.", "Gira con la corona y lleva los satélites.", "Va al centro del diferencial."), ["carcasaDif"], args=(5.4 * R,), **I)
pieza("corona", "Corona", "sfConico", S, ("Engrane cónico grande de 41 dientes.", "Con el piñón da una reducción de 3.42 a 1.", "Va atornillada a la caja de satélites."), ["cajaDif", "pinon"], args=(41, 9.6, 2.2, 4.4), pos=(0, 0, -3.1), sujeta="10 pernos", **I)
for i, s in enumerate((-1, 1)):
    g = (0, 0 if s < 0 else 180, 0)
    pieza(f"planeta{i + 1}", f"Engrane lateral {i + 1}", "sfConico", S, ("Engrane cónico con estrías.", "Mueve un semieje.", "Va dentro de la caja de satélites."), ["cajaDif"], args=(14, 2.4, 1.4, 1.6), pos=(0, 0, s * 2.7), giro=g, tipo="planeta", cantidad=2, **I)
    pieza(f"satelite{i + 1}", f"Satélite {i + 1}", "sfConico", S, ("Engrane cónico pequeño.", "Permite que una rueda gire más que la otra en las curvas.", "Va entre los engranes laterales."), ["cajaDif"], args=(10, 1.7, 1.2, 0.8), pos=(0, s * 2.8, 0), giro=(-90 if s < 0 else 90, 0, 0), tipo="satelite", cantidad=2, **I)
    pieza(f"discosDif{i + 1}", f"Discos del autobloqueante {i + 1}", "cvEmbragueDif", S, ("Paquete de discos de acero y de fricción.", "Limita el patinaje: si una rueda pierde agarre, manda fuerza a la otra.", "Va detrás del engrane lateral."), [f"planeta{i + 1}"], pos=(0, 0, s * 2.8), giro=(0, 0 if s > 0 else 180, 0), tipo="discosDif", cantidad=2, **I)
    forma(f"rodDif{i + 1}", f"Rodamiento lateral {i + 1}", [["rodamiento", "acero", 4.3, 3.05, -0.9, 0.9]], S, (*ROD, "Va en un extremo de la caja de satélites."), ["cajaDif"], pos=(0, 0, s * 7), tipo="rodDif", cantidad=2, **I)
forma("pasadorDif", "Pasador de los satélites", [["y", "aceroPulido", 0.78, 8.4]], S, ("Barra de acero.", "Sostiene los satélites.", "Atraviesa la caja."), ["satelite1", "satelite2"], sujeta="1 seguro", **I)
forma("resorteDif", "Resorte del autobloqueante", [["resorte", "acero", 1.1, -1.3, 1.3, 4, 0.2]], S, ("Resorte de acero.", "Mantiene apretados los discos.", "Va entre los dos engranes laterales."), ["pasadorDif"], giro=(90, 0, 0), pos=(1.9, 0, 0), **I)
pieza("tapaDif", "Tapa del diferencial", "cvTapaDif", S, ("Tapa de aluminio con aletas.", "Cierra la carcasa y ayuda a enfriar el aceite.", "Va por detrás."), ["carcasaDif", "corona", "pasadorDif"], tapa=["pinon", "rodPinon1", "rodPinon2", "retenPinon", "copleSalida", "cajaDif", "corona", "planeta1", "planeta2", "satelite1", "satelite2", "discosDif1", "discosDif2", "rodDif1", "rodDif2", "pasadorDif", "resorteDif"], sujeta="10 pernos", **D)
forma("taponDif", "Tapón de aceite del diferencial", [["z", "zinc", 1.4, 1, [0, 0, 0], 1.4, 6]], S, ("Tornillo con empaque.", "Permite cambiar el aceite.", "Va en un costado."), ["carcasaDif"], pos=(8, -6, 12.6), **D)
forma("soporteDif", "Soporte del diferencial", [["caja", "aluminio", [8, 3, 34], [0, 0, 0], 0.8], ["y", "hule", 2.6, 4, [0, -1, 14]], ["y", "hule", 2.6, 4, [0, -1, -14]], ["y", "zinc", 1, 7, [0, 0, 14]], ["y", "zinc", 1, 7, [0, 0, -14]]], S, ("Travesaño con dos tacos de hule.", "Cuelga el conjunto de caja y diferencial.", "Va sobre la cuna trasera."), ["carcasaDif", "cunaTras"], pos=(-9, -11, 0), sujeta="4 pernos", **D)

# ---------- Semiejes ----------
S = "Semiejes"
E = {"grupos": ("transmision", "chasis"), "marco": "vDif"}
par("bridaDif", "Brida de salida", "cvBridaDif", S, ("Eje corto estriado con un plato.", "Saca el giro del diferencial.", "Va a un lado de la carcasa."), ["carcasaDif", "planeta1", "planeta2"], genero="a", **E)
for suf, s, lado in (("Der", 1, "derecha"), ("Izq", -1, "izquierda")):
    pieza(f"retenDif{suf}", f"Retén de la brida {lado}", "reten", S, (*RETEN, "Va donde la brida sale de la carcasa."), [f"bridaDif{suf}"], args=(3.7, 1.9, 0.8), pos=(0, 0, s * 14.4), giro=(0, 0 if s > 0 else 180, 0), cantidad=2, tipo="retenDif", **E)
par("juntaInt", "Junta homocinética interior", "cvJuntaInt", S, ("Copa de acero atornillada a la brida.", "Deja que el semieje se alargue y se acorte cuando la suspensión se mueve.", "Va junto al diferencial."), ["bridaDif*"], genero="a", sujeta="6 pernos", **E)
par("tripode", "Trípode de la junta interior", "cvTripode", S, ("Tres rodillos sobre una cruz.", "Pasa el giro aunque el eje esté inclinado.", "Va dentro de la junta interior."), ["juntaInt*"], **E)
par("semieje", "Semieje trasero", "cvSemieje", S, ("Barra de acero con estrías en las dos puntas.", "Lleva el giro del diferencial a la rueda.", "Va entre las dos juntas."), ["tripode*"], **E)
par("juntaExt", "Junta homocinética exterior", "cvJuntaExt", S, ("Junta con bolas de acero y una punta estriada.", "Mueve la rueda trasera mientras sube y baja.", "Entra en la maza trasera."), ["semieje*"], genero="a", **E)
par("fuelleInt", "Fuelle interior", "cvFuelleEje", S, ("Fuelle de hule con dos abrazaderas.", "Guarda la grasa y no deja entrar polvo.", "Va sobre la junta interior."), ["juntaInt*", "semieje*"], args=(False,), tapa=["tripode*"], sujeta="2 abrazaderas", **E)
par("fuelleExt", "Fuelle exterior", "cvFuelleEje", S, ("Fuelle de hule con dos abrazaderas.", "Guarda la grasa y no deja entrar polvo.", "Va sobre la junta exterior."), ["juntaExt*", "semieje*"], args=(True,), sujeta="2 abrazaderas", **E)
