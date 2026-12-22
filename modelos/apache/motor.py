"""Motor: 197.75 cc, 4 tiempos, un cilindro, SOHC de 4 valvulas, aire y aceite, con carburador."""
from math import hypot

from ._moto import en_cilindro, pieza, serie

MOT, CIL = "aMotor", "aCil"
CIG, PRIM, SEC, BAL = (0, 0), (-10.6, 1.8), (-15.56, -2.6), (6.6, -3.4)
LOCO, MARCHA, TAMBOR, BARRA_P, BARRA_S = (-5, 5.6), (-8, 9.3), (-8.2, -6.4), (-4.9, -4.4), (-13.6, -7.9)
CAMBIO, BOMBA, FILTRO = (-5.4, -9.2), (0.6, -6.2), (6.4, -6.8)
G = {"grupos": "motor", "marco": MOT}
C = {"grupos": "motor", "marco": CIL}
BOLAS = "Rodamiento de bolas: dos aros de acero con bolas pulidas entre ellos."
ORING = "Aro de hule de sección redonda."
ARANDELA = "Anillo plano de acero."


def en(base, z=0):
    return (base[0], base[1], z)


def rodamiento(clave, nombre, seccion, eje, r, ri, ancho, z, apoyo, medida=""):
    pieza(clave, nombre, "rodamiento", seccion,
          (BOLAS + (f" Es el {medida}." if medida else ""), "Sostiene el eje y lo deja girar casi sin fricción.",
           "Entra a presión en su alojamiento de la carcasa."), [apoyo], args=(r, ri, ancho), pos=en(eje, z), **G)


# ---------- Carcasa izquierda ----------
S = "Carcasas"
pieza("carterIzq", "Carcasa central izquierda", "aCarcasa", S,
      ("Mitad izquierda de la caja de aluminio que contiene el motor.",
       "Sostiene el cigüeñal, el balanceador y los ejes de la caja, y guarda 1.2 litros de aceite.",
       "Es la base del motor. Se une a la mitad derecha y se atornilla al chasis."),
      args=(-1,), sujeta="5 tornillos M6×55, 4 de M6×75 y 1 de M6×95", **G)
rodamiento("rodCigIzq", "Rodamiento izquierdo del cigüeñal (6207)", "Cigüeñal", CIG, 3.6, 1.76, 1.7, -4.8, "carterIzq", "6207")
rodamiento("rodBalIzq", "Rodamiento izquierdo del balanceador (6302)", "Balanceador", BAL, 2.1, 0.8, 1.2, -5.1, "carterIzq", "6302")
rodamiento("rodPrimIzq", "Rodamiento izquierdo del eje primario (6201)", "Transmisión", PRIM, 1.6, 0.76, 1, -5, "carterIzq", "6201")
rodamiento("rodSecIzq", "Rodamiento izquierdo del eje secundario (6204)", "Transmisión", SEC, 2.35, 1.16, 1.4, -5.1, "carterIzq", "6204")

# ---------- Cigueñal y balanceador ----------
pieza("ciguenal", "Cigüeñal completo con biela", "aCiguenal", "Cigüeñal",
      ("Eje de acero con dos contrapesos y la biela.", "Convierte el sube y baja del pistón en giro. La carrera es de 57.8 mm.",
       "Va en el centro de la carcasa, sobre dos rodamientos 6207."), ["rodCigIzq"], **G)
pieza("balanceador", "Balanceador", "aBalanceador", "Balanceador",
      ("Eje con una masa descentrada.", "Gira al revés que el cigüeñal y cancela su vibración.", "Va delante del cigüeñal, un poco abajo."),
      ["rodBalIzq", "ciguenal"], pos=en(BAL), **G)

# ---------- Caja de cambios de 5 velocidades ----------
S = "Transmisión"
pieza("ejePrimario", "Eje primario (eje del clutch)", "aEjePrimario", S,
      ("Eje de entrada de la caja. El engrane de 1.ª es parte del eje.", "Recibe la fuerza del clutch y la pasa a los engranes del eje secundario.",
       "Va detrás del cigüeñal. En su punta derecha lleva el clutch."), ["rodPrimIzq"], pos=en(PRIM), **G)
pieza("ejeSecundario", "Eje secundario", "aEjeSecundario", S,
      ("Eje de salida, con estrías a lo largo.", "Lleva el giro de la velocidad elegida al piñón de la cadena.",
       "Va detrás y debajo del eje primario. Su punta izquierda sale de la carcasa."), ["rodSecIzq"], pos=en(SEC), **G)
DISTANCIA = hypot(PRIM[0] - SEC[0], PRIM[1] - SEC[1])
# Dientes del catalogo. None: el catalogo no los da, y el tamaño dibujado es una estimacion.
DIENTES = {1: (None, 35), 2: (14, None), 3: (None, 24), 4: (20, 21), 5: (25, 22)}
DIBUJADOS = {1: (12, 35), 2: (14, 26), 3: (18, 24), 4: (20, 21), 5: (25, 22)}


def engrane(eje, v, apoyo, desliza=False):
    k = 0 if eje == "primario" else 1
    n, real = DIBUJADOS[v][k], DIENTES[v][k]
    r = round(DISTANCIA * n / sum(DIBUJADOS[v]), 3)
    como = "Se desliza sobre las estrías, empujado por una horquilla." if desliza else "Trabaja siempre engranado con su pareja del otro eje."
    pieza(f"{'MC'[k]}{v}", f"Engrane de {v}.ª, eje {eje}" + (f" ({real} dientes)" if real else ""), "aEngraneCaja", S,
          (f"Rueda dentada de {real} dientes." if real else "Rueda dentada. El catálogo no indica sus dientes.",
           f"Da la {v}.ª velocidad junto con el engrane de {v}.ª del otro eje.", f"Va en el eje {eje}. {como}"),
          [apoyo], args=(n, r, v, 1.02 if k == 0 else 1.2, desliza), pos=en(PRIM if k == 0 else SEC), **G)


def arandela(clave, nombre, eje, z, r, ri, apoyo, dibujo="arandela", uso="Mantiene la distancia entre los engranes para que giren sin rozarse."):
    pieza(clave, nombre, dibujo, S, (ARANDELA, uso, f"Va en el eje {'primario' if eje is PRIM else 'secundario'}."),
          [apoyo], args=(r, ri, 0.12) if dibujo == "arandela" else (r, ri), pos=en(eje, z), **G)


engrane("primario", 2, "ejePrimario")
engrane("primario", 5, "ejePrimario")
arandela("arandelaM1", "Arandela del engrane de 5.ª", PRIM, -0.88, 1.35, 1.0, "M5", "hArandelaEstriada")
engrane("primario", 3, "ejePrimario", True)
engrane("primario", 4, "ejePrimario")
arandela("arandelaM2", "Arandela del eje primario", PRIM, 2.12, 1.4, 1.0, "M4")
arandela("arandelaC2", "Arandela de empuje", SEC, -3.85, 1.7, 1.18, "ejeSecundario")
pieza("bujeC2", "Buje del engrane de 2.ª", "hCasquillo", S, ("Casquillo de acero pulido.", "Deja que el engrane de 2.ª gire libre.", "Va en el eje secundario, dentro del engrane."),
      ["ejeSecundario"], args=(1.3, 1.17, 1.1), pos=en(SEC, -3.55), **G)
engrane("secundario", 2, "bujeC2")
engrane("secundario", 5, "ejeSecundario", True)
engrane("secundario", 3, "ejeSecundario")
arandela("arandelaC3", "Arandela especial 15×30×1", SEC, 0.62, 1.65, 1.18, "C3")
engrane("secundario", 4, "ejeSecundario", True)
engrane("secundario", 1, "ejeSecundario")
arandela("arandelaC1", "Arandela del engrane de 1.ª", SEC, 3.6, 1.6, 0.82, "C1")
INTERIOR = [f"{e}{v}" for e in "MC" for v in (2, 3, 4, 5)] + ["C1", "arandelaM1", "arandelaM2", "arandelaC1", "arandelaC2", "arandelaC3", "bujeC2"]

