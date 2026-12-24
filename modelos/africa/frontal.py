"""Direccion, horquilla invertida, manubrio, frenos y rueda delanteros, faros, pantalla y parabrisas."""
from math import cos, radians, sin

from ._moto import BOLAS, BUJE, CLIP, HULE, LADOS, ORING, RETEN, cable, en_direccion as d, foto, pieza, serie

F, EF, DIR = "frontal", ("frontal", "electrico"), "atDir"
RUEDA = (75.5, 32.6, 0)
X, Z = 3.2, 10.4
GD = (0, 0, -27.5)


def eje(z):
    return (*RUEDA[:2], z)


# ---------- Direccion ----------
S = "Dirección"
pieza("tijaInf", "Tija inferior con poste", "atTijaInf", S, ("Placa de aluminio con un tubo de acero al centro.", "Une las dos botellas y gira dentro del chasis.", "Entra por debajo del tubo de dirección."), ["cuadro"], F, (), DIR, sujeta="4 pernos allen")
pieza("polvoDir1", "Guardapolvo inferior de la dirección", "hAnillo", S, (HULE, "No deja entrar lodo al rodamiento.", "Va en la base del poste."), ["tijaInf"], F, ("hule", 2.9, 1.5, 0.3, "y"), DIR, (0, 100.65, 0), tipo="polvoDir", cantidad=2)
for i, (y, l, a) in enumerate(((101, "inferior", "polvoDir1"), (114.2, "superior", "tijaInf")), 1):
    pieza(f"rodDir{i}", f"Rodamiento {l} de la dirección", "atRodDir", S, (BOLAS, "Deja girar el manubrio suave y sin juego.", "Va en una punta del tubo de dirección."), [a, "cuadro"], F, (), DIR, (0, y, 0), giro=(0, 0, 0), tipo="rodDir", cantidad=2)
pieza("polvoDir2", "Guardapolvo superior de la dirección", "hAnillo", S, (HULE, "Protege el rodamiento de arriba.", "Va sobre el rodamiento."), ["rodDir2"], F, ("hule", 2.9, 1.5, 0.25, "y"), DIR, (0, 115.35, 0), tipo="polvoDir", cantidad=2)
pieza("roscaDir", "Tuerca de ajuste de la dirección", "tuercaDireccion", S, ("Tuerca redonda con ranuras.", "Quita el juego de los rodamientos.", "Se enrosca en el poste."), ["polvoDir2"], F, (), DIR, (0, 115.6, 0))

# ---------- Horquilla ----------
S = "Horquilla invertida"
for i, (s, l, lf) in enumerate(LADOS, 1):
    def dentro(clave, nombre, que, y, info, apoyos, **kw):
        pieza(f"{clave}{i}", f"{nombre} ({lf})", "atEnHorquilla", S, info, [f"{a}{i}" for a in apoyos], F, (que,), DIR, (X, y, s * Z), tipo=clave, cantidad=2, **kw)
    pieza(f"barra{i}", f"Barra {'derecha' if s > 0 else 'izquierda'} de 45 mm", "atBarra", S, ("Tubo de acero pulido con un pie de aluminio.", "Sube y baja dentro de la botella. Sostiene el eje y la mordaza del freno.", "Es la parte de abajo de la horquilla: por eso se llama invertida."), ["tijaInf"], F, (s,), DIR)
    dentro("centroH", "Placa de centrado", "centro", 44.6, ("Aro de acero.", "Centra el cartucho.", "Va en el fondo de la barra."), ["barra"])
    dentro("cartucho", "Cartucho del amortiguador", "cartucho", 45, ("Cilindro con válvulas y aceite.", "Frena el movimiento. En esta moto una válvula eléctrica cambia su dureza en 15 milésimas de segundo." if s > 0 else "Frena el movimiento de la rueda.", "Va dentro de la barra."), ["barra"])
    dentro("pernoCH", "Perno del cartucho", "pernoCentro", 43.4, ("Perno especial.", "Fija el cartucho al pie de la barra.", "Entra por abajo."), ["cartucho"])
    dentro("asientoH", "Asiento del resorte", "tope", 71, ("Aro de acero.", "Apoya el resorte.", "Va sobre el cartucho."), ["cartucho"])
    dentro("resorteH", "Resorte de la horquilla", "resorte", 72, ("Resorte largo de acero.", "Sostiene el peso del frente y absorbe los baches, con 210 mm de recorrido.", "Va dentro de la barra."), ["asientoH"])
    dentro("collarH", "Separador del resorte", "collar", 106.2, ("Tubo de plástico.", "Da la carga inicial al resorte.", "Va encima del resorte."), ["resorteH"])
    dentro("bujeDes", "Buje deslizante", "bujeDesliza", 97.6, ("Casquillo recubierto de teflón.", "Desliza contra la botella casi sin fricción.", "Va en la punta de arriba de la barra."), ["barra"])
    dentro("respaldoH", "Aro de respaldo", "respaldo", 99.6, ("Aro de plástico.", "Evita que el resorte raye la barra.", "Va en la punta de la barra."), ["barra"])
    dentro("polvoH", "Guardapolvo", "polvo", 60.4, (RETEN, "Limpia el polvo de la barra.", "Va en la boca de la botella."), ["barra"])
    dentro("anilloH", "Anillo de tope", "anillo", 61.2, ("Aro de alambre.", "Traba el retén de aceite.", "Va en una ranura de la botella."), ["polvoH"])
    dentro("retenH", "Retén de aceite", "reten", 61.6, (RETEN, "Evita que se fugue el aceite.", "Va encima del anillo de tope."), ["anilloH"])
    dentro("arandelaH", "Arandela del retén", "arandela", 62.8, ("Aro plano de acero.", "Apoya el retén.", "Va entre el retén y el buje."), ["retenH"])
    dentro("bujeGuia", "Buje guía", "bujeGuia", 63.2, ("Casquillo recubierto de teflón.", "Guía la barra dentro de la botella.", "Va en la boca de la botella."), ["arandelaH"])
    pieza(f"botella{i}", f"Botella {'derecha' if s > 0 else 'izquierda'}", "atBotella", S, ("Tubo grueso de aluminio, dorado.", "Es la parte fija: la barra se mete en ella con cada bache.", "Se aprieta en las dos tijas."), [f"bujeGuia{i}", f"bujeDes{i}", f"collarH{i}", "tijaInf"], F, (s,), DIR,
          tapa=[f"{c}{i}" for c in ("cartucho", "asientoH", "resorteH", "collarH", "bujeDes", "respaldoH", "anilloH", "retenH", "arandelaH", "bujeGuia")])
    dentro("tuercaH", "Tuerca del cartucho", "tuerca", 113, ("Tuerca de acero.", "Fija la tapa a la varilla del cartucho.", "Va debajo de la tapa."), ["botella"])
    pieza(f"oringH{i}", f"O-ring de la tapa ({lf})", "anilloO", S, (ORING, "Sella la tapa de la botella.", "Va en la rosca de la tapa."), [f"botella{i}"], F, (2.3, 0.13), DIR, (X, 119.5, s * Z), tipo="oringH", cantidad=2)
    dentro("tapaH", "Tapa de la botella", "tapa", 119.8, ("Tapa de aluminio con rosca.", "Cierra la botella. En ella se ajusta la precarga del resorte.", "Va arriba de la botella."), ["oringH", "tuercaH"])
