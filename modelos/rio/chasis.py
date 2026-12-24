"""Suspension, direccion, frenos, ruedas, escape, combustible y refrigeracion."""
from math import cos, pi, radians, sin

from ._rio import ARRIBA, DEBAJO, DERECHA, FRENTE, IZQUIERDA, cable, forma, par, pieza, varias

C = {"grupos": "chasis"}
B = {"grupos": "chasis", "mira": DEBAJO}
X, XT, Y, ZR = 128.5, -128.5, 31, 75.5

# ---------- Suspension delantera ----------
S = "Suspensión delantera"
pieza("puenteDel", "Puente delantero", "krPuenteDel", S, ("Marco de acero.", "Sostiene la dirección, los brazos de suspensión y el apoyo trasero del motor.", "Va detrás y debajo del motor."), ["pisoDel", "faldonDer", "faldonIzq"], sujeta="4 pernos", **B)
par("brazoInf", "Brazo inferior delantero", "krBrazoInf", S, ("Brazo de acero en forma de A.", "Guía la rueda cuando sube y baja.", "Va del puente a la mangueta."), ["puenteDel"], sujeta="pernos pasantes", **C)
par("bujeInf1", "Buje trasero del brazo inferior", [["torno", "hule", [[0.9, -2], [2.9, -2], [2.9, 2.2], [0.9, 2.2], [0.9, -2]], [0, 0, 0], "y"], ["y", "zinc", 0.8, 6], ["y", "zinc", 1.4, 0.8, [0, 3, 0], 1.4, 6]], S, ("Cilindro grueso de hule con centro de acero.", "Absorbe los golpes de los baches.", "Va en la parte trasera del brazo."), ["brazoInf*"], pos=(108, 21.4, 48.6), igual=True, **C)
par("bujeInf2", "Buje delantero del brazo inferior", [["torno", "hule", [[0.9, -3.3], [2.4, -3.3], [2.4, 3.3], [0.9, 3.3], [0.9, -3.3]], [0, 0, 0], "x"], ["x", "zinc", 0.7, 8.6], ["x", "zinc", 1.3, 0.8, [4.2, 0, 0], 1.3, 6]], S, ("Cilindro de hule con centro de acero.", "Deja que el brazo suba y baje.", "Va en la parte delantera del brazo."), ["brazoInf*"], pos=(135, 21.4, 48), igual=True, **C)
par("rotula", "Rótula inferior", [["y", "hierro", 2.1, 2.6], ["y", "aceroPulido", 0.9, 4.6, [0, 3, 0]], ["torno", "hule", [[1.9, 1.2], [2.2, 1.9], [1, 3]], [0, 0, 0], "y"], ["y", "zinc", 1.2, 0.8, [0, -1.6, 0], 1.2, 6]], S, ("Esfera de acero dentro de una copa.", "Deja girar y oscilar la rueda.", "Une el brazo inferior con la mangueta."), ["brazoInf*"], genero="a", pos=(X, 21, 68.6), igual=True, sujeta="1 tuerca con pasador", **C)
par("mangueta", "Mangueta delantera", "krManguetaDel", S, ("Pieza de hierro fundido.", "Sostiene la maza de la rueda y gira con la dirección.", "Va entre el brazo inferior y el amortiguador."), ["rotula*"], genero="a", **C)
par("rodRueda", "Rodamiento de la rueda delantera", [["rodamiento", "acero", 3.85, 2.65, -1.9, 1.9]], S, ("Rodamiento doble sellado.", "Deja girar la rueda.", "Va a presión en la mangueta."), ["mangueta*"], pos=(X, Y, 72.4), igual=True, sujeta="1 seguro", **C)
for suf, s, lado, mira in (("Der", 1, "derecha", DERECHA), ("Izq", -1, "izquierda", IZQUIERDA)):
    for pref, donde, x in (("Del", "delantera", X), ("Tras", "trasera", XT)):
        pieza(f"maza{pref}{suf}", f"Maza {donde} {lado}", "krMaza", "Suspensión delantera" if x > 0 else "Suspensión trasera", ("Plato de acero con cuatro espárragos.", "Es la base donde se atornilla la rueda.", "Va dentro del rodamiento."),
              [f"rodRueda{suf}" if x > 0 else f"rodRuedaTras{suf}"], pos=(x, Y, s * 69.5), giro=(0, 0 if s > 0 else 180, 0), tipo="maza", cantidad=4, sujeta="la tuerca del semieje" if x > 0 else "la tuerca de la punta de eje", mira=mira, **C)
# El amortiguador se inclina hacia adentro y hacia atras. u es la altura a lo largo de su varilla.
AX, AZ = -9.5, 4.4


def puntal(u):
    a, c = radians(-AX), radians(AZ)
    return round(X - u * sin(c), 2), round(39 + u * cos(c) * cos(a), 2), round(63.6 - u * cos(c) * sin(a), 2)


