"""Motor Gamma 1.6 GDI: 1591 cc, 77 x 85.44 mm, cuatro cilindros en linea y 16 valvulas."""
from math import asin, cos, degrees, radians, sin, sqrt

from ._rio import RIO, forma, pieza, varias

M = {"grupos": "motor", "marco": "kCil"}
DECK, CARRERA, BIELA = 20.6, 4.272, 13.6
Z = (12.6, 4.2, -4.2, -12.6)                    # el cilindro 1 va del lado de la cadena
MUNON = (90, 270, 270, 90)
APOYOS = (16.8, 8.4, 0, -8.4, -16.8)
LX, LY = 4, DECK + 8.7                          # centro de los arboles de levas


def armada(clave, nombre, dibujo, seccion, info, apoyos=(), **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, seccion, info, apoyos=(), **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


def serie(clave, nombre, dibujo, seccion, info, posiciones, apoyos=(), **o):
    varias(clave, nombre, dibujo, seccion, info, posiciones, apoyos, **{**M, **o})


# ---------- Bloque y cigueñal ----------
S = "Bloque y cigüeñal"
armada("bloque", "Bloque de cilindros", "krBloque", S,
       ("Bloque de aluminio con cuatro cilindros en línea y camisas de hierro.", "Contiene los pistones y sostiene el cigüeñal.",
        "Va atravesado en el frente del vehículo."))
serie("boquilla", "Boquilla de aceite del pistón", [["y", "zinc", 0.45, 1], ["tubo", "laton", [[0, 0.4, 0], [0.8, 1.4, 0], [0.7, 2.6, 0]], 0.16]], S,
      ("Tubo muy fino con válvula.", "Lanza aceite por debajo del pistón para enfriarlo.", "Va en el bloque, bajo cada cilindro."),
      [(4.4, 4.2, z + 2.6) for z in Z], ["bloque"])
serie("insertoAgua", "Inserto de la camisa de agua", [["caja", "plastico", [0.25, 5, 30], [0, 0, 0], 0.1]], S,
      ("Lámina de plástico.", "Dirige el agua hacia la parte más caliente de los cilindros.", "Va dentro de los pasos de agua del bloque."),
      [(5.2, 15, 0), (-5.2, 15, 0)], ["bloque"])
serie("tapon", "Tapón de agua del bloque", [["x", "zinc", 1.6, 0.5]], S,
      ("Disco de acero a presión.", "Cierra los huecos de fundición y protege el bloque si el agua se congela.", "Va en el costado del bloque."),
      [(-7.7, 13.6, z) for z in (-10, 0, 10)], ["bloque"])
serie("cojineteSup", "Cojinete superior de bancada", "sfCasquete", S,
      ("Media luna de metal blando con ranura de aceite.", "Deja girar el cigüeñal sobre una película de aceite.", "Va en el bloque."),
      [(0, 0, z) for z in APOYOS], ["bloque"], args=(2.62, 1.6, False))
armada("ciguenal", "Cigüeñal", "krCiguenal", S,
       ("Eje de acero con cuatro muñones y contrapesos.", "Convierte el sube y baja de los pistones en giro.", "Va en el centro del bloque, sobre cinco apoyos."),
       [f"cojineteSup{i}" for i in range(1, 6)], tapa=())
serie("cojineteInf", "Cojinete inferior de bancada", "sfCasquete", S,
      ("Media luna de metal blando.", "Completa el apoyo del cigüeñal por debajo.", "Va en la tapa del apoyo."),
      [(0, 0, z) for z in APOYOS], ["ciguenal"], args=(2.62, 1.6, True))
serie("arandelaEmpuje", "Arandela de empuje", [["torno", "laton", [[2.65, -0.1], [3.5, -0.1], [3.5, 0.1], [2.65, 0.1], [2.65, -0.1]]]], S,
      ("Anillo de metal blando.", "Impide que el cigüeñal se mueva a lo largo.", "Va a los lados del apoyo central."),
      [(0, 0, 0.98), (0, 0, -0.98)], ["ciguenal"])
serie("tapaApoyo", "Tapa de apoyo del cigüeñal", "krTapaApoyo", S,
      ("Puente de hierro.", "Sujeta el cigüeñal contra el bloque.", "Va debajo de cada apoyo."),
      [(0, 0, z) for z in APOYOS], lambda i: [f"cojineteInf{i + 1}"], sujeta="2 pernos cada una (10 en total)")
armada("ruedaSensor", "Rueda del sensor del cigüeñal", "krRuedaSensor", S,
       ("Disco con dientes y un espacio vacío.", "Permite al sensor saber la posición del cigüeñal.", "Va atornillada al cigüeñal, del lado de la caja."), ["ciguenal"], sujeta="4 tornillos")
simple("portaReten", "Porta retén trasero", [["perfil", "fundicionClara", [[-6.6, -6], [6.6, -6], [6, 4.4], [0, 6.6], [-6, 4.4]], -19.2, -18.3, 1.6, [[0, 0, 4.9]]],
       *[["perno", "zinc", [x, y, -19.2], "-z", 0.36] for x, y in ((-5.4, -4.8), (5.4, -4.8), (-5, 3.4), (5, 3.4), (0, 5.7))]], S,
       ("Placa de aluminio.", "Sostiene el retén trasero del cigüeñal.", "Va en la cara de la caja de cambios."), ["ciguenal"], sujeta="5 pernos")
armada("retenTras", "Retén trasero del cigüeñal", "reten", S, ("Aro de hule con labio y resorte.", "Evita que el aceite salga hacia el embrague.", "Va dentro del porta retén."),
       ["portaReten"], args=(4.9, 4, 0.8), pos=(0, 0, -19.2))
simple("sensorDetonacion", "Sensor de detonación", [["x", "negro", 1.3, 1.5], ["caja", "negro", [1.4, 2.6, 1.6], [0, -1.8, 0], 0.3], ["perno", "acero", [0.8, 0, 0], "+x", 0.7]], S,
       ("Sensor piezoeléctrico.", "Detecta el golpeteo del motor para que la computadora corrija el encendido.", "Va en el frente del bloque."),
       ["bloque"], pos=(8.4, 15, -4), sujeta="1 perno")
simple("sensorCiguenal", "Sensor de posición del cigüeñal", [["x", "negro", 0.8, 3], ["caja", "negro", [2, 2, 2.4], [2, 0, 0], 0.4], ["perno", "acero", [1.4, 1.7, 0], "+x", 0.36]], S,
       ("Sensor magnético.", "Dice a la computadora la posición y la velocidad del motor.", "Va junto a la rueda dentada, del lado de la caja."), ["ruedaSensor", "bloque"], pos=(8.8, 1, -17.4), sujeta="1 perno")

# ---------- Pistones ----------
S = "Pistones y bielas"
for n, z in enumerate(Z, 1):
    d = radians(MUNON[n - 1] - 40 - 90)
    alto = CARRERA * cos(d) + sqrt(BIELA ** 2 - (CARRERA * sin(d)) ** 2)
    giro = round(-degrees(asin(CARRERA * sin(d) / BIELA)), 3)
    B = {**M, "cantidad": 4}
    p = (0, round(alto, 3), z)
    armada(f"cojineteBiela{n}", f"Cojinetes de biela {n}", "krForma", S,
           ("Par de medias lunas de metal blando.", "Dejan girar la biela sobre el cigüeñal.", "Van en la cabeza de la biela."), ["ciguenal"],
           args=[[["torno", "aluminio", [[2.12, -0.9], [2.28, -0.9], [2.28, 0.9], [2.12, 0.9], [2.12, -0.9]]]], {}, 1],
           pos=(round(-CARRERA * sin(d), 3), round(CARRERA * cos(d), 3), z), tipo="cojineteBiela", cantidad=4)
    armada(f"biela{n}", f"Biela {n}", "krBiela", S, ("Barra de acero con forma de I.", "Lleva la fuerza del pistón al cigüeñal.", "Va entre el pistón y su muñón."),
           [f"cojineteBiela{n}"], pos=p, giro=(0, 0, giro), tipo="biela", cantidad=4)
    armada(f"tapaBiela{n}", f"Tapa de biela {n}", "krTapaBiela", S, ("Media abrazadera de acero.", "Cierra la biela alrededor del muñón.", "Va por debajo de la biela."),
           [f"biela{n}"], pos=p, giro=(0, 0, giro), tipo="tapaBiela", sujeta="2 pernos cada una (8 en total)", cantidad=4)
    armada(f"piston{n}", f"Pistón {n}", "krPiston", S, ("Pistón de aluminio de 77 mm, con una cavidad en la corona para la inyección directa.", "Recibe la fuerza de la explosión.",
           f"Va en el cilindro {n}" + (", junto a la cadena." if n == 1 else ".")), [f"biela{n}"], pos=p, tipo="piston", cantidad=4)
    armada(f"pasador{n}", f"Pasador del pistón {n}", "krForma", S, ("Tubo de acero pulido.", "Une el pistón con la biela.", "Atraviesa el pistón."), [f"piston{n}"],
           args=[[["torno", "aceroPulido", [[0.5, -2.8], [0.88, -2.8], [0.88, 2.8], [0.5, 2.8], [0.5, -2.8]]]], {}, 1], pos=p, tipo="pasador", cantidad=4)
    for i, s in enumerate((1, -1)):
        armada(f"seguroPasador{n}{'ab'[i]}", f"Seguro del pasador {n} {'ab'[i]}", "krSeguroPasador", S, ("Aro abierto de acero.", "Impide que el pasador se salga y raye el cilindro.", "Va en una ranura del pistón."),
               [f"pasador{n}"], pos=(0, p[1], z + s * 2.95), tipo="seguroPasador", cantidad=8)
    armada(f"anillos{n}", f"Juego de anillos {n}", "krAnillos", S, ("Dos anillos de compresión y uno de aceite de tres partes.", "Sellan la cámara y raspan el aceite del cilindro.", "Van en las ranuras del pistón."),
           [f"piston{n}"], pos=p, tipo="anillos", cantidad=4)

# ---------- Culata ----------
S = "Culata"
INTERNAS = [f"{k}{n}" for n in range(1, 5) for k in ("piston", "anillos", "pasador", "boquilla")] + [f"seguroPasador{n}{c}" for n in range(1, 5) for c in "ab"] + ["insertoAgua1", "insertoAgua2"]
armada("junta", "Junta de culata", "krJuntaCulata", S, ("Lámina de acero de varias capas.", "Sella los cilindros, el agua y el aceite.", "Va entre el bloque y la culata."), ["bloque", *[f"piston{n}" for n in range(1, 5)]])
armada("culata", "Culata", "krCulata", S, ("Tapa de aluminio con cuatro válvulas por cilindro.", "Forma las cámaras donde se quema la mezcla.", "Va sobre el bloque."), ["junta"], tapa=["junta", *INTERNAS], sujeta="10 pernos")
for i, (x, z) in enumerate([(s * 6, z) for s in (-1, 1) for z in APOYOS]):
    armada(f"arandelaCulata{i + 1}", f"Arandela de culata {i + 1}", "krForma", S, ("Arandela de acero gruesa.", "Reparte la presión del perno sobre el aluminio.", "Va bajo la cabeza del perno."), ["culata"],
           args=[[["torno", "zinc", [[0.5, 0], [0.95, 0], [0.95, 0.25], [0.5, 0.25], [0.5, 0]], [0, 0, 0], "y"]], {}, 1], pos=(x, DECK + 1.55, z), cantidad=10, tipo="arandelaCulata")
    armada(f"pernoCulata{i + 1}", f"Perno de culata {i + 1}", "krPernoCulata", S, ("Perno largo.", "Aprieta la culata contra el bloque.", "Va por dentro de la culata."), [f"arandelaCulata{i + 1}"],
           pos=(x, DECK + 1.8 - 5.2, z), cantidad=10, tipo="pernoCulata")
S = "Válvulas"
for v, que, r in (("Adm", "admisión", 1.56), ("Esc", "escape", 1.3)):
    for i in range(8):
        z = Z[i // 2] + (-1.8 if i % 2 else 1.8)
        n, V = f"{v}{i + 1}", {"grupos": "motor", "marco": f"k{v}", "pos": (0, 0, round(z, 2))}
        cual = f"{que} {i + 1}"
        pieza(f"valvula{n}", f"Válvula de {cual}", "sfValvula", S,
              (f"Válvula de acero de {que}.", "Deja entrar aire." if v == "Adm" else "Deja salir los gases quemados.", f"Entra por debajo de la culata, en el cilindro {i // 2 + 1}."),
              ["culata"], args=(r, 5.4), cantidad=8, tipo=f"valvula{v}", **V)
        for cl, nom, dib, ap, inf in (
            ("asiento", "Asiento del resorte", "sfAsiento", "", ("Arandela de acero.", "Protege el aluminio de la culata del roce del resorte.", "Va al pie de la válvula.")),
            ("sello", "Sello de válvula", "sfSello", "asiento", ("Capuchón de hule.", "Impide que el aceite baje al cilindro.", "Va en la guía de la válvula.")),
            ("resorte", "Resorte de válvula", "sfResorte", "sello", ("Resorte de acero.", "Cierra la válvula.", "Va alrededor del vástago.")),
            ("platillo", "Platillo de válvula", "sfPlatillo", "resorte", ("Disco de acero.", "Une el resorte con la válvula.", "Va arriba del resorte.")),
            ("cunas", "Par de cuñas de válvula", "sfCunas", "platillo", ("Dos medias lunas cónicas.", "Traban el platillo en el vástago.", "Van en la punta de la válvula.")),
            ("taque", "Taqué", "sfTaque", "cunas", ("Vaso de acero que se elige según su espesor.", "Transmite el empuje de la leva a la válvula.", "Va entre la leva y la válvula."))):
            pieza(f"{cl}{n}", f"{nom} de {cual}", dib, S, inf, [f"{ap}{n}" if ap else "culata", f"valvula{n}"],
                  cantidad=8 if cl == "sello" else 16, tipo=cl if cl != "sello" else f"sello{v}", **V)
S = "Árboles de levas"
for v, x, que in (("Adm", LX, "admisión"), ("Esc", -LX, "escape")):
    armada(f"arbol{v}", f"Árbol de levas de {que}", "krArbolLevas", S, ("Eje de hierro con ocho levas" + (" y una más para la bomba de alta presión." if v == "Adm" else "."), f"Abre las válvulas de {que} en el momento justo.",
           f"Va sobre los taqués, del lado {'del radiador' if v == 'Adm' else 'de la cabina'}."), [f"taque{v}{i}" for i in range(1, 9)], args=(v == "Esc",),
           tapa=[f"{c}{v}{i}" for i in range(1, 9) for c in ("taque", "cunas", "platillo", "resorte", "sello", "asiento")])
    serie(f"puente{v}", f"Tapa de apoyo del árbol de {que}", "krPuenteLevas", S, ("Puente de aluminio.", "Sujeta el árbol de levas.", "Va atornillado a la culata, sobre cada cilindro."),
          [(x, LY, z) for z in Z], [f"arbol{v}"], args=(False,), sujeta="2 pernos cada una")
armada("puenteDoble", "Tapa de apoyo delantera", "krPuenteLevas", S, ("Puente doble de aluminio.", "Sujeta los dos árboles de levas junto a la cadena.", "Va en el extremo de la culata."), ["arbolAdm", "arbolEsc"], args=(True,), pos=(0, LY, 17.4), sujeta="4 pernos")

# ---------- Distribucion ----------
S = "Distribución"
armada("pinonCiguenal", "Piñón del cigüeñal", "krPinonCiguenal", S, ("Rueda dentada de acero.", "Mueve la cadena de distribución.", "Va en la punta derecha del cigüeñal."), ["ciguenal"])
for v, que in (("Adm", "admisión"), ("Esc", "escape")):
    armada(f"variador{v}", f"Variador de {que} (CVVT)", "krVariador", S, ("Piñón con cámaras de aceite por dentro.", "Adelanta o atrasa el árbol de levas para ahorrar gasolina y dar más fuerza.", "Va en la punta del árbol de levas."), [f"arbol{v}", "puenteDoble"], args=(v == "Esc",), sujeta="1 perno")
armada("guiaCadena", "Guía de la cadena", "krGuiaCadena", S, ("Riel con cara de plástico.", "Evita que la cadena vibre.", "Va del lado tirante de la cadena."), ["bloque", "culata"], args=(False,), sujeta="2 pernos")
armada("brazoCadena", "Brazo tensor de la cadena", "krGuiaCadena", S, ("Riel curvo que pivota arriba.", "Aprieta la cadena contra los piñones.", "Va del lado flojo de la cadena."), ["bloque", "culata"], args=(True,), sujeta="1 perno")
armada("cadena", "Cadena de distribución", "krCadena", S, ("Cadena de acero que trabaja con aceite.", "Sincroniza las válvulas con los pistones. No lleva correa que cambiar.", "Une el cigüeñal con los dos variadores."), ["pinonCiguenal", "variadorAdm", "variadorEsc", "guiaCadena"])
armada("tensorCadena", "Tensor hidráulico de la cadena", "krTensorCadena", S, ("Émbolo empujado por aceite.", "Mantiene tirante la cadena.", "Va contra el brazo tensor."), ["brazoCadena", "cadena"], sujeta="2 pernos")
S = "Lubricación"
armada("rotorInt", "Rotor interior de la bomba de aceite", "krRotor", S, ("Engrane de ocho lóbulos.", "Gira con el cigüeñal y empuja el aceite.", "Va dentro de la tapa de la distribución."), ["pinonCiguenal", "cadena"], args=(False,))
armada("rotorExt", "Rotor exterior de la bomba de aceite", "krRotor", S, ("Aro con nueve lóbulos.", "Forma con el interior las cámaras que mueven el aceite.", "Rodea al rotor interior."), ["rotorInt"], args=(True,))
armada("tapaDist", "Tapa de la distribución", "krTapaDistribucion", "Distribución", ("Tapa de aluminio con la bomba de aceite integrada.", "Protege la cadena, guarda el aceite y lo envía a presión.", "Va en el lado derecho del motor."),
       ["cadena", "tensorCadena", "rotorExt"], sujeta="13 pernos y sellador", tapa=["cadena", "tensorCadena", "brazoCadena", "guiaCadena", "pinonCiguenal", "variadorAdm", "variadorEsc", "rotorInt", "rotorExt"])
armada("retenDel", "Retén delantero del cigüeñal", "reten", S, ("Aro de hule con labio.", "Evita que el aceite salga hacia la correa.", "Va en la tapa de la distribución."), ["tapaDist"], args=(2.1, 1.5, 0.7), pos=(0, 0, 24.2))
for v, x in (("Adm", LX), ("Esc", -LX)):
    armada(f"valvulaAceite{v}", f"Válvula de control de aceite, {'admisión' if v == 'Adm' else 'escape'}", "krValvulaAceite", "Distribución", ("Válvula eléctrica de aceite.", "Dirige el aceite hacia el variador.", "Va en la culata, cerca de la cadena."), ["culata"],
           pos=(x * 2.05, DECK + 11.6, 15.4), giro=(0, 0, -16 if x > 0 else 16), sujeta="1 perno", grupos="motor", tipo="valvulaAceite", cantidad=2)
armada("carterAlto", "Cárter superior", "krCarterAlto", S, ("Marco de aluminio.", "Refuerza el bloque y une el motor con la caja.", "Va debajo del bloque."), [f"tapaApoyo{i}" for i in range(1, 6)] + ["tapaDist"], sujeta="11 pernos")
armada("colador", "Colador de aceite", "krColador", S, ("Tubo con malla metálica.", "Toma el aceite del fondo y detiene las partículas grandes.", "Va dentro del cárter."), ["carterAlto", "tapaDist"], sujeta="2 pernos")
armada("carterBajo", "Cárter inferior", "krCarterBajo", S, ("Bandeja de acero negra.", "Guarda el aceite del motor.", "Va hasta abajo."), ["carterAlto", "colador"],
       tapa=["colador", "arandelaEmpuje1", "arandelaEmpuje2"] + [f"{k}{i}" for i in range(1, 6) for k in ("tapaApoyo", "cojineteInf", "cojineteSup")] + [f"{k}{i}" for i in range(1, 5) for k in ("tapaBiela", "cojineteBiela", "biela")], sujeta="10 pernos y sellador")
simple("taponDrenaje", "Tapón de drenaje", [["y", "zinc", 1.3, 0.3], ["y", "zinc", 0.95, 0.9, [0, -0.6, 0], 0.95, 6]], S, ("Tornillo con empaque.", "Permite sacar el aceite usado.", "Va en el fondo del cárter."), ["carterBajo"], pos=(-3, -18.2, -9))
simple("adaptadorFiltro", "Adaptador del filtro", [["x", "aceroPulido", 1, 3], ["x", "zinc", 1.3, 0.6, [0, 0, 0], 1.3, 6]], S, ("Tubo con rosca.", "Une el filtro con el bloque.", "Va en el frente del bloque."), ["bloque"], pos=(10.6, 1, -9))
armada("filtroAceite", "Filtro de aceite", "krFiltroAceite", S, ("Cartucho con papel filtrante.", "Retiene la suciedad del aceite.", "Se enrosca al frente del motor."), ["adaptadorFiltro"], pos=(10.6, 1, -9))
simple("presostato", "Interruptor de presión de aceite", [["x", "zinc", 0.8, 1.4, [0, 0, 0], 0.8, 6], ["x", "negro", 0.9, 2, [1.6, 0, 0]]], S, ("Interruptor que se cierra sin presión.", "Enciende la luz roja de aceite.", "Va en el bloque, cerca del filtro."), ["bloque"], pos=(8.8, 5.4, -14.6))
armada("varillaAceite", "Varilla y tubo del nivel de aceite", "krVarillaAceite", S, ("Varilla flexible con marcas y anillo amarillo.", "Permite medir el aceite.", "Baja por el frente hasta el cárter."), ["carterAlto"], sujeta="1 perno")
armada("juntaTapa", "Junta de la tapa de válvulas", "krJuntaTapa", "Árboles de levas", ("Empaque de hule con los aros de las bujías.", "Evita fugas de aceite.", "Va entre la culata y la tapa."), ["puenteDoble", "culata"])
armada("tapaValvulas", "Tapa de válvulas", "krTapaValvulas", "Árboles de levas", ("Tapa ligera con diez pernos.", "Cubre los árboles de levas y guarda el aceite.", "Va arriba de la culata."), ["juntaTapa", "tapaDist"], sujeta="pernos en todo el borde",
       tapa=["arbolAdm", "arbolEsc", "puenteDoble", "juntaTapa"] + [f"puente{v}{i}" for v in ("Adm", "Esc") for i in range(1, 5)] + [f"{k}{i}" for i in range(1, 11) for k in ("pernoCulata", "arandelaCulata")])
armada("tapaAceite", "Tapón de llenado de aceite", "sfTapaAceite", "Árboles de levas", ("Tapa plástica con rosca.", "Cierra la boca por donde se agrega aceite.", "Va en la tapa de válvulas."), ["tapaValvulas"], pos=(-3.6, DECK + 13.4, 8.4))
simple("valvulaPcv", "Válvula PCV", [["y", "negro", 0.9, 2.2], ["y", "negro", 0.5, 2, [0, 1.8, 0]]], "Árboles de levas", ("Válvula de una vía.", "Devuelve a la admisión los vapores de aceite.", "Va en la tapa de válvulas."), ["tapaValvulas"], pos=(5, DECK + 13.4, -8.4))
for v, x in (("Adm", LX), ("Esc", -LX)):
    simple(f"sensorLevas{v}", f"Sensor del árbol de {'admisión' if v == 'Adm' else 'escape'}", [["z", "negro", 0.9, 2.6], ["caja", "negro", [3, 1.8, 1.4], [1, 0, -1], 0.4], ["perno", "acero", [2.7, 0, -0.6], "-z", 0.36]], "Árboles de levas",
           ("Sensor de efecto Hall.", "Dice a la computadora dónde está el árbol de levas.", "Va en la culata, del lado de la caja."), ["culata"], pos=(x, LY - 0.6, -20), sujeta="1 perno", tipo="sensorLevas", cantidad=2)

# ---------- Correa de accesorios ----------
S = "Accesorios"
ACC = {"bomba": (10.4, 10.8), "alternador": (21.5, 16.5), "aire": (18.5, -4.5), "tensor": (16.8, 6.6)}
armada("damper", "Polea del cigüeñal", "sfDamper", S, ("Polea acanalada con un aro de hule.", "Mueve los accesorios y absorbe las vibraciones de giro.", "Va en la punta del cigüeñal."), ["tapaDist", "retenDel"], sujeta="1 perno central")
armada("bombaAgua", "Bomba de agua", "krBombaAgua", S, ("Bomba con turbina.", "Hace circular el refrigerante.", "Va al frente del bloque."), ["bloque", "tapaDist"], pos=(*ACC["bomba"], 0), sujeta="5 pernos y una junta")
armada("poleaAgua", "Polea de la bomba de agua", "sfPoleaAcanalada", S, ("Polea de seis canales.", "Mueve la bomba con la correa.", "Va en el eje de la bomba."), ["bombaAgua"], args=(4.8,), pos=(*ACC["bomba"], 0), sujeta="4 pernos")
simple("soporteAlternador", "Soporte del alternador", [["perfil", "fundicionClara", [[7.4, 10], [14, 7], [24, 7], [24, 10], [14, 14], [8, 18]], 18.4, 20.2, 1, [[21.5, 8.6, 0.6]]]], S, ("Soporte de aluminio.", "Sujeta el alternador al motor.", "Va atornillado al bloque."), ["bloque"], sujeta="pernos")
armada("alternador", "Alternador", "sfAlternador", S, ("Generador de 12 voltios.", "Carga la batería y alimenta los equipos.", "Va al frente del motor."), ["soporteAlternador"], pos=(*ACC["alternador"], 0), sujeta="pernos pasantes")
armada("poleaAlternador", "Polea del alternador", "sfPoleaAcanalada", S, ("Polea de seis canales.", "Recibe el giro de la correa.", "Va en el eje del alternador."), ["alternador"], args=(3,), pos=(*ACC["alternador"], 0), sujeta="1 tuerca")
armada("compresorAire", "Compresor del aire acondicionado", "sfCompresorAire", S, ("Compresor con embrague magnético.", "Comprime el gas refrigerante.", "Va abajo, al frente del motor."), ["bloque"], pos=(*ACC["aire"], 0), sujeta="4 pernos")
armada("poleaCompresor", "Polea del compresor", "sfPoleaAcanalada", S, ("Polea de seis canales con rodamiento.", "Gira libre hasta que el embrague la conecta.", "Va en el compresor."), ["compresorAire"], args=(5.6,), pos=(*ACC["aire"], 0), sujeta="1 seguro")
simple("brazoTensorAcc", "Tensor automático de la correa", [["perfil", "fundicionClara", [[-1.8, -1.8], [1.8, -1.8], [-3, 5.4], [-7, 5]], 23.6, 25, 1], ["z", "fundicionClara", 2.4, 4, [-5, 4.4, 22.4]]], S, ("Brazo con resorte por dentro.", "Mantiene tirante la correa sin ajustes.", "Va entre el alternador y el compresor."), ["soporteAlternador"], pos=(*ACC["tensor"], 0), sujeta="1 perno")
armada("tensorAcc", "Polea tensora", "sfPoleaLisa", S, ("Polea lisa con rodamiento.", "Presiona el lomo de la correa.", "Va en el tensor."), ["brazoTensorAcc"], args=(3.2, 3), pos=(*ACC["tensor"], 25.4))
armada("correaAcc", "Correa de accesorios", "krCorrea", S, ("Correa acanalada de hule.", "Mueve el alternador, la bomba de agua y el aire acondicionado.", "Va por fuera, en el lado derecho."), ["damper", "poleaAlternador", "poleaAgua", "poleaCompresor", "tensorAcc"])

# ---------- Refrigeracion ----------
S = "Refrigeración del motor"
simple("salidaAgua", "Caja del termostato", [["caja", "fundicionClara", [9, 5, 2], [0, 0, 1], 0.6], ["z", "fundicionClara", 2.2, 4, [2, 0, -1]], ["tubo", "fundicionClara", [[-2, 0, 0], [-3, 1, -3], [-6, 2, -4]], 1.1], ["tubo", "fundicionClara", [[2, 0, -2], [4, 0, -4], [8, -1, -4.4]], 1.6]], S,
       ("Caja de aluminio con varias salidas.", "Reparte el agua entre el motor, la calefacción y el radiador.", "Va en el extremo de la culata, sobre la caja."), ["culata"], pos=(2, DECK + 3.4, -21.4), sujeta="pernos y una junta")
simple("termostato", "Termostato", [["z", "laton", 2, 0.3], ["z", "cobre", 0.8, 2.2, [0, 0, 0.8]], ["z", "acero", 1.4, 0.3, [0, 0, 1.6]]], S, ("Válvula con cera que se dilata con el calor.", "Abre el paso al radiador cuando el motor se calienta.", "Va dentro de su caja."), ["culata"], pos=(4, DECK + 3.4, -20.4))
simple("sensorTemp", "Sensor de temperatura", [["y", "laton", 0.7, 1, [0, 0, 0], 0.7, 6], ["y", "negro", 0.85, 1.8, [0, 1.4, 0]]], S, ("Resistencia que cambia con el calor.", "Informa la temperatura a la computadora y al tablero.", "Va en la caja del termostato."), ["salidaAgua"], pos=(0.4, DECK + 6.3, -21))

# ---------- Admision y combustible ----------
S = "Admisión y combustible"
H0 = DECK + 0.1
armada("juntaAdm", "Junta de admisión", "krJuntaMultiple", S, ("Junta con cuatro ventanas.", "Evita entradas de aire.", "Va entre la culata y el múltiple."), ["culata"], args=(2.8, 5.2, 4.8, 0), pos=(8.5, H0 + 5.6, 0))
for n, z in enumerate(Z, 1):
    armada(f"inyector{n}", f"Inyector {n}", "krInyector", S, ("Válvula eléctrica de alta presión.", "Rocía la gasolina directo dentro del cilindro: eso significa GDI.", f"Entra por un lado de la culata, en el cilindro {n}."), ["culata"], pos=(9.8, H0 + 3.2, z), cantidad=4, tipo="inyector")
    simple(f"clipInyector{n}", f"Seguro del inyector {n}", [["tubo", "acero", [[0, 0, -1], [0.8, 0.6, -0.9], [0.8, 0.6, 0.9], [0, 0, 1]], 0.1]], S, ("Grapa de alambre.", "Traba el inyector en el riel.", "Va en la punta del inyector."), [f"inyector{n}"], pos=(11.4, H0 + 4, z), tipo="clipInyector", cantidad=4)
armada("rielInyectores", "Riel de inyectores", "krRielInyectores", S, ("Tubo de acero de pared gruesa.", "Reparte la gasolina a alta presión a los cuatro inyectores.", "Va al frente de la culata."), [f"inyector{n}" for n in range(1, 5)], sujeta="3 pernos")
simple("sensorRiel", "Sensor de presión de gasolina", [["z", "acero", 0.9, 1.4, [0, 0, 0], 0.9, 6], ["z", "negro", 0.9, 2.2, [0, 0, 1.6]]], S, ("Sensor de alta presión.", "Mide la presión en el riel.", "Va en la punta del riel."), ["rielInyectores"], pos=(12.8, H0 + 4.2, 16.6))
simple("taqueBomba", "Taqué de rodillo de la bomba", [["y", "aceroPulido", 1.35, 2.2], ["z", "aceroPulido", 0.7, 1, [0, -1.2, 0]]], S, ("Vaso con un rodillo.", "Pasa el movimiento de la leva a la bomba.", "Va sobre el árbol de admisión."), ["tapaValvulas", "arbolAdm"], pos=(LX, DECK + 11.8, -16.9))
armada("bombaAlta", "Bomba de gasolina de alta presión", "krBombaAlta", S, ("Bomba mecánica con válvula eléctrica.", "Sube la presión de la gasolina para inyectarla dentro del cilindro.", "Va sobre la culata, del lado de la caja."), ["taqueBomba"], pos=(LX, DECK + 13.9, -16.9), sujeta="2 pernos")
armada("tuboAlta", "Tubo de alta presión", "krTuboAlta", S, ("Tubo de acero con tuercas en las puntas.", "Lleva la gasolina de la bomba al riel.", "Va por el extremo del motor."), ["bombaAlta", "rielInyectores"], sujeta="2 tuercas")
armada("multipleAdm", "Múltiple de admisión", "krMultipleAdmision", S, ("Pieza de plástico con una cámara y cuatro conductos.", "Lleva el aire a cada cilindro.", "Va al frente del motor."), ["juntaAdm", "rielInyectores"], sujeta="pernos y tuercas", tapa=["juntaAdm"])
simple("actuadorVis", "Actuador de la admisión variable", [["z", "negro", 1.9, 3], ["caja", "negro", [3.4, 2, 2], [1.4, 0, 0.8], 0.4], ["z", "acero", 0.4, 2, [0, 0, -2]]], S, ("Motor pequeño.", "Mueve unas mariposas que cambian el recorrido del aire.", "Va en un extremo del múltiple."), ["multipleAdm"], pos=(15.4, H0 - 3.4, 18.6), sujeta="2 tornillos")
simple("sensorMap", "Sensor de presión del múltiple", [["caja", "negro", [3.6, 1.4, 2.2], [0, 0, 0], 0.4], ["y", "negro", 0.6, 1.4, [0, -1, 0]], ["perno", "acero", [-1.3, 0.7, 0], "+y", 0.28]], S, ("Sensor de presión y temperatura.", "Mide el aire que entra al motor.", "Va sobre el múltiple."), ["multipleAdm"], pos=(15.4, H0 + 1.2, 8.4), sujeta="1 tornillo")
simple("juntaAcelerador", "Junta del cuerpo de aceleración", [["torno", "naranja", [[2.7, 0], [3.1, 0], [3.1, 0.25], [2.7, 0.25], [2.7, 0]], [0, 0, 0], "y"]], S, ("Aro de hule.", "Evita entradas de aire.", "Va en la boca del múltiple."), ["multipleAdm"], pos=(14.6, H0 + 6.55, -20.4))
armada("acelerador", "Cuerpo de aceleración", "krAcelerador", S, ("Tubo de aluminio con una mariposa movida por un motor.", "Regula el aire que entra según el pedal, sin cable.", "Va en la boca del múltiple."), ["juntaAcelerador"], pos=(14.6, H0 + 6.8, -20.4), sujeta="4 pernos")
simple("valvulaPurga", "Válvula de purga", [["x", "negro", 1.3, 4], ["x", "negro", 0.5, 2, [2.8, 0, 0]], ["x", "negro", 0.5, 2, [-2.8, 0, 0]], ["caja", "negro", [1.8, 1.4, 1.6], [0, 1.6, 0], 0.3]], S, ("Válvula eléctrica.", "Deja que el motor queme los vapores guardados del tanque.", "Va junto al múltiple."), ["multipleAdm"], pos=(19.4, H0 + 8.6, -9))
simple("mangueraPcv", "Manguera de vapores de aceite", [["tubo", "hule", [[5, 15.9, -8.4], [8, 17.6, -9], [12, 14, -9.6], [15, 5, -10]], 0.7]], S, ("Manguera de hule.", "Lleva los vapores de la válvula PCV a la admisión.", "Cruza por encima del múltiple."), ["valvulaPcv", "multipleAdm"], pos=(0, DECK, 0))

# ---------- Encendido ----------
S = "Encendido"
for n, z in enumerate(Z, 1):
    armada(f"bujia{n}", f"Bujía {n}", "sfBujia", S, ("Electrodo con aislante de porcelana.", "Produce la chispa que enciende la mezcla.", f"Va al centro del cilindro {n}."), ["tapaValvulas"], pos=(0, DECK + 2.3, z), cantidad=4, tipo="bujia")
    armada(f"bobina{n}", f"Bobina de encendido {n}", "krBobina", S, ("Transformador montado sobre la bujía.", "Sube los 12 voltios a miles para producir la chispa.", f"Va sobre la bujía {n}."), [f"bujia{n}"], pos=(0, DECK + 14.4, z), cantidad=4, tipo="bobina", sujeta="1 perno")

# ---------- Escape ----------
S = "Escape del motor"
armada("juntaEsc", "Junta de escape", "krJuntaMultiple", S, ("Lámina de acero con cuatro ventanas.", "Sella los gases calientes.", "Va entre la culata y el múltiple."), ["culata"], args=(2.6, 4.4, 4.8, 1), pos=(-8.65, H0 + 3.4, 0))
armada("escape", "Múltiple de escape con catalizador", "krMultipleEscape", S, ("Cuatro tubos unidos a un convertidor catalítico, en una sola pieza.", "Junta los gases y los limpia apenas salen del motor.", "Va del lado de la cabina."), ["juntaEsc"], sujeta="9 tuercas", tapa=["juntaEsc"])
armada("escudo", "Protector de calor del escape", "krEscudo", S, ("Lámina estampada.", "Detiene el calor del catalizador.", "Cubre el múltiple."), ["escape"], sujeta="pernos")
for k, y, nom, uso in (("Del", -4.6, "delantero", "Mide el oxígeno de los gases para ajustar la gasolina."), ("Tras", -23.6, "trasero", "Comprueba que el catalizador esté limpiando los gases.")):
    simple(f"sensorOxigeno{k}", f"Sensor de oxígeno {nom}", [["z", "acero", 0.9, 3], ["z", "zinc", 1.1, 1, [0, 0, 0.6], 1.1, 6], ["z", "negro", 0.6, 2, [0, 0, 2.4]]], S, ("Sensor de cerámica con calefactor.", uso, "Va enroscado en el catalizador."), ["escape"], pos=(-14, H0 + 3.4 + y, 3.6 if k == "Del" else 4), sujeta="su propia rosca", tipo=f"sensorOxigeno{k}")

# ---------- Union con la caja ----------
S = "Unión con la caja"
armada("placaAdaptadora", "Placa adaptadora", "krPlacaAdaptadora", S, ("Lámina con dos guías.", "Tapa el espacio entre el motor y la caja.", "Va en la cara izquierda del bloque."), ["bloque", "retenTras"])
armada("volanteMotor", "Volante de inercia", "krVolanteMotor", S, ("Disco pesado de hierro con una corona de 127 dientes.", "Suaviza el giro y da la superficie donde aprieta el embrague.", "Va en el extremo izquierdo del cigüeñal."), ["ciguenal", "retenTras", "placaAdaptadora"], sujeta="6 pernos", tapa=[])
armada("arranque", "Motor de arranque", "sfArranque", S, ("Motor eléctrico con solenoide y piñón.", "Hace girar el motor para encenderlo.", "Va al frente, junto a la caja."), ["volanteMotor", "bloque"], pos=(13.8, 4.6, 0.6), sujeta="2 pernos")
armada("cubiertaMotor", "Cubierta del motor", "krCubierta", "Admisión y combustible", ("Cubierta plástica.", "Reduce el ruido y protege las bobinas.", "Va hasta arriba."), ["tapaValvulas", *[f"bobina{n}" for n in range(1, 5)]], sujeta="3 aisladores de hule")