pieza("motorSusp", "Motor de la suspensión electrónica", "atMotorSuspension", S, ("Actuador eléctrico con cable.", "Mueve la válvula del cartucho según el camino y el modo elegido.", "Va encima de la botella derecha."), ["tapaH1"], EF, (), DIR, (X, 121.8, Z))
S = "Dirección"
pieza("tijaSup", "Tija superior", "atTijaSup", S, ("Placa de aluminio negra.", "Une por arriba las dos botellas y el poste.", "Va encima del tubo de dirección."), ["botella1", "botella2", "roscaDir"], F, (), DIR, sujeta="2 pernos allen")
pieza("arandelaPoste", "Arandela del poste", "hArandelaY", S, ("Disco de acero.", "Reparte la presión de la tuerca.", "Va sobre la tija superior."), ["tijaSup"], F, (2.1, 1.46, 0.2), DIR, (0, 118.9, 0))
pieza("tuercaPoste", "Tuerca del poste", "atTuercaPoste", S, ("Tuerca grande de acero.", "Aprieta la tija superior.", "Va en el centro de la tija."), ["arandelaPoste"], F, (), DIR, (0, 119.1, 0))
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"guiaHorq{i}", f"Protector {l} de la horquilla", "atGuiaHorquilla", "Horquilla invertida", ("Lámina de plástico gris.", "Defiende la barra de las piedras.", "Va por fuera de la barra."), [f"barra{i}"], F, (s,), DIR, sujeta="2 tornillos")

# ---------- Manubrio ----------
S = "Manubrio"
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"huleMan{i}", f"Hule del manubrio {i}", "hAnillo", S, (HULE, "Quita la vibración del manubrio.", "Va dentro de la tija."), ["tijaSup"], F, ("hule", 1.2, 0.55, 0.8, "y"), DIR, (3.6, 118.9, s * 3.4), tipo="huleMan", cantidad=2)
    pieza(f"baseMan{i}", f"Soporte inferior del manubrio {i}", "atSoporteManubrio", S, ("Pieza de aluminio.", "Eleva y sostiene el manubrio.", "Se atornilla a la tija superior."), [f"huleMan{i}"], F, ("abajo",), DIR, (3.6, 124.8, s * 3.4), tipo="baseMan", cantidad=2, sujeta="1 tuerca de seguridad")
pieza("manubrio", "Manubrio de aluminio", "atManubrio", S, ("Tubo cónico de aluminio, ancho y alto.", "Dirige la moto. Su altura permite manejar de pie en caminos de tierra.", "Va en sus dos soportes."), ["baseMan1", "baseMan2"], F, (), DIR)
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"tapaMan{i}", f"Soporte superior del manubrio {i}", "atSoporteManubrio", S, ("Pieza de aluminio.", "Aprieta el manubrio.", "Va sobre el soporte inferior."), ["manubrio"], F, ("tapa",), DIR, (3.6, 124.8, s * 3.4), tipo="tapaMan", cantidad=2, sujeta="2 pernos allen")
pieza("emblemaTija", "Emblema de la tija", "hPelicula", S, ("Lámina adhesiva.", "Lleva la marca.", "Va en el centro de la tija."), ["tijaSup"], F, (3, 1.6), DIR, (3.4, 119.1, 0), giro=(-90, 0, 0))
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"tuboPesa{i}", f"Peso interior {l}", "atTuboPesa", S, ("Barra de acero.", "Da peso a la punta del manubrio.", "Va dentro del manubrio."), ["manubrio"], F, (s,), DIR, tipo=f"tuboPesa{i}", cantidad=2)
    pieza(f"cauchoPesa{i}", f"Hule del peso {l}", "atCauchoPesa", S, (HULE, "Absorbe la vibración del peso.", "Rodea el peso interior. La moto trae dos por lado."), [f"tuboPesa{i}"], F, (s,), DIR, tipo=f"cauchoPesa{i}", cantidad=4)
