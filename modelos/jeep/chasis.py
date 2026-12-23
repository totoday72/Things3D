"""Bastidor, suspension, direccion, frenos, ruedas, escape, combustible y refrigeracion."""
from math import cos, pi, sin

from ._jeep import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, cable, forma, par, pieza, varias

C = {"grupos": "chasis"}
B = {"grupos": "chasis", "mira": DEBAJO}
X, XT, Y = 121.15, -121.15, 40
BUJE = ("Cilindro de hule con centro de acero.", "Deja mover el brazo y absorbe golpes.", "Va a presión en la punta del brazo.")


def tubo(re, ri, z0, z1):
    return [[ri, z0], [re, z0], [re, z1], [ri, z1], [ri, z0]]


def buje(r, l, ri=0.7):
    return [["torno", "hule", tubo(r, ri + 0.3, -l / 2, l / 2)], ["torno", "acero", tubo(ri + 0.32, ri, -l / 2 - 0.4, l / 2 + 0.4)]]


# ---------- Bastidor ----------
S = "Bastidor"
pieza("chasis", "Bastidor", "jpChasis", S, ("Escalera de acero con dos largueros cerrados y siete travesaños.", "Es la base del vehículo: sostiene la carrocería, el motor y los ejes.", "Va de defensa a defensa, debajo de la carrocería."), grupos=("chasis", "transmision", "carroceria"), numero=1, **{"mira": DEBAJO})
forma("travesanoCaja", "Travesaño de la caja", [["perfil", "chasis", [[-5, -2], [5, -2], [5, 2], [-5, 2]], -33, 33, 1], ["caja", "chasis", [12, 3, 5], [0, 4, 33], 0.6], ["caja", "chasis", [12, 3, 5], [0, 4, -33], 0.6], ["caja", "hule", [8, 3, 9], [0, 3.4, 0], 0.8]], S, ("Travesaño desmontable con un taco de hule.", "Sostiene la caja y la transferencia.", "Va debajo de la caja de cambios."), ["chasis"], pos=(42, 40.4, 0), sujeta="4 pernos y 4 tuercas", numero=14, grupos=("chasis", "transmision"), mira=DEBAJO)
for i, x in enumerate((158, 62, 8, -56, -172)):
    z, y = (42, 48, 48, 48, 44)[i], (60, 52.8, 52.4, 52.6, 61.2)[i]
    par(f"apoyoCuerpo{i + 1}", f"Apoyo de la carrocería {i + 1}", [["torno", "hule", [[1, 0], [3.8, 0], [4.2, 1], [3.6, 3.2], [1, 3.2]], [0, 0, 0], "y"], ["y", "zinc", 3.4, 0.4, [0, 3.4, 0]], ["y", "zinc", 0.7, 9, [0, -1.6, 0]], ["y", "zinc", 1.3, 1, [0, -5.6, 0], 1.3, 6], ["torno", "hule", [[1, -1.4], [3.4, -1.4], [3, -4], [1, -4]], [0, 0, 0], "y"]], S,
        ("Taco de hule en dos mitades con un perno.", "Une la carrocería con el bastidor y filtra las vibraciones.", "Va sobre un soporte del larguero."), ["chasis"], pos=(x, y, z), igual=True, sujeta="1 perno", numero=16 + i, grupos=("chasis", "carroceria"))
par("soporteMotorBast", "Soporte del motor en el bastidor", [["perfil", "chasis", [[-6, -6], [6, -6], [5, 3], [-5, 3]], -6, 6, 1], ["caja", "chasis", [14, 1, 13], [0, 3.4, -1], 0.3], ["perno", "zinc", [4, 3.9, 0], "+y", 0.7]], S, ("Caja de acero.", "Recibe el taco del motor.", "Va soldada y atornillada al larguero."), ["chasis"], pos=(111, 49.6, 28), numero=5, sujeta="pernos", **C)
par("protectorCalor", "Protector de calor del brazo", [["caja", "galvanizado", [26, 0.4, 9], [0, 0, 0], 0.15], ["caja", "galvanizado", [26, 4, 0.4], [0, -2, -4.4], 0.15]], S, ("Lámina delgada.", "Aleja el calor del escape del buje del brazo.", "Va bajo el larguero."), ["chasis"], pos=(60, 48.4, 26), sujeta="2 tornillos", **B)

