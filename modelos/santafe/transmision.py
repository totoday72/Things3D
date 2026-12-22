"""Caja automatica de 4 velocidades, transferencia, cardan y diferencial trasero."""
from ._santafe import DEBAJO, DERECHA, IZQUIERDA, forma, par, pieza, varias

T = {"grupos": "transmision"}
M = {"grupos": "transmision", "marco": "sMotor"}
DIF, CONTRA = (-19, -12.5), (-11.3, -0.5)


def caja(clave, nombre, dibujo, info, apoyos=(), seccion="Caja automática", **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, info, apoyos=(), seccion="Caja automática", **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


ROD = ("Rodamiento de acero.", "Sostiene el eje y lo deja girar casi sin fricción.")
caja("campana", "Carcasa del convertidor", "sfCampana", ("Carcasa de aluminio en forma de campana.", "Une la caja con el motor y aloja el convertidor y el diferencial.", "Va atornillada al lado izquierdo del motor."),
     ["bloque"], sujeta="pernos al bloque", mira=IZQUIERDA)
caja("cajaAt", "Carcasa de la caja automática", "sfCajaAt", ("Carcasa de aluminio con nervios.", "Contiene los engranes y embragues.", "Va detrás de la campana, hacia la izquierda."), ["campana"], sujeta="pernos", mira=IZQUIERDA)
caja("convertidor", "Convertidor de par", "sfConvertidor", ("Rosca metálica con turbinas y aceite.", "Pasa la fuerza del motor a la caja sin pedal de embrague y la multiplica al arrancar.", "Va atornillado a la placa flexible."), ["campana", "placaFlexible"], sujeta="3 pernos")
caja("bombaCaja", "Bomba de aceite de la caja", "sfBombaCaja", ("Bomba de engranes.", "Da presión al aceite que aplica los embragues.", "Va detrás del convertidor."), ["campana"], sujeta="pernos")
caja("retenBombaCaja", "Retén de la bomba", "reten", ("Aro de hule con labio.", "Evita que el aceite salga por el convertidor.", "Va al frente de la bomba."), ["bombaCaja"], args=(4, 2.9, 0.8), pos=(0, 0, -33.2))
caja("ejeEntrada", "Eje de entrada", "sfEje", ("Eje con estrías.", "Recibe el giro de la turbina del convertidor.", "Va al centro de la caja."), ["bombaCaja"], args=([[1.3, 6], [1.6, 4], [1.9, 16]], True), pos=(0, 0, -30))
for i, (cl, nom, r, l, z, uso, n) in enumerate((
        ("ud", "directa baja (UD)", 7.8, 5.4, -38.6, "Trabaja en 1.ª, 2.ª y 3.ª.", 8),
        ("od", "sobremarcha y reversa (OD/RVS)", 8.4, 5.6, -51.6, "Trabaja en 3.ª, 4.ª y reversa.", 8))):
    caja(f"tambor_{cl}", f"Tambor del embrague de {nom}", "sfTambor", ("Tambor de acero con ranuras.", "Contiene los discos del embrague. " + uso, "Va sobre el eje de entrada."), ["ejeEntrada"], args=(r, l, 2), pos=(0, 0, z), tapa=[])
    simple(f"piston_{cl}", f"Pistón del embrague de {nom}", [["torno", "aluminio", [[2.4, 0], [r - 0.6, 0], [r - 0.6, -0.8], [r - 1.6, -0.8], [r - 2, -0.4], [2.4, -0.4], [2.4, 0]]], ["aro", "hule", r - 0.62, 0.1, [0, 0, -0.4]]],
           ("Pistón anular con sellos de hule.", "Empuja los discos cuando recibe presión.", "Va en el fondo del tambor."), [f"tambor_{cl}"], pos=(0, 0, z - 0.5))
    caja(f"discos_{cl}", f"Discos del embrague de {nom}", "sfDiscos", ("Paquete de discos de fricción y de acero alternados.", "Al apretarse, conectan dos partes de la caja.", "Van dentro del tambor."), [f"piston_{cl}"], args=(r - 0.9, r - 3, n), pos=(0, 0, z - 1.7))
caja("discos_lr", "Discos del freno de baja y reversa", "sfDiscos", ("Paquete de discos de fricción y acero.", "Detiene una parte del planetario en 1.ª y reversa.", "Van contra la carcasa."), ["cajaAt"], args=(9.8, 7.9, 8), pos=(0, 0, -46.4))
caja("discos_2", "Discos del freno de segunda", "sfDiscos", ("Paquete de discos de fricción y acero.", "Detiene el engrane solar en 2.ª y 4.ª.", "Van contra la carcasa."), ["cajaAt"], args=(9.8, 8.6, 6), pos=(0, 0, -57))
caja("planetarioSal", "Tren planetario de salida", "sfPlanetario", ("Engrane solar, cuatro satélites y corona.", "Da las relaciones de marcha según qué parte se detiene.", "Va al centro de la caja."), ["ejeEntrada", "tambor_ud"], args=(7.2, 2.6), pos=(0, 0, -44.4))
caja("planetarioSobre", "Tren planetario de sobremarcha", "sfPlanetario", ("Engrane solar, cuatro satélites y corona.", "Trabaja junto con el otro tren para dar cuatro marchas y reversa.", "Va detrás del tren de salida."), ["planetarioSal"], args=(7, 2.4), pos=(0, 0, -48.2))
simple("ruedaLibre", "Rueda libre", [["torno", "acero", [[7.4, 0], [8.4, 0], [8.4, -1.4], [7.4, -1.4], [7.4, 0]]], ["pernos", "cromo", 16, 7.9, -1.5, "+z", 0.36]], ("Aro con rodillos que gira en un solo sentido.", "Evita que el planetario gire al revés en 1.ª.", "Va entre el planetario y la carcasa."), ["planetarioSal"], pos=(0, 0, -44.8))
caja("motrizTransf", "Engrane motriz de transferencia", "sfEngraneHelicoidal", ("Rueda dentada helicoidal.", "Saca la fuerza de los planetarios hacia el eje de salida.", "Va entre la bomba y los embragues."), ["bombaCaja"], args=(52, 5.55, 2.2, 3.7), pos=(0, 0, -35.4))
simple("rodMotriz", "Rodamiento del engrane motriz", [["rodamiento", "acero", 3.65, 2.3, -1.6, 0]], (*ROD, "Va dentro del engrane motriz."), ["motrizTransf"], pos=(0, 0, -35.7))
caja("ejeSalida", "Eje de salida con piñón final", "sfEje", ("Eje paralelo con el piñón que mueve el diferencial.", "Recibe la fuerza del engrane motriz.", "Va debajo y detrás del eje de entrada."), ["cajaAt"], args=([[1.7, 3], [3.9, 3.4], [1.9, 5]], False), pos=(*CONTRA, -28.4))
caja("movidoTransf", "Engrane movido de transferencia", "sfEngraneHelicoidal", ("Rueda dentada helicoidal.", "Engrana con el motriz y gira el eje de salida.", "Va sobre el eje de salida."), ["ejeSalida", "motrizTransf"], args=(52, 5.55, 2.2, 1.95), pos=(*CONTRA, -35.4))
for i, z in enumerate((-27.4, -38.6)):
    simple(f"rodSalida{i + 1}", f"Rodamiento del eje de salida {i + 1}", [["rodamiento", "acero", 3.4, 1.7, -1.4, 0]], (*ROD, "Va en una punta del eje de salida."), ["ejeSalida"], pos=(*CONTRA, z), tipo="rodSalida", cantidad=2)

S = "Diferencial delantero"
caja("cajaDif", "Caja del diferencial", "sfCajaDif", ("Caja de hierro.", "Contiene los engranes que reparten el giro entre las dos ruedas.", "Va en la parte trasera de la caja."), ["campana"], S, args=(5.6,), pos=(*DIF, -33), mira=IZQUIERDA)
caja("coronaDif", "Corona del diferencial", "sfEngraneHelicoidal", ("Rueda dentada grande.", "Reduce la velocidad y multiplica la fuerza.", "Va atornillada a la caja del diferencial."), ["cajaDif", "ejeSalida"], S, args=(70, 10.2, 2.8, 5.7, 1), pos=(*DIF, -28.8), sujeta="pernos")
for i, z in enumerate((-25.4, -40.6)):
    simple(f"rodDif{i + 1}", f"Rodamiento del diferencial {i + 1}", [["rodamiento", "acero", 5.8, 3.25, -1.6, 0]], (*ROD, "Va en un extremo de la caja del diferencial."), ["cajaDif"], S, pos=(*DIF, z), tipo="rodDif", cantidad=2)
for i, (z, g) in enumerate(((-36.2, 0), (-30.2, 180))):
    caja(f"planetaDif{i + 1}", f"Engrane lateral del diferencial {i + 1}", "sfConico", ("Engrane cónico.", "Mueve un semieje.", "Va dentro de la caja del diferencial."), ["cajaDif"], S, args=(14, 3.4, 1.7, 1.3), pos=(*DIF, z), giro=(0, g, 0), tipo="planetaDif", cantidad=2)
    caja(f"sateliteDif{i + 1}", f"Satélite del diferencial {i + 1}", "sfConico", ("Engrane cónico pequeño.", "Deja que una rueda gire más que la otra en las curvas.", "Va entre los dos engranes laterales."), ["cajaDif"], S, args=(10, 2.3, 1.5, 0.75), pos=(DIF[0], DIF[1] + (3.6 if i else -3.6), -33.2), giro=(90 if i else -90, 0, 0), tipo="sateliteDif", cantidad=2)
simple("pasadorDif", "Pasador de los satélites", [["y", "aceroPulido", 0.72, 11.6]], ("Barra de acero.", "Sostiene los satélites.", "Atraviesa la caja del diferencial."), ["sateliteDif1", "sateliteDif2"], S, pos=(*DIF, -33.2))

S = "Caja automática"
caja("cuerpoValvulas", "Cuerpo de válvulas", "sfCuerpoValvulas", ("Bloque de aluminio con canales.", "Dirige el aceite a cada embrague.", "Va al frente de la caja."), ["cajaAt"], pos=(13.4, -1, -46.4), sujeta="pernos")
varias("solenoide", "Solenoide de cambios", [["x", "negro", 1.3, 3.4], ["x", "aceroPulido", 0.7, 2, [-2.4, 0, 0]], ["caja", "negro", [1.4, 1.2, 1.4], [1.6, 1.2, 0], 0.2]], S, ("Válvula eléctrica.", "La computadora la usa para aplicar o soltar un embrague.", "Va en el cuerpo de válvulas."),
       [(18.6, y, -40.8 - i * 2.9) for i, y in enumerate((-5.6, -2.8, 0, 2.8, 5.6))], ["cuerpoValvulas"], **M)
simple("filtroCaja", "Filtro de la caja", [["caja", "plastico", [1.6, 8, 14], [0, 0, 0], 0.5], ["x", "plastico", 1.4, 3, [-1.6, -2, 4]]], ("Filtro con malla fina.", "Limpia el aceite antes de la bomba.", "Va dentro de la caja, abajo."), ["cajaAt"], pos=(4, -10.4, -46), giro=(0, 0, -90))
caja("tapaValvulas", "Tapa del cuerpo de válvulas", "sfTapaValvulas", ("Bandeja de acero.", "Cubre el cuerpo de válvulas y guarda aceite.", "Va al frente de la caja."), ["cuerpoValvulas", *[f"solenoide{i}" for i in range(1, 6)]], pos=(16.2, -1, -46.4), sujeta="pernos en todo el borde", tapa=["cuerpoValvulas", *[f"solenoide{i}" for i in range(1, 6)]])
INT = ["convertidor", "bombaCaja", "retenBombaCaja"]
caja("tapaCaja", "Tapa trasera de la caja", "sfTapaCaja", ("Tapa de aluminio.", "Cierra la caja por la izquierda.", "Va en el extremo de la carcasa."), ["cajaAt"], sujeta="pernos", mira=IZQUIERDA,
     tapa=["ejeEntrada", "tambor_od", "piston_od", "discos_od", "discos_2", "discos_lr", "planetarioSal", "planetarioSobre", "ruedaLibre", "tambor_ud", "piston_ud", "discos_ud", "motrizTransf", "rodMotriz", "movidoTransf", "ejeSalida", "rodSalida1", "rodSalida2", "filtroCaja"])
simple("inhibidor", "Interruptor de posición de la palanca", [["caja", "negro", [8, 1.6, 6], [0, 0, 0], 0.6], ["y", "acero", 0.8, 3.6], ["caja", "zinc", [1.6, 0.5, 9], [0, 1.6, -3], 0.2], ["caja", "negro", [3, 1.6, 2.4], [4.6, 0, 1], 0.3]], ("Interruptor giratorio.", "Dice en qué marcha está la palanca y solo deja encender en P o N.", "Va arriba de la caja."), ["cajaAt"], pos=(-4, 13, -44), sujeta="2 pernos")
for cl, nom, z in (("sensorEntrada", "Sensor de velocidad de entrada", -40), ("sensorSalida", "Sensor de velocidad de salida", -52)):
    simple(cl, nom, [["y", "negro", 0.9, 3], ["caja", "negro", [3.4, 1.2, 2], [1, 1.4, 0], 0.3], ["perno", "acero", [2.6, 1.9, 0], "+y", 0.36]], ("Sensor magnético.", "Mide las vueltas del eje para que los cambios sean suaves.", "Va arriba de la carcasa."), ["cajaAt"], pos=(3 if z > -45 else -10, 12.6, z), sujeta="1 perno", grupos=("transmision", "electrico"))
simple("varillaCaja", "Varilla del nivel de la caja", [["tubo", "acero", [[0, 0, 0], [0, 10, 0], [2, 24, 1]], 0.55], ["aro", "rojo", 1.1, 0.28, [2.2, 25.4, 1], "z"]], ("Varilla con marcas.", "Permite medir el aceite de la caja.", "Va arriba de la caja."), ["cajaAt"], pos=(8, 9, -38))
simple("respiradero", "Respiradero de la caja", [["y", "acero", 0.6, 2], ["y", "hule", 1, 1.4, [0, 1.4, 0]]], ("Tubo con tapa de hule.", "Deja salir la presión del aire.", "Va arriba de la caja."), ["cajaAt"], pos=(-1, 12.8, -36))

# ---------- Transferencia ----------
S = "Transferencia 4x4"
caja("carcasaTransf", "Carcasa de la transferencia", "sfTransferencia", ("Carcasa de aluminio.", "Desvía parte de la fuerza hacia las ruedas traseras.", "Va detrás del motor, junto al diferencial."), ["campana"], S, pos=(*DIF, -14.6), sujeta="pernos")
simple("viscoso", "Acople viscoso", [["torno", "oscuroMetal", [[3, -3], [7.4, -3], [7.4, 3], [3, 3], [3, -3]]], ["aro", "acero", 7.4, 0.2, [0, 0, 0]]], ("Tambor con discos y aceite de silicona.", "Reparte la fuerza entre los dos ejes y ayuda si unas ruedas patinan.", "Va dentro de la transferencia."), ["cajaDif"], S, pos=(*DIF, -16))
caja("coronaTransf", "Corona cónica de la transferencia", "sfConico", ("Engrane cónico grande.", "Cambia la dirección del giro 90 grados.", "Va junto al acople viscoso."), ["viscoso"], S, args=(28, 7.2, 2.4, 3), pos=(*DIF, -12.4))
caja("pinonTransf", "Piñón de la transferencia", "sfConico", ("Engrane cónico pequeño con su eje.", "Recibe el giro de la corona y lo manda al cardán.", "Sale por detrás de la transferencia."), ["coronaTransf"], S, args=(12, 3, 2.6, 0.6), pos=(DIF[0] - 9.6, DIF[1], -14.6), giro=(0, 90, 0))
simple("bridaTransf", "Brida de salida de la transferencia", [["x", "hierro", 4.8, 1, [-1, 0, 0]], ["x", "hierro", 2.4, 5, [1.6, 0, 0]]], ("Plato de acero con cuatro agujeros.", "Une la transferencia con el cardán.", "Va en la punta del piñón."), ["pinonTransf", "carcasaTransf"], S, pos=(DIF[0] - 18.6, DIF[1], -14.6), sujeta="1 tuerca")

# ---------- Cardan ----------
S = "Eje cardán"
G = {"grupos": ("transmision", "chasis"), "mira": DEBAJO}
Y0, Z0 = 35.5, 5.4
for i, (x, l, y, z, pun) in enumerate(((110, 74, 35.5, 4.4, (1, 0)), (34, 70, 35.5, 3, (1, 0)), (-38, 74, 35.5, 0, (1, 1)))):
    pieza(f"cardan{i + 1}", f"Tramo {('delantero', 'central', 'trasero')[i]} del cardán", "sfCardan", S, ("Tubo de acero con juntas en cruz.", "Lleva el giro hacia el eje trasero.", "Va por el túnel del piso."),
          ["bridaTransf"] if i == 0 else [f"cardan{i}"], args=(l, 3.4, list(pun)), pos=(x, y, z), **G)
for i, x in enumerate((37, -35)):
    forma(f"soporteCardan{i + 1}", f"Soporte central del cardán {i + 1}", [["torno", "hule", [[2.6, -1.4], [5, -1.4], [5, 1.4], [2.6, 1.4], [2.6, -1.4]], [0, 0, 0], "x"], ["torno", "chasis", [[5, -1.6], [5.6, -1.6], [5.6, 1.6], [5, 1.6], [5, -1.6]], [0, 0, 0], "x"], ["caja", "chasis", [3, 1, 19], [0, 5.4, 0], 0.3], ["perno", "zinc", [0, 5.9, 8], "+y", 0.7], ["perno", "zinc", [0, 5.9, -8], "+y", 0.7]],
          S, ("Rodamiento montado en hule.", "Sostiene el cardán en medio y absorbe vibraciones.", "Va atornillado al piso."), [f"cardan{i + 1}"], pos=(x, 35.5, 3.6 if i == 0 else 1.4), tipo="soporteCardan", cantidad=2, sujeta="2 pernos", **G)

# ---------- Diferencial trasero ----------
S = "Diferencial trasero"
D = {"grupos": ("transmision", "chasis"), "mira": DEBAJO, "pos": (-131, 35.5, 0)}
DI = {"grupos": "transmision", "mira": (-1, 0.5, 0.6)}
pieza("carcasaDif", "Carcasa del diferencial trasero", "sfCarcasaDif", S, ("Carcasa de hierro.", "Contiene los engranes que mueven las ruedas traseras.", "Va entre las ruedas traseras."), ["puenteTras"], **D)
forma("ejePinon", "Eje del piñón trasero", [["x", "aceroPulido", 1.7, 14, [6, 0, 0]], ["x", "hierro", 3.2, 3, [-1.6, 0, 0], 2.2]], S, ("Eje con piñón cónico.", "Mueve la corona.", "Va al frente de la carcasa."), ["carcasaDif"], pos=(-127, 35.5, -1), **DI)
for i, (x, r, n) in enumerate(((-123.4, 3.6, "interior"), (-116, 3.2, "exterior"))):
    forma(f"rodPinon{i + 1}", f"Rodamiento {n} del piñón", [["rodamiento", "acero", r, 1.7, -0.9, 0.9]], S, (*ROD, "Va en el eje del piñón."), ["ejePinon"], pos=(x, 35.5, -1), giro=(0, 90, 0), **DI)
forma("espaciadorPinon", "Espaciador del piñón", [["torno", "acero", [[1.75, -2.4], [2.1, -2.4], [2.3, 0], [2.1, 2.4], [1.75, 2.4], [1.75, -2.4]], [0, 0, 0], "x"]], S, ("Tubo que se deforma al apretar.", "Fija la presión sobre los rodamientos.", "Va entre los dos rodamientos."), ["rodPinon1"], pos=(-119.6, 35.5, -1), **DI)
pieza("retenPinon", "Retén del piñón", "reten", S, ("Aro de hule con labio.", "Evita fugas de aceite.", "Va detrás de la brida."), ["rodPinon2"], args=(3.3, 1.8, 0.8), pos=(-114.6, 35.5, -1), giro=(0, 90, 0), **DI)
forma("bridaPinon", "Brida del diferencial trasero", [["x", "hierro", 4.8, 1, [1, 0, 0]], ["x", "hierro", 2.4, 4, [-1, 0, 0]], ["x", "zinc", 1.4, 1, [1.9, 0, 0], 1.4, 6]], S, ("Plato de acero.", "Recibe el cardán.", "Va en la punta del piñón."), ["retenPinon", "carcasaDif"], pos=(-112.6, 35.5, 0), sujeta="1 tuerca", **DI)
forma("cajaDifTras", "Caja de satélites trasera", [["torno", "hierro", [[2, 8], [2.8, 8], [2.8, 4.4], [5, 3], [5, -3], [2.8, -4.6], [2.8, -8], [2, -8]], [0, 0, 0]]], S, ("Caja de hierro.", "Contiene los satélites.", "Va al centro del diferencial."), ["carcasaDif"], pos=(-133, 35.5, 0), **DI)
pieza("coronaTras", "Corona trasera", "sfConico", S, ("Engrane cónico grande.", "Recibe la fuerza del piñón.", "Va atornillada a la caja de satélites."), ["cajaDifTras", "ejePinon"], args=(33, 8.2, 2.4, 5.1), pos=(-133, 35.5, -4.4), sujeta="10 pernos", **DI)
for i, (z, g) in enumerate(((-2.8, 0), (2.8, 180))):
    pieza(f"planetaTras{i + 1}", f"Engrane lateral trasero {i + 1}", "sfConico", S, ("Engrane cónico.", "Mueve un semieje trasero.", "Va dentro de la caja de satélites."), ["cajaDifTras"], args=(14, 2.8, 1.5, 1.1), pos=(-133, 35.5, z), giro=(0, g, 0), tipo="planetaTras", cantidad=2, **DI)
    pieza(f"sateliteTras{i + 1}", f"Satélite trasero {i + 1}", "sfConico", S, ("Engrane cónico pequeño.", "Permite que una rueda gire más que la otra.", "Va entre los engranes laterales."), ["cajaDifTras"], args=(10, 1.9, 1.3, 0.6), pos=(-133, 35.5 + (3 if i else -3), 0), giro=(90 if i else -90, 0, 0), tipo="sateliteTras", cantidad=2, **DI)
    forma(f"rodCorona{i + 1}", f"Rodamiento lateral trasero {i + 1}", [["rodamiento", "acero", 4.2, 2.85, -0.9, 0.9]], S, (*ROD, "Va en un extremo de la caja de satélites."), ["cajaDifTras"], pos=(-133, 35.5, 6.8 if i else -6.8), tipo="rodCorona", cantidad=2, **DI)
forma("pasadorTras", "Pasador de los satélites traseros", [["y", "aceroPulido", 0.58, 9.6]], S, ("Barra de acero.", "Sostiene los satélites.", "Atraviesa la caja."), ["sateliteTras1", "sateliteTras2"], pos=(-133, 35.5, 0), **DI)
pieza("tapaDif", "Tapa del diferencial trasero", "sfTapaDif", S, ("Tapa de aluminio con aletas.", "Cierra la carcasa y enfría el aceite.", "Va por detrás."), ["carcasaDif", "coronaTras"], sujeta="10 pernos", tapa=["cajaDifTras", "coronaTras", "planetaTras1", "planetaTras2", "sateliteTras1", "sateliteTras2", "pasadorTras", "rodCorona1", "rodCorona2"], **D)
forma("tapaDrenajeDif", "Tapones de aceite del diferencial", [["x", "zinc", 1.2, 1, [0, -5, 3], 1.2, 6], ["x", "zinc", 1.2, 1, [0, 3, -3], 1.2, 6]], S, ("Dos tornillos con empaque.", "Uno llena y el otro vacía el aceite.", "Van en la tapa."), ["tapaDif"], pos=(-142.4, 35.5, 0), cantidad=2, **DI)
forma("soporteDif", "Soporte del diferencial trasero", [["caja", "chasis", [4, 4, 40], [0, 0, 0], 1], ["y", "hule", 2.6, 5, [0, 0, 18]], ["y", "hule", 2.6, 5, [0, 0, -18]]], S, ("Travesaño con dos aisladores de hule.", "Sujeta el diferencial y filtra el ruido.", "Va delante del diferencial."), ["carcasaDif"], pos=(-116, 45, 0), sujeta="4 pernos", grupos=("transmision", "chasis"), mira=DEBAJO)
forma("masaDif", "Amortiguador dinámico", [["caja", "hierro", [5, 5, 9], [0, 0, 0], 1], ["caja", "hule", [5.4, 1.4, 6], [0, 3, 0], 0.4]], S, ("Masa de hierro sobre hule.", "Reduce la vibración del diferencial.", "Va sobre la carcasa."), ["soporteDif"], pos=(-122, 47, 9), grupos="transmision")

# ---------- Semiejes ----------
for pref, donde, x, zi, ap in (("Del", "delantero", 131, {1: 0, -1: 26}, "cajaDif"), ("Tras", "trasero", -131, {1: 12, -1: 12}, "carcasaDif")):
    S = f"Semiejes {donde}s"
    for suf, s in (("Der", 1), ("Izq", -1)):
        lado = "derecho" if s > 0 else "izquierdo"
        z0 = zi[s] + (6 if pref == "Tras" or s < 0 else 3)
        ext = 60.4
        base = {"grupos": ("transmision", "chasis"), "mira": DERECHA if s > 0 else IZQUIERDA}
        g = (0, 0 if s > 0 else 180, 0)
        k = f"{pref}{suf}"
        def en(z): return (x, 35.5, s * z)
        pieza(f"juntaInt{k}", f"Junta interior del semieje {donde} {lado}", "sfJuntaInt", S, ("Copa de acero con tres canales.", "Transmite el giro y deja que el semieje se acorte.", "Entra en el diferencial."), [ap], pos=en(z0), giro=g, sujeta="1 seguro elástico", tipo="juntaInt", cantidad=4, **base)
        pieza(f"tripode{k}", f"Trípode del semieje {donde} {lado}", "sfTripode", S, ("Pieza con tres rodillos.", "Corre dentro de la copa interior.", "Va en la punta del semieje."), [f"juntaInt{k}"], pos=en(z0 + 8), giro=g, tipo="tripode", cantidad=4, **base)
        forma(f"barra{k}", f"Barra del semieje {donde} {lado}", [["z", "aceroPulido", 1.3, round(ext - z0 - 6, 1)]], S, ("Barra de acero templado.", "Lleva el giro a la rueda.", "Une las dos juntas."), [f"tripode{k}"], pos=en((z0 + 8 + ext + 2) / 2), giro=g, **base)
        pieza(f"fuelleInt{k}", f"Fuelle interior del semieje {donde} {lado}", "sfFuelle", S, ("Fuelle de hule con dos abrazaderas.", "Guarda la grasa y no deja entrar polvo.", "Cubre la junta interior."), [f"barra{k}"], args=(4.3, 1.7, 9), pos=en(z0 + 10), giro=g, tipo="fuelleInt", cantidad=4, **base)
        pieza(f"juntaExt{k}", f"Junta exterior del semieje {donde} {lado}", "sfJuntaExt", S, ("Junta de seis bolas con punta estriada.", "Transmite el giro aunque la rueda se mueva o gire.", "Entra en la maza de la rueda."), [f"barra{k}"], pos=en(ext), giro=g, sujeta="1 tuerca con pasador", tipo="juntaExt", cantidad=4, **base)
        pieza(f"fuelleExt{k}", f"Fuelle exterior del semieje {donde} {lado}", "sfFuelle", S, ("Fuelle de hule con dos abrazaderas.", "Guarda la grasa y no deja entrar polvo.", "Cubre la junta exterior."), [f"juntaExt{k}"], args=(4.4, 1.7, 8.4), pos=en(ext + 0.6), giro=(0, 180 if s > 0 else 0, 0), tipo="fuelleExt", cantidad=4, **base)
