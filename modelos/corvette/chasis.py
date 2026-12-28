"""Cunas, suspension con resortes de hoja transversales, direccion, frenos, ruedas, escape y combustible."""
from math import cos, pi, sin

from ._corvette import ARRIBA, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS, cable, forma, par, pieza, varias

C = {"grupos": "chasis"}
B = {"grupos": "chasis", "mira": DEBAJO}
EJES = (("Del", "delantero", "delantera", 132.7, 32.6, False), ("Tras", "trasero", "trasera", -132.7, 33.9, True))

# ---------- Suspension ----------
for K, donde, dondea, X, Y, tr in EJES:
    S = f"Suspensión {dondea}"
    cuna, A = f"cuna{K}", {"args": (tr,)}
    pieza(cuna, f"Cuna {dondea}", f"cvCuna{K}", S, ("Marco de aluminio fundido.", "Sostiene " + ("la caja y el diferencial" if tr else "el motor") + " y recibe los brazos de la suspensión.", "Va atornillada bajo los largueros."), ["rielDer", "rielIzq"], sujeta="4 pernos grandes", **B)
    pieza(f"hoja{K}", f"Resorte de hoja {donde}", "cvResorteHoja", S, ("Una sola hoja de fibra de vidrio, atravesada de rueda a rueda. Pesa mucho menos que un resorte de acero.", "Sostiene el peso del vehículo y deja que las ruedas se muevan por separado.", "Va debajo de la cuna."), [cuna], **A, **B)
    par(f"soporteHoja{K}", f"Soporte del resorte {donde}", "cvSoporteHoja", S, ("Placa de aluminio con taco de hule.", "Sujeta la hoja a la cuna.", "Va cerca del centro."), [f"hoja{K}"], sujeta="2 pernos", **A, **B)
    par(f"brazoInf{K}", f"Brazo inferior {donde}", "cvBrazoInf", S, ("Brazo de aluminio en forma de A, con rótula.", "Guía la rueda por abajo.", "Va de la cuna a la mangueta."), [cuna], sujeta="2 pernos y 1 tuerca", **A, **C)
    par(f"brazoSup{K}", f"Brazo superior {donde}", "cvBrazoSup", S, ("Brazo corto de aluminio en forma de A, con rótula.", "Guía la rueda por arriba y la inclina en las curvas.", "Va del larguero a la mangueta."), ["riel*"], sujeta="2 pernos y 1 tuerca", **A, **C)
    par(f"mangueta{K}", f"Mangueta {dondea}", "cvMangueta", S, ("Pieza de aluminio forjado.", "Une los dos brazos y lleva la maza" + (" y el freno." if tr else ", el freno y la dirección."), "Va detrás de la rueda."), [f"brazoInf{K}*", f"brazoSup{K}*"], genero="a", sujeta="2 rótulas", **A, **C)
    par(f"pernoHoja{K}", f"Perno de altura {donde}", "cvPernoHoja", S, ("Perno largo con cojín de hule.", "Une la punta de la hoja con el brazo y ajusta la altura.", "Va en la punta del resorte."), [f"hoja{K}", f"brazoInf{K}*"], **A, **C)
    for suf, s in LADOS:
        lado, mira = ("derecho", DERECHA) if s > 0 else ("izquierdo", IZQUIERDA)
        pieza(f"amortiguador{K}{suf}", f"Amortiguador {donde} {lado}", "cvAmortiguadorS", S, ("Tubo con gas a presión y aceite.", "Frena el rebote del resorte.", "Va del brazo inferior al larguero."), [f"brazoInf{K}{suf}", f"riel{suf}"], pos=(X + (5 if tr else -5), 20 if not tr else 24, s * 57), giro=(-s * 8, 0, 0), sujeta="2 pernos abajo y 1 tuerca arriba", tipo=f"amortiguador{K}", cantidad=2, mira=mira, **C)
    pieza(f"estabilizadora{K}", f"Barra estabilizadora {dondea}", "cvBarraEstab", S, ("Barra de acero en forma de U.", "Reduce la inclinación en las curvas.", "Va de un brazo inferior al otro."), [cuna], **A, **B)
    par(f"bujeBarra{K}", f"Buje de la barra {dondea}", "cvBujeBarra", S, ("Taco de hule con abrazadera.", "Sujeta la barra y la deja girar.", "Va en la cuna."), [f"estabilizadora{K}"], sujeta="2 pernos", **A, **B)
    par(f"terminalBarra{K}", f"Eslabón de la barra {dondea}", "cvTerminalBarra", S, ("Varilla corta con dos rótulas.", "Une la barra con el brazo inferior.", "Va en la punta de la barra."), [f"estabilizadora{K}", f"brazoInf{K}*"], sujeta="2 tuercas", **A, **C)