S = "Selector de cambios"
pieza("tambor", "Selector de cambios (tambor)", "aTambor", S,
      ("Cilindro de acero con tres ranuras curvas.", "Al girar mueve las horquillas para meter cada velocidad.",
       "Va dentro de la carcasa, debajo del eje primario."), ["carterIzq"], pos=en(TAMBOR), **G)
for clave, nombre, barra, eje, z, que in (
        ("horquillaP", "Horquilla de cambios del eje primario", BARRA_P, PRIM, 0.28, "el engrane de 3.ª del eje primario"),
        ("horquillaS1", "Horquilla de cambios del eje secundario (5.ª)", BARRA_S, SEC, -1.22, "el engrane de 5.ª del eje secundario"),
        ("horquillaS2", "Horquilla de cambios del eje secundario (4.ª)", BARRA_S, SEC, 1.78, "el engrane de 4.ª del eje secundario")):
    pieza(clave, nombre, "hHorquilla", S,
          ("Pieza de acero en forma de media luna.", f"Desliza {que} para acoplar la velocidad.",
           "Corre sobre su eje, con un perno metido en la ranura del tambor."),
          ["tambor", "M3" if barra is BARRA_P else "C5" if z < 0 else "C4"],
          args=((round(eje[0] - barra[0], 2), round(eje[1] - barra[1], 2)), z, 1.94), pos=en(barra), **G)
for i, (barra, apoyos) in enumerate(((BARRA_P, ["horquillaP"]), (BARRA_S, ["horquillaS1", "horquillaS2"])), 1):
    pieza(f"barraHorq{i}", f"Eje de horquilla de cambios {i}", "hVarilla", S,
          ("Varilla de acero pulido.", "Es el riel por donde se deslizan las horquillas.", "Se apoya en las dos carcasas."),
          apoyos, args=(8.2, 0.58), pos=en(barra), tipo="barraHorq", cantidad=2, **G)

# ---------- Carcasa derecha ----------
S = "Carcasas"
pieza("carterDer", "Carcasa central derecha", "aCarcasa", S,
      ("Mitad derecha de la caja del motor.", "Cierra el motor y sostiene el otro extremo de todos los ejes.",
       "Se une a la izquierda cuando lo de adentro ya está en su lugar."),
      ["carterIzq", "ciguenal", "balanceador", "ejePrimario", "ejeSecundario"], args=(1,),
      tapa=["ciguenal", "balanceador", "ejePrimario", "ejeSecundario", *INTERIOR, "tambor", "horquillaP", "horquillaS1", "horquillaS2",
            "barraHorq1", "barraHorq2", "rodCigIzq", "rodBalIzq", "rodPrimIzq"], sujeta="los mismos 10 tornillos", **G)
rodamiento("rodCigDer", "Rodamiento derecho del cigüeñal (6207)", "Cigüeñal", CIG, 3.6, 1.76, 1.7, 3.1, "carterDer", "6207")
rodamiento("rodBalDer", "Rodamiento derecho del balanceador", "Balanceador", BAL, 2.1, 0.8, 1.2, 3.9, "carterDer", "de 15×42×13 mm")
rodamiento("rodPrimDer", "Rodamiento derecho del eje primario", "Transmisión", PRIM, 2.1, 1.12, 1.2, 3.9, "carterDer")
rodamiento("rodSecDer", "Rodamiento derecho del eje secundario (NB15×23×12)", "Transmisión", SEC, 1.6, 0.82, 1.2, 3.9, "carterDer", "NB15×23×12")
rodamiento("rodTambor", "Rodamiento del selector de cambios", "Selector de cambios", TAMBOR, 1.9, 1.12, 0.9, 4.1, "carterDer")
pieza("platinaRod", "Platina de seguro del rodamiento", "hPlacaRodamiento", S,
      ("Placa pequeña de acero.", "Impide que el rodamiento se salga.", "Se atornilla a la carcasa derecha."), ["rodTambor"],
      pos=(-10.6, -4.3, 5.3), giro=(0, 0, 40), sujeta="2 tornillos M6×16", **G)
pieza("empaqueColador", "O-ring de la malla (60.5×2.4)", "anilloO", "Lubricación", (ORING, "Sella la tapa de la malla.", "Va debajo del motor, en su ranura."),
      ["carterIzq"], args=(3, 0.12), pos=(-2, -10.95, -1.4), **G)
pieza("colador", "Malla del filtro de aceite", "aColador", "Lubricación",
      ("Cedazo de alambre fino.", "Detiene las partículas grandes antes de la bomba.", "Va en el fondo de la carcasa izquierda."),
      ["carterIzq"], pos=(-2, -10.8, -1.4), **G)
pieza("tapaColador", "Tapa inferior del filtro de aceite", "aTapaColador", "Lubricación",
      ("Tapa redonda de acero.", "Cierra el hueco de la malla y permite limpiarla.", "Se atornilla debajo del motor."),
      ["colador", "empaqueColador"], pos=(-2, -11.3, -1.4), tapa=["colador", "empaqueColador"], sujeta="3 tornillos M6×20", **G)
pieza("arandelaDren", "Arandela del tapón de drenaje", "anilloO", "Lubricación", ("Arandela blanda.", "Se aplasta al apretar y evita fugas.", "Va entre el tapón y la carcasa."),
      ["carterIzq"], args=(0.8, 0.13), pos=(-11, -11, 0), **G)
pieza("tornilloDren", "Tornillo de drenaje", "hTapon", "Lubricación", ("Tornillo grueso de cabeza hexagonal.", "Se quita para sacar el aceite usado, cada 6000 km.", "Va debajo del motor."),
      ["arandelaDren"], pos=(-11, -11.1, 0), **G)
serie(2, "guiaCarter", "Guía de cárter", "aPin", S, ("Tubo corto de acero.", "Alinea las dos carcasas.", "Va en la unión de las carcasas."), ["carterIzq"],
      pos=lambda i: ((9.7, -5, -0.7), (-19.4, -7, -0.7))[i], giro=lambda i: (90, 0, 0), tapa=(), **G)

# ---------- Piston, cilindro y culata ----------
S = "Pistón y cilindro"
Y = 13.59
pieza("empaqueBase", "Empaquetadura del cilindro", "aJunta", S, ("Lámina delgada de fibra.", "Sella el aceite entre la carcasa y el cilindro.", "Va debajo del cilindro."),
      ["carterDer"], args=("base", 7), **C)
pieza("piston", "Pistón de 66 mm", "aPiston", S,
      ("Cilindro de aluminio con cuatro rebajes para las válvulas.", "Recibe la fuerza de la explosión y la pasa a la biela.",
       "Va unido a la punta de la biela y se mueve dentro del cilindro."), ["ciguenal", "carterDer"], pos=(0, Y, 0), **C)
pieza("anillos", "Juego de anillos", "aAnillos", S, ("Dos anillos de compresión y uno de aceite.", "Sellan los gases y limpian el aceite de la pared.", "Van en las ranuras del pistón."),
      ["piston"], pos=(0, Y, 0), **C)
pieza("pinPiston", "Pin de pistón", "aPasador", S, ("Tubo corto de acero muy duro.", "Une el pistón con la biela.", "Atraviesa el pistón y el ojo de la biela."),
      ["piston"], pos=(0, Y, 0), **C)
serie(2, "seguroPin", "Seguro del pin de pistón", "seguro", S, ("Aro de alambre abierto.", "Evita que el pin se salga y raye el cilindro.", "Entra en una ranura del pistón, uno a cada lado."),
      ["pinPiston"], args=lambda i: (0.74, 0.07), pos=lambda i: (0, Y, (-2.68, 2.68)[i]), **C)