pieza("sensorAcel", "Acelerador electrónico", "atSensorAcelerador", S, ("Sensor de giro.", "Mide cuánto se gira el puño y se lo dice a la computadora. No hay cable de acero.", "Va en el lado derecho del manubrio."), ["manubrio"], EF, (), DIR, sujeta="2 tornillos")
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"puno{i}", f"Puño {l}" + (" (acelerador)" if s > 0 else ""), "atPuno", S, ("Funda de hule con resistencia eléctrica adentro.", "Al girarlo, acelera. También calienta la mano en clima frío." if s > 0 else "Da agarre a la mano y la calienta en clima frío.", f"Va en la punta {'derecha' if s > 0 else 'izquierda'} del manubrio."), ["manubrio", f"cauchoPesa{i}", *(["sensorAcel"] if s > 0 else [])], EF, (s,), DIR, tapa=[f"tuboPesa{i}", f"cauchoPesa{i}"])
    pieza(f"seguroPesa{i}", f"Seguro del peso {l}", "atBujePesa", S, ("Aro elástico.", "Evita que el peso interior se salga.", "Va en la punta del manubrio."), [f"puno{i}"], F, (s,), DIR, tipo=f"seguroPesa{i}", cantidad=2)
    pieza(f"mando{i}", f"Mando {l}", "atMando", S, ("Caja de plástico con botones.", "Arranca y apaga el motor, y elige N, D, S y el modo automático o manual de la caja DCT." if s > 0 else "Maneja la pantalla, las luces y la bocina. Sus gatillos «+» y «-» suben y bajan las velocidades de la caja DCT.", f"Va junto al puño {l}."), ["manubrio"], EF, (s,), DIR, sujeta="2 tornillos")
serie(2, "placaMando", "Placa del mando", "hPlaquita", S, ("Placa de acero.", "Da rosca a los tornillos del mando.", "Va dentro de cada mando."), ["mando1", "mando2"], EF, args=lambda i: (2.4, 1), marco=DIR, pos=lambda i: (-4.4, 128, (29, -31)[i]))
S = "Cubremanos y espejos"
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"cubreA{i}", f"Cubremanos {l}", "atCubremano", S, ("Concha de plástico blanco.", "Protege la mano del viento, la lluvia y las ramas.", "Va delante del puño."), ["manubrio", f"puno{i}"], F, (s, "arriba"), DIR, sujeta="2 pernos")
    pieza(f"cubreB{i}", f"Base del cubremanos {l}", "atCubremano", S, ("Pieza de plástico negro.", "Une el cubremanos con el manubrio y lo extiende hacia abajo.", "Va debajo del cubremanos."), [f"cubreA{i}"], F, (s, "abajo"), DIR)
    pieza(f"pesaM{i}", f"Contrapeso {l} del manubrio", "atPesaManubrio", S, ("Pieza maciza de acero.", "Reduce la vibración en las manos y sujeta el cubremanos.", "Va en la punta del manubrio."), [f"seguroPesa{i}", f"cubreA{i}"], F, (s,), DIR, tipo=f"pesaM{i}", cantidad=2)
    pieza(f"pernoPesa{i}", f"Perno del contrapeso {l}", "atPernoCubremano", S, ("Perno allen.", "Aprieta el contrapeso.", "Va en la punta del manubrio."), [f"pesaM{i}"], F, (s,), DIR, tipo=f"pernoPesa{i}", cantidad=2)

# ---------- Freno delantero ----------
S = "Freno delantero"
pieza("bombaDel", "Bomba del freno delantero", "atBombaDel", S, ("Cilindro de aluminio con depósito.", "Convierte la fuerza de la mano en presión de líquido.", "Va en el lado derecho del manubrio."), ["manubrio"], F, ("cuerpo",), DIR)
for clave, nombre, parte, info, apoyo in (
        ("abrazaBomba", "Abrazadera de la bomba", "abrazadera", ("Media luna de aluminio.", "Aprieta la bomba al manubrio.", "Va detrás del manubrio."), "bombaDel"),
        ("resorteBD", "Resorte de la bomba", "resorte", ("Resorte corto.", "Regresa el pistón al soltar la palanca.", "Va en el fondo de la bomba."), "bombaDel"),
        ("pistonBD", "Pistón de la bomba", "piston", ("Pistón con copas de hule.", "Empuja el líquido hacia las mordazas.", "Va dentro de la bomba."), "resorteBD"),
        ("polvoBD", "Guardapolvo de la bomba", "guardapolvo", ("Funda de hule.", "No deja entrar polvo.", "Va en la punta del pistón."), "pistonBD"),
        ("diafragmaD", "Diafragma del depósito", "diafragma", ("Lámina de hule.", "Separa el líquido del aire.", "Va dentro del depósito."), "bombaDel"),
        ("placaDiaD", "Placa del diafragma", "platina", ("Lámina de plástico.", "Aprieta el diafragma.", "Va sobre el diafragma."), "diafragmaD"),
        ("tapaBombaD", "Tapa del depósito", "tapa", ("Tapa negra.", "Cierra el depósito de líquido de frenos.", "Va arriba de la bomba."), "placaDiaD")):
    pieza(clave, nombre, "atBombaDel", S, info, [apoyo], F, (parte,), DIR, sujeta="2 tornillos" if parte in ("tapa", "abrazadera") else None, tapa=["diafragmaD", "placaDiaD"] if parte == "tapa" else ())