# ---------- Suspension ----------
for k, donde, x, sg, adel, zr, l_res, r_res in (("Del", "delantera", X, -1, "atrás", 49, 26.4, 5.8), ("Tras", "trasera", XT, 1, "adelante", 48, 23.4, 5.6)):
    S = f"Suspensión {donde}"
    t = k == "Tras"
    de = "delantero" if not t else "trasero"
    eje = f"carcasaEje{k}"
    a, b = (x + sg * 2, 34.6, 40), ((60, 42.4, 40) if not t else (-62, 42.4, 40))
    par(f"brazoInf{k}", f"Brazo inferior {de}", "jpBrazo", S, ("Brazo de acero con un buje en cada punta.", f"Impide que el eje se mueva hacia {adel} y transmite la fuerza.", "Va del eje al larguero."), [eje, "chasis"], args=(a, b, 1.9, 2.6, 5.4, True), numero=13 if not t else 12, sujeta="1 perno en cada punta", **B)
    for n, (p, lado) in enumerate(((a, "del eje"), (b, "del bastidor"))):
        par(f"bujeInf{k}{n + 1}", f"Buje inferior {de} {lado}", buje(2.1, 5.6), S, BUJE, [f"brazoInf{k}*"], pos=p, igual=True, numero=15, **B)
    a2, b2 = (x + sg * 1.6, 47.4, 30), ((74, 53, 30) if not t else (-76, 55, 30))
    par(f"brazoSup{k}", f"Brazo superior {de}", "jpBrazo", S, ("Brazo de acero más corto.", "Evita que el eje se incline al acelerar o frenar.", "Va de la parte alta del eje al larguero."), [eje, "chasis"], args=(a2, b2, 1.6, 2.5, 5, False), numero=9 if not t else 5, sujeta="1 perno en cada punta", **B)
    for n, (p, lado) in enumerate(((a2, "del eje"), (b2, "del bastidor"))):
        par(f"bujeSup{k}{n + 1}", f"Buje superior {de} {lado}", buje(2, 5.2), S, BUJE, [f"brazoSup{k}*"], pos=p, igual=True, **B)
    y0 = 40 + (3.2 if not t else 3.5) + 3.8
    par(f"aislInf{k}", f"Asiento inferior del resorte {de}", [["torno", "hule", [[3.6, 0], [7, 0], [7, 0.8], [3.6, 0.8], [3.6, 0]], [0, 0, 0], "y"]], S, ("Anillo de hule.", "Evita el roce de metal con metal.", "Va sobre el plato del eje."), [eje], pos=(x, y0, zr), igual=True, numero=18 if not t else 16, **C)
    for suf, s in (("Der", 1), ("Izq", -1)):
        pieza(f"resorte{k}{suf}", f"Resorte {de} {'derecho' if s > 0 else 'izquierdo'}", "jpResorte", S, ("Resorte de acero en espiral.", "Soporta el peso y absorbe los baches.", "Va entre el eje y el bastidor."), [f"aislInf{k}{suf}", "chasis"], args=(r_res, round((73 if not t else 70) - y0 - 1.4, 1), 5.2, 0.8), pos=(x, y0 + 0.8, s * zr), numero=16 if not t else 15, mira=DERECHA if s > 0 else IZQUIERDA, **C)
    par(f"aislSup{k}", f"Asiento superior del resorte {de}", [["torno", "hule", [[3.2, 0], [7, 0], [7, -0.7], [3.2, -0.7], [3.2, 0]], [0, 0, 0], "y"], ["torno", "hule", [[3.2, 0], [3.4, 3], [2.8, 3], [2.6, 0]], [0, 0, 0], "y"]], S, ("Anillo de hule.", "Aísla el resorte del bastidor.", "Va dentro de la torre."), [f"resorte{k}*"], pos=(x, 73 if not t else 70, zr), igual=True, numero=18 if not t else 16, **C)
    par(f"tope{k}", f"Tope de rebote {de}", [["torno", "espuma", [[0, -9], [1.6, -8.6], [2.2, -5], [1.9, -4], [2.5, -1], [2.5, 0]], [0, 0, 0], "y"], ["y", "zinc", 2.7, 0.6, [0, 0.3, 0]]], S, ("Cono de espuma dura.", "Amortigua el golpe cuando la suspensión llega al final.", "Va dentro del resorte, en la torre."), [f"aislSup{k}*"], pos=(x, 73 if not t else 70, zr), igual=True, numero=17, **C)
    pa = (x - 19, 36.6, 51) if not t else (x - 12, 36.6, 51)
    if not t:
        par("amortDel", "Amortiguador delantero", "sfAmortiguador", S, ("Cilindro con aceite y gas.", "Frena el rebote del resorte.", "Va del eje a la torre del bastidor."), [eje, "chasis"], args=(46, 2.7, 0.7), pos=pa, numero=5, sujeta="1 perno abajo y 1 tuerca arriba", giro=(0, 0, 0), **C)
        par("gomaAmort", "Gomas del amortiguador delantero", [["y", "hule", 2, 1.4, [0, -1.2, 0]], ["y", "hule", 2, 1.4, [0, 1.4, 0]], ["y", "zinc", 2.2, 0.3, [0, 2.2, 0]], ["y", "zinc", 0.9, 0.8, [0, 2.8, 0], 0.9, 6]], S, ("Dos discos de hule con sus arandelas.", "Sujetan el amortiguador sin que haga ruido.", "Van en la punta de la varilla."), ["amortDel*"], pos=(pa[0], 83.4, 51), igual=True, numero=2, **C)
    else:
        for suf, s in (("Der", 1), ("Izq", -1)):
            forma(f"amortTras{suf}", f"Amortiguador trasero {'derecho' if s > 0 else 'izquierdo'}", [["tubo", "cuadro", [[0, 0, 0], [6.4, 13, -7.4 * s]], 2.7], ["tubo", "cromo", [[6.4, 13, -7.4 * s], [16.6, 36, -19 * s]], 0.8], ["tubo", "cuadro", [[7, 14.4, -8 * s], [14.4, 30.4, -16.6 * s]], 3], ["x", "hule", 2, 3.4], ["x", "hule", 2, 3.4, [16.8, 37, -19.6 * s]]], S,
                  ("Cilindro con aceite y gas, inclinado hacia adentro.", "Frena el rebote del resorte.", "Va del eje al travesaño del bastidor."), [eje, "chasis"], pos=(pa[0], pa[1], s * pa[2]), numero=2, sujeta="1 perno abajo y 2 arriba", mira=ATRAS, **C)
S = "Suspensión delantera"
pieza("barraPanhard", "Barra Panhard delantera", "jpBarraRotulas", S, ("Barra de acero con dos bujes.", "Mantiene el eje centrado bajo el vehículo.", "Va del bastidor, a la izquierda, al eje, a la derecha."), ["carcasaEjeDel", "chasis"], args=((133, 60, -33.5), (133, 46.6, 36.8), 1.7), sujeta="1 perno en cada punta", mira=FRENTE, **C)
pieza("barraPanhardTras", "Barra Panhard trasera", "jpBarraRotulas", "Suspensión trasera", ("Barra de acero con dos bujes.", "Mantiene el eje trasero centrado.", "Va del eje, a la izquierda, al bastidor, a la derecha."), ["carcasaEjeTras", "chasis"], args=((-127, 53, -35.8), (-127, 57, 33.5), 1.6), sujeta="1 perno en cada punta", mira=ATRAS, **C)
varias("bujePanhard", "Buje de la barra Panhard", buje(2, 4.6), S, BUJE, [(133, 60, -33.5), (133, 46.6, 36.8), (-127, 53, -35.8), (-127, 57, 33.5)], lambda i: ["barraPanhard" if i < 2 else "barraPanhardTras"], giros=[(0, 90, 0)] * 4, **C)
ESTAB = ("Barra de acero de resorte.", "Une los dos lados para reducir la inclinación en las curvas.")
pieza("estabDel", "Barra estabilizadora delantera", "sfBarra", S, (*ESTAB, "Va adelante, sobre el bastidor."), ["chasis"], args=([[134, 66, 58], [150, 67, 57], [162, 67.4, 53], [165, 67.4, 46], [165, 67.4, 20]], 1.4), sujeta="2 abrazaderas", mira=FRENTE, **C)
par("bujeEstDel", "Buje y abrazadera delantera", [["caja", "hule", [4.6, 4.6, 4], [0, 0, 0], 1.2], ["caja", "zinc", [5.2, 5, 3], [0, 0.4, 0], 1.2], ["caja", "zinc", [10, 0.6, 3], [0, -2.4, 0], 0.2]], S, ("Bloque de hule con abrazadera.", "Sujeta la barra y la deja girar.", "Va sobre el larguero."), ["estabDel"], pos=(165, 67.2, 38), igual=True, sujeta="2 pernos", **C)
par("bieletaDel", "Bieleta delantera", [["y", "cuadro", 0.7, 22, [0, 11, 0]], ["z", "hierro", 1.8, 2.4], ["z", "hierro", 1.8, 2.4, [0, 22, 0]], ["z", "zinc", 0.7, 5, [0, 22, -1]], ["z", "zinc", 0.7, 5, [0, 0, -1]]], S, ("Varilla con dos rótulas.", "Une la barra estabilizadora con el eje.", "Va a cada lado."), ["estabDel", "carcasaEjeDel"], genero="a", pos=(134, 44, 59.6), igual=True, sujeta="2 tuercas", **C)
S = "Suspensión trasera"
pieza("estabTras", "Barra estabilizadora trasera", "sfBarra", S, (*ESTAB, "Va detrás del eje."), ["carcasaEjeTras"], args=([[-116, 48, 57], [-130, 46, 57], [-138, 45, 53], [-140, 45, 46], [-140, 45, 18]], 1.1), sujeta="2 abrazaderas", mira=ATRAS, **C)
par("bujeEstTras", "Buje y abrazadera trasera", [["caja", "hule", [4, 4, 3.6], [0, 0, 0], 1], ["caja", "zinc", [15, 0.6, 3], [6, 2.2, 0], 0.2], ["caja", "zinc", [4.6, 4.6, 2.6], [0, 0, 0], 1]], S, ("Bloque de hule con abrazadera.", "Sujeta la barra al eje.", "Va en un soporte del eje."), ["estabTras"], pos=(-140, 45, 28), igual=True, sujeta="2 pernos", **C)
par("bieletaTras", "Bieleta trasera", [["y", "cuadro", 0.6, 14, [0, 7, 0]], ["z", "hierro", 1.6, 2.2], ["z", "hierro", 1.6, 2.2, [0, 14, 0]], ["z", "zinc", 0.6, 16, [0, 14, -7]]], S, ("Varilla con dos rótulas.", "Une la barra con el bastidor.", "Va a cada lado."), ["estabTras", "chasis"], genero="a", pos=(-116, 48, 58.6), igual=True, sujeta="2 tuercas", **C)

