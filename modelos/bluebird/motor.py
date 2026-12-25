"""Motores diesel de seis cilindros en linea: International DT466E y Cummins ISL de 8.9 litros."""
from math import asin, cos, degrees, radians, sin, sqrt

from ._bus import anillo

MUNON = (0, 120, 240, 240, 120, 0)      # encendido 1-5-3-6-2-4
TAPA = 14                               # alto de la culata
LEVA = (11.4, 11)


def agregar(d):
    m, b, C = d.motor, d.b, d.con_cofre
    G = {"grupos": "motor", "marco": m.marco}
    h, D, zc = m.medio, m.deck, [(2.5 - i) * m.paso for i in range(6)]
    apoyos_z = [m.paso * 3 - i * m.paso for i in range(7)]
    marca = "International" if C else "Cummins"

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})

    def forma(clave, nombre, figuras, info, apoyos=(), **o):
        d.forma(clave, nombre, figuras, S, info, apoyos, **{**G, **o})

    def varias(clave, nombre, dibujo, info, pos, apoyos=(), **o):
        d.varias(clave, nombre, dibujo, S, info, pos, apoyos, **{**G, **o})

    # ---------- Bloque ----------
    S = "Bloque y cigüeñal"
    pieza("bloque", "Bloque de cilindros", "bbBloque", (f"Bloque de hierro fundido del motor {marca}, con seis cilindros en línea.", "Contiene los cilindros y sostiene el cigüeñal y el árbol de levas.",
          "Va a lo largo del bus, " + ("bajo el cofre." if C else "en la parte trasera, detrás del eje.")), args=[b])
    varias("tapon", "Tapón de agua del bloque", [["x", "zinc", 2.6, 0.6], ["x", "zinc", 2, 0.3, [0.2, 0, 0]]], ("Disco de acero a presión.", "Cierra los huecos de fundición del bloque.", "Va en el costado del bloque."),
           [(12.6, D - 12, z) for z in zc], ["bloque"])
    varias("selloCamisa", "Sellos de la camisa", "bbSelloCamisa", ("Dos anillos O de hule.", "Evitan que el agua baje al cárter.", "Van en las ranuras bajas de la camisa."), [(0, 0, z) for z in zc], ["bloque"], args=[b])
    varias("camisa", "Camisa de cilindro", "bbCamisa", ("Tubo de hierro reemplazable, mojado por el refrigerante.", "Forma la pared donde corre el pistón.", "Entra por arriba del bloque."),
           [(0, 0, z) for z in zc], lambda i: [f"selloCamisa{i + 1}"], args=[b])
    varias("surtidor", "Surtidor de enfriamiento del pistón", "bbSurtidor", ("Boquilla con un tubo curvo.", "Rocía aceite debajo del pistón para enfriarlo.", "Va dentro del bloque, bajo cada cilindro."), [(9, 9, z + 4) for z in zc], ["bloque"], giros=[(0, 180, 0)] * 6, sujeta="1 perno cada uno")
    varias("bujeLeva", "Buje del árbol de levas", [["torno", "laton", anillo(3.3, 2.95, -1.3, 1.3)]], ("Aro de metal blando.", "Deja girar el árbol de levas sobre aceite.", "Va a presión en el bloque."), [(*LEVA, z) for z in apoyos_z], ["bloque"])
    varias("cojineteSup", "Cojinete superior de bancada", "sfCasquete", ("Media luna de metal blando.", "Deja girar el cigüeñal sobre una película de aceite.", "Va en el bloque."), [(0, 0, z) for z in apoyos_z], ["bloque"], args=(4.9, 3, False), tapa=["ciguenal"])
    pieza("ciguenal", "Cigüeñal", "bbCiguenal", ("Eje forjado con seis muñones y doce contrapesos.", "Convierte el sube y baja de los pistones en giro.", "Va en el bloque, sobre siete apoyos."), [f"cojineteSup{i}" for i in range(1, 8)], args=[b])
    varias("arandelaEmpuje", "Arandela de empuje", [["torno", "laton", anillo(6.6, 4.8, -0.12, 0.12)]], ("Anillo de metal blando.", "Impide que el cigüeñal se mueva a lo largo.", "Va a los lados del apoyo central."), [(0, 0, 1.9), (0, 0, -1.9)], ["ciguenal"])
    varias("cojineteInf", "Cojinete inferior de bancada", "sfCasquete", ("Media luna de metal blando.", "Completa el apoyo del cigüeñal por debajo.", "Va en la tapa de bancada."), [(0, 0, z) for z in apoyos_z], ["ciguenal"], args=(4.9, 3, True))
    varias("tapaApoyo", "Tapa de bancada", "bbTapaApoyo", ("Puente de hierro.", "Sujeta el cigüeñal contra el bloque.", "Va debajo de cada apoyo."), [(0, 0, z) for z in apoyos_z], lambda i: [f"cojineteInf{i + 1}"], args=[b], sujeta="2 pernos cada una")
    pieza("retenTras", "Retén trasero del cigüeñal", "bbReten", ("Aro de hule con labio.", "Evita que el aceite salga hacia la caja.", "Va en la parte trasera del bloque."), ["ciguenal"], args=(8, 6.2, 1.4), pos=(0, 0, -h - 2))
    pieza("carcasaVolante", "Carcasa del volante", "bbCarcasaVolante", ("Carcasa grande de fundición.", "Une el motor con la caja automática y sostiene el arranque.", "Va en la cara trasera del motor."), ["retenTras"], args=[b], sujeta="9 pernos")
    pieza("placaFlexible", "Placa flexible con corona", "bbPlacaFlexible", ("Disco delgado de acero con corona dentada.", "Une el cigüeñal con el convertidor de par y recibe el arranque.", "Va atornillada al cigüeñal, dentro de la carcasa."), ["ciguenal", "carcasaVolante"], args=[b], sujeta="8 pernos")

    # ---------- Pistones ----------
    S = "Pistones y bielas"
    for i, z in enumerate(zc):
        n, a = i + 1, radians(MUNON[i])
        x, y = -m.mu * sin(a), m.mu * cos(a)
        alto, giro = y + sqrt(m.bi ** 2 - x ** 2), round(degrees(asin(x / m.bi)), 3)
        p, seis = (0, round(alto, 3), z), {"cantidad": 6}
        for mitad, k in (("Sup", False), ("Inf", True)):
            pieza(f"cojineteBiela{mitad}{n}", f"Cojinete {'inferior' if k else 'superior'} de biela {n}", "bbForma", ("Media luna de metal blando.", "Deja girar la biela sobre el cigüeñal.", "Va en la cabeza de la biela."), ["ciguenal"],
                  args=[[["torno", "aluminio", anillo(4.18, 3.95, -1.9 if k else 0.05, -0.05 if k else 1.9)]], {}, 1], pos=(round(x, 3), round(y, 3), z), tipo=f"cojineteBiela{mitad}", **seis)
        pieza(f"biela{n}", f"Biela {n}", "bbBiela", ("Barra de acero forjado con forma de I.", "Lleva la fuerza del pistón al cigüeñal.", "Va entre el pistón y su muñón."), [f"cojineteBielaSup{n}"], args=[b], pos=p, giro=(0, 0, giro), tipo="biela", **seis)
        pieza(f"tapaBiela{n}", f"Tapa de biela {n}", "bbTapaBiela", ("Media abrazadera de acero.", "Cierra la biela alrededor del muñón.", "Va por debajo de la biela."), [f"biela{n}", f"cojineteBielaInf{n}"], args=[b], pos=p, giro=(0, 0, giro), tipo="tapaBiela", sujeta="2 pernos cada una", **seis)
        pieza(f"piston{n}", f"Pistón {n}", "bbPiston", (f"Pistón de {'aluminio' if C else 'acero'} de {m.r * 20:.0f} mm, con la cámara de combustión tallada en la corona.", "Comprime el aire hasta que el diésel se enciende solo y recibe la fuerza de la explosión.", f"Va en el cilindro {n}."), [f"biela{n}", f"camisa{n}"], args=[b], pos=p, tipo="piston", **seis)
        forma(f"pasador{n}", f"Pasador del pistón {n}", [["torno", "aceroPulido", anillo(2.03, 1.1, -4.4, 4.4)]], ("Tubo de acero pulido.", "Une el pistón con la biela.", "Atraviesa el pistón."), [f"piston{n}"], pos=p, tipo="pasador", **seis)
        for lado, s in (("A", 1), ("B", -1)):
            forma(f"seguro{lado}{n}", f"Seguro {lado} del pasador {n}", [["aro", "acero", 1.95, 0.12]], ("Aro de alambre de acero.", "Impide que el pasador se salga.", "Va en una ranura del pistón."), [f"pasador{n}"], pos=(p[0], p[1], z + s * 4.6), tipo="seguroPasador", cantidad=12)
        pieza(f"anillos{n}", f"Juego de anillos {n}", "bbAnillos", ("Dos anillos de compresión y uno de aceite.", "Sellan la cámara y raspan el aceite del cilindro.", "Van en las ranuras del pistón."), [f"piston{n}"], args=[b], pos=p, tipo="anillos", **seis)

    # ---------- Lubricacion ----------
    S = "Lubricación"
    s = m.tren
    pieza("bombaAceite", "Bomba de aceite", "bbBombaAceite", ("Bomba de engranes.", "Envía aceite a presión a todo el motor.", "Va al frente, dentro del cárter."), ["tapaApoyo1"], pos=(-4, -13, h - 12), sujeta="2 pernos")
    pieza("colador", "Tubo y colador de aceite", "bbColadorAceite", ("Tubo con malla metálica.", "Toma el aceite del fondo y detiene las partículas grandes.", "Va dentro del cárter."), ["bombaAceite"], args=[46 if C else 14], pos=(-4, -14, h - 15))
    forma("juntaCarter", "Junta del cárter", [["placa", "hule", [[-16.6, -h], [16.6, -h], [16.6, h], [-16.6, h]], -11.6, -11.1, 2, []]], ("Empaque de hule.", "Evita fugas de aceite.", "Va entre el bloque y el cárter."), ["bloque"])
    pieza("carter", "Cárter de aceite", "bbCarter", ("Bandeja de acero.", f"Guarda unos {26 if C else 24} litros de aceite.", "Va hasta abajo del motor."), ["juntaCarter", "colador", "carcasaVolante"], args=[b], sujeta="18 pernos",
          tapa=["colador", "bombaAceite", "ciguenal", "juntaCarter"] + [f"{k}{i}" for k, n in (("tapaApoyo", 7), ("cojineteInf", 7), ("tapaBiela", 6), ("cojineteBielaInf", 6), ("surtidor", 6)) for i in range(1, n + 1)])
    forma("drenaje", "Tapón de drenaje", [["y", "zinc", 2, 0.4], ["y", "zinc", 1.5, 1.2, [0, -0.8, 0], 1.5, 6], ["y", "acero", 1.1, 1.8, [0, 1, 0]]], ("Tornillo magnético con empaque.", "Permite sacar el aceite usado y atrapa limaduras.", "Va en el fondo del cárter."), ["carter"], pos=(6, -32.6, -14 if C else 14))
    pieza("enfriador", "Enfriador de aceite", "bbEnfriadorAceite", ("Placas de aluminio dentro de una carcasa.", "Pasa el calor del aceite al refrigerante.", "Va en el costado del bloque."), ["bloque"], args=[44], pos=(-18.4, 13, 0), sujeta="12 pernos y una junta")
    forma("cabezalAceite", "Cabezal del filtro de aceite", [["caja", "fundicionClara", [9, 6, 14], [0, 0, 0], 1.4], ["y", "fundicionClara", 5.6, 2, [0, -3.4, 0]], ["perno", "zinc", [0, 3, 4], "+y", 0.8], ["perno", "zinc", [0, 3, -4], "+y", 0.8]], ("Base de aluminio con una válvula de paso.", "Sostiene el filtro y reparte el aceite limpio.", "Va en el costado del bloque."), ["enfriador"], pos=(-24.4, 11, -14))
    pieza("filtroAceite", "Filtro de aceite", "bbFiltroRosca", ("Cartucho metálico con papel plegado adentro.", "Retiene la suciedad del aceite.", "Va enroscado debajo de su cabezal."), ["cabezalAceite"], args=(5.8, 24, "blanco", "ACEITE"), pos=(-24.4, 6.4, -14))
    forma("varilla", "Varilla y tubo del nivel de aceite", [["tubo", "acero", [[15, -8, 0], [19, -2, 0], [20, 16, 2], [21, D + 14, 4]], 0.7], ["aro", "amarillo", 1.7, 0.4, [21, D + 16, 4]]], ("Varilla flexible con marcas.", "Permite medir el aceite.", "Sube por el costado del motor."), ["carter"], sujeta="1 perno", pos=(0, 0, -h + 12))
    forma("llenado", "Tubo y tapón de llenado de aceite", [["tubo", "acero", [[12, D - 6, 0], [18, D - 2, 0], [20, D + 12, 0]], 2], ["y", "negro", 3, 2.4, [20, D + 13, 0]]], ("Tubo de acero con tapón de rosca.", "Por aquí se agrega el aceite.", "Va en el costado del motor."), ["bloque"], pos=(0, 0, h - 8))
    forma("sensorAceite", "Sensor de presión de aceite", [["x", "laton", 1.2, 1.8, [0, 0, 0], 1.2, 6], ["x", "negro", 1.3, 3.4, [-2.4, 0, 0]]], ("Sensor electrónico.", "Informa la presión del aceite a la computadora y al tablero.", "Va en el costado del bloque."), ["bloque"], pos=(-16.4, 2, 26))

    # ---------- Culata ----------
    S = "Culata y válvulas"
    pist = [f"{k}{i}" for i in range(1, 7) for k in ("piston", "anillos", "pasador")]
    pieza("juntaCulata", "Junta de culata", "bbJuntaCulata", ("Lámina de acero de varias capas.", "Sella los cilindros, el agua y el aceite.", "Va entre el bloque y la culata."), ["bloque", *[f"piston{i}" for i in range(1, 7)]], args=[b], pos=(0, D, 0))
    base = D + 0.2
    pieza("culata", "Culata", "bbCulata", ("Tapa de hierro fundido de los seis cilindros.", f"Aloja {m.valv * 6} válvulas y seis inyectores.", "Va sobre el bloque."), ["juntaCulata"], args=[b], pos=(0, base, 0), sujeta="14 pernos principales", tapa=["juntaCulata", *pist, *[f"camisa{i}" for i in range(1, 7)]])
    varias("pernoCulata", "Perno de culata", "bbPernoCulata", ("Perno largo de acero con arandela.", "Aprieta la culata contra el bloque.", "Atraviesa la culata."), [(x, base + TAPA + 0.4, z) for z in apoyos_z for x in (-9.8, 9.8)], ["culata"])
    # (nombre, separacion en z) de cada valvula; con cuatro valvulas, dos y dos por cilindro.
    valvulas = [("Adm", 0, 3.1, 2.55), ("Esc", 0, -3.1, 2.2)] if m.valv == 2 else [("Adm", 2.75, 2.75, 1.95), ("Adm", -2.75, 2.75, 1.95), ("Esc", 2.75, -2.75, 1.8), ("Esc", -2.75, -2.75, 1.8)]
    por, tapan = m.valv // 2, []
    for i, z in enumerate(zc):
        cuenta = {"Adm": 0, "Esc": 0}
        for t, dx, dz, r in valvulas:
            cuenta[t] += 1
            n = f"{t}{i * por + cuenta[t]}"
            que, V = ("admisión" if t == "Adm" else "escape"), {"pos": (dx, base, z + dz)}
            cual = f"{que} {i * por + cuenta[t]}"
            pieza(f"asientoValvula{n}", f"Asiento de la válvula de {cual}", "bbAsientoValvula", ("Aro de acero duro.", "Es donde la válvula sella al cerrar.", "Va a presión en la culata."), ["culata"], args=[r], tipo=f"asientoValvula{t}", cantidad=6 * por, **V)
            pieza(f"guia{n}", f"Guía de la válvula de {cual}", "bbGuiaValvula", ("Tubo de bronce.", "Mantiene recta la válvula al subir y bajar.", "Va en la culata."), ["culata"], tipo="guia", cantidad=6 * m.valv, **V)
            pieza(f"valvula{n}", f"Válvula de {cual}", "bbValvula", (f"Válvula de acero de {que}.", "Deja entrar el aire al cilindro." if t == "Adm" else "Deja salir los gases quemados.", "Entra por debajo de la culata."), [f"asientoValvula{n}", f"guia{n}"], args=[r], tipo=f"valvula{t}", cantidad=6 * por, **V)
            for cl, nom, dib, ap, inf in (
                    ("selloValvula", "Sello de la válvula", "bbSelloValvula", "guia", ("Capuchón de hule con resorte.", "Impide que el aceite baje al cilindro.", "Va en la guía de la válvula.")),
                    ("resorteValvula", "Resorte de la válvula", "bbResorteValvula", "selloValvula", ("Resorte de acero.", "Cierra la válvula.", "Va alrededor del vástago.")),
                    ("platillo", "Platillo de la válvula", "bbPlatilloValvula", "resorteValvula", ("Disco de acero.", "Une el resorte con la válvula.", "Va arriba del resorte.")),
                    ("cunas", "Cuñas de la válvula", "bbCunasValvula", "platillo", ("Dos medias lunas cónicas.", "Traban el platillo en el vástago.", "Van en la punta de la válvula."))):
                pieza(f"{cl}{n}", f"{nom} de {cual}", dib, inf, [f"{ap}{n}", f"valvula{n}"], tipo=cl, cantidad=6 * m.valv, **V)
                tapan.append(f"{cl}{n}")
    yb = base + 23.6                    # eje de los balancines
    for i, z in enumerate(zc):
        for t, dz in (("Adm", 1), ("Esc", -1)):
            que, n = ("admisión" if t == "Adm" else "escape"), i + 1
            zz = z + dz * (3.1 if m.valv == 2 else 2.75)
            pieza(f"levantador{t}{n}", f"Levantador de {que} {n}", "bbLevantador", ("Vaso de acero pulido.", "Sigue la leva y empuja la varilla.", "Va en el bloque, sobre el árbol de levas."), ["bloque"], pos=(LEVA[0], LEVA[1] + 2.6, z + dz * 2.6), tipo="levantador", cantidad=12)
            pieza(f"varilla{t}{n}", f"Varilla de empuje de {que} {n}", "bbVarilla", ("Tubo de acero con puntas esféricas.", "Lleva el movimiento del levantador al balancín.", "Atraviesa la culata."), [f"levantador{t}{n}", "culata"],
                  args=[[LEVA[0], LEVA[1] + 9, z + dz * 2.6], [8.6, yb - 0.6, zz]], tipo="varillaEmpuje", cantidad=12)
            unidas = [f"cunas{t}{i * por + k}" for k in range(1, por + 1)]
            if m.valv == 4:
                pieza(f"puente{t}{n}", f"Puente de las válvulas de {que} {n}", "bbPuenteValvulas", ("Barra corta de acero.", "Abre dos válvulas al mismo tiempo con un solo balancín.", "Va apoyado en las puntas de las dos válvulas."), unidas, args=[5.5], pos=(0, base + 22.4, zz), giro=(0, 90, 0), tipo="puenteValvulas", cantidad=12)
                unidas = [f"puente{t}{n}"]
                tapan += unidas
            pieza(f"balancin{t}{n}", f"Balancín de {que} {n}", "bbBalancin", ("Palanca de acero con tornillo de ajuste.", "Cambia el empuje de la varilla en apertura de la válvula.", "Va en el eje de balancines."), [f"ejeBalancines{n}", f"varilla{t}{n}", *unidas], args=[4.6, 4], pos=(4.6, yb + (0.4 if m.valv == 4 else -0.4), zz), tipo="balancin", cantidad=12)
            tapan += [f"balancin{t}{n}", f"varilla{t}{n}"]
        pieza(f"ejeBalancines{i + 1}", f"Eje de balancines {i + 1}", "bbEjeBalancines", ("Eje de acero con dos soportes.", "Sostiene los dos balancines de un cilindro y les lleva aceite.", "Va atornillado a la culata."), ["culata"], args=[12.6], pos=(4.6, yb + (0.4 if m.valv == 4 else -0.4), z), tipo="ejeBalancines", cantidad=6, sujeta="2 pernos cada uno")
        tapan.append(f"ejeBalancines{i + 1}")
    alto_tapa = base + TAPA
    pieza("juntaTapa", "Junta de la tapa de válvulas", "bbJuntaTapaV", ("Empaque de hule.", "Evita fugas de aceite.", "Va entre la culata y la tapa."), ["culata"], args=[b], pos=(0, alto_tapa, 0))

    # ---------- Combustible ----------
    S = "Combustible"
    for i, z in enumerate(zc):
        inf = (("Inyector hidráulico controlado por computadora (HEUI).", "Usa aceite a presión para inyectar el diésel directamente en el cilindro.") if C else ("Inyector eléctrico de riel común.", "Inyecta el diésel directamente en el cilindro, varias veces por ciclo."))
        pieza(f"inyector{i + 1}", f"Inyector {i + 1}", "bbInyector", (*inf, "Va en la culata, al centro del cilindro."), ["culata"], args=[b], pos=(-1.4 if C else 0, base + 0.4, z), tipo="inyector", cantidad=6, sujeta="1 abrazadera cada uno")
        tapan.append(f"inyector{i + 1}")
    pieza("bombaAlta", "Bomba de aceite de alta presión" if C else "Bomba de alta presión de combustible", "bbBombaAlta",
          ("Bomba de pistones movida por los engranes.", "Da presión al aceite que acciona los inyectores.", "Va al frente, en el costado del motor.") if C else ("Bomba movida por los engranes traseros.", "Sube la presión del diésel que alimenta el riel común.", "Va en el costado del motor."), ["bloque"], args=[b], pos=(20, 14, 22 if C else -h + 13), sujeta="4 pernos")
    lado = 19
    pieza("riel", "Galería de aceite de alta presión" if C else "Riel común de combustible", "bbRiel", ("Tubo grueso de aluminio.", "Reparte el aceite a presión a los seis inyectores.", "Va junto a la culata.") if C else ("Tubo grueso de acero.", "Guarda el diésel a alta presión y lo reparte a los seis inyectores.", "Va junto a la culata."), ["culata"], args=[b], pos=(lado, base + 13, 0), sujeta="4 pernos")
    if not C:
        for i, z in enumerate(zc):
            pieza(f"tuboAlta{i + 1}", f"Tubo de alta presión {i + 1}", "bbTuboAlta", ("Tubo de acero de pared gruesa.", "Lleva el diésel del riel al inyector.", "Une el riel con la culata."), ["riel", f"inyector{i + 1}"], args=[[[lado - 3, base + 13, z + 2], [lado - 5, base + 11, z + 1], [12.6, base + 10, z]]], tipo="tuboAlta", cantidad=6)
    pieza("tuboRiel", "Tubo de la bomba al riel", "bbTuboAlta", ("Tubo de acero de alta presión.", "Une la bomba con el riel.", "Va en el costado del motor."), ["riel", "bombaAlta"], args=[[[20, 28 if not C else 21, 22 if C else -h + 13], [24, D - 4, 18 if C else -h + 15], [lado + 1, base + 11, 14 if C else -h + 22]], 0.45])
    pieza("bombaCebado", "Bomba de cebado", "bbForma", ("Bomba pequeña.", "Lleva el diésel del tanque al filtro.", "Va junto al filtro de combustible."), ["bloque"], args=[[["z", "fundicionClara", 3.6, 9], ["y", "negro", 2, 3, [0, 4.4, 0]], ["x", "laton", 1, 3, [4, 0, 0], 1, 6]], {}, 1], pos=(21, 2, -8), sujeta="2 pernos")
    forma("cabezalDiesel", "Cabezal del filtro de combustible", [["caja", "fundicionClara", [9, 5, 9], [0, 0, 0], 1.4], ["x", "laton", 1, 3, [-5, 0, 2], 1, 6], ["perno", "zinc", [0, 2.6, 0], "+y", 0.8]], ("Base de aluminio.", "Sostiene el filtro y conecta las mangueras.", "Va en el costado del motor."), ["bloque"], pos=(23, D - 5, 4 if C else 8))
    pieza("filtroDiesel", "Filtro de combustible con separador de agua", "bbFiltroRosca", ("Cartucho con papel plegado y un vaso abajo.", "Detiene la suciedad y separa el agua del diésel.", "Va enroscado en su cabezal."), ["cabezalDiesel"], args=(4.6, 19, "azulMotor", "DIESEL"), pos=(23, D - 7.6, 4 if C else 8))
    S = "Culata y válvulas"
    pieza("tapaValvulas", "Tapa de válvulas", "bbTapaValvulas", ("Tapa que cubre toda la culata.", "Cubre los balancines y guarda el aceite.", "Va arriba del motor."), ["juntaTapa", *[f"balancin{t}{i}" for t in ("Adm", "Esc") for i in range(1, 7)], *[f"inyector{i}" for i in range(1, 7)]],
          args=[b], pos=(0, alto_tapa + 0.6, 0), sujeta="14 pernos", tapa=["juntaTapa", *tapan, *[f"pernoCulata{i}" for i in range(1, 15)]])
    pieza("respiradero", "Respiradero del cárter", "bbForma", ("Filtro redondo.", "Separa el aceite de los vapores que salen del motor.", "Va sobre la tapa de válvulas."), ["tapaValvulas"], args=[[["y", "negro", 5, 6], ["y", "negroMate", 5.4, 1, [0, 3, 0]], ["x", "negro", 1.6, 7, [-6, 0, 0]]], {}, 1], pos=(-2, alto_tapa + 15.6, -h + 18))

    # ---------- Distribucion ----------
    S = "Distribución"
    lugar = "adelante" if C else "atrás"
    pieza("arbolLevas", "Árbol de levas", "bbArbolLevas", ("Eje de acero con doce levas.", "Abre las válvulas en el momento justo, a la mitad de las vueltas del cigüeñal.", "Va dentro del bloque, sobre siete bujes."), [f"bujeLeva{i}" for i in range(1, 8)], args=[b], pos=(*LEVA, 0))
    dx = sqrt(LEVA[0] ** 2 + LEVA[1] ** 2)
    ri, rl = dx / 3, dx * 2 / 3
    pieza("engraneCiguenal", "Engrane del cigüeñal", "bbEngrane", ("Engrane de acero.", "Mueve todo el tren de engranes.", f"Va en el cigüeñal, {lugar}."), ["ciguenal"], args=(b, 30, round(ri, 2), 3.4 if C else 4.4), sujeta="una cuña")
    pieza("engraneLeva", "Engrane del árbol de levas", "bbEngrane", ("Engrane con el doble de dientes que el del cigüeñal.", "Hace girar el árbol de levas a media velocidad.", f"Va en el árbol de levas, {lugar}."), ["arbolLevas", "engraneCiguenal"], args=(b, 60, round(rl, 2), 1.4, 6), pos=(*LEVA, 0), sujeta="1 perno" if C else "5 pernos")
    pieza("engraneLoco", "Engrane intermedio", "bbEngrane", ("Engrane libre sobre un eje corto.", "Lleva el giro al compresor de aire.", f"Va {lugar}, junto al cigüeñal."), ["bloque", "engraneCiguenal"], args=(b, 48, 8.2, 1.6, 5), pos=(-12.6, 3.9 if C else 4, 0), sujeta="1 perno")
    pieza("tapaDist", "Tapa de los engranes", "bbTapaEngranes", ("Tapa de fundición.", "Protege los engranes y guarda el aceite.", f"Cierra la distribución, {lugar}."), ["engraneLeva", "engraneLoco", "engraneCiguenal"] + ([] if C else ["bloque"]), args=[b], sujeta="14 pernos", tapa=["engraneCiguenal", "engraneLeva", "engraneLoco", "arbolLevas"])
    if not C:
        d.catalogo.piezas[-1]["_apoyos"].append("carcasaVolante")
    pieza("retenDel", "Retén delantero del cigüeñal", "bbReten", ("Aro de hule con labio.", "Evita que el aceite salga por la polea.", "Va en el frente del motor."), ["tapaDist" if C else "ciguenal"], args=(6, 3.4, 1.2), pos=(0, 0, h + (6 if C else 1)))
    forma("sensorCiguenal", "Sensor de posición del cigüeñal", [["x", "aceroPulido", 0.9, 4], ["x", "negro", 1.4, 3, [-3, 0, 0]], ["caja", "negro", [3, 2, 2.4], [-5.4, 0, 0], 0.4]], ("Sensor magnético.", "Dice a la computadora la posición y la velocidad del motor.", "Va en el costado del bloque."), ["bloque"], pos=(-17, -6, h - 10), sujeta="1 perno")
    forma("sensorLeva", "Sensor de posición del árbol de levas", [["x", "aceroPulido", 0.9, 4], ["x", "negro", 1.4, 3, [3, 0, 0]], ["caja", "negro", [3, 2, 2.4], [5.4, 0, 0], 0.4]], ("Sensor magnético.", "Indica qué cilindro debe inyectar.", "Va en el costado del bloque."), ["bloque"], pos=(17, 9, h - 10), sujeta="1 perno")

    # ---------- Admision y escape ----------
    S = "Admisión, turbo y escape"
    ym = base + 6
    varias("juntaAdm", "Junta de admisión", [["perfil", "naranja", [[-3.6, -3.4], [3.6, -3.4], [3.6, 3.4], [-3.6, 3.4]], -0.2, 0.2, 1, [[0, 0, 2.4]]]], ("Empaque delgado.", "Evita fugas de aire a presión.", "Va entre la culata y el múltiple."), [(13.9 if C else 17.6, ym, z) for z in zc], ["culata"], giros=[(0, 90, 0)] * 6)
    pieza("multipleAdm", "Múltiple de admisión", "bbMultipleAdm", ("Caja larga de aluminio.", "Reparte el aire a presión a los seis cilindros.", "Va en el costado de la culata."), [f"juntaAdm{i}" for i in range(1, 7)], args=[b], pos=(14.4 if C else 18, ym, 0), sujeta="12 pernos", tapa=[f"juntaAdm{i}" for i in range(1, 7)])
    pieza("calentadorAire", "Calentador del aire de admisión", "bbForma", ("Rejilla eléctrica dentro de un marco.", "Calienta el aire para arrancar en frío.", "Va en la boca del múltiple."), ["multipleAdm"], args=[[["caja", "aluminio", [11, 2.4, 11], [0, 0, 0], 0.6], ["caja", "filamento", [7, 0.4, 7], [0, 1.2, 0], 0.1], ["x", "cobre", 0.6, 3, [6.6, 0, 0]]], {}, 1], pos=(5.4 + (14.4 if C else 18), ym + 10.6, (m.paso * 5 + 10) / 2 - 8 if C else 6))
    ye = base + 7
    varias("juntaEsc", "Junta de escape", [["perfil", "acero", [[-3.8, -3.6], [3.8, -3.6], [3.8, 3.6], [-3.8, 3.6]], -0.15, 0.15, 1, [[0, 0, 2.3]]]], ("Lámina de acero resistente al calor.", "Evita fugas de gases calientes.", "Va entre la culata y el múltiple de escape."), [(-14.1, ye, z) for z in zc], ["culata"], giros=[(0, 90, 0)] * 6)
    zt = -4
    pieza("multipleEsc", "Múltiple de escape", "bbMultipleEsc", ("Tubo de hierro fundido con seis entradas.", "Junta los gases de los cilindros y los lleva al turbo.", "Va en el costado de la culata."), [f"juntaEsc{i}" for i in range(1, 7)], args=(b, zt), pos=(-14.8, ye, 0), sujeta="12 pernos", tapa=[f"juntaEsc{i}" for i in range(1, 7)])
    turbo = (-30, ye + 18, zt + 8)
    pieza("turboEje", "Eje del turbo con sus dos ruedas", "bbTurbo", ("Eje con una rueda de turbina y una de compresor.", "Gira a más de 100 000 vueltas por minuto.", "Va dentro del turbo."), ["turboCentro"], args=(3, False), pos=turbo)
    pieza("turboCentro", "Cuerpo central del turbo", "bbTurbo", ("Carcasa de hierro con cojinetes.", "Sostiene y lubrica el eje.", "Va entre la turbina y el compresor."), ["turbina"], args=(1, False), pos=turbo)
    pieza("turbina", "Caracol de la turbina", "bbTurbo", ("Carcasa de hierro en espiral.", "Dirige los gases de escape contra la rueda de turbina.", "Va sobre el múltiple de escape."), ["multipleEsc"], args=(0, False), pos=turbo, sujeta="4 pernos")
    pieza("compresorTurbo", "Caracol del compresor", "bbTurbo", ("Carcasa de aluminio en espiral.", "Comprime el aire que entra al motor.", "Va en el otro extremo del turbo."), ["turboEje"], args=(2, False), pos=turbo, tapa=["turboEje"], sujeta="una abrazadera")
    pieza("actuadorTurbo", "Actuador del turbo", "bbTurbo", ("Cápsula con diafragma y varilla.", "Abre una válvula de alivio para limitar la presión.", "Va junto al turbo.") if C else ("Motor eléctrico enfriado por agua.", "Mueve la geometría variable del turbo según la carga.", "Va junto al turbo."), ["turboCentro"], args=(4, not C), pos=(turbo[0] - 13, turbo[1] - 4, turbo[2] - 2))
    forma("turboAceite", "Tubo de aceite del turbo", [["tubo", "acero", [[turbo[0], turbo[1] + 5, turbo[2]], [turbo[0] + 6, turbo[1] + 9, turbo[2] - 3], [-17, turbo[1] + 2, turbo[2] - 14], [-15.4, D - 4, turbo[2] - 16]], 0.6]], ("Tubo delgado de acero.", "Lleva aceite limpio al turbo.", "Va del bloque al turbo."), ["turboCentro"])
    forma("turboRetorno", "Retorno de aceite del turbo", [["tubo", "acero", [[turbo[0], turbo[1] - 5, turbo[2]], [turbo[0] - 1, D - 6, turbo[2] + 2], [-22, 22, turbo[2] + 12], [-16, 2, turbo[2] + 14]], 1.2]], ("Tubo grueso de acero.", "Devuelve el aceite del turbo al cárter.", "Baja del turbo al bloque."), ["turboCentro"])
    if not C:
        S = "Recirculación de gases"
        pieza("enfriadorEgr", "Enfriador de gases recirculados", "bbEnfriadorEgr", ("Caja de acero inoxidable con tubos por dentro.", "Enfría con refrigerante parte de los gases de escape.", "Va junto al múltiple de escape."), ["multipleEsc"], args=[40], pos=(-26, D - 4, -14), sujeta="4 pernos")
        forma("valvulaEgr", "Válvula de recirculación (EGR)", [["caja", "fundicionClara", [9, 8, 11], [0, 0, 0], 1.4], ["y", "negro", 4, 7, [0, 7, 0]], ["caja", "negro", [4, 3, 3], [4, 9, 0], 0.5]], ("Válvula eléctrica.", "Regula cuántos gases regresan a los cilindros, para contaminar menos.", "Va cerca de la admisión."), ["tapaValvulas"], pos=(9, alto_tapa + 17, 24), sujeta="4 pernos")
        forma("tuboEgr", "Tubo de cruce de los gases", [["tubo", "aceroPulido", [[-26, D + 4, -26], [-24, alto_tapa + 14, -24], [-6, alto_tapa + 17, 4], [8, alto_tapa + 17, 18]], 2.2]], ("Tubo de acero inoxidable.", "Lleva los gases enfriados a la válvula.", "Cruza por encima del motor."), ["enfriadorEgr", "valvulaEgr"], sujeta="2 abrazaderas")

    # ---------- Accesorios ----------
    S = "Accesorios"
    F = h + 9
    acc = {"C": {"agua": (0, 27, 8), "alternador": (22, 24, 4), "loca": (13, 13), "tensor": (-13, 15), "aire": (-24, 30, 6)}, "R": {"agua": (-7, 24, 7), "alternador": (20, 30, 4), "loca": (9, 15), "tensor": (-15, 12), "aire": (-20, 36, 6)}}[b]
    pieza("damper", "Polea y amortiguador del cigüeñal", "bbDamper", ("Polea de ocho canales con un aro pesado.", "Mueve la correa y absorbe las vibraciones de giro.", "Va en la punta delantera del cigüeñal."), ["ciguenal", "retenDel"], args=[b], sujeta="6 pernos")
    pieza("bombaAgua", "Bomba de agua", "bbBombaAgua", ("Bomba centrífuga.", "Hace circular el refrigerante.", "Va al frente del motor."), ["tapaDist" if C else "bloque"], args=[b], pos=(*acc["agua"][:2], 0), sujeta="6 pernos")
    pieza("poleaAgua", "Polea de la bomba de agua", "bbPolea", ("Polea de ocho canales.", "Recibe el giro de la correa.", "Va en el eje de la bomba."), ["bombaAgua"], args=(acc["agua"][2], F), pos=(*acc["agua"][:2], 0))
    forma("soporteAlternador", "Soporte del alternador", [["caja", "fundicion", [10, 3, 12], [0, 0, 0], 0.6], ["caja", "fundicion", [3, 12, 12], [-4, -5, 0], 0.6], ["perno", "zinc", [-5.6, -4, 3], "-x", 0.8], ["perno", "zinc", [-5.6, -8, -3], "-x", 0.8]], ("Pieza de fundición.", "Une el alternador con el motor.", "Va al frente, en el costado."), ["bloque"], pos=(acc["alternador"][0], acc["alternador"][1] - 12, F - 9), sujeta="4 pernos")
    pieza("alternador", "Alternador", "bbAlternador", (f"Generador de 12 voltios y {160 if C else 270} amperios.", "Carga las baterías y alimenta las luces y la calefacción.", "Va al frente, en el costado del motor."), ["soporteAlternador"], args=[F - 0.6], pos=(*acc["alternador"][:2], 0), sujeta="3 pernos", grupos=["motor", "electrico"])
    pieza("poleaAlternador", "Polea del alternador", "bbPolea", ("Polea pequeña de ocho canales.", "Recibe el giro de la correa.", "Va en el eje del alternador."), ["alternador"], args=(acc["alternador"][2], F), pos=(*acc["alternador"][:2], 0))
    pieza("compresorAc", "Compresor del aire acondicionado", "sfCompresorAire", ("Compresor con embrague magnético.", "Comprime el gas refrigerante de la cabina.", "Va al frente, en el costado del motor."), ["bloque"], pos=(*acc["aire"][:2], F - 25.4), sujeta="4 pernos")
    pieza("poleaAc", "Polea del compresor", "bbPolea", ("Polea con rodamiento.", "Gira libre hasta que el embrague la conecta.", "Va en el compresor."), ["compresorAc"], args=(acc["aire"][2], F), pos=(*acc["aire"][:2], 0))
    for k, nom, inf in (("tensor", "Tensor de la correa", ("Polea lisa con brazo y resorte.", "Mantiene tirante la correa.")), ("loca", "Polea guía", ("Polea lisa con rodamiento.", "Guía la correa hacia el alternador."))):
        pieza(k, nom, "sfPoleaLisa", (*inf, "Va al frente del motor."), ["tapaDist" if C else "bloque"], args=(4 if k == "tensor" else 3.6, 4), pos=(*acc[k], F), sujeta="1 perno")
    pieza("correa", "Correa de accesorios", "bbCorrea", ("Correa acanalada de hule.", "Mueve el alternador, la bomba de agua y el aire acondicionado.", "Va por fuera, al frente del motor."), ["damper", "poleaAgua", "poleaAlternador", "poleaAc", "tensor", "loca"], args=[b])
    if C:
        pieza("embragueVentilador", "Embrague del ventilador", "bbEmbragueVentilador", ("Cubo con aletas y fluido de silicona.", "Conecta el ventilador solo cuando hace falta enfriar.", "Va en el eje de la bomba de agua."), ["poleaAgua"], pos=(*acc["agua"][:2], F + 9.6), sujeta="4 tuercas")
        pieza("ventilador", "Ventilador", "bbVentilador", ("Ventilador de nueve aspas.", "Jala aire a través del radiador.", "Va detrás del radiador."), ["embragueVentilador"], args=(32, 9), pos=(*acc["agua"][:2], F + 9.6), sujeta="4 pernos")
    zca = (h - 14) if C else (-h + 13)
    pieza("compresorFrenos", "Compresor de aire de los frenos", "bbCompresorAire", ("Compresor de un cilindro.", "Llena los tanques de aire que accionan los frenos y la puerta.", "Va en el costado del motor."), ["bloque"], args=[0], pos=(-23, 4, zca), giro=(0, 180 if C else 0, 0), sujeta="4 pernos")
    pieza("compresorPiston", "Pistón del compresor", "bbCompresorAire", ("Pistón pequeño de aluminio.", "Comprime el aire.", "Va dentro del compresor."), ["compresorFrenos"], args=[3], pos=(-23, 4, zca))
    pieza("compresorCulata", "Culata del compresor", "bbCompresorAire", ("Tapa con aletas y válvulas de lámina.", "Deja entrar el aire y lo manda al secador.", "Va arriba del compresor."), ["compresorFrenos", "compresorPiston"], args=[1], pos=(-23, 4, zca), sujeta="4 pernos", tapa=["compresorPiston"])
    pieza("compresorEngrane", "Engrane del compresor", "bbCompresorAire", ("Engrane de acero.", "Recibe el giro del tren de engranes.", "Va en el eje del compresor."), ["compresorFrenos"], args=[2], pos=(-23, 4, zca), giro=(0, 180 if C else 0, 0))
    pieza("bombaDireccion", "Bomba de la dirección hidráulica", "sfBombaDireccion", ("Bomba de paletas.", "Da presión al aceite que suaviza el volante.", "Va en el costado del motor."), ["bloque"], pos=(22, -6, zca - 20), sujeta="3 pernos")
    pieza("arranque", "Motor de arranque", "bbArranque", ("Motor eléctrico de 12 voltios con solenoide.", "Hace girar el motor para encenderlo.", "Va en la carcasa del volante."), ["carcasaVolante"], args=[-h - 1], pos=(19.4, -13, 0), sujeta="3 pernos", grupos=["motor", "electrico"])
    pieza("ecm", "Computadora del motor (ECM)", "bbEcm", ("Módulo electrónico con aletas.", "Controla la inyección y protege el motor.", "Va en el costado del bloque."), ["bloque"], args=["ECM"], pos=(20, 20, -26 if C else -12), sujeta="4 pernos con hule", grupos=["motor", "electrico"])
    forma("cajaTermostato", "Caja del termostato", [["tubo", "fundicionClara", [[0, 0, 0], [0, 1, 4], [0, 5, 7], [0, 9, 8]], 3], ["caja", "fundicionClara", [12, 9, 1.6], [0, 0, 0], 1.4], ["perno", "zinc", [-4.8, 0, 0.8], "+z", 0.7], ["perno", "zinc", [4.8, 0, 0.8], "+z", 0.7]], ("Codo de aluminio.", "Conecta el motor con la manguera superior del radiador.", "Va al frente de la culata."), ["culata", "termostato"], pos=(-6, base + 7, h + 1.4), sujeta="3 pernos")
    forma("termostato", "Termostato", [["z", "laton", 3.6, 0.4], ["z", "cobre", 1.4, 3.6, [0, 0, -1.4]], ["z", "acero", 2.4, 0.4, [0, 0, -2.6]]], ("Válvula con cera que se dilata con el calor.", "Abre el paso al radiador cuando el motor se calienta.", "Va detrás de su caja."), ["culata"], pos=(-6, base + 7, h + 0.4))
    forma("sensorTemp", "Sensor de temperatura del refrigerante", [["z", "laton", 1.1, 1.6, [0, 0, 0], 1.1, 6], ["z", "negro", 1.2, 3, [0, 0, 2.2]]], ("Resistencia que cambia con el calor.", "Informa la temperatura a la computadora y al tablero.", "Va al frente de la culata."), ["culata"], pos=(5, base + 7, h + 0.6))
    varias("soporteMotor", "Soporte del motor", "bbSoporteMotor", ("Bloque de hule entre dos placas.", "Sostiene el motor y absorbe la vibración.", "Va entre el motor y el bastidor."), [(sx * 27, -5, sz) for sz in (h - 12, -h - 6) for sx in (-1, 1)], ["bloque"], sujeta="1 perno pasante cada uno")
    pieza(
        "arnesMotor", "Arnés del motor", "bbArnes", ("Cables dentro de un tubo corrugado.", "Une la computadora con los sensores y los inyectores.", "Recorre el costado del motor."), ["ecm", "riel"],
        args=[[[[22, 30, -20], [25, D - 2, -16], [25, base + 6, 0], [22, base + 6, h - 8]], [[25, base + 6, -10], [24, base + 5, -h + 6], [18, base + 2, -h - 2]], [[24, 14, -18], [24, 4, -4], [20, 9, h - 12]]]], grupos=["motor", "electrico"])