serie(4, "pinGuia", "Pin guía", "aPin", S, ("Tubo corto de acero.", "Alinea el cilindro con la carcasa y con la culata.", "Van dos abajo y dos arriba del cilindro."),
      ["carterDer"], pos=lambda i: ((4.3, 6.4, -4.2), (4.3, 6.4, 4), (4.3, 15.8, -4.2), (4.3, 15.8, 4))[i], args=lambda i: (1.3, 0.7), **C)
pieza("cilindro", "Cilindro", "aCilindro", S,
      ("Bloque de aluminio negro con aletas y camisa de 66 mm.", "Es el tubo donde sube y baja el pistón. Las aletas entregan el calor al aire.",
       "Va sobre la carcasa, inclinado hacia adelante."), ["empaqueBase", "piston", "anillos"],
      tapa=["piston", "anillos", "pinPiston", "seguroPin1", "seguroPin2", "empaqueBase", "pinGuia1", "pinGuia2"], sujeta="2 tornillos M6×16", **C)
serie(4, "antiCilindro", "Antivibrante del cilindro", "hTope2", S, ("Taco de hule.", "Apaga el zumbido de las aletas.", "Va metido entre dos aletas."),
      ["cilindro"], args=lambda i: (0.9, 0.5, 1.6), pos=lambda i: ((6.2, 11.6, 3), (6.2, 11.6, -4), (-6.2, 9.9, 3), (6.2, 13.3, -0.5))[i], giro=lambda i: (0, 0, 90), **C)
pieza("empaqueCulata", "Empaque de culata", "aJunta", S, ("Lámina de acero de varias capas.", "Sella la presión de la explosión.", "Va entre el cilindro y la culata."),
      ["cilindro"], args=("culata", 16.35), **C)
S = "Culata"
pieza("culata", "Culata de 4 válvulas", "aCulata", S,
      ("Tapa del cilindro, con dos válvulas de admisión y dos de escape.",
       "Forma la cámara donde se quema la gasolina. El aceite pasa alrededor de la cámara y saca el calor hacia el radiador.",
       "Se monta sobre el cilindro. La admisión queda atrás y el escape adelante."),
      ["empaqueCulata", "pinGuia3", "pinGuia4"], tapa=["empaqueCulata", "pinGuia3", "pinGuia4"], sujeta="4 tornillos de culata con arandela y 4 tuercas M6", **C)
for clave, nombre, marco, r, que in (("Adm", "admisión", "aAdm", 1.3, "Abre para dejar entrar el aire y la gasolina."),
                                    ("Esc", "escape", "aEsc", 1.1, "Abre para dejar salir los gases quemados.")):
    for n, z in ((1, 1.45), (2, -1.45)):
        k, V = f"{clave}{n}", {"grupos": "motor", "marco": marco, "pos": (0, 0, z)}
        pieza(f"valvula{k}", f"Válvula de {nombre} {n}", "aValvula", S, ("Disco de acero resistente al calor, con vástago largo.", que,
              "Entra por debajo de la culata y asoma arriba, donde lleva el resorte."), ["culata"], args=(r,), tipo=f"valvula{clave}", cantidad=2, **V)
        for parte, titulo, dibujo, que2, uso, donde, antes in (
                ("asiento", "Arandela de válvula", "aAsientoResorte", "Arandela de acero.", "Protege la culata del roce del resorte.", "Va debajo del resorte.", "valvula"),
                ("sello", "Retén de válvula", "aSelloValvula", "Capuchón de hule con un resorte fino.", "Impide que el aceite baje por el vástago y se queme.", "Se encaja en la guía.", "asiento"),
                ("resorte", "Resorte de válvula", "aResorteValvula", "Resorte de acero de alta resistencia.", "Cierra la válvula apenas la leva la suelta.", "Rodea el vástago.", "sello"),
                ("platillo", "Retenedor del resorte", "aPlatillo", "Disco con un agujero cónico.", "Sujeta el resorte comprimido contra la válvula.", "Va encima del resorte.", "resorte"),
                ("cunas", "Par de seguros de válvula", "aCunas", "Dos medias lunas cónicas, muy pequeñas. La moto lleva 8 en total.", "Traban el retenedor al vástago.", "Entran en la ranura del vástago.", "platillo")):
            pieza(f"{parte}{k}", f"{titulo} ({nombre} {n})", dibujo, S, (que2, uso, donde), [f"{antes}{k}"], tipo=f"{parte}Valvula", cantidad=4, **V)
VALVULAS = [f"{p}{c}{n}" for p in ("valvula", "asiento", "sello", "resorte", "platillo", "cunas") for c in ("Adm", "Esc") for n in (1, 2)]

S = "Eje de levas"
pieza("engraneCig", "Piñón de distribución del cigüeñal", "aEngrane", S, ("Rueda dentada pequeña.", "Mueve la cadenilla. Gira el doble de rápido que el eje de levas.", "Va en la punta izquierda del cigüeñal."),
      ["carterDer"], args=(17, 1.45, -5.85, -5.3, 1.3), **G)
for s, clave, nombre, uso, donde in ((1, "guiaCadenilla", "Guía de cadenilla", "Evita que la cadenilla vibre.", "Va fija en el túnel, del lado del escape."),
                                     (-1, "guiaTensor", "Guía del tensor de cadena", "El tensor la empuja para mantener la cadenilla estirada.", "Va en el túnel, del lado de la admisión.")):
    pieza(clave, nombre, "aGuiaCadena", S, ("Riel de plástico duro con respaldo de acero.", uso, donde), ["culata"], args=(s,), sujeta="1 tornillo", **C)
pieza("arbolLevas", "Eje de levas completo", "aArbolLevas", S,
      ("Eje con dos lóbulos y dos rodamientos.", "Abre las válvulas en el momento exacto. Gira a la mitad de vueltas que el cigüeñal.",
       "Va acostado en la culata, entre las válvulas."), ["culata"], pos=(0, 23.4, 0), **C)
pieza("platinaLevas", "Platina de seguro del eje de levas", "aPlacaLevas", S, ("Placa de acero.", "Impide que el eje de levas se corra.", "Se atornilla a la culata, junto al rodamiento."),
      ["arbolLevas"], pos=(0, 23.4, 0), sujeta="1 tornillo M5×15", **C)
pieza("engraneLevas", "Piñón de distribución del eje de levas", "aEngraneLevas", S, ("Rueda dentada con marcas de sincronización.", "Recibe el giro de la cadenilla y mueve el eje de levas.",
      "Se atornilla en la punta izquierda del eje."), ["platinaLevas"], pos=(0, 23.4, 0), **C)
pieza("cadenilla", "Cadenilla de distribución", "aCadenilla", S, ("Cadena fina de acero, bañada en aceite.", "Sincroniza las válvulas con el pistón.", "Pasa por el túnel del lado izquierdo del cilindro."),
      ["engraneLevas", "engraneCig"], **C)
pieza("arandelaLevas", "Arandela del eje de levas", "arandela", S, (ARANDELA, "Reparte la presión del tornillo.", "Va sobre el piñón del eje de levas."), ["engraneLevas"], args=(1.1, 0.42, 0.18), pos=(0, 23.4, -6.05), **C)
pieza("tornilloLevas", "Tornillo del eje de levas (M8)", "hPerno", S, ("Tornillo de acero.", "Aprieta el piñón contra el eje.", "Va en la punta izquierda del eje de levas."),
      ["arandelaLevas"], args=(1.4, 0.4), pos=(0, 23.4, -5.4), giro=(0, 180, 0), **C)
pieza("empaqueTensor", "Empaque del tensor", "aJuntaTensor", S, ("Lámina de fibra.", "Sella el aceite en la base del tensor.", "Va entre el tensor y el cilindro."), ["cilindro"], **C)
pieza("tensor", "Tensor de cadenilla", "aTensor", S, ("Émbolo con resorte y trinquete.", "Compensa el desgaste de la cadenilla sin necesidad de ajustes.",
      "Se atornilla detrás del cilindro y empuja la guía."), ["empaqueTensor", "guiaTensor"], tapa=["empaqueTensor"], sujeta="2 tornillos M6×16", **C)
