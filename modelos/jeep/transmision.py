"""Embrague, caja manual NSG370 de 6 velocidades, transferencia NV241 y ejes Dana 30 y Dana 44."""
from math import atan2, degrees, hypot

from ._jeep import _VEHICULO, DEBAJO, DERECHA, IZQUIERDA, forma, pieza, varias

M = {"grupos": "transmision", "marco": "jMotor"}
EC = -8.2                                         # contraeje, debajo del eje principal
SAL = (17, -8.6)                                  # salida delantera de la transferencia
ROD = ("Rodamiento de bolas de acero.", "Sostiene el eje y lo deja girar casi sin fricción.")
RETEN = ("Aro de hule con labio y resorte.", "Evita que el aceite salga.")


def armada(clave, nombre, dibujo, seccion, info, apoyos=(), **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, seccion, info, apoyos=(), **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


def tubo(re, ri, z0, z1):
    return [[ri, z0], [re, z0], [re, z1], [ri, z1], [ri, z0]]


# ---------- Embrague ----------
S = "Embrague"
armada("discoEmbrague", "Disco del embrague", "jpDiscoEmbrague", S, ("Disco con forro de fricción y seis resortes.", "Al quedar apretado contra el volante, pasa el giro del motor a la caja.", "Va entre el volante y el plato de presión."), ["volanteMotor", "cojinetePiloto"], pos=(0, 0, -24.3), numero=1)
armada("platoEmbrague", "Plato de presión del embrague", "jpPlatoEmbrague", S, ("Cubierta de acero con un diafragma de dedos.", "Aprieta el disco contra el volante y lo suelta al pisar el pedal.", "Va atornillado al volante."), ["discoEmbrague"], pos=(0, 0, -24.7), numero=1, sujeta="6 pernos")
simple("collarin", "Collarín del embrague", [["torno", "acero", tubo(4, 2.2, -30.4, -29.4)], ["torno", "aceroPulido", tubo(3.2, 2.2, -33, -30.4)], ["caja", "acero", [1, 9, 1], [0, 0, -31.6], 0.2]], S, ("Rodamiento que corre sobre un tubo.", "Empuja los dedos del diafragma para soltar el embrague.", "Va delante del eje de entrada."), ["platoEmbrague"])
armada("horquillaEmbrague", "Horquilla del embrague", "jpHorquillaEmbrague", S, ("Palanca de acero.", "Mueve el collarín cuando el cilindro la empuja.", "Entra por un costado de la campana."), ["collarin"], pos=(3, 0, -31.6))

# ---------- Caja manual ----------
S = "Caja manual de 6 velocidades"
armada("campana", "Campana del embrague", "jpCampana", S, ("Carcasa de aluminio en forma de campana.", "Une el motor con la caja y cubre el embrague.", "Va atornillada detrás del motor."), ["platoEmbrague", "bloque"], sujeta="pernos al bloque",
       tapa=["discoEmbrague", "platoEmbrague", "collarin", "horquillaEmbrague"])
armada("cajaDel", "Mitad delantera de la caja", "jpCajaDel", S, ("Carcasa de aluminio con nervios.", "Sostiene la parte delantera de los ejes y guarda el aceite.", "Va detrás de la campana."), ["campana"], sujeta="pernos")
simple("tuboCollarin", "Tapa del eje de entrada", [["torno", "fundicionClara", [[1.9, -28], [2.15, -28], [2.15, -34.6], [4.6, -35], [4.6, -35.9], [1.9, -35.9], [1.9, -28]]], ["pernos", "zinc", 4, 3.9, -35, "+z", 0.36]], S, ("Tapa con un tubo largo.", "Cierra el rodamiento y sirve de guía al collarín.", "Va al frente de la caja."), ["cajaDel"], sujeta="4 pernos")
armada("retenEntrada", "Retén del eje de entrada", "reten", S, (*RETEN, "Va dentro de la tapa delantera."), ["tuboCollarin"], args=(1.88, 1.42, 0.7), pos=(0, 0, -34.4))
armada("ejeEntrada", "Eje de entrada", "jpEje", S, ("Eje estriado con su engrane tallado.", "Recibe el giro del disco del embrague y lo pasa al contraeje.", "Va al frente, en línea con el cigüeñal."), ["cajaDel", "retenEntrada"], args=([[0.72, 3], [1.35, 14.4], [1.7, 4]], -21, [[-24, 5, 1.4]]))
armada("engraneEntrada", "Engrane del eje de entrada", "jpEngraneCaja", S, ("Engrane helicoidal siempre conectado.", "Mueve el contraeje todo el tiempo.", "Va en la punta trasera del eje de entrada."), ["ejeEntrada"], args=(27, 3.42, 2.4, 1.4, -1), pos=(0, 0, -39))
simple("rodEntrada", "Rodamiento del eje de entrada", [["rodamiento", "acero", 3.55, 1.72, -0.9, 0.9]], S, (*ROD, "Va en la pared delantera."), ["ejeEntrada"], pos=(0, 0, -37))
armada("ejePrincipal", "Eje principal", "jpEje", S, ("Eje largo de acero con estrías.", "Lleva los engranes libres de cada marcha y entrega el giro a la transferencia.", "Va en línea con el eje de entrada."), ["cajaDel", "ejeEntrada"],
       args=([[1, 1.6], [1.6, 34.2], [1.5, 6]], -41, [[-43.4, 1.8, 1.76], [-53.7, 1.8, 1.76], [-63.9, 1.8, 1.76], [-71.3, 1.8, 1.76], [-79.4, 3.2, 1.6]]))
# Marcha, relacion, dientes, radio, z y lado del cono dentado: el sincronizador queda junto al engrane.
MARCHAS = (("6", "sexta", 0.84, 24, 3.07, -46, 1), ("4", "cuarta", 1.25, 31, 3.87, -49.8, -1), ("3", "tercera", 1.72, 36, 4.52, -56.4, 1),
           ("2", "segunda", 2.61, 42, 5.34, -60, -1), ("1", "primera", 4.46, 48, 6.24, -66.6, 1), ("R", "reversa", 4.06, 44, 5.5, -73.6, 1))
CONTRA = [(38, 4.78, -39, 2.4)]
for k, nom, rel, n, r, z, lado in MARCHAS:
    largo = 2.3
    armada(f"engrane{k}", f"Engrane de {nom}", "jpEngraneCaja", S, (f"Engrane helicoidal con dientes de acople, relación {rel}:1.", f"Da la {nom}{'' if k == 'R' else ' velocidad'} cuando el manguito lo une al eje.", "Gira libre sobre el eje principal."), ["ejePrincipal"], args=(n, r, largo, 1.95, lado), pos=(0, 0, z))
    simple(f"agujas{k}", f"Rodamiento de agujas de la {nom}", [["torno", "laton", tubo(1.92, 1.64, -0.95, 0.95)], *[["z", "aceroPulido", 0.14, 1.7, [round(1.78 * c, 3), round(1.78 * s, 3), 0], 0.14, 8] for c, s in ((1, 0), (0.707, 0.707), (0, 1), (-0.707, 0.707), (-1, 0), (-0.707, -0.707), (0, -1), (0.707, -0.707))]],
           S, ("Jaula con rodillos finos.", "Deja que el engrane gire libre cuando no está conectado.", "Va entre el engrane y el eje."), [f"engrane{k}"], pos=(0, 0, z - largo / 2), tipo="agujas", cantidad=6)
    CONTRA.append((round(n * (8.2 - r) / r) if k != "R" else 15, round(8.2 - r - (0.8 if k == "R" else 0), 2), z, largo))
SINCROS = (("56", "quinta y sexta", -43.6), ("34", "tercera y cuarta", -54.2), ("12", "primera y segunda", -64.4), ("R", "la reversa", -71.6))
for i, (k, nom, z) in enumerate(SINCROS):
    armada(f"cubo{k}", f"Cubo del sincronizador de {nom}", "jpCubo", S, ("Disco estriado por dentro y por fuera.", "Une el manguito con el eje principal.", "Va fijo en el eje."), ["ejePrincipal"], pos=(0, 0, z), tipo="cubo", cantidad=4)
    armada(f"manguito{k}", f"Manguito de {nom}", "jpManguito", S, ("Anillo con ranura por fuera y estrías por dentro.", "Se desliza para conectar una marcha u otra.", "Va sobre el cubo."), [f"cubo{k}"], pos=(0, 0, z), tipo="manguito", cantidad=4)
    for j, s in enumerate((1, -1) if k != "R" else (-1,)):
        armada(f"anillo{k}{j}", f"Anillo sincronizador {j + 1} de {nom}", "jpAnilloSincro", S, ("Anillo de latón con dientes.", "Frota el cono del engrane para igualar las velocidades y que el cambio no rasque.", "Va entre el cubo y el engrane."), [f"cubo{k}"], pos=(0, 0, round(z + s * 1.15, 2)), giro=(0, 0 if s > 0 else 180, 0), tipo="anilloSincro", cantidad=7)
    simple(f"seguroCubo{k}", f"Seguro del cubo de {nom}", [["torno", "acero", tubo(1.95, 1.6, -0.09, 0.09)]], S, ("Aro elástico de acero.", "Impide que el cubo se mueva sobre el eje.", "Va en una ranura del eje."), [f"cubo{k}"], pos=(0, 0, z + 0.95), tipo="seguroCubo", cantidad=4)
armada("contraeje", "Contraeje", "jpContraeje", S, ("Eje con siete engranes tallados.", "Recibe el giro de la entrada y mueve los engranes de cada marcha.", "Va debajo del eje principal."), ["cajaDel", "engraneEntrada"], args=(CONTRA, -36, -79), pos=(0, EC, 0))
for i, z in enumerate((-36.2, -78.6)):
    simple(f"rodContra{i + 1}", f"Rodamiento {('delantero', 'trasero')[i]} del contraeje", [["rodamiento", "acero", 2.55, 1.5, -0.8, 0.8]], S, (*ROD, "Va en una punta del contraeje."), ["contraeje"], pos=(0, EC, z), tipo="rodContra", cantidad=2)
simple("ejeReversa", "Eje de la reversa", [["z", "aceroPulido", 0.8, 6]], S, ("Eje corto y fijo.", "Sostiene el engrane intermedio de reversa.", "Va a un costado del contraeje."), ["contraeje"], pos=(5.4, -7, -75.4))
armada("engraneReversa", "Engrane intermedio de reversa", "jpEngraneCaja", S, ("Engrane helicoidal pequeño.", "Al meterse entre dos engranes invierte el sentido de giro.", "Va en el eje de la reversa."), ["ejeReversa"], args=(20, 2.6, 2.3, 0.85), pos=(5.4, -7, -73.6))
simple("barraCambios", "Barra selectora", [["z", "aceroPulido", 0.78, 40, [3, 7, -57]], ["caja", "hierro", [1.6, 2, 2.6], [3, 8, -72], 0.3]], S, ("Barra de acero.", "Lleva el movimiento de la palanca a las horquillas.", "Va arriba de los ejes."), ["cajaDel"])
for i, (k, nom, z) in enumerate(SINCROS):
    armada(f"horq{k}", f"Horquilla de {nom}", "jpHorquilla", S, ("Pieza de hierro con puntas de bronce.", "Empuja el manguito para meter o sacar una marcha.", "Corre sobre la barra selectora."), [f"manguito{k}", "barraCambios"], pos=(0, 0, z), tipo="horquilla", cantidad=4)
simple("rodPrincipal", "Rodamiento trasero del eje principal", [["rodamiento", "acero", 3.35, 1.62, -0.9, 0.9]], S, (*ROD, "Va en la pared trasera."), ["ejePrincipal"], pos=(0, 0, -78.2))
INTERIOR = ["ejeEntrada", "engraneEntrada", "rodEntrada", "ejePrincipal", "contraeje", "rodContra1", "rodContra2", "ejeReversa", "engraneReversa", "barraCambios", "rodPrincipal",
            *[f"{p}{m[0]}" for p in ("engrane", "agujas") for m in MARCHAS], *[f"{p}{m[0]}" for p in ("cubo", "manguito", "seguroCubo", "horq") for m in SINCROS], *[f"anillo{m[0]}{j}" for m in SINCROS for j in (0, 1) if not (m[0] == "R" and j)]]
armada("cajaTras", "Mitad trasera de la caja", "jpCajaTras", S, ("Carcasa de aluminio con nervios.", "Cierra la caja y sostiene la transferencia.", "Va atornillada a la mitad delantera."), ["cajaDel", "rodPrincipal"], sujeta="pernos", tapa=INTERIOR)
armada("retenSalidaCaja", "Retén trasero de la caja", "reten", S, (*RETEN, "Va en la pared trasera."), ["cajaTras"], args=(3.3, 1.66, 0.7), pos=(0, 0, -80))
simple("torreta", "Torreta de la palanca de cambios", [["caja", "fundicionClara", [9, 1, 11], [0, 0, 0], 0.4], ["torno", "fundicionClara", [[4, 0.4], [3.2, 3.4], [2.4, 3.4], [2.4, 0.4]], [0, 0, 0], "y"], *[["perno", "zinc", [x, 0.5, z], "+y", 0.4] for x in (-3.8, 3.8) for z in (-4.6, 4.6)]], S, ("Base de aluminio con una copa.", "Sostiene la palanca y la deja inclinarse.", "Va sobre la mitad trasera."), ["cajaTras"], pos=(0, 9.6, -71), sujeta="4 pernos")
P = {"grupos": ("transmision", "interior")}
pieza("palancaCambios", "Palanca de cambios", "jpPalanca", S, ("Palanca de acero con una esfera en la base.", "Con ella el conductor elige la marcha.", "Sale por el piso, entre los asientos."), ["torreta"], pos=(37.2, 73.4, 0), **P)
forma("perillaCambios", "Perilla de la palanca", [["torno", "negroBrillante", [[0.9, -2.4], [1.7, -1.6], [2.5, 0.4], [2.5, 1.8], [1.7, 2.9], [0, 3.2]], [0, 0, 0], "y"], ["y", "plata", 1.7, 0.1, [0, 3.1, 0]]], S, ("Perilla con el dibujo de las seis marchas.", "Es donde se apoya la mano.", "Va en la punta de la palanca."), ["palancaCambios"], pos=(31.7, 101.6, 1.2), **P)
simple("switchReversa", "Interruptor de reversa", [["x", "zinc", 1.1, 1.6, [0, 0, 0], 1.1, 6], ["x", "negro", 0.8, 2.6, [1.8, 0, 0]]], S, ("Interruptor roscado.", "Enciende las luces blancas al meter reversa.", "Va en un costado de la caja."), ["cajaTras"], pos=(12, 3, -70), grupos=("transmision", "electrico"))
simple("taponesCaja", "Tapones de aceite de la caja", [["x", "zinc", 1.4, 1, [0, 4, 0], 1.4, 6], ["x", "zinc", 1.4, 1, [0, -4.6, 0], 1.4, 6]], S, ("Dos tornillos con empaque.", "Uno llena y el otro vacía el aceite.", "Van en el costado derecho."), ["cajaTras"], pos=(-9.6, -5, -62), cantidad=2)

# ---------- Transferencia ----------
S = "Transferencia 4x4 NV241"
armada("transfDel", "Mitad delantera de la transferencia", "jpTransfDel", S, ("Carcasa de aluminio.", "Contiene la reducción de baja y la salida delantera.", "Va atornillada detrás de la caja."), ["cajaTras"], sujeta="6 tuercas", mira=IZQUIERDA)
T = {**M, "mira": IZQUIERDA}
for clave, nom, dib, args, pos, info, ap in (
    ("ejeSolar", "Engrane de entrada", "jpEngraneCaja", (30, 3.3, 3.4, 1.6), (0, 0, -84), ("Engrane solar hueco.", "Recibe el giro de la caja y mueve los satélites.", "Va al centro del planetario."), ["transfDel"]),
    ("coronaBaja", "Corona fija del planetario", "jpCorona", (7.5, 3.6), (0, 0, -83.8), ("Aro grande con dientes por dentro.", "Queda fijo a la carcasa para lograr la reducción.", "Va a presión en la mitad delantera."), ["transfDel"]),
    ("portaSatelites", "Portasatélites", "jpPortaSatelites", (3.3, 2, 3), (0, 0, -84.2), ("Jaula con seis engranes.", "Gira 2.72 veces más lento que la entrada: es la marcha baja.", "Va entre el engrane de entrada y la corona."), ["ejeSolar", "coronaBaja"]),
    ("ejeSalidaTransf", "Eje de salida trasero", "jpEje", ([[1.4, 6], [2, 10], [1.8, 8]], -88, [[-91, 3, 2.1], [-108, 4, 1.9]]), (0, 0, 0), ("Eje principal de la transferencia.", "Lleva el giro al eje trasero.", "Sale por detrás."), ["portaSatelites"]),
    ("manguitoRango", "Manguito de alta y baja", "jpManguito", (), (0, 0, -90), ("Anillo deslizante.", "Elige entre alta y baja.", "Va delante del eje de salida."), ["ejeSalidaTransf"]),
    ("pinonCadena", "Engrane motriz de la cadena", "jpEngraneCaja", (36, 4.8, 3, 2.1), (0, 0, -95), ("Engrane ancho.", "Mueve la cadena cuando se conecta el 4x4.", "Gira libre sobre el eje de salida."), ["ejeSalidaTransf"]),
    ("cuboModo", "Cubo del sincronizador 4x4", "jpCubo", (), (0, 0, -92.8), ("Disco estriado.", "Une el manguito de 4x4 con el eje.", "Va delante del engrane motriz."), ["ejeSalidaTransf"]),
    ("anilloModo", "Anillo sincronizador del 4x4", "jpAnilloSincro", (), (0, 0, -93.9), ("Anillo de latón.", "Permite conectar el 4x4 en marcha.", "Va junto al engrane motriz."), ["cuboModo"]),
    ("manguitoModo", "Manguito del 4x4", "jpManguito", (), (0, 0, -92.8), ("Anillo deslizante.", "Conecta la cadena con el eje para activar las ruedas delanteras.", "Va sobre su cubo."), ["cuboModo"]),
    ("ejeSalidaDel", "Eje de salida delantero", "jpEje", ([[1.6, 10], [2, 13], [1.4, 3]], -78, [[-79, 4, 1.7]]), (*SAL, 0), ("Eje corto.", "Lleva el giro hacia el eje delantero.", "Va abajo, del lado izquierdo."), ["transfDel"]),
    ("pinonConducido", "Engrane conducido de la cadena", "jpEngraneCaja", (36, 4.8, 3, 2.05), (*SAL, -95), ("Engrane ancho.", "Recibe la cadena y mueve la salida delantera.", "Va en el eje delantero."), ["ejeSalidaDel"]),
    ("cadenaTransf", "Cadena de la transferencia", "jpCadenaTransf", (), (0, 0, -96.5), ("Cadena ancha y silenciosa.", "Pasa la fuerza del eje trasero al delantero.", "Va entre los dos engranes."), ["pinonCadena", "pinonConducido"])):
    armada(clave, nom, dib, S, info, ap, args=args, pos=pos, mira=IZQUIERDA)
for clave, nom, r, ri, pos, ap in (("rodSolar", "Rodamiento de entrada", 4.3, 2.4, (0, 0, -81.2), "ejeSolar"), ("rodSalidaT", "Rodamiento de la salida trasera", 3.75, 1.85, (0, 0, -104.6), "ejeSalidaTransf"),
                                   ("rodSalDel1", "Rodamiento delantero de la salida delantera", 3.55, 1.65, (*SAL, -81.2), "ejeSalidaDel"), ("rodSalDel2", "Rodamiento trasero de la salida delantera", 2.95, 1.45, (*SAL, -102.6), "ejeSalidaDel")):
    simple(clave, nom, [["rodamiento", "acero", r, ri, -0.8, 0.8]], S, (*ROD, "Va en la carcasa de la transferencia."), [ap], pos=pos)
simple("barraTransf", "Barra de las horquillas de la transferencia", [["z", "aceroPulido", 0.7, 18]], S, ("Barra de acero.", "Guía las dos horquillas.", "Va arriba de los engranes."), ["transfDel"], pos=(3, 7, -92))
for k, nom, z, m in (("Rango", "alta y baja", -90, "manguitoRango"), ("Modo", "4x4", -92.8, "manguitoModo")):
    armada(f"horq{k}", f"Horquilla de {nom}", "jpHorquilla", S, ("Pieza de aluminio con puntas de plástico.", "Empuja el manguito al mover la palanca.", "Corre sobre su barra."), [m, "barraTransf"], pos=(0, 0, z), tipo="horquillaTransf", cantidad=2)
simple("bombaTransf", "Bomba de aceite de la transferencia", [["torno", "fundicionClara", [[1.9, -101.6], [4.6, -101.6], [4.6, -103], [1.9, -103], [1.9, -101.6]]], ["caja", "fundicionClara", [2, 5, 1.2], [0, -5, -102.3], 0.3]], S, ("Bomba delgada alrededor del eje.", "Lleva aceite a los engranes y la cadena.", "Va detrás del engrane motriz."), ["pinonCadena"])
simple("imanTransf", "Imán de la transferencia", [["caja", "negroMate", [4, 1, 2], [0, 0, 0], 0.2]], S, ("Imán de cerámica.", "Atrapa el polvo de metal del aceite.", "Va en el fondo."), ["transfDel"], pos=(10, -12.4, -90))
armada("transfTras", "Mitad trasera de la transferencia", "jpTransfTras", S, ("Carcasa de aluminio.", "Cierra la transferencia y sostiene los ejes por detrás.", "Va atornillada a la mitad delantera."), ["cadenaTransf", "bombaTransf", "horqModo", "horqRango"], sujeta="11 pernos", mira=(-1, 0.4, -0.7),
       tapa=["ejeSolar", "coronaBaja", "portaSatelites", "ejeSalidaTransf", "manguitoRango", "pinonCadena", "cuboModo", "anilloModo", "manguitoModo", "ejeSalidaDel", "pinonConducido", "cadenaTransf", "rodSolar", "rodSalidaT", "rodSalDel1", "rodSalDel2", "barraTransf", "horqRango", "horqModo", "bombaTransf", "imanTransf"])
armada("retenTransfTras", "Retén de la salida trasera", "reten", S, (*RETEN, "Va en la salida trasera."), ["transfTras"], args=(3.75, 2.55, 0.8), pos=(0, 0, -109.8), giro=(0, 180, 0))
armada("retenTransfDel", "Retén de la salida delantera", "reten", S, (*RETEN, "Va en la salida delantera."), ["transfDel", "ejeSalidaDel"], args=(3.55, 2.55, 0.8), pos=(*SAL, -78))
armada("bridaTransfTras", "Brida de salida trasera", "jpBridaYugo", S, ("Plato de acero con cuatro pernos.", "Une la transferencia con el cardán trasero.", "Va en la punta del eje."), ["retenTransfTras"], pos=(0, 0, -112), giro=(0, 180, 0), sujeta="1 tuerca", mira=DEBAJO)
armada("bridaTransfDel", "Brida de salida delantera", "jpBridaYugo", S, ("Plato de acero con cuatro pernos.", "Une la transferencia con el cardán delantero.", "Va en la punta del eje."), ["retenTransfDel"], pos=(*SAL, -75.4), sujeta="1 tuerca", mira=IZQUIERDA)
simple("switchTransf", "Interruptor de rango", [["y", "zinc", 1, 1.4, [0, 0, 0], 1, 6], ["y", "negro", 0.8, 3, [0, 2, 0]]], S, ("Sensor de posición.", "Enciende el testigo de 4WD en el tablero.", "Va arriba de la transferencia."), ["transfDel"], pos=(5, 10.4, -87), grupos=("transmision", "electrico"))
simple("taponesTransf", "Tapones de aceite de la transferencia", [["z", "zinc", 1.4, 1, [0, 4, 0], 1.4, 6], ["z", "zinc", 1.4, 1, [0, -4.4, 0], 1.4, 6]], S, ("Dos tornillos con empaque.", "Uno llena y el otro vacía el aceite.", "Van por detrás."), ["transfTras"], pos=(9, -5, -104.6), cantidad=2, mira=(-1, 0.4, -0.7))
simple("palancaExtTransf", "Palanca exterior de la transferencia", [["caja", "zinc", [1, 9, 2], [0, 2.6, 0], 0.3], ["x", "acero", 0.8, 3, [-1, 0, 0]], ["x", "zinc", 1.2, 1, [0.8, 0, 0], 1.2, 6]], S, ("Brazo de acero.", "Gira el mecanismo que mueve las horquillas.", "Va en el costado izquierdo."), ["transfDel"], pos=(11.8, 5.6, -86), mira=IZQUIERDA)
forma("palancaTransf", "Palanca del 4x4", [["tubo", "cuadro", [[0, 0, 0], [1, 8, 0], [-1, 18, -0.6], [-5, 27, -1]], 0.7], ["caja", "acero", [5, 3, 2], [0, 0, 0], 0.5], ["torno", "negroBrillante", [[0.8, 26.4], [1.6, 27.4], [2, 30], [1.4, 31.8], [0, 32.2]], [-5, 0, -1], "y"]], S,
      ("Palanca con cuatro posiciones: 2H, 4H, N y 4L.", "Conecta las ruedas delanteras y la marcha baja.", "Sale por el piso, a la izquierda de la palanca de cambios."), ["cajaTras"], pos=(38, 73, -8), sujeta="2 pernos", grupos=("transmision", "interior"))
forma("varillaTransf", "Varilla de la palanca del 4x4", [["tubo", "zinc", [[37, 71.6, -9.6], [32, 70, -12], [23, 70.4, -13.4]], 0.5]], S, ("Varilla ajustable.", "Une la palanca con la transferencia.", "Va por debajo del piso."), ["palancaTransf", "palancaExtTransf"], grupos="transmision", mira=IZQUIERDA)

# ---------- Cardanes ----------
S = "Ejes cardán"
G = {"grupos": ("transmision", "chasis"), "mira": DEBAJO}


def cardan(clave, nombre, a, b, r, info, apoyos, v=_VEHICULO):
    """Va del punto a (adelante) al punto b (atras), en [x, y, z]."""
    dx, dy, dz = (b[i] - a[i] for i in range(3))
    v.pieza(clave, nombre, "sfCardan", S, info, apoyos, args=(round(hypot(dx, dy, dz), 1), r, [1, 1]), pos=a, giro=(0, round(degrees(atan2(dz, -dx)), 2), round(degrees(atan2(-dy, -dx)), 2)), sujeta="4 pernos en cada punta", **G)


ACERO = "Tubo de acero con una cruceta en cada punta."
cardan("cardanDel", "Cardán delantero", (101, 41, -23), (33.5, 51.8, -17), 2.6, (ACERO, "Lleva el giro de la transferencia al eje delantero.", "Va por el lado izquierdo, junto a la caja."), ["bridaTransfDel"])
cardan("cardanTras", "Cardán trasero", (-5, 58, 0), (-101, 42.6, 0), 3.2, (ACERO, "Lleva el giro de la transferencia al eje trasero.", "Va por el centro."), ["bridaTransfTras"])


# ---------- Ejes rigidos ----------
def eje(v, k, donde, dana, x, zc, dr, R, corona, relacion, largo, rt, frontal):
    """Eje rigido completo. v: el vehiculo al que se agrega."""
    pieza, forma = v.pieza, v.forma
    S = f"Eje {donde} {dana}"
    base = (x, 40, 0)
    D = {"grupos": ("transmision", "chasis"), "mira": DEBAJO}
    I = {"grupos": "transmision", "mira": (-dr, 0.5, 0.6)}
    r = R / 13.5
    c, p = (x, 40, zc), lambda d: (round(x + dr * d, 2), 40, zc)
    pieza(f"carcasaEje{k}", f"Carcasa del eje {donde}", "jpCarcasaEje", S, ("Carcasa de hierro con dos tubos de acero.", f"Sostiene las ruedas {donde[:-1]}as y contiene el diferencial.", "Va de rueda a rueda, colgada de los brazos de la suspensión."), ["chasis"], args=(zc, dr, R, rt, largo, frontal), pos=base, numero=2, **D)
    pieza(f"pinon{k}", f"Piñón del diferencial {donde}", "jpPinon", S, ("Engrane cónico con su eje.", "Recibe el giro del cardán y mueve la corona.", "Va en la nariz de la carcasa."), [f"carcasaEje{k}"], args=(11, 3.3 * r, 19 - 6 * r), pos=p(6 * r), giro=(0, 90 * dr, 0), numero=5, **I)
    for i, (d, re, n) in enumerate(((11, 4.4, "interior"), (16.6, 3.55, "exterior"))):
        forma(f"rodPinon{k}{i + 1}", f"Rodamiento {n} del piñón {donde}", [["rodamiento", "acero", re, 2 if not i else 1.65, -0.9, 0.9]], S, (*ROD, "Va en el eje del piñón."), [f"pinon{k}"], pos=p(d), giro=(0, 90, 0), numero=5, **I)
    pieza(f"retenPinon{k}", f"Retén del piñón {donde}", "reten", S, (*RETEN, "Va detrás de la brida."), [f"rodPinon{k}2"], args=(3.55, 1.7, 0.8), pos=p(17.8), giro=(0, 90 * dr, 0), numero=5, **I)
    pieza(f"bridaPinon{k}", f"Brida del diferencial {donde}", "jpBridaYugo", S, ("Plato de acero.", "Recibe el cardán.", "Va en la punta del piñón."), [f"retenPinon{k}"], pos=p(19.4), giro=(0, 90 * dr, 0), sujeta="1 tuerca", **I)
    pieza(f"cajaDif{k}", f"Caja de satélites {'delantera' if frontal else 'trasera'}", "jpCajaDif", S, ("Caja de hierro.", "Gira con la corona y lleva los satélites.", "Va al centro del diferencial."), [f"carcasaEje{k}"], args=(5.4 * r,), pos=c, numero=4, **I)
    pieza(f"corona{k}", f"Corona {'delantera' if frontal else 'trasera'}", "sfConico", S, (f"Engrane cónico grande de {corona} mm.", f"Con el piñón da una reducción de {relacion}:1.", "Va atornillada a la caja de satélites."), [f"cajaDif{k}", f"pinon{k}"], args=(41, corona / 20, 3 * r, 5.6 * r), pos=(x, 40, round(zc - 3.8 * r, 2)), sujeta="10 pernos", numero=5, **I)
    for i, s in enumerate((-1, 1)):
        pieza(f"planeta{k}{i + 1}", f"Engrane lateral {donde} {i + 1}", "sfConico", S, ("Engrane cónico con estrías.", "Mueve un semieje.", "Va dentro de la caja de satélites."), [f"cajaDif{k}"], args=(14, 3 * r, 1.6, 1.6), pos=(x, 40, round(zc + s * 3.3 * r, 2)), giro=(0, 0 if s < 0 else 180, 0), tipo=f"planeta{k}", cantidad=2, numero=6, **I)
        pieza(f"satelite{k}{i + 1}", f"Satélite {donde} {i + 1}", "sfConico", S, ("Engrane cónico pequeño.", "Permite que una rueda gire más que la otra en las curvas.", "Va entre los engranes laterales."), [f"cajaDif{k}"], args=(10, 2.1 * r, 1.4, 0.8), pos=(x, round(40 + s * 3.4 * r, 2), zc), giro=(-90 if s < 0 else 90, 0, 0), tipo=f"satelite{k}", cantidad=2, numero=6, **I)
        forma(f"rodDif{k}{i + 1}", f"Rodamiento lateral {donde} {i + 1}", [["rodamiento", "acero", 4.7 * r, 3.05, -0.9, 0.9]], S, (*ROD, "Va en un extremo de la caja de satélites."), [f"cajaDif{k}"], pos=(x, 40, round(zc + s * 8.4 * r, 2)), tipo=f"rodDif{k}", cantidad=2, **I)
    forma(f"pasador{k}", f"Pasador de los satélites {donde}s", [["y", "aceroPulido", 0.78, round(10.4 * r, 1)]], S, ("Barra de acero.", "Sostiene los satélites.", "Atraviesa la caja."), [f"satelite{k}1", f"satelite{k}2"], pos=c, numero=6, sujeta="1 seguro", **I)
    pieza(f"tapaEje{k}", f"Tapa del diferencial {donde}", "jpTapaEje", S, ("Tapa de acero estampado.", "Cierra la carcasa. Se quita para cambiar el aceite.", f"Va por {'delante' if frontal else 'detrás'}."), [f"carcasaEje{k}", f"corona{k}"], args=(R, dr), pos=c, sujeta="10 pernos", numero=3,
          tapa=[f"{n}{k}{i}" for n in ("cajaDif", "corona", "pasador", "pinon", "rodPinon", "planeta", "satelite", "rodDif") for i in ("", 1, 2)], **D)
    forma(f"respiradero{k}", f"Respiradero del eje {donde}", [["y", "zinc", 0.6, 1.6], ["tubo", "hule", [[0, 0.6, 0], [0, 5, 0], [6 * dr, 14, 0], [10 * dr, 18, 2]], 0.4]], S, ("Manguera delgada con válvula.", "Deja salir la presión sin que entre agua al vadear ríos.", "Va sobre el tubo del eje."), [f"carcasaEje{k}"], pos=(x, 40 + rt + 0.6, 14), **D)


eje(_VEHICULO, "Del", "delantero", "Dana 30", 121.15, -23, -1, 12, 181, 3.21, 56, 3.2, True)
eje(_VEHICULO, "Tras", "trasero", "Dana 44", -121.15, 0, 1, 13.5, 216, 3.21, 66, 3.5, False)
S = "Eje delantero Dana 30"
A = {"grupos": ("transmision", "chasis")}
for suf, s, lado, z0, mira in (("Der", 1, "derecho", -19, DERECHA), ("Izq", -1, "izquierdo", -27, IZQUIERDA)):
    E = {**A, "mira": mira}
    pieza(f"semiejeDel{suf}", f"Semieje delantero {lado}", "jpSemieje", S, ("Barra de acero con estrías y horquilla.", "Lleva el giro del diferencial a la cruceta.", "Va dentro del tubo del eje."), ["planetaDel1", "planetaDel2"], args=(z0, s * 55, True), pos=(121.15, 40, 0), numero=7, **E)
    pieza(f"crucetaEje{suf}", f"Cruceta del semieje {lado}", "jpCruceta", S, ("Cruz de acero con cuatro copas de agujas.", "Deja que la rueda gire a los lados sin dejar de empujar.", "Une el semieje con la punta."), [f"semiejeDel{suf}"], pos=(121.15, 40, s * 60.5), sujeta="4 seguros", tipo="crucetaEje", cantidad=2, numero=9, **E)
    pieza(f"puntaEje{suf}", f"Punta de eje delantera {'derecha' if s > 0 else 'izquierda'}", "jpPuntaEje", S, ("Eje corto con horquilla y estrías.", "Entra en la maza y mueve la rueda.", "Va en la parte de afuera de la cruceta."), [f"crucetaEje{suf}"], args=(s,), pos=(121.15, 40, 0), numero=8, **E)
    forma(f"retenEjeDel{suf}", f"Retén interior del semieje {lado}", [["torno", "acero", tubo(2.55, 1.6, -0.5, 0.5)], ["aro", "hule", 1.7, 0.15]], S, (*RETEN, "Va donde el tubo entra al diferencial."), [f"semiejeDel{suf}"], pos=(121.15, 40, -23 + s * 14), tipo="retenEjeDel", cantidad=2, numero=12, **E)
S = "Eje trasero Dana 44"
for suf, s, lado, mira in (("Der", 1, "derecho", DERECHA), ("Izq", -1, "izquierdo", IZQUIERDA)):
    E = {**A, "mira": mira}
    pieza(f"semiejeTras{suf}", f"Semieje trasero {lado}", "jpSemiejeTras", S, ("Barra de acero con brida y cinco espárragos.", "Lleva el giro a la rueda y también carga el peso.", "Va dentro del tubo; la rueda se atornilla a su brida."), ["planetaTras1", "planetaTras2"], args=(s,), pos=(-121.15, 40, 0), sujeta="4 tuercas en la placa", **E)
    for clave, nom, fig, z, info in (("rodSemieje", "Rodamiento", [["rodamiento", "acero", 3.9, 1.8, -1, 1]], 68.4, (*ROD, "Va en la punta del tubo.")),
                                     ("retenSemieje", "Retén", [["torno", "acero", tubo(3.9, 1.9, -0.4, 0.4)], ["aro", "hule", 2, 0.16]], 66.8, (*RETEN, "Va junto al rodamiento.")),
                                     ("placaSemieje", "Placa de retención", [["perfil", "zinc", [[-6, -5.5], [6, -5.5], [6, 5.5], [-6, 5.5]], -0.3, 0.3, 2, [[0, 0, 3.3]]], ["pernos", "zinc", 4, 6.2, 0.3, "+z", 0.5]], 70, ("Placa de acero.", "Sujeta el rodamiento para que el semieje no se salga.", "Va atornillada a la punta de la carcasa."))):
        forma(f"{clave}{suf}", f"{nom} del semieje trasero {lado}", fig, S, info, [f"semiejeTras{suf}"], pos=(-121.15, 40, s * z), giro=(0, 0 if s > 0 else 180, 0), tipo=clave, cantidad=2, **E)