par("barraConv", "Barra de convergencia trasera", "cvBarraConv", "Suspensión trasera", ("Barra ajustable con dos rótulas.", "Mantiene la rueda trasera apuntando derecho.", "Va detrás del eje, de la cuna a la mangueta."), ["cunaTras", "manguetaTras*"], genero="a", sujeta="2 tuercas", **B)

# ---------- Soportes del motor ----------
par("soporteMotor", "Soporte del motor", [["caja", "fundicionClara", [11, 3, 9], [0, 4.6, 0], 0.8], ["y", "hule", 4.6, 6], ["caja", "acero", [12, 1, 10], [0, -3.4, 0], 0.4], ["perno", "zinc", [-4, -4, 0], "-y", 0.7], ["perno", "zinc", [4, -4, 0], "-y", 0.7]], "Suspensión delantera", ("Taco de hule entre dos placas.", "Sostiene el motor y absorbe su vibración.", "Va sobre la cuna, a cada lado."), ["cunaDel"], pos=(112, 25.6, 25), sujeta="4 pernos", **C)

# ---------- Ruedas y frenos ----------
for K, donde, dondea, X, Y, tr in EJES:
    S = f"Frenos {donde}s"
    r, g, hr, hh = (16.3, 2.8, 7.6, 5) if not tr else (15.2, 2, 7.6, 5)
    for suf, s in LADOS:
        lado, ladoa, mira = ("derecho", "derecha", DERECHA) if s > 0 else ("izquierdo", "izquierda", IZQUIERDA)
        k, E, rot = f"{K}{suf}", {"grupos": "chasis", "mira": mira, "cantidad": 2}, (0, 0 if s > 0 else 180, 0)
        px, zd = X + (-1 if not tr else 1) * (r - 3), 70.5 - g / 2

        def z(v):
            return (X, Y, s * v)

        def m(v, dy=0):
            return (px, Y + dy, round(s * v, 2))
        # En la pinza, y local apunta hacia afuera del disco.
        gm = (0, rot[1], (90 if not tr else -90) * (1 if s > 0 else -1))
        pieza(f"maza{k}", f"Maza con rodamiento {dondea} {ladoa}", "cvMaza", f"Suspensión {dondea}", ("Conjunto sellado con doble fila de bolas, cinco espárragos y sensor de velocidad.", "Deja girar la rueda.", "Va atornillada a la mangueta."), [f"mangueta{K}{suf}", *([f"juntaExt{suf}"] if tr else [])], args=(tr,), pos=z(69), giro=rot, tipo=f"maza{K}", sujeta="3 pernos", **E)
        if tr:
            pieza(f"tuercaEje{suf}", f"Tuerca del semieje {ladoa}", "cvForma", "Suspensión trasera", ("Tuerca grande de seguridad.", "Une el semieje con la maza.", "Va al centro de la rueda."), [f"maza{k}"], args=([["z", "zinc", 1.9, 2, [0, 0, 1], 1.9, 6], ["z", "zinc", 2.3, 0.3]], {}, 1), pos=z(73), giro=rot, tipo="tuercaEje", **E)
        pieza(f"protector{k}", f"Protector del disco {donde} {lado}", "cvGuardapolvo", S, ("Lámina en forma de disco.", "Protege el freno del agua y las piedras.", "Va detrás del disco."), [f"mangueta{K}{suf}"], args=(r - 1,), pos=z(66.2), giro=(0, rot[1], 180 if not tr else 0), tipo=f"protector{K}", sujeta="3 tornillos", **E)
        pieza(f"disco{k}", f"Disco de freno {donde} {lado}", "cvDisco", S, (f"Disco de hierro ventilado de {('32.5', '30.4')[tr]} cm.", "Las pastillas lo aprietan para detener la rueda.", "Va sobre la maza."), [f"maza{k}"], args=(r, g, hr, hh), pos=z(70.5), giro=rot, tipo=f"disco{K}", **E)
        pieza(f"porta{k}", f"Soporte de la mordaza {dondea} {ladoa}", "cvSoporteMordaza", S, ("Marco de hierro.", "Sostiene las pastillas y recibe la fuerza del frenado.", "Va atornillado a la mangueta."), [f"disco{k}", f"mangueta{K}{suf}"], args=(tr,), pos=m(zd), giro=gm, tipo=f"porta{K}", sujeta="2 pernos", **E)
        for q, (dz, n) in enumerate(((-1, "interior"), (1, "exterior"))):
            pieza(f"pastilla{k}{q + 1}", f"Pastilla {n} del freno {donde} {lado}", "cvPastilla", S, ("Placa de acero con material de fricción.", "Aprieta el disco para frenar.", "Va en su soporte."), [f"porta{k}"], args=(12 if not tr else 9,), pos=m(zd + dz * (g / 2 + 1.1)), giro=(gm[0], gm[1] + (180 if dz > 0 else 0), gm[2] * (-1 if dz > 0 else 1)), tipo=f"pastilla{K}", **{**E, "cantidad": 4})
        pieza(f"mordaza{k}", f"Mordaza {dondea} {ladoa}", "cvMordaza", S, (f"Pinza flotante de aluminio con {('dos pistones', 'un pistón')[tr]}.", "Empuja las pastillas contra el disco.", "Va sobre el soporte."), [f"porta{k}", f"pastilla{k}1", f"pastilla{k}2"], args=(tr,), pos=m(zd), giro=gm, tipo=f"mordaza{K}", sujeta="2 pasadores", tapa=[f"pistonFreno{k}{i + 1}" for i in range(1 if tr else 2)], **E)
        for i, dy in enumerate((0,) if tr else (-3.4, 3.4)):
            pieza(f"pistonFreno{k}{i + 1}", f"Pistón {i + 1} de la mordaza {dondea} {ladoa}", "cvPistonFreno", S, ("Cilindro con sello de hule.", "El líquido de frenos lo empuja contra la pastilla.", "Va dentro de la mordaza."), [f"pastilla{k}1"], args=(1.9,), pos=m(zd - g / 2 - 3.6, dy), giro=rot, tipo=f"pistonFreno{K}", **{**E, "cantidad": 2 if tr else 4})
        if tr:
            for i, ab in enumerate((False, True)):
                pieza(f"zapata{suf}{i + 1}", f"Zapata {('superior', 'inferior')[i]} del freno de mano {lado}", "cvZapata", S, ("Media luna de acero con fricción.", "Detiene el vehículo estacionado.", "Va dentro del disco trasero."), [f"mangueta{K}{suf}"], args=(ab,), pos=z(68.2), giro=rot, tipo="zapata", **{**E, "cantidad": 4})
        S2 = "Ruedas"
        pieza(f"rin{k}", f"Rin {donde} {lado}", "cvRin", S2, (f"Rin de aluminio fundido de cinco rayos, {('17 x 8.5', '18 x 9.5')[tr]} pulgadas.", "Sostiene la llanta.", "Va en la maza."), [f"maza{k}", f"disco{k}", f"mordaza{k}"], args=(tr,), pos=z(78.8), giro=rot, tipo=f"rin{K}", sujeta="5 tuercas", **E)
        pieza(f"sensorPresion{k}", f"Sensor de presión de la llanta {dondea} {ladoa}", "cvSensorPresion", S2, ("Sensor con pila y radio.", "Avisa en el tablero si la llanta pierde aire. Por eso el Corvette no lleva repuesto.", "Va dentro de la llanta, junto a la válvula."), [f"rin{k}"], pos=(X, Y + 19.4, s * 78.8), giro=rot, tipo="sensorPresion", **{**E, "cantidad": 4, "grupos": ("chasis", "electrico")})
        pieza(f"llanta{k}", f"Llanta {dondea} {ladoa}", "cvLlanta", S2, (f"Llanta Goodyear {('P245/45ZR17', 'P275/40ZR18')[tr]} con costados reforzados.", "Agarra el camino. Puede rodar sin aire a baja velocidad.", "Va en el rin."), [f"rin{k}", f"sensorPresion{k}"], args=(tr,), pos=z(78.8), giro=rot, tipo=f"llanta{K}", tapa=[f"sensorPresion{k}"], **E)
        pieza(f"valvula{k}", f"Válvula de aire {dondea} {ladoa}", "cvValvulaAire", S2, ("Válvula de hule.", "Permite inflar la llanta.", "Va en el borde del rin."), [f"rin{k}"], pos=(X + 6.1, Y + 20 + tr, s * (78.8 + 9)), giro=rot, tipo="valvulaAire", **{**E, "cantidad": 4})
        for i in range(5):
            a = 2 * pi * i / 5 + pi / 2
            pieza(f"tuerca{k}{i + 1}", f"Tuerca {i + 1} de la rueda {dondea} {ladoa}", "cvTuerca", S2, ("Tuerca cromada.", "Aprieta el rin contra la maza.", "Va en un espárrago."), [f"rin{k}"], pos=(round(X + 6.03 * cos(a), 2), round(Y + 6.03 * sin(a), 2), s * (78.8 + (6.4 if not tr else 7.7))), giro=rot, tipo="tuercaRueda", **{**E, "cantidad": 20})
        pieza(f"tapaRin{k}", f"Tapa central {dondea} {ladoa}", "cvTapaRin", S2, ("Tapa plástica con las banderas cruzadas.", "Cubre el centro del rin.", "Va a presión."), [f"rin{k}"], args=(tr,), pos=z(78.8), giro=rot, tipo=f"tapaRin{K}", **E)