BALANCINES = []
for s, clave, nombre in ((-1, "Adm", "admisión"), (1, "Esc", "escape")):
    pieza(f"balancin{clave}", f"Balancín de {nombre}", "aBalancin", S, ("Palanca de acero en horquilla, con un rodillo.",
          f"La leva levanta el rodillo y sus dos puntas abren las dos válvulas de {nombre} a la vez.", "Gira sobre su eje, dentro de la culata."),
          ["arbolLevas", f"cunas{clave}1", f"cunas{clave}2"], args=(s,), **C)
    for n, z in ((1, 1.75), (2, -1.75)):
        pieza(f"agujas{clave}{n}", f"Canastilla del balancín de {nombre} {n}", "hAgujas", S, ("Rodamiento de rodillos muy finos.", "Deja que el balancín se mueva sin fricción.",
              "Va dentro del balancín, uno en cada punta."), [f"balancin{clave}"], args=(0.56, 0.72, 0.8), pos=(s * 2.35, 25.6, z), tipo="agujasBal", cantidad=4, **C)
        pieza(f"ajuste{clave}{n}", f"Tornillo de ajuste del balancín ({nombre} {n})", "aTornilloBalancin", S, ("Tornillo fino con tuerca.", "Regula la holgura entre el balancín y la válvula.",
              "Va en la punta del balancín."), [f"balancin{clave}"], args=(s, (1.45, -1.45)[n - 1]), cantidad=4, sujeta="1 tuerca", tipo=f"ajuste{clave}", **C)
        BALANCINES += [f"agujas{clave}{n}", f"ajuste{clave}{n}"]
    pieza(f"ejeBalancin{clave}", f"Eje del balancín de {nombre}", "aEjeBalancin", S, ("Varilla de acero pulido.", "Es el punto fijo donde gira el balancín.", "Atraviesa la culata y el balancín."),
          [f"agujas{clave}1", f"agujas{clave}2"], args=(s,), cantidad=2, tipo=f"ejeBalancin{clave}", **C)
    BALANCINES += [f"balancin{clave}", f"ejeBalancin{clave}"]
S = "Culata"
pieza("bujia", "Bujía", "bujia", "Eléctrico", ("Electrodo de metal con aislante de porcelana.", "Produce la chispa que enciende la mezcla. Se cambia cada 12000 km.",
      "Se enrosca en el lado derecho de la culata."), ["culata"], grupos=("motor", "electrico"), marco=CIL, pos=(0, 17.4, 3.4), giro=(62, 0, 0))
pieza("sensorTemp", "Sensor de temperatura", "hSensorTemp", "Eléctrico", ("Sensor de rosca con conector.", "Mide el calor del motor para ajustar el momento de la chispa.", "Se enrosca en la culata."),
      ["culata"], grupos=("motor", "electrico"), marco=CIL, pos=(-4.4, 21, 6.8), giro=(80, 0, 0))
pieza("empaqueTapa", "Empaque de caucho de la tapa", "aJunta", S, ("Aro de hule con la forma de la tapa.", "Evita fugas de aceite en lo más alto del motor.", "Va entre la culata y su tapa."),
      ["culata"], args=("tapa", 23.02), **C)
pieza("tapaCulata", "Tapa de culata", "aTapaCulata", S, ("Cubierta de aluminio negra.", "Cierra la parte alta del motor y guarda el aceite.", "Se atornilla encima de la culata."),
      ["empaqueTapa", "engraneLevas", "ejeBalancinAdm", "ejeBalancinEsc"], sujeta="6 tornillos M6×25",
      tapa=["arbolLevas", "platinaLevas", "engraneLevas", "cadenilla", "arandelaLevas", "tornilloLevas", "guiaCadenilla", "guiaTensor", "empaqueTapa", *VALVULAS, *BALANCINES], **C)

# ---------- Lado derecho ----------
S = "Lubricación"
pieza("bomba", "Bomba de aceite", "aBomba", S, ("Cuerpo de aluminio con dos rotores adentro.", "Empuja el aceite a presión hacia el motor y el radiador.", "Se atornilla a la carcasa derecha."),
      ["carterDer"], pos=en(BOMBA), sujeta="3 tornillos M6×16", **G)
pieza("pinBomba", "Pin de la bomba", "hVarilla", S, ("Varilla corta de acero.", "Traba el piñón con el eje de la bomba.", "Atraviesa el eje de la bomba."), ["bomba"], args=(1.6, 0.13), pos=en(BOMBA, 6.95), giro=(0, 90, 0), **G)
pieza("engraneBomba", "Piñón de la bomba de aceite", "aEngrane", S, ("Rueda dentada de plástico y acero.", "Hace girar la bomba.", "Va en el eje de la bomba y engrana con el cigüeñal."),
      ["pinBomba", "engraneCigBomba"], args=(40, 4.03, 7.05, 7.5, 0.47, 6), pos=en(BOMBA), tapa=["pinBomba"], **G)
pieza("seguroBomba", "Pin de seguridad de la bomba", "hSeguro", S, ("Aro elástico.", "Impide que el piñón se salga.", "Entra en la ranura del eje."), ["engraneBomba"], args=(0.42,), pos=en(BOMBA, 7.56), **G)
S = "Cigüeñal"
pieza("engraneCigBal", "Piñón del balanceador en el cigüeñal", "aEngrane", "Balanceador", ("Rueda dentada.", "Mueve el balanceador a la misma velocidad del cigüeñal, en sentido contrario.",
      "Va en el lado derecho del cigüeñal."), ["carterDer", "rodCigDer"], args=(42, 3.71, 5.6, 6.4, 1.12, 5), **G)
pieza("cunaPrim", "Cuña del cigüeñal (lado clutch)", "hChaveta", S, ("Media luna de acero.", "Traba los piñones al cigüeñal.", "Entra en una ranura del cigüeñal."), ["carterDer"], args=(1.8,), pos=(0, 1.1, 7.6), giro=(0, 90, 0), **G)
pieza("engraneCigBomba", "Piñón del cigüeñal para la bomba", "aEngrane", S, ("Rueda dentada pequeña.", "Mueve la bomba de aceite.", "Va en el cigüeñal, detrás del piñón primario."),
      ["engraneCigBal"], args=(22, 2.2, 6.5, 7.5, 1.12), pos=(0, 0, 0), **G)
pieza("engranePrimario", "Piñón primario", "aEngrane", S, ("Rueda dentada de acero.", "Pasa la fuerza del cigüeñal a la corona del clutch.", "Va en la punta derecha del cigüeñal."),
      ["engraneCigBomba", "cunaPrim"], args=(25, 2.7, 7.6, 8.7, 1.12), tapa=["cunaPrim"], **G)
pieza("arandelaCig", "Arandela del cigüeñal", "arandela", S, (ARANDELA, "Reparte la presión de la tuerca.", "Va en la punta derecha del cigüeñal."), ["engranePrimario"], args=(1.5, 0.82, 0.22), pos=(0, 0, 8.9), **G)
pieza("tuercaCig", "Tuerca del cigüeñal (M16)", "hTuerca", S, ("Tuerca de seguridad.", "Aprieta los piñones contra el cigüeñal.", "Va en la punta derecha del cigüeñal."),
      ["arandelaCig"], args=(1.35, 0.8, 0.9), pos=(0, 0, 9.12), **G)
