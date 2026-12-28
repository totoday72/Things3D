"""Motor LS1: V8 de 5.7 litros (5665 cc, 99 x 92 mm), 16 valvulas, 345 hp a 5600 rpm."""
from math import asin, cos, degrees, radians, sin, sqrt

from ._corvette import forma, pieza, varias

M = {"grupos": "motor", "marco": "vMotor"}
PASO, DECK, MANIVELA, BIELA = 11.18, 23.47, 4.6, 15.5
FILAS = [k * PASO for k in (1.5, 0.5, -0.5, -1.5)]
APOYOS = [k * PASO for k in (2, 1, 0, -1, -2)]
MUNON = (45, 315, 135, 225)
# sufijo, texto, marco del cilindro, marco de las valvulas, signo, primer cilindro
BANCADAS = (("Izq", "izquierda", "vIzq", "vValIzq", -1, 1), ("Der", "derecha", "vDer", "vValDer", 1, 2))


def armada(clave, nombre, dibujo, seccion, info, apoyos=(), **o):
    pieza(clave, nombre, dibujo, seccion, info, apoyos, **{**M, **o})


def simple(clave, nombre, figuras, seccion, info, apoyos=(), **o):
    forma(clave, nombre, figuras, seccion, info, apoyos, **{**M, **o})


def r3(v):
    return round(v, 3)


# ---------- Bloque ----------
S = "Bloque y cigüeñal"
armada("bloque", "Bloque de cilindros", "cvBloque", S, ("Bloque de aluminio en V a 90 grados, con camisas de hierro. Baja más allá del cigüeñal.", "Contiene los ocho cilindros y sostiene el cigüeñal.", "Va detrás del eje delantero, a lo largo."), sujeta="4 pernos a los soportes")
varias("cojineteSup", "Cojinete superior de bancada", "sfCasquete", S, ("Media luna de metal blando.", "Deja girar el cigüeñal sobre una película de aceite.", "Va en el bloque."), [(0, 0, r3(z)) for z in APOYOS], ["bloque"], args=(3.45, 2.2, False), tapa=["ciguenal"], **M)
armada("ciguenal", "Cigüeñal", "cvCiguenal", S, ("Eje de hierro nodular con cuatro muñones a 90 grados, contrapesos y una rueda dentada para el sensor.", "Convierte el sube y baja de los pistones en giro.", "Va en el centro del bloque, sobre cinco apoyos."), [f"cojineteSup{i}" for i in range(1, 6)])
varias("cojineteInf", "Cojinete inferior de bancada", "sfCasquete", S, ("Media luna de metal blando.", "Completa el apoyo del cigüeñal por debajo.", "Va en la tapa de bancada."), [(0, 0, r3(z)) for z in APOYOS], ["ciguenal"], args=(3.45, 2.2, True), **M)
varias("tapaBancada", "Tapa de bancada", "cvTapaBancada", S, ("Puente de acero con seis pernos: cuatro por debajo y dos por los lados.", "Sujeta el cigüeñal contra el bloque.", "Va debajo de cada apoyo."), [(0, 0, r3(z)) for z in APOYOS], lambda i: [f"cojineteInf{i + 1}"], sujeta="6 pernos cada una (30 en total)", **M)
varias("tapon", "Tapón de agua del bloque", [["x", "zinc", 1.7, 0.5], ["x", "zinc", 1.3, 0.2, [0.2, 0, 0]]], S, ("Disco de acero a presión.", "Cierra los huecos de fundición del bloque.", "Va en los costados del bloque."), [(s * 14.4, 6.6, z) for s in (1, -1) for z in (-11, 0, 11)], ["bloque"], giros=[(0, 0, 45 * s) for s in (1, -1) for _ in range(3)], **M)
varias("golpeteo", "Sensor de golpeteo", "cvSensorGolpeteo", S, ("Sensor que escucha vibraciones.", "Avisa si la gasolina detona, para corregir la chispa.", "Va en el valle del bloque, bajo la admisión."), [(0, 20.4, -7), (0, 20.4, 7)], ["tapaValle"], sujeta="su propia rosca", grupos=("motor", "electrico"), marco="vMotor")