S = "Sistema de frenos"
pieza("booster", "Servofreno", "cvBooster", S, ("Tambor de acero con un diafragma.", "Usa el vacío del motor para multiplicar la fuerza del pie.", "Va en la pared cortafuego, frente al conductor."), ["cortafuego"], pos=(94, 60, -36), sujeta="4 tuercas", mira=ARRIBA, **C)
pieza("bombaFrenos", "Cilindro maestro", "cvBombaFrenos", S, ("Cilindro de aluminio con dos circuitos.", "Convierte la fuerza del pedal en presión de líquido.", "Va al frente del servofreno."), ["booster"], pos=(100, 60, -36), sujeta="2 tuercas", mira=ARRIBA, **C)
pieza("depositoFrenos", "Depósito del líquido de frenos", "cvDepositoFrenos", S, ("Depósito plástico.", "Guarda el líquido.", "Va sobre el cilindro maestro."), ["bombaFrenos"], pos=(100, 59.4, -36), mira=ARRIBA, **C)
pieza("pedalFreno", "Pedal del freno", "sfPedal", S, ("Palanca de acero con hule.", "Acciona el servofreno.", "Va entre el embrague y el acelerador."), ["cortafuego", "torpedo"], args=(True,), pos=(75, 51, -36), sujeta="4 tuercas", grupos=("chasis", "interior"))
pieza("abs", "Módulo del ABS y control de tracción", "sfAbs", S, ("Bloque de aluminio con motor, válvulas y computadora.", "Suelta y aplica cada freno para que la rueda no se bloquee ni patine.", "Va atrás, cerca del diferencial."), ["rielIzq", "pisoCarga"], pos=(-172, 54, -26), sujeta="3 pernos", mira=DEBAJO, grupos=("chasis", "electrico"))
L = ("Tubo de acero delgado.", "Lleva el líquido de frenos a presión.")
for i, (dz, apo) in enumerate(((0, "bombaFrenos"), (1.8, "bombaFrenos"))):
    cable(f"lineaAbs{i + 1}", f"Tubo {i + 1} del cilindro maestro al ABS", "tuboAcero", S, [[108, 58, -39], [97, 50, -30], [87, 38, -18 + dz], [70, 27, -12.6 + dz], [-50, 27, -12.6 + dz], [-90, 48, -20], [-150, 52, -22], [-166, 54, -24]], (*L, "Va por el túnel."), [apo, "abs", "tunel"], "chasis", mira=DEBAJO)