S = "Balanceador"
pieza("cunaBal", "Cuña del balanceador", "hChaveta", S, ("Media luna de acero.", "Fija la posición exacta del piñón.", "Entra en el eje del balanceador."), ["carterDer"], args=(1.3,), pos=en((6.6, -2.65), 6), giro=(0, 90, 0), **G)
pieza("engraneBal", "Piñón del balanceador", "aEngraneBal", S, ("Corona dentada montada sobre resortes.", "Hace girar el balanceador. Los resortes quitan el ruido de los dientes.",
      "Va en la punta derecha del balanceador."), ["cunaBal", "engraneCigBal"], pos=en(BAL), tapa=["cunaBal"], **G)
serie(4, "resorteBal", "Resorte del balanceador", "aResorteBal", S, ("Resorte corto.", "Amortigua los golpes entre los dientes.", "Va en las ventanas del piñón."), ["engraneBal"],
      pos=lambda i: ((8.3, -3.4, 6), (6.6, -1.7, 6), (4.9, -3.4, 6), (6.6, -5.1, 6))[i], **G)
pieza("tuercaBal", "Tuerca del balanceador (M12)", "hTuerca", S, ("Tuerca hexagonal.", "Aprieta el piñón contra el eje.", "Va en la punta derecha del balanceador."), ["engraneBal"], args=(1.1, 0.6, 0.75), pos=en(BAL, 6.5), **G)

S = "Clutch"
pieza("retenCorona", "Arandela de la corona del clutch", "arandela", S, (ARANDELA, "Separa la corona del rodamiento.", "Va en el eje primario."), ["carterDer", "rodPrimDer"], args=(1.9, 1.12, 0.15), pos=en(PRIM, 6.2), **G)
pieza("bujeCorona", "Buje de la corona del clutch", "hCasquillo", S, ("Casquillo de acero pulido.", "Deja girar la corona cuando el clutch está suelto.", "Va en el eje primario, dentro de la corona."),
      ["retenCorona"], args=(1.54, 1.11, 1.4), pos=en(PRIM, 6.4), **G)
pieza("campana", "Corona del clutch", "aCampana", S, ("Rueda dentada grande con una canasta ranurada.", "Recibe la fuerza del motor y hace girar los discos de fricción.", "Va en el eje primario."),
      ["bujeCorona", "engranePrimario"], pos=en(PRIM), tapa=["bujeCorona", "retenCorona"], **G)
pieza("maza", "Corona interna del clutch", "aMaza", S, ("Pieza de aluminio con ranuras y rampas.", "Recibe la fuerza de los discos y la pasa a la caja. Las rampas son del clutch antirrebote: ceden al bajar cambios de golpe.",
      "Va dentro de la corona grande, unida al eje primario."), ["campana"], pos=en(PRIM), **G)
pieza("arandelaRebote", "Arandela antibrinco", "hAroMuelle", S, ("Aro plano de acero.", "Es el apoyo del resorte antibrinco.", "Va detrás del primer disco."), ["maza"], args=(4.45, 4.25, 0.02), pos=en(PRIM, 8.72), **G)
pieza("resorteRebote", "Resorte antibrinco", "hAroMuelle", S, ("Aro de acero en forma de cono.", "Hace que el clutch acople suave, sin tirones.", "Va sobre su arandela."), ["arandelaRebote"], args=(4.45, 4.25, 0.1), pos=en(PRIM, 8.86), **G)
for i in range(5):
    z = 8.78 + i * 0.5
    antes = f"separador{i}" if i else "resorteRebote"
    pieza(f"disco{i + 1}", f"Disco de clutch {i + 1}", "aDiscoFriccion", S, ("Anillo de aluminio con pastillas de fricción.", "Roza con los separadores para transmitir la fuerza.",
          "Sus orejas entran en las ranuras de la corona."), [antes], pos=en(PRIM, z), tipo="discoClutch", cantidad=5, **G)
    pieza(f"separador{i + 1}", f"Disco separador {i + 1}", "aSeparador", S, ("Anillo liso de acero.", "Recibe la fuerza de los discos de fricción.", "Sus dientes entran en la corona interna. Va entre dos discos de clutch."),
          [f"disco{i + 1}"], pos=en(PRIM, round(z + 0.3, 2)), tipo="separador", cantidad=5, **G)
pieza("arandelaEsp", "Arandela espaciadora del clutch", "arandela", S, (ARANDELA, "Reparte la presión de la tuerca.", "Va en el eje primario."), ["maza"], args=(1.7, 0.8, 0.2), pos=en(PRIM, 11.22), **G)
pieza("tuercaClutch", "Tuerca del clutch", "hTuerca", S, ("Tuerca de seguridad.", "Aprieta la corona interna contra el eje.", "Va en la punta del eje primario."), ["arandelaEsp"], args=(1.05, 0.79, 0.5), pos=en(PRIM, 11.42), **G)
pieza("portaResortes", "Porta resortes del clutch", "aPlatoPresion", S, ("Tapa de aluminio con nervios.", "Aprieta los discos. Al accionar la leva se separa y el clutch se suelta.", "Va encima de los discos."),
      ["separador5", "tuercaClutch"], pos=en(PRIM), tapa=[f"{k}{i}" for k in ("disco", "separador") for i in range(1, 6)] + ["arandelaRebote", "resorteRebote", "arandelaEsp", "tuercaClutch"], **G)
HUECOS = [(round(PRIM[0] + x, 3), round(PRIM[1] + y, 3)) for x, y in ((2.282, 1.246), (-2.221, 1.352), (-0.061, -2.599))]
serie(3, "resorteClutch", "Resorte de presión del clutch", "aResorteClutch", S, ("Resorte corto y fuerte.", "Mantiene los discos apretados.", "Va en los huecos del porta resortes."),
      ["portaResortes"], pos=lambda i: (*HUECOS[i], 11.5), **G)
pieza("portaDiscos", "Porta discos del clutch", "aPortaDiscos", S, ("Placa de acero con tres brazos.", "Sujeta los resortes comprimidos.", "Se atornilla a la corona interna."),
      ["resorteClutch1", "resorteClutch2", "resorteClutch3"], pos=en(PRIM, 13.2), sujeta="3 tornillos M6×25", **G)
pieza("rodClutch", "Rodamiento de bolas del clutch (15×32×9)", "rodamiento", S, (BOLAS, "Deja empujar el clutch mientras gira.", "Va en el centro del porta discos."), ["portaResortes"], args=(1.05, 0.45, 0.7), pos=en(PRIM, 11.95), **G)
pieza("pinAdaptador", "Pin adaptador del clutch", "hPiezaUnion", S, ("Pieza torneada de acero.", "Pasa el empuje de la leva al rodamiento.", "Va dentro del rodamiento."), ["rodClutch"], pos=en(PRIM, 11.9), args=(), **G)

S = "Selector de cambios"
pieza("estrella", "Estrella selectora de cambios", "aEstrella", S, ("Disco con seis puntas.", "Detiene el tambor en cada velocidad.", "Va en la punta derecha del tambor."), ["rodTambor", "tambor"], pos=en(TAMBOR), sujeta="1 tornillo M6×20", **G)
serie(4, "pinEstrella", "Pin del selector", "hVarilla", S, ("Pin corto de acero.", "El brazo del eje de cambios lo empuja para girar el tambor.", "Va en la estrella."), ["estrella"], args=lambda i: (0.9, 0.22),
      pos=lambda i: (round(TAMBOR[0] + (1.1, 0, -1.1, 0)[i], 2), round(TAMBOR[1] + (0, 1.1, 0, -1.1)[i], 2), 6.2), **G)
