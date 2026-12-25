"""Carroceria: piso, arcos, laminas, ventanas, puertas, techo, frente, parte trasera y defensas."""
from ._bus import PISO, W


def agregar(d):
    b, C = d.b, d.con_cofre
    G = {"grupos": "carroceria"}
    x0, paso, n, sec = d.x0, d.paso, d.n, d.secciones
    pa, pb = d.puerta
    medios = [x0 - (i + 0.5) * paso for i in range(n)]
    LADO = {"Der": ("derecho", "derecha", 1), "Izq": ("izquierdo", "izquierda", -1)}

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})

    def forma(clave, nombre, figuras, info, apoyos=(), **o):
        d.forma(clave, nombre, figuras, S, info, apoyos, **{**G, **o})

    def par(clave, nombre, dibujo, info, apoyos=(), **o):
        d.par(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})

    def varias(clave, nombre, dibujo, info, pos, apoyos=(), **o):
        d.varias(clave, nombre, dibujo, S, info, pos, apoyos, **{**G, **o})

    # ---------- Piso ----------
    S = "Piso"
    dentro = ["carroceria", "interior"]
    ini = 282 if C else 548                              # hasta donde llega el piso de la cabina
    fin_piso = d.fin - 24 if C else -516                 # el motor trasero queda fuera del piso
    pasos = [sec[0] - 6 - i * paso / 3 for i in range(int((sec[0] - 6 - fin_piso) / (paso / 3)) + 1)]
    varias("travesano", "Travesaño del piso", "bbTravesano", ("Viga de acero con forma de U.", "Sostiene el piso y reparte el peso sobre el bastidor.", "Va de lado a lado, encima de los largueros."), [(x, 99.4, 0) for x in pasos], ["bastidor"], args=[236], sujeta="sujetadores y soldadura")
    xc = [x0 + 22, x0 + 52, x0 + 82]
    varias("travesanoCabina", "Travesaño de la cabina", "bbTravesano", ("Viga corta de acero.", "Sostiene el piso del conductor, junto a las gradas.", "Va del lado izquierdo, adelante."), [(x, 99.4, -72.5 if C else -42) for x in xc], ["bastidor"], args=[88 if C else 152], sujeta="soldadura")
    grupo = 2
    hasta = n if C else n - grupo
    planchas = [(sec[i], sec[i + grupo]) for i in range(0, hasta, grupo)] + [(sec[hasta], fin_piso)]
    varias("plancha", "Lámina del piso", "bbPlancha", ("Lámina de acero galvanizado con pliegues.", "Forma el piso y resiste la corrosión.", "Va soldada sobre los travesaños."), [((a + z) / 2, PISO - 0.2, 0) for a, z in planchas[:-1]], [f"travesano{i}" for i in range(1, len(pasos) + 1)], args=[grupo * paso], grupos=dentro)
    a, z = planchas[-1]
    pieza("planchaTras", "Lámina trasera del piso", "bbPlancha", ("Lámina de acero galvanizado con pliegues.", "Cierra el piso hasta la parte trasera.", "Va al final del bus."), [f"travesano{len(pasos)}"], args=[a - z], pos=((a + z) / 2, PISO - 0.2, 0), grupos=dentro)
    zc = (-119, -30) if C else (-119, 34)
    forma("planchaCabina", "Lámina del piso del conductor", [["caja", "galvanizado", [ini - x0, 0.4, zc[1] - zc[0]], [0, 0, 0], 0], ["caja", "galvanizado", [ini - x0, 6, 0.4], [0, -3, (zc[1] - zc[0]) / 2], 0]], ("Lámina de acero galvanizado.", "Forma el piso del puesto del conductor.", "Va adelante, a la izquierda."), ["travesanoCabina1", "travesanoCabina3"], pos=((ini + x0) / 2, PISO - 0.2, sum(zc) / 2), grupos=dentro)
    for cual, x in (("Del", d.eje), ("Tras", -d.eje)):
        if C and cual == "Del":
            continue
        par(f"casaRueda{cual}", f"Casa de la rueda {'delantera' if cual == 'Del' else 'trasera'}, lado", "bbCasaRueda", ("Arco de acero.", "Encierra las ruedas y evita que el agua suba al piso.", "Va encima de las ruedas."), ["bastidor"], args=[x])

    # ---------- Estructura ----------
    S = "Estructura"
    varias("arco", "Arco de la estructura", "bbArco", ("Perfil de acero de una sola pieza, de piso a piso.", "Forma la jaula que protege a los pasajeros en una volcadura.", "Rodea el bus en cada división de ventanas."), [(x, 0, 0) for x in sec], ["planchaTras", *[f"plancha{i}" for i in range(1, len(planchas))]], args=[b], sujeta="soldadura y pernos al piso", grupos=dentro, mira=(0.8, 0.4, 0.8))
    for cl, nom, y, h, g, uso in (("largueroBajo", "Larguero bajo del costado", 112, 7, 3, "Une los arcos cerca del piso y resiste los golpes de lado."), ("largueroMedio", "Larguero medio del costado", 146, 5, 2.4, "Une los arcos a la altura de los asientos."), ("largueroVentana", "Larguero bajo las ventanas", 171, 6, 3, "Une los arcos y sostiene las ventanas."), ("largueroTecho", "Larguero del alero", 244, 5, 2.4, "Une los arcos arriba de las ventanas.")):
        par(cl, nom, "bbLarguero", ("Perfil largo de acero.", uso, "Recorre todo el costado."), [f"arco{i}" for i in range(1, n + 2)], args=(b, y, h, g), sujeta="soldadura en cada arco")

    # ---------- Costados ----------
    S = "Costados"
    ciega = (n - 1,) if C else ()                        # ultima seccion, con ventana ciega
    lateral = 10                                         # seccion de la puerta de emergencia del All American
    # La tapa de las baterias queda en el costado izquierdo, en la primera o tercera seccion.
    for suf, (o, a_, s) in LADO.items():
        for i in range(n):
            k = i + 1
            if not C and i == lateral and s > 0:
                pieza("marcoEmergencia", "Marco de la puerta de emergencia lateral", "bbMarcoEmergencia", ("Lámina de acero con un hueco grande.", "Rodea la puerta de emergencia.", "Va en el costado derecho, casi al final."), ["largueroTechoDer", "largueroBajoDer"], args=[1], sujeta="remaches")
            else:
                pieza(f"panelAlto{suf}{k}", f"Lámina {k} del costado {o}", "bbPanelAlto", ("Lámina de acero pintada.", "Forma el costado, debajo de las ventanas.", f"Va remachada a los arcos, en el lado {o}."), [f"largueroBajo{suf}", f"largueroVentana{suf}"], args=[b, i, s], tipo=f"panelAlto{suf}{i}", sujeta="remaches")
                pieza(f"marcoLateral{suf}{k}", f"Marco de ventana {k}, lado {o}", "bbMarcoLateral", ("Lámina de acero con el hueco de la ventana." if i not in ciega else "Lámina de acero sin hueco.", "Forma los postes entre las ventanas.", f"Va entre dos arcos, en el lado {o}."), [f"largueroVentana{suf}", f"largueroTecho{suf}"], args=[b, i in ciega, s], pos=(medios[i], 0, 0), tipo=f"marcoLateral{suf}", cantidad=n, sujeta="remaches")
            pieza(f"panelBajo{suf}{k}", f"Falda {k} del costado {o}", "bbPanelBajo", ("Lámina de acero con el borde doblado.", "Cubre el chasis por el costado.", f"Va debajo del piso, en el lado {o}."), [f"largueroBajo{suf}"], args=[b, i, s], tipo=f"panelBajo{suf}{i}", sujeta="remaches")
        # Rieles de roce
        f = d.fin
        largo = x0 - 1
        frente_ = {1: pa - 1, -1: 288 if C else 540}[s]
        corte = [[f, -470], [-395, largo]] if (not C and s > 0) else [[f, largo]]
        rieles = [("rielVentana", "Riel bajo las ventanas", 174, 5, corte, "Protege el costado de los roces."), ("rielAsiento", "Riel a la altura de los asientos", 146, 7, corte if s > 0 else [[f, frente_]], "Protege a los pasajeros sentados en un golpe de lado."),
                  ("rielPiso", "Riel a la altura del piso", 118, 9, corte if s > 0 else [[f, frente_]], "Es el más resistente: marca la altura del piso."),
                  ("rielFalda", "Riel de la falda", d.falda + 10, 6, [[f, -d.eje - 67], [-d.eje + 67, largo]] if C else [[-d.eje + 67, d.eje - 67]], "Protege la parte baja del costado.")]
        for cl, nom, y, h, tramos, uso in rieles:
            pieza(f"{cl}{suf}", f"{nom}, lado {o}", "bbRielRoce", ("Barra de acero acanalada, pintada de negro.", uso, f"Recorre el costado {o}."), [f"panel{'Bajo' if y < 118 else 'Alto'}{suf}{i + 1}" for i in range(n) if not (not C and s > 0 and i == lateral and y >= 118)], args=[b, y, h, tramos, s], sujeta="remaches")
        arcos = [("Tras", -d.eje)] + ([] if C else [("Del", d.eje)])
        for cual, x in arcos:
            i = int((x0 - x) // paso) + 1
            pieza(f"arcoRueda{cual}{suf}", f"Moldura del arco de la rueda {'trasera' if cual == 'Tras' else 'delantera'} {a_}", "bbArcoRueda", ("Moldura negra curva.", "Cubre el borde de la lámina junto a la rueda.", f"Va en el costado {o}."), [f"panelBajo{suf}{i}"], args=[x, s], sujeta="tornillos")
        pieza(f"goteron{suf}", f"Canal de lluvia {'derecho' if s > 0 else 'izquierdo'}", "bbGoteron", ("Canal de lámina.", "Evita que el agua del techo caiga sobre las ventanas y la puerta.", f"Va en el borde del techo, lado {o}."), [f"marcoLateral{suf}{i + 1}" for i in range(n) if not (not C and s > 0 and i == lateral)], args=[b, s], sujeta="remaches")
    xm = (107.5 if C else 204.5)
    forma("puertaBaterias", "Puerta del compartimiento de baterías", [["perfil", "pintura", [[-34, -17], [34, -17], [34, 17], [-34, 17]], 0, 1, 1.6], ["caja", "negroMate", [8, 4, 1.2], [0, 13, 1.2], 0.5], ["x", "acero", 1, 60, [0, -17, 0.8], 1, 12]], ("Tapa de lámina con cerradura.", "Da acceso a las baterías sin entrar al bus.", "Va en la falda del costado izquierdo."), ["rielFaldaIzq", *[f"panelBajoIzq{i}" for i in (1, 2, 3, 4)]], pos=(xm, 88, -W - 0.5), giro=(0, 180, 0), sujeta="1 bisagra larga", mira=(0.3, 0.2, -1))
    forma("tapaDiesel", "Tapa de llenado de combustible", [["perfil", "pintura", [[-11, -10], [11, -10], [11, 10], [-11, 10]], 0, 1, 2], ["caja", "negroMate", [4, 3, 1.2], [7, 0, 1.2], 0.4]], ("Tapa de lámina con bisagra.", "Cubre la boca del tanque.", "Va en la falda del costado derecho."), [f"panelBajoDer{i}" for i in (1, 2, 3, 4)], pos=((110 if C else 180), 92, W + 0.5), mira=(0.3, 0.2, 1))

    # ---------- Ventanas ----------
    S = "Ventanas"
    INF = {0: ("Marco de la ventana", ("Marco de aluminio.", "Sostiene los dos vidrios.", "Va en el hueco del costado.")), 1: ("Vidrio fijo de la ventana", ("Vidrio templado polarizado.", "Deja entrar la luz y protege del viento.", "Va en la mitad de abajo.")),
           2: ("Vidrio corredizo de la ventana", ("Vidrio templado con marco.", "Baja para ventilar el bus.", "Va en la mitad de arriba.")), 3: ("Seguros de la ventana", ("Dos seguros de resorte.", "Traban el vidrio a la altura elegida.", "Van en las esquinas del vidrio corredizo."))}
    CL = ("marcoVentana", "vidrioFijo", "vidrioCorredizo", "segurosVentana")
    for suf, (o, a_, s) in LADO.items():
        utiles = [i for i in range(n) if i not in ciega and not (not C and i == lateral and s > 0)]
        for i in utiles:
            for q in range(4):
                nom, inf = INF[q]
                pieza(f"{CL[q]}{suf}{i + 1}", f"{nom} {i + 1}, lado {o}", "bbVentana", inf, [f"marcoLateral{suf}{i + 1}"] if q == 0 else [f"{CL[q - 1]}{suf}{i + 1}"], args=[b, q, False, s], pos=(medios[i], 0, 0), tipo=f"{CL[q]}{suf}", cantidad=len(utiles), sujeta="8 tornillos" if q == 0 else None)
            if C:
                pieza(f"visera{suf}{i + 1}", f"Visera de la ventana {i + 1}, lado {o}", "bbVisera", ("Lámina cromada curva.", "Da sombra y permite abrir la ventana cuando llueve.", "Va sobre la ventana, por fuera."), [f"marcoVentana{suf}{i + 1}"], args=[b, s], pos=(medios[i], 0, 0), tipo=f"visera{suf}", cantidad=len(utiles), sujeta="remaches")
        for i in ciega:
            pieza(f"vidrioCiego{suf}", f"Panel negro trasero, lado {o}", "bbVidrioCiego", ("Vidrio negro sin abertura.", "Cierra el costado junto a la última fila.", f"Va al final del costado {o}."), [f"marcoLateral{suf}{i + 1}"], args=[b, s], pos=(medios[i], 0, 0))

    # ---------- Techo ----------
    S = "Techo"
    from_ = 240 if C else 500
    tramos = [(sec[i], sec[min(i + 2, n)]) for i in range(0, n, 2)]
    tramos = [(from_, x0)] + tramos
    fin_t = -704 if C else -600
    tramos.append((d.fin, fin_t))
    nt = len(tramos)
    aleros = [f"goteron{s}" for s in ("Der", "Izq")]
    for i, (x1, x2) in enumerate(tramos, 1):
        if x1 - x2 < 4:
            nt -= 1
            continue
        pieza(f"forroTecho{i}", f"Forro interior del techo {i}", "bbTecho", ("Lámina clara de acero, con perforaciones que apagan el ruido.", "Es el techo que ven los pasajeros.", "Va por dentro de los arcos."), ["arco1", f"arco{n + 1}"], args=[b, x2, x1, 2], grupos=dentro, sujeta="tornillos", mira=(0.4, 0.2, 1))
        pieza(f"aislanteTecho{i}", f"Aislante del techo {i}", "bbTecho", ("Manta de fibra de vidrio.", "Protege del calor, del frío y del ruido.", "Va entre las dos láminas del techo."), [f"forroTecho{i}"], args=[b, x2, x1, 1])
        pieza(f"techo{i}", f"Lámina del techo {i}", "bbTecho", ("Lámina de acero curva.", "Cubre el bus y protege de la lluvia.", "Va sobre los arcos."), [f"aislanteTecho{i}", *aleros], args=[b, x2, x1, 0], tapa=[f"aislanteTecho{i}", f"forroTecho{i}"], sujeta="remaches y sellador")
    if C:
        par("franjaTecho", "Franja negra del techo", "bbFranjaTecho", ("Franja decorativa que se adelgaza hacia el frente.", "Adorna el borde del techo.", "Va arriba de las ventanas."), [f"techo{i}" for i in range(2, nt + 1)], args=[b], genero="a")
    par("ave", "Emblema del ave", "bbAve", ("Calcomanía de un ave.", "Es el símbolo de Blue Bird.", "Va en el costado del techo, adelante."), ["techo1"], args=[b])
    xe = (-60, -460) if C else (180, -300)
    for q, (cl, nom, inf) in enumerate((("marcoEscotilla", "Marco de la escotilla", ("Marco de aluminio.", "Refuerza el hueco del techo.", "Va en el techo.")), ("tapaEscotilla", "Tapa de la escotilla", ("Tapa blanca de plástico resistente.", "Sirve para ventilar y como salida de emergencia.", "Va en el marco, sobre el techo.")), ("manijaEscotilla", "Manija de la escotilla", ("Manija roja con sello.", "Abre la escotilla desde adentro.", "Va debajo de la tapa.")))):
        orden = {0: [f"techo{i}" for i in range(1, nt + 1)], 1: ["manijaEscotilla*"], 2: ["marcoEscotilla*"]}[q]
        for k, x in enumerate(xe, 1):
            pieza(f"{cl}{k}", f"{nom} {k}", "bbEscotilla", inf, [a.replace("*", str(k)) for a in orden], args=[q], pos=(x, d.alto - 1.6, 0), tipo=cl, cantidad=2, mira=(0.2, 1, 0.5))
    for cual, nom in ((b + "F", "delantera"), (b + "T", "trasera")):
        cl = "capa" + cual[1]
        pieza(cl, f"Capa {nom} del techo", "bbCapa", ("Pieza curva de " + ("acero" if C else "fibra de vidrio, con esquinas negras") + ".", f"Cierra el techo en la parte {nom} y sostiene las luces.", f"Va en la punta {nom} del techo."), ["techo1", "marcoParabrisas" if C else "dintelR"] if cual[1] == "F" else [f"techo{nt}", "traseraDer", "traseraIzq"] if C else [f"techo{nt}", "traseraR"], args=[cual], sujeta="remaches y sellador", mira=(1, 0.5, 0.5) if cual[1] == "F" else (-1, 0.5, 0.5))
        pieza("forroCapa" + cual[1], f"Forro interior de la capa {nom}", "bbForroCapa", ("Lámina clara.", "Cubre por dentro la punta del techo.", f"Va debajo de la capa {nom}."), [f"forroTecho{1 if cual[1] == 'F' else nt}"], args=[cual], grupos=dentro, sujeta="tornillos", mira=(0.4, 0.2, 1))
        if not (C and cual == "CF"):
            pieza("letrero" + cual[1], f"Letrero escolar {'delantero' if cual[1] == 'F' else 'trasero'}", "bbLetrero", ("Letras negras SCHOOL BUS, «bus escolar» en inglés.", "Avisa a los demás conductores que lleva estudiantes.", f"Va en la capa {nom} del techo."), [cl], args=[cual], mira=(1, 0.5, 0.3) if cual[1] == "F" else (-1, 0.5, 0.3))
    if C:
        pieza("ventanaCapa", "Ventanilla de la capa delantera", "bbVentanaCapa", ("Vidrio polarizado con marco negro.", "Deja entrar luz arriba del conductor.", "Va en la capa delantera, donde otros buses llevan el letrero."), ["capaF"], mira=(1, 0.4, 0.3))
        pieza("viseraCapa", "Visera de la capa delantera", "bbViseraCapa", ("Lámina curva.", "Da sombra a la ventanilla y a las luces.", "Va arriba de la ventanilla."), ["ventanaCapa"], sujeta="tornillos", mira=(1, 0.4, 0.3))
    varias("antena", "Antena", [["torno", "negro", [[3, 0], [2.4, 1.6], [0.8, 3], [0, 3]], [0, 0, 0], "y"], ["y", "negroMate", 0.35, 62, [0, 34, 0], 0.18]], ("Varilla flexible.", "Recibe la señal del radio.", "Va en el techo, adelante."), [(from_ - 14, d.alto - 1.4, -34), (from_ - 14, d.alto - 1.4, 34)], ["techo1"], grupos=["carroceria", "electrico"])

    # ---------- Puerta de pasajeros ----------
    S = "Puerta de pasajeros"
    pieza("marcoPuerta", "Marco de la puerta", "bbMarcoPuerta", ("Marco de acero.", "Sostiene las dos hojas.", "Va adelante, a la derecha."), ["arco1", "escalon1"], args=[b, 1], sujeta="soldadura")
    for i in range(3):
        cual = ("Primera", "Segunda", "Tercera")[i]
        pieza(f"escalon{i + 1}", f"{cual} grada", "bbEscalon", ("Caja de lámina galvanizada.", "Permite subir al bus.", "Va dentro de la puerta."), ["planchaCabina"] if i == 2 else [f"escalon{i + 2}"], args=[b, i, False, 1], sujeta="soldadura", grupos=dentro)
        pieza(f"huella{i + 1}", f"Hule de la {cual.lower()} grada", "bbEscalon", ("Tapete de hule con borde blanco.", "Evita resbalones.", "Va sobre la grada."), [f"escalon{i + 1}"], args=[b, i, True, 1], sujeta="pegamento", grupos=dentro)
    for cual, (cl, nom) in enumerate((("Del", "delantera"), ("Tras", "trasera"))):
        P = {"puerta": f"hoja{cl}"}
        pieza(f"hoja{cl}", f"Hoja {nom} de la puerta", "bbHoja", ("Marco de aluminio pintado.", "Abre hacia afuera junto con la otra hoja.", f"Es la mitad {nom} de la puerta."), ["marcoPuerta"], args=[b, cual, 0, 1], sujeta="2 bisagras", **P)
        for q, (c2, n2, inf) in enumerate((("vidrioPuertaBajo", "Vidrio bajo", ("Vidrio de seguridad.", "Permite ver la acera y a los niños que esperan.", "Va en la mitad de abajo de la hoja.")), ("vidrioPuertaAlto", "Vidrio alto", ("Vidrio de seguridad.", "Da visión hacia la derecha.", "Va en la mitad de arriba de la hoja.")), ("selloPuerta", "Sello de hule", ("Tira de hule suave.", "Cierra el paso del agua y protege los dedos.", "Va en el borde de la hoja."))), 1):
            pieza(f"{c2}{cl}", f"{n2} de la hoja {nom}", "bbHoja", inf, [f"hoja{cl}"], args=[b, cual, q, 1], **P)
    pieza("brazoPuerta", "Mecanismo de la puerta", "bbBrazoPuerta", ("Cilindro de aire con dos brazos.", "Abre y cierra las dos hojas cuando el conductor mueve la palanca.", "Va arriba de la puerta, por dentro."), ["marcoPuerta"], args=[b, 1], sujeta="4 pernos", grupos=dentro)
    forma("agarradera", "Agarradera de la entrada", [["tubo", "cromo", [[0, 0, 0], [0, 4, -5], [0, 40, -5], [0, 44, 0]], 1.3]], ("Barra cromada.", "Ayuda a subir.", "Va en el marco de la puerta, por dentro."), ["marcoPuerta"], pos=(pa + 4, 110, W - 5), sujeta="4 tornillos", grupos=dentro)

    # ---------- Ventana del conductor ----------
    S = "Puesto del conductor, por fuera"
    for q, (cl, nom, inf) in enumerate((("panelChofer", "Costado del conductor", ("Lámina de acero con hueco de ventana.", "Cierra el lado izquierdo de la cabina.", "Va frente a la puerta de pasajeros.")), ("marcoChofer", "Marco de la ventana del conductor", ("Marco negro con dos rieles.", "Guía los vidrios.", "Va en el costado del conductor.")), ("vidrioChoferTras", "Vidrio trasero del conductor", ("Vidrio corredizo.", "Se abre para ventilar.", "Va en el riel de afuera.")), ("vidrioChoferDel", "Vidrio delantero del conductor", ("Vidrio de seguridad.", "Permite ver el espejo izquierdo.", "Va en el riel de adentro.")))):
        pieza(cl, nom, "bbVentanaChofer", inf, ["arco1", "planchaCabina"] if q == 0 else ["panelChofer"] if q == 1 else ["marcoChofer"], args=[b, q, -1], mira=(0.35, 0.3, -1), sujeta="remaches" if q == 0 else None)
    pieza("goteronChofer", "Visera de la ventana del conductor", "bbForma", ("Lámina curva cromada." if C else "Lámina curva.", "Desvía la lluvia.", "Va sobre la ventana del conductor."), ["marcoChofer"], args=[[["perfil", "cromoDoble" if C else "negroMate", [[-37, 0], [37, 0], [37, 3], [-37, 3]], 0, 4, 1]], {}, 1], pos=((pa + pb) / 2, 240, -W - 1.6), sujeta="4 tornillos", mira=(0.35, 0.3, -1))

    if C:
        _frente_c(d)
        _trasera_c(d)
    else:
        _frente_r(d)
        _trasera_r(d)

    # ---------- Espejos y defensas ----------
    S = "Espejos"
    ap = ["posteC*"] if C else ["posteR*"]
    frente = ["cofre"] if C else ["mascaraR"]
    pu = {"puerta": "cofre"} if C else {}
    for q, (cl, nom, inf) in enumerate((("brazoEspejo", "Brazo del espejo", ("Tubo doblado.", "Sostiene el espejo lejos del costado.", "Va en la esquina delantera.")), ("espejo", "Carcasa del espejo", ("Dos carcasas" + (" cromadas, con luces ámbar." if C else " negras."), "Protegen los espejos plano y curvo.", "Va en el brazo.")), ("lunaEspejo", "Vidrios del espejo", ("Un espejo plano y uno curvo.", "Muestran los costados y las ruedas traseras.", "Van dentro de la carcasa.")))):
        par(cl, f"{nom}, lado", "bbEspejoPlano", inf, ap if q == 0 else [("brazoEspejo*", "espejo*")[q - 1]], args=[b, q], sujeta="4 pernos" if q == 0 else None)
    for q, (cl, nom, inf) in enumerate((("brazoCruce", "Brazo del espejo de cruce", ("Tubo delgado.", "Sostiene el espejo redondo.", "Va en la esquina del frente.")), ("espejoCruce", "Espejo de cruce", ("Carcasa redonda.", "Protege el espejo curvo.", "Va en su brazo.")), ("lunaCruce", "Vidrio del espejo de cruce", ("Espejo muy curvo.", "Muestra a los niños que cruzan justo delante del bus.", "Va en la carcasa.")))):
        par(cl, f"{nom}, lado", "bbEspejoCruce", inf, frente if q == 0 else [("brazoCruce*", "espejoCruce*")[q - 1]], args=[b, q], sujeta="2 pernos" if q == 0 else None, mira=(1, 0.4, 0.6), **pu)

    S = "Defensas"
    x_t = d.atras
    pieza("defensaT", "Defensa trasera", "bbDefensaT", ("Viga de acero negra que rodea las esquinas.", "Absorbe golpes por detrás.", "Va al final del bastidor."), ["bastidor"], args=[b], sujeta="8 pernos", mira=(-1, 0.4, 0.5), grupos=["carroceria", "chasis"])
    par("lodera", "Lodera", "bbLodera", ("Hoja de hule con el nombre Blue Bird.", "Evita que las ruedas lancen piedras y lodo.", "Va detrás de las ruedas traseras."), ["bastidor"], genero="a", args=[-d.eje - 66, 40], sujeta="3 tornillos")
    par("loderaDel", "Lodera delantera", [["caja", "hule", [0.9, 34, 34], [0, 0, 0], 0.2], ["caja", "acero", [1.6, 2, 34], [0, 17, 0], 0.2]], ("Hoja de hule.", "Protege el costado del lodo de las ruedas delanteras.", "Va detrás de las ruedas delanteras."), ["bastidor"], genero="a", pos=(d.eje - 64, 54, 98), sujeta="3 tornillos")
    placa = (x_t - (4 if C else 1), 130, 72) if C else (-661, 96, 0)
    pieza("placa", "Placa", "bbPlaca", ("Lámina con número.", "Identifica el bus. El texto es inventado.", "Va atrás."), ["traseraDer"] if C else ["portonMotor"], pos=placa, mira=(-1, 0.3, 0.3), sujeta="2 tornillos", puerta=None if C else "porton")


def _frente_c(d):
    S = "Frente y cofre"
    G = {"grupos": "carroceria", "mira": (1, 0.45, 0.5)}

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})
    pieza("cortafuego", "Pared cortafuegos", "bbCortafuego", ("Pared de acero con refuerzos.", "Separa el motor de la cabina.", "Va detrás del motor."), ["bastidor", "planchaCabina"], grupos=["carroceria", "interior"], sujeta="soldadura")
    d.par("posteC", "Poste delantero", "bbPosteC", S, ("Lámina con ventanilla.", "Une la puerta con el parabrisas.", "Va en la esquina de la cabina."), ["cortafuego"], "carroceria", args=[])
    d.par("vidrioPosteC", "Vidrio del poste", "bbVidrioPosteC", S, ("Vidrio pequeño con empaque.", "Reduce el punto ciego del conductor.", "Va en el poste delantero."), ["posteC*"], "carroceria", args=[])
    pieza("marcoParabrisas", "Marco del parabrisas", "bbMarcoParabrisasC", ("Marco de acero con poste al centro.", "Sostiene los dos vidrios.", "Va al frente de la cabina."), ["posteCDer", "posteCIzq", "cortafuego"], sujeta="soldadura")
    d.par("parabrisas", "Parabrisas", "bbParabrisasC", S, ("Vidrio laminado plano.", "Protege del viento y no se rompe en pedazos.", "Va en el marco."), ["marcoParabrisas"], "carroceria", args=[0], mira=(1, 0.45, 0.3))
    d.par("empaqueParabrisas", "Empaque del parabrisas", "bbParabrisasC", S, ("Tira de hule.", "Sella y sujeta el vidrio.", "Rodea el vidrio."), ["parabrisas*"], "carroceria", args=[1], mira=(1, 0.45, 0.3))
    P = {"puerta": "cofre"}
    pieza("cofre", "Cofre con guardafangos", "bbCofre", ("Una sola pieza de fibra de vidrio.", "Cubre el motor. Se inclina hacia adelante para el servicio.", "Va al frente, con bisagras en la parte baja."), ["bisagraCofre", "bastidor"], sujeta="2 bisagras y 2 seguros de hule", **P)
    d.forma("bisagraCofre", "Bisagra del cofre", [["z", "acero", 2, 96], ["caja", "chasis", [7, 9, 4], [-1, -4, -43], 0.6], ["caja", "chasis", [7, 9, 4], [-1, -4, 43], 0.6]], S, ("Eje de acero con dos soportes.", "Deja que el cofre se incline hacia adelante.", "Va en la punta del bastidor."), ["bastidor"], "carroceria", pos=(412, 80, 0), sujeta="4 pernos")
    pieza("forroCofre", "Aislante del cofre", "bbForroCofre", ("Manta gris.", "Reduce el ruido y el calor del motor.", "Va por dentro del cofre."), ["cofre"], sujeta="broches", **P)
    d.par("seguroCofre", "Seguro del cofre, lado", [["caja", "hule", [16, 3, 2], [0, 0, 0], 1], ["y", "cromo", 1.6, 5, [7, 0, 1]], ["y", "cromo", 1.6, 5, [-7, 0, 1]]], S, ("Tira de hule con gancho.", "Mantiene cerrado el cofre.", "Va atrás del cofre, a cada lado."), ["cofre", "cortafuego"], "carroceria", pos=(292, 156, 82), sujeta="2 tornillos", **P)
    pieza("parrilla", "Parrilla cromada", "bbParrilla", ("Marco cromado con barras horizontales.", "Deja pasar el aire al radiador.", "Va al frente del cofre."), ["cofre"], sujeta="8 tornillos", **P)
    pieza("emblemaInternational", "Emblema del chasis", "bbEmblema", ("Placa con el nombre International.", "Indica quién fabricó el chasis y el motor.", "Va arriba de la parrilla."), ["parrilla"], args=("INTERNATIONAL", 52, 6, "#e5e8ea"), pos=(416.4, 154.6, 0), giro=(0, 90, 0), **P)
    d.par("biselFaro", "Bisel del faro", "bbFaroC", S, ("Marco cromado.", "Adorna y sujeta el faro.", "Va al frente, a cada lado de la parrilla."), ["faro*"], "carroceria", args=[0], mira=(1, 0.4, 0.4), sujeta="4 tornillos", **P)
    pieza("defensaC", "Defensa delantera cromada", "bbDefensaC", ("Viga de acero cromada.", "Protege el frente en un golpe.", "Va en la punta del bastidor."), ["soporteDefensa"], args=[0], sujeta="8 pernos", grupos=["carroceria", "chasis"])
    pieza("soporteDefensa", "Soportes de la defensa", "bbDefensaC", ("Dos placas gruesas de acero.", "Unen la defensa con el bastidor.", "Van en la punta de los largueros."), ["bastidor"], args=[1], sujeta="8 pernos", grupos=["carroceria", "chasis"])
    d.varias("gancho", "Gancho de arrastre", "bbGancho", S, ("Gancho forjado.", "Permite remolcar el bus.", "Va al frente, junto a la defensa."), [(420, 50, 62), (420, 50, -62)], ["defensaC"], "carroceria", sujeta="2 pernos", mira=(1, 0.3, 0.5))