P = {"giro": (AX, 0, AZ), **C}
par("puntal", "Amortiguador delantero", "krPuntal", S, ("Amortiguador tipo McPherson.", "Frena el rebote del resorte y sirve de eje de giro a la rueda.", "Va de la mangueta a la torre de la carrocería."), ["mangueta*"], pos=puntal(0), sujeta="2 pernos abajo", **P)
par("asientoInf", "Asiento inferior del resorte", [["torno", "hule", [[5, 0], [7, 0], [7.2, 0.7], [5, 0.7], [5, 0]], [0, 0, 0], "y"]], S, ("Anillo de hule.", "Evita que el resorte haga ruido.", "Va en el plato del amortiguador."), ["puntal*"], pos=puntal(24), igual=True, **P)
par("resorteDel", "Resorte delantero", "krForma", S, ("Resorte de acero en espiral.", "Soporta el peso y absorbe los baches.", "Rodea al amortiguador."), ["asientoInf*"], args=([["resorte", "cuadro", 6, 0, 17.4, 4.4, 0.62]], {}), pos=puntal(24.8), **P)
par("topeDel", "Tope de hule del amortiguador", [["y", "espuma", 2, 5, [0, 2.6, 0]], ["fuelle", "hule", 2.7, 2.3, 9, 5, "y"]], S, ("Tope de espuma con fuelle de hule.", "Amortigua el golpe al llegar al final y protege la varilla.", "Va en la varilla."), ["puntal*"], pos=puntal(32), igual=True, **P)
par("asientoSup", "Asiento superior del resorte", [["torno", "cuadro", [[1.4, 0], [7, 0], [7.2, -0.8], [6.4, -1], [6, -0.5], [1.4, -0.5], [1.4, 0]], [0, 0, 0], "y"]], S, ("Plato de acero con hule.", "Recibe el resorte por arriba.", "Va bajo el soporte superior."), ["resorteDel*"], pos=puntal(43.2), igual=True, **P)
par("rodPuntal", "Rodamiento del amortiguador", [["torno", "plastico", [[1.8, 0], [4.6, 0], [4.6, 0.9], [1.8, 0.9], [1.8, 0]], [0, 0, 0], "y"]], S, ("Rodamiento plano.", "Deja girar el resorte con la dirección.", "Va sobre el asiento superior."), ["asientoSup*"], pos=puntal(43.3), igual=True, **P)
par("soportePuntal", "Soporte superior del amortiguador", [["torno", "hule", [[1, 0], [5, 0], [5.4, 1.2], [2.4, 2.4], [1, 2.4], [1, 0]], [0, 0, 0], "y"], ["y", "zinc", 7.6, 0.4, [0, 0.2, 0]], *[["y", "zinc", 0.5, 2, [6.4 * cos(i * 2.094 + 0.5), 1.2, 6.4 * sin(i * 2.094 + 0.5)]] for i in range(3)], ["y", "zinc", 1.3, 1, [0, 3, 0], 1.3, 6]], S, ("Aislador de hule y acero con tres espárragos.", "Une el amortiguador con la carrocería sin pasar ruido.", "Va en la torre del compartimiento del motor."), ["rodPuntal*"], pos=puntal(44.4), igual=True, sujeta="3 tuercas arriba y 1 al centro", **P)
pieza("estabDel", "Barra estabilizadora delantera", "sfBarra", S, ("Barra de acero doblada.", "Reduce la inclinación en las curvas.", "Va del puente a los dos amortiguadores."), ["puenteDel"], args=([[122, 34, 57], [114, 31, 57], [101, 30, 52], [98, 30, 40], [98, 30, 14]], 1.05), sujeta="2 abrazaderas", **B)
par("bujeEstDel", "Buje y abrazadera de la barra delantera", [["caja", "hule", [3.8, 3.8, 3.4], [0, 0, 0], 1], ["caja", "zinc", [8, 0.5, 3], [0, -2, 0], 0.2], ["caja", "zinc", [4.4, 4.2, 2.4], [0, 0.3, 0], 1]], S, ("Bloque de hule con abrazadera.", "Sujeta la barra y la deja girar.", "Va sobre el puente."), ["estabDel"], pos=(98, 30, 33), igual=True, sujeta="2 pernos", **C)
par("bieletaDel", "Bieleta de la barra delantera", [["y", "cuadro", 0.55, 20, [0, 10, 0]], ["z", "hierro", 1.4, 2], ["z", "hierro", 1.4, 2, [0, 20, 0]], ["z", "zinc", 0.6, 4, [0, 0, 1.4]], ["z", "zinc", 0.6, 4, [0, 20, 1.4]]], S, ("Varilla con dos rótulas.", "Une la barra estabilizadora con el amortiguador.", "Va casi vertical."), ["estabDel", "puntal*"], genero="a", pos=(122, 34, 59.4), igual=True, sujeta="2 tuercas", **C)

# ---------- Suspension trasera ----------
S = "Suspensión trasera"
pieza("ejeTras", "Eje trasero de torsión", "krEjeTras", S, ("Dos brazos unidos por una viga que se tuerce.", "Lleva las dos ruedas traseras y hace también de barra estabilizadora.", "Va debajo del piso trasero."), ["piso", "pisoTras"], sujeta="2 pernos pasantes", **B)
par("bujeEje", "Buje del eje trasero", [["torno", "hule", [[1, -3.6], [3.1, -3.6], [3.1, 3.6], [1, 3.6], [1, -3.6]]], ["z", "zinc", 0.8, 10], ["z", "zinc", 1.4, 0.9, [0, 0, 5.2], 1.4, 6]], S, ("Cilindro de hule con centro de acero.", "Deja que el eje suba y baje, y aísla el ruido.", "Va en la punta delantera de cada brazo."), ["ejeTras"], pos=(-81, 34, 55), igual=True, sujeta="1 perno", **C)
par("soporteEje", "Soporte del eje trasero", [["caja", "chasis", [9, 11, 0.6], [0, 1.6, 4.4], 0.3], ["caja", "chasis", [9, 11, 0.6], [0, 1.6, -4.4], 0.3], ["caja", "chasis", [15, 0.7, 11], [0, 7, 0], 0.3], ["perno", "zinc", [-6, 6.6, 3], "-y", 0.5], ["perno", "zinc", [6, 6.6, 3], "-y", 0.5], ["perno", "zinc", [-6, 6.6, -3], "-y", 0.5], ["perno", "zinc", [6, 6.6, -3], "-y", 0.5]], S, ("Horquilla de acero.", "Une el eje con la carrocería.", "Va atornillada debajo del piso."), ["piso", "ejeTras"], pos=(-81, 34, 55), igual=True, sujeta="4 pernos", **C)
par("rodRuedaTras", "Rodamiento y punta de eje trasera", [["z", "hierro", 5, 1.2, [0, 0, -5]], ["rodamiento", "acero", 4, 2.65, -4.4, 1.6], ["z", "aceroPulido", 1.4, 9, [0, 0, 1.4]], *[["perno", "zinc", [3.6 * cos(i * 1.571 + 0.78), 3.6 * sin(i * 1.571 + 0.78), -5.7], "-z", 0.5] for i in range(4)]], S, ("Eje corto con rodamiento sellado.", "Deja girar la rueda trasera.", "Va atornillado al plato del eje trasero."), ["ejeTras"], pos=(XT, Y, 70), igual=True, sujeta="4 pernos", **C)
par("tuercaTras", "Tuerca de la rueda trasera", [["z", "zinc", 2, 1.2, [0, 0, 0], 2, 6], ["z", "zinc", 2.3, 0.3, [0, 0, -0.7]]], S, ("Tuerca grande con seguro.", "Aprieta la maza trasera.", "Va en la punta de eje."), ["mazaTras*"], genero="a", pos=(XT, Y, 80), igual=True, **C)
par("resorteTras", "Resorte trasero", "krForma", S, ("Resorte de acero más ancho al centro.", "Soporta el peso de atrás.", "Va entre el eje y el piso."), ["padInf*"], args=([["resorte", "cuadro", 5.2, 0, 14.6, 4.4, 0.62]], {}), pos=(-122, 24.6, 38), **C)
for cl, n, y, ap in (("padInf", "inferior", 23.6, "ejeTras"), ("padSup", "superior", 39.4, "resorteTras*")):
    par(cl, f"Asiento {n} del resorte trasero", [["torno", "hule", [[2.4, 0], [6.2, 0], [6.2, 1], [2.4, 1], [2.4, 0]], [0, 0, 0], "y"]], S, ("Anillo de hule.", "Evita ruido entre el resorte y el metal.", f"Va en el extremo {n} del resorte."), [ap], pos=(-122, y, 38), igual=True, **C)
