"""Motor: 1084 cc, dos cilindros en linea, Unicam de 8 valvulas, enfriado por agua, con caja DCT."""
from math import cos, hypot, pi, sin

from ._moto import AGUJAS, ARANDELA, BOLAS, BUJE, HULE, ORING, RETEN, girar, pieza, serie

CIG, PRIM, SEC, BALD, BALT = (0, 0), (-13.6, 1.8), (-20.2, -1.2), (10.2, -4.6), (-4.6, -9)
LOCO1, LOCO2, MARCHA, TAMBOR = (-6, 4.4), (-8.6, 7.86), (-10.6, 9.6), (-19.4, -9.4)
BARRA_P, BARRA_S, BOMBA = (-13.6, -6.4), (-24.6, -7.6), (3.4, -11)
CAMBIO2, CAMBIO1, SERVO = (-16.7, -10), (-14.8, -9.7), (-12.2, -10.4)
CZ = (-5.3, 5.3)
G = {"grupos": "motor", "marco": "atMotor"}
C = {"grupos": "motor", "marco": "atCil"}
ME = ("motor", "electrico")


def en(base, z=0):
    return (base[0], base[1], z)


def rodamiento(clave, nombre, seccion, eje, r, ri, ancho, z, apoyo, donde="Entra en su alojamiento del cárter."):
    pieza(clave, nombre, "rodamiento", seccion, (BOLAS, "Sostiene el eje y lo deja girar casi sin fricción.", donde), [apoyo], args=(r, ri, ancho), pos=en(eje, z), **G)


def arandela(clave, nombre, seccion, eje, z, r, ri, apoyo, uso="Separa las piezas para que giren sin rozarse.", donde="Va en el eje.", g=0.14, estrias=False, **kw):
    pieza(clave, nombre, "hArandelaEstriada" if estrias else "arandela", seccion, (ARANDELA, uso, donde), [apoyo], args=(r, ri) if estrias else (r, ri, g), pos=en(eje, z), **G, **kw)


def oring(clave, nombre, seccion, r, g, pos, apoyo, uso="Sella la unión para que no se fugue el aceite.", donde="Va en su ranura.", giro=(90, 0, 0), **kw):
    pieza(clave, nombre, "anilloO", seccion, (ORING, uso, donde), [apoyo], args=(r, g), pos=pos, giro=giro, **{**G, **kw})


# ---------- Carter ----------
S = "Cárter"
pieza("carterSup", "Cárter superior con cilindros", "atCarterSup", S,
      ("Bloque de aluminio. Los dos cilindros de 92 mm son parte de él.", "Contiene los pistones y sostiene por arriba el cigüeñal y los ejes de la caja.",
       "Es la base del motor. Se une al cárter inferior y se atornilla al chasis."), sujeta="28 pernos junto con el cárter inferior", **G)
serie(2, "colgante", "Casquillo de soporte del motor", "hAnillo", S, (BUJE, "Es el punto firme donde el chasis sujeta el motor.", "Entra en la oreja trasera del cárter."), ["carterSup"],
      args=lambda i: ("zinc", 1.5, 0.6, 1.4), pos=lambda i: (-24.4, 3.6, (-9.4, 9.4)[i]), **G)
serie(2, "surtidor", "Surtidor de aceite del pistón", "atSurtidor", "Lubricación", ("Boquilla de latón.", "Lanza aceite a la parte de abajo del pistón para enfriarlo.", "Va en el cárter superior, uno por cilindro."),
      ["carterSup"], pos=lambda i: (-3.4, 5.4, CZ[i]), giro=lambda i: (0, 0, -14), **G)
serie(3, "orificio", "Orificio calibrado de aceite", "atOrificio", "Lubricación", ("Pieza de latón con un agujero fino.", "Regula cuánto aceite pasa a cada circuito.", "Va dentro de los conductos del cárter."),
      ["carterSup"], pos=lambda i: ((-5, 8.6, 11.6), (-8.2, 6.8, 11.6), (5.6, 8.6, 11.6))[i], **G)

# ---------- Cigueñal, bielas y pistones ----------
S = "Cigüeñal"
serie(3, "metalSup", "Casquillo superior del cigüeñal", "atMetal", S, ("Media luna de metal liso y suave.", "El cigüeñal flota en ella sobre una película de aceite.", "Va en el cárter superior. Son 6 mitades en total."),
      ["carterSup"], args=lambda i: (2.27, 1.8, 1), pos=lambda i: (0, 0, (-10.6, 0, 10.6)[i]), **G)
pieza("ciguenal", "Cigüeñal de 270 grados", "atCiguenal", S,
      ("Eje de acero con dos codos separados 270 grados y cuatro contrapesos.", "Convierte el sube y baja de los pistones en giro. El orden de encendido desigual le da su sonido y su agarre en tierra.",
       "Va entre los dos cárteres, sobre tres apoyos."), ["metalSup1", "metalSup2", "metalSup3"], sujeta="las dos mitades del cárter", **G)
R, L = 4.075, 13.6
ALTO = (R + L, (L * L - R * R) ** 0.5)
for i, z in enumerate(CZ, 1):
    lado = ("izquierdo", "derecho")[i - 1]
    codo = (0, R) if i == 1 else (R, 0)
    pieza(f"biela{i}", f"Biela del cilindro {lado}", "atBiela", S, ("Barra de acero forjado con dos ojos.", "Une el pistón con el cigüeñal.", f"Abraza el codo {lado} del cigüeñal."), ["ciguenal"], args=(i - 1,), **C)
    for k, m in ((1, 1), (2, -1)):
        pieza(f"metalBiela{2 * i - 2 + k}", f"Casquillo de biela {2 * i - 2 + k}", "atMetal", S, ("Media luna de metal liso.", "Deja girar el cigüeñal dentro de la biela.", "Va en el ojo grande de la biela, dos por biela."),
              [f"biela{i}"], args=(2.12, 2, m), pos=(*codo, z), tipo="metalBiela", cantidad=4, **C)
        g = 0 if i == 1 else 17.43
        dx, dy = girar(2.55 * m, 0, g)
        pieza(f"pernoBiela{2 * i - 2 + k}", f"Perno de biela {2 * i - 2 + k}", "atPernoBiela", S, ("Perno de acero de alta resistencia.", "Cierra la tapa de la biela.", "Van dos en cada biela."),
              [f"biela{i}"], pos=(round(codo[0] + dx, 3), round(codo[1] + dy, 3), z), giro=(0, 0, g), tipo="pernoBiela", cantidad=4, **C)
    P, y = "Pistones", round(ALTO[i - 1], 3)
    pieza(f"piston{i}", f"Pistón {lado} de 92 mm", "atPiston", P, ("Cilindro corto de aluminio con falda recortada y rebajes para las válvulas.", "Recibe la fuerza de la explosión y la pasa a la biela. Su carrera es de 81.5 mm.",
          f"Se mueve dentro del cilindro {lado}."), [f"biela{i}", "carterSup"], pos=(0, y, z), tipo=f"piston{i}", cantidad=2, **C)
    pieza(f"anillos{i}", f"Juego de anillos {lado}", "atAnillos", P, ("Dos anillos de compresión y uno de aceite.", "Sellan los gases y limpian el aceite de la pared.", "Van en las ranuras del pistón."),
          [f"piston{i}"], pos=(0, y, z), tipo="anillos", cantidad=2, **C)
    pieza(f"pasador{i}", f"Pasador del pistón {lado}", "atPasador", P, ("Tubo corto de acero muy duro.", "Une el pistón con la biela.", "Atraviesa el pistón y el ojo de la biela."), [f"piston{i}"],
          pos=(0, y, z), giro=(0, 90, 0), tipo="pasadorPiston", cantidad=2, **C)
    for k, x in ((1, -3.05), (2, 3.05)):
        pieza(f"seguroPis{2 * i - 2 + k}", f"Seguro del pasador {2 * i - 2 + k}", "seguro", P, ("Aro de alambre abierto.", "Evita que el pasador se salga y raye el cilindro.", "Entra en una ranura del pistón, uno a cada lado."),
              [f"pasador{i}"], args=(1.08, 0.09), pos=(x, y, z), giro=(0, 90, 0), tipo="seguroPis", cantidad=4, **C)

# ---------- Balanceadores ----------
S = "Balanceadores"
pieza("balDel", "Eje balanceador delantero", "atBalanceador", S, ("Eje con una masa descentrada.", "Gira al revés que el cigüeñal y cancela su vibración. En su punta también mueve la bomba de agua.", "Va delante del cigüeñal."),
      ["ciguenal"], args=("del",), pos=en(BALD), **G)
pieza("engBalDel", "Engrane del balanceador delantero (56 dientes)", "atEngrane", S, ("Rueda dentada del mismo tamaño que la del cigüeñal.", "Hace girar el balanceador a la velocidad del motor.", "Va en el extremo izquierdo del eje."),
      ["balDel"], args=(56, 5.6, -9.4, -8.3, 0.92, 5, 0.34), pos=en(BALD), **G)
pieza("pesoBal", "Contrapeso izquierdo del balanceador", "atPesoBal", S, ("Masa de acero en forma de media luna.", "Completa el peso del balanceador delantero.", "Va en el lado izquierdo del eje."), ["balDel"], pos=en(BALD), sujeta="1 perno", **G)
pieza("chavetaBal", "Chaveta del balanceador", "hChaveta", S, ("Media luna de acero.", "Fija la posición exacta del engrane.", "Entra en una ranura del eje."), ["balDel"], args=(1.2,), pos=(10.2, -3.72, -8.9), giro=(0, 90, 0), **G)
pieza("balTras", "Eje balanceador trasero", "atBalanceador", S, ("Eje con una masa descentrada.", "Trabaja junto con el delantero. Con los dos, el motor vibra muy poco.", "Va detrás y debajo del cigüeñal."), ["ciguenal"], args=("tras",), pos=en(BALT), **G)
pieza("engBalTras", "Engrane del balanceador trasero (46 dientes)", "atEngrane", S, ("Rueda dentada.", "Hace girar el balanceador trasero.", "Va en el extremo derecho del eje."), ["balTras"], args=(46, 4.4, 11.6, 12.6, 0.92, 5, 0.3), pos=en(BALT), **G)
pieza("resorteBal", "Resorte de empuje del balanceador", "hArandelaEstriada", S, ("Arandela elástica.", "Quita el juego del engrane para que no suene.", "Va junto al engrane trasero."), ["engBalTras"], args=(1.6, 0.92), pos=en(BALT, 12.7), **G)
pieza("bujeBal", "Buje del balanceador", "hCasquillo", S, ("Casquillo de acero.", "Mantiene el engrane en su lugar.", "Va en la punta del eje trasero."), ["resorteBal"], args=(1.25, 0.92, 0.9), pos=en(BALT, 12.9), **G)
rodamiento("rodBalT", "Rodamiento del balanceador trasero (17×47×14)", S, BALT, 2.35, 0.9, 1.4, -5.6, "balTras")
pieza("agujasBal", "Rodamiento de agujas del balanceador delantero (18×27)", "hAgujas", S, (AGUJAS, "Sostiene la punta del eje.", "Va en el soporte del balanceador."), ["balDel"], args=(0.92, 1.3, 1.4), pos=en(BALD, 9.4), **G)
serie(4, "pinBal", "Pasador del balanceador", "atPin", S, ("Pin corto de acero.", "Fija las masas y engranes en su posición.", "Va en los ejes balanceadores."), ["balDel", "balTras"], args=lambda i: (1.2, 0.22),
      pos=lambda i: ((12.6, -4.6, -7.9), (7.8, -4.6, -7.9), (-2.8, -9, 11.4), (-6.4, -9, 11.4))[i], **G)