# ---------- Manguetas y mazas ----------
S = "Eje delantero Dana 30"
for n, y, s in (("Sup", 52, 1), ("Inf", 26.8, -1)):
    par(f"rotula{n}", f"Rótula {'superior' if s > 0 else 'inferior'}", [["y", "hierro", 2.1, 3.4], ["y", "aceroPulido", 0.95, 4, [0, 3, 0]], ["torno", "hule", [[2, 1.4], [2.4, 2.2], [1.1, 3.2]], [0, 0, 0], "y"], ["y", "zinc", 1.3, 0.9, [0, 4.8, 0], 1.3, 6]], S,
        ("Esfera de acero dentro de una copa.", "Es uno de los dos puntos sobre los que gira la rueda.", "Une la horquilla del eje con la mangueta."), ["carcasaEjeDel"], genero="a", pos=(X, y, 60), igual=True, grupos=("chasis", "transmision"))
par("mangueta", "Mangueta", "jpMangueta", S, ("Pieza de hierro fundido.", "Sostiene la maza y gira con la dirección.", "Va entre las dos rótulas."), ["rotulaSup*", "rotulaInf*"], genero="a", pos=(X, Y, 0), sujeta="las tuercas de las rótulas", **C)
for suf, s in (("Der", 1), ("Izq", -1)):
    lado = "derecha" if s > 0 else "izquierda"
    pieza(f"mazaDel{suf}", f"Maza delantera {lado}", "jpMazaDel", S, ("Rodamiento sellado y plato con cinco espárragos en una sola pieza.", "Une la rueda con la punta del eje y la deja girar.", "Va atornillada a la mangueta."), [f"mangueta{suf}", f"puntaEje{suf}"], pos=(X, Y, s * 83), giro=(0, 0 if s > 0 else 180, 0), tipo="mazaDel", cantidad=2, sujeta="3 pernos a la mangueta y 1 tuerca", mira=DERECHA if s > 0 else IZQUIERDA, numero=15, **C)
    forma(f"tuercaMaza{suf}", f"Tuerca de la punta de eje {lado}", [["z", "zinc", 2, 1.6, [0, 0, 0.8], 2, 6], ["z", "acero", 2.4, 0.4], ["y", "acero", 0.2, 5, [0, 0, 1.2]]], S, ("Tuerca grande con pasador.", "Aprieta la maza contra la punta de eje.", "Va al centro de la rueda."), [f"mazaDel{suf}"], pos=(X, Y, s * 83.2), giro=(0, 0 if s > 0 else 180, 0), tipo="tuercaMaza", cantidad=2, mira=DERECHA if s > 0 else IZQUIERDA, **C)