par("amortTras", "Amortiguador trasero", "sfAmortiguador", S, ("Cilindro con aceite y gas.", "Frena el rebote del resorte.", "Va del eje al paso de rueda."), ["ejeTras", "costadoInt*"], args=(50, 2.3, 0.7), pos=(-136.4, 27, 55), sujeta="1 perno abajo y 1 tuerca arriba", **C)
par("topeTras", "Tope del amortiguador trasero", [["y", "espuma", 1.9, 6], ["y", "hule", 2.6, 1, [0, 3.4, 0]]], S, ("Tope de espuma con tapa.", "Amortigua el golpe final.", "Va en la varilla."), ["amortTras*"], pos=(-136.4, 72, 55), igual=True, **C)

# ---------- Frenos ----------
S = "Frenos"
for pref, donde, x, r, g, hr, hh, zd, a, pis, giro, ap in (("Del", "delantero", X, 12.8, 2.2, 7.2, 4, 71.9, 28, 2.7, 0, "mangueta"), ("Tras", "trasero", XT, 13.1, 1, 7.2, 5, 72.1, 22, 1.7, 180, "eje")):
    for suf, s in (("Der", 1), ("Izq", -1)):
        lado, mira = ("derecho", DERECHA) if s > 0 else ("izquierdo", IZQUIERDA)
        k, E = f"{pref}{suf}", {"grupos": "chasis", "mira": mira}
        base = f"mangueta{suf}" if x > 0 else "ejeTras"
        rot = (0, 0 if s > 0 else 180, giro if s > 0 else 180 - giro)

        def z(v):
            return (x, Y, s * v)
        pieza(f"protector{k}", f"Protector del disco {donde} {lado}", "sfProtectorDisco", S, ("Lámina en forma de disco.", "Protege el freno del agua y las piedras.", "Va detrás del disco."), [base], args=(13.6,), pos=z(66.6), giro=rot, sujeta="3 tornillos", tipo=f"protector{pref}", cantidad=2, **E)
        pieza(f"disco{k}", f"Disco de freno {donde} {lado}", "krDiscoFreno", S, (f"Disco de hierro {'ventilado de 25.6 cm' if x > 0 else 'macizo de 26.2 cm'}.", "Las pastillas lo aprietan para detener la rueda.", "Va sobre la maza."), [f"maza{k}"], args=(r, g, hr, hh), pos=z(zd + g), giro=(0, 0 if s > 0 else 180, 0), tipo=f"disco{pref}", cantidad=2, sujeta="2 tornillos", **E)
        m, F = z(zd + g / 2), {"giro": rot, "cantidad": 2, **E}
        pieza(f"porta{k}", f"Portamordaza {donde} {lado}", "sfPortaMordaza", S, ("Marco de hierro.", "Sostiene las pastillas y recibe la fuerza del frenado.", "Va atornillado detrás del disco."), [f"disco{k}", base], args=(r, a), pos=m, sujeta="2 pernos", tipo=f"porta{pref}", **F)
        for q, (fuera, n) in enumerate(((False, "interior"), (True, "exterior"))):
            pieza(f"pastilla{k}{q + 1}", f"Pastilla {n} del freno {donde} {lado}", "sfPastilla", S, ("Placa de acero con material de fricción.", "Aprieta el disco para frenar.", "Va en el portamordaza."), [f"porta{k}"], args=(r, a, fuera), pos=z(zd + g / 2 + (g / 2 if fuera else -g / 2)), tipo=f"pastilla{pref}{q}", **F)
        pieza(f"mordaza{k}", f"Mordaza {'delantera' if x > 0 else 'trasera'} {'derecha' if s > 0 else 'izquierda'}", "sfMordaza", S, ("Pinza de hierro con un pistón y tornillo de purga.", "Empuja las pastillas contra el disco.", "Va sobre el portamordaza."), [f"porta{k}", f"pastilla{k}1", f"pastilla{k}2"], args=(r, a, pis), pos=m, sujeta="2 pernos guía con fuelles", tipo=f"mordaza{pref}", tapa=[f"pastilla{k}1", f"pastilla{k}2"], **F)
        px = x + (r - 2.6) * (1 if x > 0 else -1)
        forma(f"pistonFreno{k}", f"Pistón de la mordaza {'delantera' if x > 0 else 'trasera'} {'derecha' if s > 0 else 'izquierda'}", [["torno", "aceroPulido", [[0, -2.4], [pis, -2.4], [pis, 0.4], [pis - 0.5, 0.4], [pis - 0.5, -1.8], [0, -1.8]]], ["aro", "hule", pis + 0.05, 0.14, [0, 0, -1.4]]], S,
              ("Cilindro de acero con sello de hule.", "El líquido de frenos lo empuja contra la pastilla.", "Va dentro de la mordaza."), [f"mordaza{k}"], pos=(px, Y, s * (zd + g / 2 - 3.6)), giro=(0, 0 if s > 0 else 180, 0), tipo=f"pistonFreno{pref}", cantidad=2, **E)
        if x < 0:
            pieza(f"palancaMordaza{suf}", f"Palanca del freno de mano {lado}", "krMordazaTras", S, ("Palanca con resorte.", "Empuja el pistón cuando se jala el freno de mano.", "Va en la mordaza trasera."), [f"mordaza{k}"], pos=(px, Y, s * (zd - 6)), giro=(0, 0 if s > 0 else 180, 0), tipo="palancaMordaza", cantidad=2, **E)
        forma(f"sensorAbs{k}", f"Sensor de velocidad de la rueda {'delantera' if x > 0 else 'trasera'} {'derecha' if s > 0 else 'izquierda'}", [["y", "negro", 0.8, 3], ["caja", "negro", [3, 1, 1.8], [1, 1.4, 0], 0.3], ["perno", "acero", [2, 1.9, 0], "+y", 0.36]], S, ("Sensor magnético.", "Avisa al ABS si la rueda se bloquea.", "Va junto al rodamiento de la rueda."), [base], pos=(x - 3, Y + 6.4, s * 66), tipo="sensorAbs", cantidad=4, sujeta="1 perno", grupos=("chasis", "electrico"), mira=mira)