# ---------- Caja de cambios DCT ----------
S = "Caja DCT"
D = hypot(PRIM[0] - SEC[0], PRIM[1] - SEC[1])
# Dientes: los de la lamina de Honda; 16 y 21 salen de las relaciones publicadas de 1.ª y 2.ª.
DIENTES = {1: (16, 41), 2: (21, 37), 3: (24, 33), 4: (30, 34), 5: (37, 36), 6: (34, 30)}
PLANO = {1: -6.2, 3: -3.5, 5: -1, 6: 2, 4: 4.7, 2: 7.5}
pieza("ejeInt", "Eje primario interior", "atEjePrimario", S, ("Eje largo de acero. El engrane de 1.ª (16 dientes) es parte de él.", "Lleva la fuerza del clutch 1 a las velocidades 1, 3 y 5.", "Pasa por dentro del eje exterior."),
      ["carterSup"], args=("interior",), pos=en(PRIM), **G)
serie(2, "agujasEje", "Rodamiento de agujas entre los ejes (28×32×21)", "hAgujas", S, (AGUJAS, "Deja que un eje gire dentro del otro a distinta velocidad.", "Va entre los dos ejes primarios."), ["ejeInt"], args=lambda i: (1.06, 1.14, 2.1), pos=lambda i: en(PRIM, (2, 11.4)[i]), **G)
pieza("ejeExt", "Eje primario exterior", "atEjePrimario", S, ("Eje hueco. El engrane de 2.ª (21 dientes) es parte de él.", "Lleva la fuerza del clutch 2 a las velocidades 2, 4 y 6.", "Rodea la mitad derecha del eje interior."),
      ["agujasEje1", "agujasEje2"], args=("exterior",), pos=en(PRIM), tapa=["agujasEje1", "agujasEje2"], **G)
pieza("ejeSec", "Eje secundario", "atEjeSecundario", S, ("Eje de salida, con estrías a lo largo.", "Lleva el giro de la velocidad elegida al piñón de la cadena.", "Va detrás del eje primario. Su punta izquierda sale del cárter."), ["carterSup"], pos=en(SEC), **G)
DESLIZA = {"M5": 1, "M6": -1, "C3": 1, "C4": 1}


def engrane(e, v, apoyo):
    k = 0 if e == "M" else 1
    n, eje, ri = DIENTES[v][k], ("primario", "secundario")[k], (1.25 if v % 2 else 1.62) if k == 0 else 1.4
    d = DESLIZA.get(f"{e}{v}", 0)
    donde = "Se desliza sobre las estrías, empujado por una horquilla, y se traba con el engrane de al lado." if d else "Gira libre hasta que el engrane de al lado lo traba."
    pieza(f"{e}{v}", f"Engrane de {v}.ª, eje {eje} ({n} dientes)", "atEngraneCaja", S, (f"Rueda dentada de {n} dientes.", f"Da la {v}.ª velocidad junto con su pareja del otro eje.", f"Va en el eje {eje}. {donde}"),
          [apoyo], args=(n, round(D * n / sum(DIENTES[v]), 3), PLANO[v], ri, d), pos=en(PRIM if k == 0 else SEC), **G)


for e, v, a in (("M", 3, "ejeInt"), ("M", 5, "ejeInt"), ("M", 6, "ejeExt"), ("M", 4, "ejeExt"), ("C", 1, "ejeSec"), ("C", 3, "ejeSec"), ("C", 5, "ejeSec"), ("C", 6, "ejeSec"), ("C", 4, "ejeSec"), ("C", 2, "ejeSec")):
    engrane(e, v, a)
for clave, nombre, eje, z, r, ri, l, apoyo in (("collarM3", "Buje del engrane de 3.ª (32×35×13.5)", PRIM, -4.1, 1.42, 1.27, 1.2, "M3"), ("collarM4", "Buje del engrane de 4.ª (40×43×12.5)", PRIM, 4.1, 1.78, 1.63, 1.2, "M4"),
                                             ("collarC1", "Buje del engrane de 1.ª (30×35×13)", SEC, -6.8, 1.58, 1.41, 1.2, "C1"), ("collarC5", "Buje estriado del engrane de 5.ª (30×11)", SEC, -1.6, 1.58, 1.41, 1.2, "C5"),
                                             ("collarC6", "Buje estriado del engrane de 6.ª (30×11)", SEC, 1.4, 1.58, 1.41, 1.2, "C6"), ("collarC2", "Buje del engrane de 2.ª (22×13)", SEC, 6.9, 1.58, 1.41, 1.2, "C2")):
    pieza(clave, nombre, "hCasquillo", S, ("Casquillo de acero pulido.", "Deja que el engrane gire libre sobre el eje.", "Va dentro del engrane."), [apoyo], args=(r, ri, l), pos=en(eje, z), **G)
ARANDELAS = [("arM1", "Arandela del eje primario interior", PRIM, -2.75, 1.7, 1.27, "M3", False), ("arM2", "Arandela de 32 mm", PRIM, -4.35, 1.7, 1.27, "M3", False), ("arM3", "Arandela estriada (32×17×1.67)", PRIM, -2.55, 1.75, 1.27, "arM1", True),
             ("arM4", "Arandela especial (28×42×2)", PRIM, -5.35, 1.8, 1.27, "arM2", False), ("arM5", "Arandela estriada de 40 mm", PRIM, 5.45, 2.05, 1.63, "M4", True),
             ("arC1", "Arandela estriada 1 (30×38×1.5)", SEC, -5.4, 1.9, 1.42, "C1", True), ("arC2", "Arandela estriada 2 (30×38×1.5)", SEC, -0.3, 1.9, 1.42, "C5", True), ("arC3", "Arandela estriada 3 (30×38×1.5)", SEC, 1.15, 1.9, 1.42, "C6", True),
             ("arC4", "Arandela estriada de 30 mm", SEC, 6.55, 1.9, 1.42, "C2", True), ("arC5", "Arandela de seguro de 30 mm", SEC, 6.38, 1.9, 1.42, "arC4", True), ("arC6", "Arandela de empuje 1 (22 mm)", SEC, 8.25, 1.6, 1.42, "C2", False), ("arC7", "Arandela de empuje 2 (22 mm)", SEC, 8.45, 1.6, 1.07, "arC6", False)]
for c, n, eje, z, r, ri, a, e in ARANDELAS:
    arandela(c, n, S, eje, z, r, ri, a, estrias=e, donde=f"Va en el eje {'primario' if eje is PRIM else 'secundario'}, junto a un engrane.")
CLIPS = (("clipM1", "Seguro de 32 mm", PRIM, -2.35, 1.27, "arM3"), ("clipM2", "Seguro de 40 mm", PRIM, 5.7, 1.63, "arM5"), ("clipC1", "Seguro de 30 mm (1)", SEC, -5.2, 1.42, "arC1"), ("clipC2", "Seguro de 30 mm (2)", SEC, -0.05, 1.42, "arC2"), ("clipC3", "Seguro de 30 mm (3)", SEC, 0.95, 1.42, "arC3"))
for c, n, eje, z, r, a in CLIPS:
    pieza(c, n, "hSeguro", S, ("Aro elástico abierto.", "Impide que los engranes se corran.", "Entra en una ranura del eje."), [a], args=(r,), pos=en(eje, z), **G)
rodamiento("rodPrimIzq", "Rodamiento izquierdo del eje primario (25×56×15)", S, PRIM, 1.85, 1.07, 1.1, -8.7, "ejeInt")
rodamiento("rodPrimDer", "Rodamiento derecho del eje primario (40×76×18)", S, PRIM, 3.75, 1.62, 1.6, 9.7, "ejeExt")
rodamiento("rodSecIzq", "Rodamiento izquierdo del eje secundario (30×72×19)", S, SEC, 3.6, 1.42, 1.3, -8.6, "ejeSec")
rodamiento("rodSecDer", "Rodamiento derecho del eje secundario (22 mm)", S, SEC, 1.85, 1.06, 1.1, 9.8, "ejeSec")
pieza("retenSec", "Retén del eje secundario (39×72×8)", "reten", S, (RETEN, "Evita que salga aceite por el piñón.", "Va por fuera del rodamiento izquierdo."), ["rodSecIzq"], args=(3.6, 1.95, 0.6), pos=en(SEC, -9.3), **G)
pieza("collarSal", "Buje de salida (22×13)", "hCasquillo", S, ("Casquillo pulido.", "Es la superficie donde roza el retén.", "Va en la punta izquierda del eje secundario."), ["ejeSec"], args=(1.92, 1.42, 1.4), pos=en(SEC, -9.8), **G)
serie(4, "anilloSello", "Anillo de sello del eje primario (28 mm)", "hAroMuelle", S, ("Aro fino y elástico.", "Mantiene la presión de aceite que mueve los clutches.", "Va en las ranuras del eje primario."), ["ejeInt"],
      args=lambda i: (1.12, 0.98, 0.14), pos=lambda i: en(PRIM, 19.9 + i * 0.75), **G)
INTERIOR = [f"M{v}" for v in (3, 4, 5, 6)] + [f"C{v}" for v in range(1, 7)] + [a[0] for a in ARANDELAS] + [c[0] for c in CLIPS] + ["collarM3", "collarM4", "collarC1", "collarC5", "collarC6", "collarC2"]

S = "Cambio eléctrico"
pieza("tambor", "Tambor de cambios", "atTambor", S, ("Cilindro de acero con ranuras curvas.", "Al girar mueve las cuatro horquillas para preparar la siguiente velocidad.", "Va dentro del cárter, debajo de la caja."), ["carterSup"], pos=en(TAMBOR), **G)
for clave, nombre, barra, eje, z, que, a in (("horqIzq", "Horquilla izquierda", BARRA_P, PRIM, -0.07, "el engrane de 5.ª del eje primario", "M5"), ("horqCen1", "Horquilla central 1", BARRA_S, SEC, -2.57, "el engrane de 3.ª del eje secundario", "C3"),
                                            ("horqDer", "Horquilla derecha", BARRA_P, PRIM, 1.07, "el engrane de 6.ª del eje primario", "M6"), ("horqCen2", "Horquilla central 2", BARRA_S, SEC, 5.63, "el engrane de 4.ª del eje secundario", "C4")):
    pieza(clave, f"{nombre} de cambios", "hHorquilla", S, ("Pieza de acero en forma de media luna.", f"Desliza {que} para meter la velocidad.", "Corre sobre su eje, con un perno en la ranura del tambor."),
          ["tambor", a], args=((round(eje[0] - barra[0], 2), round(eje[1] - barra[1], 2)), z, 2.35), pos=en(barra), **G)
for i, (barra, a) in enumerate(((BARRA_P, ["horqIzq", "horqDer"]), (BARRA_S, ["horqCen1", "horqCen2"])), 1):
    pieza(f"barraHorq{i}", f"Eje de horquillas {i}", "hVarilla", S, ("Varilla de acero pulido.", "Es el riel por donde se deslizan las horquillas.", "Se apoya en las paredes del cárter."), a, args=(17.4, 0.58), pos=en(barra, 1.2), tipo="barraHorq", cantidad=2, **G)