# ---------- Distribucion ----------
S = "Distribución"
armada("arbolLevas", "Árbol de levas", "cvArbolLevas", S, ("Eje de acero con dieciséis levas y cinco apoyos.", "Abre todas las válvulas en el momento justo.", "Va en el centro del bloque, sobre el cigüeñal."), ["bloque"], pos=(0, 12.48, 0))
varias("cojineteLeva", "Cojinete del árbol de levas", [["torno", "laton", [[2.76, -1], [2.98, -1], [2.98, 1], [2.76, 1], [2.76, -1]]]], S, ("Anillo de metal blando.", "Deja girar el árbol de levas.", "Va a presión en el bloque."), [(0, 12.48, r3(z)) for z in APOYOS], ["bloque"], tapa=["arbolLevas"], **M)
armada("placaLevas", "Placa de retención del árbol de levas", "cvPlacaLevas", S, ("Placa de acero.", "Impide que el árbol se mueva a lo largo.", "Va al frente del bloque."), ["arbolLevas"], pos=(0, 12.48, 0), sujeta="4 pernos")
armada("engraneCiguenal", "Engrane del cigüeñal", "cvEngraneTiempo", S, ("Rueda de 21 dientes.", "Mueve la cadena.", "Va en la punta del cigüeñal."), ["ciguenal"], args=(21, 2.75, 2.42))
armada("engraneLevas", "Engrane del árbol de levas", "cvEngraneTiempo", S, ("Rueda de 42 dientes.", "Gira a la mitad de vueltas que el cigüeñal.", "Va en la punta del árbol de levas."), ["placaLevas"], args=(42, 5.05, 1.2), pos=(0, 12.48, 0), sujeta="3 pernos")
armada("cadena", "Cadena de distribución", "cvCadena", S, ("Cadena corta de rodillos.", "Sincroniza las válvulas con los pistones. No lleva mantenimiento.", "Une los dos engranes."), ["engraneCiguenal", "engraneLevas"])
armada("amortCadena", "Guía de la cadena", "cvAmortCadena", S, ("Patín de nailon.", "Evita que la cadena vibre.", "Va a un lado de la cadena."), ["cadena"], sujeta="2 pernos")