pieza("levaCambios", "Leva de cambios", "hTope", S, ("Palanca pequeña con un rodillo.", "Presiona la estrella para que cada cambio entre con un clic.", "Va junto a la estrella."), ["estrella"], pos=(-11.9, -7.6, -0.2), giro=(0, 0, -105), sujeta="1 tornillo M6×12 y 1 arandela", **G)
pieza("resorteLeva", "Resorte de la leva de cambios", "hResorte", S, ("Resorte de acero.", "Aprieta la leva contra la estrella.", "Va en el eje de la leva."), ["levaCambios"], args=(0.6, 0.8, 3, 0.1), pos=(-11.9, -7.6, 5.8), **G)
pieza("ejeCambio", "Eje de cambios completo", "aEjeCambio", S, ("Eje largo con un brazo.", "Lleva el movimiento del pedal hasta el tambor.", "Cruza el motor de lado a lado, por abajo."), ["pinEstrella1", "pinEstrella4"], pos=en(CAMBIO), **G)
pieza("resorteCambio", "Resorte del eje de cambios", "hResorteRetorno", S, ("Resorte de dos puntas.", "Regresa el pedal a su posición.", "Rodea el eje de cambios."), ["ejeCambio"], pos=en(CAMBIO, 5.6), **G)
pieza("arandelaCambio", "Arandela del eje de cambios", "arandela", S, (ARANDELA, "Separa el brazo de la carcasa.", "Va en el eje de cambios."), ["ejeCambio"], args=(1.1, 0.67, 0.12), pos=en(CAMBIO, 6.4), **G)
pieza("seguroCambio", "Pin de seguridad del eje de cambios", "hSeguro", S, ("Aro elástico.", "Impide que el eje se corra.", "Entra en una ranura del eje."), ["arandelaCambio"], args=(0.62,), pos=en(CAMBIO, 6.55), **G)

S = "Cubierta clutch"
pieza("empaqueClutch", "Empaque de la cubierta clutch", "aJuntaLado", S, ("Lámina de fibra.", "Sella el aceite del lado derecho.", "Va entre la carcasa y la cubierta."), ["carterDer"], args=(1,), **G)
serie(2, "pinCubierta", "Pin guía de la cubierta clutch", "aPin", S, ("Tubo corto de acero.", "Alinea la cubierta.", "Va en la orilla de la carcasa."), ["carterDer"], pos=lambda i: ((-18.6, -3.8, 4.9), (9.2, 1.6, 4.9))[i], giro=lambda i: (90, 0, 0), args=lambda i: (1.1, 0.42), **G)
pieza("tapaClutch", "Cubierta clutch", "aTapaClutch", S, ("Tapa negra de aluminio con el rótulo TVS.", "Encierra el clutch, la bomba y los piñones en aceite.", "Se atornilla a la carcasa derecha."),
      ["empaqueClutch", "portaDiscos", "engraneBomba"], sujeta="11 tornillos M6×35",
      tapa=["empaqueClutch", "pinCubierta1", "pinCubierta2", "bomba", "engraneBomba", "seguroBomba", "engraneCigBal", "engraneCigBomba", "engranePrimario", "arandelaCig", "tuercaCig", "engraneBal", "tuercaBal", "resorteBal1",
            "resorteBal2", "resorteBal3", "resorteBal4", "campana", "maza", "portaResortes", "resorteClutch1", "resorteClutch2", "resorteClutch3", "portaDiscos", "rodClutch", "pinAdaptador",
            "estrella", "pinEstrella1", "pinEstrella2", "pinEstrella3", "pinEstrella4", "levaCambios", "resorteLeva", "resorteCambio", "arandelaCambio", "seguroCambio", "platinaRod", "rodCigDer",
            "rodBalDer", "rodPrimDer", "rodSecDer", "rodTambor"], **G)
pieza("oringTapon", "O-ring del tapón de aceite", "anilloO", S, (ORING, "Sella el tapón de aceite.", "Va en el cuello del tapón."), ["tapaClutch"], args=(1, 0.13), pos=(-15.6, -7.4, 12.6), giro=(90, 0, 0), **G)
pieza("taponAceite", "Tapón de aceite con varilla", "aTaponAceite", S, ("Tapón de plástico con una varilla de medida.", "Por ahí se echa el aceite y se revisa su nivel.", "Se enrosca en la cubierta clutch."), ["oringTapon"], pos=(-15.6, -7.4, 12.7), **G)
XL, YL = -15.4, 9.2
serie(2, "agujasLeva", "Canastilla de la leva (12×15×10)", "hAgujas", S, ("Rodamiento de rodillos finos.", "Deja girar la leva del clutch.", "Va en la cubierta clutch, alrededor de la leva."), ["tapaClutch"], args=lambda i: (0.62, 0.78, 0.9),
      pos=lambda i: (XL, (4.6, 8.2)[i], 10.2), giro=lambda i: (90, 0, 0), **G)
pieza("levaClutch", "Leva interna del clutch", "aLevaClutch", S, ("Eje vertical con un brazo.", "El cable jala el brazo y el eje empuja el clutch para soltarlo.", "Entra por arriba de la cubierta clutch."), ["agujasLeva1", "agujasLeva2"], pos=(XL, 2, 10.2), **G)
pieza("retenLeva", "Retén de la leva (12×18×4)", "reten", S, ("Aro de hule con un labio.", "Evita que el aceite salga por la leva.", "Va en la boca de la cubierta."), ["levaClutch"], args=(0.92, 0.58, 0.4), pos=(XL, YL, 10.2), giro=(-90, 0, 0), **G)
pieza("resorteLevaCl", "Resorte de la leva del clutch", "hResortePalanca", S, ("Resorte de dos puntas.", "Regresa el brazo a su lugar.", "Rodea la leva, debajo del brazo."), ["levaClutch"], pos=(XL, 9.5, 10.2), **G)
pieza("guiaCableCl", "Guía del cable del clutch", "hSoporteCable", S, ("Placa de acero doblada.", "Sostiene la punta del cable del clutch.", "Se atornilla sobre la cubierta."), ["tapaClutch"], pos=(-6.8, 9.9, 9), giro=(0, 0, 0), sujeta="1 tornillo", **G)
S = "Lubricación"
pieza("resorteFiltro", "Resorte del filtro de aceite", "hResorte", S, ("Resorte de acero.", "Aprieta el filtro contra su asiento.", "Va detrás del filtro."), ["tapaClutch"], args=(0.9, 0.9, 3, 0.1), pos=en(FILTRO, 9), **G)
pieza("filtroAceite", "Filtro de aceite", "aFiltroAceite", S, ("Cartucho de papel plegado.", "Atrapa la suciedad del aceite. Se cambia con el aceite.", "Va en la cubierta clutch, abajo y adelante."), ["resorteFiltro"], pos=en(FILTRO, 11.6), **G)
pieza("oringFiltro2", "O-ring del filtro (13×2)", "anilloO", S, (ORING, "Sella el paso del aceite en el centro del filtro.", "Va en la boca del filtro."), ["filtroAceite"], args=(0.72, 0.1), pos=en(FILTRO, 13.4), giro=(90, 0, 0), **G)
pieza("oringFiltro1", "O-ring de la tapa del filtro", "anilloO", S, (ORING, "Sella la tapa.", "Va en la orilla de la tapa del filtro."), ["tapaClutch"], args=(2.45, 0.1), pos=en(FILTRO, 13.45), giro=(90, 0, 0), **G)
pieza("tapaFiltro", "Tapa del filtro de aceite", "aTapaFiltro", S, ("Tapa redonda de aluminio.", "Cierra el hueco del filtro.", "Se atornilla a la cubierta clutch."), ["filtroAceite", "oringFiltro1", "oringFiltro2"], pos=en(FILTRO, 13.6),
      tapa=["resorteFiltro", "filtroAceite", "oringFiltro1", "oringFiltro2"], sujeta="2 tornillos M6×16", **G)