pieza("swicheStopD", "Interruptor del freno delantero", "atBombaDel", S, ("Botón pequeño.", "Enciende la luz de freno y apaga el control de crucero al frenar.", "Va debajo de la bomba."), ["bombaDel"], EF, ("swiche",), DIR, sujeta="1 tornillo")
pieza("levaFreno", "Palanca del freno delantero", "atLevaFreno", S, ("Palanca de aluminio con ajuste.", "Al apretarla frena la rueda delantera.", "Se articula en la bomba."), ["bombaDel", "polvoBD"], F, (), DIR, sujeta="1 perno con tuerca")
S = "Freno de estacionamiento"
FM = (("soporteFE", "Soporte de la palanca", "soporte", "Pieza de aluminio.", "Sostiene la palanca de estacionamiento. Ocupa el lugar que en otras motos tiene el clutch.", "Va en el lado izquierdo del manubrio.", "manubrio"),
      ("abrazaFE", "Abrazadera del soporte", "abrazadera", "Media luna de aluminio.", "Aprieta el soporte al manubrio.", "Va detrás del manubrio.", "soporteFE"), ("topeFE", "Placa de tope", "tope", "Lámina de acero.", "Limita el giro de la palanca.", "Va en el soporte.", "soporteFE"),
      ("resorteFE", "Resorte de la palanca", "resorte", "Resorte pequeño.", "Regresa el seguro.", "Va en el eje de la palanca.", "soporteFE"), ("palancaFE", "Palanca de estacionamiento", "palanca", "Palanca de aluminio negra.", "Al jalarla traba la rueda trasera. Hace falta porque una DCT apagada queda en neutro.", "Va delante del puño izquierdo.", "resorteFE"),
      ("seguroFE", "Seguro de la palanca", "seguro", "Gatillo de aluminio.", "Mantiene puesta la palanca y la suelta.", "Va sobre la palanca.", "palancaFE"), ("pernoFE", "Perno de la palanca", "perno", "Perno liso con tuerca.", "Es el eje de la palanca.", "Atraviesa el soporte.", "palancaFE"),
      ("tapaFE", "Tapa del perno", "tapa", "Tapón de plástico.", "Cubre el perno.", "Va arriba del perno.", "pernoFE"), ("ajusteFE", "Ajustador del cable", "ajuste", "Tornillo hueco con tuerca.", "Tensa el cable.", "Va en el soporte.", "soporteFE"),
      ("swicheFE", "Interruptor de estacionamiento", "interruptor", "Interruptor pequeño.", "Enciende el aviso en la pantalla.", "Va debajo del soporte.", "soporteFE"))
for clave, nombre, parte, que, uso, donde, a in FM:
    pieza(clave, nombre, "atFrenoMano", S, (que, uso, donde), [a], EF if parte == "interruptor" else F, (parte,), DIR, sujeta="2 pernos" if parte == "abrazadera" else None)
S = "Cubremanos y espejos"
for i, (s, l, lf) in enumerate(LADOS, 1):
    base = "bombaDel" if s > 0 else "soporteFE"
    pieza(f"adaptEsp{i}", f"Adaptador del espejo {l}", "atEnEspejo", S, ("Rosca de acero.", "Une el espejo con el manubrio.", "Va en el soporte de la palanca."), [base], F, (s, "adaptador"), DIR, tipo=f"adaptEsp{i}", cantidad=2)
    pieza(f"espejo{i}", f"Espejo {l}", "atEspejo", S, ("Espejo con carcasa negra y brazo de acero.", "Permite ver el tráfico de atrás.", f"Se enrosca en el lado {l} del manubrio."), [f"adaptEsp{i}"], F, (s,), DIR)
    pieza(f"tuercaEsp{i}", f"Tuerca del espejo {l}", "atEnEspejo", S, ("Tuerca de acero.", "Fija el espejo en su ángulo.", "Va en la base del brazo."), [f"espejo{i}"], F, (s, "tuerca"), DIR, tipo=f"tuercaEsp{i}", cantidad=2)
    pieza(f"botaEsp{i}", f"Funda del espejo {l}", "atEnEspejo", S, ("Capucha de hule.", "Cubre la tuerca.", "Va en la base del brazo."), [f"tuercaEsp{i}"], F, (s, "funda"), DIR, tipo=f"botaEsp{i}", cantidad=2, tapa=[f"tuercaEsp{i}"])

# ---------- Rueda delantera ----------
S = "Rueda delantera"
pieza("mazaDel", "Maza delantera", "atMaza", S, ("Centro de aluminio negro.", "Une los rayos con el eje y sostiene los discos.", "Va en el centro de la rueda."), ["barra1", "barra2"], F, ("del",), pos=RUEDA)
for i, (l, c) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1)), 1):
    pieza(f"rayosD{i}", f"Rayos delanteros, juego {i} de 4", "atRayos", S, ("Ocho rayos de acero inoxidable con su tuerca.", "Sostienen el aro y absorben golpes sin romperse.", "Van de la maza a la orilla del aro."), ["mazaDel"], F, ("del", l, c), pos=RUEDA, tipo=f"rayosD{i}")