# ---------- Pistones, culatas y valvulas ----------
for suf, texto, marco, mval, a, primero in BANCADAS:
    B = {"grupos": "motor", "marco": marco}
    S = f"Pistones, bancada {texto}"
    cil = [primero + 2 * i for i in range(4)]
    zs = [r3(z - a * 1.2) for z in FILAS]
    sig = [1 if i % 2 else -1 for i in range(4)]
    for i, n in enumerate(cil):
        d = radians(MUNON[i] - (45 if a < 0 else 135))
        alto = r3(MANIVELA * cos(d) + sqrt(BIELA ** 2 - (MANIVELA * sin(d)) ** 2))
        g = r3(degrees(asin(-MANIVELA * sin(d) / BIELA)))
        p, Q = (0, alto, zs[i]), {"cantidad": 8, **B}
        pieza(f"anillos{n}", f"Juego de anillos {n}", "cvAnillos", S, ("Dos anillos de compresión y uno de aceite.", "Sellan la cámara y raspan el aceite.", "Van en las ranuras del pistón."), [f"piston{n}"], pos=p, tipo="anillos", **Q)
        pieza(f"piston{n}", f"Pistón {n}", "cvPiston", S, ("Pistón de aluminio de 99 mm con cabeza plana.", "Recibe la fuerza de la explosión.", f"Va en el cilindro {n}, bancada {texto}."), [f"biela{n}"], pos=p, tipo="piston", **Q)
        pieza(f"pasador{n}", f"Pasador del pistón {n}", "cvPasador", S, ("Tubo de acero pulido.", "Une el pistón con la biela.", "Atraviesa el pistón."), [f"piston{n}"], pos=p, tipo="pasador", **Q)
        pieza(f"cojineteBiela{n}", f"Cojinetes de biela {n}", "cvForma", S, ("Par de medias lunas.", "Dejan girar la biela sobre el cigüeñal.", "Van en la cabeza de la biela."), ["ciguenal"], args=([["torno", "aluminio", [[2.68, -1.05], [2.86, -1.05], [2.86, 1.05], [2.68, 1.05], [2.68, -1.05]]]], {}, 1), pos=(r3(-MANIVELA * sin(d)), r3(MANIVELA * cos(d)), zs[i]), tipo="cojineteBiela", **Q)
        pieza(f"biela{n}", f"Biela {n}", "cvBiela", S, ("Barra de acero sinterizado con forma de I.", "Lleva la fuerza del pistón al cigüeñal.", "Va entre el pistón y su muñón."), [f"cojineteBiela{n}"], pos=p, giro=(0, 0, g), tipo="biela", **Q)
        pieza(f"tapaBiela{n}", f"Tapa de biela {n}", "cvTapaBiela", S, ("Parte de la misma biela, separada por fractura para que encaje perfecto.", "Cierra la biela alrededor del muñón.", "Va por debajo de la biela."), [f"biela{n}"], pos=p, giro=(0, 0, g), tipo="tapaBiela", sujeta="2 pernos cada una", **Q)
    S = f"Culata {texto}"
    pist = [f"piston{n}" for n in cil]
    pieza(f"junta{suf}", f"Junta de culata {texto}", "cvJuntaCulata", S, ("Junta de varias capas.", "Sella los cilindros, el agua y el aceite.", "Va entre el bloque y la culata."), ["bloque", *pist], args=(a,), cantidad=2, **B)
    pieza(f"culata{suf}", f"Culata {texto}", "cvCulata", S, ("Tapa de aluminio con conductos altos y rectos, iguales entre sí.", "Forma las cámaras donde se quema la mezcla.", "Va sobre su bancada."), [f"junta{suf}"], args=(a,), cantidad=2, tapa=[f"junta{suf}", *pist] + [f"{k}{n}" for n in cil for k in ("anillos", "pasador")], sujeta="10 pernos grandes y 5 pequeños", **B)
    for j in range(10):
        fila, z = j // 5, [-22.36, -11.18, 0, 11.18, 22.36][j % 5]
        pieza(f"pernoCulata{suf}{j + 1}", f"Perno de culata {texto} {j + 1}", "cvPernoCulata", S, ("Perno largo de un solo uso.", "Aprieta la culata contra el bloque.", "Va por dentro de la culata."), [f"culata{suf}"], args=(15 if fila else 11,), pos=((5.6 if fila else -5.6), DECK + 8.4, r3(z - a * 1.2) * 0.96), cantidad=10, tipo=f"pernoCulata{'L' if fila else 'C'}", **B)
    guardados = []
    for i, n in enumerate(cil):
        for e, (v, que, r) in enumerate((("Adm", "admisión", 2.54), ("Esc", "escape", 1.97))):
            k, zz = f"{v}{n}", r3(zs[i] + sig[i] * (2.5 if not e else -2.5))
            zl = r3(zs[i] + sig[i] * (2.35 if not e else -2.35))
            V, cual = {"grupos": "motor", "marco": mval, "pos": (0, 0, zz)}, f"{que} del cilindro {n}"
            pieza(f"valvula{k}", f"Válvula de {cual}", "cvValvula", S, (f"Válvula de acero de {('50.8', '39.4')[e]} mm.", ("Deja entrar aire y gasolina.", "Deja salir los gases quemados.")[e], "Entra por debajo de la culata."), [f"culata{suf}"], args=(r,), cantidad=8, tipo=f"valvula{v}", **V)
            for cl, nom, dib, ap, inf in (("sello", "Sello", "cvSelloValvula", "valvula", ("Capuchón de hule con asiento de acero.", "Impide que el aceite baje al cilindro.", "Va en la guía de la válvula.")),
                                          ("resorte", "Resorte", "cvResorteValvula", "sello", ("Resorte de acero.", "Cierra la válvula.", "Va alrededor del vástago.")),
                                          ("platillo", "Platillo", "cvPlatillo", "resorte", ("Disco de acero.", "Une el resorte con la válvula.", "Va arriba del resorte.")),
                                          ("seguros", "Seguros", "cvSeguros", "platillo", ("Dos medias lunas cónicas.", "Traban el platillo en el vástago.", "Van en la punta de la válvula."))):
                pieza(f"{cl}{k}", f"{nom} de la válvula de {cual}", dib, S, inf, [f"{ap}{k}"], cantidad=16, tipo=cl, **V)
                guardados.append(f"{cl}{k}")
            W = {**B, "cantidad": 16}
            pieza(f"taque{k}", f"Taqué de {cual}", "cvTaque", S, ("Cilindro hidráulico con un rodillo.", "Sigue la leva y quita el juego solo.", "Va en el bloque, sobre el árbol de levas."), ["arbolLevas"], pos=(a * 8.825, 9.825, zl), tipo="taque", **W)
            pieza(f"varilla{k}", f"Varilla de empuje de {cual}", "cvVarilla", S, ("Tubo delgado de acero.", "Lleva el empuje del taqué al balancín, y también aceite.", "Atraviesa la culata."), [f"taque{k}", f"culata{suf}"], pos=(a * 8.825, 16.0, zl), giro=(0, 0, a * 8.5), tipo="varilla", **W)
            pieza(f"balancin{k}", f"Balancín de {cual}", "cvBalancin", S, ("Palanca de acero con agujas, relación 1.7 a 1.", "Empuja la válvula cuando sube la varilla.", "Va sobre su pedestal."), [f"varilla{k}", f"seguros{k}", f"pedestal{suf}"], args=(a,), pos=(a * 4.5, DECK + 12.1, zl), tipo="balancin", sujeta="1 perno", **W)
            guardados += [f"varilla{k}", f"balancin{k}"]
    for j in range(2):
        pieza(f"guiaTaques{suf}{j + 1}", f"Guía de taqués {texto} {j + 1}", "cvGuiaTaques", S, ("Bandeja de nailon con cuatro huecos.", "Evita que los taqués giren.", "Va en el bloque, bajo la culata."), [f"taque{v}{cil[c]}" for c in (2 * j, 2 * j + 1) for v in ("Adm", "Esc")], pos=(a * 8.825, 13.2, r3((zs[2 * j] + zs[2 * j + 1]) / 2)), cantidad=4, tipo="guiaTaques", sujeta="1 perno", **B)
    pieza(f"pedestal{suf}", f"Pedestal de balancines {texto}", "cvPedestal", S, ("Riel de aluminio.", "Alinea los ocho balancines.", "Va sobre la culata."), [f"culata{suf}"], args=(a,), cantidad=2, **B)
    pieza(f"juntaTapa{suf}", f"Junta de la tapa de balancines {texto}", "cvJuntaTapa", S, ("Empaque de hule.", "Evita fugas de aceite.", "Va en la ranura de la tapa."), [f"culata{suf}", *[f"balancin{v}{n}" for v in ("Adm", "Esc") for n in cil]], args=(a,), cantidad=2, **B)
    pieza(f"tapa{suf}", f"Tapa de balancines {texto}", "cvTapaBalancines", S, ("Tapa de aluminio.", "Cubre los balancines y sostiene las bobinas.", "Va arriba de la culata."), [f"juntaTapa{suf}"], args=(a,), tapa=[*guardados, f"pedestal{suf}", f"juntaTapa{suf}"] + [f"pernoCulata{suf}{j}" for j in range(1, 11)], sujeta="pernos", **B)
    S = "Encendido"
    pieza(f"soporteBobinas{suf}", f"Soporte de bobinas {texto}", "cvSoporteBobinas", S, ("Lámina de acero.", "Sujeta cuatro bobinas.", "Va sobre la tapa de balancines."), [f"tapa{suf}"], args=(a,), cantidad=2, sujeta="5 pernos", **B)
    for i, n in enumerate(cil):
        E = {"grupos": ("motor", "electrico"), "marco": marco, "cantidad": 8}
        zb = r3(zs[i] + sig[i] * 2.7)
        pieza(f"bujia{n}", f"Bujía {n}", "cvBujia", S, ("Bujía con punta de platino.", "Enciende la mezcla con una chispa.", f"Va en el cilindro {n}. Orden de encendido: 1-8-7-2-6-5-4-3."), [f"culata{suf}"], args=(a,), pos=(0, 0, zb), tipo="bujia", sujeta="su propia rosca", **E)
        pieza(f"bobina{n}", f"Bobina {n}", "cvBobina", S, ("Transformador pequeño, uno por cilindro.", "Convierte 12 voltios en miles para la chispa.", "Va en su soporte, cerca de la bujía."), [f"soporteBobinas{suf}"], args=(a,), pos=(0, 0, zs[i]), tipo="bobina", sujeta="2 pernos", **E)
        pieza(f"cableBujia{n}", f"Cable de bujía {n}", "cvCableBujia", S, ("Cable corto con funda contra el calor.", "Lleva la chispa de la bobina a la bujía.", "Va por fuera de la tapa."), [f"bobina{n}", f"bujia{n}"], args=(a, sig[i] * 2.7), pos=(0, 0, zs[i]), tipo=f"cableBujia{sig[i]}", **E)

