"""Bastidor, suspension de ballestas, direccion, frenos de aire, ruedas, enfriamiento, escape y combustible."""
RT, RUEDA = 20.9, 52.5


def agregar(d):
    b, C, m, ex = d.b, d.con_cofre, d.motor, d.eje
    G = {"grupos": "chasis"}
    y0, y1 = d.riel
    LADO = {"Der": ("derecho", "derecha", 1), "Izq": ("izquierdo", "izquierda", -1)}

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})

    def forma(clave, nombre, figuras, info, apoyos=(), **o):
        d.forma(clave, nombre, figuras, S, info, apoyos, **{**G, **o})

    def par(clave, nombre, dibujo, info, apoyos=(), **o):
        d.par(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})

    def giratorias(clave, nombre, dibujo, info, apoyos=(), pos=(0, 0, 0), genero="o", tapa=(), **o):
        """Pieza torneada, una por rueda: la izquierda se gira media vuelta para que su cara mire hacia afuera."""
        for suf, (macho, hembra, s) in LADO.items():
            pieza(clave + suf, f"{nombre} {hembra if genero == 'a' else macho}", dibujo, info, [a.replace("*", suf) for a in apoyos], pos=(pos[0], pos[1], s * pos[2]), giro=(0, 0 if s > 0 else 180, 0),
                  tapa=[t.replace("*", suf) for t in tapa], tipo=clave, cantidad=2, mira=(0.35, 0.35, s), **o)

    def varias(clave, nombre, dibujo, info, pos, apoyos=(), **o):
        d.varias(clave, nombre, dibujo, S, info, pos, apoyos, **{**G, **o})

    # ---------- Bastidor ----------
    S = "Bastidor"
    todo = ["chasis", "carroceria", "interior"]
    pieza("bastidor", "Bastidor", "bbBastidor", ("Dos largueros de acero en forma de C.", "Es la columna del bus: sostiene el motor, los ejes y la carrocería.", "Va de adelante hacia atrás, por debajo del piso."), args=[b], grupos=todo)
    xs = (408, 110, 20, -140, -290, -410, -560, -718) if C else (540, 420, 250, 60, -70, -230, -420, -640)
    varias("travesanoBastidor", "Travesaño del bastidor", "bbTravesanoBastidor", ("Viga corta de acero.", "Une los dos largueros y evita que el bastidor se tuerza.", "Va de un larguero al otro."), [(x, y1 - 5, 0) for x in xs], ["bastidor"], args=[7], sujeta="4 pernos cada uno")
    bases = [d.x0 - 30 - i * 150 for i in range(6)]
    for suf, (o, _, s) in LADO.items():
        varias(f"abrazaderaPiso{suf}", f"Sujetador de la carrocería, lado {o}", "bbAbrazaderaPiso", ("Placa de acero con un cojín de hule.", "Une la carrocería con el bastidor sin que rechinen.", "Va en el costado del larguero."), [(x, y1 - 7, s * 48.6) for x in bases], ["bastidor"], giros=[(0, 0 if s > 0 else 180, 0)] * 6, sujeta="2 pernos cada uno")
    forma("ganchoTras", "Barra de arrastre trasera", [["tubo", "negroBrillante", [[0, 0, -20], [-9, 0, -16], [-12, 0, 0], [-9, 0, 16], [0, 0, 20]], 1.6]], ("Aro de acero.", "Permite remolcar el bus desde atrás.", "Va al final del bastidor."), ["bastidor"], pos=(-726 if C else -646, 74, 0), sujeta="4 pernos")

    # ---------- Suspension ----------
    S = "Suspensión"

    def ballesta(cual, nombre, x, z, y, n, g, largo, sube, w, abajo):
        ojo = y + (n - 1) * g + sube + 2.2
        for suf, (o, a, s) in LADO.items():
            for punta, columpio in (("Del", False), ("Tras", True)):
                dx = (largo + 1.4) * (1 if punta == "Del" else -1)
                pieza(f"percha{cual}{punta}{suf}", f"{'Columpio' if columpio else 'Soporte fijo'} de la ballesta {nombre} {a}", "bbPerchaBallesta",
                      ("Dos placas con pasadores.", "Se mece para que la ballesta pueda estirarse.", "Va en la punta trasera de la ballesta.") if columpio else ("Soporte de acero con pasador.", "Fija la punta de la ballesta al bastidor.", "Va en la punta delantera de la ballesta."), ["bastidor"],
                      args=[6, columpio], pos=(x + dx, ojo + 6, s * z), tipo=f"percha{cual}{punta}", cantidad=2, sujeta="4 pernos", mira=(0.4, 0.2, s))
            for i in range(n):
                l = largo if i == 0 else round(largo * (1 - i / (n + 0.6)), 1)
                pieza(f"ballesta{cual}{suf}{i + 1}", f"Hoja {i + 1} de la ballesta {nombre} {a}", "bbHojaBallesta", ("Hoja de acero para resortes" + (", con ojos en las puntas." if i == 0 else "."), "Se dobla para absorber los golpes del camino.", f"Va en el paquete de hojas del lado {o}."),
                      [f"percha{cual}Del{suf}", f"percha{cual}Tras{suf}"] if i == 0 else [f"ballesta{cual}{suf}{i}"], args=(l, sube, w, g, i == 0, largo), pos=(x, y + (n - 1 - i) * g, s * z), tipo=f"ballesta{cual}{i + 1}", cantidad=2, mira=(0.4, 0.2, s))
            alto = n * g + abajo
            for k, dx in enumerate((-7, 7)):
                pieza(f"pernoU{cual}{suf}{k + 1}", f"Perno en U {'trasero' if k == 0 else 'delantero'} de la ballesta {nombre} {a}", "bbPernoU", ("Barra de acero doblada en forma de U.", "Aprieta la ballesta contra el eje.", "Abraza el paquete de hojas y el eje."), [f"ballesta{cual}{suf}{n}", "vigaDel" if cual == "Del" else "carcasaTras"],
                      args=(w + 2.6, alto), pos=(x + dx, y + n * g, s * z), tipo=f"pernoU{cual}", cantidad=4, sujeta="2 tuercas")
            pieza(f"placaBallesta{cual}{suf}", f"Placa de la ballesta {nombre} {a}", "bbPlacaBallesta", ("Placa gruesa de acero.", "Recibe los pernos en U.", "Va debajo del eje."), [f"pernoU{cual}{suf}1", f"pernoU{cual}{suf}2"], args=(24, w + 8), pos=(x, y + n * g - alto + 5, s * z), tipo=f"placaBallesta{cual}", cantidad=2)
            forma(f"topeBallesta{cual}{suf}", f"Tope de hule {nombre} {o}", [["y", "hule", 3.4, 6, [0, 0, 0], 4.6], ["y", "acero", 5, 1, [0, 3.4, 0]]], ("Taco de hule.", "Evita que el eje golpee el bastidor.", "Va debajo del larguero."), ["bastidor"], pos=(x, y1 - 1 if cual == "Tras" else y0 - 4, s * (z if cual == "Tras" else 45)), tipo=f"tope{cual}", cantidad=2)
    ballesta("Del", "delantera", ex, 43, 47.6, 3, 1.7, 66, 10, 7.6, 14)
    ballesta("Tras", "trasera", -ex, 52, 62.6, 8, 1.4, 74, 5, 7.6, 25)
    for cual, x, z, dx, yb, n in (("Del", ex, 56, 26, 40, "delantero"), ("Tras", -ex, 38, 30 if not C else -30, 46, "trasero")):
        par(f"amortiguador{cual}", f"Amortiguador {n}", "bbAmortiguador", ("Tubo con aceite y un pistón.", "Frena el rebote de las ballestas.", "Va del bastidor al eje."), ["bastidor", "vigaDel" if cual == "Del" else "carcasaTras"], args=[[0, 0, 0], [dx, 86 - yb, 0]], pos=(x + (8 if dx > 0 else -8), yb, z), sujeta="2 pernos")
    pieza("barraEstabilizadora", "Barra estabilizadora delantera", "bbBarra", ("Barra de acero en forma de U.", "Reduce la inclinación en las curvas.", "Va detrás del eje delantero."), ["vigaDel", "bastidor"], args=[[[0, 36, -58], [-30, 38, -58], [-36, 38, -50], [-36, 38, 0], [-36, 38, 50], [-30, 38, 58], [0, 36, 58]], 1.9, "chasis", 3], pos=(ex - 6, 0, 0), sujeta="2 abrazaderas")

    # ---------- Eje delantero ----------
    S = "Eje delantero y dirección"
    KP = 84
    pieza("vigaDel", "Viga del eje delantero", "bbVigaDelantera", ("Viga forjada con forma de I.", "Soporta el peso del frente.", "Va de rueda a rueda, adelante."), ["ballestaDelDer3", "ballestaDelIzq3"], pos=(ex, RUEDA, 0))
    par("pivote", "Pivote de dirección", "bbPivote", ("Perno grueso de acero.", "Es el eje sobre el que gira la rueda al doblar.", "Une la viga con la mangueta."), ["mangueta*"], pos=(ex, RUEDA, KP), igual=False)
    par("mangueta", "Mangueta", "bbMunon", ("Pieza forjada con un eje corto.", "Sostiene la rueda delantera y la deja girar a los lados.", "Va en la punta de la viga."), ["vigaDel"], genero="a", pos=(ex, RUEDA, KP))
    par("brazoMangueta", "Brazo de dirección", "bbBrazoMunon", ("Palanca de acero.", "Une la mangueta con la barra de acoplamiento.", "Va atornillada a la mangueta."), ["mangueta*"], args=[20], pos=(ex, RUEDA, KP))
    par("terminal", "Terminal de la barra de acoplamiento", "bbTerminal", ("Rótula de acero con guardapolvo.", "Permite que la barra se mueva en todas direcciones.", "Va en la punta de la barra."), ["brazoMangueta*"], pos=(ex - 20, RUEDA - 12, KP - 8), sujeta="1 tuerca con pasador")
    pieza("barraAcoplamiento", "Barra de acoplamiento", "bbBarra", ("Tubo de acero.", "Hace que las dos ruedas delanteras giren juntas.", "Va detrás del eje delantero."), ["terminalDer", "terminalIzq"], args=[[[0, 0, -74], [0, 0, 0], [0, 0, 74]], 2.4], pos=(ex - 20, RUEDA - 12, 0), sujeta="2 abrazaderas")
    xs_ = 398 if C else 432
    pieza("cajaDireccion", "Caja de la dirección hidráulica", "bbCajaDireccion", ("Caja de fundición con engranes y pistón.", "Multiplica la fuerza del conductor con aceite a presión.", "Va en el larguero izquierdo."), ["bastidor"], pos=(xs_, 86, -54), giro=(180, 0, 0) if C else (0, 180, 0), sujeta="4 pernos")
    pieza("brazoPitman", "Brazo Pitman", "bbBrazoPitman", ("Palanca de acero.", "Pasa el giro de la caja a la barra de dirección.", "Va en el eje de salida de la caja."), ["cajaDireccion"], args=[22], pos=(xs_, 86, -70), sujeta="1 tuerca grande")
    pieza("barraDireccion", "Barra de dirección", "bbBarra", ("Barra de acero con rótulas.", "Empuja o jala la rueda izquierda.", "Va del brazo Pitman a la mangueta."), ["brazoPitman", "brazoSuperior"], args=[[[xs_, 64, -73], [(xs_ + ex) / 2, 66, -73.4], [ex + 4 if C else ex, 68, -74]], 1.9, "chasis", 3])
    forma("brazoSuperior", "Brazo superior de la mangueta izquierda", [["caja", "chasis", [7, 3, 16], [0, 0, 0], 1], ["y", "zinc", 1.6, 1.6, [0, -2.2, -4], 1.6, 6]], ("Palanca forjada.", "Recibe el empuje de la barra de dirección.", "Va arriba de la mangueta izquierda."), ["manguetaIzq"], pos=(ex, 68, -78))
    xv, yv, zv = (236, 170, -62) if C else (516, 170, -62)
    pieza("flechaDireccion", "Flecha de la dirección", "bbBarra", ("Eje de acero con dos juntas.", "Une la columna del volante con la caja de dirección.", "Va por debajo del piso." if not C else "Atraviesa la pared del motor."), ["cajaDireccion"], args=[[[xs_ - 18, 86, -54], [300, 98, -58], [xv + 26, yv - 50, zv]] if C else [[xs_ + 18, 86, -54], [xs_ + 60, 88, -58], [xv + 25, yv - 49, zv]], 1.4], grupos=["chasis", "interior"])
    forma("depositoDireccion", "Depósito de la dirección hidráulica", [["y", "negro", 6, 13], ["y", "negroMate", 4, 2.4, [0, 7.6, 0]], ["x", "negro", 1.2, 4, [7, -4, 0]]], ("Depósito de plástico.", "Guarda el aceite de la dirección.", "Va cerca del motor."), ["bastidor"], pos=(300, 126, -62) if C else (-500, 112, 60), sujeta="2 abrazaderas")

    # ---------- Frenos y ruedas ----------
    def tren(cual, adj, x, zp, w, zm, zc, zf, l, dobles):
        """zp: plato; zm: maza; zc: camara; zf: cara de la rueda."""
        nonlocal S
        S = f"Frenos {adj}s"
        base = "mangueta*" if cual == "Del" else "carcasaTras"
        P = dict(pos=(x, RUEDA, zp))
        par(f"platoFreno{cual}", f"Araña del freno {adj}", "bbPlatoFreno", ("Placa gruesa de acero.", "Sostiene las zapatas.", "Va atornillada al eje."), [base], sujeta="8 pernos", **P)
        par(f"guardapolvo{cual}", f"Guardapolvo del freno {adj}", "bbGuardapolvo", ("Lámina redonda.", "Evita que entren tierra y agua al freno.", "Va detrás del tambor."), [f"platoFreno{cual}*"], sujeta="4 pernos", **P)
        par(f"levaS{cual}", f"Eje de la leva en S {adj}", "bbLevaS", ("Eje con la punta en forma de S.", "Al girar separa las zapatas contra el tambor.", "Va entre las dos zapatas."), [f"platoFreno{cual}*"], args=[l], **P)
        for k, (n, lado) in enumerate((("delantera", 1), ("trasera", -1))):
            par(f"zapata{cual}{k + 1}", f"Zapata {n} del freno {adj}", "bbZapata", ("Media luna de acero con balata.", "Roza el tambor y frena la rueda.", "Va dentro del tambor."), [f"platoFreno{cual}*", f"levaS{cual}*"], args=(lado, w), **P)
        par(f"resorteFreno{cual}", f"Resorte de las zapatas, freno {adj}", "bbResorteFreno", ("Resorte de acero.", "Regresa las zapatas al soltar el pedal.", "Une las dos zapatas."), [f"zapata{cual}1*", f"zapata{cual}2*"], **P)
        za = zp + 8 - l
        par(f"ajustador{cual}", f"Ajustador automático del freno {adj}", "bbAjustadorFreno", ("Palanca con mecanismo interno.", "Mantiene la distancia correcta aunque se gaste la balata.", "Va en la punta del eje de la leva."), [f"levaS{cual}*"], pos=(x, RUEDA + 15.4, za))
        par(f"camara{cual}", f"Cámara de freno {'delantera' if cual == 'Del' else 'trasera, con freno de estacionamiento'}, lado", "bbCamaraFreno",
            ("Cápsula con diafragma de hule." if cual == "Del" else "Cápsula doble: una con diafragma y otra con un resorte muy fuerte.", "El aire empuja la varilla y aplica el freno." if cual == "Del" else "Frena con aire y, sin aire, el resorte deja el bus frenado.", "Va unida al ajustador."), [f"ajustador{cual}*"], args=[cual == "Tras"], pos=(x - 12, RUEDA + 30, za), sujeta="2 tuercas")
        S = f"Ruedas {adj[:-1]}as"
        giratorias(f"retenMaza{cual}", f"Retén de la maza {adj[:-1]}a, lado", "bbReten", ("Aro de hule con labio.", "Evita que el aceite llegue a los frenos.", "Va en la parte interior de la maza."), [base], args=(8.4, 5.2, 1.4), pos=(x, RUEDA, zm + (10.4 if cual == "Del" else 0.4)))
        giratorias(f"rodamientoInt{cual}", f"Rodamiento interior {adj}", "bbRodamientoConico", ("Rodamiento de rodillos cónicos.", "Deja girar la rueda y aguanta el peso.", "Va dentro de la maza."), [f"retenMaza{cual}*"], args=(7.6, 4.4 if cual == "Del" else 5.6, 3), pos=(x, RUEDA, zm + (12.4 if cual == "Del" else 2.4)))
        giratorias(f"abs{cual}", f"Aro del ABS {adj}", "bbAnilloAbs", ("Aro con dientes.", "Un sensor cuenta sus dientes para saber si la rueda se bloquea.", "Va en la maza."), [f"maza{cual}*"], pos=(x, RUEDA, zm + (13 if cual == "Del" else 3)))
        par(f"maza{cual}", f"Maza {adj[:-1]}a", "bbMaza", ("Pieza de hierro con diez birlos.", "Une la rueda y el tambor con el eje.", "Gira sobre dos rodamientos."), [f"rodamientoInt{cual}*", f"resorteFreno{cual}*", f"guardapolvo{cual}*"], genero="a", args=[cual == "Del"], pos=(x, RUEDA, zm), tapa=[f"rodamientoInt{cual}*", f"retenMaza{cual}*"])
        giratorias(f"rodamientoExt{cual}", f"Rodamiento exterior {adj}", "bbRodamientoConico", ("Rodamiento de rodillos cónicos, más pequeño.", "Completa el apoyo de la maza.", "Va en la punta del eje."), [f"maza{cual}*"], args=(5.4 if cual == "Del" else 6.8, 3.2 if cual == "Del" else 5, 2.6), pos=(x, RUEDA, zm + (30 if cual == "Del" else 26)))
        giratorias(f"tuercaMaza{cual}", f"Tuerca de la maza {adj[:-1]}a", "bbTuercaMaza", ("Tuerca grande de ocho lados con seguro.", "Ajusta los rodamientos.", "Va en la punta del eje."), [f"rodamientoExt{cual}*"], genero="a", args=[4 if cual == "Del" else 6.6], pos=(x, RUEDA, zm + (32.6 if cual == "Del" else 28.6)))
        par(f"tambor{cual}", f"Tambor de freno {adj}", "bbTambor", ("Tambor de hierro de 41.9 cm de diámetro.", "Las zapatas lo aprietan por dentro para frenar.", "Va entre la maza y la rueda."), [f"maza{cual}*"], args=[w], pos=(x, RUEDA, zp), tapa=[f"zapata{cual}1*", f"zapata{cual}2*", f"resorteFreno{cual}*", f"levaS{cual}*", f"platoFreno{cual}*", f"abs{cual}*"])
        if cual == "Del":
            par("tapaMaza", "Tapa de la maza delantera", "bbTapaMaza", ("Tapa cromada con aceite adentro.", "Protege y lubrica los rodamientos.", "Va al centro de la rueda."), ["tuercaMazaDel*", "rinDel*"], genero="a", pos=(x, RUEDA, zm + 34), tapa=["tuercaMazaDel*", "rodamientoExtDel*"], sujeta="6 pernos")
        for k, dir_ in enumerate((1, -1) if dobles else (-1,)):
            n = f"{cual}{('Ext' if dir_ > 0 else 'Int') if dobles else ''}"
            nom = f"{adj[:-1]}a{(' exterior' if dir_ > 0 else ' interior') if dobles else ''}"
            pul = (C and (not dobles or dir_ > 0))
            antes = [f"tambor{cual}*"] if not dobles or dir_ < 0 else [f"rin{cual}Int*"]
            par(f"rin{n}", f"Rin de la rueda {nom}, lado", "bbRin", (f"Rin de {'aluminio pulido' if pul else 'acero'} de 22.5 pulgadas con diez agujeros.", "Sostiene la llanta.", "Va atornillado a la maza."), antes, args=(dir_, pul), pos=(x, RUEDA, zf + (0 if dir_ > 0 or not dobles else -0.4)))
            par(f"valvula{n}", f"Válvula de la rueda {nom}, lado", "bbValvulaRueda", ("Tubo de latón con tapón.", "Por aquí se infla la llanta.", "Va en el rin."), [f"rin{n}*"], args=[dir_ if dobles else 1], pos=(x, RUEDA, zf if dobles else zf - 12))
            par(f"llanta{n}", f"Llanta {nom}", "bbLlanta", ("Llanta sin cámara 11R22.5.", "Soporta el peso y agarra el camino.", "Va montada en el rin."), [f"rin{n}*"], genero="a", args=(dir_, pul), pos=(x, RUEDA, zf))
        par(f"tuercasRueda{cual}", f"Tuercas de la rueda {adj[:-1]}a, lado", "bbTuercasRueda", ("Diez tuercas cromadas.", "Aprietan la rueda contra la maza.", "Van en los birlos."), [f"rin{cual}Ext*" if dobles else f"rin{cual}*"], args=[1.6], pos=(x, RUEDA, zf))
    tren("Del", "delantero", ex, KP + 9.6, 12, KP, 0, 113.6, 32, False)
    tren("Tras", "trasero", -ex, 62.2, 17.8, 64.4, 0, 88, 40, True)

    # ---------- Aire ----------
    S = "Sistema de aire"
    tanques = [("primario", "cuadro", -1, -10 if C else 90), ("secundario", "cuadro", -1, -100 if C else 0), ("húmedo", "cuadro", 1, -60 if C else 20)] + ([] if C else [("de accesorios", "cuadro", 1, 110)])
    for i, (n, mat, s, x) in enumerate(tanques, 1):
        forma(f"soporteTanque{i}", f"Soporte del tanque de aire {i}", [["perfil", "chasis", [[-11, 0], [11, 0], [13, 22], [-13, 22]], -1, 1, 1], ["aro", "acero", 12.4, 0.5, [0, 7, 12], "x"], ["perno", "zinc", [-6, 14, 1], "+z", 1], ["perno", "zinc", [6, 14, 1], "+z", 1]], ("Placa y cinta de acero.", "Sostiene el tanque de aire.", "Va en el costado del larguero."), ["bastidor"], pos=(x, 72, s * 48.6), giro=(0, 0 if s > 0 else 180, 0), tipo="soporteTanque", cantidad=len(tanques), sujeta="4 pernos")
        pieza(f"tanqueAire{i}", f"Tanque de aire {n}", "bbTanqueAire", ("Cilindro de acero.", {"húmedo": "Recibe primero el aire y junta el agua que queda."}.get(n, "Guarda aire a presión para la puerta y la suspensión." if "acc" in n else "Guarda aire a presión para los frenos."), "Va por fuera del bastidor."), [f"soporteTanque{i}"], args=[56, 12, mat], pos=(x, 79, s * 61.6), mira=(0.3, 0.2, s))
    xsec = -170 if C else -120
    pieza("secadorAire", "Secador de aire", "bbSecadorAire", ("Cilindro con filtro de granos.", "Quita el agua y el aceite del aire.", "Va entre el compresor y los tanques."), ["bastidor"], pos=(xsec, 80, 60), sujeta="3 pernos")
    pieza("gobernadorAire", "Gobernador de aire", "bbValvulaAire", ("Válvula pequeña.", "Detiene el compresor cuando los tanques están llenos.", "Va junto al secador."), ["secadorAire"], args=(2.6, 3), pos=(xsec - 16, 84, 52), sujeta="2 pernos")
    pieza("valvulaPedal", "Válvula del pedal de freno", "bbValvulaAire", ("Válvula doble de aire.", "Manda aire a los frenos según cuánto se pisa el pedal.", "Va debajo del piso, bajo el pedal."), ["bastidor"], args=(5, 6), pos=(xv + 36, 92, -52), sujeta="3 pernos")
    pieza("valvulaRele", "Válvula relé trasera", "bbValvulaAire", ("Válvula de gran caudal.", "Hace que los frenos traseros respondan rápido.", "Va cerca del eje trasero."), ["bastidor"], args=(5.4, 6), pos=(-ex + 86, 82, -34), sujeta="2 pernos")
    pieza("valvulaDescarga", "Válvula de descarga rápida", "bbValvulaAire", ("Válvula de aire.", "Suelta los frenos delanteros al levantar el pie.", "Va cerca del eje delantero."), ["bastidor"], args=(3.6, 3), pos=(ex - 34, 80, 34), sujeta="2 pernos")
    y = 90
    tubos = [
        ("lineaCompresor", "Tubo del compresor al secador", "cobre", 0.9, [[m.x + (10 if C else 30), 84, 34], [m.x - 60 if C else m.x + 90, 76, 38], [xsec + (40 if C else -30), 76, 38], [xsec, 74, 54]], ["compresorFrenos"], "Lleva el aire caliente del compresor al secador."),
        ("lineaPrimaria", "Línea de aire primaria", "aireVerde", 0.6, [[tanques[0][3], 90, -58], [tanques[0][3] - 40, y, -40], [-ex + 110, y, -40], [-ex + 88, 84, -34]], ["tanqueAire1"], "Alimenta los frenos traseros."),
        ("lineaSecundaria", "Línea de aire secundaria", "aireRojo", 0.6, [[tanques[1][3], 90, -58], [tanques[1][3] + 50, y, -39], [ex - 60, y, -39], [ex - 34, 84, -10], [ex - 34, 82, 32]], ["tanqueAire2", "valvulaDescarga"], "Alimenta los frenos delanteros."),
        ("lineaMando", "Línea de mando del freno", "aireAzul", 0.6, [[xv + 34, 86, -50], [xv - 20, 87, -38], [-ex + 120, 87, -37], [-ex + 88, 80, -34]], ["valvulaPedal"], "Avisa a la válvula relé cuándo frenar."),
    ]
    for cl, n, mt, r, pts, ap, uso in tubos:
        forma(cl, n, [["tubo", mt, pts, r]], ("Tubo flexible de nailon." if mt != "cobre" else "Tubo de cobre.", uso, "Recorre el bastidor por dentro."), ["bastidor", *ap], sujeta="varias grapas")
    for cual, x, za, val, dl in (("Del", ex, KP + 9.6 + 8 - 32, "valvulaDescarga", 6), ("Tras", -ex, 62.2 + 8 - 40, "valvulaRele", 60)):
        par(f"mangueraFreno{cual}", f"Manguera del freno {'delantero' if cual == 'Del' else 'trasero'}", [["tubo", "hule", [[x - 21, 92, za], [x - 22, 97, za - 6], [x - 26 + (dl if cual == "Tras" else 0), 92, 34 if cual == "Del" else 24]], 0.9]], ("Manguera de hule reforzado.", "Lleva el aire a la cámara de freno.", "Va del bastidor al eje."), [f"camara{cual}*", val])

    # ---------- Enfriamiento ----------
    S = "Enfriamiento"
    if C:
        forma("baseRadiador", "Base del radiador", [["caja", "chasis", [10, 5, 98], [0, 0, 0], 0.6], ["y", "hule", 4, 4, [0, -4, -40]], ["y", "hule", 4, 4, [0, -4, 40]]], ("Viga corta con cojines de hule.", "Sostiene el radiador.", "Va al frente del bastidor."), ["bastidor"], pos=(397, 78, 0), sujeta="2 pernos")
        pieza("radiador", "Radiador", "bbRadiador", ("Panel con tubos y aletas de aluminio.", "Enfría el refrigerante con el aire del camino.", "Va detrás de la parrilla."), ["baseRadiador"], args=(76, 96, 4), pos=(397, 119, 0), sujeta="4 pernos")
        pieza("tolva", "Tolva del ventilador", "bbTolva", ("Marco de plástico.", "Dirige el aire del ventilador por todo el radiador.", "Va detrás del radiador."), ["radiador"], args=(74, 92, 34), pos=(392.6, 118, 0), giro=(0, 180, 0), sujeta="6 pernos")
        pieza("posenfriador", "Enfriador del aire de admisión", "bbRadiador", ("Panel de aluminio.", "Enfría el aire que comprime el turbo.", "Va delante del radiador."), ["radiador"], args=(58, 96, 3, "aluminio"), pos=(403.4, 119, 0), sujeta="4 pernos")
        pieza("condensador", "Condensador del aire acondicionado", "bbRadiador", ("Panel delgado de aluminio.", "Enfría el gas del aire acondicionado.", "Va delante de los otros dos paneles."), ["posenfriador"], args=(46, 84, 2, "aluminio"), pos=(408.6, 119, 0), sujeta="4 pernos")
        mangueras = [("mangueraSup", "Manguera superior del radiador", 2.6, [[372, 141, 6], [382, 151, 16], [392, 154, 26]], "Lleva el refrigerante caliente del motor al radiador."), ("mangueraInf", "Manguera inferior del radiador", 2.8, [[393, 84, -28], [380, 78, -30], [366, 96, -16], [362, 108, -6]], "Regresa el refrigerante frío al motor.")]
        carga = [("tuboCacCaliente", "Tubo del turbo al enfriador", [[334, 146, 34], [356, 138, 54], [388, 140, 58], [401, 140, 48]], "Lleva el aire caliente del turbo al enfriador."), ("tuboCacFrio", "Tubo del enfriador al motor", [[401, 98, -48], [386, 104, -56], [366, 134, -48], [352, 146, -24]], "Lleva el aire frío al múltiple de admisión.")]
        dep = (300, 148, 58)
    else:
        X = -601
        forma("baseRadiador", "Marco del radiador", [["caja", "chasis", [78, 5, 22], [0, 0, 0], 0.6], ["caja", "chasis", [6, 14, 30], [-28, 5, 26], 0.4], ["caja", "chasis", [6, 14, 30], [28, 5, 26], 0.4]], ("Marco de acero con dos ménsulas.", "Sostiene el radiador y los ventiladores.", "Va en la esquina trasera izquierda."), ["bastidor"], pos=(X, 80, -101), sujeta="4 pernos")
        pieza("radiador", "Radiador", "bbRadiador", ("Panel con tubos y aletas de aluminio.", "Enfría el refrigerante.", "Va de lado, detrás de las rejillas de la esquina izquierda."), ["baseRadiador"], args=(72, 72, 4), pos=(X, 119, -101), giro=(0, 90, 0), sujeta="4 pernos")
        pieza("posenfriador", "Enfriador del aire de admisión", "bbRadiador", ("Panel de aluminio.", "Enfría el aire que comprime el turbo.", "Va por fuera del radiador."), ["radiador"], args=(60, 72, 3, "aluminio"), pos=(X, 119, -107.6), giro=(0, 90, 0), sujeta="4 pernos")
        pieza("tolva", "Tolva del ventilador", "bbTolva", ("Marco de plástico.", "Dirige el aire por todo el radiador.", "Va por dentro del radiador."), ["radiador"], args=(70, 70, 30), pos=(X, 119, -97), giro=(0, 90, 0), sujeta="6 pernos")
        forma("motorVentilador", "Motor hidráulico del ventilador", [["z", "fundicion", 6, 12, [0, 0, 6]], ["z", "aceroPulido", 1.6, 6, [0, 0, -2]], ["caja", "chasis", [70, 5, 3], [0, 0, 2], 0.4], ["x", "laton", 1.2, 4, [7, 0, 9], 1.2, 6]], ("Motor movido por aceite a presión.", "Hace girar el ventilador sin depender de una correa.", "Va detrás del ventilador."), ["tolva"], pos=(X, 119, -80), sujeta="4 pernos")
        pieza("ventilador", "Ventilador", "bbVentilador", ("Ventilador de nueve aspas.", "Jala aire a través del radiador.", "Va junto al radiador, en el costado."), ["motorVentilador"], args=(28.6, 9), pos=(X, 119, -90), sujeta="4 pernos")
        mangueras = [("mangueraSup", "Manguera superior del radiador", 2.6, [[-622, 126, -10], [-636, 148, -30], [-634, 156, -70], [-624, 152, -94]], "Lleva el refrigerante caliente del motor al radiador."), ("mangueraInf", "Manguera inferior del radiador", 2.8, [[-579, 86, -96], [-574, 74, -70], [-612, 78, -34], [-628, 100, -10]], "Regresa el refrigerante frío al motor.")]
        carga = [("tuboCacCaliente", "Tubo del turbo al enfriador", [[-586, 138, -38], [-600, 158, -60], [-622, 158, -92], [-622, 144, -106]], "Lleva el aire caliente del turbo al enfriador."), ("tuboCacFrio", "Tubo del enfriador al motor", [[-580, 144, -106], [-572, 164, -80], [-576, 170, -20], [-575, 156, 22]], "Lleva el aire frío al múltiple de admisión.")]
        dep = (-540, 160, -84)
        forma("bombaVentilador", "Bomba hidráulica del ventilador", [["x", "fundicion", 5.4, 14], ["x", "aceroPulido", 1.6, 5, [9, 0, 0]], ["y", "laton", 1.2, 4, [0, 6.6, 0], 1.2, 6]], ("Bomba de pistones.", "Da presión al aceite que mueve el ventilador.", "Va en el costado del motor."), ["bastidor"], pos=(-532, 66, 34), sujeta="2 pernos")
    for cl, n, r, pts, uso in mangueras:
        forma(cl, n, [["tubo", "hule", pts, r]] + [["aro", "acero", r + 0.3, 0.35, pts[-1], "x" if C else "z"]], ("Manguera de hule moldeado.", uso, "Une el motor con el radiador."), ["radiador", "culata"], sujeta="2 abrazaderas")
    for cl, n, pts, uso in carga:
        pieza(cl, n, "bbTuboGrueso", ("Tubo de aluminio con uniones de silicona.", uso, "Va alrededor del motor."), ["posenfriador", "culata"], args=(pts, 3.8, "aluminio", [0, len(pts) - 1]), sujeta="2 abrazaderas")
    pieza("depositoAgua", "Depósito de refrigerante", "bbDeposito", ("Tanque de plástico con tapón de presión.", "Guarda el refrigerante que se expande con el calor.", "Va en la parte alta, junto al motor."), ["bastidor"], args=(16, 22, 30), pos=dep, sujeta="4 pernos")

    # ---------- Admision ----------
    S = "Admisión y escape"
    if C:
        pf, toma = (326, 146, -50), [[342, 146, -48], [356, 160, -30], [354, 164, 4], [342, 150, 30]]
    else:
        pf, toma = (-548, 158, 78), [[-562, 158, 70], [-590, 166, 40], [-598, 164, -10], [-590, 140, -30]]
    forma("filtroAire", "Caja del filtro de aire", [["x", "negro", 14, 30], ["x", "negro", 14.6, 3, [-13, 0, 0]], ["x", "negroMate", 6, 6, [16, 0, 0]], ["y", "negroMate", 5, 8, [-4, -13, 0]], ["perno", "zinc", [-15, 8, 8], "-x", 0.9], ["perno", "zinc", [-15, -8, 8], "-x", 0.9]], ("Caja redonda de plástico.", "Aloja el filtro que limpia el aire del motor.", "Va " + ("bajo el cofre, a la izquierda." if C else "atrás, a la derecha.")), ["bastidor"], pos=pf, sujeta="2 cintas", giro=(0, 0 if C else 180, 0))
    forma("elementoFiltro", "Elemento del filtro de aire", [["torno", "papel", [[6, -11], [11, -11], [11, 11], [6, 11], [6, -11]], [0, 0, 0], "x"], ["aro", "hule", 10, 1, [11, 0, 0], "x"], ["aro", "hule", 10, 1, [-11, 0, 0], "x"]], ("Cilindro de papel plegado.", "Retiene el polvo del aire.", "Va dentro de la caja."), [], pos=pf)
    d.catalogo.piezas[-2]["_tapa"].append("elementoFiltro")
    d.catalogo.piezas[-2]["_apoyos"].append("elementoFiltro")
    pieza("tomaAire", "Conducto del filtro al turbo", "bbTuboGrueso", ("Tubo de aluminio con uniones de hule.", "Lleva el aire limpio al turbo.", "Pasa por encima del motor."), ["filtroAire", "culata"], args=(toma, 4.6, "negroMate", [0, 3]), sujeta="2 abrazaderas")

    # ---------- Escape ----------
    if C:
        tramos = [("tuboEscape1", "Tubo de bajada del escape", [[318, 142, 36], [300, 132, 46], [276, 104, 38], [262, 76, 30], [240, 74, 30]], ["bastidor", "culata"]),
                  ("silenciador", None, (180, 74, 30), None),
                  ("tuboEscape2", "Tubo intermedio del escape", [[122, 74, 30], [-220, 74, 30], [-290, 80, 14], [-420, 80, 14], [-470, 76, 30], [-560, 76, 30]], ["silenciador"]),
                  ("tuboEscape3", "Tubo de salida del escape", [[-560, 76, 30], [-690, 76, 28], [-722, 82, 0], [-728, 84, -60], [-740, 84, -96], [-752, 86, -108]], ["tuboEscape2"])]
        colgantes = [(60, 86, 30), (-120, 86, 30), (-520, 88, 30), (-660, 88, 28)]
    else:
        tramos = [("tuboEscape1", "Tubo del turbo al filtro de partículas", [[-566, 136, -38], [-546, 118, -50], [-532, 92, -66], [-516, 80, -78], [-508, 79, -78]], ["bastidor", "culata"]),
                  ("silenciador", None, (-472, 79, -78), None),
                  ("tuboEscape2", "Tubo de enlace con urea", [[-436, 79, -78], [-424, 76, -78], [-420, 66, -78], [-424, 55, -78], [-436, 53, -78]], ["silenciador"]),
                  ("reduccionCatalitica", None, (-472, 53, -78), None),
                  ("tuboEscape3", "Tubo de salida del escape", [[-508, 53, -78], [-560, 50, -78], [-640, 48, -78], [-672, 48, -78]], ["reduccionCatalitica"])]
        colgantes = [(-450, 96, -78), (-490, 96, -78), (-620, 60, -78)]
    for cl, n, pts, ap in tramos:
        if cl == "silenciador" and C:
            pieza(cl, "Silenciador", "bbSilenciador", ("Cilindro de acero con cámaras por dentro.", "Reduce el ruido del motor.", "Va debajo del piso."), ["tuboEscape1"], args=(104, 12, "galvanizado", 3), pos=pts, sujeta="2 abrazaderas")
        elif cl == "silenciador":
            pieza(cl, "Filtro de partículas diésel", "bbSilenciador", ("Cilindro de acero con un panal de cerámica.", "Atrapa el hollín y lo quema.", "Va atrás, a la izquierda, debajo del piso."), ["tuboEscape1"], args=(60, 12, "aceroPulido", 4), pos=pts, sujeta="2 cintas")
        elif cl == "reduccionCatalitica":
            pieza(cl, "Catalizador de reducción selectiva", "bbSilenciador", ("Cilindro de acero con catalizador.", "Usa urea para limpiar los gases contaminantes y también silencia.", "Va debajo del filtro de partículas."), ["tuboEscape2"], args=(60, 12, "aceroPulido", 3), pos=pts, sujeta="2 cintas")
        else:
            pieza(cl, n, "bbTuboGrueso", ("Tubo de acero aluminizado.", "Conduce los gases quemados.", "Va por debajo del bus."), ap, args=(pts, 5, "galvanizado", [0]), sujeta="1 abrazadera")
    varias("colgante", "Colgante del escape", "bbColgante", ("Aro de acero con hule.", "Sostiene el tubo y absorbe la vibración.", "Va entre el piso y el escape."), [(x, y - 13, z) for x, y, z in colgantes], ["bastidor"])
    if C:
        pieza("chimenea", "Tubo vertical de escape cromado", "bbChimenea", ("Tubo cromado que sube hasta el techo.", "Saca el humo por arriba del bus.", "Va en la esquina trasera izquierda."), ["tuboEscape3", "traseraIzq"], args=(80, 304), pos=(-752, 0, -108), sujeta="3 abrazaderas", grupos=["chasis", "carroceria"], mira=(-1, 0.4, -0.6))

    # ---------- Combustible ----------
    S = "Combustible"
    pt, dt = ((80, 76, 78), (100, 42, 54)) if C else ((150, 78, 0), (130, 36, 78))
    pieza("jaulaTanque", "Jaula del tanque de combustible", "bbJaula", ("Armazón de tubos de acero.", "Protege el tanque en un choque.", "Rodea el tanque."), ["bastidor"], args=(dt[0] + 8, dt[1] + 6, dt[2] + 6), pos=pt, sujeta="8 pernos")
    pieza("tanque", "Tanque de combustible", "bbTanque", (f"Tanque de aluminio de unos {227 if C else 378} litros.", "Guarda el diésel.", "Va del lado derecho, por fuera del bastidor." if C else "Va entre los largueros."), ["jaulaTanque"], args=dt, pos=pt)
    varias("cintaTanque", "Cinta del tanque", "bbCinta", ("Banda de acero.", "Aprieta el tanque contra su soporte.", "Rodea el tanque."), [(pt[0] + k * dt[0] * 0.28, pt[1], pt[2]) for k in (-1, 1)], ["tanque"], args=(dt[1], dt[2]), sujeta="2 tuercas")
    forma("medidorTanque", "Medidor de combustible", [["y", "zinc", 4, 0.8], ["y", "negro", 2, 2, [0, 1.2, 0]], ["y", "acero", 0.6, dt[1] - 8, [0, -dt[1] / 2 + 4, 0]], ["caja", "naranja", [5, 2, 3], [4, -dt[1] / 2 + 4, 0], 0.6]], ("Flotador con sensor.", "Indica cuánto diésel queda.", "Va arriba del tanque."), ["tanque"], pos=(pt[0] - 30, pt[1] + dt[1] / 2 + 0.6, pt[2]), sujeta="5 tornillos", grupos=["chasis", "electrico"])
    zb = 114 if C else 112
    forma("bocaTanque", "Tubo y tapón de llenado", [["tubo", "acero", [[pt[0] + 20, pt[1] + dt[1] / 2 - 2, pt[2] + (0 if C else 30)], [pt[0] + 26, pt[1] + dt[1] / 2 + 2, pt[2] + (12 if C else 50)], [pt[0] + 30, 92, zb]], 2.6], ["z", "zinc", 5, 2.4, [pt[0] + 30, 92, zb + 1]]], ("Tubo de acero con tapón de rosca.", "Por aquí se llena el tanque.", "Sale por el costado derecho."), ["tanque"])
    fin = m.x - (30 if C else -40)
    for cl, n, dz, uso in (("lineaDiesel", "Línea de combustible", 0, "Lleva el diésel del tanque al motor."), ("lineaRetorno", "Línea de retorno", 2.4, "Regresa al tanque el diésel que sobra.")):
        forma(cl, n, [["tubo", "acero" if dz else "negro", [[pt[0] - 36, pt[1] + dt[1] / 2, pt[2] + dz], [pt[0] - 46, 92, 40 - dz], [(pt[0] + fin) / 2, 84, 39 - dz], [fin, 82, 38 - dz]], 0.6]], ("Tubo delgado.", uso, "Recorre el larguero derecho por dentro."), ["tanque", "bastidor"], sujeta="varias grapas")
    if not C:
        forma("tanqueUrea", "Tanque de urea", [["caja", "tanqueC", [44, 34, 40], [0, 0, 0], 4], ["y", "azul", 4, 3, [8, 18, 8]], ["caja", "chasis", [46, 2, 42], [0, -18, 0], 0.4]], ("Tanque de plástico con tapón azul.", "Guarda la urea que limpia los gases de escape.", "Va por fuera del bastidor, a la derecha."), ["bastidor"], pos=(-190, 78, 74), sujeta="2 cintas")
    S = "Baterías"
    xb = (72, 143) if C else (164, 245)
    G["grupos"] = ["chasis", "electrico"]
    forma("bandejaBaterias", "Bandeja corrediza de las baterías", [["caja", "chasis", [66, 1.4, 42], [0, 0, 0], 0.3], ["caja", "chasis", [66, 6, 1.2], [0, 3, 21], 0.2], ["caja", "chasis", [66, 6, 1.2], [0, 3, -21], 0.2], ["caja", "acero", [2, 2, 46], [-30, -2, 0], 0.2], ["caja", "acero", [2, 2, 46], [30, -2, 0], 0.2]], ("Bandeja de acero con rieles.", "Sale hacia afuera para revisar las baterías.", "Va en el costado izquierdo."), ["bastidor"], pos=(sum(xb) / 2, 66, -84), sujeta="4 pernos")
    varias("bateria", "Batería", "bbBateria", ("Batería de plomo de 12 voltios, tipo 31.", "Da energía para arrancar el motor.", "Va en la bandeja del costado izquierdo."), [(sum(xb) / 2 + k * 20, 77, -84) for k in (-1, 0, 1)], ["bandejaBaterias"], sujeta="1 barra")
    xm = sum(xb) / 2
    pieza("cablesBateria", "Cables entre baterías", "bbArnes", ("Cables gruesos de cobre.", "Conectan las tres baterías para sumar su corriente.", "Van sobre las baterías."), ["bateria1", "bateria2", "bateria3"], args=[[[[xm - 24, 91, -95], [xm - 14, 94, -95], [xm - 4, 91, -95]], [[xm - 4, 91, -95], [xm + 6, 94, -95], [xm + 16, 91, -95]], [[xm - 24, 91, -73], [xm - 14, 94, -73], [xm - 4, 91, -73]], [[xm - 4, 91, -73], [xm + 6, 94, -73], [xm + 16, 91, -73]]], 0.9, "negroMate"])
    xa = m.x - 60 if C else m.x + 50
    pieza("cableArranque", "Cable de la batería al arranque", "bbArnes", ("Cable rojo de cobre, muy grueso.", "Lleva la corriente al motor de arranque.", "Recorre el larguero izquierdo por dentro."), ["bateria1", "bastidor"], args=[[[[xm - 24, 91, -95], [xm - 30, 96, -70], [xm - 30, 90, -41], [(xm + xa) / 2, 90, -41], [xa, 80, -30]]], 1, "rojo"], sujeta="varias grapas")