def _trasera_c(d):
    S = "Parte trasera"
    G = {"grupos": "carroceria", "mira": (-1, 0.45, 0.5)}

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})
    for q, (cl, nom, inf, ap) in enumerate((("trasera", "Lámina trasera, lado", ("Lámina de acero con hueco de ventana.", "Forma la esquina trasera.", "Va a un lado de la puerta de emergencia."), ["planchaTras", f"arco{d.n + 1}"]), ("vidrioTras", "Vidrio trasero", ("Vidrio templado.", "Deja ver hacia atrás.", "Va en la lámina trasera."), ["trasera*"]), ("empaqueTras", "Empaque del vidrio trasero", ("Tira de hule.", "Sella el vidrio.", "Rodea el vidrio."), ["vidrioTras*"]), ("placaPulida", "Placa pulida trasera, lado", ("Lámina de acero inoxidable.", "Protege y adorna la parte baja.", "Va debajo de la ventana trasera."), ["trasera*"]))):
        d.par(cl, nom, "bbTraseraC", S, inf, ap, "carroceria", args=[q], mira=(-1, 0.4, 0.5), genero="o")
    pieza("dintelTras", "Dintel trasero", "bbDinteltrasero", ("Lámina de acero.", "Cierra el espacio arriba de la puerta de emergencia.", "Va entre las dos láminas traseras."), ["traseraDer", "traseraIzq"], sujeta="remaches")
    P = {"puerta": "emergencia"}
    for q, (cl, nom, inf, ap) in enumerate((("puertaTras", "Puerta de emergencia trasera", ("Puerta de acero con dos ventanas.", "Es la salida de emergencia principal. Un zumbador suena si queda abierta.", "Va al centro de la parte trasera."), ["dintelTras", "selloEmergencia"]), ("vidrioEmergAlto", "Vidrio alto de la puerta de emergencia", ("Vidrio templado con empaque.", "Permite ver hacia atrás con el espejo interior.", "Va en la mitad de arriba."), ["puertaTras"]), ("vidrioEmergBajo", "Vidrio bajo de la puerta de emergencia", ("Vidrio templado con empaque.", "Muestra lo que hay justo detrás del bus.", "Va en la mitad de abajo."), ["puertaTras"]), ("selloEmergencia", "Sello de la puerta de emergencia", ("Tira de hule.", "Evita que entren agua y polvo.", "Va alrededor de la puerta."), ["dintelTras"]), ("manijaTras", "Manija de la puerta de emergencia", ("Manija por fuera y barra roja por dentro.", "Libera la puerta con un solo movimiento.", "Va en la puerta."), ["puertaTras"]))):
        pieza(cl, nom, "bbPuertaTrasera", inf, ap, args=[q], sujeta="3 bisagras" if q == 0 else None, **({} if q == 3 else P))
    d.varias("bisagraTras", "Bisagra de la puerta de emergencia", [["y", "acero", 1.5, 15], ["caja", "pintura", [1.2, 12, 9], [0.4, 0, -5], 0.3], ["caja", "pintura", [1.2, 12, 9], [0.4, 0, 5], 0.3]], S, ("Bisagra de acero.", "Permite abrir la puerta hacia afuera.", "Va en el lado derecho de la puerta."), [(-738.6, y, 47.6) for y in (100, 160, 222)], ["traseraDer"], "carroceria", mira=(-1, 0.3, 0.4), sujeta="6 pernos cada una")