# ---------- Lubricacion ----------
S = "Lubricación"
armada("bombaAceite", "Cuerpo de la bomba de aceite", "cvBombaAceite", S, ("Caja de aluminio.", "Aloja los rotores que mueven el aceite.", "Va al frente, alrededor del cigüeñal."), ["engraneCiguenal", "cadena"], sujeta="4 pernos")
armada("rotorInt", "Rotor interior de la bomba", "cvRotor", S, ("Engrane montado en el cigüeñal.", "Gira y empuja el aceite.", "Va dentro de la bomba."), ["bombaAceite"], args=(False,))
armada("rotorExt", "Rotor exterior de la bomba", "cvRotor", S, ("Aro con lóbulos por dentro.", "Forma las cámaras que mueven el aceite.", "Rodea al rotor interior."), ["rotorInt"], args=(True,))
armada("tapaBombaAceite", "Tapa de la bomba de aceite", "cvTapaBombaAceite", S, ("Tapa de aluminio.", "Cierra la bomba.", "Va al frente de los rotores."), ["rotorExt"], sujeta="7 tornillos", tapa=["rotorInt", "rotorExt"])
armada("salpicadero", "Bandeja salpicadera", "cvSalpicadero", S, ("Lámina con ranuras.", "Evita que el cigüeñal bata el aceite.", "Va bajo las tapas de bancada."), [f"tapaBancada{i}" for i in range(1, 6)] + [f"tapaBiela{i}" for i in range(1, 9)], sujeta="tuercas en los pernos de bancada")
armada("colador", "Colador de aceite", "cvColador", S, ("Tubo con malla.", "Toma el aceite del fondo.", "Va dentro del cárter."), ["salpicadero", "bombaAceite"], sujeta="2 pernos")
armada("juntaCarter", "Junta del cárter", "cvJuntaCarter", S, ("Marco de aluminio con borde de hule. Se puede volver a usar.", "Evita fugas de aceite.", "Va entre el bloque y el cárter."), ["bloque", "colador"])
armada("carter", "Cárter", "cvCarter", S, ("Bandeja de aluminio con dos alas a los lados, llamada «alas de murciélago».", "Guarda el aceite. Es baja y ancha para que el motor vaya cerca del piso.", "Va hasta abajo y refuerza el bloque."), ["juntaCarter"], tapa=["salpicadero", "colador", "juntaCarter", *[f"{k}{i}" for k in ("tapaBancada", "cojineteInf") for i in range(1, 6)], *[f"tapaBiela{i}" for i in range(1, 9)]], sujeta="pernos en todo el borde")
armada("filtroAceite", "Filtro de aceite", "cvFiltro", S, ("Cartucho con papel filtrante.", "Retiene la suciedad del aceite.", "Se enrosca atrás, en el cárter."), ["carter"], pos=(15.4, -11.6, -17), giro=(180, 0, 0))
simple("taponDrenaje", "Tapón de drenaje", [["y", "zinc", 1.3, 0.8, [0, -0.6, 0], 1.3, 6], ["y", "acero", 0.7, 1.6, [0, 0.5, 0]]], S, ("Tornillo con empaque.", "Permite sacar el aceite usado.", "Va en el fondo del cárter."), ["carter"], pos=(0, -19.2, -12))
simple("sensorNivel", "Sensor de nivel de aceite", [["x", "zinc", 1.2, 1, [0, 0, 0], 1.2, 6], ["x", "negro", 1, 2.6, [1.6, 0, 0]]], S, ("Flotador con interruptor.", "Avisa en el tablero si falta aceite.", "Va en un costado del cárter."), ["carter"], pos=(-19.6, -14.4, -4), giro=(0, 180, 0), sujeta="su propia rosca", grupos=("motor", "electrico"))
armada("sensorPresionAceite", "Sensor de presión de aceite", "cvSensorTubo", S, ("Sensor de presión.", "Mueve la aguja de aceite del tablero.", "Va atrás, arriba del bloque."), ["tapaTrasera"], args=(3,), pos=(3.4, 21.4, -21.4), giro=(-90, 0, 0), sujeta="su propia rosca", grupos=("motor", "electrico"))
armada("tuboNivel", "Varilla y tubo del nivel", "cvTubo", S, ("Varilla flexible con marcas dentro de un tubo.", "Permite medir el aceite.", "Va por el lado derecho."), ["carter"], args=([[-14.6, -7, 2], [-19.6, 2, 3], [-26, 14, 8], [-28.4, 26, 9]], 0.45), sujeta="1 perno")
simple("tapaAceite", "Tapón de llenado de aceite", [["y", "plastico", 2.4, 1.6], ["caja", "plastico", [4.4, 1.4, 1], [0, 1.2, 0], 0.3]], S, ("Tapa plástica con rosca.", "Cierra la boca por donde se agrega aceite.", "Va en la tapa de balancines derecha."), ["tapaDer"], pos=(-2.2, DECK + 18, 19), marco="vDer")