pieza("servofreno", "Servofreno", "sfServofreno", S, ("Tambor de acero con un diafragma.", "Usa el vacío del motor para multiplicar la fuerza del pie.", "Va en la pared cortafuego, frente al conductor."), ["cortafuego"], pos=(107, 74, -40), sujeta="4 tuercas", mira=ARRIBA, **C)
pieza("cilindroMaestro", "Cilindro maestro con depósito", "sfCilindroMaestro", S, ("Cilindro de aluminio con dos circuitos y depósito plástico.", "Convierte la fuerza del pedal en presión de líquido.", "Va al frente del servofreno."), ["servofreno"], pos=(121, 74, -40), sujeta="2 tuercas", mira=ARRIBA, **C)
pieza("pedalFreno", "Pedal del freno", "sfPedal", S, ("Palanca de acero con hule.", "Acciona el servofreno.", "Va bajo el tablero, entre el embrague y el acelerador."), ["cortafuego"], args=(True,), pos=(86, 60, -36), sujeta="4 tuercas", grupos=("chasis", "interior"))
pieza("moduloAbs", "Módulo hidráulico del ABS", "sfAbs", S, ("Bloque de aluminio con motor, válvulas y computadora.", "Suelta y aplica cada freno para que la rueda no se bloquee, y ayuda a evitar derrapes.", "Va en el compartimiento del motor."), ["faldonDer"], pos=(108, 62, 44), sujeta="3 pernos sobre hule", grupos=("chasis", "electrico"), mira=ARRIBA)
L = ("Tubo de acero delgado.", "Lleva el líquido de frenos a presión.")
cable("lineaAbs", "Tubos del cilindro maestro al ABS", "tuboAcero", S, [[121, 74, -37], [114, 68, -24], [103, 62, 0], [104, 67, 34], [107, 67.4, 42]], (*L, "Van por la pared cortafuego."), ["cilindroMaestro", "moduloAbs"], "chasis", mira=ARRIBA)
for clave, nom, ruta, ap in (
    ("lineaDelDer", "Tubo y manguera del freno delantero derecho", [[110, 67.4, 45], [116, 58, 52], [126, 48, 55], [137, 39, 60], [139, 34, 66]], "mordazaDelDer"),
    ("lineaDelIzq", "Tubo y manguera del freno delantero izquierdo", [[108, 67.4, 42], [101.5, 60, 10], [102, 58, -30], [116, 54, -52], [137, 39, -60], [139, 34, -66]], "mordazaDelIzq"),
    ("lineaTrasDer", "Tubo y manguera del freno trasero derecho", [[105, 67.4, 44], [101.5, 40, 40], [92, 24, 34], [60, 20.6, 33], [-50, 20.6, 33], [-74, 25, 42], [-104, 39.4, 54], [-126, 40, 60], [-139, 34, 66]], "mordazaTrasDer"),
    ("lineaTrasIzq", "Tubo y manguera del freno trasero izquierdo", [[105, 67.4, 42], [101.5, 40, 30], [92, 24, 31], [60, 20.2, 31], [-46, 20.2, 31], [-60, 20.4, 0], [-64, 21, -40], [-80, 28, -51], [-104, 39.4, -54], [-126, 40, -60], [-139, 34, -66]], "mordazaTrasIzq")):
    cable(clave, nom, "tuboAcero", S, ruta, (*L, "Va por debajo del piso."), ["moduloAbs", ap], "chasis", mira=DEBAJO)
forma("palancaFreno", "Palanca del freno de mano", [["tubo", "interiorOscuro", [[0, 0, 0], [6, 2.4, 0], [15, 5.4, 0]], 1.4], ["tubo", "interiorOscuro", [[15, 5.4, 0], [25, 8.4, 0]], 1.8], ["caja", "acero", [9, 6, 0.6], [0, -1, 1.6], 0.3], ["x", "cromo", 0.7, 1.2, [25.6, 8.6, 0]]], S, ("Palanca con trinquete y botón.", "Jala los cables del freno de mano.", "Va entre los asientos delanteros."), ["piso"], pos=(-26, 45, -5.4), sujeta="2 pernos", grupos=("chasis", "interior"), mira=ARRIBA)
for suf, s in (("Der", 1), ("Izq", -1)):
    cable(f"cableMano{suf}", f"Cable del freno de mano {'derecho' if s > 0 else 'izquierdo'}", "control", S, [[-28, 43, s * 1.4 - 5.4], [-42, 38, s * 5], [-52, 22, s * 27], [-60, 20.4, s * 40], [-80, 26, s * 50], [-112, 25, s * 49], [-130, 32, s * 57], [-138, 36, s * 63]], ("Cable de acero con funda.", "Aprieta las pastillas traseras.", "Va de la palanca a la rueda."), ["palancaFreno", f"palancaMordaza{suf}"], "chasis", mira=DEBAJO)

