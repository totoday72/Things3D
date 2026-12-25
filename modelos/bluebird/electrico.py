"""Luces, señales escolares, limpiaparabrisas, sonido y arneses."""
from ._bus import W, pared_x


def agregar(d):
    b, C = d.b, d.con_cofre
    G = {"grupos": "electrico"}
    DEL, TRAS = (1, 0.4, 0.4), (-1, 0.4, 0.4)
    x0, n, sec = d.x0, d.n, d.secciones
    trasera = ["traseraDer", "traseraIzq"] if C else ["traseraR"]

    def pieza(clave, nombre, dibujo, info, apoyos=(), seccion=None, **o):
        d.pieza(clave, nombre, dibujo, seccion or S, info, apoyos, **{**G, **o})

    def forma(clave, nombre, figuras, info, apoyos=(), **o):
        d.forma(clave, nombre, figuras, S, info, apoyos, **{**G, **o})

    def par(clave, nombre, dibujo, info, apoyos=(), **o):
        d.par(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})

    def varias(clave, nombre, dibujo, info, pos, apoyos=(), **o):
        d.varias(clave, nombre, dibujo, S, info, pos, apoyos, **{**G, **o})

    def foco(clave, nombre, r, color, uso, pos, apoyos, giro, mira):
        """Dos focos iguales, uno por lado, con su empaque."""
        donde = "Va al frente." if mira == DEL else "Va atrás." if mira == TRAS else "Va en el costado."
        for q, (cl, nom, inf) in enumerate(((clave + "Base", f"Empaque de {nombre}", ("Aro de hule con su base.", "Sella el foco contra el agua.")), (clave, nombre[0].upper() + nombre[1:], ("Foco con lente de plástico.", uso)))):
            for suf, s, lado in (("Der", 1, "derecho"), ("Izq", -1, "izquierdo")):
                pieza(cl + suf, f"{nom}, lado {lado}", "bbFoco", (*inf, donde), [a.replace("*", suf) for a in (apoyos if q == 0 else [clave + "Base*"])], args=[r, color, q],
                      pos=(pos[0], pos[1], pos[2] * s), giro=(0, 90 + (giro - 90) * s if mira == DEL else giro, 0), mira=mira, tipo=cl, cantidad=2)

    def rect(clave, nombre, info, apoyos, args, pos, **o):
        """Dos focos rectangulares, uno por costado."""
        for suf, s, lado in (("Der", 1, "derecho"), ("Izq", -1, "izquierdo")):
            pieza(clave + suf, f"{nombre} {lado}", "bbFocoRect", info, [a.replace("*", suf) for a in apoyos], args=args, pos=(pos[0], pos[1], pos[2] * s), giro=(0, 0 if s > 0 else 180, 0), mira=(0.35, 0.35, s), tipo=clave, cantidad=2, **o)

    # ---------- Luces del frente ----------
    S = "Luces"
    if C:
        P = {"puerta": "cofre"}
        par("faro", "Faro", "bbFaroC", ("Faro rectangular sellado.", "Ilumina el camino con luz baja y alta.", "Va a un lado de la parrilla."), ["cofre"], args=[1], mira=DEL, sujeta="4 tornillos", **P)
        par("direccionalDel", "Direccional delantera, lado", "bbForma", ("Foco ámbar.", "Indica hacia dónde va a girar el bus.", "Va sobre el guardafango."), ["cofre"], args=[[["y", "cromo", 4.4, 3, [0, 0, 0], 5], ["x", "negroMate", 6, 5, [0, 7, 0]], ["x", "ambarFoco", 5.4, 1.6, [3, 7, 0], 4.6], ["x", "ambarFoco", 5.4, 1.6, [-3, 7, 0], 5.4]], {}], pos=(384, 137, 94), mira=DEL, sujeta="1 perno", **P)
        pieza("tiraDefensa", "Tira de luces ámbar de la defensa", "bbBarraLuces", ("Catorce focos LED ámbar.", "Adornan y hacen más visible el bus de noche.", "Va en el borde bajo de la defensa delantera."), ["defensaC"], args=[14, 13.4, "ambarFoco"], pos=(425.2, 48.5, 0), mira=DEL, sujeta="tornillos")
    else:
        for k, cual, uso in ((1, "interior", "Da la luz alta."), (2, "exterior", "Da la luz baja.")):
            par(f"cubetaFaro{k}", f"Cubeta del faro {cual}", "bbFaroR", ("Caja negra ajustable.", "Sostiene el faro y permite apuntar la luz.", "Va detrás de la lámina del frente."), ["mascaraR"], args=[k - 1, 1], mira=DEL, sujeta="3 tornillos", genero="a")
            par(f"faro{k}", f"Faro {cual}", "bbFaroR", ("Faro redondo.", uso, "Va al frente, en su cubeta."), [f"cubetaFaro{k}*"], args=[k - 1, 2], mira=DEL)
        foco("direccionalDel", "direccional delantera", 6, "ambarFoco", "Indica hacia dónde va a girar el bus.", (pared_x("RF", 95, 104) + 0.6, 104, 95), ["mascaraR"], 72, DEL)

    # ---------- Luces escolares ----------
    S = "Luces de advertencia escolar"
    zr, za = (100, 80) if C else (101, 79)
    for cual, nom, mira in (("F", "delantera", DEL), ("T", "trasera", TRAS)):
        for color, z, que, uso in (("rojoFoco", zr, "roja", "Parpadea cuando el bus está detenido y suben o bajan niños. Los demás deben parar."), ("ambarFoco", za, "ámbar", "Avisa que el bus está por detenerse.")):
            for suf, s, o in (("Der", 1, "derecho"), ("Izq", -1, "izquierdo")):
                cl = f"escolar{que[0].upper()}{cual}{suf}"
                for q in range(2):
                    pieza(cl + ("Base" if q == 0 else ""), f"{'Alojamiento de la luz' if q == 0 else 'Luz'} escolar {que} {nom}, lado {o}", "bbFocoEscolar", ("Aro negro con visera.", "Da contraste y sombra para que la luz se vea de día.", f"Va en la capa {nom} del techo.") if q == 0 else ("Foco redondo de 18 centímetros.", uso, "Va en su alojamiento."), ["capa" + cual] if q == 0 else [cl + "Base"], args=[b + cual, s * z, color, q], mira=mira, sujeta="4 tornillos" if q == 0 else None)

    S = "Luces"
    for cual, nom, mira in (("F", "delantera", DEL), ("T", "trasera", TRAS)):
        for i, z in enumerate((-16, 0, 16) if cual == "T" or not C else (-16, 0, 16, -56, 56), 1):
            color, uso = ("rojoFoco", "roja") if cual == "T" or (C and i < 4) else ("ambarFoco", "ámbar")   # como en las imagenes
            pieza(f"altura{cual}{i}", f"Luz de altura {nom} {i}", "bbLuzAltura", (f"Foco pequeño de luz {uso}.", "Muestra de noche qué tan alto es el bus.", f"Va arriba, en la capa {nom}."), ["capa" + cual, *(["viseraCapa"] if C and cual == "F" else [])], args=[b + cual, z, color], tipo=f"altura{cual}{i}", cantidad=1, mira=mira, sujeta="2 tornillos")
    T = b + "T"
    if C:
        atras = [("freno", "luz de freno", 9, "rojoFoco", "Se enciende al pisar el freno.", 154, 64), ("direccionalTras", "direccional trasera", 9, "ambarFoco", "Indica hacia dónde va a girar el bus.", 154, 95), ("posicionTras", "luz de posición trasera", 5.4, "rojoFoco", "Hace visible el bus de noche.", 134, 62), ("reversa", "luz de reversa", 5.4, "blanco", "Ilumina hacia atrás al retroceder.", 134, 96)]
    else:
        atras = [("freno", "luz de freno", 9, "rojoFoco", "Se enciende al pisar el freno.", 226, 88), ("direccionalTras", "direccional trasera", 9, "ambarFoco", "Indica hacia dónde va a girar el bus.", 204, 88), ("posicionTras", "luz de posición trasera", 5.4, "rojoFoco", "Hace visible el bus de noche.", 187, 95), ("reversa", "luz de reversa", 5.4, "blanco", "Ilumina hacia atrás al retroceder.", 187, 80)]
    for cl, nom, r, color, uso, y, z in atras:
        foco(cl, nom, r, color, uso, (pared_x(T, z, y) - 0.4, y, z), ["trasera*"] if C else trasera, -90, TRAS)
    forma("luzPlaca", "Luz de la placa", [["caja", "negroMate", [4, 3, 10], [0, 0, 0], 0.8], ["caja", "lente", [3, 1, 7], [0, -1.6, 0], 0.3]], ("Foco pequeño.", "Ilumina la placa.", "Va arriba de la placa."), ["placa"], pos=(-742.4, 140, 72) if C else (-663, 106, 0), mira=TRAS, sujeta="2 tornillos", puerta=None if C else "porton")
    lados = [("lateralDel", "luz lateral delantera", "ambarFoco", x0 - 16), ("lateralMedia", "luz lateral media", "ambarFoco", sec[n // 2] - 12), ("lateralTras", "luz lateral trasera", "rojoFoco", sec[-1] + 12)]
    for cl, nom, color, x in lados:
        i = min(n, int((x0 - x) // d.paso) + 1)
        rect(cl, f"{nom[0].upper()}{nom[1:]}, lado", ("Foco rectangular con reflejante.", "Marca el largo del bus de noche.", "Va en el costado, debajo de las ventanas."), [f"panelAlto*{i}"], args=[11, 4, color], pos=(x, 131, W + 0.8), sujeta="2 tornillos")
    rect("direccionalLat", "Direccional lateral, lado", ("Foco ámbar.", "Muestra de lado hacia dónde va a girar el bus.", "Va en el costado, adelante."), ["panelAlto*1"], args=[14, 6, "ambarFoco"], pos=(x0 - 40, 160, W + 0.8), sujeta="2 tornillos")
    forma("luzGradas", "Luz de las gradas", [["caja", "negroMate", [10, 5, 3], [0, 0, 0], 0.6], ["caja", "luzCabina", [8, 3.4, 1], [0, 0, 1.8], 0.4]], ("Foco pequeño.", "Ilumina las gradas al abrir la puerta.", "Va dentro de la entrada."), ["escalon3"], pos=((d.puerta[0] + d.puerta[1]) / 2, 92, 36), sujeta="2 tornillos")
    forma("luzPuerta", "Luz exterior de la puerta", [["caja", "cromo", [12, 5, 4], [0, 0, 0], 1], ["caja", "luzCabina", [9, 1, 3], [0, -2.6, 0.4], 0.3]], ("Foco con visera.", "Ilumina el suelo donde pisan los niños.", "Va por fuera, cerca de la puerta."), ["panelAltoDer1"], pos=(x0 - 9, 160, W + 2.6), sujeta="2 tornillos")
    xs = [x0 - 70 - i * (180 if C else 170) for i in range(5)] + [x0 + 24]
    varias("luzTecho", "Luz interior del techo", "bbLuzTecho", ("Lámpara LED con difusor.", "Ilumina el pasillo.", "Va en el forro del techo."), [(x, 0, 0) for x in xs], ["forroTecho1", *[f"forroTecho{i}" for i in range(2, 7)]], args=[b, 0, 0], sujeta="2 tornillos", grupos=["electrico", "interior"], mira=(0.5, 0.2, 1))
    pieza("estrobo", "Luz estroboscópica", "bbEstrobo", ("Lámpara de destellos blancos.", "Hace visible el bus con niebla o lluvia.", "Va en el techo, atrás."), [f"techo{i}" for i in range(2, 7)], pos=(sec[-1] + 30, d.alto - 0.8, 0), sujeta="3 tornillos", mira=(-0.6, 0.8, 0.5))

    if not C:                                            # el de cofre no las lleva en la imagen de referencia
        _senales(d, pieza, G, DEL)

    # ---------- Limpiaparabrisas y sonido ----------
    S = "Limpiaparabrisas"
    for i, (z0, dz, nom) in enumerate(((-18, -68, "izquierdo"), (18, 68, "derecho"))):
        cl = ("Izq", "Der")[i]
        pieza(f"motorLimpia{cl}", f"Motor del limpiaparabrisas {nom}", "bbMotorLimpia", ("Motor eléctrico con engranes.", "Mueve el brazo.", "Va detrás del tablero."), ["cortafuego" if C else "estructuraFrente"], pos=((274, 163, z0) if C else (560, 143, z0)), tipo="motorLimpia", cantidad=2, sujeta="3 pernos")
        pieza(f"limpia{cl}", f"Limpiaparabrisas {nom}", "bbLimpia", ("Brazo con hoja de hule.", "Quita el agua del vidrio.", "Va delante del parabrisas."), [f"parabrisas{cl}", f"motorLimpia{cl}"], args=[b, z0, dz], mira=DEL, sujeta="1 tuerca")
    pieza("depositoLimpia", "Depósito de agua del limpiaparabrisas", "bbDeposito", ("Tanque de plástico con bomba.", "Guarda el agua para lavar el vidrio.", "Va " + ("bajo el cofre." if C else "detrás de la tapa del frente.")), ["cortafuego" if C else "estructuraFrente"], args=[14, 18, 24, "AGUA"], pos=(300, 126, 60) if C else (552, 118, 60), sujeta="2 tornillos")
    S = "Sonido y avisos"
    xb = 400 if C else 556
    varias("bocina", "Bocina", "bbBocina", ("Bocina eléctrica de disco.", "Avisa a otros conductores.", "Va al frente."), [(xb, 88 if C else 80, z) for z in ((-62, 62) if C else (-30, 30))], ["bastidor"], sujeta="1 perno", mira=DEL)
    varias("altavoz", "Altavoz", "bbAltavoz", ("Altavoz pequeño.", "Permite hablar a los pasajeros.", "Va en el forro del techo."), [(x0 - 20 - i * 250, d.alto - 8.6, z) for i in range(3) for z in (-30, 30)], [f"forroTecho{i}" for i in range(1, 7)], giros=[(180, 0, 0)] * 6, sujeta="4 tornillos", grupos=["electrico", "interior"], mira=(0.5, 0.2, 1))
    forma("alarmaReversa", "Alarma de reversa", [["x", "negro", 6, 8], ["x", "negroMate", 5, 1, [-4.4, 0, 0]], ["caja", "zinc", [1, 4, 16], [3, 0, 0], 0.3]], ("Zumbador fuerte.", "Suena cuando el bus retrocede.", "Va detrás, debajo del piso."), ["bastidor"], pos=(-730 if C else -636, 66, 30), mira=TRAS, sujeta="2 pernos")
    forma("zumbador", "Zumbador de las salidas de emergencia", [["x", "negro", 3.4, 4], ["x", "rojo", 2.4, 1, [-2.4, 0, 0]]], ("Zumbador pequeño.", "Avisa si una salida de emergencia queda abierta.", "Va en la zona del conductor."), ["tablero"], pos=((262 if C else 546) - 15, 143, 34), mira=TRAS, sujeta="1 tornillo", grupos=["electrico", "interior"])
    forma("camaraReversa", "Cámara de reversa", [["caja", "negro", [6, 6, 8], [0, 0, 0], 1.4], ["x", "lente", 2, 1, [-3.4, 0, 0]], ["caja", "negroMate", [8, 0.8, 10], [-1, 3.6, 0], 0.3]], ("Cámara con visera.", "Muestra lo que hay detrás del bus.", "Va atrás, arriba."), ["capaT"], pos=(pared_x(T, 0, 247) - 2, 247, 0), mira=TRAS, sujeta="2 tornillos")

    # ---------- Tableros y arneses ----------
    S = "Tablero eléctrico y arneses"
    xt = 200 if C else 476
    pieza("fusibles", "Caja de fusibles y relevadores", "bbFusibles", ("Panel con 54 fusibles y doce relevadores.", "Protege cada circuito y reparte la corriente.", "Va en el costado del conductor, por dentro."), ["panelChofer"], pos=(xt - 14, 138, -108), giro=(0, 90, 0), sujeta="4 tornillos", mira=(0.4, 0.4, 1))
    pieza("moduloAbs", "Módulo del ABS", "bbEcm", ("Módulo electrónico.", "Evita que las ruedas se bloqueen al frenar.", "Va en el bastidor."), ["bastidor"], args=["ABS"], pos=(20, 82, 53), giro=(0, 90, 0), sujeta="4 tornillos")
    for cual, x, z in (("Del", d.eje, 90), ("Tras", -d.eje, 66)):
        par(f"sensorAbs{cual}", f"Sensor del ABS {'delantero' if cual == 'Del' else 'trasero'}", [["x", "aceroPulido", 0.9, 5], ["x", "negro", 1.2, 3, [-3.4, 0, 0]], ["tubo", "negro", [[-5, 0, 0], [-9, 3, -2], [-14, 14, -10], [-20, 34, -26 if cual == "Del" else -20]], 0.4]], ("Sensor magnético con cable.", "Cuenta los dientes del aro para medir la velocidad de la rueda.", "Va junto a la maza."), [f"platoFreno{cual}*"], pos=(x - 12, 52.5, z), sujeta="1 mordaza")
    y = 233
    fin = sec[-1]
    if C:
        r_del = [[[262, 158, -40], [300, 150, -40], [340, 120, -64], [404, 112, -72]], [[404, 112, -72], [408, 92, -40], [408, 92, 40], [404, 112, 72]], [[300, 150, -40], [292, 140, 0], [300, 120, 40]]]
    else:
        r_del = [[[548, 150, -50], [556, 120, -70], [556, 88, -72]], [[556, 88, -72], [560, 78, 0], [556, 88, 72]], [[548, 150, -50], [554, 142, 0], [552, 132, 60]]]
    pieza("arnesDel", "Arnés delantero", "bbArnes", ("Cables dentro de un tubo corrugado.", "Alimenta los faros, las direccionales y la bocina.", "Va al frente."), ["bastidor", "tablero"], args=[r_del], sujeta="grapas")
    pieza("arnesTecho", "Arnés del techo", "bbArnes", ("Cables dentro de un tubo corrugado.", "Alimenta las luces interiores y las de advertencia.", "Va por el borde izquierdo del techo, por dentro."), ["largueroTechoIzq", "arco1"], args=[[[[x0 + 6, 150, -115], [x0 + 6, y, -114], [x0 - 4, 252, -110], [0, 252, -110], [fin + 6, 252, -110]], [[x0 + 6, 252, -110], [x0 + 50, 256, -104], [x0 + (56 if C else 62), 262, -60]], [[fin + 6, 252, -110], [fin - 6, 256, -100], [fin - (10 if C else 40), 266, -60]]]], sujeta="grapas")
    zp, yp = -39, 78
    x1 = 250 if C else 500
    pieza("arnesChasis", "Arnés del chasis", "bbArnes", ("Cables dentro de un tubo corrugado.", "Une la parte delantera con la trasera: luces, sensores y tanque.", "Recorre el larguero izquierdo por dentro."), ["bastidor"], args=[[[[x1, 100, -60], [x1 - 14, yp, zp], [0, yp, zp], [-400, yp, zp], [-690 if C else -500, yp, zp]], [[60, yp, zp], [54, 88, 0], [50, 90, 38]], [[-690, yp, zp], [-722, 100, -60], [-726, 132, -64]] if C else [[-500, yp, zp], [-512, 120, -108], [-560, 178, -112], [-640, 200, -92]]]], sujeta="grapas")
    forma("cablesTierra", "Cables a tierra", [["tubo", "negroMate", [[0, 0, 0], [4, 6, 3], [12, 8, 4], [18, 4, 0]], 0.8], ["x", "cobre", 1.4, 0.5, [0, 0, 0]], ["x", "cobre", 1.4, 0.5, [18, 4, 0]]], ("Cable grueso negro.", "Cierra el circuito entre el motor, el bastidor y las baterías.", "Va del bastidor al motor."), ["bastidor"], pos=(m_x(d), 92, -41), sujeta="2 pernos")


def m_x(d):
    """Junto a la carcasa del volante."""
    return d.motor.x - d.motor.dir * (d.motor.medio + 18)


def _senales(d, pieza_, G, DEL):
    S = "Señales escolares"

    def pieza(*a, **o):
        pieza_(*a, seccion=S, **o)
    xa, za_ = (d.abre["alto1"]["x"], -W - 2.4)
    G["puerta"] = "alto1"
    for q, (cl, nom, inf) in enumerate((("motorAlto", "Motor de la señal de alto", ("Caja con motor de aire.", "Abre la señal cuando se encienden las luces rojas.", "Va en el costado izquierdo, cerca del conductor.")), ("tableroAlto", "Señal de alto", ("Tablero octagonal con la palabra STOP por los dos lados.", "Ordena parar a los vehículos en ambos sentidos.", "Va en su motor. Se abre hacia afuera.")), ("lucesAlto", "Luces de la señal de alto", ("Dos focos rojos.", "Parpadean cuando la señal está abierta.", "Van en la señal.")))):
        pieza(cl, nom, "bbSenalAlto", inf, ["rielAsientoIzq", "panelAltoIzq1"] if q == 0 else ["motorAlto"] if q == 1 else ["tableroAlto"], args=[q], pos=(xa - 5 - (25 if q == 1 else 0), 146, za_), mira=(0.3, 0.3, -1), sujeta="4 pernos" if q == 0 else None, **({"puerta": None} if q == 0 else {}))
    G["puerta"] = "cruce"
    xc = d.abre["cruce"]
    pieza("brazoCruceNinos", "Brazo de cruce", "bbBrazoCruce", ("Brazo amarillo de casi dos metros.", "Se abre al frente y obliga a los niños a cruzar donde el conductor los ve.", "Va en la defensa delantera, a la derecha."), ["defensaR"], args=[165], pos=(xc["x"], 63, xc["z"]), giro=(0, 180, 0), mira=DEL, sujeta="4 pernos")
    del G["puerta"]