# ---------- Tapas ----------
S = "Tapas del bloque"
armada("tapaDelantera", "Tapa delantera", "cvTapaDelantera", S, ("Tapa de aluminio.", "Cubre la cadena y la bomba de aceite.", "Va al frente del bloque."), ["tapaBombaAceite", "amortCadena"], sujeta="8 pernos", tapa=["engraneCiguenal", "engraneLevas", "cadena", "amortCadena", "placaLevas", "bombaAceite", "tapaBombaAceite"])
armada("retenDel", "Retén delantero del cigüeñal", "reten", S, ("Aro de hule con labio.", "Evita que el aceite salga hacia las poleas.", "Va en la tapa delantera."), ["tapaDelantera"], args=(4.3, 3.45, 0.8), pos=(0, 0, 30.6))
armada("tapaTrasera", "Tapa trasera con retén", "cvTapaTrasera", S, ("Tapa de aluminio con un sello de hule.", "Cierra la parte trasera del bloque.", "Va delante del volante de inercia."), ["ciguenal"], sujeta="12 pernos")
armada("tapaValle", "Tapa del valle", "cvTapaValle", S, ("Tapa de aluminio.", "Cierra el centro de la V y lleva los sensores de golpeteo.", "Va bajo el múltiple de admisión."), ["arbolLevas", *[f"taque{v}{n}" for v in ("Adm", "Esc") for n in range(1, 9)]], sujeta="10 pernos", tapa=["arbolLevas"])
armada("sensorCiguenal", "Sensor del cigüeñal", "cvSensorTubo", S, ("Sensor magnético.", "Dice a la computadora la posición y la velocidad del motor.", "Va en el lado derecho, atrás, junto al arranque."), ["bloque", "ciguenal"], args=(4,), pos=(-13.4, 2.6, -21.4), giro=(0, -90, 0), sujeta="1 perno", grupos=("motor", "electrico"))
armada("sensorLevas", "Sensor del árbol de levas", "cvSensorTubo", S, ("Sensor magnético.", "Dice qué cilindro está en compresión.", "Va arriba y atrás del bloque."), ["bloque", "arbolLevas"], args=(5,), pos=(-3, 20.6, -21.8), giro=(-90, 0, 0), sujeta="1 perno", grupos=("motor", "electrico"))