for clave, nom, ruta, ap in (
    ("lineaDelDer", "Tubo y manguera del freno delantero derecho", [[-166, 56, -22], [-90, 50, -16], [-50, 29, 12.6], [70, 29, 12.6], [92, 40, 34], [108, 44, 48], [116, 38, 62]], "mordazaDelDer"),
    ("lineaDelIzq", "Tubo y manguera del freno delantero izquierdo", [[-166, 57, -24], [-90, 50, -18], [-50, 29, -10.6], [70, 29, -10.6], [92, 40, -34], [108, 44, -48], [116, 38, -62]], "mordazaDelIzq"),
    ("lineaTrasDer", "Tubo y manguera del freno trasero derecho", [[-166, 52, -22], [-164, 50, 0], [-150, 48, 34], [-132, 44, 52], [-122, 38, 63]], "mordazaTrasDer"),
    ("lineaTrasIzq", "Tubo y manguera del freno trasero izquierdo", [[-166, 52, -28], [-154, 49, -38], [-134, 44, -52], [-122, 38, -63]], "mordazaTrasIzq")):
    cable(clave, nom, "tuboAcero", S, ruta, (*L, "Termina en una manguera flexible junto a la rueda."), ["abs", ap], "chasis", mira=DEBAJO)
forma("palancaFreno", "Palanca del freno de mano", [["tubo", "interiorOscuro", [[0, 0, 0], [8, 2, 0], [18, 4, 0]], 1.3], ["tubo", "piel", [[18, 4, 0], [29, 6.2, 0]], 1.8], ["caja", "acero", [9, 6, 0.6], [0, -1, 1.6], 0.3], ["x", "cromo", 0.7, 1.2, [29.8, 6.4, 0]]], S, ("Palanca con trinquete y botón.", "Aplica el freno de estacionamiento.", "Va entre la consola y el asiento del conductor."), ["tunel"], pos=(-22, 44, -17.6), sujeta="3 pernos", mira=ARRIBA, grupos=("chasis", "interior"))
for suf, s in LADOS:
    cable(f"cableMano{suf}", f"Cable del freno de mano {'derecho' if s > 0 else 'izquierdo'}", "control", S, [[-24, 42, -17], [-44, 36, s * 5 - 8], [-62, 28, s * 14], [-92, 24, s * 48], [-116, 32, s * 58], [-128, 40, s * 64]], ("Cable de acero con funda.", "Aprieta las zapatas de estacionamiento.", "Va por debajo del piso."), ["palancaFreno", f"zapata{suf}1"], "chasis", mira=DEBAJO)