# ---------- Lado izquierdo ----------
S = "Arranque y volante"
M = {"grupos": ("motor", "electrico"), "marco": MOT}
pieza("engraneArr", "Piñón de arranque", "aEngrane", S, ("Corona dentada.", "Recibe la fuerza del motor de arranque y hace girar el cigüeñal.", "Va en el lado izquierdo del cigüeñal."), ["engraneCig"], args=(80, 6.4, -8.6, -7.8, 1.6, 6), **G)
pieza("rodArr", "Rodamiento del piñón de arranque", "hAgujas", S, ("Jaula con rodillos finos.", "Deja quieto el piñón cuando el motor ya encendió.", "Va dentro del piñón de arranque."), ["engraneCig"], args=(1.32, 1.58, 0.9), pos=(0, 0, -8.2), **G)
pieza("clutchVia", "Clutch de una vía", "hEmbragueArranque", S, ("Aro con rodillos que traban en un solo sentido.", "Une el arranque al cigüeñal y se suelta solo cuando la moto enciende.", "Se atornilla detrás del volante."),
      ["engraneArr", "rodArr"], tapa=["rodArr"], sujeta="3 tornillos M6×16", **G)
pieza("ejeBendix", "Eje del piñón bendix", "hVarilla", S, ("Eje corto de acero.", "Es el centro del piñón bendix.", "Se apoya en la carcasa y en la tapa volante."), ["carterDer"], args=(5.4, 0.48), pos=en(LOCO, -7.6), **G)
pieza("bendix", "Piñón bendix de arranque", "aEngraneDoble", S, ("Dos ruedas dentadas en una sola pieza.", "Reduce la velocidad del motor de arranque y multiplica su fuerza.", "Va entre el motor de arranque y el piñón de arranque."),
      ["ejeBendix", "engraneArr"], pos=en(LOCO), **G)
pieza("bujeBendix", "Buje del piñón bendix", "hCasquillo", S, ("Casquillo de acero.", "Evita que el piñón se mueva de lado.", "Va en el eje del bendix."), ["bendix"], args=(0.72, 0.5, 0.5), pos=en(LOCO, -10.1), **G)
pieza("topBendix", "Plana tope del piñón de arranque", "hPlacaTensor", S, ("Placa de acero.", "Impide que los piñones se salgan.", "Se atornilla a la carcasa."), ["engraneArr"], pos=(6.2, 4.4, -1.6), **G)
pieza("cunaVol", "Cuña del volante", "hChaveta", S, ("Media luna de acero.", "Fija el volante en la posición exacta de la chispa.", "Entra en una ranura del cigüeñal."), ["engraneCig"], args=(1.5,), pos=(0, 0.95, -10.6), giro=(0, 90, 0), **G)
pieza("volante", "Volante con imanes", "aVolante", S, ("Tambor de acero con imanes por dentro.", "Al girar alrededor de las bobinas produce la electricidad. También suaviza el giro.", "Va en la punta izquierda del cigüeñal."),
      ["clutchVia", "cunaVol"], tapa=["clutchVia", "cunaVol", "engraneArr"], **M)
pieza("tuercaVol", "Tuerca del volante (M12)", "hTuerca", S, ("Tuerca hexagonal.", "Aprieta el volante contra el cono del cigüeñal.", "Va en la punta izquierda del cigüeñal."), ["volante"], args=(1.05, 0.6, 0.8), pos=(0, 0, -12.6), **G)
pieza("bobinas", "Plato de bobinas", "aBobinas", S, ("Doce bobinas de cobre sobre un núcleo de acero.", "Genera hasta 200 watts para cargar la batería, las luces y la chispa.", "Va fijo dentro de la tapa volante."), ["tuercaVol"], sujeta="tornillos M5×12", **M)
pieza("empaqueVol", "Empaque de la tapa volante", "aJuntaLado", S, ("Lámina de fibra.", "Sella el aceite del lado izquierdo.", "Va entre la carcasa y la tapa."), ["carterDer"], args=(-1,), **G)
pieza("tapaVolante", "Tapa volante", "aTapaVolante", S, ("Cubierta negra de aluminio.", "Encierra el volante y el arranque.", "Se atornilla a la carcasa izquierda."), ["empaqueVol", "bobinas", "bendix"],
      tapa=["empaqueVol", "volante", "tuercaVol", "bobinas", "bendix", "bujeBendix", "ejeBendix", "topBendix", "engraneCig"], sujeta="9 tornillos M6×40", **G)
for clave, nombre, r, p in (("Central", "central", 1.1, (0, 0, -14.25)), ("Tiempo", "de sincronización", 0.75, (-6, 7, -13.4))):
    pieza(f"oringVol{clave}", f"O-ring del tapón {nombre}", "anilloO", S, (ORING, "Sella el tapón.", "Va en la tapa volante."), ["tapaVolante"], args=(r * 0.95, 0.09), pos=p, giro=(90, 0, 0), **G)
    pieza(f"taponVol{clave}", f"Tapón {nombre} de la tapa volante", "hTaponRegistro", S, ("Tapón de rosca.", "Se quita para girar el motor a mano y ver las marcas al ajustar las válvulas.", "Va en la tapa volante."),
          [f"oringVol{clave}"], args=(r,), pos=p, tapa=[f"oringVol{clave}"], **G)
pieza("arranque", "Motor de arranque", "aMotorArranque", S, ("Motor eléctrico de 12 voltios.", "Da las primeras vueltas al motor. Esta moto no trae pedal de arranque.", "Va encima de la carcasa, detrás del cilindro."),
      ["carterDer", "bendix"], pos=en(MARCHA), sujeta="2 tornillos M6×25", **M)
S = "Salida y sensores"
pieza("planaReten", "Plana del retén", "hPlacaMontaje", S, ("Placa de acero.", "Impide que el retén se salga.", "Se atornilla a la carcasa izquierda."), ["retenSalida"], args=(5.6, 1.4), pos=(-15.56, 0.9, -5.7), **G)
pieza("retenSalida", "Retén del piñón de salida", "reten", S, ("Aro de hule con un labio.", "Evita que el aceite salga por el eje secundario.", "Va en la carcasa izquierda."), ["carterDer", "rodSecIzq"], args=(2.3, 1.05, 0.5), pos=en(SEC, -5.6), tapa=["rodSecIzq"], **G)
pieza("engraneVel", "Piñón del sensor de velocidad", "aEngrane", S, ("Rueda dentada pequeña.", "Gira con la caja para que el sensor cuente sus dientes.", "Va en la carcasa izquierda, sobre el eje secundario."), ["retenSalida"], args=(16, 1.4, -6.6, -6.1, 1.06), pos=en(SEC), **G)
pieza("sensorVel", "Sensor de velocímetro", "aSensorVelocidad", "Eléctrico", ("Sensor magnético.", "Cuenta las vueltas de la caja para que el tablero muestre la velocidad.", "Va encima de la carcasa, atrás."), ["carterDer"], pos=(-16.4, 6.6, -2), sujeta="1 tornillo", **M)
serie(2, "oringVel", "O-ring del sensor de velocidad", "anilloO", "Eléctrico", (ORING, "Sella el sensor.", "Va en el cuello del sensor."), ["sensorVel"], args=lambda i: (0.82, 0.08), pos=lambda i: (-16.4, (5.8, 6.2)[i], -2), marco=MOT, grupos=("motor", "electrico"))
pieza("swicheNeutro", "Swiche de neutro", "aSwicheNeutro", "Eléctrico", ("Interruptor redondo.", "Enciende la luz verde del tablero cuando la caja está en neutro.", "Va en la carcasa izquierda, en la punta del tambor."), ["carterDer", "tambor"], pos=en(TAMBOR, -5.4), sujeta="1 tornillo M6×16", **M)
pieza("arandelaNeutro", "Arandela del swiche de neutro", "arandela", "Eléctrico", ("Arandela blanda.", "Sella el swiche.", "Va detrás del swiche de neutro."), ["swicheNeutro"], args=(0.95, 0.5, 0.1), pos=en(TAMBOR, -5), **M)
S = "Admisión"
pieza("oringMultiple", "O-ring del múltiple de admisión", "anilloO", S, (ORING, "Impide que entre aire sin gasolina.", "Va entre el múltiple y la culata."), ["culata"], args=(1.75, 0.12), pos=(-7.3, 20, 0), giro=(0, 0, 90), **C)
pieza("multiple", "Múltiple de admisión", "aMultiple", S, ("Conducto corto de hule y aluminio.", "Lleva la mezcla del carburador al motor.", "Se atornilla detrás de la culata."), ["oringMultiple"], tapa=["oringMultiple"], sujeta="2 tornillos M6×16", **C)