pieza("aroDel", "Aro delantero de 19 × 2.50", "atAro", S, ("Aro de aluminio dorado.", "Sostiene la llanta. Los rayos llegan a su orilla, así no hay agujeros y no necesita cámara.", "Rodea los rayos."), ["rayosD1", "rayosD2", "rayosD3", "rayosD4"], F, ("del",), pos=RUEDA)
pieza("calcaAroD", "Calcomanía del aro delantero", "atCalcaAro", "Calcomanías", ("Tres rayas azul, blanca y roja.", "Dan los colores de la versión.", "Va en la orilla del aro."), ["aroDel"], F, ("del",), pos=RUEDA)
pieza("valvulaDel", "Válvula de la llanta delantera", "hValvulaLlanta", S, ("Boquilla de hule con válvula.", "Por ella se infla la llanta.", "Va en el aro."), ["aroDel"], F, (24,), pos=RUEDA, giro=(0, 0, 100))
pieza("llantaDel", "Llanta delantera 110/80R19", "atLlanta", S, ("Llanta mixta sin cámara, con bloques grandes.", "Agarra en asfalto y en tierra.", "Se monta en el aro."), ["aroDel", "valvulaDel"], F, (32.9, 11, 24.1), pos=RUEDA)
serie(2, "contrapesoD", "Contrapeso de la rueda delantera", "hContrapeso", S, ("Pieza pequeña de metal.", "Equilibra la rueda para que no vibre.", "Va en el aro, donde haga falta."), ["aroDel"], F, args=lambda i: (22.7, -0.9), pos=lambda i: RUEDA, giro=lambda i: (0, 0, (60, 215)[i]))
serie(2, "rodDel", "Rodamiento delantero (6004)", "rodamiento", S, (BOLAS, "Deja girar la rueda casi sin fricción.", "Entra a presión en la maza."), ["mazaDel"], F, args=lambda i: (2.1, 1, 1.2), pos=lambda i: eje((2.7, -3.9)[i]))
pieza("bujeIntD", "Separador interior", "hAnillo", S, (BUJE, "Mantiene la distancia entre los rodamientos.", "Va dentro de la maza."), ["rodDel1"], F, ("acero", 1.3, 1.02, 5.4), pos=eje(-2.7))
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"polvoDel{i}", f"Retén {l} de la rueda (28×42)", "reten", S, (RETEN, "Protege el rodamiento del agua.", "Va en la maza."), [f"rodDel{i}"], F, (2.1, 1.4, 0.4), pos=eje(4.1 if s > 0 else -4.5), tipo="polvoDel", cantidad=2)
    pieza(f"bujeDel{i}", f"Separador {l} del eje", "hAnillo", S, (BUJE, "Separa la rueda de la horquilla.", "Va en el eje."), [f"polvoDel{i}"], F, ("aceroPulido", 1.38, 1.02, 4.1), pos=eje(4.2 if s > 0 else -8.3), tipo="bujeDel", cantidad=2)
    pieza(f"discoDel{i}", f"Disco delantero {l} de 310 mm", "atDisco", "Freno delantero", ("Pista flotante de acero con orilla ondulada, sobre un centro de aluminio.", "Las pastillas lo aprietan para detener la rueda.", f"Se atornilla al lado {l} de la maza."), ["mazaDel"], F, ("del",), pos=eje(s * 6), giro=(0, 0 if s > 0 else 180, 0), sujeta="6 pernos con traba")
pieza("anilloAbsD", "Anillo del sensor delantero", "hAnilloAbs", "Freno delantero", ("Disco ranurado de acero.", "Sus ranuras pasan frente al sensor para medir la velocidad.", "Va junto al disco derecho."), ["discoDel1"], EF, (4.4, 6.1), pos=RUEDA, sujeta="3 pernos")
pieza("ejeDel", "Eje delantero", "hEje", S, ("Tubo grueso de acero.", "Es el centro donde gira la rueda.", "Atraviesa las dos barras y la maza."), ["mazaDel", "bujeDel1", "bujeDel2", "barra1", "barra2"], F, (25.6, 0.98, 1.7), pos=eje(0))
pieza("tuercaDel", "Tuerca del eje delantero", "hTuercaRueda", S, ("Tuerca de acero.", "Fija la rueda.", "Va en la punta izquierda del eje."), ["ejeDel"], F, (1.5, 0.98, 0.9), pos=eje(-12.5))

# ---------- Mordazas radiales ----------
S = "Freno delantero"
A, B = 90, (-7.8, 37)
for i, (s, l, lf) in enumerate(LADOS, 1):
    def m(x, y, z):
        a = radians(A)
        return (round(B[0] + x * cos(a) - y * sin(a), 3), round(B[1] + x * sin(a) + y * cos(a), 3), round(s * 6 + z, 3))
    O, GM = m(0, 0, 0), (0, 0, A)
    for k, x in enumerate((-5.2, 5.2), 1):
        n = 2 * i - 2 + k
        pieza(f"separaMord{n}", f"Separador de la mordaza {n}", "atSeparadorMordaza", S, (BUJE, "Da la distancia exacta entre la mordaza y la horquilla.", "Va en los pernos de la mordaza."), [f"barra{i}"], F, (), DIR, m(x, 0.1, 0), GM, tipo="separaMord", cantidad=4)
    for k, q in enumerate((1, -1)):
        pieza(f"pastillaD{2 * i - 1 + k}", f"Pastilla delantera {2 * i - 1 + k}", "atPastillaDel", S, ("Placa con material de fricción.", "Roza el disco para detener la rueda. Se cambia al gastarse.", "Va dentro de la mordaza."), [f"discoDel{i}"], F, (q,), DIR, O, GM, tipo=f"pastillaD{q}", cantidad=2)
    for k, (x, y, q) in enumerate(((-2, 0.1, 1), (2, 0.1, 1), (-2, 0.1, -1), (2, 0.1, -1))):
        n, g, ch = 4 * i - 3 + k, (0, 0 if q > 0 else 180, 0), k % 2
        pieza(f"pistonD{n}", f"Pistón {'B' if ch else 'A'} de la mordaza ({n})", "atPistonDel", S, ("Vaso de aluminio.", "El líquido lo empuja y él empuja la pastilla.", "Van cuatro en cada mordaza, dos por lado."), [f"pastillaD{2 * i - 1 + (0 if q > 0 else 1)}"], F, (bool(ch),), DIR, m(x, y, q * 1.12), g, tipo=f"pistonD{ch}", cantidad=4)
        pieza(f"selloD{n}", f"Juego de sellos del pistón {n}", "hSello", S, ("Aro de hule. Cada pistón lleva uno de presión y uno contra el polvo.", "Evita la fuga de líquido y regresa el pistón.", "Va en las ranuras de la mordaza."), [f"pistonD{n}"], F, (1.4 if ch else 1.52, 0.15), DIR, m(x, y, q * 2), tipo=f"selloD{ch}", cantidad=8)
    pieza(f"resortePD{i}", f"Resorte de las pastillas {l}", "hResortePastilla", S, ("Lámina doblada.", "Evita que las pastillas suenen.", "Va dentro de la mordaza."), [f"pastillaD{2 * i}"], F, (5.6,), DIR, m(0, 1.9, 0), GM, tipo="resortePD", cantidad=2)
    pieza(f"oringMordD{i}", f"Sello de unión de la mordaza {l}", "anilloO", S, (ORING, "Pasa el líquido de una mitad a la otra sin fugas.", "Va dentro de la mordaza."), [f"resortePD{i}"], F, (0.4, 0.09), DIR, m(4, 2.4, 0), (90, 0, 0), tipo="oringMordD", cantidad=2)
    pieza(f"mordazaD{i}", f"Mordaza delantera {'derecha' if s > 0 else 'izquierda'}", "atMordazaDel", S, ("Pinza de aluminio con cuatro pistones, de montaje radial.", "Aprieta las pastillas contra el disco con fuerza pareja.", f"Se atornilla a la barra {'derecha' if s > 0 else 'izquierda'}."), [f"barra{i}", f"resortePD{i}", f"oringMordD{i}", f"separaMord{2 * i}"], F, (s,), DIR, O, GM, sujeta="2 pernos",
          tapa=[*[f"pistonD{n}" for n in range(4 * i - 3, 4 * i + 1)], *[f"selloD{n}" for n in range(4 * i - 3, 4 * i + 1)], f"oringMordD{i}", f"resortePD{i}"])
    pieza(f"pasadorPD{i}", f"Pasador de las pastillas {l}", "hPerno", S, ("Barra de acero con rosca.", "Cuelga las pastillas.", "Atraviesa la mordaza."), [f"mordazaD{i}"], F, (7.6, 0.22), DIR, m(0, 2.1, 0), (0, 0 if s > 0 else 180, 0), tipo="pasadorPD", cantidad=2)
    pieza(f"purgadorD{i}", f"Purgador {l}", "hPurgador", S, ("Tornillo hueco.", "Se abre para sacar el aire del líquido.", "Va en lo alto de la mordaza."), [f"mordazaD{i}"], F, (), DIR, m(4.4, 3.4, s * 2.4), GM, tipo="purgadorD", cantidad=2)
    pieza(f"tapaPurD{i}", f"Tapón del purgador {l}", "hTaponPurga", S, ("Capucha de hule.", "No deja entrar suciedad.", "Cubre el purgador."), [f"purgadorD{i}"], F, (), DIR, m(4.4, 5, s * 2.4), GM, tipo="tapaPurD", cantidad=2)