# ---------- Direccion ----------
S = "Dirección"
pieza("cremallera", "Caja de dirección", "cvCremallera", S, ("Cremallera con asistencia magnética variable, relación 16.1 a 1.", "Convierte el giro del volante en movimiento lateral. Se endurece al aumentar la velocidad.", "Va sobre la cuna, delante del motor."), ["cunaDel"], pos=(147.7, 28.6, 0), sujeta="4 pernos", **B)
par("fuelleDir", "Fuelle de la dirección", "cvFuelleDir", S, ("Fuelle de hule con abrazaderas.", "Protege la cremallera del polvo.", "Va en cada punta de la caja."), ["cremallera"], **B)
par("terminalDir", "Terminal de dirección", "cvTerminalDir", S, ("Barra ajustable con rótula.", "Empuja la mangueta para girar la rueda.", "Va de la cremallera a la mangueta."), ["fuelleDir*", "manguetaDel*"], sujeta="1 tuerca", **C)
forma("flechaDir", "Eje intermedio de la dirección", [["tubo", "acero", [[67, 54.6, -36], [90, 46.4, -33], [96, 44, -32]], 1], ["tubo", "acero", [[96, 44, -32], [120, 40.6, -28], [147, 37.6, -21.4]], 0.9], ["caja", "acero", [4, 3, 3], [96, 44, -32], 0.6], ["caja", "acero", [3.4, 3, 3], [145, 37.8, -21.8], 0.6]], S, ("Eje con dos juntas universales.", "Lleva el giro del volante hasta la caja de dirección.", "Cruza la pared cortafuego."), ["columna", "cremallera"], sujeta="2 pernos", mira=IZQUIERDA, **C)
pieza("columna", "Columna de dirección", "cvColumna", S, ("Tubo que se encoge en un choque, con la cerradura de encendido.", "Sostiene el volante y se inclina para ajustar la altura.", "Va bajo el tablero, frente al conductor."), ["torpedo"], pos=(67, 54.6, -36), sujeta="4 pernos", mira=(-1, 0.6, 0.3), grupos=("chasis", "interior"))
pieza("volante", "Volante", "cvVolante", S, ("Aro forrado en cuero con cuatro radios.", "Dirige el vehículo.", "Va en la punta de la columna."), ["columna"], pos=(26, 72.6, -36), giro=(-90, -66, -90), sujeta="1 tuerca", acostar="z", mira=(-1, 0.6, 0.3), grupos=("chasis", "interior"))
forma("depositoDir", "Depósito de la dirección", [["y", "plastico", 3.4, 9], ["y", "plastico", 2.4, 1.6, [0, 5.4, 0]], ["tubo", "plastico", [[0, -4, 0], [0, -7, 1]], 0.8]], S, ("Depósito plástico.", "Guarda el aceite de la dirección.", "Va junto al alternador."), ["soporteRadiador"], pos=(156, 60, -34), sujeta="2 pernos", mira=ARRIBA, **C)
cable("mangueraDir", "Mangueras de la dirección", "manguera", S, [[142, 44, -20], [152, 46, -26], [156, 38, -26], [152, 32, -20], [148, 32, -14]], ("Mangueras de alta y de baja presión.", "Llevan el aceite entre la bomba, la caja y el depósito.", "Van al frente del motor."), ["cremallera", "depositoDir"], "chasis", mira=ARRIBA)