# ---------- Frenos ----------
S = "Frenos"
for pref, donde, x, r, g, hr, hh, zd, a, pis, ap, maza in (("Del", "delantero", X, 15.1, 2.8, 8.6, 5.6, 77.4, 26, 3.3, "mangueta", "mazaDel"), ("Tras", "trasero", XT, 15.8, 1.2, 9.9, 5.8, 77, 21, 2.4, "placaSemieje", "semiejeTras")):
    d = x > 0
    for suf, s in (("Der", 1), ("Izq", -1)):
        lado, mira = ("derecho", DERECHA) if s > 0 else ("izquierdo", IZQUIERDA)
        la = "derecha" if s > 0 else "izquierda"
        k, E = f"{pref}{suf}", {"grupos": "chasis", "mira": mira}
        der, atras = (0, 0 if s > 0 else 180, 0), (0, 0 if s > 0 else 180, 180 if s > 0 else 0)
        def z(v): return (x, Y, s * v)
        pieza(f"protector{k}", f"Protector del disco {donde} {lado}", "sfProtectorDisco", S, ("Lámina en forma de disco.", "Protege el freno del agua y las piedras.", "Va detrás del disco."), [f"{ap}{suf}"], args=(r + 0.6,), pos=z(zd - g - 2.6), giro=atras, sujeta="3 tornillos", tipo=f"protector{pref}", cantidad=2, numero=11 if d else None, **E)
        if not d:
            for q in (0, 1):
                pieza(f"zapata{suf}{q + 1}", f"Zapata del freno de mano {lado} {q + 1}", "sfZapata", S, ("Media luna con material de fricción.", "Se abre contra el tambor interior del disco al jalar la palanca.", "Va dentro del disco trasero."), [f"placaSemieje{suf}"], pos=z(77.6), giro=(0, 0, 90 + 180 * q), tipo="zapata", cantidad=4, sujeta="1 clavija y resortes", **E)
        pieza(f"disco{k}", f"Disco de freno {donde} {lado}", "sfDiscoFreno", S, (f"Disco de hierro {'ventilado de 30.2 cm' if d else 'macizo de 31.6 cm con tambor interior'}.", "Las pastillas lo aprietan para detener la rueda.", "Va sobre la maza."), [f"{maza}{suf}"] + ([] if d else [f"zapata{suf}1", f"zapata{suf}2"]), args=(r, g, hr, hh, 6.35), pos=z(zd), giro=der, tipo=f"disco{pref}", cantidad=2, sujeta="las tuercas de la rueda", numero=13 if d else 10, **E)
        m = z(zd - g / 2)
        F = {"giro": atras, "cantidad": 2, **E}
        pieza(f"porta{k}", f"Portamordaza {donde} {lado}", "sfPortaMordaza", S, ("Marco de hierro.", "Sostiene las pastillas y recibe la fuerza del frenado.", "Va atornillado detrás de la rueda."), [f"disco{k}", f"{ap}{suf}"], args=(r, a), pos=m, sujeta="2 pernos", tipo=f"porta{pref}", numero=2, **F)
        for q, (fuera, n) in enumerate(((False, "interior"), (True, "exterior"))):
            pieza(f"pastilla{k}{q + 1}", f"Pastilla {n} del freno {donde} {lado}", "sfPastilla", S, ("Placa de acero con material de fricción.", "Aprieta el disco para frenar.", "Va en el portamordaza."), [f"porta{k}"], args=(r, a, fuera), pos=z(zd - g / 2 + (g / 2 if fuera else -g / 2)), tipo=f"pastilla{pref}{q}", numero=8 if d else 7, **F)
        pieza(f"mordaza{k}", f"Mordaza {'delantera' if d else 'trasera'} {la}", "sfMordaza", S, ("Pinza de hierro con un pistón.", "Empuja las pastillas contra el disco.", "Va sobre el portamordaza."), [f"porta{k}", f"pastilla{k}1", f"pastilla{k}2"], args=(r, a, pis), pos=m, sujeta="2 pernos guía", tipo=f"mordaza{pref}", numero=4 if d else 5, **F)
        forma(f"pistonFreno{k}", f"Pistón de la mordaza {'delantera' if d else 'trasera'} {la}", [["torno", "aceroPulido", [[0, -2.4], [pis, -2.4], [pis, 0.4], [pis - 0.5, 0.4], [pis - 0.5, -1.8], [0, -1.8]]], ["aro", "hule", pis + 0.05, 0.14, [0, 0, -1.4]]], S,
              (f"Cilindro de {66 if d else 48} mm con sello de hule.", "El líquido de frenos lo empuja contra la pastilla.", "Va dentro de la mordaza."), [f"mordaza{k}"], pos=(x - r + 2.6, Y, s * (zd - g / 2 - 3.6)), giro=der, tipo=f"pistonFreno{pref}", cantidad=2, numero=5 if d else 9, **E)
        forma(f"purga{k}", f"Tornillo de purga {'delantero' if d else 'trasero'} {lado}", [["y", "zinc", 0.5, 2], ["y", "zinc", 0.7, 0.6, [0, 0.4, 0], 0.7, 6], ["y", "hule", 0.6, 1, [0, 1.5, 0]]], S, ("Tornillo hueco con tapón de hule.", "Se abre para sacar el aire del líquido de frenos.", "Va en la parte alta de la mordaza."), [f"mordaza{k}"], pos=(x - r + 2, Y + 4.6, s * (zd - g / 2 - 5.4)), tipo="purga", cantidad=4, numero=6 if d else 3, **E)
        forma(f"sensorAbs{k}", f"Sensor de velocidad de la rueda {'delantera' if d else 'trasera'} {la}", [["y", "negro", 0.8, 3], ["caja", "negro", [3, 1, 1.8], [1, 1.4, 0], 0.3], ["perno", "acero", [2, 1.9, 0], "+y", 0.36]], S, ("Sensor magnético.", "Avisa al ABS si la rueda se bloquea o patina.", "Va junto a la maza."), [f"{maza}{suf}"], pos=(x + (4 if d else -4), 47.6, s * (69.4 if d else 66)), sujeta="1 tornillo", tipo="sensorAbs", cantidad=4, numero=16 if d else 11, grupos=("chasis", "electrico"), mira=mira)
pieza("servofreno", "Servofreno", "sfServofreno", S, ("Tambor de acero de 25 cm con un diafragma.", "Usa el vacío del motor para multiplicar la fuerza del pie.", "Va en la pared cortafuego, frente al conductor."), ["cortafuego"], pos=(90, 95, -42), sujeta="4 tuercas", mira=ARRIBA, **C)
pieza("cilindroMaestro", "Cilindro maestro con depósito", "sfCilindroMaestro", S, ("Cilindro de aluminio con dos circuitos y depósito plástico.", "Convierte la fuerza del pedal en presión de líquido.", "Va al frente del servofreno."), ["servofreno"], pos=(104, 95, -42), sujeta="2 tuercas", mira=ARRIBA, **C)
pieza("pedalFreno", "Pedal del freno", "sfPedal", S, ("Palanca de acero con hule.", "Acciona el servofreno.", "Va bajo el tablero, entre el embrague y el acelerador."), ["cortafuego"], args=(True,), pos=(73, 95, -38), sujeta="4 tuercas", grupos=("chasis", "interior"), mira=IZQUIERDA)
pieza("moduloAbs", "Módulo hidráulico del ABS", "sfAbs", S, ("Bloque de aluminio con motor, válvulas y computadora.", "Suelta y aplica cada freno para que la rueda no se bloquee.", "Va en el compartimiento del motor, a la izquierda."), ["faldonIzq"], pos=(122, 88, -44), sujeta="3 pernos sobre hule", grupos=("chasis", "electrico"), mira=ARRIBA)
L = ("Tubo de acero delgado.", "Lleva el líquido de frenos a presión.")
cable("lineaAbs", "Tubos del cilindro maestro al ABS", "tuboAcero", S, [[104, 93.6, -39], [110, 90, -36], [118, 96, -40], [119, 93, -43]], (*L, "Van al lado del motor."), ["cilindroMaestro", "moduloAbs"], "chasis", mira=ARRIBA)
for clave, nom, ruta, ap in (
    ("lineaDelDer", "Tubo y manguera del freno delantero derecho", [[122, 93, -43], [136, 74, -44], [142, 60, -32], [142, 59, 32], [128, 66, 42], [112, 60, 54], [107, 46, 68]], "mordazaDelDer"),
    ("lineaDelIzq", "Tubo y manguera del freno delantero izquierdo", [[121, 93, -42], [110, 72, -43], [112, 60, -54], [107, 46, -68]], "mordazaDelIzq"),
    ("lineaTras", "Tubo de los frenos traseros", [[120, 93, -44], [92, 66, -43], [60, 57, -42.6], [-60, 57, -42.6], [-96, 64, -40], [-114, 60, -20], [-121, 45, -14]], "carcasaEjeTras"),
    ("lineaTrasDer", "Tubo del freno trasero derecho", [[-121, 45, -14], [-116, 45, 20], [-117, 44.6, 60], [-134, 46, 70]], "mordazaTrasDer"),
    ("lineaTrasIzq", "Tubo del freno trasero izquierdo", [[-121, 45, -14], [-117, 44.6, -40], [-117, 44.6, -60], [-134, 46, -70]], "mordazaTrasIzq")):
    cable(clave, nom, "tuboAcero", S, ruta, (*L, "Va por el bastidor y el eje."), ["moduloAbs", ap], "chasis", mira=DEBAJO)
