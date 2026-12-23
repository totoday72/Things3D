"""Motor V6 de 2.7 litros (familia Delta, G6BA): 2656 cc, 86.7 x 75 mm, 24 valvulas."""
from math import asin, cos, degrees, radians, sin, sqrt

from ._santafe import SANTAFE, forma, pieza, varias

M = {"grupos": "motor", "marco": "sMotor"}
DECK, PASO, CORRE = 21.4, 9.7, 1.05
CENTROS = (PASO, 0, -PASO)
# (cilindro, marco, z, angulo de su bancada, angulo de su muñon): encendido 1-2-3-4-5-6
CILINDROS = [(n + 1, "sTras" if n % 2 == 0 else "sDel", CENTROS[n // 2] + (CORRE if n % 2 == 0 else -CORRE),
              120 if n % 2 == 0 else 60, (120, 180, 0, 60, 240, 300)[n]) for n in range(6)]
BANCADAS = (("Del", "delantera", "sDel", 1), ("Tras", "trasera", "sTras", 0))


def armada(clave, nombre, dibujo, seccion, info, apoyos=(), **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, seccion, info, apoyos=(), **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


# ---------- Bloque y cigueñal ----------
S = "Bloque y cigüeñal"
armada("bloque", "Bloque de cilindros", "sfBloque", S,
       ("Bloque de aluminio en V a 60 grados, con camisas de hierro.", "Contiene los seis cilindros y sostiene el cigüeñal.",
        "Va atravesado en el frente del vehículo."), sujeta="8 pernos en las tapas de los apoyos")
varias("tapon", "Tapón de agua del bloque", [["y", "zinc", 1.7, 0.5], ["y", "zinc", 1.3, 0.2, [0, 0.2, 0]]], S,
       ("Disco de acero a presión.", "Cierra los huecos de fundición del bloque y protege si el agua se congela.", "Va en los costados del bloque."),
       [(13.2, 11.4, z) for z in (-10, 0, 10)] + [(-13.2, 11.4, z) for z in (-10, 0, 10)], ["bloque"],
       giros=[(0, 0, -30)] * 3 + [(0, 0, 30)] * 3, **M)
APOYOS = (15.6, 4.85, -4.85, -15.6)
varias("cojineteSup", "Cojinete superior de bancada", "sfCasquete", S,
       ("Media luna de metal blando.", "Deja girar el cigüeñal sobre una película de aceite.", "Va en el bloque."),
       [(0, 0, z) for z in APOYOS], ["bloque"], args=(3.35, 2.1, False), tapa=["ciguenal"], **M)
armada("ciguenal", "Cigüeñal", "sfCiguenal", S,
       ("Eje de hierro con seis muñones y contrapesos. Los muñones de cada par están girados 60 grados.",
        "Convierte el sube y baja de los pistones en giro.", "Va en el centro del bloque, sobre cuatro apoyos."),
       [f"cojineteSup{i}" for i in range(1, 5)])
varias("cojineteInf", "Cojinete inferior de bancada", "sfCasquete", S,
       ("Media luna de metal blando.", "Completa el apoyo del cigüeñal por debajo.", "Va en la tapa del apoyo."),
       [(0, 0, z) for z in APOYOS], ["ciguenal"], args=(3.35, 2.1, True), **M)
varias("arandelaEmpuje", "Arandela de empuje", [["torno", "laton", [[3.4, -0.1], [4.6, -0.1], [4.6, 0.1], [3.4, 0.1], [3.4, -0.1]]]], S,
       ("Anillo de metal blando.", "Impide que el cigüeñal se mueva a lo largo.", "Va a los lados del tercer apoyo."),
       [(0, 0, -3.7), (0, 0, -6)], ["ciguenal"], **M)
varias("tapaApoyo", "Tapa de apoyo del cigüeñal", "sfTapaApoyo", S,
       ("Puente de hierro.", "Sujeta el cigüeñal contra el bloque.", "Va debajo de cada apoyo."),
       [(0, 0, z) for z in APOYOS], lambda i: [f"cojineteInf{i + 1}"], sujeta="2 pernos cada una (8 en total)", **M)
armada("portaReten", "Porta retén trasero", "sfForma", S,
       ("Placa de aluminio.", "Sostiene el retén trasero del cigüeñal.", "Va en la cara de la caja de cambios."), ["ciguenal"],
       args=[[["perfil", "fundicionClara", [[-8.4, -7], [8.4, -7], [7.6, 5], [0, 8], [-7.6, 5]], -18.4, -17.5, 2, [[0, 0, 5.6]]]], {}, 1], sujeta="5 pernos")
armada("retenTras", "Retén trasero del cigüeñal", "reten", S,
       ("Aro de hule con labio y resorte.", "Evita que el aceite salga hacia la caja.", "Va dentro del porta retén."), ["portaReten"],
       args=(5.6, 4.6, 0.8), pos=(0, 0, -18.5))
simple("sensorDetonacion", "Sensor de detonación", [["y", "negro", 1.4, 1.6], ["caja", "negro", [3, 1.4, 1.6], [2, 0, 0], 0.3], ["perno", "acero", [0, 0.8, 0], "+y", 0.8]], S,
       ("Sensor piezoeléctrico.", "Detecta el golpeteo del motor para que la computadora corrija el encendido.", "Va en el valle del bloque."),
       ["bloque"], pos=(0, 14.4, 3), sujeta="1 perno")

# ---------- Pistones ----------
S = "Pistones y bielas"
for n, marco, z, banco, munon in CILINDROS:
    d = radians(munon - banco)
    # Posicion del pistón y giro de la biela, medidos en el marco de su bancada.
    alto = 3.75 * cos(d) + sqrt(14.6 ** 2 - (3.75 * sin(d)) ** 2)
    giro = round(-degrees(asin(3.75 * sin(d) / 14.6)), 3)
    B = {"grupos": "motor", "marco": marco, "cantidad": 6}
    p = (0, round(alto, 3), z)
    pieza(f"anillos{n}", f"Juego de anillos {n}", "sfAnillos", S,
          ("Dos anillos de compresión y uno de aceite de tres partes.", "Sellan la cámara y raspan el aceite del cilindro.", "Van en las ranuras del pistón."),
          [f"piston{n}"], pos=p, tipo="anillos", **B)
    pieza(f"piston{n}", f"Pistón {n}", "sfPiston", S,
          ("Pistón de aluminio de 86.7 mm.", "Recibe la fuerza de la explosión.", f"Va en el cilindro {n}, bancada {'trasera' if n % 2 else 'delantera'}."),
          [f"biela{n}"], pos=p, tipo="piston", tapa=(), **B)
    pieza(f"pasador{n}", f"Pasador del pistón {n}", "sfForma", S,
          ("Tubo de acero pulido.", "Une el pistón con la biela.", "Atraviesa el pistón."), [f"piston{n}"],
          args=[[["torno", "aceroPulido", [[0.55, -3.2], [1, -3.2], [1, 3.2], [0.55, 3.2], [0.55, -3.2]]]], {}, 1], pos=p, tipo="pasador", **B)
    pieza(f"cojineteBiela{n}", f"Cojinetes de biela {n}", "sfForma", S,
          ("Par de medias lunas de metal blando.", "Dejan girar la biela sobre el cigüeñal.", "Van en la cabeza de la biela."), ["ciguenal"],
          args=[[["torno", "aluminio", [[2.42, -0.95], [2.6, -0.95], [2.6, 0.95], [2.42, 0.95], [2.42, -0.95]]]], {}, 1],
          pos=(round(3.75 * sin(-d), 3), round(3.75 * cos(d), 3), z), tipo="cojineteBiela", **B)
    pieza(f"biela{n}", f"Biela {n}", "sfBiela", S,
          ("Barra de acero con forma de I.", "Lleva la fuerza del pistón al cigüeñal.", "Va entre el pistón y su muñón."), [f"cojineteBiela{n}"],
          pos=p, giro=(0, 0, giro), tipo="biela", **B)
    pieza(f"tapaBiela{n}", f"Tapa de biela {n}", "sfTapaBiela", S,
          ("Media abrazadera de acero.", "Cierra la biela alrededor del muñón.", "Va por debajo de la biela."), [f"biela{n}"],
          pos=p, giro=(0, 0, giro), tipo="tapaBiela", sujeta="2 tuercas cada una", **B)

# ---------- Lubricacion ----------
S = "Lubricación"
armada("bombaAceite", "Caja de la bomba de aceite", "sfBombaAceite", S,
       ("Tapa delantera de aluminio con la bomba integrada.", "Envía aceite a presión a todo el motor.", "Va al frente del bloque, alrededor del cigüeñal."),
       ["ciguenal"], sujeta="6 pernos")
armada("rotorInt", "Rotor interior de la bomba", "sfRotor", S, ("Engrane de ocho lóbulos.", "Gira con el cigüeñal y empuja el aceite.", "Va dentro de la caja de la bomba."), ["ciguenal"], args=(False,), tapa=())
armada("rotorExt", "Rotor exterior de la bomba", "sfRotor", S, ("Aro con nueve lóbulos.", "Forma con el interior las cámaras que mueven el aceite.", "Rodea al rotor interior."), ["rotorInt"], args=(True,))
simple("piston_alivio", "Émbolo de alivio", [["y", "aceroPulido", 0.8, 2.4]], S, ("Émbolo de acero.", "Abre un paso cuando la presión de aceite es muy alta.", "Va en la caja de la bomba."), ["bombaAceite"], pos=(-7.6, -4.6, 19))
simple("resorteAlivio", "Resorte de alivio", [["resorte", "oscuroMetal", 0.6, -1.4, 1.4, 6, 0.12]], S, ("Resorte calibrado.", "Fija la presión máxima del aceite.", "Va detrás del émbolo."), ["piston_alivio"], pos=(-7.6, -6.4, 19))
armada("retenDel", "Retén delantero del cigüeñal", "reten", S, ("Aro de hule con labio.", "Evita que el aceite salga hacia la correa.", "Va en la caja de la bomba."), ["bombaAceite"], args=(3.1, 2.1, 0.8), pos=(0, 0, 20.4))
armada("carterAlto", "Cárter superior", "sfCarterAlto", S, ("Marco de aluminio.", "Refuerza el bloque y une el motor con la caja.", "Va debajo del bloque."), [f"tapaApoyo{i}" for i in range(1, 5)] + ["bombaAceite"], sujeta="pernos en todo el borde")
armada("colador", "Colador de aceite", "sfColador", S, ("Tubo con malla metálica.", "Toma el aceite del fondo y detiene las partículas grandes.", "Va dentro del cárter."), ["carterAlto", "bombaAceite"], sujeta="2 pernos")
armada("carterBajo", "Cárter inferior", "sfCarterBajo", S, ("Bandeja de acero negra.", "Guarda el aceite del motor.", "Va hasta abajo."), ["carterAlto"], tapa=["colador"] + [f"tapaApoyo{i}" for i in range(1, 5)] + [f"tapaBiela{i}" for i in range(1, 7)] + [f"cojineteInf{i}" for i in range(1, 5)] + ["ciguenal"], sujeta="pernos en todo el borde")
simple("tapon_drenaje", "Tapón de drenaje", [["x", "zinc", 1.4, 0.3], ["x", "zinc", 1, 0.9, [0.6, 0, 0], 1, 6], ["x", "acero", 0.7, 1.4, [-0.7, 0, 0]]], S, ("Tornillo con empaque.", "Permite sacar el aceite usado.", "Va en el costado del cárter."), ["carterBajo"], pos=(10.4, -14.6, -4))
armada("filtroAceite", "Filtro de aceite", "sfFiltroAceite", S, ("Cartucho con papel filtrante.", "Retiene la suciedad del aceite.", "Se enrosca en la caja de la bomba."), ["bombaAceite"], pos=(16.6, -3.6, 18.4))
simple("presostato", "Interruptor de presión de aceite", [["x", "zinc", 0.9, 1.4, [0, 0, 0], 0.9, 6], ["x", "negro", 1, 2, [-1.6, 0, 0]]], S, ("Interruptor que se cierra sin presión.", "Enciende la luz roja de aceite.", "Va en la caja de la bomba."), ["bombaAceite"], pos=(-11.8, -3, 18.6))
armada("tuboNivel", "Varilla y tubo del nivel de aceite", "sfTuboAceite", S, ("Varilla flexible con marcas y anillo amarillo.", "Permite medir el aceite.", "Baja por el frente hasta el cárter."), ["carterAlto"], sujeta="1 perno")

# ---------- Culatas ----------
VALVULA = (("Adm", "admisión", 1.7, 8.1), ("Esc", "escape", 1.5, 8.1))
for suf, texto, marco, dele in BANCADAS:
    S = f"Culata {texto}"
    B = {"grupos": "motor", "marco": marco}
    D = bool(dele)
    cil = "2, 4 y 6" if dele else "1, 3 y 5"
    pist = [f"piston{n}" for n in ((2, 4, 6) if dele else (1, 3, 5))]
    pieza(f"junta{suf}", f"Junta de culata {texto}", "sfJuntaCulata", S,
          ("Lámina de acero de varias capas.", "Sella los cilindros, el agua y el aceite.", "Va entre el bloque y la culata."), ["bloque", *pist], args=(D,), cantidad=2, tapa=(), **B)
    pieza(f"culata{suf}", f"Culata {texto}", "sfCulata", S,
          (f"Tapa de aluminio de los cilindros {cil}, con cuatro válvulas por cilindro.", "Forma las cámaras donde se quema la mezcla.", "Va sobre su bancada."),
          [f"junta{suf}"], args=(D,), tapa=[f"junta{suf}", *pist] + [f"{k}{n}" for n in ((2, 4, 6) if dele else (1, 3, 5)) for k in ("anillos", "pasador")], sujeta="8 pernos", **B)
    for i, (x, z) in enumerate([(s * 5.4, z) for s in (-1, 1) for z in (-14.4, -4.4, 5.6, 15.4)]):
        pieza(f"pernoCulata{suf}{i + 1}", f"Perno de culata {texto} {i + 1}", "sfPernoCulata", S,
              ("Perno largo con arandela.", "Aprieta la culata contra el bloque.", "Va por dentro de la culata."), [f"culata{suf}"], pos=(x, 19.6, z), cantidad=16, tipo="pernoCulata", **B)
    for k, (v, que, r, _) in enumerate(VALVULA):
        mv = f"{marco}{v}"
        for i in range(6):
            z = CENTROS[i // 2] + (-CORRE if dele else CORRE) + (-1.9 if i % 2 else 1.9)
            n, V = f"{suf}{v}{i + 1}", {"grupos": "motor", "marco": mv, "pos": (0, 0, z)}
            cual = f"{que} {i + 1}, culata {texto}"
            pieza(f"valvula{n}", f"Válvula de {cual}", "sfValvula", S,
                  (f"Válvula de acero de {que}.", "Deja entrar aire y combustible." if k == 0 else "Deja salir los gases quemados.", "Entra por debajo de la culata."),
                  [f"culata{suf}"], args=(r, 5.4), cantidad=12, tipo=f"valvula{v}", **V)
            for cl, nom, dib, ap, inf in (
                ("asiento", "Asiento del resorte", "sfAsiento", "culata", ("Arandela de acero.", "Protege el aluminio de la culata del roce del resorte.", "Va al pie de la válvula.")),
                ("sello", "Sello de válvula", "sfSello", "asiento", ("Capuchón de hule verde.", "Impide que el aceite baje al cilindro.", "Va en la guía de la válvula.")),
                ("resorte", "Resorte de válvula", "sfResorte", "sello", ("Resorte de acero.", "Cierra la válvula.", "Va alrededor del vástago.")),
                ("platillo", "Platillo de válvula", "sfPlatillo", "resorte", ("Disco de acero.", "Une el resorte con la válvula.", "Va arriba del resorte.")),
                ("cunas", "Par de cuñas de válvula", "sfCunas", "platillo", ("Dos medias lunas cónicas.", "Traban el platillo en el vástago.", "Van en la punta de la válvula.")),
                ("taque", "Taqué hidráulico", "sfTaque", "cunas", ("Cilindro con aceite a presión en su interior.", "Transmite el empuje de la leva y quita el juego solo.", "Va entre la leva y la válvula."))):
                pieza(f"{cl}{n}", f"{nom} de {cual}", dib, S, inf, [f"{ap}{suf}" if ap == "culata" else f"{ap}{n}", f"valvula{n}"],
                      cantidad=24, tipo=cl, **V)
    for esc in (False, True):
        e = "Esc" if esc else "Adm"
        taques = [f"{c}{suf}{e}{i}" for i in range(1, 7) for c in ("taque", "cunas", "platillo", "resorte", "sello", "asiento")]
        pieza(f"arbol{e}{suf}", f"Árbol de levas de {'escape' if esc else 'admisión'} {'delantero' if dele else 'trasero'}", "sfArbolLevas", S,
              ("Eje de hierro con seis levas.", "Abre las válvulas en el momento justo." + (" Lo mueve la cadena." if esc else " Lo mueve la correa."),
               "Va sobre los taqués."), [f"taque{suf}{e}{i}" for i in range(1, 7)], args=(D, esc), tapa=taques, **B)
    pieza(f"puentes{suf}", f"Puentes de los árboles de levas, culata {texto}", "sfPuentesLevas", S,
          ("Ocho puentes de aluminio.", "Sujetan los dos árboles de levas.", "Van atornillados a la culata."), [f"arbolAdm{suf}", f"arbolEsc{suf}"], args=(D,), sujeta="2 pernos cada uno", **B)
    pieza(f"cadena{suf}", f"Cadena de los árboles de levas {'delanteros' if dele else 'traseros'}", "sfCadenaLevas", S,
          ("Cadena corta de rodillos.", "Pasa el giro del árbol de admisión al de escape.", "Va en el extremo de la caja de cambios."), [f"arbolAdm{suf}", f"arbolEsc{suf}"], cantidad=2, tipo="cadenaLevas", **B)
    pieza(f"tensorCadena{suf}", f"Tensor de la cadena {'delantera' if dele else 'trasera'}", "sfTensorCadena", S,
          ("Tensor hidráulico con dos patines.", "Mantiene tirante la cadena.", "Va entre los dos árboles de levas."), [f"cadena{suf}"], cantidad=2, tipo="tensorCadena", **B)
    pieza(f"juntaTapa{suf}", f"Junta de la tapa de válvulas {texto}", "sfJuntaTapa", S,
          ("Empaque de hule con los aros de las bujías.", "Evita fugas de aceite.", "Va entre la culata y la tapa."), [f"puentes{suf}", f"culata{suf}"], args=(D,), **B)
    pieza(f"tapa{suf}", f"Tapa de válvulas {texto}", "sfTapaCulata", S,
          ("Tapa ligera con ocho pernos.", "Cubre los árboles de levas y guarda el aceite.", "Va arriba de la culata."), [f"juntaTapa{suf}"], args=(D,),
          tapa=[f"{c}{suf}" for c in ("arbolAdm", "arbolEsc", "puentes", "cadena", "tensorCadena", "juntaTapa")] + [f"pernoCulata{suf}{i}" for i in range(1, 9)], sujeta="8 pernos", **B)
pieza("tapaAceite", "Tapón de llenado de aceite", "sfTapaAceite", "Culata delantera", ("Tapa plástica con rosca.", "Cierra la boca por donde se agrega aceite.", "Va en la tapa de válvulas delantera."),
      ["tapaDel"], pos=(3.6, 35.6, 4.2), grupos="motor", marco="sDel")
forma("valvulaPcv", "Válvula PCV", [["y", "negro", 1, 2.4], ["y", "negro", 0.6, 2.4, [0, 2, 0]], ["aro", "hule", 1.1, 0.25, [0, -1, 0], "y"]], "Culata trasera",
      ("Válvula de una vía.", "Devuelve a la admisión los vapores de aceite.", "Va en la tapa de válvulas trasera."), ["tapaTras"], grupos="motor", marco="sTras", pos=(-3.6, 36, -8))

# ---------- Distribucion ----------
S = "Distribución"
simple("pinonCiguenal", "Piñón del cigüeñal", [["engrane", "hierro", 24, 2.55, 20.6, 22.8, 1.55, 0.3], ["torno", "hierro", [[2.1, 20.2], [3.3, 20.2], [3.3, 20.4], [2.1, 20.4], [2.1, 20.2]]]], S,
       ("Rueda dentada de 24 dientes.", "Mueve la correa de distribución.", "Va en la punta derecha del cigüeñal."), ["bombaAceite", "retenDel"])
armada("bombaAgua", "Bomba de agua", "sfBombaAgua", S, ("Bomba con turbina y polea.", "Hace circular el refrigerante.", "Va al frente del bloque. La mueve el lomo de la correa."), ["bloque"], sujeta="pernos y una junta")
for suf, texto, marco, dele in BANCADAS:
    armada(f"poleaLeva{suf}", f"Polea de levas {texto}", "sfPoleaLeva", S, ("Rueda dentada de 48 dientes.", "Gira a la mitad de vueltas que el cigüeñal y mueve el árbol de admisión.", "Va en la punta del árbol de levas."),
           [f"arbolAdm{suf}"], args=(bool(dele),), cantidad=2, sujeta="1 perno")
armada("brazoTensor", "Brazo del tensor", "sfForma", S, ("Brazo de acero.", "Lleva la polea tensora.", "Pivota en el bloque."), ["bloque"],
       args=[[["perfil", "zinc", [[-3, -1.6], [7, -1.6], [7, 1.6], [-3, 1.6]], 19.4, 20.2, 1.2, [[0, 0, 0.6]]], ["perno", "zinc", [5.6, 0, 20.2], "+z", 0.7]], {}, 1], pos=(-7.2, 9, 0), giro=(0, 0, -60), sujeta="1 perno")
armada("poleaTensora", "Polea tensora", "sfPoleaLisa", S, ("Polea lisa con rodamiento.", "Mantiene la tensión de la correa.", "Va en el brazo del tensor."), ["brazoTensor"], args=(2.9,), pos=(-7.2, 9, 20.3))
simple("tensorAuto", "Tensor automático", [["y", "fundicionClara", 1.6, 6], ["y", "aceroPulido", 0.5, 2.4, [0, 4, 0]], ["caja", "fundicionClara", [5, 2, 1.6], [0, -1, 0], 0.4]], S,
       ("Cilindro hidráulico.", "Empuja el brazo para compensar el desgaste de la correa.", "Va junto al brazo del tensor."), ["brazoTensor"], pos=(-9.8, 1.4, 21), sujeta="2 pernos")
armada("poleaLoca", "Polea guía", "sfPoleaLisa", S, ("Polea lisa con rodamiento.", "Guía la correa hacia la leva delantera.", "Va en el bloque."), ["bloque"], args=(2.9,), pos=(7.6, 8.2, 20.3))
armada("correaDist", "Correa de distribución", "sfCorreaDistribucion", S,
       ("Correa dentada de hule reforzado.", "Sincroniza las válvulas con los pistones. Si se rompe, el motor se detiene.",
        "Une el cigüeñal con las dos poleas de levas."), ["pinonCiguenal", "poleaLevaDel", "poleaLevaTras", "bombaAgua", "poleaTensora", "poleaLoca"])
for i, (clave, nombre) in enumerate((("tapaDistBaja", "Cubierta inferior de la distribución"), ("tapaDistDel", "Cubierta superior delantera"), ("tapaDistTras", "Cubierta superior trasera"))):
    armada(clave, nombre, "sfTapaDistribucion", S, ("Cubierta plástica.", "Protege la correa del polvo, el agua y el aceite.", "Va en el lado derecho del motor."),
           ["correaDist"], args=(i,), sujeta="pernos", tapa=[["correaDist", "pinonCiguenal", "bombaAgua", "poleaTensora", "poleaLoca", "brazoTensor", "tensorAuto"], ["poleaLevaDel"], ["poleaLevaTras"]][i])
simple("sensorCiguenal", "Sensor de posición del cigüeñal", [["caja", "negro", [2.4, 3, 1.6], [0, 0, 0], 0.4], ["z", "negro", 0.8, 2, [0, 0, -1]], ["perno", "acero", [2, 0, 0], "+z", 0.4]], S,
       ("Sensor magnético.", "Dice a la computadora la posición y la velocidad del motor.", "Va junto al piñón del cigüeñal."), ["bombaAceite"], pos=(6.2, 1, 21), sujeta="1 perno")
pieza("sensorLevas", "Sensor de posición de levas", "sfForma", S, ("Sensor de efecto Hall.", "Dice qué cilindro está en compresión.", "Va en la culata trasera."), ["culataTras"],
      args=[[["z", "negro", 1, 3], ["caja", "negro", [3.4, 2, 1.6], [1, 0, -1], 0.4], ["perno", "acero", [3, 0, -0.6], "-z", 0.4]], {}, 1], pos=(-3.6, 29, -18.6), grupos="motor", marco="sTras", sujeta="1 perno")

# ---------- Correa de accesorios ----------
S = "Accesorios"
armada("damper", "Polea del cigüeñal", "sfDamper", S, ("Polea acanalada con un aro de hule.", "Mueve los accesorios y absorbe las vibraciones de giro.", "Va en la punta del cigüeñal."), ["tapaDistBaja"], sujeta="1 perno central")
simple("soporteAlternador", "Soporte del alternador", [["perfil", "fundicionClara", [[10, 6], [19, 4], [21, 6.4], [13, 16], [10, 14]], 18.6, 20.4, 1, [[19, 5.6, 0.6]]]], S, ("Soporte de aluminio.", "Sujeta el alternador al motor.", "Va atornillado al bloque."), ["bloque"], sujeta="pernos")
ACC = {"alternador": (19.6, 12.4), "bombaDir": (-17.4, 15.6), "aire": (15.6, -6.6), "tensor": (12.4, 5), "loca": (-9.4, 7)}
armada("alternador", "Alternador", "sfAlternador", S, ("Generador de 12 voltios y 120 amperios.", "Carga la batería y alimenta los equipos.", "Va al frente del motor."), ["soporteAlternador"], pos=(*ACC["alternador"], 0), sujeta="2 pernos")
armada("poleaAlternador", "Polea del alternador", "sfPoleaAcanalada", S, ("Polea de seis canales.", "Recibe el giro de la correa.", "Va en el eje del alternador."), ["alternador"], args=(3,), pos=(*ACC["alternador"], 0), sujeta="1 tuerca")
armada("bombaDireccion", "Bomba de la dirección", "sfBombaDireccion", S, ("Bomba hidráulica de paletas.", "Da presión al aceite que suaviza el volante.", "Va atrás, arriba del motor."), ["culataTras"], pos=(*ACC["bombaDir"], 0), sujeta="pernos")
armada("poleaDireccion", "Polea de la bomba de dirección", "sfPoleaAcanalada", S, ("Polea de seis canales.", "Mueve la bomba.", "Va en el eje de la bomba."), ["bombaDireccion"], args=(5.8,), pos=(*ACC["bombaDir"], 0), sujeta="1 tuerca")
armada("compresorAire", "Compresor del aire acondicionado", "sfCompresorAire", S, ("Compresor con embrague magnético.", "Comprime el gas refrigerante.", "Va abajo, al frente del motor."), ["bloque"], pos=(*ACC["aire"], 0), sujeta="4 pernos")
armada("poleaCompresor", "Polea del compresor", "sfPoleaAcanalada", S, ("Polea de seis canales con rodamiento.", "Gira libre hasta que el embrague la conecta.", "Va en el compresor."), ["compresorAire"], args=(5.6,), pos=(*ACC["aire"], 0), sujeta="1 seguro")
armada("tensorAcc", "Tensor de la correa de accesorios", "sfPoleaLisa", S, ("Polea lisa con ajuste.", "Mantiene tirante la correa.", "Va entre el alternador y el compresor."), ["soporteAlternador"], args=(3.2, 3), pos=(*ACC["tensor"], 25.4))
armada("locaAcc", "Polea guía de accesorios", "sfPoleaLisa", S, ("Polea lisa.", "Guía la correa.", "Va del lado de la bomba de dirección."), ["tapaDistBaja"], args=(3.4, 3), pos=(*ACC["loca"], 25.4))
armada("correaAcc", "Correa de accesorios", "sfCorreaAccesorios", S, ("Correa acanalada.", "Mueve el alternador, la bomba de dirección y el aire acondicionado.", "Va por fuera, en el lado derecho."),
       ["damper", "poleaAlternador", "poleaDireccion", "poleaCompresor", "tensorAcc", "locaAcc"])

# ---------- Refrigeracion ----------
S = "Refrigeración del motor"
simple("salidaAgua", "Caja del termostato", [["z", "fundicionClara", 2.6, 5, [0, 0, -1]], ["tubo", "fundicionClara", [[0, 0, -2], [3, 1, -3], [7, 1.6, -3]], 1.7], ["caja", "fundicionClara", [9, 3.4, 1.4], [0, 0, 1.6], 0.5]], S,
       ("Caja de aluminio.", "Reparte el agua entre el motor y el radiador.", "Va en el extremo de la caja de cambios."), ["culataDel", "culataTras"], pos=(0, 25, -20), sujeta="pernos y una junta")
simple("termostato", "Termostato", [["z", "laton", 2.3, 0.3], ["z", "cobre", 0.9, 2.4, [0, 0, 0.8]], ["z", "acero", 1.5, 0.3, [0, 0, 1.6]]], S,
       ("Válvula con cera que se dilata con el calor.", "Abre el paso al radiador cuando el motor se calienta.", "Va dentro de su caja."), ["culataDel"], pos=(0, 25, -17.6))
simple("sensorTemp", "Sensor de temperatura", [["y", "laton", 0.8, 1, [0, 0, 0], 0.8, 6], ["y", "negro", 0.9, 2, [0, 1.5, 0]]], S,
       ("Resistencia que cambia con el calor.", "Informa la temperatura a la computadora y al tablero.", "Va en la caja del termostato."), ["salidaAgua"], pos=(-1, 28, -21))

# ---------- Admision ----------
S = "Admisión y combustible"
for suf, texto, marco, dele in BANCADAS:
    armada(f"juntaAdm{suf}", f"Junta de admisión {texto}", "sfJuntaAdmision", S, ("Junta metálica con tres ventanas.", "Evita entradas de aire.", "Va entre la culata y el múltiple."), [f"culata{suf}"], args=(bool(dele),), cantidad=2)
armada("multipleBajo", "Múltiple de admisión inferior", "sfMultipleBajo", S, ("Seis conductos de aluminio.", "Lleva el aire a cada cilindro.", "Va en el valle de la V."), ["juntaAdmDel", "juntaAdmTras"], sujeta="8 tuercas y pernos", tapa=["sensorDetonacion", "juntaAdmDel", "juntaAdmTras"])
for n, marco, z, *_ in CILINDROS:
    armada(f"inyector{n}", f"Inyector {n}", "sfInyector", S, ("Válvula eléctrica muy fina con dos anillos O.", "Rocía la gasolina en la admisión.", f"Apunta al cilindro {n}."), ["multipleBajo"], args=(n % 2 == 0,), pos=(0, 0, z), cantidad=6)
armada("rielInyectores", "Riel de inyectores", "sfRielInyectores", S, ("Tubo de aluminio.", "Reparte la gasolina a los seis inyectores.", "Va a los dos lados del múltiple."), [f"inyector{n}" for n in range(1, 7)], sujeta="4 pernos")
simple("juntaPlenum", "Junta de la cámara de admisión", [["placa", "junta", [[-9.3, -16.5], [9.3, -16.5], [9.3, 16.5], [-9.3, 16.5]], 37.22, 37.38, 1.4, [[s * 5, z, 2.2] for s, b in ((1, -CORRE), (-1, CORRE)) for z in (PASO + b, b, -PASO + b)], 0]], S,
       ("Lámina con seis huecos.", "Sella la unión de las dos partes del múltiple.", "Va sobre el múltiple inferior."), ["multipleBajo"])
armada("plenum", "Cámara de admisión", "sfPlenum", S, ("Cámara de aluminio con conductos largos y geometría variable.", "Almacena aire y ajusta su recorrido según las vueltas del motor.", "Va arriba del motor."),
       ["juntaPlenum", "rielInyectores"], sujeta="6 pernos", tapa=["juntaPlenum"])
simple("motorVis", "Actuador de la admisión variable", [["z", "negro", 2.4, 2.4], ["z", "zinc", 2.5, 0.4, [0, 0, 0.6]], ["tubo", "acero", [[0, 0, -1], [2, 1, -2], [5, 1, -2]], 0.25]], S,
       ("Cápsula de vacío.", "Mueve las mariposas que cambian el largo de los conductos.", "Va en la cámara de admisión."), ["plenum"], pos=(-6, 42.6, 18.6))
armada("acelerador", "Cuerpo de aceleración", "sfAcelerador", S, ("Tubo de aluminio con una mariposa.", "Regula el aire que entra según el pedal.", "Va en la entrada de la cámara de admisión."), ["plenum"], pos=(-17.6, 40.6, -21.4), sujeta="4 pernos y una junta")
simple("sensorTps", "Sensor de posición del acelerador", [["caja", "negro", [3.6, 1.6, 4], [0, 0, 0], 0.5], ["caja", "negro", [2, 1.4, 2], [2.4, 0, 0], 0.3]], S, ("Potenciómetro.", "Dice cuánto está pisado el acelerador.", "Va al pie del eje de la mariposa."), ["acelerador"], pos=(-17.6, 33.8, -24.4), sujeta="2 tornillos")
simple("valvulaRalenti", "Válvula de marcha mínima", [["x", "negro", 1.7, 5], ["caja", "aluminio", [2, 4, 4.4], [-3, 0, 0], 0.5], ["caja", "negro", [2, 1.6, 2.4], [1, 1.8, 0], 0.3]], S, ("Válvula eléctrica de aire.", "Mantiene el motor estable cuando no se acelera.", "Va junto al cuerpo de aceleración."), ["acelerador"], pos=(-10.4, 41, -25), sujeta="2 pernos")
armada("tapaMotor", "Cubierta del motor", "sfTapaMotor", S, ("Cubierta plástica con el nombre del motor.", "Reduce el ruido y protege las bobinas.", "Va hasta arriba."), ["plenum", "tapaDel"], sujeta="pernos y ojales de hule")

# ---------- Encendido ----------
S = "Encendido"
for n, marco, z, *_ in CILINDROS:
    pieza(f"bujia{n}", f"Bujía {n}", "sfBujia", S, ("Electrodo con aislante de porcelana.", "Produce la chispa que enciende la mezcla.", f"Va al centro del cilindro {n}."), [f"tapa{'Tras' if n % 2 else 'Del'}"],
          pos=(0, 23.8, z), grupos="motor", marco=marco, cantidad=6, tipo="bujia")
for n in (2, 4, 6):
    z = CILINDROS[n - 1][2]
    pieza(f"bobina{n}", f"Bobina de encendido {n // 2}", "sfBobina", S, ("Transformador con dos salidas: una directa y otra por cable.", "Sube los 12 voltios a miles para producir la chispa en dos cilindros a la vez.",
          f"Va sobre la bujía {n} y alimenta también la {n + 3 if n < 4 else (1 if n == 4 else 3)}."), [f"bujia{n}"], pos=(0, 37.4, z), grupos="motor", marco="sDel", cantidad=3, tipo="bobina", sujeta="2 pernos")
c, s = cos(radians(30)), sin(radians(30))
for i, (b, n) in enumerate(((2, 5), (4, 1), (6, 3))):
    zb, zn = CILINDROS[b - 1][2] + 1.6, CILINDROS[n - 1][2]
    def en(x, y, z, a=-1):  # del marco de la bancada al vehículo
        t = radians(30 * a)
        return [round(150 + x * cos(t) - y * sin(t), 2), round(48 + x * sin(t) + y * cos(t), 2), round(20 + z, 2)]
    SANTAFE.cable(f"cableBujia{n}", f"Cable de la bujía {n}", "control", S,
                  [en(-5.4, 40.4, zb), en(-8, 41, (zb + zn) / 2 - 1.5), [150 - 4, 96.4, 20 + (zb + zn) / 2 - 2], en(6, 41.6, zn, 1), en(0, 40, zn, 1), en(0, 30, zn, 1)],
                  ("Cable grueso con aislante de silicona.", f"Lleva la chispa de una bobina a la bujía {n}.", "Cruza por encima del motor hacia la bancada trasera."),
                  [f"bobina{b}", f"bujia{n}", "plenum"], "motor", rollo=(13, 2.6, 11))

# ---------- Escape y union con la caja ----------
S = "Escape del motor"
for suf, texto, marco, dele in BANCADAS:
    D = bool(dele)
    armada(f"juntaEsc{suf}", f"Junta de escape {texto}", "sfJuntaEscape", S, ("Lámina de acero con tres ventanas.", "Sella los gases calientes.", "Va entre la culata y el múltiple."), [f"culata{suf}"], args=(D,), cantidad=2)
    armada(f"escape{suf}", f"Múltiple de escape {'delantero' if dele else 'trasero'}", "sfMultipleEscape", S, ("Tres tubos de hierro que se unen en uno.", "Recoge los gases de los cilindros.", f"Va en el lado {'del radiador' if dele else 'de la cabina'}."), [f"juntaEsc{suf}"], args=(D,), sujeta="tuercas y espárragos")
    armada(f"escudo{suf}", f"Escudo térmico {'delantero' if dele else 'trasero'}", "sfEscudo", S, ("Lámina estampada.", "Detiene el calor del escape.", "Cubre el múltiple."), [f"escape{suf}"], args=(D,), sujeta="pernos")
S = "Unión con la caja"
armada("placaFlexible", "Placa flexible", "sfPlacaFlexible", S, ("Disco delgado de acero con corona dentada.", "Une el cigüeñal con el convertidor de la caja y recibe al motor de arranque.", "Va en el extremo izquierdo del cigüeñal."), ["ciguenal", "retenTras"], sujeta="8 pernos")
armada("arranque", "Motor de arranque", "sfArranque", S, ("Motor eléctrico con solenoide y piñón.", "Hace girar el motor para encenderlo.", "Va al frente, junto a la caja."), ["placaFlexible", "bloque"], pos=(15.4, 1.2, 0), sujeta="2 pernos")