pieza("sensorRuedaD", "Sensor de velocidad delantero", "hSensorRueda", S, ("Sensor magnético.", "Le dice al ABS y al control de tracción a qué velocidad gira la rueda.", "Va en la barra derecha, frente al anillo ranurado."), ["barra1", "anilloAbsD"], EF, pos=(72, 35.2, 7.2), giro=(0, 0, 118), sujeta="1 perno")
P1, P2, P3 = d(-0.6, 126.4, 26), d(-11.6, 39.6, 8.4), d(-11.6, 39.6, -8.4)
MA = d(-4, 96, 0)
cable("mangFrenoA", "Manguera A del freno delantero", "manguera", S, [P1, d(4, 125, 21), d(9, 118, 14), d(8.4, 106, 8), d(2, 98, 3), (24, 94, 1.6)], ("Manguera reforzada.", "Lleva la presión de la bomba al módulo ABS.", "Baja del manubrio al chasis."), ["bombaDel", "modulador", "cuadro"], F, rollo=(12, 1.8, 11))
cable("mangFrenoD", "Manguera D del freno delantero", "manguera", S, [(24, 94, -1.6), d(-1.4, 95, -1), d(-3.4, 86, 0), d(-3, 72, 2), d(-5, 60, 7), d(-8, 50, 9.4), P2, None, d(-3, 72, 2), d(-5, 60, -5), d(-8, 50, -9), P3], ("Manguera reforzada que se divide en dos.", "Lleva la presión del módulo ABS a las dos mordazas.", "Baja por detrás de la horquilla."), ["modulador", "mordazaD1", "mordazaD2", "cuadro"], F, rollo=(14, 2, 11))
serie(3, "pernoHuecoD", "Perno hueco del freno delantero", "hPerno", S, ("Perno con un agujero por dentro.", "Une la manguera y deja pasar el líquido.", "Va en la bomba y en cada mordaza."), ["mangFrenoA", "mangFrenoD"], F, args=lambda i: (1.8, 0.38), pos=lambda i: (P1, P2, P3)[i], giro=lambda i: (0, (180, 0, 180)[i], 0))
serie(6, "cobreD", "Arandela de cobre del freno delantero", "arandela", S, ("Aro de cobre.", "Sella la unión de la manguera.", "Va a cada lado del conector."), ["mangFrenoA", "mangFrenoD"], F, args=lambda i: (0.72, 0.4, 0.12, "cobre"), pos=lambda i: (*(P1, P2, P3)[i // 2][:2], round((P1, P2, P3)[i // 2][2] - 0.35 + 0.7 * (i % 2), 2)))
pieza("grapaMangD", "Grapa de la manguera", "hGrapaCable", S, ("Grapa de acero.", "Guía la manguera.", "Va en la tija inferior."), ["tijaInf"], F, (), DIR, (-3.6, 96.4, 1), giro=(0, 0, 90), sujeta="1 perno")

# ---------- Guardabarros delantero ----------
S = "Guardabarros delantero"
pieza("guardaInt", "Guardabarros interior", "atGuardaInterior", S, ("Lámina de plástico negro.", "Detiene el agua y el lodo antes del radiador.", "Va detrás de la rueda, entre las barras."), ["barra1", "barra2"], F, sujeta="4 pernos")
serie(4, "collarGuarda", "Buje A del guardabarros", "hAnillo", S, (BUJE, "Impide que el perno aplaste el plástico.", "Va en cada perno."), ["guardaInt"], F, args=lambda i: ("zinc", 0.6, 0.36, 0.7), marco=DIR, pos=lambda i: (0.2, (48.6, 55)[i % 2], (7.8, -8.5)[i // 2]))
serie(2, "collarGuardaB", "Buje B del guardabarros", "hAnillo", S, (BUJE, "Impide que el perno aplaste el plástico.", "Va en el centro del guardabarros."), ["guardaInt"], F, args=lambda i: ("zinc", 0.7, 0.36, 0.6, "y"), pos=lambda i: (*foto(69, 74.2), (3.4, -3.4)[i]))
pieza("guardaDel", "Guardabarros delantero", "atGuardaDelantero", S, ("Lámina de plástico del color de la moto, terminada en punta.", "Evita que la rueda lance agua y lodo.", "Va encima de la rueda delantera."), ["guardaInt"], F, sujeta="4 pernos allen")
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"guardaCos{i}", f"Costado {l} del guardabarros", "atGuardaCostado", S, ("Panel de plástico.", "Cubre la horquilla hasta el eje.", f"Va del lado {l}."), ["guardaDel", f"barra{i}"], F, (s,), sujeta="2 pernos")
    pieza(f"reflectorD{i}", f"Reflector delantero {l}", "atReflector", S, ("Plástico ámbar.", "Devuelve la luz de otros carros.", "Va en el costado de la horquilla."), [f"guardaCos{i}"], F, (4.4, 2), pos=(*foto(66.6, 58.6), s * 13.1), giro=(0, 0 if s > 0 else 180, 0), tipo="reflectorD", cantidad=2)

# ---------- Frente ----------
S = "Faros"
pieza("soporteFrente", "Soporte del carenado", "atSoporteFrente", S, ("Estructura de tubo de acero.", "Sostiene los faros, la pantalla, el parabrisas y el carenado.", "Se atornilla delante del tubo de dirección."), ["cuadro"], EF, sujeta="4 pernos")
HF = [(*foto(52, 103), z) for z in (7.4, -7.4)] + [(*foto(51, 110.6), z) for z in (7, -7)]
serie(4, "huleFaro", "Hule del faro", "hAnillo", S, (HULE, "Quita la vibración para que la luz no tiemble.", "Va en los puntos de fijación."), ["soporteFrente"], EF, args=lambda i: ("hule", 0.9, 0.5, 0.8), pos=lambda i: (HF[i][0], HF[i][1], HF[i][2] - 0.4))
serie(4, "collarFaro", "Buje del faro", "hAnillo", S, (BUJE, "Impide aplastar el hule.", "Va dentro del hule."), ["huleFaro1", "huleFaro2", "huleFaro3", "huleFaro4"], EF, args=lambda i: ("zinc", 0.48, 0.3, 1), pos=lambda i: (HF[i][0], HF[i][1], HF[i][2] - 0.5))
pieza("cajaFaro", "Carcasa de los faros", "atFaro", S, ("Caja de plástico negro.", "Protege los LED y sus circuitos.", "Va en el soporte del carenado."), ["huleFaro1", "huleFaro2", "huleFaro3", "huleFaro4"], EF, ("caja",), sujeta="4 pernos")
pieza("faro", "Faros LED dobles", "atFaro", S, ("Dos ópticas LED con luz de día.", "Alumbran el camino. La luz de día baja sola cuando oscurece.", "Van al frente de la moto."), ["cajaFaro"], EF, ("optica",))
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"luzCurva{i}", f"Luz de curva {'derecha' if s > 0 else 'izquierda'}", "atLuzCurva", S, ("Tres LED que encienden por etapas.", "Alumbran hacia adentro de la curva según la inclinación y la velocidad.", "Va debajo de los faros."), ["cajaFaro"], EF, (s,), sujeta="2 tornillos")
pieza("sensorAmb", "Sensor de temperatura ambiente", "hSensorTemp", S, ("Sensor pequeño.", "Da la temperatura exterior a la pantalla.", "Va debajo de los faros."), ["cajaFaro"], EF, pos=foto(57, 98.6, 0))
S = "Pantalla"
pieza("soporteTft", "Soporte de la pantalla", "atPantalla", S, ("Placa de acero.", "Sostiene la pantalla y el tablero.", "Va en el soporte del carenado."), ["soporteFrente"], EF, ("soporte",), sujeta="4 pernos")
PT = foto(43.4, 128)


def tab(x, y, z):
    a = radians(62)
    return (round(PT[0] + x * cos(a) - y * sin(a), 2), round(PT[1] + x * sin(a) + y * cos(a), 2), z)


HT = [(4, -2.2, 6), (4, -2.2, -6), (-4, -2.2, 6), (-4, -2.2, -6), (-8, -2.2, 4), (-8, -2.2, -4), (0, -2.2, 0)]
serie(7, "huleTft", "Hule de la pantalla", "hAnillo", S, (HULE, "Quita la vibración para leer bien.", "Va entre la pantalla y su soporte."), ["soporteTft"], EF, args=lambda i: ("hule", 0.7, 0.32, 0.8, "y"), pos=lambda i: tab(*HT[i]), giro=lambda i: (0, 0, 62))
pieza("tft", "Pantalla táctil TFT de 6.5 pulgadas", "atPantalla", S, ("Pantalla a color que se maneja con el dedo, aun con guantes.", "Muestra velocidad, modos de manejo y mapas del teléfono con Apple CarPlay y Android Auto.", "Va delante del manubrio."), ["huleTft1", "huleTft2"], EF, ("tft",), sujeta="3 pernos")
pieza("laminaTft", "Lámina protectora de la pantalla", "atPantalla", S, ("Lámina transparente.", "Evita rayones y reflejos.", "Va sobre la pantalla."), ["tft"], EF, ("lamina",))
pieza("tablero", "Tablero de datos", "atPantalla", S, ("Pantalla sencilla de cristal líquido.", "Muestra siempre la velocidad, la marcha y los avisos.", "Va debajo de la pantalla táctil."), ["soporteTft"], EF, ("info",), sujeta="2 tornillos")
S = "Carenado delantero"
PI = [foto(53.4, 126, 8.6), foto(53.4, 126, -8.6)]
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"panelInt{i}", f"Panel interior {l}", "atPanelInterior", S, ("Panel de plástico negro.", "Tapa los cables y guía el aire.", "Va por dentro del carenado."), ["soporteFrente"], F, (s,), sujeta="2 clips")
    pieza(f"frenteLat{i}", f"Carenado delantero {l}", "atFrenteLateral", S, ("Panel de plástico pintado.", "Corta el viento y rodea los faros.", f"Va al frente, del lado {l}."), ["soporteFrente", "faro", f"panelInt{i}"], F, (s,), sujeta="3 pernos y 2 clips")
    pieza(f"calcaFrente{i}", f"Gráficos del carenado delantero {l}", "atCalcaFrente", "Calcomanías", ("Franjas adhesivas.", "Dan los colores de la versión.", "Van en el carenado."), [f"frenteLat{i}"], F, (s,))
    pieza(f"tomaAire{i}", f"Toma de aire {l}", "atTomaAire", S, ("Boca de plástico negro.", "Deja entrar el aire al filtro de ese lado.", "Va arriba del panel lateral."), [f"frenteLat{i}"], F, (s,), sujeta="2 tornillos")
pieza("frenteCentral", "Panel central del frente", "atFrenteCentral", S, ("Panel pintado.", "Une los dos lados entre los faros.", "Va en la nariz de la moto."), ["frenteLat1", "frenteLat2"], F, sujeta="4 clips")
pieza("frenteBajo", "Panel inferior del frente", "atFrenteBajo", S, ("Panel de plástico negro.", "Cierra el carenado por debajo.", "Va debajo de los faros."), ["frenteLat1", "frenteLat2"], F, sujeta="3 clips")
CLI = [foto(58, 98, 12), foto(58, 98, -12), foto(48, 118, 18.4), foto(48, 118, -18.4), foto(62, 113, 9.6), foto(62, 113, -9.6), foto(62, 96.4, 6), foto(62, 96.4, -6), foto(65, 99, 0)]
serie(9, "clipFrente", "Clip del carenado", "hGrapa2", S, (CLIP, "Une los paneles sin tornillos.", "Va en las orillas de los paneles."), ["frenteLat1", "frenteLat2"], F, args=lambda i: (0.4,), pos=lambda i: CLI[i])
S = "Parabrisas"
pieza("marcoVidrio", "Riel del parabrisas", "atMarcoParabrisas", S, ("Pieza de plástico negro con el nombre Honda.", "Permite subir y bajar el parabrisas en cinco posiciones.", "Va al frente, arriba de los faros."), ["frenteCentral", "soporteFrente"], F, sujeta="4 pernos")
for i, (s, l, lf) in enumerate(LADOS, 1):
    pieza(f"soporteVidrio{i}", f"Brazo {l} del parabrisas", "atSoporteParabrisas", S, ("Brazo de plástico con seguro.", "Se suelta con la mano para mover el parabrisas.", "Va detrás del vidrio."), ["soporteFrente"], F, (s,), sujeta="2 pernos")
pieza("parabrisas", "Parabrisas alto", "atParabrisas", S, ("Lámina transparente de policarbonato.", "Desvía el viento del pecho y del casco.", "Va arriba de los faros."), ["marcoVidrio", "soporteVidrio1", "soporteVidrio2"], F)
serie(4, "pernoVidrio", "Perno del parabrisas con arandela", "atPernoVidrio", S, ("Perno con arandela de plástico y hule.", "Sujeta el vidrio sin rajarlo.", "Va en las cuatro esquinas."), ["parabrisas"], F, args=lambda i: (i,))
pieza("visera", "Visera de la pantalla", "atVisera", S, ("Pieza de plástico.", "Quita el reflejo del sol en la pantalla.", "Va arriba de la pantalla."), ["soporteVidrio1", "soporteVidrio2", "tft"], F, sujeta="2 clips")
S = "Llave"
pieza("swicheEnc", "Interruptor de encendido", "atSwicheEncendido", S, ("Cerradura eléctrica con antirrobo HISS.", "Conecta la electricidad y traba la dirección.", "Va delante de la tija superior."), ["tijaSup"], EF, (), DIR, (7.6, 119.6, 0), sujeta="2 pernos de seguridad")
pieza("selloEnc", "Sello del interruptor", "hAnillo", S, (HULE, "No deja entrar agua.", "Rodea la cerradura."), ["swicheEnc"], F, ("hule", 2.3, 2.12, 0.4, "y"), DIR, (7.6, 120.4, 0))
pieza("llaves", "Llaves (2)", "hLlaves", S, ("Dos llaves con chip; aquí se dibuja una.", "Encienden la moto y abren el tanque y el asiento.", "Entra en el interruptor de encendido."), ["swicheEnc"], F, (), DIR, (7.6, 121, 0), giro=(0, 90, 0))
cable("cableFE", "Cable del freno de estacionamiento", "control", "Freno de estacionamiento", [d(-2.4, 129.6, -28), d(4, 128, -20), d(8, 118, -11), d(5.6, 104, -7), (26, 97, -13), (4, 91, -14.6), (-14, 78, -15), (-26, 60, -15), (-40, 47, -10.4), (-62, 42, 8), (-84, 47, 11)], ("Cable de acero con funda.", "Jala la mordaza de estacionamiento.", "Va del manubrio a la rueda trasera."), ["ajusteFE", "cuadro"], ("frontal", "trasera"))