# ---------- Admision ----------
S = "Admisión y combustible"
for suf, texto, marco, mval, a, primero in BANCADAS:
    pieza(f"juntaAdm{suf}", f"Juntas de admisión, culata {texto}", "cvJuntaAdm", S, ("Cuatro aros de hule naranja.", "Evitan entradas de aire.", "Van entre la culata y el múltiple."), [f"culata{suf}"], args=(a,), grupos="motor", marco=marco, cantidad=2)
armada("multiple", "Múltiple de admisión", "cvMultiple", S, ("Pieza de nailon con ocho conductos largos y curvos.", "Reparte el aire entre los cilindros. El nailon lo mantiene fresco.", "Va arriba, entre las dos culatas."), ["juntaAdmIzq", "juntaAdmDer", "tapaValle", "golpeteo1", "golpeteo2"], tapa=["juntaAdmIzq", "juntaAdmDer", "golpeteo1", "golpeteo2"], sujeta="10 pernos")
for suf, texto, marco, mval, a, primero in BANCADAS:
    for i, z in enumerate(FILAS):
        n, s = primero + 2 * i, 1 if i % 2 else -1
        armada(f"inyector{n}", f"Inyector {n}", "cvInyector", S, ("Válvula eléctrica muy fina con dos anillos O.", "Rocía la gasolina hacia la válvula de admisión.", f"Apunta al cilindro {n}."), ["multiple"], args=(a,), pos=(0, 0, r3(z - a * 1.2 + s * 2.6)), cantidad=8, tipo=f"inyector{suf}", grupos=("motor", "electrico"))
armada("rielInyectores", "Riel de inyectores", "cvRielInyectores", S, ("Dos tubos unidos por delante y por detrás.", "Reparte la gasolina a los ocho inyectores.", "Va a los lados del múltiple."), [f"inyector{n}" for n in range(1, 9)], sujeta="4 pernos")
armada("acelerador", "Cuerpo de aceleración electrónico", "cvAcelerador", S, ("Tubo de aluminio de 75 mm con una mariposa y un motor.", "Regula el aire que entra. No lleva cable: lo mueve la computadora.", "Va al frente del múltiple."), ["multiple"], pos=(0, 30.2, 27.7), sujeta="3 pernos", grupos=("motor", "electrico"))
armada("sensorMap", "Sensor de presión del múltiple", "cvSensorTubo", S, ("Sensor de presión.", "Mide el vacío del múltiple.", "Va atrás del múltiple."), ["multiple"], args=(2,), pos=(0, 34, -20), giro=(-90, 0, 0), sujeta="1 seguro", grupos=("motor", "electrico"))
simple("valvulaPcv", "Válvula y manguera PCV", [["tubo", "hule", [[-9, 31, -18], [-5, 35, -22], [0, 34, -23], [4, 32, -20]], 0.7], ["y", "negro", 1, 2.6, [-9, 30.6, -18]]], S, ("Válvula de una vía con manguera.", "Devuelve los vapores de aceite a la admisión.", "Va detrás del múltiple."), ["multiple"])