forma("palancaFreno", "Palanca del freno de mano", [["tubo", "interiorOscuro", [[0, 0, 0], [-6, 3, 0], [-16, 7, 0]], 1.4], ["tubo", "negro", [[-15, 6.6, 0], [-26, 11.4, 0]], 1.8], ["caja", "chasis", [10, 5, 0.6], [1, -4, 1.4], 0.3], ["x", "cromo", 0.7, 1, [-27, 11.8, 0]]], S, ("Palanca con trinquete y botón.", "Mantiene el vehículo frenado al estacionar.", "Va entre los asientos."), ["piso"], pos=(8, 78, 0), sujeta="4 tuercas", grupos=("chasis", "interior"), mira=ARRIBA)
for suf, s in (("Der", 1), ("Izq", -1)):
    cable(f"cableMano{suf}", f"Cable del freno de mano {'derecho' if s > 0 else 'izquierdo'}", "control", S, [[6, 74, s * 1.5], [-10, 60, s * 6], [-40, 55, s * 12], [-90, 58, s * 32], [-112, 50, s * 52], [-120, 43, s * 74]], ("Cable de acero con funda.", "Abre las zapatas traseras.", "Va de la palanca a la rueda."), ["palancaFreno", f"zapata{suf}1"], "chasis", mira=DEBAJO)

# ---------- Direccion ----------
S = "Dirección"
pieza("cajaDireccion", "Caja de dirección", "jpCajaDireccion", S, ("Caja de bolas recirculantes con asistencia hidráulica, relación 16.7:1.", "Convierte el giro del volante en el movimiento del brazo Pitman.", "Va en el larguero izquierdo, adelante."), ["chasis"], pos=(154, 66, -47), sujeta="4 pernos", mira=IZQUIERDA, **C)
pieza("brazoPitman", "Brazo Pitman", "jpBrazoPitman", S, ("Palanca de hierro estriada.", "Mueve la barra de mando hacia los lados.", "Va debajo de la caja de dirección."), ["cajaDireccion"], pos=(156, 53.4, -47), sujeta="1 tuerca", numero=6, mira=IZQUIERDA, **C)
forma("barraMando", "Barra de mando", [["tubo", "chasis", [[145.4, 47.4, -44], [144, 47, 0], [140, 44, 50]], 1.5], ["y", "hierro", 2, 2.6, [145.4, 47.6, -47]], ["y", "aceroPulido", 0.9, 4, [145.4, 49.8, -47]], ["tubo", "hierro", [[145.4, 47.5, -46], [145.3, 47.4, -36]], 1.7]], S, ("Barra de acero con rótula.", "Lleva el movimiento a la rueda derecha.", "Va del brazo Pitman a la mangueta derecha."), ["brazoPitman"], numero=10, mira=FRENTE, sujeta="1 tuerca", **C)
forma("ajusteMando", "Tubo de ajuste de la barra de mando", [["z", "chasis", 1.9, 12], ["z", "zinc", 2.3, 1, [0, 0, 4]], ["z", "zinc", 2.3, 1, [0, 0, -4]], ["perno", "zinc", [2.2, 0, 4], "+x", 0.4], ["perno", "zinc", [2.2, 0, -4], "+x", 0.4]], S, ("Tubo con rosca y dos abrazaderas.", "Al girarlo se centra el volante.", "Va cerca de la mangueta derecha."), ["barraMando"], pos=(140.6, 44.2, 44), giro=(3, 5, 0), numero=8, mira=FRENTE, **C)
pieza("terminalMando", "Terminal de la barra de mando", "jpRotulaDir", S, ("Rótula con rosca.", "Une la barra de mando con la mangueta.", "Va en la punta derecha."), ["ajusteMando", "manguetaDer"], args=(10,), pos=(138.8, 43.6, 59.4), giro=(0, -7, 0), numero=7, sujeta="1 tuerca", mira=FRENTE, **C)
forma("barraAcople", "Barra de acoplamiento", [["z", "chasis", 1.7, 96, [0, 0, -2]]], S, ("Barra larga de acero.", "Une las dos ruedas para que giren juntas.", "Va delante del eje."), ["manguetaDer", "manguetaIzq"], pos=(139, 32.4, 0), numero=15, mira=FRENTE, **C)
for suf, s in (("Der", 1), ("Izq", -1)):
    pieza(f"terminal{suf}", f"Terminal de acoplamiento {'derecho' if s > 0 else 'izquierdo'}", "jpRotulaDir", S, ("Rótula con rosca.", "Mueve la mangueta. Su rosca ajusta la alineación.", "Va en la punta de la barra de acoplamiento."), ["barraAcople", f"mangueta{suf}"], args=(12, -1), pos=(138.6, 32.4, s * 59.4), giro=(0, 0 if s > 0 else 180, 0), tipo="terminal", cantidad=2, numero=12, sujeta="1 tuerca", mira=FRENTE, **C)
forma("amortDireccion", "Amortiguador de la dirección", [["z", "cuadro", 1.9, 22, [0, 0, -11]], ["z", "cromo", 0.7, 16, [0, 0, 8]], ["z", "hule", 1.6, 2, [0, 0, 16.6]], ["z", "hule", 1.6, 2, [0, 0, -23]], ["caja", "zinc", [4, 5, 2], [-2, -1, 16.6], 0.4]], S, ("Amortiguador horizontal.", "Absorbe los golpes de las ruedas antes de que lleguen al volante.", "Va de la barra de acoplamiento al eje."), ["barraAcople", "carcasaEjeDel"], pos=(142.6, 34.6, 12), numero=1, sujeta="1 perno y 1 tuerca", mira=FRENTE, **C)
forma("columna", "Columna de dirección", [["tubo", "cuadro", [[0, 0, 0], [-16, 5.4, 0], [-34, 11.4, 0]], 2.4], ["tubo", "aceroPulido", [[-32, 10.8, 0], [-43, 14.4, 0]], 1], ["caja", "zinc", [12, 5, 14], [-16, 7.6, 0], 0.8], ["caja", "negro", [7, 7, 8], [-29, 9.6, 5], 1]], S, ("Tubo con eje interior y ajuste de altura.", "Une el volante con el eje intermedio.", "Va bajo el tablero, frente al conductor."), ["cortafuego"], pos=(74, 98, -36), sujeta="4 tuercas", grupos=("chasis", "interior"), mira=IZQUIERDA)
forma("ejeIntermedioDir", "Eje intermedio de la dirección", [["tubo", "aceroPulido", [[76, 97, -36.4], [100, 86, -53], [128, 72, -52], [142.6, 66, -47]], 1], ["caja", "hierro", [4, 3.6, 3.6], [77, 96.4, -37], 0.8], ["caja", "hierro", [4, 3.6, 3.6], [141, 66.4, -47.4], 0.8]], S, ("Eje plegable con dos crucetas.", "Pasa el giro de la columna a la caja.", "Atraviesa la pared cortafuego."), ["columna", "cajaDireccion"], sujeta="2 pernos", mira=IZQUIERDA, **C)
forma("depositoDir", "Depósito de la dirección", [["y", "plastico", 4, 10], ["y", "negro", 2.6, 1.8, [0, 5.8, 0]], ["y", "plastico", 0.9, 4, [2, -6, 0]], ["caja", "zinc", [2, 6, 6], [-3.8, 0, 0], 0.3]], S, ("Depósito plástico.", "Guarda el aceite de la dirección.", "Va junto al ventilador."), ["radiador"], pos=(155, 92, 26), mira=ARRIBA, **C)
MANG = ("Manguera de hule reforzado.",)
cable("mangDirPresion", "Manguera de presión de la dirección", "manguera", S, [[131, 87, 17], [138, 88, 4], [152, 74, -26], [151, 71, -45]], (*MANG, "Lleva aceite a presión de la bomba a la caja.", "Va al frente del motor."), ["cajaDireccion"], "chasis", mira=FRENTE)
cable("mangDirRetorno", "Manguera de retorno de la dirección", "manguera", S, [[151, 71, -49], [160, 66, -30], [161, 66, 18], [157, 84, 26]], (*MANG, "Devuelve el aceite al depósito.", "Va detrás del radiador."), ["cajaDireccion", "depositoDir"], "chasis", mira=FRENTE)
cable("mangDirSuccion", "Manguera de succión de la dirección", "manguera", S, [[155, 86, 25], [146, 88, 22], [131, 86, 19]], (*MANG, "Lleva el aceite del depósito a la bomba.", "Va al frente, a la derecha."), ["depositoDir"], "chasis", mira=FRENTE)