# ---------- Direccion ----------
S = "Dirección"
XC, YC = 108, 30
pieza("cremallera", "Caja de dirección", "krCremallera", S, ("Cremallera de acero en una caja de aluminio.", "Convierte el giro del volante en movimiento lateral.", "Va sobre el puente, detrás del motor."), ["puenteDel"], pos=(XC, YC, 0), sujeta="4 pernos", **B)
par("fuelleDir", "Fuelle de la dirección", [["fuelle", "hule", 3, 1.9, 10, 6]], S, ("Fuelle de hule con abrazaderas.", "Protege la cremallera del polvo.", "Va en cada punta de la caja."), ["cremallera"], pos=(XC, YC, 36), **C)
par("axial", "Barra axial de la dirección", [["z", "acero", 0.85, 22], ["z", "hierro", 1.7, 3, [0, 0, -10]]], S, ("Barra con rótula y rosca.", "Pasa el movimiento de la cremallera a la rueda.", "Va dentro del fuelle."), ["cremallera"], genero="a", pos=(109, 30.6, 52), giro=(-2, 3, 0), **C)
par("terminal", "Terminal de la dirección", [["z", "hierro", 1.2, 6, [0, 0, -3]], ["y", "hierro", 1.9, 2.4, [2, 0, 3]], ["y", "aceroPulido", 0.8, 4, [2, 2, 3]], ["caja", "hierro", [3.4, 1.8, 4], [1, 0, 1], 0.6]], S, ("Rótula con rosca.", "Mueve la mangueta. Su rosca ajusta la alineación.", "Va en la punta de la barra axial."), ["axial*", "mangueta*"], pos=(110.4, 31, 65.6), sujeta="1 tuerca con pasador", **C)
pieza("columna", "Columna de dirección con motor eléctrico", "krColumna", S, ("Tubo con eje interior, ajuste de altura y un motor eléctrico.", "Une el volante con la caja y ayuda a girarlo, sin bomba ni aceite.", "Va bajo el tablero."), ["cortafuego"], pos=(84, 63.6, -36), sujeta="4 pernos", grupos=("chasis", "interior", "electrico"))
forma("ejeIntermedio", "Eje intermedio de la dirección", [["tubo", "aceroPulido", [[0, 0, 0], [12, -14, 5], [24.4, -27, 11]], 0.9], ["caja", "hierro", [3.2, 4, 3.2], [0.4, -0.6, 0], 0.8], ["caja", "hierro", [3.2, 4, 3.2], [23.6, -26, 10.6], 0.8]], S, ("Eje corto con dos juntas en cruz.", "Pasa el giro de la columna a la caja.", "Atraviesa la pared cortafuego."), ["columna", "cremallera"], pos=(84, 63.4, -36), sujeta="2 pernos", **C)
pieza("volante", "Volante", "krVolante", S, ("Aro acolchado con tres radios y teclas para el audio y el teléfono.", "Dirige el vehículo.", "Va en la punta de la columna."), ["columna"], pos=(37, 90.8, -36), giro=(-90, -60, -90), acostar="z", sujeta="1 tuerca", grupos=("chasis", "interior"), mira=(-1, 0.5, 0.2))

# ---------- Ruedas ----------
S = "Ruedas"
for k, donde, x, s in (("DelDer", "delantera derecha", X, 1), ("DelIzq", "delantera izquierda", X, -1), ("TrasDer", "trasera derecha", XT, 1), ("TrasIzq", "trasera izquierda", XT, -1)):
    E = {"grupos": "chasis", "mira": DERECHA if s > 0 else IZQUIERDA}
    g, zc = (0, 0 if s > 0 else 180, 0), s * ZR
    pieza(f"rin{k}", f"Rin de aluminio, rueda {donde}", "krRin", S, ("Rin de aleación de 15 × 5.5 pulgadas, de ocho rayos.", "Sostiene la llanta y deja pasar aire a los frenos.", "Va en la maza."), [f"disco{k}", f"mordaza{k}"], pos=(x, Y, zc), giro=g, tipo="rin", cantidad=4, **E)
    pieza(f"llanta{k}", f"Llanta 185/65 R15, rueda {donde}", "krLlanta", S, ("Llanta radial de 62 cm de diámetro.", "Da agarre y absorbe los baches.", "Va montada en el rin."), [f"rin{k}"], pos=(x, Y, zc), giro=g, tipo="llanta", cantidad=4, **E)
    forma(f"valvulaAire{k}", f"Válvula de aire, rueda {donde}", [["z", "hule", 0.5, 2.6], ["z", "laton", 0.36, 0.8, [0, 0, 1.6]]], S, ("Válvula de hule.", "Permite inflar la llanta.", "Va en el rin."), [f"rin{k}"], pos=(x + 16.6 * s, Y + 1, zc + s * 5), giro=g, tipo="valvulaAire", cantidad=5, **E)
    for i in range(4):
        a = i * pi / 2 + pi / 4
        pieza(f"tuerca{k}{i + 1}", f"Tuerca de la rueda {donde} {i + 1}", "sfTuercaRueda", S, ("Tuerca cromada cónica.", "Aprieta el rin contra la maza.", "Va en un espárrago de la maza."), [f"rin{k}"], pos=(x + s * 5 * cos(a), Y + 5 * sin(a), zc + s * 4.4), giro=g, tipo="tuercaRueda", cantidad=16, **E)
    pieza(f"tapaRin{k}", f"Tapa central, rueda {donde}", "krTapaRin", S, ("Tapa negra con el nombre de la marca.", "Cubre la tuerca del eje.", "Va a presión al centro del rin."), [f"rin{k}"], pos=(x, Y, zc), giro=g, tipo="tapaRin", cantidad=4, **E)