# ---------- Escape ----------
S = "Sistema de escape"
par("tuboY", "Tubo de escape delantero", "cvTuboY", S, ("Tubo de acero inoxidable.", "Recibe los gases del múltiple.", "Baja del motor y sigue por el túnel."), ["tunel"], sujeta="3 tuercas en la brida", **B)
par("catalizador", "Catalizador", "cvCatalizador", S, ("Cápsula con un panal de cerámica y metales preciosos.", "Convierte los gases tóxicos en otros menos dañinos.", "Va en el tubo delantero, al inicio del túnel."), ["tuboY*"], **B)
pieza("cruceEscape", "Cruce de escape", "cvCruceEscape", S, ("Dos tubos unidos en X.", "Equilibra los pulsos de las dos bancadas.", "Va a la mitad del túnel."), ["tuboYDer", "tuboYIzq"], **B)
varias("sensorOxigeno", "Sensor de oxígeno", [["y", "acero", 0.9, 3], ["y", "zinc", 1.1, 1, [0, -0.6, 0], 1.1, 6], ["y", "negro", 0.6, 2, [0, -2.4, 0]]], S, ("Sensor de cerámica con calefactor.", "Mide el oxígeno de los gases para ajustar la gasolina y vigilar el catalizador.", "Va enroscado antes y después de cada catalizador."), [(70, 16.4, 18), (70, 16.4, -18), (22, 16, 10), (22, 16, -10)], lambda i: ["tuboYIzq" if i % 2 else "tuboYDer"], sujeta="su propia rosca", mira=DEBAJO, grupos=("chasis", "electrico"))
par("tuboAxial", "Tubo de escape trasero", "cvTuboAxial", S, ("Tubo de acero inoxidable.", "Lleva los gases al silenciador.", "Pasa por encima del eje trasero."), ["tuboY*", "cunaTras"], sujeta="1 abrazadera", **B)
par("silenciador", "Silenciador", "cvSilenciador", S, ("Caja ovalada de acero inoxidable.", "Reduce el ruido.", "Va detrás de la rueda trasera."), ["tuboAxial*"], **B)
par("salidaEscape", "Puntas dobles del escape", "cvSalidaEscape", S, ("Dos puntas brillantes.", "Sacan los gases por el centro de la cola.", "Van bajo la placa."), ["silenciador*"], genero="a", **B)
for i, (x, y, z) in enumerate(((-150, 52, 28), (-196, 40, 30))):
    par(f"colgante{i + 1}", f"Colgante {i + 1} del escape", "cvColganteEscape", S, ("Taco de hule.", "Sostiene el escape sin pasar vibración.", "Va bajo el piso de carga."), ["silenciador*", "pisoCarga"], args=(x, y, z), **B)
pieza("pantallaCalor", "Pantalla térmica del túnel", "cvPantallaCalor", S, ("Lámina ondulada de aluminio.", "Evita que el calor del escape suba a la cabina.", "Va dentro del túnel, sobre el escape."), ["tunel"], sujeta="tornillos", **B)

# ---------- Combustible ----------
S = "Combustible"
par("tanque", "Tanque de gasolina", "cvTanque", S, ("Tanque plástico. Entre los dos guardan 72 litros.", "Guarda la gasolina en un lugar protegido.", "Va detrás de los asientos, delante del eje trasero."), ["riel*"], **B)
par("cincho", "Cinchos del tanque", "cvCincho", S, ("Dos cintas de acero.", "Sostienen el tanque.", "Van alrededor del tanque."), ["tanque*"], sujeta="4 pernos", **B)
pieza("tuboCruce", "Tubos de unión de los tanques", "cvTuboCruce", S, ("Dos tubos con una bomba de chorro.", "Pasan la gasolina del tanque derecho al izquierdo.", "Van bajo el tubo de torsión."), ["tanqueDer", "tanqueIzq"], **B)
for suf, s in LADOS:
    con = s < 0
    pieza(f"bomba{suf}", "Bomba de gasolina con filtro" if con else "Medidor del tanque derecho", "cvBomba", S, ("Módulo con bomba eléctrica, filtro y flotador." if con else "Módulo con flotador y bomba de chorro.", "Manda gasolina a presión al motor y mide el nivel." if con else "Mide el nivel y ayuda a pasar la gasolina al otro tanque.", "Va dentro del tanque."), [f"tanque{suf}"], pos=(-81, 38.4, s * 32), mira=ARRIBA, grupos=("chasis", "electrico"))
    pieza(f"aroTanque{suf}", f"Aro del módulo {'derecho' if s > 0 else 'izquierdo'}", "cvAroTanque", S, ("Aro de acero con rosca.", "Aprieta el módulo contra el tanque.", "Va sobre el tanque."), [f"bomba{suf}"], pos=(-81, 57.6, s * 32), tipo="aroTanque", cantidad=2, mira=ARRIBA, **C)