# ---------- Embrague hidraulico ----------
S = "Embrague"
forma("cilMaestroEmb", "Cilindro maestro del embrague", [["x", "plastico", 1.4, 9], ["x", "zinc", 0.5, 8, [-7, 0, 0]], ["caja", "plastico", [1, 5, 6], [-3, 0, 0], 0.3], ["y", "plastico", 0.8, 3, [2, 2, 0]]], S, ("Cilindro plástico con pistón.", "El pedal lo empuja y manda líquido a la caja.", "Va en la pared cortafuego."), ["cortafuego"], pos=(86, 84, -56), sujeta="2 tuercas", mira=ARRIBA, **C)
forma("cilEsclavoEmb", "Cilindro esclavo del embrague", [["x", "fundicionClara", 1.7, 9], ["x", "acero", 0.5, 6, [6, 0, 0]], ["caja", "fundicionClara", [1.2, 7, 3], [3, 0, 0], 0.4], ["fuelle", "hule", 1.6, 1, 3, 3, "x"]], S, ("Cilindro pequeño con vástago.", "Empuja la horquilla para soltar el embrague.", "Va en el costado izquierdo de la campana."), ["campana", "horquillaEmbrague"], pos=(68, 63, -19), sujeta="2 tuercas", mira=IZQUIERDA, grupos=("chasis", "transmision"))
cable("lineaEmbrague", "Tubo del embrague", "manguera", S, [[90, 84, -56], [96, 78, -48], [80, 72, -30], [66, 66, -20]], ("Tubo de plástico reforzado.", "Lleva el líquido del pedal a la caja.", "Va por detrás del motor."), ["cilMaestroEmb", "cilEsclavoEmb"], "chasis", mira=IZQUIERDA)
pieza("pedalEmbrague", "Pedal del embrague", "sfPedal", S, ("Palanca de acero con hule.", "Al pisarlo se separa el motor de la caja para cambiar de marcha.", "Va a la izquierda del freno."), ["cortafuego"], args=(True,), pos=(73, 95, -53), sujeta="tuercas", grupos=("chasis", "interior"), mira=IZQUIERDA)

# ---------- Ruedas ----------
S = "Ruedas"
POS = [(X, Y, 83, 0), (X, Y, -83, 180), (XT, Y, 83, 0), (XT, Y, -83, 180)]
NOM = ("delantera derecha", "delantera izquierda", "trasera derecha", "trasera izquierda", "de repuesto")
SUF = ("DelDer", "DelIzq", "TrasDer", "TrasIzq", "Repuesto")
for i, suf in enumerate(SUF):
    rep = i == 4
    s = 1 if i % 2 == 0 else -1
    pos, giro = ((-219, 108, 0), (0, -90, 0)) if rep else (POS[i][:3], (0, POS[i][3], 0))
    E = {"grupos": ("chasis", "carroceria") if rep else "chasis", "mira": ATRAS if rep else DERECHA if s > 0 else IZQUIERDA, **({"puerta": "porton"} if rep else {})}
    ap = "soporteRepuesto" if rep else f"disco{suf}"
    pieza(f"rin{suf}", f"Rin {NOM[i].replace('ra ', 'ro ').replace('cha', 'cho').replace('rda', 'rdo')}", "jpRin", S, ("Rin de aluminio de 18 x 7.5 pulgadas, pulido, con cavidades gris Granite Crystal.", "Sostiene la llanta y se une al vehículo con cinco tuercas.", "Va sobre el disco de freno." if not rep else "Va en el soporte del portón."), [ap], pos=pos, giro=giro, tipo="rin", cantidad=5, sujeta="5 tuercas" if not rep else "3 tuercas", **E)
    pieza(f"llanta{suf}", f"Llanta {NOM[i]}", "jpLlanta", S, ("Llanta 255/70 R18 para todo terreno.", "Agarra el camino y absorbe los baches pequeños.", "Va montada en el rin."), [f"rin{suf}"], pos=pos, giro=giro, tipo="llanta", cantidad=5, **E)
    pieza(f"tapaRin{suf}", f"Tapa central {NOM[i]}", "jpTapaRin", S, ("Tapa plástica a presión.", "Cubre el centro del rin.", "Va en el agujero central."), [f"rin{suf}"], pos=pos, giro=giro, tipo="tapaRin", cantidad=5, **E)
    g = pi / 2 + pi / 5
    for n in range(3 if rep else 5):
        a = g + (n * 2 * pi / 5 if not rep else (0, 2, 3)[n] * 2 * pi / 5)
        u, v = 6.35 * cos(a), 6.35 * sin(a)
        p = (pos[0] - 1.6, pos[1] + v, pos[2] + u) if rep else (pos[0] + (u if s > 0 else -u), pos[1] + v, pos[2] + s * 1.6)
        pieza(f"tuerca{suf}{n + 1}", f"Tuerca de la rueda {NOM[i]} {n + 1}", "sfTuercaRueda", S, ("Tuerca cromada de punta cónica.", "Aprieta el rin contra la maza.", "Va en un espárrago."), [f"rin{suf}"], pos=p, giro=giro, tipo="tuercaRueda", cantidad=23, **E)