def _frente_r(d):
    S = "Frente"
    G = {"grupos": "carroceria", "mira": (1, 0.45, 0.5)}

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})
    d.forma("estructuraFrente", "Estructura del frente", [["tubo", "imprimado", [[540, 98, -112], [562, 98, -70], [566, 98, 0], [562, 98, 70], [540, 98, 112]], 2.4], ["tubo", "imprimado", [[538, 141, -112], [560, 141, -70], [563, 141, 0], [560, 141, 70], [538, 141, 112]], 2.4], *[["tubo", "imprimado", [[x, 74, z], [x, 141, z]], 2.2] for x, z in ((560, -56), (560, 56), (542, -106), (542, 106))]], S, ("Armazón de tubos de acero.", "Protege al conductor y sostiene el frente.", "Va detrás de la lámina delantera."), ["bastidor", "planchaCabina"], ["carroceria", "interior"], sujeta="soldadura", mira=(1, 0.4, 0.5))
    pieza("mascaraR", "Lámina del frente", "bbMascaraR", ("Lámina curva de acero.", "Forma la cara plana del bus.", "Va debajo del parabrisas."), ["estructuraFrente"], sujeta="tornillos y remaches")
    pieza("tomaR", "Toma de aire del frente", "bbTomaR", ("Tapa con ranuras horizontales.", "Deja entrar aire a la calefacción y da acceso a las conexiones.", "Va al centro del frente. El radiador está atrás."), ["mascaraR"], sujeta="6 tornillos")
    d.par("posteR", "Poste delantero", "bbPosteR", S, ("Poste negro de acero.", "Sostiene el parabrisas y el techo.", "Va en la esquina delantera."), ["mascaraR"], "carroceria")
    pieza("dintelR", "Dintel del parabrisas", "bbDintelR", ("Lámina negra.", "Cierra el espacio entre el parabrisas y el techo.", "Va arriba del parabrisas."), ["posteRDer", "posteRIzq"], sujeta="remaches")
    d.par("parabrisas", "Parabrisas", "bbParabrisasR", S, ("Vidrio laminado curvo, más bajo al centro.", "Da mucha visión de la zona frente al bus.", "Va en la mitad del frente."), ["mascaraR", "dintelR"], "carroceria", args=[0], mira=(1, 0.45, 0.3))
    d.par("empaqueParabrisas", "Empaque del parabrisas", "bbParabrisasR", S, ("Tira de hule.", "Sella y sujeta el vidrio.", "Rodea el vidrio."), ["parabrisas*"], "carroceria", args=[1], mira=(1, 0.45, 0.3))
    pieza("emblemaBlueBird", "Emblema Blue Bird delantero", "bbEmblema", ("Placa con el nombre Blue Bird.", "Indica la marca.", "Va arriba de la toma de aire."), ["tomaR"], args=("BLUE BIRD", 40, 5, "#e5e8ea"), pos=(574, 140.6, 0), giro=(0, 90, 0))
    for k, cual in enumerate(("interior", "exterior")):
        d.par(f"biselFaro{k + 1}", f"Bisel del faro {cual}", "bbFaroR", S, ("Aro plateado.", "Adorna y sujeta el faro.", "Va al frente."), [f"faro{k + 1}*"], "carroceria", args=[k, 0], mira=(1, 0.4, 0.4), sujeta="3 tornillos")
    pieza("soporteDefensa", "Soportes de la defensa", "bbDefensaR", ("Dos placas gruesas de acero.", "Unen la defensa con el bastidor.", "Van en la punta de los largueros."), ["bastidor"], args=[1], sujeta="8 pernos", grupos=["carroceria", "chasis"])
    pieza("defensaR", "Defensa delantera", "bbDefensaR", ("Viga de acero negra con una franja amarilla.", "Protege el frente en un golpe.", "Va abajo, en todo el ancho."), ["soporteDefensa"], args=[0], sujeta="8 pernos", grupos=["carroceria", "chasis"])