pieza("cuello", "Cuello de llenado", "cvCuello", S, ("Tubo con manguera.", "Lleva la gasolina de la boca al tanque.", "Va del panel izquierdo al tanque."), ["tanqueIzq"], sujeta="2 abrazaderas", mira=IZQUIERDA, **C)
pieza("taponGasolina", "Tapón de la gasolina", "cvTapon", S, ("Tapón con rosca y válvula.", "Cierra el tanque y evita que salgan vapores.", "Va en el cuello de llenado."), ["cuello"], pos=(-122, 84.6, -68), mira=IZQUIERDA, **C)
forma("canister", "Filtro de vapores de gasolina", [["caja", "negro", [18, 10, 12], [0, 0, 0], 1.4], ["y", "negro", 0.8, 3, [-5, 6, 0]], ["y", "negro", 0.8, 3, [3, 6, 2]]], S, ("Caja con carbón activado.", "Atrapa los vapores de gasolina y los manda al motor.", "Va atrás, del lado izquierdo."), ["rielIzq"], pos=(-176, 44, -50), sujeta="1 soporte", **B)
cable("lineaGasolina", "Tubos de gasolina", "tuboAcero", S, [[-80, 59, -30], [-70, 40, -14], [-50, 25, -11.6], [70, 25, -11.6], [88, 40, -20], [92, 60, -22], [96, 73, -14]], ("Tubos de nailon y acero.", "Llevan la gasolina al riel de inyectores.", "Van por el túnel."), ["bombaIzq", "tunel"], "chasis", mira=DEBAJO)

# ---------- Enfriamiento ----------
S = "Enfriamiento"
F = {"mira": FRENTE}
IN = (0, 0, -28)
pieza("radiador", "Radiador", "cvRadiador", S, ("Panel de aluminio con tanques plásticos.", "Enfría el refrigerante con el aire.", "Va inclinado, detrás de la nariz."), ["soporteRadiador"], pos=(186, 38, 0), giro=IN, sujeta="2 soportes con hule", **F, **C)
pieza("condensador", "Condensador del aire acondicionado", "cvCondensador", S, ("Panel de aluminio con tubos.", "Enfría el gas del aire acondicionado.", "Va delante del radiador."), ["radiador"], pos=(190, 40, 0), giro=IN, sujeta="4 pernos", grupos=("chasis", "electrico"), **F)
pieza("marcoVent", "Marco de los ventiladores", "cvMarcoVent", S, ("Marco plástico con dos aros.", "Dirige el aire de los ventiladores.", "Va detrás del radiador."), ["radiador"], pos=(180, 38, 0), giro=IN, sujeta="4 pernos", grupos=("chasis", "electrico"), mira=ARRIBA)
for i, dz in enumerate((-15.6, 15.6)):
    pieza(f"motorVent{i + 1}", f"Motor del ventilador {i + 1}", "cvForma", S, ("Motor eléctrico plano.", "Hace girar las aspas.", "Va al centro del aro."), ["marcoVent"], args=([["x", "negro", 4, 4, [1, 0, 0]], ["x", "zinc", 0.6, 3, [-2, 0, 0]]], {}, 1), pos=(178.6, 38, dz), giro=IN, tipo="motorVent", cantidad=2, sujeta="3 tornillos", mira=ARRIBA, grupos=("chasis", "electrico"))
    pieza(f"aspas{i + 1}", f"Aspas del ventilador {i + 1}", "krAspas", S, ("Hélice plástica.", "Jala aire a través del radiador cuando el vehículo va lento.", "Va en el eje del motor."), [f"motorVent{i + 1}"], args=(12.6,), pos=(176.4, 36.8, dz), giro=IN, tipo="aspas", cantidad=2, mira=ARRIBA, **C)