# ---------- Escape ----------
S = "Escape"
for suf, s, n in (("Der", 1, 101), ("Izq", -1, 101)):
    lado = "derecho" if s > 0 else "izquierdo"
    z = 26.4 * s
    ruta = [[102, 76, 22 * s], [101, 70, 27 * s], [92, 61, 27 * s], [72, 56, z]]
    pieza(f"tuboEsc{suf}", f"Tubo delantero {lado}", "sfTubo", S, ("Tubo de acero inoxidable con brida.", "Lleva los gases del motor al catalizador.", "Va atornillado a la culata."), ["chasis"], args=(ruta, 2.6, [[[102, 76.4, 21.4 * s], "y", 4.6]]), sujeta="4 pernos", **B)
    forma(f"catalizador{suf}", f"Catalizador {lado}", [["torno", "galvanizado", [[2.7, 14], [3.4, 13], [5.6, 9], [5.6, -9], [3.4, -13], [2.7, -14]], [0, 0, 0], "x"], ["aro", "galvanizado", 5.65, 0.2, [6, 0, 0], "x"], ["aro", "galvanizado", 5.65, 0.2, [-6, 0, 0], "x"]], S, ("Cápsula de acero con cerámica y metales preciosos.", "Convierte los gases dañinos en otros menos tóxicos.", "Va en cada tubo, junto a la caja."), [f"tuboEsc{suf}"], pos=(58, 55.6, z), sujeta="soldadura al tubo", **B)
    for q, x in enumerate((77, 40)):
        forma(f"sensorOx{suf}{q + 1}", f"Sensor de oxígeno {lado} {q + 1}", [["y", "zinc", 1, 2, [0, 0, 0], 1, 6], ["y", "aceroPulido", 0.7, 4, [0, 3, 0]], ["tubo", "negro", [[0, 5, 0], [0, 8, 2 * s], [4, 11, 3 * s]], 0.3]], S, ("Sonda de cerámica.", "Mide el oxígeno de los gases para ajustar la mezcla.", f"Va {'antes' if not q else 'después'} del catalizador."), [f"catalizador{suf}"], pos=(x, 58.8 if not q else 56, z), tipo="sensorOx", cantidad=4, grupos=("chasis", "electrico"), mira=DEBAJO)
pieza("tuboUnion", "Tubo de unión", "sfTubo", S, ("Tubo de acero en Y.", "Junta los gases de los dos lados.", "Cruza por debajo de la caja."), ["catalizadorDer", "catalizadorIzq"], args=([[45, 55.4, -26.4], [36, 50, -27], [30, 39.6, -20], [28, 38.4, 0], [25, 41, 20], [18, 44, 27]], 2.6, []), **B)
pieza("tuboDerUnion", "Tubo derecho de unión", "sfTubo", S, ("Tubo corto de acero.", "Lleva los gases del catalizador derecho a la unión.", "Va del lado derecho."), ["catalizadorDer"], args=([[45, 55.4, 26.4], [34, 50, 27], [18, 44, 27]], 2.6, []), **B)
forma("abrazaderaEsc1", "Abrazadera delantera del escape", [["x", "zinc", 3.5, 3.4], ["perno", "zinc", [0.8, 3.6, 0], "+y", 0.5], ["perno", "zinc", [-0.8, 3.6, 0], "+y", 0.5]], S, ("Banda de acero con tornillo.", "Une dos tubos sin fugas.", "Va en la unión de los tubos."), ["tuboUnion", "tuboDerUnion"], pos=(16, 44, 27), tipo="abrazaderaEsc", cantidad=2, **B)
pieza("tuboExt", "Tubo de extensión", "sfTubo", S, ("Tubo largo de acero.", "Lleva los gases hacia atrás.", "Va del lado derecho y pasa sobre el eje trasero."), ["abrazaderaEsc1"], args=([[16, 44, 27], [-20, 43, 26], [-70, 43, 24], [-96, 48, 22], [-112, 54, 21], [-128, 54, 20], [-141, 50, 14]], 2.8, []), **B)
forma("abrazaderaEsc2", "Abrazadera trasera del escape", [["x", "zinc", 3.6, 3.4], ["perno", "zinc", [0.8, 3.7, 0], "+y", 0.5], ["perno", "zinc", [-0.8, 3.7, 0], "+y", 0.5]], S, ("Banda de acero con tornillo.", "Une dos tubos sin fugas.", "Va antes del silenciador."), ["tuboExt"], pos=(-140, 50.4, 14.6), giro=(0, 25, 18), tipo="abrazaderaEsc", cantidad=2, **B)
pieza("silenciador", "Silenciador", "sfSilenciador", S, ("Tambor ovalado de acero.", "Reduce el ruido del escape.", "Va atravesado, detrás del eje trasero."), ["abrazaderaEsc2"], args=(54, 24, 14), pos=(-160, 46, 2), giro=(0, 90, 0), numero=9, sujeta="colgantes de hule", **B)
pieza("tuboCola", "Tubo de cola", "sfTubo", S, ("Tubo de acero curvado.", "Saca los gases por detrás.", "Va del silenciador a la esquina derecha."), ["silenciador"], args=([[-164, 45, 28], [-165, 44.4, 40], [-168, 44, 52], [-176, 44, 58], [-190, 43, 59]], 2.7, []), **B)
forma("puntaEscape", "Punta del escape", [["torno", "cromo", [[3.4, -5], [3.4, 5], [3.1, 5], [3.1, -5], [3.4, -5]], [0, 0, 0], "x"]], S, ("Manguito cromado.", "Remata la salida del escape.", "Va en la punta del tubo."), ["tuboCola"], pos=(-189, 43, 59), **B)
varias("colganteEsc", "Colgante del escape", [["caja", "hule", [2, 6, 3.6], [0, 0, 0], 0.8], ["z", "zinc", 0.5, 6, [0, 2, 0]], ["z", "zinc", 0.5, 6, [0, -2, 0]]], S, ("Taco de hule con dos agujeros.", "Cuelga el escape y no deja pasar la vibración.", "Va entre el tubo y el bastidor."), [(-60, 48.6, 27), (-150, 54, -20), (-172, 51, 36)], lambda i: [("tuboExt", "silenciador", "tuboCola")[i]], **B)