RP = {"pos": (-176, 35.4, 0), "giro": (-90, 0, 0), "grupos": "chasis", "mira": ARRIBA}
pieza("rinRep", "Rin de acero de repuesto", "krRinTemporal", S, ("Rin angosto de acero pintado de negro.", "Sirve para llegar al taller si se pincha una llanta.", "Va en el hueco del piso de la cajuela."), ["pisoTras"], **RP)
pieza("llantaRep", "Llanta temporal T125/80 D15", "krLlantaTemporal", S, ("Llanta angosta.", "Reemplaza por poco tiempo a una llanta pinchada, a baja velocidad.", "Va montada en el rin de acero."), ["rinRep"], **RP)
forma("mariposaRep", "Tuerca del repuesto", [["y", "zinc", 0.5, 13, [0, -5, 0]], ["y", "negro", 3.4, 1, [0, 0, 0]], ["caja", "negro", [8, 1.6, 1.4], [0, 1, 0], 0.5]], S, ("Tornillo con cabeza de mariposa.", "Sujeta la llanta de repuesto.", "Va al centro del rin."), ["rinRep"], pos=(-176, 38.6, 0), mira=ARRIBA, **C)

# ---------- Escape ----------
S = "Sistema de escape"
G = ("Tubo de acero aluminizado.",)
ZE = 27.6
pieza("tuboDel", "Tubo delantero", "sfTubo", S, (*G, "Lleva los gases desde el catalizador hasta debajo del piso.", "Baja por detrás del motor."), ["motorArmado", "puenteDel"], args=([[128.3, 37, 14], [126.5, 36.6, 14], [120, 37, 14], [115.4, 31, 14], [114, 23, 14], [109, 17.6, 12], [98, 17.2, 6], [88, 21, 1], [78, 25, 0]], 2.3, [[[128.3, 37.6, 14], "y"], [[78, 25, 0], "x"]]), sujeta="2 tuercas con resorte", **B)
forma("juntaTuboDel", "Junta del tubo delantero", [["torno", "grafito", [[2.4, -0.4], [3.6, -0.4], [3.1, 0.5], [2.4, 0.5], [2.4, -0.4]], [0, 0, 0], "y"]], S, ("Anillo de grafito.", "Sella la unión y deja que el motor se mueva un poco.", "Va entre el catalizador y el tubo."), ["tuboDel"], pos=(128.3, 38.3, 14), **B)
forma("tuboFlexible", "Tubo flexible", [["fuelle", "acero", 3.4, 3.4, 13, 9, "x"], ["x", "galvanizado", 2.9, 2, [-6.4, 0, 0]], ["x", "galvanizado", 2.9, 2, [6.4, 0, 0]]], S, ("Tubo de malla de acero.", "Absorbe el movimiento del motor para que el escape no se raje.", "Va después del tubo delantero."), ["tuboDel"], pos=(70.6, 25.4, 0), **B)
pieza("tuboCentral", "Tubo central", "sfTubo", S, (*G, "Lleva los gases hacia atrás.", "Va por el túnel del piso y luego por la derecha del tanque."), ["tuboFlexible"], args=([[64, 26, 0], [40, 27, 0], [0, 26, 0], [-34, 24, 6], [-54, 22, ZE - 1], [-76, 21.6, ZE], [-104, 21.6, ZE], [-128, 23, ZE + 1], [-146, 26, 38], [-164, 28, 47]], 2, [[[64, 26, 0], "x"]]), **B)
pieza("resonador", "Resonador", "sfSilenciador", S, ("Caja de acero con tubo perforado.", "Reduce parte del ruido.", "Va a la mitad del vehículo, en el túnel."), ["tuboCentral"], args=(34, 12, 9), pos=(12, 26.4, 0), **B)
pieza("silenciador", "Silenciador trasero", "sfSilenciador", S, ("Caja de acero con cámaras y tubos perforados.", "Reduce el ruido del escape.", "Va atrás, del lado derecho."), ["tuboCentral"], args=(38, 18, 13), pos=(-183, 28, 48), **B)
pieza("colaEscape", "Cola del escape", "sfTubo", S, (*G, "Saca los gases hacia atrás.", "Va al final del silenciador, debajo de la defensa."), ["silenciador"], args=([[-201, 27, 50], [-206, 24.4, 50.6], [-210, 20, 51]], 1.9, []), **B)
varias("gomaEscape", "Goma del escape", [["caja", "hule", [2.4, 5.6, 2.4], [0, 0, 0], 1.1], ["z", "acero", 0.5, 7, [0, 1.8, 0]], ["z", "acero", 0.5, 7, [0, -1.8, 0]]], S, ("Soporte de hule.", "Cuelga el escape y evita que pase la vibración.", "Va entre el escape y el piso."), [(34, 31.6, 0), (-48, 27, 19), (-160, 34, 46), (-203, 32.6, 51)], lambda i: [("tuboCentral", "tuboCentral", "silenciador", "silenciador")[i]], **B)
for cl, nom, pts, pos in (("escudoTunel", "Protector de calor del túnel", [[-30, -11], [30, -11], [30, 11], [-30, 11]], (34, 32.6, 0)), ("escudoSilenciador", "Protector de calor del silenciador", [[-17, -11], [17, -11], [17, 9], [-17, 9]], (-183, 37, 48))):
    forma(cl, nom, [["placa", "aluminio", pts, -0.12, 0.12, 2, [], 0.05], *[["perno", "zinc", [k * (pts[1][0] - 3), -0.1, 0], "-y", 0.4] for k in (-1, 1)]], S, ("Lámina de aluminio.", "Evita que el calor del escape llegue al piso.", "Va entre el escape y la carrocería."), ["piso" if "Tunel" in cl else "pisoTras"], pos=pos, sujeta="tuercas", **B)

