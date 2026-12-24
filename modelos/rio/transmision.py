"""Caja manual de 6 velocidades, embrague, diferencial y semiejes."""
from math import atan2, cos, degrees, sin

from ._rio import ARRIBA, DEBAJO, DERECHA, IZQUIERDA, forma, pieza

M = {"grupos": "transmision", "marco": "kMotor"}
ENT, SAL, DIF = (0, 0), (-7.2, -2.6), (-18, -10)
IDLER = (4.4, -4.6)


def caja(clave, nombre, dibujo, info, apoyos=(), seccion="Caja manual", **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, info, apoyos=(), seccion="Caja manual", **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


ROD = ("Rodamiento de acero.", "Sostiene el eje y lo deja girar casi sin fricción.")
# ---------- Embrague ----------
S = "Embrague"
caja("discoEmbrague", "Disco de embrague", "krDiscoEmbrague", ("Disco con material de fricción por los dos lados y cuatro resortes.", "Une el motor con la caja. Al pisar el pedal queda libre.", "Va entre el volante y el plato."), ["volanteMotor"], S)
caja("platoEmbrague", "Plato de presión", "krPlatoPresion", ("Tapa de acero con un resorte de láminas.", "Aprieta el disco contra el volante.", "Va atornillado al volante de inercia."), ["discoEmbrague"], S, sujeta="6 pernos", tapa=["discoEmbrague"])
caja("campana", "Carcasa del embrague", "krCampana", ("Carcasa de aluminio en forma de campana.", "Une la caja con el motor y aloja el embrague.", "Va atornillada al lado izquierdo del motor."), ["bloque", "platoEmbrague"], S, sujeta="17 pernos", mira=IZQUIERDA, tapa=["platoEmbrague"])
caja("collarin", "Collarín", "krCollarin", ("Rodamiento que se desliza.", "Empuja las láminas del plato cuando se pisa el pedal.", "Va sobre el eje de entrada."), ["platoEmbrague", "campana"], S, tapa=())
caja("horquillaEmb", "Horquilla del embrague", "krHorquillaEmb", ("Palanca de acero.", "Mueve el collarín.", "Sale por arriba de la campana."), ["collarin"], S)
simple("fulcroEmb", "Pivote de la horquilla", [["z", "zinc", 0.5, 1.6], ["z", "aceroPulido", 0.62, 0.7, [0, 0, 1]]], ("Perno con punta de bola.", "Es el punto de apoyo de la horquilla.", "Va dentro de la campana."), ["campana"], S, pos=(0, 8, -29.9))
simple("fuelleEmb", "Guardapolvo de la horquilla", [["fuelle", "hule", 2.4, 1.6, 3, 3, "y"]], ("Fuelle de hule.", "Evita que entre polvo a la campana.", "Va donde sale la horquilla."), ["horquillaEmb"], S, pos=(0, 16, -28.4))
simple("cilindroEmb", "Cilindro esclavo del embrague", [["z", "fundicionClara", 1.5, 8], ["z", "aceroPulido", 0.45, 4, [0, 0, 5]], ["fuelle", "hule", 1.4, 0.6, 2.4, 3], ["caja", "fundicionClara", [6.4, 1.2, 2.4], [0, -1, -1.6], 0.4], ["y", "zinc", 0.4, 1.6, [0, 1.8, -3]]], ("Cilindro hidráulico pequeño.", "Empuja la horquilla cuando se pisa el pedal.", "Va arriba de la caja."), ["horquillaEmb", "cajaMt"], S, pos=(0, 17.6, -35.4), sujeta="2 pernos", mira=ARRIBA)

# ---------- Carcasa ----------
S = "Caja manual"
TODO = []


def interna(clave, *resto, **o):
    TODO.append(clave)
    (simple if isinstance(resto[1], list) else caja)(clave, *resto, **o)


interna("rodEntrada1", "Rodamiento del eje de entrada, lado del motor", [["rodamiento", "acero", 3.4, 1.2, -1, 1]], (*ROD, "Va en la campana."), ["campana"], pos=(*ENT, -32.4))
interna("ejeEntrada", "Eje de entrada", "krEjeEntrada", ("Eje con estrías y tres engranes tallados: primera, reversa y segunda.", "Recibe el giro del disco de embrague.", "Va en línea con el cigüeñal."), ["rodEntrada1", "collarin"])
interna("retenEntrada", "Retén del eje de entrada", "reten", ("Aro de hule con labio.", "Evita que el aceite llegue al embrague.", "Va en la campana."), ["ejeEntrada"], args=(2.6, 1.2, 0.7), pos=(0, 0, -30.2))
interna("rodSalida1", "Rodamiento del eje de salida, lado del motor", [["rodamiento", "acero", 3.3, 1.5, -0.8, 0.8]], (*ROD, "Va en la campana."), ["campana"], pos=(*SAL, -30.6))
interna("ejeSalida", "Eje de salida", "krEjeSalida", ("Eje paralelo con el piñón que mueve el diferencial.", "Recibe la fuerza de la marcha elegida.", "Va detrás y debajo del eje de entrada."), ["rodSalida1", "ejeEntrada"])
CONJ = (("12", SAL, -37.1, "ejeSalida"), ("34", ENT, -43.1, "ejeEntrada"), ("56", ENT, -48.9, "ejeEntrada"))
#  marcha, dientes y radio en el eje de entrada y en el de salida, z, cual gira libre
MARCHAS = ((1, 0, 47, 5.99, -34.4, "sal", 1), (2, 0, 41, 5.06, -38.4, "sal", -1), (3, 27, 34, 3.35, -40.6, "ent", 1), (4, 31, 32, 3.76, -44.2, "ent", -1), (5, 35, 29, 4.16, -46.4, "ent", 1), (6, 38, 27, 4.49, -50, "ent", -1))
NOMBRE = ("", "primera", "segunda", "tercera", "cuarta", "quinta", "sexta")
RELACION = ("", "3.615", "1.955", "1.286", "1.036", "0.839", "0.703")
for m, ne, ns, re, z, libre, cono in MARCHAS:
    rs = re if m < 3 else round(7.65 - re, 2)
    eje, marco = ("ejeSalida", SAL) if libre == "sal" else ("ejeEntrada", ENT)
    if m > 2:
        interna(f"fijo{m}", f"Engrane fijo de {NOMBRE[m]}", "krEngrane", ("Rueda dentada de dientes inclinados.", "Gira siempre con el eje de salida.", f"Trabaja con el engrane libre de {NOMBRE[m]}."), ["ejeSalida"], args=(ns, rs, 1.5, 1.8, 0), pos=(*SAL, z))
    if m > 1 and m != 3:
        interna(f"manguito{m}", f"Casquillo del engrane de {NOMBRE[m]}", [["torno", "aceroPulido", [[1.5, -0.7], [1.72, -0.7], [1.72, 0.7], [1.5, 0.7], [1.5, -0.7]]]], ("Tubo de acero pulido.", "Deja girar libre al engrane sobre su eje.", "Va dentro del engrane."), [eje], pos=(*marco, z - 0.75))
    interna(f"engrane{m}", f"Engrane de {NOMBRE[m]}", "krEngrane", ("Rueda dentada con un cono y dientes de enganche a un lado.", f"Da la {m}.ª marcha, con relación {RELACION[m]} a 1.", f"Gira libre sobre el eje de {'salida' if libre == 'sal' else 'entrada'} hasta que se elige la marcha."),
            [eje] + ([f"manguito{m}"] if m > 1 and m != 3 else []) + ([f"fijo{m}"] if m > 2 else []), args=(ns if libre == "sal" else ne, rs if libre == "sal" else re, 1.5, 1.78 if libre == "sal" else 1.72, cono), pos=(*marco, z))
for par, marco, z, eje in CONJ:
    a, b = int(par[0]), int(par[1])
    interna(f"cubo{par}", f"Cubo sincronizador {a}-{b}", "krCubo", ("Aro con estrías por dentro y por fuera.", "Une el manguito con el eje.", f"Va entre los engranes de {NOMBRE[a]} y {NOMBRE[b]}."), [eje, f"engrane{a}"], pos=(*marco, z), tipo="cubo", cantidad=3)
    for i in range(3):
        g = i * 2.094 + 0.5
        interna(f"chaveta{par}{i + 1}", f"Chaveta sincronizadora {a}-{b}, {i + 1}", [["caja", "acero", [0.5, 0.5, 1.2], [0, 0, 0], 0.1], ["caja", "acero", [0.2, 0.3, 0.5], [0.3, 0, 0], 0.05]], ("Pieza pequeña con resorte.", "Empuja el anillo sincronizador antes de que entre la marcha.", "Va en una ranura del cubo."), [f"cubo{par}"], pos=(marco[0] + 2.75 * cos(g), marco[1] + 2.75 * sin(g), z), giro=(0, 0, degrees(g)), tipo="chaveta", cantidad=9)
    for m, s in ((a, 1), (b, -1)):
        interna(f"anillo{m}", f"Anillo sincronizador de {NOMBRE[m]}", "krAnilloSinc", ("Anillo de latón" + (" de tres conos." if m < 3 else "."), "Iguala la velocidad de las piezas para que la marcha entre sin ruido.", f"Va contra el cono del engrane de {NOMBRE[m]}."), [f"engrane{m}", f"cubo{par}"], args=(3 if m < 3 else 1,), pos=(*marco, z + s * 0.8), giro=(0, 0 if s < 0 else 180, 0), tipo="anilloTriple" if m < 3 else "anilloSinc", cantidad=2 if m < 3 else 4)
    interna(f"manguitoSinc{par}", f"Manguito {a}-{b}", "krManguito", ("Aro que se desliza con una ranura para la horquilla.", f"Engancha la {a}.ª o la {b}.ª marcha.", "Rodea el cubo sincronizador."), [f"cubo{par}", f"anillo{a}", f"anillo{b}"], pos=(*marco, z), tipo="manguitoSinc", cantidad=3, tapa=[f"cubo{par}"] + [f"chaveta{par}{i}" for i in (1, 2, 3)])
interna("ejeReversa", "Eje de reversa", [["z", "aceroPulido", 0.8, 18]], ("Barra de acero.", "Sostiene el engrane intermedio de reversa.", "Va al lado del eje de entrada."), ["campana"], pos=(*IDLER, -40))
interna("engraneReversa", "Engrane intermedio de reversa", "krEngrane", ("Rueda dentada que se desliza.", "Al ponerse en medio, cambia el sentido de giro y el auto retrocede.", "Va en el eje de reversa."), ["ejeReversa"], args=(27, 3.3, 1.2, 0.85, 0), pos=(*IDLER, -44.6))
for i, (clave, eje, r, ri) in enumerate((("rodEntrada2", ENT, 3.7, 1.1), ("rodSalida2", SAL, 3.7, 1.2))):
    interna(clave, f"Rodamiento del eje de {'entrada' if i == 0 else 'salida'}, lado izquierdo", [["rodamiento", "acero", r, ri, -0.8, 0.8]], (*ROD, "Va en la carcasa de la caja."), ["ejeEntrada" if i == 0 else "ejeSalida", "engrane6"], pos=(*eje, -52.4), tapa=())
# ---------- Diferencial ----------
S = "Diferencial"
interna("cajaDif", "Caja del diferencial", "sfCajaDif", ("Caja de hierro.", "Contiene los engranes que reparten el giro entre las dos ruedas.", "Va en la parte trasera de la caja."), ["campana"], S, args=(5.2,), pos=(*DIF, -34.8), mira=IZQUIERDA)
interna("coronaDif", "Corona del diferencial", "krCorona", ("Rueda dentada grande.", "Reduce la velocidad 4.059 veces y multiplica la fuerza.", "Va atornillada a la caja del diferencial."), ["cajaDif", "ejeSalida"], S, pos=(*DIF, -31.6), sujeta="8 pernos")
for i, z in enumerate((-27.4, -42.6)):
    interna(f"rodDif{i + 1}", f"Rodamiento del diferencial {i + 1}", [["rodamiento", "acero", 4.6, 3.25, -0.9, 0.9]], (*ROD, "Va en un extremo de la caja del diferencial."), ["cajaDif"], S, pos=(*DIF, z), tipo="rodDif", cantidad=2)
for i, (z, g) in enumerate(((-37.6, 0), (-31.8, 180))):
    interna(f"planetaDif{i + 1}", f"Engrane lateral del diferencial {i + 1}", "sfConico", ("Engrane cónico.", "Mueve un semieje.", "Va dentro de la caja del diferencial."), ["cajaDif"], S, args=(14, 3.2, 1.6, 1.2), pos=(*DIF, z), giro=(0, g, 0), tipo="planetaDif", cantidad=2)
    interna(f"sateliteDif{i + 1}", f"Satélite del diferencial {i + 1}", "sfConico", ("Engrane cónico pequeño.", "Deja que una rueda gire más que la otra en las curvas.", "Va entre los dos engranes laterales."), ["cajaDif"], S, args=(10, 2.1, 1.4, 0.7), pos=(DIF[0], DIF[1] + (3.3 if i else -3.3), -34.7), giro=(90 if i else -90, 0, 0), tipo="sateliteDif", cantidad=2)
interna("pasadorDif", "Eje de los satélites", [["y", "aceroPulido", 0.66, 10.4]], ("Barra de acero.", "Sostiene los satélites.", "Atraviesa la caja del diferencial."), ["sateliteDif1", "sateliteDif2"], S, pos=(*DIF, -34.7))
interna("engraneVel", "Engrane del velocímetro", [["engrane", "blanco", 24, 3.9, -0.6, 0.6, 3.3, 0.3]], ("Rueda dentada de plástico.", "Su giro indica la velocidad del auto.", "Va en la caja del diferencial."), ["cajaDif"], S, pos=(*DIF, -40.6))

# ---------- Mando interno ----------
S = "Mando de los cambios"
for par, marco, z, ap in CONJ:
    alto = {"12": 9.6, "34": 7.2, "56": 7.2}[par]
    an = {"12": 0, "34": -3, "56": -1}[par] if par != "12" else 0
    interna(f"horquilla{par}", f"Horquilla de {NOMBRE[int(par[0])]} y {NOMBRE[int(par[1])]}", "krHorquilla", ("Horquilla de aluminio.", "Mueve el manguito para enganchar la marcha.", "Va en la ranura del manguito."), [f"manguitoSinc{par}"], S, args=(alto, an), pos=(*marco, z))
    interna(f"barra{par}", f"Barra de la horquilla {par[0]}-{par[1]}", "krBarraCambio", ("Barra de acero con ranuras.", "Guía la horquilla y se traba en cada posición.", "Va a lo largo de la caja."), [f"horquilla{par}"], S, args=(19,), pos=(marco[0] + an, marco[1] + alto, -42.6))
interna("palancaReversa", "Palanca de reversa", [["caja", "zinc", [1.4, 8, 0.8], [0, 0, 0], 0.3], ["y", "aceroPulido", 0.5, 2, [0, -4, 0.6]], ["z", "aceroPulido", 0.6, 1.6, [0, 3, 0]]], ("Palanca de acero.", "Desliza el engrane de reversa.", "Va junto al engrane de reversa."), ["engraneReversa"], S, pos=(5.6, 1.6, -46.4), giro=(0, 0, 8), sujeta="2 pernos")
interna("imanCaja", "Imán de la caja", [["caja", "negroMate", [3, 0.6, 3], [0, 0, 0], 0.1]], ("Imán plano.", "Atrapa las partículas de metal que sueltan los engranes.", "Va en el fondo de la carcasa."), ["campana"], S, pos=(-18, -20.4, -38))
S = "Caja manual"
for i, p in enumerate(((-3, 8.4, -40), (-11.4, 4.2, -40), (-22, -0.6, -38))):
    interna(f"guiaAceite{i + 1}", f"Guía de aceite {i + 1}", [["caja", "plastico", [4, 0.3, 9], [0, 0, 0], 0.1], ["caja", "plastico", [0.3, 1, 9], [-1.9, 0.4, 0], 0.05]], ("Canal de plástico.", "Lleva el aceite que salpican los engranes a los rodamientos.", "Va pegada a la carcasa por dentro."), ["campana"], pos=p)
FIN = [c for c in TODO if c.startswith(("rod", "horquilla", "barra", "engrane", "fijo", "corona", "planeta", "pasador", "palanca", "iman", "guia"))]
caja("cajaMt", "Carcasa de la caja manual", "krCajaMt", ("Carcasa de aluminio con nervios.", "Contiene los engranes y el aceite.", "Va detrás de la campana, hacia la izquierda."), ["campana", *FIN], sujeta="pernos", mira=IZQUIERDA, tapa=TODO)
caja("retenedorRod", "Retenedor de los rodamientos", "krRetenedor", ("Placa de acero.", "Impide que los ejes se corran.", "Va contra la carcasa, detrás de los rodamientos."), ["cajaMt"], sujeta="3 pernos")
for clave, eje, r in (("tuercaEntrada", ENT, 1.1), ("tuercaSalida", SAL, 1.2)):
    simple(clave, f"Tuerca del eje de {'entrada' if eje == ENT else 'salida'}", [["z", "zinc", 1.9, 1, [0, 0, 0], 1.9, 6], ["z", "aceroPulido", r, 0.3, [0, 0, -0.6]]], ("Tuerca con seguro.", "Aprieta los engranes en su eje.", "Va en la punta del eje."), ["retenedorRod"], pos=(*eje, -54.6))
caja("tapaMt", "Tapa trasera de la caja", "krTapaMt", ("Tapa de aluminio.", "Cierra la caja por la izquierda.", "Va en el extremo de la carcasa."), ["retenedorRod", "tuercaEntrada", "tuercaSalida"], sujeta="8 pernos", mira=IZQUIERDA, tapa=["retenedorRod", "tuercaEntrada", "tuercaSalida"])
S = "Mando de los cambios"
caja("ejeControl", "Eje de control", "krEjeControl", ("Eje que sube, baja y gira.", "Elige la horquilla y la mueve.", "Va arriba de la caja."), ["cajaMt"], S, pos=(-3, 10.4, -41), sujeta="pernos")
caja("palancaSelector", "Palanca selectora con contrapeso", "krPalancaSelector", ("Palanca doble con un peso.", "Recibe los dos cables de la palanca de la cabina. El peso suaviza el cambio.", "Va en la punta del eje de control."), ["ejeControl"], S, pos=(-3, 15.4, -41), sujeta="1 pasador")
simple("soporteCables", "Soporte de los cables de cambios", [["caja", "zinc", [15, 0.5, 5], [0, 0, 0], 0.1], ["caja", "zinc", [0.5, 6, 5], [-7.4, 3, 0], 0.1], ["perno", "zinc", [-3, 0.2, 0], "+y", 0.45], ["perno", "zinc", [4, 0.2, 0], "+y", 0.45]], ("Lámina doblada.", "Sujeta las fundas de los cables.", "Va arriba de la caja."), ["cajaMt"], S, pos=(-10, 11, -35), sujeta="3 pernos")
for i, x in enumerate((-1, -5, -9)):
    simple(f"resorteBola{i + 1}", f"Seguro de posición {i + 1}", [["resorte", "acero", 0.4, 0, 2, 6, 0.09], ["y", "zinc", 0.7, 0.8, [0, 2.4, 0], 0.7, 6], ["y", "aceroPulido", 0.4, 0.5, [0, -0.2, 0], 0.2]], ("Resorte con bola y tapón.", "Hace el «clic» que se siente al meter la marcha.", "Va en la carcasa, contra una barra."), ["cajaMt"], S, pos=(x, 9.6 - max(0, -6 - x) * 0.6, -48.6), tipo="resorteBola", cantidad=3)
simple("interruptorReversa", "Interruptor de luz de reversa", [["x", "zinc", 1, 1.6, [0, 0, 0], 1, 6], ["x", "negro", 1, 2.6, [2, 0, 0]], ["x", "acero", 0.4, 1, [-1.2, 0, 0]]], ("Interruptor de botón.", "Enciende las luces de reversa.", "Va en la carcasa."), ["cajaMt"], S, pos=(9.8, 3, -44), grupos=("transmision", "electrico"))
simple("respiradero", "Respiradero de la caja", [["y", "acero", 0.6, 2], ["y", "hule", 1, 1.4, [0, 1.4, 0]]], ("Tubo con tapa de hule.", "Deja salir la presión del aire.", "Va arriba de la caja."), ["cajaMt"], pos=(3, 10.6, -37))
for i, (y, nom) in enumerate(((-19.6, "drenaje"), (-7, "llenado"))):
    simple(f"taponCaja{i + 1}", f"Tapón de {nom} de la caja", [["x", "zinc", 1.3, 0.3], ["x", "zinc", 0.9, 1, [-0.6, 0, 0], 0.9, 6]], ("Tornillo con imán y empaque.", "Permite cambiar el aceite de la caja.", "Va en la parte trasera de la carcasa."), ["cajaMt"], pos=(-26.4 if i == 0 else -29.6, y + (2 if i == 0 else 0), -38), tipo="taponCaja", cantidad=2)
caja("soporteCaja", "Base del soporte de la caja", "krSoporteCaja", ("Soporte de hierro.", "Une la caja con el soporte de hule de la carrocería.", "Va arriba de la caja."), ["cajaMt"], sujeta="pernos", pos=(-3, 0, -1))
for i, (z, g) in enumerate(((-25.6, 0), (-46, 180))):
    caja(f"retenDif{i + 1}", f"Retén del semieje {'derecho' if i == 0 else 'izquierdo'}", "reten", ("Aro de hule con labio.", "Evita que el aceite salga por el semieje.", "Va donde el semieje entra a la caja."), ["cajaMt"], "Diferencial", args=(4.6, 2.2, 0.8), pos=(*DIF, z), giro=(0, g, 0), tipo="retenDif", cantidad=2)

# ---------- Semiejes ----------
S = "Semiejes"
X0, Y0, XR = 124, 31, 128.5
for suf, s, zi in (("Der", 1, -10.6), ("Izq", -1, 33)):  # zi: lugar de la junta interior, medido hacia su lado
    lado = "derecho" if s > 0 else "izquierdo"
    ext = 63.6
    a = atan2(XR - X0, ext - zi)
    g = (0, degrees(a) if s > 0 else 180 - degrees(a), 0)
    largo = (ext - zi) / cos(a)

    def en(u):
        return (round(X0 + u * sin(a), 2), Y0, round(s * (zi + u * cos(a)), 2))
    base = {"grupos": ("transmision", "chasis"), "mira": DERECHA if s > 0 else IZQUIERDA, "giro": g}
    pieza(f"juntaInt{suf}", f"Junta interior del semieje {lado}", "sfJuntaInt", S, ("Copa de acero con tres canales.", "Transmite el giro y deja que el semieje se acorte.", "Entra en el diferencial."), ["cajaMt", f"retenDif{1 if s > 0 else 2}"], pos=en(0), sujeta="1 seguro elástico", tipo="juntaInt", cantidad=2, **base)
    pieza(f"tripode{suf}", f"Trípode del semieje {lado}", "sfTripode", S, ("Pieza con tres rodillos.", "Corre dentro de la copa interior.", "Va en la punta del semieje."), [f"juntaInt{suf}"], pos=en(8), tipo="tripode", cantidad=2, **base)
    forma(f"barraSemieje{suf}", f"Barra del semieje {lado}", [["z", "aceroPulido", 1.25, round(largo - 6, 1)]], S, ("Barra de acero templado.", "Lleva el giro a la rueda." + (" Es más larga porque la caja va del lado izquierdo." if s > 0 else ""), "Une las dos juntas."), [f"tripode{suf}"], pos=en((8 + largo + 2) / 2), **base)
    pieza(f"fuelleInt{suf}", f"Fuelle interior del semieje {lado}", "sfFuelle", S, ("Fuelle de hule con dos abrazaderas.", "Guarda la grasa y no deja entrar polvo.", "Cubre la junta interior."), [f"barraSemieje{suf}"], args=(4.3, 1.7, 8), pos=en(10), tipo="fuelleInt", cantidad=2, **base)
    if s > 0:
        pieza("amortSemieje", "Amortiguador dinámico del semieje", "krAmortSemieje", S, ("Peso de hule.", "Reduce la vibración de la barra larga.", "Va a la mitad del semieje derecho."), ["barraSemiejeDer"], pos=en(largo * 0.58), sujeta="2 abrazaderas", **base)
    fin = {**base, "giro": (0, 0 if s > 0 else 180, 0)}
    pieza(f"juntaExt{suf}", f"Junta exterior del semieje {lado}", "sfJuntaExt", S, ("Junta de seis bolas con punta estriada.", "Transmite el giro aunque la rueda se mueva o doble.", "Entra en la maza de la rueda."), [f"barraSemieje{suf}"], pos=(XR, Y0, s * ext), tipo="juntaExt", cantidad=2, **fin)
    pieza(f"fuelleExt{suf}", f"Fuelle exterior del semieje {lado}", "sfFuelle", S, ("Fuelle de hule con dos abrazaderas.", "Guarda la grasa y no deja entrar polvo.", "Cubre la junta exterior."), [f"juntaExt{suf}"], args=(4.4, 1.7, 8), pos=(XR, Y0, s * (ext + 0.6)), tipo="fuelleExt", cantidad=2, **{**base, "giro": (0, 180 + degrees(a) if s > 0 else -degrees(a), 0)})
    forma(f"tuercaSemieje{suf}", f"Tuerca del semieje {lado}", [["z", "zinc", 2.1, 1.2, [0, 0, 0], 2.1, 6], ["z", "zinc", 1.8, 0.8, [0, 0, 0.9]], ["z", "zinc", 2.4, 0.3, [0, 0, -0.7]], ["x", "acero", 0.2, 4.4, [0, 0, 0.9]]], S, ("Tuerca de castillo con arandela y pasador.", "Aprieta la maza contra el rodamiento.", "Va al centro de la rueda, detrás de la tapa."), [f"juntaExt{suf}", f"mazaDel{suf}"], pos=(XR, Y0, s * 80), tipo="tuercaSemieje", cantidad=2, sujeta="1 pasador", **fin)