# ---------- Escape del motor ----------
S = "Escape del motor"
for suf, texto, marco, mval, a, primero in BANCADAS:
    lado = "derecho" if a > 0 else "izquierdo"
    pieza(f"juntaEsc{suf}", f"Junta de escape {'derecha' if a > 0 else 'izquierda'}", "cvJuntaEsc", S, ("Lámina de acero de varias capas.", "Evita fugas de gases.", "Va entre la culata y el múltiple de escape."), [f"culata{suf}"], args=(a,), grupos="motor", marco=marco, cantidad=2)
    armada(f"multipleEsc{suf}", f"Múltiple de escape {lado}", "cvMultipleEsc", S, ("Cuatro tubos de acero inoxidable.", "Junta los gases de cuatro cilindros.", f"Va por el lado {lado} del motor."), [f"juntaEsc{suf}"], args=(a,), sujeta="6 pernos", tapa=[f"juntaEsc{suf}"])

# ---------- Accesorios ----------
S = "Accesorios y correas"
ACC = {"agua": (0, 15.4), "alternador": (18.6, 19), "direccion": (19.6, 4.6), "loca": (-10.6, 14.2), "tensor": (9.6, 9.6), "aire": (-17, -5.6), "tensorA": (-14.4, 5)}
armada("damper", "Polea amortiguadora del cigüeñal", "cvDamper", S, ("Polea con un aro de hule.", "Mueve las dos correas y absorbe vibraciones.", "Va en la punta del cigüeñal."), ["retenDel"])
armada("pernoDamper", "Perno de la polea", "cvPernoDamper", S, ("Perno grande de un solo uso.", "Aprieta la polea contra el cigüeñal.", "Va al centro de la polea."), ["damper"])
armada("bombaAgua", "Bomba de agua", "cvBombaAgua", S, ("Bomba de aluminio con dos salidas.", "Hace circular el refrigerante por las dos bancadas.", "Va al frente del bloque."), ["tapaDelantera", "culataIzq", "culataDer"], sujeta="6 pernos y 2 juntas")
armada("termostato", "Termostato con su caja", "cvTermostato", S, ("Válvula de cera dentro de una tapa de aluminio.", "Deja pasar el agua del radiador cuando el motor se calienta.", "Va en la entrada de la bomba."), ["bombaAgua"], pos=(-8.6, 9.2, 30.6), sujeta="2 pernos")
armada("poleaAgua", "Polea de la bomba de agua", "cvPolea", S, ("Polea de seis canales.", "Mueve la bomba.", "Va en el eje de la bomba."), ["bombaAgua"], args=(5.4, 6, False, 32.2), pos=(*ACC["agua"], 0), sujeta="a presión")
armada("sensorAgua", "Sensor de temperatura del motor", "cvSensorTubo", S, ("Resistencia que cambia con el calor.", "Informa la temperatura a la computadora y al tablero.", "Va al frente de la culata izquierda."), ["culataIzq"], args=(3,), pos=(19.4, 23.4, 23.2), sujeta="su propia rosca", grupos=("motor", "electrico"))
simple("tuboVapor", "Tubo de purga de vapor", [["tubo", "acero", [[17, 27, 20], [10, 30, 23], [0, 26, 23.6], [-10, 30, 23], [-17, 27, 20]], 0.4], ["tubo", "acero", [[17, 27, -20], [8, 25, -22], [-8, 25, -22], [-17, 27, -20]], 0.4]], S, ("Tubos delgados de acero.", "Sacan las burbujas de aire de las culatas.", "Van adelante y atrás del múltiple."), ["culataIzq", "culataDer"], sujeta="4 pernos")
armada("soporteAccIzq", "Soporte del alternador y la bomba", "cvSoporteAcc", S, ("Soporte de aluminio.", "Sujeta el alternador, la bomba de dirección y el tensor.", "Va al frente, del lado del conductor."), ["culataIzq", "bloque"], args=(1,), sujeta="4 pernos")
armada("alternador", "Alternador", "sfAlternador", S, ("Generador de 110 amperios.", "Carga la batería y alimenta los equipos.", "Va arriba, del lado del conductor."), ["soporteAccIzq"], pos=(*ACC["alternador"], 9), sujeta="2 pernos", grupos=("motor", "electrico"))
armada("poleaAlternador", "Polea del alternador", "cvPolea", S, ("Polea de seis canales.", "Recibe el giro de la correa.", "Va en el eje del alternador."), ["alternador"], args=(3.1, 6, False, 32.2), pos=(*ACC["alternador"], 0), sujeta="1 tuerca")
armada("bombaDireccion", "Bomba de la dirección", "sfBombaDireccion", S, ("Bomba hidráulica.", "Da presión al aceite que suaviza el volante.", "Va abajo del alternador."), ["soporteAccIzq"], pos=(*ACC["direccion"], 6.4), sujeta="3 pernos", grupos=("motor", "chasis"))
armada("poleaDireccion", "Polea de la bomba de dirección", "cvPolea", S, ("Polea de seis canales.", "Mueve la bomba.", "Va en el eje de la bomba."), ["bombaDireccion"], args=(6.4, 6, False, 32.2), pos=(*ACC["direccion"], 0), sujeta="a presión")
armada("tensor", "Tensor de la correa principal", "cvTensor", S, ("Brazo con un resorte fuerte.", "Mantiene tirante la correa.", "Va al centro, sobre el cigüeñal."), ["soporteAccIzq", "bombaAgua"], args=(150,), pos=(11.6, 13, 0), sujeta="2 pernos")
armada("poleaTensor", "Polea del tensor", "cvPolea", S, ("Polea lisa con rodamiento.", "Empuja la correa por el lomo.", "Va en el brazo del tensor."), ["tensor"], args=(3.6, 6, True, 32.2), pos=(*ACC["tensor"], 0), sujeta="1 perno")
armada("poleaLoca", "Polea guía", "cvPolea", S, ("Polea con rodamiento.", "Guía la correa.", "Va del lado derecho de la bomba de agua."), ["bombaAgua"], args=(3.6, 6, False, 32.2), pos=(*ACC["loca"], 0), sujeta="1 perno")
armada("correa", "Correa principal", "cvCorrea", S, ("Correa larga de seis canales.", "Mueve la bomba de agua, el alternador y la bomba de dirección.", "Va al frente del motor."), ["damper", "poleaAgua", "poleaAlternador", "poleaDireccion", "poleaTensor", "poleaLoca"])
armada("soporteAccDer", "Soporte del compresor", "cvSoporteAcc", S, ("Soporte de aluminio.", "Sujeta el compresor del aire acondicionado.", "Va abajo, del lado derecho."), ["bloque"], args=(-1,), sujeta="4 pernos")
armada("compresorAire", "Compresor del aire acondicionado", "sfCompresorAire", S, ("Compresor con embrague magnético.", "Comprime el gas refrigerante.", "Va abajo, del lado del acompañante."), ["soporteAccDer"], pos=(-17, -5.6, 6.4), sujeta="4 pernos", grupos=("motor", "electrico"))
armada("poleaAire", "Polea del compresor", "cvPolea", S, ("Polea de cuatro canales.", "Gira libre hasta que el embrague la conecta.", "Va en el compresor."), ["compresorAire"], args=(5.8, 4, False, 35.4), pos=(*ACC["aire"], 0), sujeta="1 seguro")
armada("tensorAire", "Tensor de la correa del aire", "cvPolea", S, ("Polea lisa con ajuste.", "Mantiene tirante la correa.", "Va entre el cigüeñal y el compresor."), ["soporteAccDer"], args=(3, 6, True, 35.4), pos=(*ACC["tensorA"], 0), sujeta="1 perno")
armada("correaAire", "Correa del aire acondicionado", "cvCorreaAire", S, ("Segunda correa, de cuatro canales.", "Solo mueve el compresor.", "Va delante de la correa principal."), ["correa", "poleaAire", "tensorAire"])
S = "Volante y arranque"
armada("volanteMotor", "Volante de inercia", "cvVolanteMotor", S, ("Disco pesado de hierro con una corona dentada.", "Suaviza el giro del motor y recibe el disco del embrague.", "Va detrás del cigüeñal."), ["tapaTrasera"], sujeta="6 pernos", grupos=("motor", "transmision"))
simple("cojinetePiloto", "Cojinete piloto", [["torno", "laton", [[0.8, -1], [2, -1], [2, 1], [0.8, 1], [0.8, -1]]]], S, ("Cojinete pequeño.", "Centra la punta del eje que va hacia la caja.", "Va dentro del cigüeñal."), ["ciguenal"], pos=(0, 0, -25.4), grupos=("motor", "transmision"))
simple("arranque", "Motor de arranque", [["z", "negroBrillante", 3.7, 12, [0, 0, -13]], ["z", "fundicionClara", 3.8, 4, [0, 0, -21]], ["z", "aceroPulido", 1.5, 2.4, [0, 0, -24.2], 1.5, 12], ["z", "zinc", 2.2, 9, [3.4, 4.6, -14]], ["z", "cobre", 0.5, 1.6, [3.4, 5.4, -9]]], S, ("Motor eléctrico con un piñón que sale al girar la llave.", "Hace girar el volante para encender el motor.", "Va abajo, del lado derecho."), ["volanteMotor", "bloque"], pos=(-15.8, -11.4, 0), sujeta="2 pernos", grupos=("motor", "electrico"))