# ---------- Combustible ----------
S = "Combustible"
pieza("tanque", "Tanque de combustible", "krTanque", S, ("Tanque de 43 litros.", "Guarda la gasolina.", "Va debajo del asiento trasero."), ["piso", "pisoTras"], sujeta="2 cinchos", **B)
varias("cincho", "Cincho del tanque", [["tubo", "zinc", [[0, 18, -54], [0, 2, -53], [0, -0.4, -48], [0, -1, -16], [0, -0.4, 18], [0, 2, 21.6], [0, 18, 22.4]], 0.45]], S, ("Banda de acero.", "Sujeta el tanque contra el piso.", "Pasa por debajo del tanque."), [(-71, 22.4, 0), (-87, 22.4, 0)], ["tanque"], sujeta="2 pernos", **B)
pieza("bombaGasolina", "Bomba de gasolina con flotador", "sfBombaGasolina", S, ("Bomba eléctrica con filtro y flotador.", "Envía gasolina al motor y mide cuánta queda.", "Va dentro del tanque."), ["tanque"], pos=(-79, 40, -10), sujeta="1 aro de seguridad", grupos=("chasis", "electrico"), mira=ARRIBA)
forma("aroBomba", "Aro de la bomba de gasolina", [["torno", "zinc", [[6.6, 0], [8, 0], [8, 0.6], [6.6, 0.6], [6.6, 0]], [0, 0, 0], "y"], *[["caja", "zinc", [1.6, 0.9, 1], [7.4 * cos(i * 1.047), 0.6, 7.4 * sin(i * 1.047)], 0.1] for i in range(6)]], S, ("Aro de acero con dientes.", "Sujeta la bomba al tanque.", "Va encima de la bomba."), ["bombaGasolina"], pos=(-79, 40.6, -10), mira=ARRIBA, **C)
forma("bocaTanque", "Boca de llenado", [["tubo", "cuadro", [[0, 0, 0], [-10, 8, -5], [-26, 34, -10], [-41, 57, -21]], 1.9], ["tubo", "hule", [[4, -1, 1], [-4, 3, -2]], 2.4], ["tubo", "hule", [[2, 3, 4], [-10, 14, 0], [-32, 50, -9]], 0.8]], S, ("Tubo de acero con respiradero.", "Lleva la gasolina desde la boca hasta el tanque.", "Va del lado izquierdo."), ["tanque"], pos=(-97, 34, -48), sujeta="abrazaderas y pernos", mira=IZQUIERDA, **C)
forma("tapaTanque", "Tapón de la gasolina", [["z", "negro", 3.2, 2], ["caja", "negro", [5.2, 1.5, 2], [0, 0, 1.6], 0.5]], S, ("Tapón con rosca y válvula.", "Cierra la boca del tanque y conserva los vapores.", "Va detrás de la puerta de la gasolina."), ["bocaTanque"], pos=(-138, 91, -70), giro=(0, 180, 0), mira=IZQUIERDA, **C)
pieza("canister", "Filtro de vapores", "krCarbon", S, ("Caja con carbón activado.", "Guarda los vapores de gasolina para quemarlos después.", "Va debajo del piso trasero."), ["pisoTras"], pos=(-154, 29, -46), sujeta="pernos", **B)
cable("lineaGasolina", "Tubos de combustible", "tuboAcero", S, [[-79, 42, -12], [-62, 41, -20], [-56, 22, -24], [-40, 20.6, -33], [60, 20.6, -33], [92, 24, -33], [101.5, 40, -28], [103, 62, -22], [124, 72, -10], [134, 75, -4]], ("Tubos de acero y nailon.", "Llevan gasolina al motor y los vapores al filtro.", "Van por debajo del piso."), ["bombaGasolina", "piso"], "chasis", mira=DEBAJO)

# ---------- Refrigeracion ----------
S = "Refrigeración"
R = {"grupos": "chasis", "mira": FRENTE}
YR = 51
pieza("radiador", "Radiador", "krRadiador", S, ("Panal de aluminio con tanques plásticos.", "Enfría el refrigerante del motor con el aire que entra por la parrilla.", "Va detrás del frente."), ["soporteRadiador"], args=(36, 62), pos=(186, YR, 0), sujeta="2 soportes con hule", **R)
forma("tapaRadiador", "Tapón del radiador", [["y", "zinc", 2.6, 1], ["caja", "zinc", [6.6, 0.6, 1.8], [0, 0.4, 0], 0.4]], S, ("Tapón con válvula de presión.", "Mantiene presión para que el refrigerante no hierva.", "Va arriba del radiador."), ["radiador"], pos=(186, YR + 24, 20), mira=ARRIBA, **C)
pieza("marcoVentilador", "Marco del ventilador", "krMarcoVentilador", S, ("Marco plástico con brazos.", "Sostiene el motor del ventilador y dirige el aire.", "Va detrás del radiador."), ["radiador"], args=(17, 38, 60), pos=(182.6, YR, 0), sujeta="4 pernos", mira=ARRIBA, **C)
forma("motorVentilador", "Motor del ventilador", [["x", "oscuroMetal", 4, 5.4], ["x", "aceroPulido", 0.5, 3, [-3.6, 0, 0]], ["caja", "negro", [2, 2, 3], [1, 4.6, 0], 0.3]], S, ("Motor eléctrico.", "Mueve el ventilador cuando el agua se calienta o el aire acondicionado trabaja.", "Va al centro del marco."), ["marcoVentilador"], pos=(179.6, YR, 0), sujeta="3 tornillos", grupos=("chasis", "electrico"), mira=ARRIBA)
pieza("aspasVentilador", "Aspas del ventilador", "krAspas", S, ("Hélice de plástico de siete aspas.", "Jala aire a través del radiador.", "Va en el eje del motor."), ["motorVentilador"], args=(16.2,), pos=(175.4, YR, 0), sujeta="1 tuerca", mira=ARRIBA, **C)
forma("condensador", "Condensador del aire acondicionado", [["caja", "negroMate", [1.2, 34, 58], [0, 0, 0], 0], *[["caja", "aluminio", [1.6, 0.7, 58], [0, -15.6 + i * 2.4, 0], 0] for i in range(14)], ["y", "aluminio", 1.2, 35, [0, 0, 29.6]], ["y", "aluminio", 1.2, 35, [0, 0, -29.6]], ["y", "aluminio", 1.8, 26, [0, -2, 32.4]]], S, ("Panal de aluminio.", "Enfría el gas del aire acondicionado y lo vuelve líquido.", "Va delante del radiador."), ["radiador"], pos=(189.4, YR, 0), sujeta="4 pernos", **R)
forma("depositoAgua", "Depósito de refrigerante", [["caja", "tanqueC", [15, 14, 7], [0, 0, 0], 2], ["y", "negro", 2, 1.4, [3, 7.8, 0]], ["tubo", "hule", [[-3, 7.4, 0], [-3, 9.4, -4], [6, 8, -20], [14, 5.6, -28]], 0.45]], S, ("Frasco plástico con marcas.", "Recibe el refrigerante cuando se expande y lo devuelve al enfriarse.", "Va junto al radiador."), ["faldonDer"], pos=(172, 69, 50), sujeta="2 pernos", mira=ARRIBA, **C)
MG = ("Manguera de hule reforzado.",)
cable("mangueraSup", "Manguera superior del radiador", "mangueraGruesa", S, [[179, 70.4, -20], [170, 72, -21], [160, 69, -18], [150, 65, -10]], (*MG, "Lleva el refrigerante caliente del motor al radiador.", "Va arriba."), ["radiador", "motorArmado"], "chasis", mira=ARRIBA)
cable("mangueraInf", "Manguera inferior del radiador", "mangueraGruesa", S, [[179, 31.6, 26], [172, 33, 27], [170, 44, 36], [165, 50, 42], [156, 52, 40]], (*MG, "Regresa el refrigerante frío al motor.", "Va abajo."), ["radiador", "motorArmado"], "chasis")
cable("manguerasCalefaccion", "Mangueras de la calefacción", "manguera", S, [[135, 66, -8], [124, 68, -14], [110, 64, -14], [99, 62, -8]], (*MG, "Llevan refrigerante caliente al calefactor de la cabina.", "Van a la pared cortafuego."), ["motorArmado", "cortafuego"], "chasis", mira=ARRIBA)

