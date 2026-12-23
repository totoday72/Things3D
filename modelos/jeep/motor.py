"""Motor Pentastar V6 de 3.6 litros: 3604 cc, 96 x 83 mm, 24 valvulas, distribucion variable."""
from math import asin, cos, degrees, radians, sin, sqrt

from ._jeep import del_motor, cable, forma, pieza, varias

M = {"grupos": "motor", "marco": "jMotor"}
PASO, CORRE, C, L = 10.6, 1.15, 4.15, 15.65
CENTROS = (PASO, 0, -PASO)
# (cilindro, bancada, z, angulo de su bancada, angulo de su muñon): encendido 1-2-3-4-5-6
CILINDROS = [(n + 1, "Der" if n % 2 == 0 else "Izq", CENTROS[n // 2] + (CORRE if n % 2 == 0 else -CORRE),
              120 if n % 2 == 0 else 60, (120, 180, 0, 60, 240, 300)[n]) for n in range(6)]
BANCADAS = (("Der", "derecha", "jDer", False), ("Izq", "izquierda", "jIzq", True))


def armada(clave, nombre, dibujo, seccion, info, apoyos=(), **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, seccion, info, apoyos=(), **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


def anillo(re, ri, z0, z1):
    return [[ri, z0], [re, z0], [re, z1], [ri, z1], [ri, z0]]


# ---------- Bloque y cigueñal ----------
S = "Bloque y cigüeñal"
armada("bloque", "Bloque de cilindros", "jpBloque", S,
       ("Bloque de aluminio en V a 60 grados, con camisas de hierro.", "Contiene los seis cilindros y sostiene el cigüeñal.",
        "Va a lo largo, detrás del radiador."), sujeta="los pernos de las tapas de bancada")
varias("tapon", "Tapón de agua del bloque", [["y", "zinc", 1.7, 0.5], ["y", "zinc", 1.3, 0.2, [0, 0.2, 0]]], S,
       ("Disco de acero a presión.", "Cierra los huecos de fundición del bloque.", "Va en los costados del bloque."),
       [(s * 13.6, 12, z) for s in (1, -1) for z in (-11, 0, 11)], ["bloque"], giros=[(0, 0, -30)] * 3 + [(0, 0, 30)] * 3, **M)
varias("jet", "Surtidor de enfriamiento del pistón", "jpJet", S,
       ("Boquilla pequeña con válvula.", "Rocía aceite debajo de los pistones para enfriarlos.", "Va dentro del bloque, bajo los cilindros."),
       [(1.4, 6.4, z) for z in (PASO, 0, -PASO)], ["bloque"], numero=15, sujeta="1 perno cada uno (3 en total)", **M)
APOYOS = (17.2, 5.3, -5.3, -17.2)
varias("cojineteSup", "Cojinete superior de bancada", "sfCasquete", S,
       ("Media luna de metal blando.", "Deja girar el cigüeñal sobre una película de aceite.", "Va en el bloque."),
       [(0, 0, z) for z in APOYOS], ["bloque"], args=(3.85, 2.1, False), tapa=["ciguenal"], numero=14, **M)
armada("ciguenal", "Cigüeñal", "jpCiguenal", S,
       ("Eje forjado con seis muñones y contrapesos.", "Convierte el sube y baja de los pistones en giro.",
        "Va en el centro del bloque, sobre cuatro apoyos."), [f"cojineteSup{i}" for i in range(1, 5)], numero=6)
armada("reluctor", "Rueda fónica del cigüeñal", "jpSensorDisco", S, ("Aro con 58 dientes y un espacio.", "Su paso frente al sensor indica la posición del motor.", "Va en la parte trasera del cigüeñal."),
       ["ciguenal"], pos=(0, 0, -15.1), numero=13, sujeta="4 pernos")
varias("cojineteInf", "Cojinete inferior de bancada", "sfCasquete", S,
       ("Media luna de metal blando.", "Completa el apoyo del cigüeñal por debajo.", "Va en la tapa de bancada."),
       [(0, 0, z) for z in APOYOS], ["ciguenal"], args=(3.85, 2.1, True), numero=15, **M)
varias("arandelaEmpuje", "Arandela de empuje", [["torno", "laton", anillo(4.9, 3.65, -0.1, 0.1)]], S,
       ("Anillo de metal blando.", "Impide que el cigüeñal se mueva a lo largo.", "Va a los lados del segundo apoyo."),
       [(0, 0, 3.98), (0, 0, 6.62)], ["ciguenal"], numero=17, **M)
varias("tapaApoyo", "Tapa de bancada", "jpTapaApoyo", S,
       ("Puente de hierro.", "Sujeta el cigüeñal contra el bloque.", "Va debajo de cada apoyo."),
       [(0, 0, z) for z in APOYOS], lambda i: [f"cojineteInf{i + 1}"], sujeta="2 pernos M11, 2 M8 y 2 laterales cada una", **M)
simple("portaReten", "Retén trasero del cigüeñal con su placa", [["perfil", "fundicionClara", [[-9, -6.6], [9, -6.6], [8, 5], [0, 8.6], [-8, 5]], -20.2, -19.2, 2, [[0, 0, 5.4]]], ["torno", "hule", anillo(5.6, 4.5, -20.4, -19.4)]], S,
       ("Placa de aluminio con labio de hule.", "Evita que el aceite salga hacia el embrague.", "Va en la cara trasera del bloque."), ["ciguenal"], numero=19, sujeta="8 pernos")
varias("sensorDetonacion", "Sensor de detonación", [["y", "negro", 1.4, 1.6], ["caja", "negro", [3, 1.4, 1.6], [2, 0, 0], 0.3], ["perno", "acero", [0, 0.8, 0], "+y", 0.8]], S,
       ("Sensor piezoeléctrico.", "Detecta el golpeteo del motor para corregir el encendido.", "Va en el valle del bloque, bajo el múltiple."), [(0, 14.9, 13.6), (0, 14.9, -15.4)], ["bloque"], sujeta="1 perno cada uno", **M)

# ---------- Pistones ----------
S = "Pistones y bielas"
for n, lado, z, banco, munon in CILINDROS:
    d = radians(munon - banco)
    alto = C * cos(d) + sqrt(L ** 2 - (C * sin(d)) ** 2)
    giro = round(-degrees(asin(C * sin(d) / L)), 3)
    B = {"grupos": "motor", "marco": f"j{lado}", "cantidad": 6}
    p = (0, round(alto, 3), z)
    pieza(f"cojineteBiela{n}", f"Cojinetes de biela {n}", "jpForma", S, ("Par de medias lunas de metal blando.", "Dejan girar la biela sobre el cigüeñal.", "Van en la cabeza de la biela."), ["ciguenal"],
          args=[[["torno", "aluminio", anillo(3.12, 2.96, -1, 1)]], {}, 1], pos=(round(C * sin(-d), 3), round(C * cos(d), 3), z), tipo="cojineteBiela", numero=8, **B)
    pieza(f"biela{n}", f"Biela {n}", "jpBiela", S, ("Barra de acero forjado con forma de I.", "Lleva la fuerza del pistón al cigüeñal.", "Va entre el pistón y su muñón."), [f"cojineteBiela{n}"],
          pos=p, giro=(0, 0, giro), tipo="biela", numero=7, **B)
    pieza(f"tapaBiela{n}", f"Tapa de biela {n}", "jpTapaBiela", S, ("Media abrazadera de acero.", "Cierra la biela alrededor del muñón.", "Va por debajo de la biela."), [f"biela{n}"],
          pos=p, giro=(0, 0, giro), tipo="tapaBiela", sujeta="2 pernos cada una", **B)
    pieza(f"piston{n}", f"Pistón {n}", "jpPiston", S, ("Pistón de aluminio de 96 mm con falda recubierta.", "Recibe la fuerza de la explosión.",
          f"Va en el cilindro {n}, bancada {'derecha' if n % 2 else 'izquierda'}."), [f"biela{n}"], pos=p, tipo="piston", numero=2, **B)
    pieza(f"pasador{n}", f"Pasador del pistón {n}", "jpForma", S, ("Tubo de acero pulido.", "Une el pistón con la biela.", "Atraviesa el pistón."), [f"piston{n}"],
          args=[[["torno", "aceroPulido", anillo(1.05, 0.6, -3.5, 3.5)]], {}, 1], pos=p, tipo="pasador", **B)
    pieza(f"anillos{n}", f"Juego de anillos {n}", "jpAnillos", S, ("Dos anillos de compresión y uno de aceite de tres partes.", "Sellan la cámara y raspan el aceite del cilindro.", "Van en las ranuras del pistón."),
          [f"piston{n}"], pos=p, tipo="anillos", numero=1, **B)

# ---------- Lubricacion ----------
S = "Lubricación"
armada("bandejaAire", "Bandeja antiespuma", "jpBandejaAire", S, ("Lámina curva con ranuras.", "Evita que el cigüeñal bata el aceite.", "Va bajo las tapas de bancada."), [f"tapaApoyo{i}" for i in range(1, 5)], sujeta="tuercas")
armada("bombaAceite", "Bomba de aceite", "jpBombaAceite", S, ("Bomba de paletas de caudal variable, con solenoide.", "Envía aceite a presión a todo el motor.", "Va debajo del cigüeñal, dentro del cárter."), ["bandejaAire"], sujeta="4 pernos")
armada("pinonBomba", "Piñón de la bomba de aceite", "jpForma", S, ("Rueda dentada pequeña.", "Recibe el giro de la cadena de la bomba.", "Va en el eje de la bomba."), ["bombaAceite"],
       args=[[["engrane", "hierro", 22, 2.6, 18.3, 18.9, 0.8, 0.4]], {}, 1], pos=(0, -11, 0), numero=20, sujeta="1 perno")
armada("colador", "Colador de aceite", "jpColador", S, ("Tubo con malla metálica.", "Toma el aceite del fondo y detiene las partículas grandes.", "Va dentro del cárter."), ["bombaAceite"], sujeta="1 perno y un anillo O")
armada("carterAlto", "Cárter superior", "jpCarterAlto", S, ("Marco de aluminio con nervios.", "Refuerza el bloque y une el motor con la caja.", "Va debajo del bloque."), ["bandejaAire", "portaReten"], sujeta="pernos M8 en todo el borde")
armada("carterBajo", "Cárter inferior", "jpCarterBajo", S, ("Bandeja de acero negra.", "Guarda los 5.7 litros de aceite.", "Va hasta abajo del motor."), ["carterAlto"], sujeta="pernos en todo el borde",
       tapa=["colador", "bombaAceite", "pinonBomba", "bandejaAire", "ciguenal", "reluctor", "cadenaBomba"] + [f"{k}{i}" for k, n in (("tapaApoyo", 5), ("cojineteInf", 5), ("tapaBiela", 7)) for i in range(1, n)])
simple("taponDrenaje", "Tapón de drenaje", [["y", "zinc", 1.4, 0.3], ["y", "zinc", 1, 0.9, [0, -0.6, 0], 1, 6], ["y", "acero", 0.7, 1.4, [0, 0.7, 0]]], S, ("Tornillo con empaque.", "Permite sacar el aceite usado.", "Va en el fondo del cárter."), ["carterBajo"], pos=(4, -19.2, -8))
armada("cajaFiltro", "Caja del filtro de aceite", "jpFiltroCaja", S, ("Caja de plástico y aluminio.", "Sostiene el filtro y el enfriador, y reparte el aceite.", "Va en el valle de la V, bajo el múltiple de admisión."), ["bloque"], numero=1, sujeta="6 pernos")
armada("enfriadorAceite", "Enfriador de aceite", "jpEnfriador", S, ("Placas de aluminio apiladas.", "Pasa el calor del aceite al refrigerante.", "Va sobre la caja del filtro."), ["cajaFiltro"], pos=(0, 23.2, -9), numero=9, sujeta="4 pernos")
armada("elementoFiltro", "Filtro de aceite", "jpElementoFiltro", S, ("Cartucho de papel plegado.", "Retiene la suciedad del aceite.", "Va dentro de la caja del filtro."), ["cajaFiltro"], pos=(0, 22, 0), numero=5)
armada("tapaFiltro", "Tapa del filtro de aceite", "jpTapaFiltro", S, ("Tapa plástica con rosca y anillo O.", "Cierra la caja del filtro. Se quita con llave de 24 mm.", "Va arriba de la caja del filtro."), ["elementoFiltro"], pos=(0, 25.4, 0), numero=6, tapa=["elementoFiltro"])
simple("sensorPresion", "Sensor de presión de aceite", [["y", "laton", 0.9, 1.2, [0, 0, 0], 0.9, 6], ["y", "negro", 1, 2.4, [0, 1.7, 0]]], S, ("Sensor electrónico.", "Informa la presión del aceite a la computadora.", "Va en la caja del filtro."), ["cajaFiltro"], pos=(-2.6, 20.6, 7.6), numero=12)
simple("sensorTempAceite", "Sensor de temperatura del aceite", [["y", "laton", 0.8, 1.2, [0, 0, 0], 0.8, 6], ["y", "gris", 0.9, 2, [0, 1.5, 0]]], S, ("Resistencia que cambia con el calor.", "Mide la temperatura del aceite.", "Va en la caja del filtro."), ["cajaFiltro"], pos=(2.6, 20.6, 7.6), numero=11)
simple("tuboNivel", "Varilla y tubo del nivel de aceite", [["tubo", "acero", [[-12.6, -9, -6], [-17, -2, -8], [-21, 12, -9], [-26, 26, -9], [-26.4, 39, -9]], 0.45], ["aro", "amarillo", 1.1, 0.28, [-26.4, 40.6, -9], "z"]], S,
       ("Varilla flexible con marcas y anillo amarillo.", "Permite medir el aceite.", "Sube por el lado derecho del motor."), ["carterAlto"], sujeta="1 perno")

# ---------- Culatas ----------
for suf, texto, marco, izq in BANCADAS:
    S = f"Culata {texto}"
    B = {"grupos": "motor", "marco": marco}
    cil = (2, 4, 6) if izq else (1, 3, 5)
    pist = [f"piston{n}" for n in cil]
    pieza(f"junta{suf}", f"Junta de culata {texto}", "jpJuntaCulata", S, ("Lámina de acero de varias capas.", "Sella los cilindros, el agua y el aceite.", "Va entre el bloque y la culata."), ["bloque", *pist],
          args=(izq,), cantidad=2, numero=23, **B)
    pieza(f"culata{suf}", f"Culata {texto}", "jpCulata", S, (f"Tapa de aluminio de los cilindros {cil[0]}, {cil[1]} y {cil[2]}. El múltiple de escape va fundido en la misma pieza.",
          "Forma las cámaras donde se quema la mezcla.", "Va sobre su bancada."), [f"junta{suf}"], args=(izq,), numero=1,
          tapa=[f"junta{suf}", *pist] + [f"{k}{n}" for n in cil for k in ("anillos", "pasador")], sujeta="8 pernos M12", **B)
    for i, (x, z) in enumerate([(s * 5.9, z) for s in (-1, 1) for z in (-15.8, -5, 5.9, 16.6)]):
        pieza(f"pernoCulata{suf}{i + 1}", f"Perno de culata {texto} {i + 1}", "jpPernoCulata", S, ("Perno largo M12 × 130 con arandela.", "Aprieta la culata contra el bloque. Se cambia cada vez que se quita.", "Va por dentro de la culata."),
              [f"culata{suf}"], pos=(x, 18, z), cantidad=16, tipo="pernoCulata", numero=3, **B)
    for k, (v, que, r) in enumerate((("Adm", "admisión", 1.9), ("Esc", "escape", 1.55))):
        afuera = (1 if izq else -1) * (-1 if k == 0 else 1)     # hacia donde queda el ajustador
        for i in range(6):
            z = CENTROS[i // 2] + (-CORRE if izq else CORRE) + (-2 if i % 2 else 2)
            n, V = f"{suf}{v}{i + 1}", {"grupos": "motor", "marco": f"j{suf}{v}", "pos": (0, 0, z)}
            cual = f"{que} {i + 1}, culata {texto}"
            pieza(f"valvula{n}", f"Válvula de {cual}", "sfValvula", S, (f"Válvula de acero de {que}.", "Deja entrar el aire y el combustible." if k == 0 else "Deja salir los gases quemados.", "Entra por debajo de la culata."),
                  [f"culata{suf}"], args=(r, 5.4), cantidad=12, tipo=f"valvula{v}", numero=21 + k, **V)
            for cl, nom, dib, ap, num, args, inf in (
                ("asiento", "Asiento del resorte", "sfAsiento", "culata", 20, (), ("Arandela de acero.", "Protege el aluminio de la culata del roce del resorte.", "Va al pie de la válvula.")),
                ("sello", "Sello de válvula", "sfSello", "asiento", 19, (), ("Capuchón de hule.", "Impide que el aceite baje al cilindro.", "Va en la guía de la válvula.")),
                ("resorte", "Resorte de válvula", "sfResorte", "sello", 18, (), ("Resorte de acero.", "Cierra la válvula.", "Va alrededor del vástago.")),
                ("platillo", "Platillo de válvula", "sfPlatillo", "resorte", 17, (), ("Disco de acero.", "Une el resorte con la válvula.", "Va arriba del resorte.")),
                ("cunas", "Par de cuñas de válvula", "sfCunas", "platillo", 16, (), ("Dos medias lunas cónicas (48 en total).", "Traban el platillo en el vástago.", "Van en la punta de la válvula.")),
                ("ajustador", "Ajustador hidráulico", "jpAjustador", "culata", 8, (afuera,), ("Cilindro pequeño lleno de aceite, con punta esférica.", "Quita solo el juego de la válvula y sirve de apoyo al balancín.", "Va en la culata, junto a la válvula.")),
                ("balancin", "Balancín de rodillo", "jpBalancin", "ajustador", 7, (afuera,), ("Palanca de acero con un rodillo.", "Pasa el empuje de la leva a la válvula con poca fricción.", "Va entre el ajustador y la válvula, bajo la leva."))):
                pieza(f"{cl}{n}", f"{nom} de {cual}", dib, S, inf, [f"{ap}{suf}" if ap == "culata" else f"{ap}{n}", f"valvula{n}", *([f"cunas{n}"] if cl == "balancin" else [])],
                      args=args, cantidad=24, tipo=cl if cl not in ("ajustador", "balancin") else f"{cl}{afuera}", numero=num, **V)
    for esc in (False, True):
        e = "Esc" if esc else "Adm"
        pieza(f"arbol{e}{suf}", f"Árbol de levas de {'escape' if esc else 'admisión'} {'izquierdo' if izq else 'derecho'}", "jpArbolLevas", S,
              ("Eje de hierro con seis levas.", "Abre las válvulas en el momento justo.", "Va sobre los balancines."), [f"balancin{suf}{e}{i}" for i in range(1, 7)], args=(izq, esc), numero=6 if esc else 4,
              tapa=[f"{c}{suf}{e}{i}" for i in range(1, 7) for c in ("balancin", "ajustador", "cunas", "platillo", "resorte", "sello", "asiento")], **B)
    pieza(f"puentes{suf}", f"Puentes de los árboles de levas, culata {texto}", "jpPuentesLevas", S, ("Ocho puentes de aluminio.", "Sujetan los dos árboles de levas.", "Van atornillados a la culata."),
          [f"arbolAdm{suf}", f"arbolEsc{suf}"], numero=3, sujeta="16 pernos por culata", **B)
    for i, n in enumerate(cil):
        pieza(f"tuboBujia{n}", f"Tubo de la bujía {n}", "jpTuboBujia", S, ("Tubo de acero con anillo O.", "Mantiene el aceite lejos de la bujía.", "Va al centro de la culata."), [f"culata{suf}"],
              pos=(0, 31.4, CILINDROS[n - 1][2]), tipo="tuboBujia", cantidad=6, numero=24, **B)
    pieza(f"juntaTapa{suf}", f"Junta de la tapa de válvulas {texto}", "jpJuntaTapa", S, ("Empaque de hule con los aros de las bujías.", "Evita fugas de aceite.", "Va entre la culata y la tapa."),
          [f"puentes{suf}", *[f"tuboBujia{n}" for n in cil]], args=(izq,), numero=9 if izq else 8, **B)
    pieza(f"tapa{suf}", f"Tapa de válvulas {texto}", "jpTapaCulata", S, ("Tapa de plástico reforzado.", "Cubre los árboles de levas y guarda el aceite.", "Va arriba de la culata."), [f"juntaTapa{suf}"], args=(izq,),
          tapa=[f"{c}{suf}" for c in ("arbolAdm", "arbolEsc", "puentes", "juntaTapa")] + [f"pernoCulata{suf}{i}" for i in range(1, 9)] + [f"tuboBujia{n}" for n in cil], numero=2 if izq else 1,
          sujeta="10 pernos y 2 espárragos" if izq else "9 pernos y 3 espárragos", **B)
    for i, e in enumerate(("admisión", "escape")):
        pieza(f"sensorLeva{suf}{i + 1}", f"Sensor de levas de {e}, bancada {texto}", "jpForma", S, ("Sensor magnético doble.", "Dice a la computadora la posición del árbol de levas.", "Va en la parte trasera de la tapa de válvulas."), [f"tapa{suf}"],
              args=[[["y", "negro", 1, 2.6], ["caja", "negro", [3.4, 1.4, 2], [0.8, 1.6, 0], 0.4], ["aro", "hule", 1, 0.14, [0, -0.6, 0], "y"]], {}, 1], pos=((-6.4 if izq else 6.4) * (1 if i == 0 else -1), 36.6, -14), tipo="sensorLeva", cantidad=4, sujeta="1 perno", **B)
pieza("tapaAceite", "Tapón de llenado de aceite", "sfTapaAceite", "Culata derecha", ("Tapa plástica con rosca y anillo O.", "Cierra la boca por donde se agrega aceite SAE 5W-20.", "Va en la tapa de válvulas derecha."),
      ["tapaDer"], pos=(-6.4, 38.2, 10), grupos="motor", marco="jDer", numero=10)
forma("valvulaPcv", "Válvula PCV", [["y", "negro", 1, 2.4], ["y", "negro", 0.6, 2.4, [0, 2, 0]], ["aro", "hule", 1.1, 0.25, [0, -1, 0], "y"]], "Culata derecha",
      ("Válvula de una vía.", "Devuelve a la admisión los vapores de aceite.", "Va en la tapa de válvulas derecha."), ["tapaDer"], grupos="motor", marco="jDer", pos=(5.6, 37.6, -8))

# ---------- Distribucion ----------
S = "Distribución"
armada("pinonCiguenal", "Piñón del cigüeñal", "jpPinonCiguenal", S, ("Piñón doble de acero.", "Mueve la cadena primaria y la de la bomba de aceite.", "Va en la punta delantera del cigüeñal."), ["ciguenal"], numero=6)
armada("cadenaBomba", "Cadena de la bomba de aceite", "jpCadenaBomba", S, ("Cadena corta de rodillos.", "Mueve la bomba de aceite.", "Une el piñón del cigüeñal con el de la bomba."), ["pinonCiguenal", "pinonBomba"], numero=19)
simple("ejeIntermedio", "Eje del engrane intermedio", [["z", "aceroPulido", 1.25, 6, [0, 0, 20.6]], ["z", "aceroPulido", 2, 0.6, [0, 0, 18.4]]], S, ("Eje corto de acero.", "Sostiene el engrane intermedio.", "Va en el frente del bloque, en el valle."), ["bloque"], pos=(0, 14, 0), numero=15, sujeta="1 perno")
armada("intermedio", "Engrane intermedio", "jpEngraneIntermedio", S, ("Triple rueda dentada.", "Recibe la cadena primaria y mueve las dos secundarias.", "Va sobre su eje, encima del cigüeñal."), ["ejeIntermedio"], pos=(0, 14, 0), numero=4, sujeta="1 perno")
armada("cadenaPrim", "Cadena primaria", "jpCadenaPrimaria", S, ("Cadena de rodillos.", "Lleva el giro del cigüeñal al engrane intermedio.", "Va al frente del motor."), ["pinonCiguenal", "intermedio"], numero=5)
armada("guiaPrim", "Guía de la cadena primaria", "jpGuia", S, ("Patín fijo de plástico.", "Mantiene recta la cadena.", "Va junto a la cadena primaria."), ["bloque"], args=(0,), numero=12, sujeta="2 pernos")
armada("brazoPrim", "Brazo tensor primario", "jpBrazoTensor", S, ("Patín móvil.", "Presiona la cadena.", "Va del otro lado de la cadena primaria."), ["bloque"], args=(0,))
armada("tensorPrim", "Tensor de la cadena primaria", "jpTensorCadena", S, ("Cilindro hidráulico pequeño.", "Empuja el patín para mantener tirante la cadena.", "Va en el bloque."), ["brazoPrim"], pos=(-9.6, 7, 20), numero=2, sujeta="2 pernos")
for suf, texto, marco, izq in BANCADAS:
    s = 1 if izq else -1
    for esc in (False, True):
        e = "Esc" if esc else "Adm"
        pieza(f"variador{e}{suf}", f"Variador de fase de {'escape' if esc else 'admisión'} {'izquierdo' if izq else 'derecho'}", "jpVariador", S,
              ("Engrane con cámaras de aceite en su interior.", "Adelanta o atrasa el árbol de levas según las vueltas y la carga del motor.", "Va en la punta del árbol de levas."), [f"arbol{e}{suf}"], args=(esc,),
              pos=((-6.37 if izq else 6.37) * (-1 if esc else 1), 31.52, 21.3 if izq else 22.6), cantidad=2, tipo=f"variador{e}", numero=9, sujeta="1 perno con válvula de aceite", grupos="motor", marco=marco)
    armada(f"cadenaSec{suf}", f"Cadena secundaria {texto}", "jpCadenaSecundaria", S, ("Cadena larga de rodillos.", "Mueve los dos árboles de levas de una bancada.", "Va del engrane intermedio a los dos variadores."),
           ["intermedio", f"variadorAdm{suf}", f"variadorEsc{suf}"], args=(izq,), numero=10, cantidad=2)
    armada(f"guiaSec{suf}", f"Guía de la cadena secundaria {texto}", "jpGuia", S, ("Patín fijo de plástico.", "Guía el tramo recto de la cadena.", "Va por fuera de la cadena."), [f"culata{suf}"], args=(1 if izq else 2,), numero=12, sujeta="2 pernos")
    armada(f"brazoSec{suf}", f"Brazo tensor secundario {'izquierdo' if izq else 'derecho'}", "jpBrazoTensor", S, ("Patín móvil que pivota en un perno.", "Presiona la cadena.", "Va por dentro de la cadena."), [f"culata{suf}"], args=(1 if izq else 2,), numero=8)
    armada(f"tensorSec{suf}", f"Tensor de la cadena {texto}", "jpTensorCadena", S, ("Cilindro hidráulico con trinquete.", "Mantiene tirante la cadena.", "Va en la culata, junto a su brazo."), [f"brazoSec{suf}"], pos=(s * 2.6, 29, 21.4), giro=(0, 0, 60 if izq else 120), numero=7, sujeta="2 pernos")
DENTRO = ["pinonCiguenal", "cadenaBomba", "ejeIntermedio", "intermedio", "cadenaPrim", "guiaPrim", "brazoPrim", "tensorPrim"] + [f"{k}{s}" for s in ("Der", "Izq") for k in ("variadorAdm", "variadorEsc", "cadenaSec", "guiaSec", "brazoSec", "tensorSec")]
armada("tapaDist", "Tapa de la distribución", "jpTapaDistribucion", S, ("Tapa grande de aluminio.", "Protege las cadenas y guarda el aceite.", "Cierra todo el frente del motor."),
       ["cadenaPrim", "cadenaSecDer", "cadenaSecIzq", "carterAlto", "tapaDer", "tapaIzq"], numero=1, sujeta="22 pernos M6 y otros M8 y M10", tapa=DENTRO)
armada("retenDel", "Retén delantero del cigüeñal", "reten", S, ("Aro de hule con labio.", "Evita que el aceite salga por la polea.", "Va en la tapa de la distribución."), ["tapaDist"], args=(3.1, 2.1, 0.8), pos=(0, 0, 27.6), numero=10)
varias("solenoideVvt", "Solenoide de fase variable", [["z", "negro", 1.8, 2.4], ["z", "zinc", 1.9, 0.3, [0, 0, -0.9]], ["caja", "negro", [2.4, 1.6, 1.8], [0, 2, 0.4], 0.3]], S,
       ("Electroimán.", "Mueve la válvula de aceite del variador según lo pide la computadora.", "Va en la tapa de la distribución, frente a cada variador."), [(x, y, 29) for x, y in ((21.28, 24.12), (10.24, 30.48), (-10.24, 30.48), (-21.28, 24.12))], ["tapaDist"], sujeta="2 pernos", **M)
simple("sensorCiguenal", "Sensor de posición del cigüeñal", [["caja", "negro", [2.4, 3, 1.8], [0, 0, 0], 0.4], ["x", "negro", 0.8, 2.6, [2, 0, 0]], ["perno", "acero", [-1.2, 0.2, 1], "+z", 0.4]], S,
       ("Sensor magnético.", "Dice a la computadora la posición y la velocidad del motor.", "Va en el costado trasero derecho del bloque."), ["bloque"], pos=(-13.4, -2, -15), sujeta="1 perno")

# ---------- Correa de accesorios ----------
S = "Accesorios"
ACC = {"alternador": (20.4, 4), "bombaAgua": (2, 16.6), "bombaDir": (-18, 12.6), "aire": (-19.6, -3.6), "tensor": (-10, -10.6), "loca": (14.4, 15.4)}
armada("damper", "Polea del cigüeñal", "sfDamper", S, ("Polea acanalada con un aro de hule.", "Mueve los accesorios y absorbe las vibraciones de giro.", "Va en la punta del cigüeñal."), ["tapaDist", "retenDel"], pos=(0, 0, 2.3), numero=2, sujeta="1 perno central")
armada("bombaAgua", "Bomba de agua", "jpBombaAgua", S, ("Bomba con turbina.", "Hace circular 12.6 litros de refrigerante.", "Va en la tapa de la distribución."), ["tapaDist"], pos=(*ACC["bombaAgua"], 0), numero=11, sujeta="pernos y una junta")
armada("poleaAgua", "Polea de la bomba de agua", "sfPoleaAcanalada", S, ("Polea de seis canales.", "Recibe el giro de la correa.", "Va en el eje de la bomba."), ["bombaAgua"], args=(5.8, 27.6), pos=(*ACC["bombaAgua"], 0), sujeta="3 pernos")
armada("alternador", "Alternador", "sfAlternador", S, ("Generador de 12 voltios y 160 amperios.", "Carga la batería y alimenta los equipos.", "Va al frente, en el lado izquierdo del motor."), ["bloque"], pos=(*ACC["alternador"], 2.3), sujeta="3 pernos")
armada("poleaAlternador", "Polea del alternador", "sfPoleaAcanalada", S, ("Polea de seis canales con rueda libre.", "Recibe el giro de la correa.", "Va en el eje del alternador."), ["alternador"], args=(3, 27.6), pos=(*ACC["alternador"], 0))
armada("bombaDireccion", "Bomba de la dirección hidráulica", "sfBombaDireccion", S, ("Bomba de paletas.", "Da presión al aceite que suaviza el volante.", "Va al frente, en el lado derecho del motor."), ["tapaDist"], pos=(*ACC["bombaDir"], 2.3), sujeta="3 pernos")
armada("poleaDireccion", "Polea de la bomba de dirección", "sfPoleaAcanalada", S, ("Polea de seis canales.", "Mueve la bomba.", "Va en el eje de la bomba."), ["bombaDireccion"], args=(5.8, 27.6), pos=(*ACC["bombaDir"], 0))
armada("compresorAire", "Compresor del aire acondicionado", "sfCompresorAire", S, ("Compresor con embrague magnético.", "Comprime el gas refrigerante.", "Va abajo, en el lado derecho del motor."), ["bloque"], pos=(*ACC["aire"], 2.3), sujeta="3 pernos")
armada("poleaCompresor", "Polea del compresor", "sfPoleaAcanalada", S, ("Polea de seis canales con rodamiento.", "Gira libre hasta que el embrague la conecta.", "Va en el compresor."), ["compresorAire"], args=(5.6, 27.6), pos=(*ACC["aire"], 0), sujeta="1 seguro")
armada("tensorAcc", "Tensor de la correa", "sfPoleaLisa", S, ("Polea lisa con brazo y resorte.", "Mantiene tirante la correa.", "Va entre el compresor y el cigüeñal."), ["tapaDist"], args=(3.2, 3), pos=(*ACC["tensor"], 27.7), sujeta="1 perno")
armada("locaAcc", "Polea guía", "sfPoleaLisa", S, ("Polea lisa con rodamiento.", "Guía la correa hacia la bomba de agua.", "Va del lado izquierdo."), ["tapaDist"], args=(3.2, 3), pos=(*ACC["loca"], 27.7), sujeta="1 perno")
armada("correaAcc", "Correa de accesorios", "jpCorreaAccesorios", S, ("Correa acanalada de hule.", "Mueve el alternador, las bombas de agua y de dirección y el aire acondicionado.", "Va por fuera, al frente del motor."),
       ["damper", "poleaAgua", "poleaAlternador", "poleaDireccion", "poleaCompresor", "tensorAcc", "locaAcc"])
simple("cajaTermostato", "Caja del termostato", [["tubo", "fundicionClara", [[0, 0, 0], [2, 1, 2.6], [5, 5, 4], [6, 9, 5]], 1.9], ["caja", "fundicionClara", [8, 6, 1.2], [0, 0, 0], 1], ["perno", "zinc", [-3, 0, 0.6], "+z", 0.42], ["perno", "zinc", [3, -1.6, 0.6], "+z", 0.42]], S,
       ("Codo de aluminio.", "Conecta el motor con la manguera superior del radiador.", "Va arriba, al frente del motor."), ["tapaDist"], pos=(-8, 21.4, 28), sujeta="2 pernos y una junta")
simple("termostato", "Termostato", [["z", "laton", 2.3, 0.3], ["z", "cobre", 0.9, 2.4, [0, 0, -0.8]], ["z", "acero", 1.5, 0.3, [0, 0, -1.6]]], S, ("Válvula con cera que se dilata con el calor.", "Abre el paso al radiador cuando el motor se calienta, a unos 95 °C.", "Va detrás de su caja."), ["tapaDist"], pos=(-8, 21.4, 27.3), tapa=["cajaTermostato"])
simple("sensorTemp", "Sensor de temperatura del refrigerante", [["y", "laton", 0.8, 1, [0, 0, 0], 0.8, 6], ["y", "negro", 0.9, 2, [0, 1.5, 0]]], S, ("Resistencia que cambia con el calor.", "Informa la temperatura a la computadora y al tablero.", "Va en la culata izquierda, al frente."), ["culataIzq"], pos=(6.4, 34.6, 17), giro=(0, 0, 40))

# ---------- Admision ----------
S = "Admisión y combustible"
for n, lado, z, *_ in CILINDROS:
    izq = lado == "Izq"
    armada(f"juntaAdm{n}", f"Junta de admisión {n}", "jpJuntaAdm", S, ("Aro de silicona.", "Evita entradas de aire.", "Va entre la culata y el múltiple inferior."), [f"culata{lado}"],
           pos=({True: 3.6, False: -3.6}[izq], 30.6, z), giro=(0, 0, 88 if izq else -88), tipo="juntaAdm", cantidad=6, numero=5)
armada("multipleBajo", "Múltiple de admisión inferior", "jpMultipleBajo", S, ("Seis conductos cortos de aluminio.", "Lleva el aire a cada cilindro y sostiene los inyectores.", "Va en el valle de la V."), [f"juntaAdm{n}" for n in range(1, 7)],
       sujeta="8 pernos", numero=3, tapa=["sensorDetonacion1", "sensorDetonacion2", "cajaFiltro", "enfriadorAceite", "tapaFiltro", "sensorPresion", "sensorTempAceite"] + [f"juntaAdm{n}" for n in range(1, 7)])
for n, lado, z, *_ in CILINDROS:
    armada(f"inyector{n}", f"Inyector {n}", "jpInyector", S, ("Válvula eléctrica muy fina con dos anillos O.", "Rocía la gasolina en la admisión.", f"Apunta al cilindro {n}."), ["multipleBajo"], args=(lado == "Izq",), pos=(0, 0, z), cantidad=6)
armada("rielInyectores", "Riel de inyectores", "jpRiel", S, ("Dos tubos de acero unidos por atrás.", "Reparte la gasolina a los seis inyectores a unos 4 bares.", "Va a los dos lados del múltiple."), [f"inyector{n}" for n in range(1, 7)], sujeta="4 pernos")
for i, (x, z) in enumerate([(s * 5, z + s * -CORRE) for s in (1, -1) for z in CENTROS]):
    simple(f"juntaPlenum{i + 1}", f"Junta de la cámara de admisión {i + 1}", [["torno", "naranja", anillo(2.9, 2.4, 0, 0.3), [0, 0, 0], "y"]], S, ("Aro de silicona.", "Sella la unión de las dos partes del múltiple.", "Va sobre el múltiple inferior."),
           ["multipleBajo"], pos=(x, 39.2, z), tipo="juntaPlenum", cantidad=6, numero=1)
armada("plenum", "Cámara de admisión superior", "jpPlenum", S, ("Cámara de plástico reforzado con conductos largos.", "Reparte el aire a los seis cilindros.", "Va arriba del motor."), [f"juntaPlenum{i}" for i in range(1, 7)] + ["rielInyectores"],
       numero=3, sujeta="7 pernos", tapa=[f"juntaPlenum{i}" for i in range(1, 7)])
armada("acelerador", "Cuerpo de aceleración", "sfAcelerador", S, ("Tubo de aluminio con una mariposa y un motor eléctrico.", "Regula el aire que entra según el pedal, sin cable.", "Va al frente de la cámara de admisión."), ["plenum"], pos=(6, 43, 23.3), giro=(0, 180, 0), sujeta="4 pernos y una junta")
simple("sensorMap", "Sensor de presión de admisión (MAP)", [["caja", "negro", [4, 1.6, 2.6], [0, 0, 0], 0.4], ["y", "negro", 0.6, 1.6, [0, -1.2, 0]], ["caja", "negro", [2, 1.4, 2], [2.6, 0, 0], 0.3]], S, ("Sensor de vacío.", "Mide la presión del aire para calcular la gasolina.", "Va en la cámara de admisión."), ["plenum"], pos=(-6, 47.4, -17), sujeta="1 perno")
simple("solenoidePurga", "Solenoide de purga de vapores", [["z", "negro", 1.7, 5], ["z", "negro", 0.6, 9], ["caja", "negro", [2, 1.8, 2.4], [0, 1.8, 0], 0.3], ["caja", "zinc", [4.4, 0.4, 2], [0, -1.8, 0], 0.1]], S, ("Válvula eléctrica.", "Deja pasar al motor los vapores del tanque.", "Va junto a la cámara de admisión."), ["plenum"], pos=(-15.6, 43, 6), sujeta="1 perno")
armada("tapaMotor", "Cubierta del motor", "jpTapaMotor", S, ("Cubierta plástica con el nombre del motor.", "Reduce el ruido.", "Va hasta arriba, sobre la cámara de admisión."), ["plenum"], sujeta="cuatro apoyos de hule a presión", mira=(0.4, 1, 0.5))

# ---------- Encendido ----------
S = "Encendido"
for n, lado, z, *_ in CILINDROS:
    I = {"pos": (0, 0, 0), "grupos": "motor", "marco": f"j{lado}", "cantidad": 6}
    pieza(f"bujia{n}", f"Bujía {n}", "sfBujia", S, ("Electrodo con aislante de porcelana.", "Produce la chispa que enciende la mezcla.", f"Va al centro del cilindro {n}."), [f"tapa{lado}"], tipo="bujia", numero=25, **{**I, "pos": (0, 24.6, z)})
    pieza(f"bobina{n}", f"Bobina de encendido {n}", "jpBobina", S, ("Transformador pequeño que se monta sobre la bujía.", "Sube los 12 voltios a miles para producir la chispa.", f"Va sobre la bujía {n}, sin cables de alta tensión."), [f"bujia{n}"],
          tipo="bobina", sujeta="1 perno", tapa=[f"bujia{n}"], **{**I, "pos": (0, 37.2, z)})

# ---------- Escape y union con la caja ----------
S = "Escape y unión con la caja"
for suf, texto, marco, izq in BANCADAS:
    pieza(f"juntaEsc{suf}", f"Junta de escape {texto}", "jpForma", S, ("Aro de láminas de acero.", "Sella los gases calientes.", "Va entre la culata y el catalizador."), [f"culata{suf}"],
          args=[[["torno", "acero", anillo(4.2, 2.7, -0.15, 0.15), [0, 0, 0], "y"]], {}, 1], pos=(11.6 if izq else -11.6, 20.8, -5), cantidad=2, tipo="juntaEsc", numero=14, grupos="motor", marco=marco)
    pieza(f"escudo{suf}", f"Escudo térmico {'izquierdo' if izq else 'derecho'}", "jpEscudoCulata", S, ("Lámina estampada.", "Detiene el calor del escape.", "Va en el costado de la culata."), [f"culata{suf}"], args=(izq,), sujeta="3 pernos", grupos="motor", marco=marco)
armada("volanteMotor", "Volante de inercia", "jpVolanteMotor", S, ("Disco pesado de hierro con corona dentada.", "Suaviza el giro del motor, recibe el embrague y el motor de arranque.", "Va en la parte trasera del cigüeñal."), ["ciguenal", "portaReten"], numero=21, sujeta="8 pernos")
simple("cojinetePiloto", "Cojinete piloto", [["torno", "laton", anillo(1.1, 0.75, -23, -20.8)]], S, ("Buje pequeño.", "Sostiene la punta del eje de entrada de la caja.", "Va al centro del cigüeñal."), ["volanteMotor"], numero=15)
armada("arranque", "Motor de arranque", "sfArranque", S, ("Motor eléctrico con solenoide y piñón.", "Hace girar el motor para encenderlo.", "Va abajo, en el lado derecho, junto a la caja."), ["volanteMotor", "bloque"], pos=(-15.7, -4.6, -0.2), sujeta="2 pernos")
varias("soporteMotor", "Soporte del motor", [["caja", "hierro", [9, 6, 8], [0, 0, 0], 1.4], ["x", "hule", 3.6, 6, [0, -4.4, 0]], ["x", "zinc", 0.8, 11, [0, -4.4, 0]], ["perno", "zinc", [0, 3, 2.6], "+y", 0.6], ["perno", "zinc", [0, 3, -2.6], "+y", 0.6]], S,
       ("Bloque de hule entre dos piezas de hierro.", "Sostiene el motor y filtra la vibración.", "Va a cada lado del bloque, sobre el chasis."), [(18, -4.6, 3), (-18, -4.6, 3)], ["bloque"], sujeta="4 pernos cada uno", **M)

cable("arnesMotor", "Arnés del motor", "arnes", "Encendido", [del_motor(*p) for p in ((2, 40, -25), (9, 42, -20), (11, 44.4, -10), (11, 44.4, 4), (10, 40, 17))] + [None] + [del_motor(*p) for p in ((2, 40, -25), (-9, 42, -20), (-11, 44.4, -10), (-11, 44.4, 4), (-10, 40, 17))],
      ("Mazo de cables con cinta protectora.", "Lleva las señales de sensores, bobinas e inyectores a la computadora.", "Va por los dos lados de la cámara de admisión."), ["plenum"], "motor", rollo=(18, 2.8, 14))
