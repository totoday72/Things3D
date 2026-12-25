"""Caja automatica Allison, cardan y eje trasero."""
from math import atan2, degrees


def agregar(d):
    c, m, b, C = d.caja, d.motor, d.b, d.con_cofre
    zc = -m.medio - 14                       # cara donde se atornilla la caja, en el marco del motor
    k = c.k
    G = {"grupos": "transmision", "marco": m.marco}
    MOTOR = ["carcasaVolante", "placaFlexible"]

    def pieza(clave, nombre, dibujo, info, apoyos=(), z=0, x=0, y=0, **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, pos=(x, y, round(zc + z, 2)), **{**G, **o})

    S = "Convertidor de par"
    for i, (cl, nom, inf, ap) in enumerate((
            ("convTapa", "Tapa del convertidor", ("Disco de acero estampado.", "Recibe el giro del motor y cierra el convertidor.", "Va unida a la placa flexible."), MOTOR),
            ("convTurbina", "Turbina del convertidor", ("Rueda con 31 álabes.", "Recibe el empuje del aceite y mueve la caja.", "Va dentro del convertidor."), ["convBloqueo"]),
            ("convEstator", "Estator del convertidor", ("Rueda pequeña con embrague de un sentido.", "Redirige el aceite y multiplica la fuerza al arrancar.", "Va entre la turbina y el impulsor."), ["convTurbina"]),
            ("convImpulsor", "Impulsor del convertidor", ("Mitad trasera del convertidor, con 35 álabes.", "Lanza el aceite contra la turbina.", "Va soldada a la tapa."), ["convEstator"]),
            ("convBloqueo", "Embrague de bloqueo", ("Pistón, disco y placa.", "Une el motor con la caja sin resbalar, para gastar menos diésel.", "Va dentro de la tapa del convertidor."), ["convTapa"]))):
        pieza(cl, nom, "bbConvertidor", inf, ap, args=[i], tapa={"convImpulsor": ["convTurbina", "convEstator", "convBloqueo"]}.get(cl, []), z=6, **({"sujeta": "6 pernos"} if i == 0 else {}))
    pieza("campanaCaja", "Carcasa del convertidor", "bbCampanaCaja", ("Campana de aluminio con nervios.", "Protege el convertidor y une la caja con el motor.", "Va atornillada a la carcasa del volante."), ["convImpulsor"], args=[k], sujeta="12 pernos", tapa=["convTapa", "convImpulsor"])

    S = "Bomba y entrada"
    pieza("bombaCuerpo", "Cuerpo de la bomba de aceite", "bbBombaCarga", ("Placa de aluminio con cavidad para engranes.", "Aloja la bomba que da presión a la caja.", "Va detrás del convertidor."), ["campanaCaja"], args=[0], z=-24, sujeta="12 pernos")
    pieza("bombaEngranes", "Engranes de la bomba", "bbBombaCarga", ("Dos engranes de acero, uno dentro del otro.", "Empujan el aceite a presión.", "Van dentro del cuerpo de la bomba."), ["bombaCuerpo"], args=[1], z=-27)
    pieza("bombaTapa", "Soporte del estator", "bbBombaCarga", ("Tapa con un tubo de acero estriado.", "Cierra la bomba y sostiene el estator.", "Va detrás de los engranes."), ["bombaEngranes"], args=[2], z=-30, sujeta="12 pernos", tapa=["bombaEngranes"])
    pieza("ejeTurbina", "Eje de la turbina", "bbEje", ("Eje de acero estriado.", "Lleva el giro de la turbina a los embragues.", "Va por el centro de la bomba."), ["bombaTapa"], args=(2.1, 2, -36, [[2, 5, 2.3], [-30, 5, 2.4]]))
    pieza("carcasaCaja", "Cuerpo de la caja", "bbCuerpoCaja", ("Carcasa de aluminio con nervios.", "Contiene los embragues y los engranes planetarios.", "Va detrás de la carcasa del convertidor."), ["campanaCaja", "bombaTapa"], args=(c.largo - 24, k), z=-24, sujeta="12 pernos", tapa=["bombaCuerpo", "bombaTapa"])

    S = "Embragues"
    L = c.largo - 24
    cs = [("1", "gira en primera a cuarta" if c.marchas == 6 else "gira en las marchas bajas", 11.6, 7.6, -35), ("2", "gira en las marchas altas", 11.6, 7.6, -41), ("3", "frena el primer planetario", 15.4, 11.8, -47), ("4", "frena el segundo planetario", 15.4, 11.8, -54), ("5", "frena el tercer planetario, en primera y reversa", 15.4, 11.8, -61)]
    pieza("tamborRotativo", "Tambor de los embragues giratorios", "bbTamborCaja", ("Tambor de acero con estrías.", "Aloja los embragues C1 y C2, que giran con el motor.", "Va en el eje de la turbina."), ["ejeTurbina", "carcasaCaja"], args=(12.6 * k, 13), z=-32)
    for n, que, re, ri, z in cs:
        re, ri = round(re * k, 2), round(ri * k, 2)
        ap = ["tamborRotativo"] if n in "12" else ["carcasaCaja"]
        pieza(f"pistonC{n}", f"Pistón del embrague C{n}", "bbPistonEmbrague", ("Anillo de aluminio con sellos de hule.", f"Aprieta los discos del embrague C{n} con la presión del aceite.", "Va detrás de los discos."), ap, args=(re, ri), z=z)
        pieza(f"resorteC{n}", f"Resortes de retorno C{n}", "bbResortes", ("Aro con resortes pequeños.", "Regresa el pistón cuando baja la presión.", "Va contra el pistón."), [f"pistonC{n}"], args=(round((re + ri) / 2, 2), 16), z=z - 0.2)
        pieza(f"discosC{n}", f"Discos del embrague C{n}", "bbDiscos", ("Discos de fricción y de acero, intercalados.", f"Este embrague {que}.", "Van dentro de la caja, en estrías."), [f"resorteC{n}"], args=(re, ri, 9 if n in "12" else 8, 0.36), z=z - 1.4)
    S = "Engranes planetarios"
    for i, (rs, rp, z) in enumerate(((4.2, 2.4, -47), (3.8, 2.6, -54), (3.6, 2.7, -61)), 1):
        rs, rp = rs * k, rp * k
        cual = ("primer", "segundo", "tercer")[i - 1]
        ap = ["ejePrincipal"]
        pieza(f"sol{i}", f"Engrane solar P{i}", "bbSol", ("Engrane central.", f"Lleva el giro al {cual} juego planetario.", "Va sobre el eje principal."), ap, args=(round(rs, 2), 4), z=z - 0.4)
        pieza(f"portasatelites{i}", f"Portasatélites P{i}", "bbPortaSatelites", ("Soporte con cuatro engranes pequeños.", "Los engranes giran alrededor del solar y cambian la velocidad.", f"Va en el {cual} juego planetario."), [f"sol{i}"], args=(round(rs, 2), round(rp, 2), 4), z=z - 0.4)
        pieza(f"coronaCaja{i}", f"Corona P{i}", "bbCoronaCaja", ("Aro con dientes por dentro.", "Al frenarla con un embrague, cambia la marcha.", f"Rodea el {cual} juego planetario."), [f"portasatelites{i}", f"discosC{i + 2}"], args=(round(rs + 2 * rp, 2), 4), z=z - 0.4)
    S = "Salida de la caja"
    pieza("ejePrincipal", "Eje principal", "bbEje", ("Eje largo de acero.", "Lleva el giro de los embragues a los planetarios.", "Va por el centro de la caja."), ["tamborRotativo"], args=(1.7, -36, -66, [[-38, 5, 2], [-60, 5, 2]]))
    pieza("ejeSalida", "Eje de salida", "bbEje", ("Eje de acero estriado.", "Entrega el giro al cardán.", "Va en la parte trasera de la caja."), ["portasatelites3"], args=(2.6, -67, -c.largo - 14, [[-c.largo - 8, 6, 2.8]]))
    pieza("tapaCaja", "Tapa trasera de la caja", "bbTapaCaja", ("Tapa de aluminio con rodamiento.", "Cierra la caja y sostiene el eje de salida.", "Va atrás de la caja."), ["carcasaCaja", "ejeSalida", "coronaCaja1", "coronaCaja2", "coronaCaja3", "discosC1", "discosC2"], args=[k], z=-c.largo, sujeta="12 pernos",
          tapa=["tamborRotativo", "ejePrincipal"] + [f"{p}C{n}" for p in ("piston", "resorte", "discos") for n in "12345"] + [f"{p}{i}" for p in ("sol", "portasatelites", "coronaCaja") for i in (1, 2, 3)])
    pieza("rodamientoSalida", "Rodamiento de salida", "bbForma", ("Rodamiento de bolas.", "Deja girar el eje de salida sin juego.", "Va en la tapa trasera."), ["tapaCaja"], args=[[["rodamiento", "acero", 4.3, 2.7, -1, 1]], {}, 1], z=-c.largo - 9)
    pieza("retenSalida", "Retén de salida", "bbReten", ("Aro de hule con labio.", "Evita fugas de aceite.", "Va al final de la tapa trasera."), ["rodamientoSalida"], args=(5, 2.7, 1.2), z=-c.largo - 13.6)
    S = "Control de la caja"
    yb = -13.6 * k
    pieza("moduloControl", "Módulo de control hidráulico", "bbModuloControl", ("Bloque de aluminio con canales y válvulas.", "Dirige el aceite a cada embrague.", "Va debajo de la caja."), ["carcasaCaja"], args=(38, k), z=-24 - L / 2, y=yb - 2.6, sujeta="20 pernos")
    for i in range(8):
        pieza(f"solenoide{i + 1}", f"Solenoide {i + 1}", "bbSolenoide", ("Válvula eléctrica.", "Abre o cierra el paso del aceite cuando lo pide la computadora.", "Va en el módulo de control."), ["moduloControl"], x=(-9 if i % 2 else 9) * k, y=yb - 7, z=-24 - L / 2 + 13 - (i // 2) * 8.6, tipo="solenoide", cantidad=8)
    pieza("juntaCarterCaja", "Junta del cárter de la caja", "bbForma", ("Empaque de hule.", "Evita fugas de aceite.", "Va entre la caja y su cárter."), ["moduloControl"], args=[[["placa", "hule", [[-15.4 * k, -20], [15.4 * k, -20], [15.4 * k, 20], [-15.4 * k, 20]], 0, 0.5, 2.6, []]], {}, 1], z=-24 - L / 2, y=yb - 5.4)
    for i, (n, q) in enumerate((("principal", "todo el aceite de la caja"), ("de lubricación", "el aceite que va a los engranes"))):
        pieza(f"filtroCaja{i + 1}", f"Filtro {n} de la caja", "bbFiltroCaja", ("Cartucho de papel plegado.", f"Limpia {q}.", "Va dentro del cárter de la caja."), ["juntaCarterCaja"], x=(-6 if i else 6), y=yb - 10, z=-24 - L / 2 + 7.6, tipo="filtroCaja", cantidad=2, tapa=[])
    pieza("carterCaja", "Cárter de la caja", "bbCarterCaja", ("Bandeja de aluminio con dos tapas para los filtros.", f"Guarda unos {27 if b == 'R' else 18} litros de aceite.", "Va hasta abajo de la caja."), ["juntaCarterCaja", "filtroCaja1", "filtroCaja2"], args=(40, k), z=-24 - L / 2, y=yb - 5.6, sujeta="12 pernos", tapa=["moduloControl", "juntaCarterCaja", "filtroCaja1", "filtroCaja2"] + [f"solenoide{i}" for i in range(1, 9)])
    for i, (n, z) in enumerate((("del motor", -14), ("de la turbina", -36), ("de salida", -c.largo - 5))):
        rr = (23 if i == 0 else 17.4 * k if i == 1 else 8.4)
        pieza(f"sensorCaja{i + 1}", f"Sensor de velocidad {n}", "bbSensor", ("Sensor magnético.", "Dice a la computadora qué tan rápido gira esa parte.", "Va por fuera de la caja."), ["campanaCaja" if i == 0 else "carcasaCaja" if i == 1 else "tapaCaja"], x=rr * 0.7, y=rr * 0.7, z=z, giro=(0, 0, -45), tipo="sensorCaja", cantidad=3, sujeta="1 perno")
    pieza("varillaCaja", "Tubo y varilla de aceite de la caja", "bbForma", ("Tubo de acero con varilla.", "Permite medir y agregar aceite.", "Sube por el costado de la caja."), ["carcasaCaja"], args=[[["tubo", "acero", [[16 * k, -8, -34], [22, -2, -32], [24, 16, -24], [24.6, 34, -14]], 1.3], ["y", "negro", 2, 2.6, [24.6, 35, -14]]], {}, 1], sujeta="1 perno")
    pieza("respiraderoCaja", "Respiradero de la caja", "bbForma", ("Tapón con agujero.", "Deja salir el aire caliente de la caja.", "Va arriba de la caja."), ["carcasaCaja"], args=[[["y", "laton", 0.8, 2, [0, 0, 0], 0.8, 6], ["y", "acero", 1.2, 1, [0, 1.4, 0]]], {}, 1], y=18.4 * k, z=-50)
    d.pieza("tcm", "Computadora de la caja (TCM)", "bbEcm", S, ("Módulo electrónico.", f"Decide cuándo cambiar entre las {c.marchas} marchas.", "Va junto al tablero eléctrico."), ["bastidor"], ["transmision", "electrico"], args=["TCM"], pos=(d.eje - 90, 82, -53), giro=(0, 90, 0), sujeta="4 pernos")

    # ---------- Cardan, en ejes del bus ----------
    S = "Cardán"
    x_caja = m.x + m.dir * (zc - c.largo - 14)          # punta del eje de salida
    y0, ye = m.y, 54
    s = m.dir                                           # el cardan corre hacia -x con cofre y hacia +x sin cofre
    x_eje = -d.eje + s * 47                             # cara de la brida del eje trasero
    nudos = [(x_caja - s * 9, y0 - 0.4)]
    if C:
        nudos += [(26, 77), (-137, 68)]
    nudos.append((x_eje + s * 9, ye))
    T = {"grupos": "transmision"}

    def giro(a, z):
        return (0, 0, round(degrees(atan2(a[1] - z[1], a[0] - z[0])), 3))
    d.pieza("bridaCaja", "Brida de salida de la caja", "bbBridaCardan", S, ("Pieza de acero con dos brazos.", "Une la caja con el cardán.", "Va en el eje de salida."), ["ejeSalida", "tapaCaja"], args=[s], pos=(nudos[0][0], nudos[0][1], 0), sujeta="1 tuerca grande", **T)
    antes = "bridaCaja"
    n = len(nudos) - 1
    for i in range(n):
        a, z = nudos[i], nudos[i + 1]
        largo = ((a[0] - z[0]) ** 2 + (a[1] - z[1]) ** 2) ** 0.5
        cuerpo = "bbTuboApoyo" if i < n - 1 else "bbTuboCardan"
        d.pieza(f"cruceta{i + 1}", f"Cruceta {i + 1}", "bbCruceta", S, ("Cruz de acero con cuatro rodamientos de agujas.", "Permite que el cardán gire aunque cambie el ángulo.", "Va entre dos horquillas."), [antes], pos=(a[0], a[1], 0), tipo="cruceta", cantidad=n + 1, **T)
        nombre = "Cardán" if n == 1 else f"Tramo {i + 1} del cardán"
        d.pieza(f"cardan{i + 1}", nombre, cuerpo, S, ("Tubo de acero balanceado con horquillas.", "Lleva el giro de la caja al eje trasero.", "Va por debajo del piso, al centro."), [f"cruceta{i + 1}"], args=[round(largo, 2)],
                pos=(a[0], a[1], 0), giro=giro(a, z) if s > 0 else (0, 180, -giro(z, a)[2]), mira=(0.4, -0.2, 1), **T)
        antes = f"cardan{i + 1}"
        if i < n - 1:
            d.pieza(f"cojineteCentral{i + 1}", f"Cojinete central {i + 1}", "bbCojineteCentral", S, ("Rodamiento dentro de un aro de hule.", "Sostiene el cardán a la mitad y absorbe la vibración.", "Va colgado de un travesaño del bastidor."), [antes, "bastidor"], pos=(z[0] + 10, z[1] + 0.6, 0), tipo="cojineteCentral", cantidad=n - 1, sujeta="2 pernos", **T)
    d.pieza(f"cruceta{n + 1}", f"Cruceta {n + 1}", "bbCruceta", S, ("Cruz de acero con cuatro rodamientos de agujas.", "Permite que el cardán siga el movimiento del eje.", "Va en la brida del eje trasero."), [antes], pos=(nudos[-1][0], nudos[-1][1], 0), tipo="cruceta", cantidad=n + 1, **T)

    # ---------- Eje trasero ----------
    S = "Eje trasero y diferencial"
    ex, ey = -d.eje, 52.5
    E = {"grupos": "transmision"}

    def eje(clave, nombre, dibujo, info, apoyos=(), pos=(0, 0, 0), **o):
        d.pieza(clave, nombre, dibujo, S, info, apoyos, pos=(ex + pos[0], ey + pos[1], pos[2]), **{**E, **o})
    eje("carcasaTras", "Carcasa del eje trasero", "bbCarcasaTras", ("Viga hueca de acero con un anillo al centro.", "Soporta la mayor parte del peso y contiene el diferencial.", "Va de rueda a rueda, atrás."), ["ballestaTrasDer1", "ballestaTrasIzq1"], args=[s], grupos=["transmision", "chasis"])
    eje("portadiferencial", "Portadiferencial", "bbPortadiferencial", ("Fundición de hierro.", "Sostiene el piñón y la corona.", "Va atornillado al anillo de la carcasa."), ["carcasaTras", "cojineteDifDer", "cojineteDifIzq", "pinonDif"], args=[s], sujeta="12 pernos", tapa=["coronaDif", "cajaDifDer", "cajaDifIzq", "cojineteDifDer", "cojineteDifIzq"])
    eje("juntaDif", "Junta del portadiferencial", "bbForma", ("Empaque delgado.", "Evita fugas de aceite.", "Va entre la carcasa y el portadiferencial."), ["carcasaTras"], args=[[["torno", "junta", [[20, 6 * s], [23, 6 * s], [23, 6.2 * s], [20, 6.2 * s], [20, 6 * s]], [0, 0, 0], "x"]], {}, 1])
    eje("pinonDif", "Piñón de ataque", "bbPinonDif", ("Engrane cónico con eje.", "Recibe el giro del cardán y mueve la corona.", "Va al frente del diferencial."), ["juntaDif"], args=[36], pos=(s * 12, 1.5, 0), giro=(0, 90 * s, 0))
    for i, (r, dx) in enumerate(((8, 21), (6.6, 30))):
        eje(f"cojinetePinon{i + 1}", f"Rodamiento {'interior' if i == 0 else 'exterior'} del piñón", "bbConicoRod", ("Rodamiento de rodillos cónicos.", "Sostiene el piñón sin juego.", "Va en el portadiferencial."), ["pinonDif"], args=(r, 3.3 if i == 0 else 2.7, 3), pos=(s * dx, 1.5, 0), giro=(0, 90 * s, 0))
    eje("retenPinon", "Retén del piñón", "bbReten", ("Aro de hule con labio.", "Evita que el aceite salga por el piñón.", "Va al frente del portadiferencial."), ["cojinetePinon2", "portadiferencial"], args=(7, 2.7, 1.4), pos=(s * 34, 1.5, 0), giro=(0, 90 * s, 0))
    eje("bridaPinon", "Brida del piñón", "bbBridaCardan", ("Pieza de acero con dos brazos.", "Une el cardán con el piñón.", "Va en la punta del piñón."), ["retenPinon", f"cruceta{n + 1}"], args=[-s], pos=(s * 56, 1.5, 0), sujeta="1 tuerca grande")
    eje("cajaDifIzq", "Mitad izquierda de la caja del diferencial", "bbCajaDif", ("Media carcasa de hierro.", "Contiene los engranes del diferencial.", "Va dentro del eje trasero."), ["carcasaTras"], args=[0], pos=(0, 0, 0))
    eje("planetarioDif1", "Engrane lateral izquierdo", "bbConicoDif", ("Engrane cónico con estrías.", "Mueve la flecha de la rueda izquierda.", "Va dentro del diferencial."), ["cajaDifIzq"], args=(5.8, 3.4, 16, 2.7), pos=(0, 0, -5.4), tipo="planetarioDif", cantidad=2)
    eje("crucetaDif", "Cruceta del diferencial", "bbCrucetaDif", ("Cruz de acero.", "Sostiene los cuatro satélites.", "Va al centro del diferencial."), ["planetarioDif1"])
    for i in range(4):
        px, py = ((5.6, 0), (0, 5.6), (-5.6, 0), (0, -5.6))[i]
        eje(f"satelite{i + 1}", f"Satélite {i + 1}", "bbConicoDif", ("Engrane cónico pequeño.", "Permite que una rueda gire más que la otra en las curvas.", "Va en la cruceta."), ["crucetaDif"], args=(3.6, 2.4, 10, 1.65), pos=(px, py, 0), giro=((0, -90, 0), (90, 0, 0), (0, 90, 0), (-90, 0, 0))[i], tipo="satelite", cantidad=4)
    eje("planetarioDif2", "Engrane lateral derecho", "bbConicoDif", ("Engrane cónico con estrías.", "Mueve la flecha de la rueda derecha.", "Va dentro del diferencial."), [f"satelite{i}" for i in range(1, 5)], args=(5.8, 3.4, 16, 2.7), pos=(0, 0, 5.4), giro=(0, 180, 0), tipo="planetarioDif", cantidad=2)
    eje("cajaDifDer", "Mitad derecha de la caja del diferencial", "bbCajaDif", ("Media carcasa de hierro.", "Cierra el diferencial.", "Va del otro lado de la caja."), ["planetarioDif2"], args=[1], sujeta="8 pernos", tapa=["planetarioDif1", "planetarioDif2", "crucetaDif"] + [f"satelite{i}" for i in range(1, 5)])
    eje("coronaDif", "Corona del diferencial", "bbCoronaDif", ("Rueda dentada grande de 41 dientes.", "Reduce la velocidad y aumenta la fuerza.", "Va atornillada a la caja del diferencial."), ["cajaDifDer"], args=(19.4, s), pos=(0, 0, -6.4), sujeta="12 pernos")
    for suf, sz in (("Der", 1), ("Izq", -1)):
        eje(f"cojineteDif{suf}", f"Rodamiento {'derecho' if sz > 0 else 'izquierdo'} del diferencial", "bbConicoRod", ("Rodamiento de rodillos cónicos.", "Deja girar el diferencial.", "Va en el costado de la caja del diferencial."), ["cajaDifDer", "coronaDif"], args=(8.4, 5.5, 3), pos=(0, 0, sz * 9.6), giro=(0, 0 if sz > 0 else 180, 0), tipo="cojineteDif", cantidad=2)
        eje(f"palier{suf}", f"Flecha {'derecha' if sz > 0 else 'izquierda'}", "bbPalier", ("Barra de acero con estrías y brida.", "Lleva el giro del diferencial a la rueda.", "Va dentro de la carcasa del eje."), ["portadiferencial", f"mazaTras{suf}"], args=(4, 97.6, sz), sujeta="8 pernos", mira=(0.35, 0.35, sz))
    eje("tapaLlenadoDif", "Tapón de llenado del diferencial", "bbForma", ("Tapón de rosca.", "Permite revisar y agregar aceite.", "Va en la parte trasera de la carcasa."), ["carcasaTras"], args=[[["x", "zinc", 2, 1.6, [0, 0, 0], 2, 6]], {}, 1], pos=(-s * 18.8, -2, 4))