# ---------- Carburador ----------
S = "Carburador"
CX, CY, _ = en_cilindro(-12, 21.8)
CARB = (round(CX - 4.9, 2), round(CY + 0.1, 2), 0)


def carb(clave, nombre, parte, info, apoyos, d=(0, 0, 0), giro=(0, 0, 0), tapa=(), **kw):
    pieza(clave, nombre, "aCarb", S, info, apoyos, "motor", (parte,), "moto", (round(CARB[0] + d[0], 2), round(CARB[1] + d[1], 2), d[2]), giro, tapa=tapa, **kw)


carb("carburador", "Cuerpo del carburador", "cuerpo", ("Pieza de aluminio con un paso de aire en el centro.",
     "Mezcla el aire con la gasolina, en la cantidad que pide el acelerador. Es lo que distingue a esta versión de la de inyección.",
     "Va detrás del cilindro, entre el múltiple y el filtro de aire."), ["multiple"])
pieza("abrazaMult", "Abrazadera del múltiple", "hAbrazadera", S, ("Aro de acero con tornillo.", "Aprieta el múltiple contra el carburador.", "Va en la unión de los dos."), ["carburador"], "motor", (1.95,), pos=(round(CX - 0.3, 2), round(CY - 0.1, 2), 0), giro=(0, 90, 0))
carb("difusor", "Difusor", "difusor", ("Tubo de latón con agujeros.", "Rompe la gasolina en gotas muy finas.", "Va en el centro del cuerpo, debajo de la aguja."), ["carburador"], (0, -1.4, 0))
carb("oringDifusor", "O-ring del difusor", "oring", (ORING, "Sella el difusor.", "Va en el cuello del difusor."), ["difusor"], (0, -2.3, 0))
carb("chiclerAlta", "Boquerel de altas", "chicler", ("Tornillo de latón con un agujero de medida exacta.", "Limita la gasolina cuando se acelera a fondo.", "Va debajo del difusor."), ["difusor"], (0, -2.9, 0))
carb("chiclerBaja", "Boquerel de bajas", "chicler", ("Tornillo de latón con un agujero muy fino.", "Da la gasolina para marcha mínima.", "Va junto al boquerel de altas."), ["carburador"], (1.1, -2.7, 0))
carb("agujaAsiento", "Aguja de asiento", "valvulaFlot", ("Válvula pequeña con punta de hule.", "Cierra el paso de gasolina cuando la taza está llena.", "La empuja el flotador."), ["carburador"], (-1.6, -2.7, 0))
carb("flotador", "Flotador", "flotador", ("Dos cámaras de plástico unidas.", "Sube con la gasolina y cierra la aguja de asiento.", "Va dentro de la taza."), ["agujaAsiento", "chiclerAlta"], tapa=())
carb("pinFlotador", "Pin del flotador", "pasadorFlot", ("Varilla delgada.", "Es la bisagra del flotador.", "Atraviesa el brazo del flotador."), ["flotador"], (-1.5, -2.75, 0))
carb("empaqueTaza", "Empaque de la taza", "empaque", ("Aro de hule con la forma de la taza.", "Evita que se fugue gasolina.", "Va entre el cuerpo y la taza."), ["carburador"])
carb("taza", "Taza del carburador", "taza", ("Depósito de aluminio.", "Guarda un poco de gasolina lista para usar.", "Se atornilla debajo del cuerpo."), ["empaqueTaza", "pinFlotador"],
     tapa=["difusor", "oringDifusor", "chiclerAlta", "chiclerBaja", "agujaAsiento", "flotador", "pinFlotador", "empaqueTaza"], sujeta="tornillos de taza")
carb("tornDrenaje", "Tornillo de drenaje de la taza", "drenaje", ("Tornillo de latón.", "Al aflojarlo sale la gasolina vieja.", "Va debajo de la taza."), ["taza"], (0, -5.9, 0))
carb("cortina", "Cortina", "cortina", ("Cilindro de plástico que sube y baja.", "Abre el paso de aire según el vacío del motor.", "Corre dentro del cuerpo del carburador."), ["carburador"])
carb("diafragma", "Diafragma", "diafragma", ("Membrana de hule muy delgada.", "El vacío la jala y levanta la cortina.", "Va unida a la cortina."), ["cortina"])
carb("aguja", "Aguja del carburador", "aguja", ("Aguja de latón en forma de cono.", "Al subir con la cortina deja pasar más gasolina.", "Va en el centro de la cortina y entra en el difusor."), ["cortina"], (0, 1.2, 0))
carb("anilloAguja", "Anillo de la aguja", "oring", ("Seguro muy pequeño.", "Fija la altura de la aguja.", "Entra en la ranura de la aguja."), ["aguja"], (0, 2.2, 0))
carb("resorteAguja", "Resorte de la aguja", "resorteAguja", ("Resorte fino.", "Mantiene la aguja en su asiento.", "Va sobre la aguja."), ["aguja"], (0, 3.1, 0))
carb("resorteDiaf", "Resorte del diafragma", "resorteDiaf", ("Resorte largo y suave.", "Baja la cortina cuando se suelta el acelerador.", "Va entre la cortina y la tapa."), ["diafragma", "resorteAguja"], (0, 3.7, 0))
carb("tapaDiaf", "Tapa del diafragma", "tapa", ("Tapa de plástico negro.", "Cierra la cámara de vacío.", "Va arriba del carburador."), ["resorteDiaf"], tapa=["cortina", "diafragma", "aguja", "anilloAguja", "resorteAguja", "resorteDiaf"], sujeta="2 tornillos")
carb("tornAire", "Tornillo de aire", "piloto", ("Tornillo con punta fina.", "Ajusta la mezcla en marcha mínima.", "Va debajo del cuerpo, del lado del motor."), ["carburador"], (2.8, -2.6, 1.6))
carb("resorteAire", "Resorte del tornillo de aire", "resorteChico", ("Resorte pequeño.", "Evita que el tornillo se mueva solo.", "Va en el tornillo de aire."), ["tornAire"], (2.8, -2.6, 1.6))
carb("tornRalenti", "Tornillo de ralentí", "ralenti", ("Tornillo con perilla.", "Regula la marcha mínima: 1500 vueltas por minuto.", "Va en el costado derecho."), ["carburador"], (1.4, -1.2, 3.4))
carb("resorteRalenti", "Resorte del tornillo de ralentí", "resorteChico", ("Resorte pequeño.", "Evita que el tornillo se mueva solo.", "Va en el tornillo de ralentí."), ["tornRalenti"], (1.4, -1.2, 3.2), (90, 0, 0))
carb("choke", "Émbolo del choke", "choke", ("Émbolo de latón con punta de hule.", "Da más gasolina para encender el motor en frío.", "Va en el lado izquierdo del cuerpo."), ["carburador"], (-1.4, 1.6, -2.8))
carb("levaChoke", "Leva de choke", "levaChoke", ("Palanca pequeña.", "Con ella se abre el choke.", "Va en la punta del émbolo."), ["choke"], (-1.4, 1.6, -4.2))
pieza("mangDrenaje", "Manguera de drenaje del carburador", "hManguera", S, ("Manguera delgada.", "Saca la gasolina que se drena o se rebalsa.", "Baja desde la taza hasta debajo del motor."), ["taza"], "motor",
      ("hule", [(CARB[0] + 2.4, CARB[1] - 4.8, 1), (CARB[0] + 3.4, CARB[1] - 7, 1.4), (CARB[0] + 2.4, CARB[1] - 9.4, 5), (CARB[0] - 3, 40.5, 8.6)], 0.3))