forma("depositoAgua", "Depósito del refrigerante", [["caja", "tanqueC", [17, 14, 11], [0, 0, 0], 2.4], ["y", "negroMate", 2.6, 2, [3, 8, 0]], ["tubo", "hule", [[-7, -6, 0], [-12, -10, -2], [-14, -14, -6]], 1.1]], S, ("Depósito plástico con tapón a presión.", "Guarda el refrigerante y saca el aire.", "Va del lado derecho."), ["rielDer"], pos=(156, 58, 41), sujeta="2 pernos", **C)
cable("mangueraSup", "Manguera de entrada al motor", "mangueraGruesa", S, [[178, 30, -30], [170, 34, -10], [160, 40, 4], [150, 46, 8.6]], ("Manguera de hule.", "Trae el agua fría del radiador al termostato.", "Va al frente del motor."), ["radiador"], "chasis", mira=ARRIBA)
cable("mangueraInf", "Manguera de salida del motor", "mangueraGruesa", S, [[176, 50, 30], [166, 56, 20], [156, 58, 8], [147, 56, 0]], ("Manguera de hule.", "Lleva el agua caliente al radiador.", "Va al frente del motor."), ["radiador"], "chasis", mira=ARRIBA)
cable("lineaAire", "Tubos del aire acondicionado", "tuboAluminio", S, [[186, 52, 30], [172, 50, 44], [140, 52, 45], [110, 56, 40], [92, 60, 26], [87, 60, 18]], ("Tubos de aluminio.", "Llevan el gas entre el compresor, el condensador y la cabina.", "Van por el lado derecho."), ["condensador", "cortafuego"], "chasis", mira=ARRIBA)

# ---------- Filtro de aire ----------
S = "Toma de aire"
forma("cajaFiltro", "Caja del filtro de aire", [["caja", "plastico", [20, 9, 46], [0, 0, 0], 2], ["caja", "plastico", [21, 1.4, 47], [0, 1.6, 0], 0.6], ["x", "plastico", 5, 5, [-11, 1, 0]]], S, ("Caja plástica ancha.", "Guarda el filtro y toma aire por debajo de la nariz.", "Va al frente, sobre el radiador."), ["soporteRadiador"], pos=(177, 62, 0), giro=(0, 0, -14), sujeta="2 abrazaderas", mira=ARRIBA, tapa=["filtroAire"], **C)
forma("filtroAire", "Filtro de aire", [["caja", "beige", [15, 3.4, 40], [0, 0, 0], 0.4], *[["caja", "blanco", [14.6, 3.8, 0.5], [0, 0, -18 + i * 3], 0] for i in range(13)], ["caja", "hule", [17, 1, 42], [0, 1.4, 0], 0.4]], S, ("Papel plegado con marco de hule.", "Detiene el polvo.", "Va dentro de su caja."), ["soporteRadiador"], pos=(177, 61.4, 0), giro=(0, 0, -14), mira=ARRIBA, **C)
forma("sensorMaf", "Sensor de flujo de aire", [["x", "aluminio", 4.8, 7], ["aro", "hule", 4.9, 0.4, [3, 0, 0], "x"], ["aro", "hule", 4.9, 0.4, [-3, 0, 0], "x"], ["caja", "negro", [4, 2.4, 4], [0, 5.4, 0], 0.5]], S, ("Tubo con un hilo caliente muy fino.", "Mide el aire que entra para calcular la gasolina.", "Va entre el filtro y el acelerador."), ["cajaFiltro"], pos=(160.6, 66.4, 0), mira=ARRIBA, sujeta="2 abrazaderas", grupos=("chasis", "electrico"))
forma("ductoAire", "Ducto de aire", [["tubo", "hule", [[157, 66.4, 0], [152, 67, 0], [148, 67.2, 0]], 4.9], ["aro", "zinc", 5.1, 0.3, [156, 66.5, 0], "x"], ["aro", "zinc", 5.1, 0.3, [149, 67.2, 0], "x"]], S, ("Tubo de hule.", "Lleva el aire medido al acelerador.", "Va delante del motor."), ["sensorMaf"], sujeta="2 abrazaderas", mira=ARRIBA, **C)
forma("bombaAir", "Bomba de aire del escape", [["x", "negro", 4, 11], ["x", "plastico", 4.6, 4, [6, 0, 0]], ["tubo", "hule", [[7, 3, 0], [6, 7, 4], [0, 9, 10]], 1.1]], S, ("Bomba eléctrica.", "Mete aire al escape en frío para que el catalizador caliente rápido.", "Va delante de la rueda derecha."), ["rielDer"], pos=(182, 32, 40), sujeta="3 tornillos", mira=FRENTE, grupos=("chasis", "electrico"))