# ---------- Carter inferior ----------
S = "Cárter"
serie(3, "metalInf", "Casquillo inferior del cigüeñal", "atMetal", "Cigüeñal", ("Media luna de metal liso y suave.", "Sostiene el cigüeñal por abajo.", "Va en el cárter inferior."), ["ciguenal"], args=lambda i: (2.27, 1.8, -1), pos=lambda i: (0, 0, (-10.6, 0, 10.6)[i]), **G)
serie(3, "guiaCarter", "Guía del cárter (8×14)", "aPin", S, (BUJE, "Alinea las dos mitades del cárter.", "Va en la unión de los cárteres."), ["carterSup"], args=lambda i: (1.4, 0.4), pos=lambda i: ((12.6, -1, -8.6), (-24.6, -2, 9), (12.6, -1, 11.6))[i], **G)
DENTRO = ["ciguenal", "metalSup1", "metalSup2", "metalSup3", "metalInf1", "metalInf2", "metalInf3", "biela1", "biela2", *[f"metalBiela{i}" for i in range(1, 5)], *[f"pernoBiela{i}" for i in range(1, 5)], "balDel", "pesoBal", "chavetaBal", "agujasBal", "balTras", "rodBalT",
          "ejeInt", "ejeExt", "ejeSec", *INTERIOR, "tambor", "horqIzq", "horqDer", "horqCen1", "horqCen2", "barraHorq1", "barraHorq2", "guiaCarter1", "guiaCarter2", "guiaCarter3", "surtidor1", "surtidor2"]
pieza("carterInf", "Cárter inferior", "atCarterInf", S, ("Mitad de abajo del bloque, de aluminio.", "Cierra el cigüeñal y los ejes, y lleva el aceite al fondo.", "Se atornilla por debajo del cárter superior."),
      ["carterSup", "ciguenal", "balDel", "balTras", "ejeInt", "ejeSec", "tambor"], tapa=DENTRO, sujeta="28 pernos de tres medidas", **G)
serie(4, "tapon14", "Tapón de sello del cárter (14 mm)", "hTapon", S, ("Tornillo corto y ancho.", "Cierra los conductos de aceite que se taladran al fabricar el cárter.", "Va en los costados del cárter."), ["carterInf"],
      pos=lambda i: ((17.2, -4.4, -6), (17.2, -4.4, 6), (-27.8, -5, -4), (-27.8, -5, 5))[i], giro=lambda i: (0, 0, 90 if i < 2 else -90), **G)
pieza("placaRodPrim", "Placa del rodamiento primario", "hPlacaRodamiento", "Caja DCT", ("Placa de acero.", "Impide que el rodamiento se salga.", "Se atornilla al cárter."), ["rodPrimDer", "carterInf"], pos=(-13.6, 6.4, 11.5), giro=(0, 0, 10), sujeta="3 pernos 6×14", **G)
pieza("anilloSec", "Anillo de seguro del rodamiento (72 mm)", "hSeguro", "Caja DCT", ("Aro elástico grande.", "Fija el rodamiento del eje secundario.", "Entra en la ranura del cárter."), ["rodSecIzq"], args=(3.5,), pos=en(SEC, -8.75), **G)
pieza("rodTambor", "Rodamiento del tambor (25×47×8)", "rodamiento", "Cambio eléctrico", (BOLAS, "Deja girar el tambor.", "Va en el lado derecho del cárter."), ["carterInf", "tambor"], args=(2.3, 1.27, 0.8), pos=en(TAMBOR, 10.2), **G)

# ---------- Lubricacion ----------
S = "Lubricación"
pieza("empColador", "Empaque del colador", "hEmpaque", S, (HULE, "Obliga al aceite a pasar por la malla.", "Va en la boca del colador."), ["carterInf"], args=(1.3, 1, 0.3), pos=(-3, -13.3, 3), giro=(90, 0, 0), **G)
pieza("colador", "Colador de aceite", "atColador", S, ("Boca de plástico con malla de acero.", "Detiene las partículas grandes antes de la bomba.", "Cuelga dentro del cárter de aceite."), ["empColador"], pos=(-4, -15.6, 3), **G)
pieza("bombaAceite", "Bomba de aceite", "atBombaAceite", S, ("Cuerpo de aluminio con rotores adentro.", "Empuja el aceite a presión al motor y también a los clutches de la caja DCT.", "Va en el cárter inferior."), ["carterInf"], pos=(3.4, -11, 6), sujeta="3 pernos especiales 6×32", **G)
serie(2, "tuboAlta", "Tubo de paso de aceite", "atTuboAlta", S, ("Tubo corto de acero con dos sellos.", "Lleva el aceite a presión de la bomba al cárter.", "Une la bomba con los conductos."), ["bombaAceite"], args=lambda i: (3,), pos=lambda i: ((-0.4, -13.2, 9), (7, -12.6, 9))[i], **G)
serie(4, "oringAlta", "O-ring del tubo de aceite (7.7×1.9)", "anilloO", S, (ORING, "Sella la punta del tubo.", "Va en cada punta de los dos tubos."), ["tuboAlta1", "tuboAlta2"], args=lambda i: (0.48, 0.1), pos=lambda i: ((-0.4, -13.2, 8.95), (-0.4, -13.2, 12.05), (7, -12.6, 8.95), (7, -12.6, 12.05))[i], giro=lambda i: (90, 0, 0), **G)
serie(4, "respaldoAlta", "Aro de respaldo (8×11)", "arandela", S, ("Aro duro y delgado.", "Evita que la presión saque el o-ring.", "Va junto a cada o-ring."), ["tuboAlta1", "tuboAlta2"], args=lambda i: (0.55, 0.42, 0.1), pos=lambda i: ((-0.4, -13.2, 9.2), (-0.4, -13.2, 11.8), (7, -12.6, 9.2), (7, -12.6, 11.8))[i], **G)
pieza("engBomba", "Engrane de la bomba de aceite (21 dientes)", "atEngrane", S, ("Rueda dentada.", "Hace girar la bomba.", "Va en el eje de la bomba."), ["bombaAceite"], args=(21, 1.9, 14.2, 15, 0.52, 0, 0.3), pos=en(BOMBA), sujeta="1 perno especial de 6 mm", **G)
pieza("placaBomba", "Placa del eje de la bomba", "hPlaquita", S, ("Placa de acero.", "Impide que el eje se corra.", "Va junto al engrane."), ["bombaAceite"], args=(4, 1.8), pos=(3.4, -9, 13.9), **G)
pieza("juntaCarter", "Empaque del cárter de aceite", "atJuntaCarter", S, ("Lámina de fibra.", "Sella el aceite.", "Va entre el cárter inferior y el de aceite."), ["carterInf"], **G)
pieza("carterAceite", "Cárter de aceite", "atCarterAceite", S, ("Depósito de aluminio poco profundo.", "Guarda el aceite del motor, la caja y los clutches. Es bajo para dar 22 cm libres al suelo.", "Va debajo de todo el motor."), ["juntaCarter", "colador"], tapa=["juntaCarter", "colador", "empColador"], sujeta="14 pernos 6×28", **G)
for i, (x, z) in enumerate(((2.6, -4), (-12, 4)), 1):
    pieza(f"araDren{i}", f"Arandela del tapón de drenaje {i}", "hArandelaY", S, ("Aro de aluminio blando.", "Se aplasta y evita fugas.", "Va entre el tapón y el cárter."), ["carterAceite"], args=(1, 0.62, 0.15), pos=(x, -18.95, z), tipo="araDren", cantidad=2, **G)
    pieza(f"tapDren{i}", f"Tapón de drenaje {i} (12×15)", "hTapon", S, ("Tornillo grueso.", "Se quita para sacar el aceite usado.", "Va debajo del motor."), [f"araDren{i}"], pos=(x, -19, z), tipo="tapDren", cantidad=2, **G)
pieza("mallaFiltro", "Malla del filtro de aceite", "atMallaValvula", S, ("Cedazo pequeño de alambre.", "Atrapa lo que se escape del filtro.", "Va en el conducto del filtro."), ["carterInf"], pos=(17, -8.6, -1), giro=(0, 90, 0), **G)
pieza("baseFiltro", "Boquilla del filtro de aceite", "atBoquillaFiltro", S, ("Tubo corto con rosca.", "En ella se enrosca el filtro.", "Va al frente del cárter."), ["carterInf"], pos=(16.6, -8.6, 2), giro=(0, 90, 0), args=(), **G)
pieza("filtroAceite", "Filtro de aceite", "atFiltro", S, ("Cartucho metálico con papel plegado adentro.", "Limpia el aceite del motor. Se cambia completo.", "Se enrosca al frente del motor, detrás del protector."), ["baseFiltro"], pos=(17.2, -8.6, 2), **G)

# ---------- Culata ----------
S = "Culata"
serie(6, "guiaCul", "Guía de la culata (8×20)", "aPin", S, (BUJE, "Alinea la culata con los cilindros.", "Va en la unión de la culata."), ["carterSup"], args=lambda i: (1.6, 0.42), pos=lambda i: ((-6, -9.4), (6, -9.4), (-6, -1.4), (6, -1.4), (-6, 9.2), (6, 9.2))[i][:1] + (20.4,) + ((-6, -9.4), (6, -9.4), (-6, -1.4), (6, -1.4), (-6, 9.2), (6, 9.2))[i][1:], **C)
serie(2, "guiaAgua", "Guía de paso (14×20)", "aPin", S, (BUJE, "Alinea la culata y sella un conducto.", "Va junto al túnel de la cadenilla."), ["carterSup"], args=lambda i: (1.6, 0.68), pos=lambda i: ((-6.6, 7.2)[i], 20.4, 12.4), **C)
pieza("juntaCul", "Empaque de culata", "atJunta", S, ("Lámina de acero de varias capas.", "Sella la presión de la explosión y separa el agua del aceite.", "Va entre los cilindros y la culata."), ["guiaCul1", "guiaCul6"], args=("culata", 20.45), **C)
pieza("culata", "Culata Unicam de 8 válvulas", "atCulata", S, ("Tapa de aluminio de los dos cilindros, con cuatro válvulas en cada uno.", "Forma las cámaras donde se quema la gasolina.", "Se monta sobre los cilindros. La admisión queda atrás y el escape adelante."),
      ["juntaCul", "piston1", "piston2", "anillos1", "anillos2"], tapa=["juntaCul", "piston1", "piston2", "anillos1", "anillos2", "pasador1", "pasador2", *[f"seguroPis{i}" for i in range(1, 5)], *[f"guiaCul{i}" for i in range(1, 7)], "guiaAgua1", "guiaAgua2"], **C)