# ---------- Motor: soportes y toma de aire ----------
S = "Soportes del motor"
MT = ("Bloque de hule con soporte de acero.", "Sostiene el conjunto del motor y absorbe su vibración.")
for cl, nom, p, ap, y in (("soporteMotorDer", "Soporte derecho del motor", (138, 60, 45), "faldonDer", -5), ("soporteCajaIzq", "Soporte de la caja", (138, 60.4, -42), "faldonIzq", -5)):
    forma(cl, nom, [["z", "hule", 4, 5], ["torno", "cuadro", [[4, -3], [4.7, -3], [4.7, 3], [4, 3], [4, -3]]], ["caja", "cuadro", [15, 1.2, 9], [0, y, 0], 0.4], ["z", "zinc", 0.8, 10], ["perno", "zinc", [-5.6, y + 0.6, 0], "+y", 0.6], ["perno", "zinc", [5.6, y + 0.6, 0], "+y", 0.6]], S, (*MT, "Va entre el motor y el larguero."), [ap], pos=p, sujeta="pernos", mira=ARRIBA, **C)
forma("rodilloMotor", "Rodillo trasero del motor", [["y", "hule", 3.2, 4], ["torno", "cuadro", [[3.2, -2.4], [3.8, -2.4], [3.8, 2.4], [3.2, 2.4], [3.2, -2.4]], [0, 0, 0], "y"], ["caja", "cuadro", [12, 1.4, 4], [8, 1.4, 0], 0.4], ["y", "zinc", 0.8, 8]], S, ("Brazo con dos hules.", "Impide que el motor se mueva hacia adelante o atrás al acelerar.", "Va del puente a la caja manual."), ["puenteDel"], pos=(103, 29.4, -6), sujeta="pernos", **B)
S = "Toma de aire"
A = {"grupos": "chasis", "mira": ARRIBA}
forma("tomaAire", "Toma de aire", [["tubo", "plastico", [[0, 0, 0], [12, 3, 2], [26, 4, 4], [32, 4, 4]], 2.8], ["caja", "plastico", [5, 4.4, 14], [33, 4, 4], 1]], S, ("Ducto plástico.", "Toma aire fresco del frente.", "Va detrás de la parrilla."), ["soporteRadiador"], pos=(156, 71, -36), sujeta="2 broches", **A)
forma("cajaFiltro", "Caja del filtro de aire", [["caja", "plastico", [22, 9, 18], [0, 0, 0], 1.6], ["caja", "plastico", [3, 5, 3], [-6, -6, 6], 0.4], ["caja", "plastico", [3, 5, 3], [6, -6, -6], 0.4]], S, ("Caja plástica.", "Aloja el filtro.", "Va del lado izquierdo del motor, sobre la caja manual."), ["faldonIzq", "tomaAire"], pos=(148, 70, -30), sujeta="3 pernos", **A)
forma("filtroAire", "Filtro de aire", [["caja", "blanco", [19, 2.6, 15], [0, 0, 0], 0], *[["caja", "beige", [0.4, 2.8, 14.4], [-9 + i * 1.5, 0, 0], 0] for i in range(13)], ["caja", "naranja", [20.4, 0.8, 16.4], [0, 1, 0], 0.3]], S, ("Papel plegado con marco de hule.", "Detiene el polvo antes del motor.", "Va dentro de la caja."), ["cajaFiltro"], pos=(148, 74.8, -30), **A)
forma("tapaFiltro", "Tapa del filtro de aire", [["caja", "plastico", [22.4, 4, 18.4], [0, 0, 0], 1.6], ["z", "plastico", 3.1, 5, [2, 0, 10]], *[["caja", "zinc", [2, 3.4, 0.5], [x, -2, -9.4], 0.2] for x in (-6, 6)]], S, ("Tapa con broches.", "Cierra la caja y manda el aire limpio al motor.", "Va sobre el filtro."), ["filtroAire"], pos=(148, 77.4, -30), tapa=["filtroAire"], **A)
forma("ductoAire", "Ducto de admisión", [["tubo", "hule", [[0, 0, 0], [0.6, 0.4, 5], [2, 0.6, 9], [2.6, -0.4, 11.4], [2.6, -2.6, 11.6]], 3.2], ["aro", "zinc", 3.3, 0.3, [0, 0, 0.6], "z"], ["aro", "zinc", 3.3, 0.3, [2.6, -2.2, 11.6], "y"]], S, ("Manguera ancha de hule.", "Lleva el aire filtrado al cuerpo de aceleración.", "Va entre la caja del filtro y el motor."), ["tapaFiltro", "motorArmado"], pos=(150, 77.4, -18), sujeta="2 abrazaderas", **A)