def _trasera_r(d):
    S = "Parte trasera"
    G = {"grupos": "carroceria", "mira": (-1, 0.45, 0.5)}

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})
    ult = f"arco{d.n + 1}"
    for q, (cl, nom, inf, ap) in enumerate((("esquinaR", "Esquina trasera", ("Lámina curva de acero.", "Une el costado con la parte trasera.", "Va en la esquina, junto al motor."), [ult, "planchaTras"]), ("rejillaBaja", "Rejilla baja del costado, lado", ("Rejilla con láminas inclinadas.", "Deja circular el aire del motor.", "Va abajo en la esquina trasera."), ["esquinaR*"]), ("rejillaMedia", "Rejilla media del costado, lado", ("Rejilla grande con láminas inclinadas.", "Da aire al radiador del lado izquierdo y ventila el motor del derecho.", "Va en la esquina trasera."), ["esquinaR*"]), ("rejillaAlta", "Rejilla alta del costado, lado", ("Rejilla pequeña.", "Es la toma de aire limpio del motor.", "Va arriba en la esquina trasera."), ["esquinaR*"]))):
        d.par(cl, nom, "bbEsquinaR", S, inf, ap, "carroceria", args=[q], genero="a" if q == 0 else "o", mira=(-0.8, 0.35, 0.8))
    pieza("traseraR", "Lámina trasera", "bbTraseraR", ("Lámina de acero con dos huecos.", "Forma la parte trasera del bus.", "Va entre las dos esquinas."), ["esquinaRDer", "esquinaRIzq"], sujeta="remaches")
    P = {"puerta": "porton"}
    pieza("portonMotor", "Puerta del motor", "bbPortonMotor", ("Tapa grande de lámina.", "Da acceso al motor.", "Va abajo, en la parte trasera. Abre hacia arriba."), ["traseraR"], args=[0], sujeta="2 bisagras", **P)
    pieza("rejillasPorton", "Rejillas de la puerta del motor", "bbPortonMotor", ("Cuatro rejillas con láminas inclinadas.", "Dejan salir el aire caliente.", "Van en la puerta del motor."), ["portonMotor"], args=[1], sujeta="tornillos", **P)
    pieza("cerradurasPorton", "Bisagras y cerraduras de la puerta del motor", "bbPortonMotor", ("Dos bisagras y dos cerraduras.", "Sostienen y aseguran la puerta.", "Van arriba y abajo de la puerta."), ["portonMotor"], args=[2], **P)
    d.par("amortiguadorPorton", "Amortiguador de la puerta del motor, lado", [["tubo", "negroBrillante", [[-636, 168, 0], [-641, 140, 0]], 1.3], ["tubo", "cromo", [[-641, 140, 0], [-645, 116, 0]], 0.7]], S, ("Cilindro con gas.", "Sostiene la puerta abierta.", "Va por dentro de la puerta."), ["traseraR"], "carroceria", pos=(0, 0, 96), igual=False, mira=(-1, 0.4, 0.5))
    V = {"puerta": "ventana"}
    for q, (cl, nom, inf) in enumerate((("marcoVentanaEmerg", "Marco de la ventana de emergencia trasera", ("Marco de acero.", "Se abre hacia arriba para salir en una emergencia.", "Va arriba de la puerta del motor.")), ("vidrioVentanaEmerg", "Vidrio de la ventana de emergencia trasera", ("Vidrio templado.", "Deja ver hacia atrás.", "Va en el marco.")), ("selloVentanaEmerg", "Sello de la ventana de emergencia trasera", ("Tira de hule.", "Evita que entre agua.", "Rodea la ventana.")), ("manijaVentanaEmerg", "Manija de la ventana de emergencia trasera", ("Barra roja.", "Abre la ventana desde adentro.", "Va abajo del vidrio, por dentro.")))):
        pieza(cl, nom, "bbVentanaEmergencia", inf, ["traseraR"] if q == 0 else ["marcoVentanaEmerg"], args=[q], sujeta="2 bisagras" if q == 0 else None, **V)
    S2 = "Puerta de emergencia lateral"
    L = {"puerta": "lateral"}
    for q, (cl, nom, inf) in enumerate((("puertaLateral", "Puerta de emergencia lateral", ("Puerta de acero con ventana y rieles.", "Es otra salida de emergencia. Suena un zumbador si se abre.", "Va en el costado derecho, casi al final.")), ("vidrioLateral", "Vidrio de la puerta de emergencia lateral", ("Vidrio templado con empaque.", "Deja entrar la luz.", "Va en la puerta.")), ("selloLateral", "Sello de la puerta de emergencia lateral", ("Tira de hule.", "Evita que entren agua y polvo.", "Va alrededor de la puerta.")), ("manijaLateral", "Manija de la puerta de emergencia lateral", ("Manija negra y palanca roja.", "Abre la puerta desde afuera o desde adentro.", "Va en la puerta.")))):
        d.pieza(cl, nom, "bbPuertaLateral", S2, inf, {0: ["marcoEmergencia", "selloLateral"], 2: ["marcoEmergencia"]}.get(q, ["puertaLateral"]), "carroceria", args=[q, 1], sujeta="3 bisagras" if q == 0 else None, mira=(0.2, 0.3, 1), **({} if q == 2 else L))