PERNOS = ((-6, -9.4), (6, -9.4), (-6, -1.4), (6, -1.4), (-6, 9.2), (6, 9.2))
serie(6, "pernoCul", "Perno de culata (12×123)", "atPernoCulata", S, ("Perno largo de alta resistencia, con arandela.", "Aprieta la culata contra los cilindros.", "Van tres atrás y tres adelante."), ["culata"], pos=lambda i: (PERNOS[i][0], 22.5, PERNOS[i][1]), **C)
serie(6, "pernoCul6", "Perno lateral de la culata (6×45.5)", "hPerno", S, ("Perno delgado.", "Refuerza el lado de la cadenilla.", "Va junto al túnel de la cadenilla."), ["culata"], args=lambda i: (4.2, 0.3), pos=lambda i: ((-4.6, 4.6, 0)[i % 3], 25.8, (14.1, -11.7)[i // 3]), giro=lambda i: (-90, 0, 0), **C)
serie(4, "esparrago", "Espárrago del escape (8×25)", "hEsparrago", S, ("Varilla con rosca en las dos puntas.", "Sujeta los tubos de escape.", "Va en la cara de adelante de la culata."), ["culata"], args=lambda i: (2.8,), pos=lambda i: (10.6, 24, CZ[i // 2] + (-3, 3)[i % 2]), giro=lambda i: (0, 90, 0), **C)
serie(2, "oringPozo", "O-ring del pozo de la bujía (49.3 mm)", "anilloO", S, (ORING, "Impide que el aceite llegue a la bujía.", "Va en el borde del pozo."), ["culata"], args=lambda i: (1.45, 0.12), pos=lambda i: (0, 30.5, CZ[i]), **C)
pieza("taponCul", "Tornillo de sello de la culata (14 mm)", "hTapon", S, ("Tornillo corto con arandela.", "Cierra un conducto de agua.", "Va en el costado izquierdo de la culata."), ["culata"], pos=(2, 26.6, -12.1), giro=(90, 0, 0), sujeta="1 arandela de sello", **C)
for clave, nombre, marco, r, que, n in (("Adm", "admisión", "atAdm", 1.82, "Abre para dejar entrar el aire y la gasolina.", "36.5 mm"), ("Esc", "escape", "atEsc", 1.52, "Abre para dejar salir los gases quemados.", "31 mm")):
    for k in range(4):
        i, z = k + 1, CZ[k // 2] + (-1.75, 1.75)[k % 2]
        V = {"grupos": "motor", "marco": marco, "pos": (0, 0, z)}
        cil = ("izquierdo", "derecho")[k // 2]
        pieza(f"guiaV{clave}{i}", f"Guía de válvula ({nombre} {i})", "atGuiaValvula", S, ("Tubo de metal suave.", "Mantiene derecha la válvula.", "Entra a presión en la culata."), ["culata"], tipo=f"guiaV{clave}", cantidad=4, **V)
        pieza(f"valv{clave}{i}", f"Válvula de {nombre} {i}", "atValvula", S, ("Disco de acero resistente al calor, con vástago largo.", que, f"Va en el cilindro {cil}. Asoma arriba, donde lleva el resorte."), [f"guiaV{clave}{i}"], args=(r,), tipo=f"valv{clave}", cantidad=4, **V)
        for parte, titulo, dibujo, que2, uso, donde, antes, total in (
                ("asiento", "Asiento del resorte", "atAsientoResorte", "Arandela de acero.", "Protege la culata del roce del resorte.", "Va debajo del resorte.", "valv", 8),
                ("sello", "Sello de válvula", "atSelloValvula", "Capuchón de hule con un resorte fino.", "Impide que el aceite baje por el vástago y se queme.", "Se encaja en la guía.", "asiento", 8),
                ("resorteV", "Resorte de válvula", "atResorteValvula", "Resorte de acero de alta resistencia.", "Cierra la válvula apenas la leva la suelta.", "Rodea el vástago.", "sello", 8),
                ("platillo", "Retén del resorte", "atPlatillo", "Disco con un agujero cónico.", "Sujeta el resorte comprimido contra la válvula.", "Va encima del resorte.", "resorteV", 8)):
            pieza(f"{parte}{clave}{i}", f"{titulo} ({nombre} {i})", dibujo, S, (que2, uso, donde), [f"{antes}{clave}{i}"], tipo=f"{parte}V", cantidad=total, **V)
        for c, s in ((1, 1), (2, -1)):
            pieza(f"cuna{clave}{2 * k + c}", f"Seguro de válvula ({nombre} {2 * k + c})", "atCuna", S, ("Media luna cónica, muy pequeña.", "Traba el retén al vástago.", "Entra en la ranura del vástago. Van dos por válvula."), [f"platillo{clave}{i}"], args=(s,), tipo=f"cuna{s}", cantidad=16, **V)
PARTES_V = [f"{p}{c}{i}" for p in ("guiaV", "valv", "asiento", "sello", "resorteV", "platillo") for c in ("Adm", "Esc") for i in range(1, 5)] + [f"cuna{c}{i}" for c in ("Adm", "Esc") for i in range(1, 9)]

S = "Distribución"
for k in range(4):
    i, V = k + 1, {"grupos": "motor", "marco": "atAdm", "pos": (0, 0, CZ[k // 2] + (-1.75, 1.75)[k % 2])}
    pieza(f"pastilla{i}", f"Pastilla de calibración {i}", "atPastillaValvula", S, ("Disco pequeño de acero de grosor exacto.", "Ajusta la holgura de la válvula de admisión.", "Va sobre el vástago, debajo del buzo."), [f"cunaAdm{2 * k + 1}", f"cunaAdm{2 * k + 2}"], tipo="pastilla", cantidad=4, **V)
    pieza(f"buzo{i}", f"Buzo de admisión {i}", "atBuzo", S, ("Vaso de acero.", "La leva lo empuja y él abre la válvula.", "Cubre el resorte de la válvula de admisión."), [f"pastilla{i}"], tipo="buzo", cantidad=4, tapa=[f"pastilla{i}"], **V)
LEVA = (-4.7, 31.3)
pieza("arbolLevas", "Árbol de levas Unicam", "atArbolLevas", S, ("Un solo eje con ocho levas.", "Sus levas empujan directamente las válvulas de admisión y, por medio de balancines, las de escape. Así la culata es más angosta y liviana.", "Va acostado en la culata, sobre las válvulas de admisión."),
      ["culata", "buzo1", "buzo2", "buzo3", "buzo4"], pos=en(LEVA), **C)
BAL = []
for k in range(4):
    i, z, s = k + 1, CZ[k // 2] + (-1.75, 1.75)[k % 2], (1, -1)[k % 2]
    pieza(f"balancin{i}", f"Balancín de escape {'A' if s > 0 else 'B'} ({i})", "atBalancin", S, ("Palanca de acero con un rodillo.", "Una leva levanta el rodillo y la otra punta abre la válvula de escape.", "Gira sobre el eje de balancines."), ["arbolLevas", f"cunaEsc{2 * k + 1}", f"cunaEsc{2 * k + 2}"], args=(s,), pos=(0, 0, z), tipo=f"balancin{s}", cantidad=2, **C)
    pieza(f"ajuste{i}", f"Tornillo de ajuste {i}", "atAjuste", S, ("Tornillo fino.", "Regula la holgura de la válvula de escape.", "Va en la punta del balancín."), [f"balancin{i}"], pos=(0, 0, z), tipo="ajuste", cantidad=4, **C)
    pieza(f"tuercaAj{i}", f"Tuerca de ajuste {i}", "atTuercaAjuste", S, ("Tuerca pequeña.", "Fija el tornillo de ajuste.", "Va arriba del balancín."), [f"ajuste{i}"], pos=(5.08, 30.45, z), giro=(0, 0, -16), tipo="tuercaAj", cantidad=4, **C)
    BAL += [f"balancin{i}", f"ajuste{i}", f"tuercaAj{i}", f"buzo{i}", f"pastilla{i}"]
pieza("ejeBalancin", "Eje de balancines", "atEjeBalancin", S, ("Varilla de acero pulido.", "Es el punto fijo donde giran los cuatro balancines.", "Atraviesa el soporte del árbol de levas."), [f"balancin{i}" for i in range(1, 5)], **C)
pieza("puenteLevas", "Soporte del árbol de levas", "atPuenteLevas", S, ("Puente de aluminio con cuatro apoyos.", "Sujeta el árbol de levas y el eje de balancines.", "Se atornilla sobre la culata."), ["arbolLevas", "ejeBalancin"], sujeta="8 pernos", **C)
pieza("engLevas", "Corona de distribución (38 dientes)", "atEngraneLevas", S, ("Rueda dentada con marcas de sincronización.", "Recibe el giro de la cadenilla. Tiene el doble de dientes que la del cigüeñal.", "Va en la punta derecha del árbol de levas."), ["puenteLevas"], pos=en(LEVA), sujeta="2 pernos", **C)
pieza("engCigDist", "Piñón de distribución (19 dientes)", "atEngrane", S, ("Rueda dentada pequeña.", "Mueve la cadenilla.", "Va en el lado derecho del cigüeñal."), ["carterInf"], args=(19, 2.02, 12.3, 12.9, 1.76, 0, 0.3), **G)
for cual, clave, nombre, uso, donde in (("fija", "guiaA", "Guía A de la cadenilla", "Evita que la cadenilla vibre.", "Va fija en el túnel, del lado del escape."), ("tensora", "brazoTensor", "Brazo tensor de la cadenilla", "El tensor lo empuja para mantener estirada la cadenilla.", "Va en el túnel, del lado de la admisión.")):
    pieza(clave, nombre, "atGuiaCadena", S, ("Riel de plástico duro con respaldo de acero.", uso, donde), ["culata"], args=(cual,), sujeta="1 perno especial con arandela", **C)
pieza("cadenilla", "Cadenilla de distribución (130 eslabones)", "atCadenilla", S, ("Cadena fina de acero, bañada en aceite.", "Sincroniza las válvulas con los pistones.", "Pasa por el túnel del lado derecho del motor."), ["engLevas", "engCigDist", "guiaA", "brazoTensor"], **C)
pieza("placaGuia", "Placa guía superior", "atPlacaGuia", S, ("Lámina de acero.", "No deja brincar la cadenilla.", "Va arriba de la corona de distribución."), ["cadenilla"], sujeta="2 pernos", **C)
pieza("juntaTensor", "Empaque del tensor", "atJuntaTensor", S, ("Lámina de fibra.", "Sella el aceite.", "Va entre el tensor y el cilindro."), ["carterSup"], **C)
pieza("tensor", "Tensor de la cadenilla", "atTensor", S, ("Émbolo con resorte y trinquete.", "Compensa el desgaste de la cadenilla sin ajustes.", "Se atornilla detrás del cilindro."), ["juntaTensor", "brazoTensor"], tapa=["juntaTensor"], sujeta="2 pernos", **C)
pieza("tapaTensor", "Tapón del tensor", "hPerno", S, ("Tornillo corto.", "Al quitarlo se puede recoger el tensor.", "Va en la punta del tensor."), ["tensor"], args=(1, 0.36), pos=(-11.9, 17, 12.4), giro=(0, -90, 0), **C)
S = "Encendido"
for k in range(4):
    central = k % 2 == 0
    z = CZ[k // 2]
    pieza(f"bujia{k + 1}", f"Bujía {'central' if central else 'lateral'} del cilindro {('izquierdo', 'derecho')[k // 2]}", "atBujia", S, ("Electrodo de metal con aislante de porcelana.", "Produce la chispa que enciende la mezcla. Cada cilindro lleva dos, para quemarla mejor.",
          "Se enrosca " + ("en el pozo del centro." if central else "al costado de la culata.")), ["culata"], grupos=ME, marco="atCil", pos=(0, 22.6, z) if central else (7.4, 22.6, z - 2.6), giro=(0, 0, 0) if central else (0, 0, -62), tipo="bujia", cantidad=4)
S = "Culata"
pieza("juntaTapa", "Empaque de la tapa de culata", "atJunta", S, ("Aro de hule con la forma de la tapa.", "Evita fugas de aceite en lo más alto del motor.", "Va entre la culata y su tapa."), ["culata"], args=("tapa", 30.85), **C)
serie(2, "selloPozo", "Sello del pozo de la bujía", "hEmpaque", S, (HULE, "Sella el tubo por donde entra la bobina.", "Va entre la tapa y la culata."), ["culata"], args=lambda i: (1.75, 1.35, 0.5), pos=lambda i: (0, 31.3, CZ[i]), giro=lambda i: (90, 0, 0), **C)
pieza("tapaCulata", "Tapa de culata", "atTapaCulata", S, ("Cubierta negra de magnesio con el rótulo Unicam.", "Cierra la parte alta del motor y guarda el aceite.", "Se atornilla encima de la culata."), ["juntaTapa", "puenteLevas", "cadenilla", "selloPozo1", "selloPozo2", *[f"tuercaAj{i}" for i in range(1, 5)]],
      tapa=["juntaTapa", "selloPozo1", "selloPozo2", "arbolLevas", "ejeBalancin", "puenteLevas", "engLevas", "engCigDist", "cadenilla", "placaGuia", "guiaA", "brazoTensor", "oringPozo1", "oringPozo2", *[f"pernoCul{i}" for i in range(1, 7)], *PARTES_V, *BAL], **C)
serie(3, "huleTapa", "Hule del perno de la tapa", "hArandelaY", S, (HULE, "Sella el perno y quita vibración.", "Va debajo de cada perno de la tapa."), ["tapaCulata"], args=lambda i: (0.9, 0.35, 0.4, "hule"), pos=lambda i: ((-5.4, 34.9, 0), (3.6, 35, -9.6), (3.6, 35, 9.6))[i], **C)
serie(3, "pernoTapa", "Perno de la tapa de culata", "hPerno", S, ("Perno con cuello.", "Aprieta la tapa de culata.", "Va sobre su hule."), ["huleTapa1", "huleTapa2", "huleTapa3"], args=lambda i: (2, 0.34), pos=lambda i: ((-5.4, 34.4, 0), (3.6, 34.5, -9.6), (3.6, 34.5, 9.6))[i], giro=lambda i: (-90, 0, 0), **C)
S = "Aire secundario"
serie(2, "guiaAI", "Guía de la válvula de láminas", "aPin", S, (BUJE, "Alinea la tapa de láminas.", "Va en la tapa de culata."), ["tapaCulata"], args=lambda i: (0.9, 0.3), pos=lambda i: (4.6, 34.9, (-6.8, 6.8)[i]), **C)
serie(2, "placaAI", "Placa del puerto de aire", "hPlaquita", S, ("Placa delgada de acero.", "Guía el aire hacia el escape.", "Va debajo de la válvula de láminas."), ["tapaCulata"], args=lambda i: (3.6, 2), pos=lambda i: (2.4, 35.65, (-4.4, 4.4)[i]), giro=lambda i: (90, 0, 0), **C)
serie(2, "lamina", "Válvula de láminas", "atValvulaLamina", S, ("Lengüeta de acero que solo abre hacia un lado.", "Deja entrar aire limpio al escape para terminar de quemar los gases.", "Va sobre la tapa de culata, una por cilindro."), ["placaAI1", "placaAI2"], pos=lambda i: (2.4, 36.1, (-4.4, 4.4)[i]), **C)
pieza("tapaLamina", "Tapa de las válvulas de láminas", "atTapaLamina", S, ("Tapa de plástico con una entrada de aire.", "Reparte el aire entre los dos cilindros.", "Va encima de las láminas."), ["lamina1", "lamina2"], pos=(2.4, 36.4, 0), tapa=["lamina1", "lamina2", "placaAI1", "placaAI2", "guiaAI1", "guiaAI2"], sujeta="2 pernos 6×18", **C)
S = "Enfriamiento"
pieza("huleTermo", "Hule del termostato", "hEmpaque", S, (HULE, "Sella el termostato.", "Rodea el termostato."), ["culata"], args=(2.5, 2.3, 0.4), pos=(8.9, 27, -10), giro=(0, 90, 0), **C)
pieza("termostato", "Termostato", "atTermostato", S, ("Válvula con cera que se dilata.", "Deja pasar el agua al radiador cuando el motor está caliente.", "Va al frente de la culata."), ["huleTermo"], pos=(9.1, 27, -10), **C)
pieza("tapaTermo", "Tapa del termostato", "atTapaTermostato", S, ("Codo de aluminio.", "Une la culata con la manguera del radiador.", "Cubre el termostato."), ["termostato"], pos=(9.3, 27, -10), tapa=["termostato", "huleTermo"], sujeta="2 pernos", **C)
pieza("sensorAgua", "Sensor de temperatura del agua", "hSensorTemp", "Sensores", ("Sensor de rosca con conector.", "Avisa a la computadora qué tan caliente está el motor.", "Se enrosca en la culata."), ["culata"], grupos=ME, marco="atCil", pos=(-2, 25.4, -12.6), giro=(-90, 0, 0))

# ---------- Lado derecho: primaria y doble clutch ----------
S = "Doble clutch"
pieza("engPrimario", "Piñón primario (44 dientes)", "atPinonPrimario", S, ("Rueda dentada de acero.", "Pasa la fuerza del cigüeñal a los dos clutches.", "Va en la punta derecha del cigüeñal."), ["carterInf", "engCigDist"], sujeta="1 perno especial 10×25", **G)
arandela("araPrimario", "Arandela del piñón primario (10.5×36)", S, CIG, 16.1, 1.8, 0.55, "engPrimario", uso="Reparte la presión del perno.", donde="Va en la punta del cigüeñal.", g=0.3)
pieza("pernoPrimario", "Perno del cigüeñal (10×25)", "hPerno", S, ("Perno grueso.", "Aprieta el piñón primario.", "Se enrosca en la punta del cigüeñal."), ["araPrimario"], args=(2.2, 0.5), pos=(0, 0, 16.4), **G)
P = {**G}
pieza("engClutch", "Corona primaria (82 dientes)", "atEngranePrimario", S, ("Rueda dentada grande con resortes que suavizan los tirones.", "Hace girar a la vez las canastas de los dos clutches.", "Va sobre el eje primario, detrás de los clutches."), ["rodPrimDer", "carterInf"], pos=en(PRIM), **P)
arandela("araClu1", "Arandela del clutch 1 (29.5×50×2)", S, PRIM, 15.95, 2.4, 1.5, "engClutch", donde="Va detrás del primer clutch.", g=0.16, tipo="araClu", cantidad=2)
pieza("guiaClu1", "Guía del clutch 1 (30 dientes)", "atGuiaClutch", S, ("Casquillo con estrías.", "Une el clutch 1 con el eje interior.", "Va sobre los ejes primarios."), ["araClu1", "engClutch"], args=(1,), pos=en(PRIM), **P)
CLUTCHES = []
for i, z, eje, vel in ((1, 16.2, "interior", "1.ª, 3.ª y 5.ª"), (2, 19.9, "exterior", "2.ª, 4.ª y 6.ª")):
    base = {**P, "pos": en(PRIM, z), "cantidad": 2}
    if i == 2:
        arandela("araClu2", "Arandela del clutch 2 (29.5×50×2)", S, PRIM, 19.7, 2.4, 1.5, "canasta1", donde="Va entre los dos clutches.", g=0.16, tipo="araClu", cantidad=2)
        pieza("guiaClu2", "Guía del clutch 2", "atGuiaClutch", S, ("Casquillo de acero.", "Centra el segundo clutch.", "Va en la punta de los ejes primarios."), ["araClu2"], args=(2,), pos=en(PRIM), **P)
    pieza(f"canasta{i}", f"Canasta del clutch {i}", "atClutch", S, ("Tambor de aluminio con ranuras.", f"Gira con el motor y arrastra los discos del clutch que mueve {vel}.", "Honda la vende armada con sus discos, maza y pistón."), [f"guiaClu{i}"], args=("canasta",), tipo="canasta", **base)
    pieza(f"pistonClu{i}", f"Pistón hidráulico del clutch {i}", "atClutch", S, ("Disco de aluminio con sello y resortes.", "El aceite a presión lo empuja y él aprieta los discos. No hay cable ni palanca.", "Va en el fondo de la canasta."), [f"canasta{i}"], args=("piston",), tipo="pistonClu", **base)
    pieza(f"mazaClu{i}", f"Maza del clutch {i}", "atClutch", S, ("Pieza de aluminio con dientes por fuera.", f"Recibe la fuerza de los discos y la pasa al eje {eje}.", "Va en el centro de la canasta."), [f"pistonClu{i}"], args=("maza",), tipo="mazaClu", **base)
    pieza(f"discosClu{i}", f"Juego de discos del clutch {i}", "atClutch", S, ("Discos de fricción y de acero, intercalados y bañados en aceite.", "Al apretarse unen el motor con la caja.", "Van entre la canasta y la maza."), [f"mazaClu{i}"], args=("discos",), tipo="discosClu", **base)
    CLUTCHES += [f"{c}{i}" for c in ("canasta", "pistonClu", "mazaClu", "discosClu", "araClu", "guiaClu")]
serie(4, "oringClu", "O-ring del clutch (35×2.2)", "anilloO", S, (ORING, "Sella el aceite a presión de los clutches.", "Va en las guías de los clutches."), ["guiaClu1", "guiaClu2"], args=lambda i: (1.75, 0.11), pos=lambda i: en(PRIM, (16.6, 19.4, 20.4, 22.8)[i]), giro=lambda i: (90, 0, 0), **G)
oring("oringCluG", "O-ring grande del clutch (39.8×2.2)", S, 1.95, 0.11, en(PRIM, 14.4), "engClutch", uso="Sella el aceite a presión.", donde="Va detrás de la corona primaria.")
arandela("araTuerca", "Arandela de la tuerca (22×37×5)", S, PRIM, 23.1, 1.75, 1.08, "discosClu2", uso="Reparte la presión de la tuerca.", donde="Va en la punta del eje primario.", g=0.3)
pieza("tuercaClu", "Tuerca del clutch (22 mm)", "hTuerca", S, ("Tuerca de seguridad.", "Aprieta los dos clutches contra el eje.", "Va en la punta del eje primario."), ["araTuerca"], args=(1.5, 1.05, 0.55), pos=en(PRIM, 23.42), **G)
S = "Mando hidráulico"
pieza("tuboB", "Tubo de alimentación B", "atTuboAceite", S, ("Tubo de acero.", "Lleva aceite a presión al clutch 2.", "Entra en el centro del eje primario."), ["ejeInt", "tuercaClu"], args=("b",), pos=en(PRIM, 16.6), **G)
pieza("tuboA", "Tubo de alimentación A", "atTuboAceite", S, ("Tubo de acero más largo y delgado.", "Lleva aceite a presión al clutch 1.", "Va dentro del tubo B."), ["tuboB"], args=("a",), pos=en(PRIM, 13.2), **G)
oring("oringTuboA", "O-ring del tubo A (6×1.5)", S, 0.36, 0.08, en(PRIM, 23.9), "tuboA")
oring("oringTuboB", "O-ring del tubo B (10.7×1.9)", S, 0.62, 0.1, en(PRIM, 23.6), "tuboB")
pieza("pinTubo", "Pasador de la guía de tubos (5×8)", "atPin", S, ("Pin corto.", "Fija la posición de la guía.", "Va en la guía de los tubos."), ["tuboB"], args=(0.8, 0.22), pos=(-13.6, 3.3, 24), **G)
pieza("guiaTubos", "Guía de los tubos de alimentación", "atGuiaTubos", S, ("Pieza de aluminio.", "Sostiene los dos tubos y los une con los conductos de la tapa.", "Va en la tapa derecha."), ["tuboA", "tuboB", "tuercaClu"], pos=en(PRIM, 23.98), sujeta="2 pernos 5×14", **G)
S = "Cambio eléctrico"
pieza("centroTambor", "Centro del tambor", "atCentroTambor", S, ("Disco con ocho muescas.", "Da a cada velocidad una posición exacta.", "Va en la punta derecha del tambor."), ["rodTambor"], pos=en(TAMBOR), sujeta="1 perno", **G)
pieza("collarTope", "Buje del tope", "hCasquillo", S, ("Casquillo.", "Es el eje del tope.", "Va en el cárter."), ["carterInf"], args=(0.44, 0.3, 0.8), pos=(-22.6, -12, 11), **G)
pieza("topeTambor", "Tope del tambor", "atTopeCambios", S, ("Palanca pequeña con un rodillo.", "Presiona el centro para que cada cambio quede firme.", "Va junto al tambor."), ["centroTambor", "collarTope"], pos=(-22.6, -12, 0), giro=(0, 0, -50), sujeta="1 perno", **G)
arandela("araTope", "Arandela del tope", S, (-22.6, -12), 11.7, 0.7, 0.3, "topeTambor", donde="Va junto al tope.")
pieza("resorteTope", "Resorte del tope del tambor", "hResorte", S, ("Resorte de acero.", "Aprieta el tope contra el tambor.", "Va en el eje del tope."), ["topeTambor"], args=(0.55, 0.7, 3, 0.09), pos=(-22.6, -12, 11.9), **G)

S = "Tapa derecha"
pieza("juntaDer", "Empaque de la tapa derecha", "atJuntaDerecha", S, ("Lámina de fibra.", "Sella el aceite del lado derecho.", "Va entre el cárter y la tapa."), ["carterInf"], **G)
serie(4, "guiaTapaD", "Guía de la tapa derecha", "aPin", S, (BUJE, "Alinea la tapa.", "Va en la orilla del cárter."), ["carterInf"], args=lambda i: (1.2, 0.42), pos=lambda i: ((15.4, -6, 14), (-24.4, -3, 14), (-6.4, 9.2, 14), (4, -14, 14))[i], giro=lambda i: (90, 0, 0), **G)
serie(4, "collarTapa", "Buje de la tapa derecha", "hCasquillo", S, (BUJE, "Da apoyo a los pernos.", "Va en los agujeros de la tapa."), ["carterInf"], args=lambda i: (0.6, 0.36, 0.6), pos=lambda i: ((9.6, 5.2, 14.2), (16, -2, 14.2), (-18, 11.6, 14.2), (-14, -13.2, 14.2))[i], **G)
pieza("tuboTapa", "Tubo de paso de la tapa", "atTuboAlta", "Lubricación", ("Tubo con dos sellos.", "Lleva el aceite del cárter a la tapa.", "Va entre los dos."), ["carterInf"], args=(3.4,), pos=(9.6, -11.4, 13), **G)
pieza("tapaDer", "Tapa derecha del cárter", "atTapaDerecha", S, ("Cubierta de aluminio color bronce, con un bulto redondo para los dos clutches.", "Encierra los clutches, la bomba y la distribución en aceite.", "Se atornilla al lado derecho del motor."),
      ["juntaDer", "discosClu1", "discosClu2", "guiaTubos", "engBomba", "engBalTras"], sujeta="22 pernos de tres medidas",
      tapa=["juntaDer", *CLUTCHES, "oringCluG", *[f"oringClu{i}" for i in range(1, 5)], *[f"anilloSello{i}" for i in range(1, 5)], "engClutch", "araTuerca", "tuercaClu", "engPrimario", "araPrimario", "pernoPrimario", "guiaTubos", "tuboA", "tuboB", "oringTuboA", "oringTuboB", "pinTubo", "engBomba", "placaBomba",
            "engBalTras", "resorteBal", "bujeBal", "centroTambor", "topeTambor", "collarTope", "araTope", "resorteTope", "rodPrimDer", "placaRodPrim", "rodSecDer", "rodTambor", "tuboTapa", "bombaAceite", *[f"guiaTapaD{i}" for i in range(1, 5)], *[f"collarTapa{i}" for i in range(1, 5)]], **G)
pieza("tapaClu", "Tapa redonda de los clutches", "atTapaClutch", S, ("Disco de aluminio con tres tornillos.", "Da acceso a los clutches sin quitar toda la tapa.", "Va en el centro del bulto derecho."), ["tapaDer"], pos=en(PRIM), sujeta="3 pernos", **G)
pieza("tapaTrasD", "Cubierta trasera derecha del motor", "atTapaTrasera", S, ("Placa negra.", "Protege la parte de atrás del cárter.", "Va detrás de la tapa derecha."), ["carterInf"], sujeta="2 pernos", **G)
pieza("juntaBombaA", "Empaque de la bomba de agua", "atJuntaBomba", "Enfriamiento", (HULE, "Sella la bomba.", "Va entre la bomba y la tapa derecha."), ["tapaDer"], pos=en(BALD, 18.6), **G)
pieza("selloAgua", "Sello del tubo de agua", "anilloO", "Enfriamiento", (ORING, "Evita fugas de refrigerante.", "Va en la entrada de la bomba."), ["tapaDer"], args=(1.5, 0.13), pos=(12.6, -8.4, 22.4), giro=(90, 0, 0), **G)
pieza("bombaAgua", "Bomba de agua", "atBombaAgua", "Enfriamiento", ("Cuerpo de aluminio con una rueda de aspas.", "Hace circular el refrigerante entre el motor y los radiadores. La mueve el balanceador delantero.", "Va al frente de la tapa derecha."), ["juntaBombaA"], pos=en(BALD, 18.7), sujeta="4 pernos", **G)
S = "Mando hidráulico"
FC = (-2.4, -8.6)
pieza("resorteFCl", "Resorte del filtro de los clutches", "hResorte", S, ("Resorte de acero.", "Aprieta el filtro contra su asiento.", "Va en el fondo del alojamiento."), ["tapaDer"], args=(0.9, 0.9, 3, 0.1), pos=en(FC, 15.2), **G)
pieza("filtroClu", "Filtro de aceite de los clutches", "atFiltroClutch", S, ("Cartucho pequeño de papel plegado.", "Limpia el aceite que mueve los clutches. Solo lo lleva la versión DCT.", "Va en la tapa derecha, abajo."), ["resorteFCl"], pos=en(FC, 16.2), **G)
pieza("tapaFCl", "Tapa del filtro de los clutches", "atTapaFiltroClutch", S, ("Tapa redonda de aluminio.", "Cierra el alojamiento del filtro.", "Va en la tapa derecha."), ["filtroClu"], pos=en(FC), tapa=["filtroClu", "resorteFCl"], sujeta="2 pernos", **G)
HID = (6.6, 2)
for clave, nombre, parte, z, info, a in (("juntaHidB", "Empaque base del cuerpo hidráulico", "junta", 18.62, ("Lámina de fibra.", "Sella la base del conjunto.", "Va sobre la tapa derecha."), "tapaDer"),
                                       ("cuerpoHid", "Cuerpo de solenoides", "cuerpo", 18.74, ("Bloque de aluminio lleno de conductos.", "Reparte el aceite a presión entre los dos clutches.", "Va al frente de la tapa derecha."), "juntaHidB"),
                                       ("juntaHid1", "Empaque del cuerpo de solenoides 1", "junta", 21.16, ("Lámina de fibra.", "Sella los conductos.", "Va sobre el cuerpo."), "solenoide2"),
                                       ("separadorHid", "Placa separadora", "separador", 21.28, ("Placa de acero con agujeros.", "Dirige el aceite de un conducto a otro.", "Va entre los dos empaques."), "juntaHid1"),
                                       ("juntaHid2", "Empaque del cuerpo de solenoides 2", "junta", 21.48, ("Lámina de fibra.", "Sella los conductos.", "Va sobre la placa separadora."), "separadorHid"),
                                       ("tapaHid", "Cubierta del solenoide lineal", "tapa", 21.6, ("Tapa de aluminio color bronce.", "Protege los solenoides.", "Es el bloque que se ve al frente de la tapa derecha."), "juntaHid2")):
    if clave == "juntaHid1":
        serie(2, "solenoide", "Solenoide lineal", "atHidraulico", S, ("Válvula movida por un electroimán.", "Regula la presión de cada clutch miles de veces por minuto, para que el cambio no se sienta.", "Va en el cuerpo de solenoides, uno por clutch."), ["cuerpoHid"], args=lambda i: ("solenoide",),
              pos=lambda i: (HID[0], HID[1] + (2.4, -2.4)[i], 20.4), grupos=ME, marco="atMotor")
        pieza("topeSol", "Placa de tope de los solenoides", "atHidraulico", S, ("Lámina de acero.", "Impide que los solenoides se salgan.", "Va en la punta de los solenoides."), ["solenoide1", "solenoide2"], args=("tope",), pos=(10.4, 2, 20.4), sujeta="1 perno 6×16", **G)
        pieza("mallaHid", "Filtro de la válvula de carrete", "atMallaValvula", S, ("Cedazo diminuto.", "Protege la válvula de la suciedad.", "Va en un conducto del cuerpo."), ["cuerpoHid"], pos=(6.6, 2, 21), **G)
    pieza(clave, nombre, "atHidraulico", S, info, [a], args=(parte,), pos=en(HID, z), sujeta="8 pernos de dos medidas" if parte == "tapa" else None, tapa=["juntaHid1", "separadorHid", "juntaHid2", "solenoide1", "solenoide2", "topeSol", "mallaHid"] if parte == "tapa" else (), **G)
serie(2, "guiaHid", "Guía del cuerpo hidráulico (8×10)", "aPin", S, (BUJE, "Alinea el conjunto.", "Va en las esquinas del cuerpo."), ["tapaDer"], args=lambda i: (0.9, 0.4), pos=lambda i: ((3.9, 5.6, 18.7), (9.3, -1.6, 18.7))[i], giro=lambda i: (90, 0, 0), **G)
serie(3, "sensorPres", "Sensor de presión de aceite (2 MPa)", "atSensorPresion", S, ("Sensor con rosca y conector.", "Mide la presión de cada clutch para la computadora.", "Va en la tapa derecha, sobre los solenoides."), ["tapaDer"], pos=lambda i: (-3.4 + i * 2.6, 9.4, 17.4), giro=lambda i: (-90, 0, 0), grupos=ME, marco="atMotor")
serie(3, "oringPres", "O-ring del sensor de presión (13×1.5)", "anilloO", S, (ORING, "Sella el sensor.", "Va en la rosca del sensor."), ["sensorPres1", "sensorPres2", "sensorPres3"], args=lambda i: (0.62, 0.09), pos=lambda i: (-3.4 + i * 2.6, 9.1, 17.4), **G)
pieza("soporteSens", "Soporte de la cubierta de sensores", "hPlaquita", S, ("Placa de acero.", "Sostiene la cubierta de los sensores.", "Se atornilla a la tapa derecha."), ["tapaDer"], args=(6, 2), pos=(-0.8, 8.6, 19), **G)
pieza("cubSens", "Cubierta de los sensores de presión", "atTapaSensores", S, ("Tapa de plástico negro.", "Protege los conectores del agua y las piedras.", "Va delante de los sensores."), ["soporteSens", "sensorPres1", "sensorPres2", "sensorPres3"], pos=(-0.8, 10.6, 19.6), **G)
S = "Tapa derecha"
pieza("panelDer", "Panel de la tapa derecha", "atPanelDerecho", S, ("Pieza negra de plástico.", "Cubre los conductos entre los clutches y los solenoides.", "Va en el centro de la tapa derecha."), ["tapaDer"], pos=(-0.8, 0, 0), sujeta="2 pernos", **G)
pieza("matDer", "Goma del panel derecho", "hBloque", S, (HULE, "Apaga el zumbido del panel.", "Va detrás del panel."), ["tapaDer"], args=(5, 2, 0.3), pos=(0.8, 5, 18.7), **G)
pieza("placaDCT", "Placa «Dual Clutch Transmission»", "atPlacaDCT", S, ("Placa metálica con letras.", "Identifica la caja de doble clutch.", "Va sobre el panel derecho."), ["panelDer"], pos=(-0.8, 0, 0), **G)

# ---------- Lado izquierdo ----------
S = "Arranque"
pieza("ruedaArr", "Corona de arranque (75 dientes)", "atRuedaArranque", S, ("Rueda dentada grande.", "Recibe la fuerza del motor de arranque.", "Gira libre en el lado izquierdo del cigüeñal."), ["carterInf"], **G)
pieza("agujasArr", "Rodamiento de la corona de arranque", "hAgujas", S, (AGUJAS, "Deja girar la corona.", "Va dentro de la corona."), ["ruedaArr"], args=(2.01, 2.04, 1.2), pos=(0, 0, -12.6), **G)
pieza("unidirec", "Clutch de un solo sentido", "atClutchArranque", S, ("Jaula con rodillos en forma de leva.", "Une el arranque con el motor solo mientras arranca.", "Va entre la corona y el volante."), ["ruedaArr"], args=("jaula",), **G)
pieza("campanaArr", "Campana del clutch de arranque", "atClutchArranque", S, ("Aro de acero.", "Es la pista donde se traban los rodillos.", "Se atornilla al volante."), ["unidirec"], args=("campana",), sujeta="6 pernos allen", tapa=["unidirec", "agujasArr"], **G)
S = "Generador"
pieza("volante", "Volante magnético", "atVolante", S, ("Vaso de acero con imanes por dentro.", "Al girar sobre el estator produce electricidad.", "Va en la punta izquierda del cigüeñal."), ["campanaArr"], grupos=ME, marco="atMotor", sujeta="1 perno con arandela")
pieza("pulsor", "Placa del pulsor", "atPulsor", S, ("Anillo con dientes.", "Le dice al sensor en qué posición está el cigüeñal.", "Va en el volante."), ["volante"], sujeta="2 pernos", **G)
S = "Arranque"
for clave, nombre, args, eje, a in (("reduc1", "Engrane de reducción 1 (58/18 dientes)", (58, 5.1, 18, 1.42, -12.4), LOCO1, "ruedaArr"), ("reduc2", "Engrane de reducción 2 (29/18 dientes)", (29, 2.6, 18, 1.4, -12), LOCO2, "carterInf")):
    pieza(clave, nombre, "atEngraneDoble", S, ("Dos ruedas dentadas unidas.", "Multiplica la fuerza del motor de arranque.", "Va entre el motor de arranque y la corona."), [a], args=args, pos=en(eje), **G)
serie(2, "pinReduc", "Eje de los engranes de arranque", "hVarilla", S, ("Varilla de acero.", "Es donde giran los engranes de reducción.", "Se apoya en el cárter y en la tapa."), ["reduc1", "reduc2"], args=lambda i: (4.6, 0.5), pos=lambda i: en((LOCO1, LOCO2)[i], -12.6), **G)
S = "Generador"
pieza("estator", "Estator", "atEstator", S, ("Dieciocho bobinas de cobre.", "Junto con el volante genera la corriente de la moto.", "Va fijo en la tapa izquierda, dentro del volante."), ["volante"], grupos=ME, marco="atMotor", sujeta="4 pernos allen")
pieza("grapaEst", "Grapa del cable del estator", "hPlaquita", S, ("Lámina de acero.", "Mantiene el cable lejos del volante.", "Va en la tapa izquierda."), ["estator"], args=(3, 1.4), pos=(-6, 8.4, -16.6), sujeta="1 perno", **G)
pieza("sensorCig", "Sensor del cigüeñal", "hSensorCiguenal", "Sensores", ("Bobina pequeña con conector.", "Mide la posición y las vueltas del motor.", "Va en la tapa izquierda, frente a la placa del pulsor."), ["volante"], grupos=ME, marco="atMotor", pos=(6.4, 5.6, -14.8), giro=(0, 0, 40), sujeta="2 pernos")
serie(2, "guiaTapaI", "Guía de la tapa del generador", "aPin", "Tapa izquierda", (BUJE, "Alinea la tapa.", "Va en la orilla del cárter."), ["carterInf"], args=lambda i: (1.2, 0.42), pos=lambda i: ((9, -4.4, -11.4), (-10.4, 6, -11.4))[i], giro=lambda i: (90, 0, 0), **G)
S = "Tapa izquierda"
pieza("tapaIzq", "Tapa del generador", "atTapaIzquierda", S, ("Cubierta de aluminio color bronce.", "Protege el volante y sostiene el estator.", "Va en el lado izquierdo del motor."), ["estator", "sensorCig", "reduc1", "reduc2"], sujeta="15 pernos de cuatro medidas",
      tapa=["volante", "estator", "pulsor", "ruedaArr", "campanaArr", "reduc1", "reduc2", "pinReduc1", "pinReduc2", "sensorCig", "grapaEst", "guiaTapaI1", "guiaTapaI2"], **G)
for i, (n, pos, r) in enumerate((("de 30 mm", (0, 0, -19.9), 1.5), ("de 14 mm", (4.8, 3.6, -19.4), 0.8)), 1):
    oring(f"oringVis{i}", f"O-ring de la tapa de inspección {n}", S, r * 0.85, 0.12, pos, "tapaIzq")
    pieza(f"tapaVis{i}", f"Tapa de inspección {n}", "hTaponRegistro", S, ("Tapón con rosca.", "Por ahí se gira el motor a mano o se revisa el punto.", "Va en la tapa del generador."), [f"oringVis{i}"], args=(r,), pos=(pos[0], pos[1], pos[2] - 0.05), **G)
oring("oringTapon", "O-ring del tapón de aceite", S, 1.2, 0.13, (-13.4, 9.6, -13.2), "tapaIzq", giro=(0, 0, 0))
pieza("taponAceite", "Tapón de llenado de aceite", "hTaponRegistro", S, ("Tapón de plástico.", "Por ahí se echa el aceite.", "Va en lo alto de la tapa izquierda."), ["oringTapon"], args=(1.4,), pos=(-13.4, 9.6, -13.4), **G)
oring("oringVarilla", "O-ring de la varilla de aceite (18 mm)", S, 0.95, 0.13, (7.4, 7.4, -13), "tapaIzq", giro=(0, 0, 0))
pieza("varillaAceite", "Varilla de medir aceite", "atVarillaAceite", S, ("Tapa con una varilla marcada.", "Muestra el nivel del aceite.", "Entra por la tapa izquierda."), ["oringVarilla"], pos=(7.4, 7.7, -13), **G)
pieza("soporteArnesM", "Soporte del arnés del motor", "hPlaquita", S, ("Placa de acero.", "Guía los cables del motor.", "Se atornilla a la tapa izquierda."), ["tapaIzq"], args=(5, 1.8), pos=(-4, 11.4, -13.4), **G)
S = "Arranque"
oring("oringMarcha", "O-ring del motor de arranque (24.4 mm)", S, 1.4, 0.14, (*MARCHA, -7.4), "carterInf")
pieza("motorArr", "Motor de arranque", "atMotorArranque", S, ("Motor eléctrico con piñón de 9 dientes.", "Hace girar el cigüeñal hasta que el motor enciende.", "Va detrás de los cilindros, arriba de la caja."), ["oringMarcha", "reduc2"], pos=en(MARCHA), grupos=ME, marco="atMotor", sujeta="2 pernos")
ES = {"grupos": ME, "marco": "atMotor"}
for clave, nombre, dibujo, args, z, info, a in (("aisladorArr", "Aislador del motor de arranque", "hArandelaEstriada", (2, 0.5), 5.4, (ARANDELA[:-1] + " y fibra.", "Evita que el eje toque la tapa.", "Va dentro del motor de arranque."), "motorArr"),
                                             ("portaEsc", "Portaescobillas", "atPortaEscobillas", (), 3.8, ("Disco con cuatro cajitas de latón.", "Guía las escobillas contra el rotor.", "Va en la punta derecha del motor de arranque."), "motorArr"),
                                             ("escA", "Juego de escobillas A", "atEscobillas", (0.78,), 4.3, ("Dos bloques de carbón con cable.", "Llevan la corriente al rotor que gira.", "Van en el portaescobillas."), "portaEsc"),
                                             ("escB", "Juego de escobillas B", "atEscobillas", (2.35,), 4.3, ("Dos bloques de carbón con cable.", "Llevan la corriente al rotor que gira.", "Van en el portaescobillas, cruzadas con las A."), "portaEsc"),
                                             ("araArr", "Arandela del motor de arranque", "arandela", (1, 0.45, 0.12), 5.1, (ARANDELA, "Ajusta el juego del rotor.", "Va en la punta del rotor."), "portaEsc")):
    pieza(clave, nombre, dibujo, S, info, [a], args=args, pos=en(MARCHA, z), **ES)
serie(4, "resorteEsc", "Resorte de escobilla", "hResorte", S, ("Resorte pequeño.", "Empuja la escobilla contra el rotor.", "Va detrás de cada escobilla."), ["escA", "escB"], args=lambda i: (0.25, 0.6, 4, 0.04), pos=lambda i: (round(MARCHA[0] + 1.75 * cos(i * pi / 2 + 0.78), 2), round(MARCHA[1] + 1.75 * sin(i * pi / 2 + 0.78), 2), 4.2), **ES)
serie(2, "anilloArr", "O-ring de la carcasa del arranque", "anilloO", S, (ORING, "No deja entrar agua al motor de arranque.", "Va en cada unión de su carcasa."), ["motorArr"], args=lambda i: (2.45, 0.1), pos=lambda i: en(MARCHA, (-3, 5)[i]), giro=lambda i: (90, 0, 0), **ES)
serie(2, "pernoArr", "Perno largo del motor de arranque", "hPerno", S, ("Perno delgado y largo.", "Une las tapas del motor de arranque.", "Va a cada lado de la carcasa."), ["motorArr"], args=lambda i: (9, 0.2), pos=lambda i: (round(MARCHA[0] + (2.2, -2.2)[i], 2), round(MARCHA[1] + (1.4, -1.4)[i], 2), 5.2), **ES)

S = "Cambio eléctrico"
pieza("trinquete", "Cuerpo del trinquete", "atTrinquete", S, ("Pieza de acero con un eje.", "Gira el tambor una posición por cada cambio.", "Va en la punta izquierda del tambor."), ["carterInf", "tambor"], args=("cuerpo",), pos=en(TAMBOR), **G)
pieza("collarTrin", "Buje del trinquete", "hCasquillo", S, (BUJE, "Centra el trinquete.", "Va en su eje."), ["trinquete"], args=(0.7, 0.51, 0.5), pos=en(TAMBOR, -9.6), **G)
for k, (l, s) in enumerate((("A", 1), ("B", -1)), 1):
    y = TAMBOR[1] + s * 0.7
    pieza(f"resorteUna{k}", f"Resorte de la uña {l}", "hResorte", S, ("Resorte diminuto.", "Empuja el émbolo de la uña.", "Va dentro del trinquete."), ["trinquete"], args=(0.16, 0.6, 5, 0.03), pos=(TAMBOR[0] - 0.4, y, -8.4), tipo="resorteUna", cantidad=2, **G)
    pieza(f"emboloUna{k}", f"Émbolo de la uña {l}", "atTrinquete", S, ("Pin de acero.", "Mantiene afuera la uña.", "Va entre el resorte y la uña."), [f"resorteUna{k}"], args=("eje",), pos=(TAMBOR[0], y, -8.3), giro=(0, 0, 90), tipo="emboloUna", cantidad=2, **G)
    pieza(f"una{l}", f"Uña {l} del trinquete", "atTrinquete", S, ("Diente de acero.", "Una uña sube la velocidad y la otra la baja.", "Va en el cuerpo del trinquete."), [f"emboloUna{k}"], args=("una",), pos=(TAMBOR[0], y, -8.6), giro=(0, 0, 0 if s > 0 else 180), **G)
pieza("collarPlaca", "Separador de la placa guía", "hCasquillo", S, (BUJE, "Separa la placa del cárter.", "Va en los pernos de la placa."), ["carterInf"], args=(0.45, 0.28, 0.4), pos=(-18.1, -8.5, -8.75), **G)
pieza("placaCambio", "Placa guía del cambio", "atTrinquete", S, ("Placa de acero.", "Guía las uñas para que solo avancen una velocidad.", "Va sobre el trinquete."), ["unaA", "unaB", "collarPlaca"], args=("placa",), pos=en(TAMBOR), **G)
pieza("juntaReduc", "Empaque del reductor", "atJuntaReductor", S, ("Lámina de fibra.", "Sella los engranes del cambio.", "Va entre el cárter y la tapa del reductor."), ["carterInf"], **G)
for clave, nombre, args, eje, a in (("engCambio3", "Engrane de cambio (42 dientes)", (42, 0, -10.6), TAMBOR, "trinquete"), ("engCambio2", "Engrane de cambio (32 y 13 dientes)", (32, 13, -11.4), CAMBIO2, "engCambio3"), ("engCambio1", "Engrane de cambio (45 y 7 dientes)", (45, 7, -10.4), CAMBIO1, "engCambio2")):
    pieza(clave, nombre, "atEngraneServo", S, ("Rueda dentada fina.", "Reduce las vueltas del motor de cambios y aumenta su fuerza.", "Va en el reductor, al lado izquierdo."), [a], args=args, pos=en(eje), **G)
for i, (eje, z, r, m, n) in enumerate(((CAMBIO1, -9.6, 0.95, "699ZZ", 1), (CAMBIO2, -9.6, 0.95, "607ZZ", 2), (CAMBIO2, -12.6, 0.95, "607ZZ", 2), (CAMBIO1, -12.4, 0.75, "696ZZ", 2), (TAMBOR, -12.2, 0.75, "696ZZ", 2)), 1):
    pieza(f"rodCambio{i}", f"Rodamiento pequeño {i} ({m})", "rodamiento", S, (BOLAS, "Sostiene los ejes del reductor.", "Va en la punta de un engrane."), ["engCambio1", "engCambio2"], args=(r, 0.21, 0.4), pos=en(eje, z), tipo=f"rodCambio{m}", cantidad=n, **G)
serie(2, "guiaReduc", "Guía del reductor (8×10)", "aPin", S, (BUJE, "Alinea la tapa.", "Va en la orilla."), ["carterInf"], args=lambda i: (0.9, 0.36), pos=lambda i: ((-22.6, -9.6, -9.1), (-9.4, -10, -9.1))[i], giro=lambda i: (90, 0, 0), **G)
pieza("tapaReduc", "Tapa del reductor de cambios", "atTapaReductor", S, ("Cubierta de aluminio negra.", "Encierra los engranes del cambio.", "Va abajo, del lado izquierdo."), ["juntaReduc", "engCambio1", "engCambio2", "engCambio3", "placaCambio"], sujeta="6 pernos especiales de dos medidas",
      tapa=["juntaReduc", "engCambio1", "engCambio2", "engCambio3", *[f"rodCambio{i}" for i in range(1, 6)], "guiaReduc1", "guiaReduc2", "trinquete", "collarTrin", "unaA", "unaB", "placaCambio", "resorteUna1", "resorteUna2", "emboloUna1", "emboloUna2", "collarPlaca"], **G)
oring("oringServo", "O-ring del motor de cambios", S, 1.95, 0.13, en(SERVO, -13.1), "tapaReduc")
pieza("servo", "Motor de cambios", "atServo", S, ("Motor eléctrico pequeño.", "Gira el tambor para meter cada velocidad. Reemplaza al pedal de cambios.", "Va abajo, del lado izquierdo."), ["oringServo", "engCambio1"], pos=en(SERVO), grupos=ME, marco="atMotor")
pieza("tapaServo", "Cubierta del motor de cambios", "atTapaServo", S, ("Vaso de aluminio negro.", "Protege el motor de las piedras y el agua.", "Cubre el motor de cambios."), ["servo"], pos=en(SERVO), tapa=["servo", "oringServo"], sujeta="2 pernos 6×25", **G)

S = "Sensores"
for clave, nombre, dibujo, args, uso, donde, pos, giro, a in (
        ("swAceite", "Interruptor de presión de aceite", "atSensor", ("aceite",), "Enciende la luz roja si falta presión.", "Se enrosca en el lado izquierdo del cárter.", (12.6, -11, -10.8), (0, 0, 0), "carterInf"),
        ("swNeutro1", "Interruptor de neutro 1", "atSensor", ("neutro",), "Avisa cuando la caja está en neutro.", "Va en el cárter, junto al tambor.", (-10.4, -6, -9.4), (0, 0, 0), "carterInf"),
        ("swNeutro2", "Interruptor de neutro 2", "atSensor", ("neutro",), "Confirma la señal del primero.", "Va junto al otro interruptor.", (-10.4, -4, -9.4), (0, 0, 0), "carterInf"),
        ("sensorVel", "Sensor de velocidad", "atSensor", ("giro",), "Cuenta los dientes de un engrane para saber la velocidad.", "Va arriba de la caja.", (-20, 7.6, 2), (-90, 0, 0), "carterInf"),
        ("sensorAng", "Sensor de posición del tambor", "atSensor", ("giro",), "Le dice a la computadora qué velocidad está puesta.", "Va en la punta derecha del tambor.", (-26.6, -9.4, 9.6), (0, -90, 0), "carterInf")):
    pieza(clave, nombre, dibujo, S, ("Sensor con conector.", uso, donde), [a], args=args, pos=pos, giro=giro, grupos=ME, marco="atMotor", **({"tipo": "swNeutro", "cantidad": 2} if clave.startswith("swN") else {}))
pieza("tapaAng", "Cubierta del sensor del tambor", "hPlaquita", S, ("Placa delgada.", "Protege el sensor.", "Va detrás del sensor."), ["sensorAng"], args=(4.4, 2.6), pos=(-28.4, -9.4, 9.6), giro=(0, -90, 0), **G)

# ---------- Inyeccion ----------
S = "Inyección"
pieza("aislador", "Aislador de los cuerpos de aceleración", "atAislador", S, ("Dos tubos de hule unidos.", "Sostienen los cuerpos de aceleración y no dejan pasar el calor.", "Van en las entradas de la culata."), ["culata"], **C)
serie(2, "oringAisl", "O-ring del aislador", "anilloO", S, (ORING, "Sella la entrada de aire.", "Va en la boca de la culata."), ["aislador"], args=lambda i: (2.2, 0.13), pos=lambda i: (-9.3, 25.2, CZ[i]), giro=lambda i: (0, 0, 90), **C)
serie(2, "bandaAisl", "Abrazadera del aislador", "atBandaAislador", S, ("Aro de acero con tornillo.", "Aprieta el hule contra el cuerpo de aceleración.", "Va en la boca del aislador."), ["aislador"], pos=lambda i: (-10.2, 26.2, CZ[i]), giro=lambda i: (0, 90, -42), **C)
pieza("cuerpos", "Cuerpos de aceleración de 46 mm", "atCuerpos", S, ("Dos gargantas de aluminio con mariposas y un motor eléctrico.", "Regulan el aire que entra. No llevan cable: el puño manda una señal eléctrica.", "Van detrás de la culata, debajo de la caja de aire."), ["aislador"], grupos=("motor", "electrico"), marco="atCil", sujeta="4 abrazaderas")
AI = (0, 0, 24)
for i, z in enumerate(CZ, 1):
    bx, by = -12.6, 24.8
    pieza(f"selloIny{i}", f"Sello del inyector {i}", "anilloO", S, (ORING, "Sella la punta del inyector.", "Va en la punta del inyector."), ["cuerpos"], args=(0.5, 0.12), pos=(bx, by - 0.4, z), giro=AI, tipo="selloIny", cantidad=2, **C)
    pieza(f"inyector{i}", f"Inyector de gasolina {i}", "atInyector", S, ("Válvula eléctrica diminuta.", "Lanza la gasolina en una neblina muy fina.", "Va en el cuerpo de aceleración, uno por cilindro."), [f"selloIny{i}"], pos=(bx, by, z), giro=(0, 0, 40), grupos=ME, marco="atCil", tipo="inyector", cantidad=2)
    pieza(f"tuboGas{'AB'[i - 1]}", f"Tubo de gasolina {'AB'[i - 1]}", "atTuboGasolina", S, ("Tubo rígido.", "Lleva la gasolina a presión al inyector.", "Va detrás de los inyectores."), [f"inyector{i}"], args=("ab"[i - 1],), pos=(-15.2, 28, z + (2, -2)[i - 1]), giro=(0, 0, 40), **C)
serie(2, "oringGas", "O-ring del tubo de gasolina", "anilloO", S, (ORING, "Sella el tubo con el inyector.", "Va en la boca del tubo."), ["tuboGasA", "tuboGasB"], args=lambda i: (0.48, 0.1), pos=lambda i: (-14.9, 27.6, CZ[i]), giro=lambda i: (0, 0, 40), **C)
pieza("uneT", "Unión en T de la gasolina", "atTuboGasolina", S, ("Tubo de plástico con tres bocas.", "Reparte la gasolina a los dos inyectores.", "Va entre los tubos A y B."), ["tuboGasA", "tuboGasB"], args=("t",), pos=(-15.3, 28.1, 0), giro=(0, 0, 40), **C)
pieza("soporteCon", "Soporte del conector", "atSoporteTubo", S, ("Placa de acero.", "Sujeta los conectores de la inyección.", "Va en los cuerpos de aceleración."), ["cuerpos"], pos=(-9.4, 31.8, 7.4), giro=(0, 0, 40), **C)
pieza("soportePB", "Soporte del sensor de presión", "atSoporteTubo", S, ("Placa de acero.", "Sostiene el sensor de presión.", "Va en los cuerpos de aceleración."), ["cuerpos"], pos=(-9.4, 31.8, -7.4), giro=(0, 0, 40), **C)
pieza("sensorPB", "Sensor de presión de admisión", "atSensor", S, ("Sensor con conector.", "Mide el vacío de la admisión para calcular la gasolina.", "Va sobre los cuerpos de aceleración."), ["soportePB"], args=("map",), pos=(-9.6, 33.8, -7.4), giro=(0, 0, 40), grupos=ME, marco="atCil")
serie(2, "tuboPB", "Tubo del sensor de presión", "hManguera", S, ("Manguera delgada de hule.", "Lleva el vacío de cada garganta al sensor.", "Va del cuerpo de aceleración al sensor."), ["sensorPB"], args=lambda i: ("negroMate", ([(0, 0, 0), (-0.8, 0.8, 1), (-1.4, 1.4, 2)], [(0, 0, 0), (-0.4, 1.4, 5), (-1, 1.2, 11)])[i], 0.26), pos=lambda i: (-8.8, 31.4, -7.2), **C)
pieza("uneVacio", "Unión de vacío", "hUnionInyector", S, ("Pieza de plástico con varias bocas.", "Reparte el vacío entre las mangueras.", "Va entre los dos cuerpos."), ["cuerpos"], pos=(-8.6, 32.6, 0), args=(), **C)
serie(4, "mangVacio", "Manguera de vacío", "hManguera", S, ("Manguera delgada de hule.", "Une los puertos de vacío.", "Va sobre los cuerpos de aceleración."), ["uneVacio"], args=lambda i: ("negroMate", [(0, 0, 0), (-0.6, 0.8, (1.4, -1.4, 2.6, -2.6)[i]), ((-1.6, -1.6, 0.4, 0.4)[i], -0.6, (3, -3, 5, -5)[i])], 0.24), pos=lambda i: (-8.6, 32.8, 0), **C)