# ---------- Combustible ----------
S = "Combustible"
pieza("tanque", "Tanque de gasolina", "jpTanque", S, ("Depósito de plástico de 70 litros.", "Guarda la gasolina.", "Va del lado izquierdo, delante del eje trasero."), ["chasis"], sujeta="el protector y 2 correas", **B)
pieza("protectorTanque", "Protector del tanque", "jpProtectorTanque", S, ("Bandeja de acero.", "Protege el tanque de las piedras.", "Va por debajo del tanque."), ["tanque"], sujeta="pernos al bastidor", **B)
pieza("bombaGasolina", "Bomba de gasolina con medidor", "sfBombaGasolina", S, ("Módulo con bomba eléctrica, filtro y flotador.", "Manda la gasolina al motor y mide cuánta queda.", "Va dentro del tanque, por arriba."), ["tanque"], pos=(-40, 52.6, -20.5), sujeta="1 anillo de seguridad", grupos=("chasis", "electrico"), mira=ARRIBA)
forma("anilloBomba", "Anillo de seguridad de la bomba", [["torno", "zinc", tubo(7.4, 5, 0, 0.5), [0, 0, 0], "y"], *[["caja", "zinc", [1.6, 0.8, 1], [round(6.8 * cos(a * pi / 3), 2), 0.8, round(6.8 * sin(a * pi / 3), 2)], 0.2] for a in range(6)]], S, ("Aro de acero.", "Aprieta la bomba contra el tanque.", "Va sobre la bomba."), ["bombaGasolina"], pos=(-40, 53.2, -20.5), mira=ARRIBA, **C)
cable("tuboLlenado", "Tubo de llenado", "mangueraGruesa", S, [[-166, 104, -72], [-160, 92, -66], [-146, 74, -56], [-110, 66, -44], [-88, 54, -28], [-80, 46, -24]], ("Tubo ancho.", "Lleva la gasolina desde la boca hasta el tanque.", "Va por el costado izquierdo."), ["tanque", "costadoIzq"], "chasis", mira=IZQUIERDA)
cable("lineaGasolina", "Línea de gasolina", "manguera", S, [[-38, 55, -20], [-20, 56, -30], [40, 57, -33], [84, 66, -34], [90, 92, -20]], ("Tubo de plástico a presión.", "Lleva la gasolina del tanque a los inyectores.", "Va por dentro del larguero izquierdo."), ["bombaGasolina"], "chasis", mira=DEBAJO)
forma("canister", "Filtro de vapores", [["caja", "negro", [18, 9, 12], [0, 0, 0], 1.4], ["x", "negro", 0.8, 3, [10, 2, 3]], ["x", "negro", 0.8, 3, [10, 2, -3]]], S, ("Caja con carbón activado.", "Atrapa los vapores de gasolina para que no salgan al aire.", "Va cerca del tanque."), ["chasis"], pos=(-98, 47, -20), sujeta="3 pernos", **B)
cable("mangCanister", "Manguera del filtro de vapores", "manguera", S, [[-88, 49, -17], [-70, 54, -14], [-50, 54, -16]], ("Manguera delgada.", "Lleva los vapores del tanque al filtro.", "Va sobre el tanque."), ["canister", "tanque"], "chasis", mira=DEBAJO)

# ---------- Refrigeracion ----------
S = "Refrigeración"
R = {"grupos": "chasis", "mira": (1, 0.5, 0.35)}
pieza("radiador", "Radiador", "sfRadiador", S, ("Panel de tubos y aletas de aluminio.", "Enfría el refrigerante con el aire que entra por la parrilla.", "Va detrás de la parrilla."), ["chasis", "soporteRadiador"], pos=(166, 81, 0), numero=1, **R)
for clave, nom, y, n in (("aislRadSup", "Aislador superior del radiador", 107.4, 2), ("aislRadInf", "Aislador inferior del radiador", 57.4, 3)):
    par(clave, nom, [["y", "hule", 1.8, 2.4], ["y", "hule", 2.4, 0.7, [0, 0.8 if y > 80 else -0.8, 0]]], S, ("Taco de hule.", "Sostiene el radiador sin que vibre.", "Va entre el radiador y su soporte."), ["radiador"], pos=(166, y, 25), igual=True, numero=n, **C)
forma("drenajeRad", "Llave de drenaje", [["x", "plastico", 0.9, 3], ["caja", "plastico", [1, 3, 0.8], [-1.8, 0, 0], 0.3]], S, ("Llave plástica.", "Permite vaciar el refrigerante.", "Va abajo del radiador."), ["radiador"], pos=(162.4, 63, -30), numero=4, mira=DEBAJO, **C)
forma("tapaRad", "Tapa del radiador", [["y", "zinc", 2.6, 0.9], ["y", "zinc", 2, 1, [0, 0.8, 0]], ["caja", "zinc", [6.4, 0.6, 1.8], [0, 0.4, 0], 0.3]], S, ("Tapa con resorte a presión.", "Mantiene la presión para que el refrigerante no hierva.", "Va arriba del radiador."), ["radiador"], pos=(166, 108, -10), numero=5, mira=ARRIBA, **C)
forma("motorVent", "Motor del ventilador", [["x", "negro", 4.4, 6], ["x", "aceroPulido", 0.6, 9], ["caja", "negro", [2, 2, 3], [-2, 4.6, 0], 0.4]], S, ("Motor eléctrico.", "Hace girar las aspas cuando el refrigerante se calienta.", "Va al centro de la tolva."), ["tolva"], pos=(154.6, 85, 0), numero=12, grupos=("chasis", "electrico"), mira=ARRIBA)
pieza("tolva", "Tolva del ventilador", "jpElectroventilador", S, ("Marco de plástico.", "Obliga al aire a pasar por todo el radiador.", "Va detrás del radiador."), ["radiador"], pos=(163, 85, 0), numero=11, sujeta="2 tornillos y 2 ganchos", mira=(-0.8, 1, 0.6), **C)
pieza("aspas", "Aspas del ventilador", "jpAspas", S, ("Rueda con siete aspas.", "Jala el aire a través del radiador.", "Va en el eje del motor, dentro de la tolva."), ["motorVent"], pos=(159.6, 85, 0), numero=15, sujeta="1 tuerca", mira=(-0.8, 1, 0.6), **C)
cable("mangSup", "Manguera superior", "mangueraGruesa", S, [[162, 102, 26], [152, 104, 22], [142, 102, 8], [134, 96, 4]], (*MANG, "Lleva el refrigerante caliente del motor al radiador.", "Va arriba, al frente."), ["radiador"], "chasis", numero=6, mira=ARRIBA)
cable("mangInf", "Manguera inferior", "mangueraGruesa", S, [[162, 60, -26], [152, 64, -24], [144, 72, -14], [136, 80, -6]], (*MANG, "Devuelve el refrigerante frío al motor.", "Va abajo, al frente."), ["radiador"], "chasis", numero=6, mira=FRENTE)
forma("botellaRad", "Depósito de recuperación", [["caja", "tanqueC", [14, 22, 13], [0, 0, 0], 2.6], ["y", "negro", 2.4, 2, [2, 12, 0]], ["tubo", "hule", [[2, 12.4, 0], [6, 14, 4], [14, 14, 14]], 0.4]], S, ("Botella transparente.", "Recibe el refrigerante que sobra cuando se calienta.", "Va al lado izquierdo del radiador."), ["faldonIzq"], pos=(147, 95, -46), sujeta="2 tornillos", mira=ARRIBA, **C)
forma("condensador", "Condensador del aire acondicionado", [["caja", "aluminio", [1.6, 38, 62], [0, 0, 0], 0.2], *[["caja", "negroMate", [1.7, 0.2, 60], [0, -17.4 + i * 2.2, 0], 0] for i in range(17)], ["y", "aluminio", 1.1, 40, [0, 0, 31.6]], ["y", "aluminio", 1.1, 40, [0, 0, -31.6]]], S, ("Panel de tubos y aletas.", "Enfría el gas del aire acondicionado.", "Va delante del radiador."), ["radiador"], pos=(170.6, 85, 0), sujeta="4 tornillos", **R)
