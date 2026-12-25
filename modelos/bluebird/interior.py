"""Interior: piso, forros, asientos, puesto del conductor y equipo de seguridad."""
from ._bus import PISO

SUELO = PISO + 2                                        # donde se apoyan los asientos


def agregar(d):
    b, C = d.b, d.con_cofre
    G = {"grupos": "interior"}
    x0, paso, n = d.x0, d.paso, d.n
    xc, zc = d.chofer
    medios = [x0 - (i + 0.5) * paso for i in range(n)]
    fin = d.fin - 24 if C else -516

    def pieza(clave, nombre, dibujo, info, apoyos=(), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, **{**G, **o})

    def forma(clave, nombre, figuras, info, apoyos=(), **o):
        d.forma(clave, nombre, figuras, S, info, apoyos, **{**G, **o})

    def varias(clave, nombre, dibujo, info, pos, apoyos=(), **o):
        d.varias(clave, nombre, dibujo, S, info, pos, apoyos, **{**G, **o})

    # ---------- Piso ----------
    S = "Piso interior"
    k = 5 if C else 6
    largo = (x0 - fin) / k
    centros = [x0 - (i + 0.5) * largo for i in range(k)]
    planchas = [f"plancha{i}" for i in range(1, 6)]
    varias("triplay", "Tablero del piso", "bbTriplay", ("Tablero de madera contrachapada.", "Aísla el piso de lámina del ruido y del calor.", "Va atornillado sobre la lámina."), [(x, PISO + 0.8, 0) for x in centros], [*planchas, "planchaTras"], args=[round(largo, 2)], sujeta="tornillos", mira=(0.3, 1, 0.5))
    tri = [f"triplay{i}" for i in range(1, k + 1)]
    varias("gomaPasillo", "Hule acanalado del pasillo", "bbGoma", ("Alfombra de hule con canales.", "Evita resbalones y deja escurrir el agua.", "Va al centro del piso."), [(x, PISO + 1.65, 0) for x in centros], tri, args=[round(largo, 2), 31, True], sujeta="pegamento", mira=(0.3, 1, 0.5))
    for suf, s, o in (("Der", 1, "derecha"), ("Izq", -1, "izquierda")):
        varias(f"gomaLado{suf}", f"Hule del piso, parte {o}", "bbGoma", ("Alfombra lisa de hule.", "Protege la madera y se limpia fácil.", "Va debajo de los asientos."), [(x, PISO + 1.65, s * 65) for x in centros], tri, args=[round(largo, 2), 98, False], sujeta="pegamento", mira=(0.3, 1, 0.5))
        pieza(f"moldura{suf}", f"Moldura del pasillo, lado {o[:-1]}o", "bbMoldura", ("Tira de aluminio.", "Cubre la unión de los hules.", "Va a la orilla del pasillo."), [f"gomaPasillo{i}" for i in range(1, k + 1)] + [f"gomaLado{suf}{i}" for i in range(1, k + 1)], args=[round(x0 - fin, 2)], pos=((x0 + fin) / 2, PISO + 2, s * 15.8), sujeta="tornillos")
    ini, zs = (281, (-117, -31)) if C else (548, (-117, 33))
    forma("pisoChofer", "Hule del puesto del conductor", [["caja", "triplay", [ini - x0 - 1, 1.2, zs[1] - zs[0]], [0, 0, 0], 0.1], ["caja", "piso", [ini - x0 - 1, 0.5, zs[1] - zs[0]], [0, 0.85, 0], 0.1]], ("Tablero con hule.", "Aísla el piso del conductor.", "Va debajo del asiento y los pedales."), ["planchaCabina"], pos=((ini + x0) / 2, PISO + 0.8, sum(zs) / 2), sujeta="tornillos")
    if C:
        forma("cubiertaMotor", "Cubierta interior del motor", [["perfil", "tablero", [[-32, 104], [32, 104], [29, 124], [-29, 124]], 0, 96, 4], ["caja", "acero", [1, 4, 2], [-31.6, 110, 90], 0.3], ["caja", "acero", [1, 4, 2], [31.6, 110, 90], 0.3]], ("Tapa con aislante.", "Cubre la parte trasera del motor y la caja, y da acceso desde la cabina.", "Va al centro, entre el conductor y la puerta."), ["pisoChofer", "cortafuego"], pos=(184, 0, 0), giro=(0, 90, 0), sujeta="4 broches")
    else:
        forma("cubiertaMotor", "Cubierta interior del motor", [["caja", "tablero", [2, 78, 224], [-517, 143, 0], 0.4], ["caja", "tablero", [118, 2, 224], [-576, 182, 0], 0.4], ["caja", "acero", [1, 4, 14], [-515.6, 176, -50], 0.3], ["caja", "acero", [1, 4, 14], [-515.6, 176, 50], 0.3]], ("Caja con aislante grueso.", "Separa el motor del salón y reduce el ruido y el calor.", "Va al fondo del bus, detrás de la última fila."), ["triplay6", "traseraR"], sujeta="tornillos")
        forma("cojinCubierta", "Tapizado de la cubierta del motor", [["caja", "viniloC", [4, 60, 216], [-513.6, 148, 0], 1.8]], ("Panel acolchado.", "Protege a los pasajeros de la última fila.", "Va al frente de la cubierta del motor."), ["cubiertaMotor"], sujeta="broches")

    # ---------- Costados ----------
    S = "Forros"
    for suf, s, o in (("Der", 1, "derecho"), ("Izq", -1, "izquierdo")):
        for i in range(n):
            if not C and s > 0 and i == 10:             # aqui va la puerta de emergencia lateral
                continue
            P = dict(args=[paso, s], pos=(medios[i], 0, 0), mira=(0.4, 0.4, -s))
            pieza(f"aislanteCosto{suf}{i + 1}", f"Aislante {i + 1} del costado {o}", "bbAislanteCosto", ("Manta de fibra de vidrio.", "Reduce el calor, el frío y el ruido.", "Va entre la lámina y el forro."), [f"panelAlto{suf}{i + 1}"], tipo=f"aislanteCosto{suf}", cantidad=n, **P)
            pieza(f"forroCosto{suf}{i + 1}", f"Forro {i + 1} del costado {o}", "bbForroCosto", ("Lámina clara de acero.", "Cubre la estructura por dentro.", "Va debajo de la ventana."), [f"aislanteCosto{suf}{i + 1}"], tipo=f"forroCosto{suf}", cantidad=n, tapa=[f"aislanteCosto{suf}{i + 1}"], sujeta="tornillos", **P)

    # ---------- Asientos ----------
    S = "Asientos"
    ancho = 99
    filas = [("Izq", -1, i) for i in range(d.filas)] + [("Der", 1, i) for i in range(d.filas)]
    if not C:                                            # libre la fila de la puerta de emergencia lateral
        filas = [f for f in filas if not (f[1] > 0 and f[2] == 12)]
    sitio = [(round(d.fila0 - i * d.paso_fila, 1), SUELO, s * 65.5) for _, s, i in filas]
    piso = [f"gomaLado{s}{i}" for s in ("Der", "Izq") for i in range(1, k + 1)]
    V = dict(mira=(0.5, 0.7, 0.6))
    varias("armazon", "Armazón del asiento", "bbArmazon", ("Tubos de acero soldados.", "Sostiene el cojín y el respaldo, y se dobla de forma controlada en un choque.", "Va atornillado al piso."), sitio, piso, args=[ancho], sujeta="4 pernos cada uno", **V)
    varias("cojin", "Cojín del asiento", "bbCojin", ("Espuma forrada de vinilo resistente al fuego.", "Es donde se sientan hasta tres niños pequeños o dos jóvenes.", "Va sobre el armazón."), sitio, lambda i: [f"armazon{i + 1}"], args=[ancho], sujeta="2 broches cada uno", **V)
    varias("respaldo", "Respaldo del asiento", "bbRespaldo", ("Respaldo alto y acolchado.", "Protege también a quien va sentado atrás.", "Cubre la parte alta del armazón."), sitio, lambda i: [f"armazon{i + 1}"], args=[ancho], **V)
    for suf, s, o in (("Der", 1, "derecha"), ("Izq", -1, "izquierda")):
        xb = d.fila0 + 32
        for q, (cl, nom, inf) in enumerate((("barrera", "Armazón de la barrera", ("Tubos de acero.", "Sostiene el panel acolchado.", "Va delante de la primera fila.")), ("panelBarrera", "Panel de la barrera", ("Panel acolchado.", "Protege a los pasajeros de la primera fila, que no tienen un respaldo adelante.", "Va en su armazón.")))):
            pieza(f"{cl}{suf}", f"{nom}, parte {o}", "bbBarrera", inf, ["triplay1"] if q == 0 else [f"barrera{suf}"], args=[q, 94], pos=(xb, SUELO, s * 67), sujeta="4 pernos" if q == 0 else None)

    # ---------- Conductor ----------
    S = "Puesto del conductor"
    y = PISO + 2
    for q, (cl, nom, inf) in enumerate((("baseAsiento", "Base neumática del asiento", ("Base con tijera y un fuelle de aire.", "Absorbe los golpes del camino.", "Va atornillada al piso.")), ("cojinChofer", "Cojín del asiento del conductor", ("Cojín de tela.", "Da comodidad en rutas largas.", "Va sobre la base.")), ("respaldoChofer", "Respaldo del asiento del conductor", ("Respaldo de tela.", "Apoya la espalda.", "Va unido al cojín.")), ("cabecera", "Cabecera", ("Cojín pequeño ajustable.", "Protege el cuello.", "Va arriba del respaldo.")), ("descansabrazos", "Descansabrazos", ("Dos apoyos plegables.", "Descansan los brazos.", "Van a los lados del respaldo.")))):
        pieza(cl, nom, "bbAsientoChofer", inf, [["pisoChofer"], ["baseAsiento"], ["cojinChofer"], ["respaldoChofer"], ["respaldoChofer"]][q], args=[q], pos=(xc, y, zc), sujeta="4 pernos" if q == 0 else None)
    pieza("cinturon", "Cinturón de seguridad del conductor", "bbCinturon", ("Cinta de tres puntos, de color visible.", "Sujeta al conductor.", "Va en la base del asiento."), ["cojinChofer", "respaldoChofer"], pos=(xc, y, zc), sujeta="3 pernos")
    xt = 262 if C else 546
    pieza("tablero", "Tablero", "bbTablero", ("Tablero de plástico y acero.", "Sostiene los instrumentos y las salidas de aire.", "Va frente al conductor."), ["pisoChofer", "cortafuego" if C else "estructuraFrente"], args=[b], sujeta="tornillos")
    pieza("instrumentos", "Grupo de instrumentos", "bbInstrumentos", ("Panel con velocímetro, tacómetro y medidores.", "Muestra velocidad, vueltas del motor, presión de aire, temperatura y diésel.", "Va detrás del volante."), ["tablero"], args=[b], sujeta="6 tornillos", grupos=["interior", "electrico"], mira=(-1, 0.5, 0.2))
    for q, (cl, nom, inf) in ((2, ("columna", "Columna de la dirección", ("Tubo con eje de acero.", "Une el volante con la flecha de la dirección.", "Va debajo del volante."))), (0, ("volante", "Volante", ("Aro de 45 centímetros.", "Dirige las ruedas delanteras.", "Va en la columna."))), (1, ("bocinaVolante", "Botón de la bocina", ("Tapa central.", "Suena la bocina al presionarla.", "Va al centro del volante."))), (3, ("palancas", "Palancas de la columna", ("Dos palancas.", "Manejan las direccionales y las luces altas.", "Van debajo del volante.")))):
        pieza(cl, nom, "bbVolante", inf, {2: ["pisoChofer", "flechaDireccion"], 0: ["columna"], 1: ["volante"], 3: ["columna"]}[q], args=[b, q], sujeta="1 tuerca" if q == 0 else None, mira=(-1, 0.6, 0.4))
    yp = PISO + 14
    pieza("pedalFreno", "Pedal del freno", "bbPedal", ("Pedal con hule.", "Acciona la válvula de aire de los frenos.", "Va en el piso, al centro."), ["pisoChofer"], args=[False], pos=(xt - (6 if C else 0), yp, zc + 6), sujeta="3 pernos", mira=(-1, 0.6, 0.4))
    pieza("pedalAcelerador", "Pedal del acelerador", "bbPedal", ("Pedal con sensor electrónico.", "Dice a la computadora cuánta fuerza se necesita.", "Va en el piso, a la derecha del freno."), ["pisoChofer"], args=[True], pos=(xt - (8 if C else 2), yp, zc + 22), sujeta="3 pernos", mira=(-1, 0.6, 0.4), grupos=["interior", "electrico"])
    pieza("consola", "Consola de interruptores", "bbConsolaInterruptores", ("Caja con veinte interruptores.", "Enciende luces, ventiladores y las luces de advertencia escolares.", "Va a la izquierda del conductor."), ["pisoChofer", "panelChofer"], pos=(xc + 30, 146, -106), sujeta="4 tornillos", grupos=["interior", "electrico"])
    pieza("selector", "Selector de la caja automática", "bbSelector", ("Panel con botones R, N y D.", "Elige la marcha de la caja Allison.", "Va a la derecha del volante."), ["tablero"], pos=(xt - 8, 160.6, -20), sujeta="4 tornillos", grupos=["interior", "electrico"], mira=(-1, 1, 0.4))
    pieza("perillaFreno", "Perilla del freno de estacionamiento", "bbPerilla", ("Perilla amarilla.", "Al jalarla suelta el aire y los resortes frenan el bus.", "Va en el tablero."), ["tablero"], args=["amarillo", True], pos=(xt - 14, 146, -20), mira=(-1, 0.6, 0.4))
    if not C:
        pieza("perillaAccesorio", "Perilla de aire auxiliar", "bbPerilla", ("Perilla roja.", "Corta el aire de los accesorios.", "Va en el tablero."), ["tablero"], args=["rojo", False], pos=(xt - 14, 146, -8), mira=(-1, 0.6, 0.4))
    pieza("palancaPuerta", "Control de la puerta", "bbPalancaPuerta", ("Palanca con válvula de aire.", "Abre y cierra la puerta de pasajeros.", "Va a la derecha del conductor."), ["tablero"], pos=(xt - 10, 162, 12), sujeta="2 tornillos", mira=(-1, 1, 0.4))
    pieza("radio", "Radio de dos vías", "bbRadio", ("Radio con micrófono.", "Comunica al conductor con la escuela.", "Va en el tablero."), ["tablero"], pos=(xt + 3, 164, 30), sujeta="1 soporte", grupos=["interior", "electrico"], mira=(-1, 1, 0.4))
    zv = (-96, 14)
    varias("ventiladorCabina", "Ventilador de la cabina", "bbVentiladorCabina", ("Ventilador pequeño con rejilla.", "Desempaña el parabrisas y refresca al conductor.", "Va arriba o sobre el tablero."), [(xt - 2, 180, z) for z in zv], ["tablero"], giros=[(0, -90, 0)] * 2, sujeta="2 tornillos", grupos=["interior", "electrico"], mira=(-1, 0.6, 0.4))
    xe = (268, 236) if C else (538, 238)
    pieza("espejoInterior", "Espejo interior", "bbEspejoInterior", ("Espejo de 76 centímetros de ancho.", "Permite vigilar a los pasajeros.", "Va arriba del parabrisas."), ["marcoParabrisas" if C else "dintelR"], pos=(xe[0] - 4, xe[1], -20), sujeta="2 soportes", mira=(-1, 0.3, 0.4))
    pieza("parasol", "Parasol", "bbParasol", ("Placa polarizada.", "Protege los ojos del sol.", "Va arriba del parabrisas, a la izquierda."), ["marcoParabrisas" if C else "dintelR"], pos=(xe[0] + (4 if C else 5), xe[1] - 4, -72 if C else -66), sujeta="2 soportes", mira=(-1, 0.3, 0.4))
    zb = 34
    pa, pb = d.puerta
    pieza("pasamanos", "Pasamanos de la entrada", "bbPasamanos", ("Tubo cromado.", "Ayuda a subir las gradas sin que se atoren mochilas o cordones.", "Va a la izquierda de las gradas."), ["pisoChofer", "triplay1"], args=[[[pa + 2, PISO + 2, zb], [pa + 2, 184, zb], [pa + 1, 190, zb + 6], [pa + 1, 190, 108]]], sujeta="2 bases")
    S = "Calefacción"
    pieza("calefactorDel", "Calefactor delantero", "bbCalefactor", ("Caja con radiador pequeño y ventiladores.", "Calienta la cabina y desempaña el parabrisas con agua caliente del motor.", "Va bajo el tablero."), ["pisoChofer"], args=[44], pos=(xt + 4 if C else xt - 2, PISO + 2, 12 if not C else -98), giro=(0, -90, 0), sujeta="4 tornillos", grupos=["interior", "electrico"], mira=(-1, 0.6, 0.4))
    xh = [d.fila0 - d.paso_fila * f + 10 for f in ((5, 10) if C else (6, 11))]
    varias("calefactor", "Calefactor del salón", "bbCalefactor", ("Caja con radiador pequeño y dos ventiladores.", "Calienta el salón con agua del motor.", "Va en el piso, debajo de un asiento."), [(x - 4, PISO + 2, 96) for x in xh], ["triplay1"], args=[34], giros=[(0, 180, 0)] * 2, sujeta="4 tornillos", grupos=["interior", "electrico"])
    ya = PISO + 12
    for cl, nom, dy, mt, uso in (("aguaIda", "Tubo de agua caliente", 0, "aireRojo", "Lleva el agua caliente a los calefactores."), ("aguaRetorno", "Tubo de retorno de agua", 5, "aireAzul", "Regresa el agua al motor.")):
        z_ = 112.6
        forma(cl, nom, [["tubo", mt, [[min(xh) + 13, ya + dy, 104], [min(xh) + 24, ya + dy, z_], [max(xh), ya + dy, z_], [x0 - 10, ya + dy, z_]], 1.3]], ("Manguera de silicona.", uso, "Va a lo largo del costado derecho."), ["calefactor1", "calefactor2"], sujeta="grapas")
    S = "Seguridad"
    pieza("extintor", "Extintor", "bbExtintor", ("Cilindro rojo con polvo químico.", "Apaga fuegos pequeños.", "Va cerca del conductor."), ["pisoChofer"], pos=(pa + 4, PISO + 3, 20 if not C else -108), sujeta="1 soporte")
    for i, (cl, nom, t, color, w, inf) in enumerate((("botiquin", "Botiquín de primeros auxilios", "PRIMEROS AUXILIOS", "blanco", 30, ("Caja con vendas y otros materiales.", "Sirve para atender heridas leves.")), ("kitFluidos", "Equipo para limpiar fluidos", "FLUIDOS", "blanco", 24, ("Caja con guantes y absorbente.", "Permite limpiar sin riesgo de contagio.")), ("triangulos", "Triángulos reflejantes", "TRIANGULOS", "rojo", 40, ("Caja con tres triángulos plegables.", "Avisan a otros conductores si el bus se detiene en el camino.")))):
        pieza(cl, nom, "bbBotiquin", (*inf, "Va arriba del parabrisas, por dentro." if i < 2 else "Va en el piso, detrás del conductor."), ["marcoParabrisas" if C else "dintelR"] if i < 2 else ["triplay1"], args=[t, color, w, 14], pos=(xe[0] + (2 if C else 0), xe[1] + 4, (36, 74)[i]) if i < 2 else (xc - 34, PISO + 9, -30 if C else -20), sujeta="2 tornillos", mira=(-1, 0.4, 0.3))
    pieza("cortadorCinturon", "Cortador de cinturones", "bbForma", ("Navaja protegida.", "Corta un cinturón trabado.", "Va al alcance del conductor."), ["panelChofer"], args=[[["caja", "naranja", [14, 4, 1.6], [0, 0, 0], 0.7], ["caja", "acero", [4, 0.6, 1.8], [-5, -1, 0], 0.1]], {}, 1], pos=(xc - 6, 158, -115), sujeta="1 soporte", mira=(0.3, 0.4, 1))
