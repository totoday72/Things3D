"""Puertas, anaqueles y dispensador. Todo gira con su puerta."""
from ._refri import ADENTRO, AFUERA, cable, pieza, varias

P, H, A, E = "puertas", "hielo", "agua", "electrico"
S = "Puerta del refrigerador"
R = {"puerta": "refri", "mira": ADENTRO}
pieza("puertaRefri", "Puerta del refrigerador", "rfPuerta", S, ("Hoja de acero con espuma aislante y contrapuerta de plástico.", "Cierra el compartimiento de alimentos frescos.", "Gira sobre las dos bisagras de la derecha."), ["bisagraInf2", "leva2"], P, args=("refri",), numero=1, **R)
BUJE = ("Buje de plástico.", "Deja girar la puerta sin rechinar.", "Entra en el hueco de la bisagra.")
pieza("bujeRefri1", "Buje superior de la puerta del refrigerador", "rfBujePuerta", S, BUJE, ["puertaRefri"], P, pos=(44, 174, 39), giro=(180, 0, 0), numero=6, **R)
pieza("bujeRefri2", "Buje inferior con leva del refrigerador", "rfBujePuerta", S, BUJE, ["puertaRefri"], P, pos=(44, 10.95, 39), numero=8, **R)
pieza("topeRefri", "Tope de la puerta del refrigerador", "rfTope", S, ("Placa de acero.", "Limita cuánto se abre la puerta.", "Se atornilla debajo de la puerta."), ["puertaRefri"], P, pos=(44, 10.8, 39), giro=(0, 180, 0), sujeta="2 tornillos", numero=10, **R)
pieza("empaqueRefri", "Empaque de la puerta del refrigerador", "rfEmpaquePuerta", S, ("Marco de hule con un imán flexible por dentro.", "Sella la puerta y la mantiene cerrada.", "Rodea toda la contrapuerta."), ["puertaRefri"], P, args=("refri",), numero=4, **R)
varias("anaquelRefri", "Anaquel para galones", "rfBalcon", S, ("Recipiente transparente y ajustable.", "Guarda botellas y galones de leche.", "Se cuelga de los pilares de la puerta."), ["puertaRefri"], P, args=[(38.4, 13, 10.6)] * 3, pos=[(18, y, 30.8) for y in (45, 73, 101)], numero=3, **R)
pieza("anaquelFijo", "Anaquel inferior fijo", "rfBalcon", S, ("Recipiente transparente de ancho completo.", "Guarda botellas altas y frascos.", "Va en la parte baja de la puerta."), ["puertaRefri"], P, args=(38.4, 12, 10.6), pos=(18, 16.6, 30.8), numero=3, **R)
pieza("portaLatas", "Portalatas", "rfBalcon", S, ("Recipiente con divisiones.", "Ordena latas y botellas pequeñas.", "Se cuelga de la puerta, sobre los anaqueles."), ["puertaRefri"], P, args=(38.4, 9, 10.6, "latas"), pos=(18, 129, 30.8), numero=14, **R)
pieza("anaquelLacteos", "Compartimiento de lácteos", "rfBalcon", S, ("Anaquel con puerta propia.", "Guarda mantequilla y quesos lejos de los olores.", "Va en la parte alta de la puerta."), ["puertaRefri"], P, args=(38.4, 9, 10.6), pos=(18, 147, 30.8), numero=3, **R)
pieza("puertaLacteos", "Puerta del compartimiento de lácteos", "rfPuertaLacteos", S, ("Tapa transparente con bisagra.", "Protege los lácteos cuando se abre el refrigerador.", "Cubre el compartimiento de lácteos."), ["anaquelLacteos"], P, pos=(18, 154.4, 30.6), numero=2, **R)
AMORT = ("Botón de hule.", "Amortigua el golpe al cerrar.", "Va en la esquina superior de la puerta.")
pieza("golpeRefri", "Amortiguador de la puerta del refrigerador", "rfAmortiguaPuerta", S, AMORT, ["puertaRefri"], P, pos=(-6, 172.8, 36.2), giro=(0, 180, 0), numero=15, **R)
MANIJA = ("Barra vertical de acero.", "Sirve para abrir la puerta.", "Se atornilla al borde de la puerta, junto al centro.")
R["mira"] = AFUERA
pieza("manijaRefri", "Manija del refrigerador", "rfManija", S, MANIJA, ["puertaRefri"], P, pos=(-3.4, 108, 44.9), tipo="manija", cantidad=2, numero=5, **R)
pieza("emblema", "Emblema", "rfEmblema", S, ("Placa metálica.", "Lleva la marca; aquí, la de este programa.", "Va en la parte alta de la puerta."), ["puertaRefri"], P, pos=(5, 163, 45.1), numero=11, **R)

S = "Puerta del congelador"
C = {"puerta": "cong", "mira": ADENTRO}
pieza("puertaCong", "Puerta del congelador", "rfPuerta", S, ("Hoja de acero con espuma aislante y un hueco para el dispensador.", "Cierra el congelador y sirve hielo y agua sin abrirse.", "Gira sobre las dos bisagras de la izquierda."), ["bisagraInf1", "leva1"], (P, H), args=("cong",), numero=1, **C)
pieza("bujeCong1", "Buje superior de la puerta del congelador", "rfBujePuerta", S, BUJE, ["puertaCong"], P, pos=(-44, 174, 39), giro=(180, 0, 0), numero=3, **C)
pieza("bujeCong2", "Buje inferior con leva del congelador", "rfBujePuerta", S, BUJE, ["puertaCong"], P, pos=(-44, 10.95, 39), numero=11, **C)
pieza("topeCong", "Tope de la puerta del congelador", "rfTope", S, ("Placa de acero.", "Limita cuánto se abre la puerta.", "Se atornilla debajo de la puerta."), ["puertaCong"], P, pos=(-44, 10.8, 39), sujeta="2 tornillos", numero=4, **C)
pieza("empaqueCong", "Empaque de la puerta del congelador", "rfEmpaquePuerta", S, ("Marco de hule con un imán flexible por dentro.", "Sella la puerta para que no entre humedad ni se forme escarcha.", "Rodea toda la contrapuerta."), ["puertaCong"], P, args=("cong",), numero=8, **C)
varias("anaquelCong", "Anaquel del congelador", "rfBalcon", S, ("Repisa de ancho completo en la puerta.", "Guarda paquetes pequeños.", "Forma parte del interior de la puerta."), ["puertaCong"], P, args=[(24.2, 12, 9.8)] * 3, pos=[(-25, y, 31.2) for y in (17, 42, 68)], numero=1, **C)
pieza("anaquelCong4", "Anaquel superior del congelador", "rfBalcon", S, ("Repisa parcial en la puerta.", "Aprovecha el espacio sobre el dispensador.", "Va arriba del conducto de hielo."), ["puertaCong"], P, args=(24.2, 7.4, 9.8), pos=(-25, 158.8, 31.2), numero=1, **C)
varias("moldura", "Moldura de anaquel", "rfMoldura", S, ("Barra frontal del anaquel.", "Evita que caigan los paquetes al abrir la puerta.", "Se encaja delante de cada anaquel."), ["puertaCong"], P, args=[(24.4,)] * 3, pos=[(-25, y, 25.8) for y in (24, 49, 75)], numero=9, **C)
pieza("golpeCong", "Amortiguador de la puerta del congelador", "rfAmortiguaPuerta", S, AMORT, ["puertaCong"], P, pos=(-8.4, 172.8, 36.2), giro=(0, 180, 0), numero=12, **C)
C["mira"] = AFUERA
pieza("manijaCong", "Manija del congelador", "rfManija", S, MANIJA, ["puertaCong"], P, pos=(-10.6, 108, 44.9), tipo="manija", cantidad=2, numero=2, **C)

S = "Dispensador"
D = ["puertaCong"]
cable("tuboPuerta", "Tubo de agua de la puerta", "tuboAgua", S, [(-44, 11.6, 39), (-43.4, 18, 40.4), (-42.6, 60, 40.8), (-42, 100, 40.8), (-41, 124, 40.4), (-38.6, 130, 39), (-34.4, 130.2, 37.6)], ("Tubo de plástico dentro de la espuma.", "Sube el agua fría de la bisagra al dispensador.", "Corre por dentro de la puerta."), D, (P, A), **C)
pieza("conducto", "Conducto de hielo", "rfConductoHielo", S, ("Tolva de plástico.", "Lleva el hielo del recipiente al vaso.", "Cruza la puerta, arriba del dispensador."), D, (P, H), pos=(-26.5, 130.2, 32.2), **C)
pieza("carcasaDisp", "Carcasa del dispensador", "rfCarcasaDisp", S, ("Nicho de plástico negro.", "Forma el hueco donde se pone el vaso.", "Entra en la ventana de la puerta del congelador."), D, (P, H), pos=(-26.5, 117, 45), numero=1, **C)
pieza("compuertaHielo", "Compuerta del conducto", "rfCompuerta", S, ("Tapa con sello de hule.", "Se abre solo al servir hielo, para que no entre aire tibio.", "Va en la salida del conducto."), ["conducto", "carcasaDisp"], (P, H), pos=(-26.5, 124.6, 33), **C)
pieza("separadorDisp", "Separador", "rfSeparadorAgua", S, ("Pieza de plástico con guías.", "Mantiene separadas la manguera de agua y la salida de hielo.", "Va en el techo del nicho."), ["carcasaDisp"], (P, H, A), pos=(-26.5, 124.4, 38.8), numero=4, **C)
pieza("boquilla", "Boquilla de agua", "rfBoquilla", S, ("Conector con salida hacia abajo.", "Por aquí sale el agua fría.", "Va arriba del nicho, a la izquierda."), ["carcasaDisp"], (P, H, A), pos=(-33.4, 124.4, 38), numero=3, **C)
pieza("retenManguera", "Retén de la manguera", "rfGrapaVarilla", S, ("Grapa de plástico.", "Sujeta la manguera junto a la boquilla.", "Va detrás del panel."), ["boquilla"], (P, A), pos=(-36, 129.8, 38.4), numero=6, **C)
pieza("paletaAgua", "Paleta de agua", "rfPaleta", S, ("Palanca con un interruptor detrás.", "Al empujarla con el vaso sale agua.", "Va en el fondo del nicho, a la izquierda."), ["carcasaDisp"], (P, H, A, E), args=("agua", "AGUA"), pos=(-31, 113.6, 35.2), **C)
pieza("paletaHielo", "Paleta de hielo", "rfPaleta", S, ("Palanca con un interruptor detrás.", "Al empujarla con el vaso arranca el motor y cae hielo.", "Va en el fondo del nicho, a la derecha."), ["carcasaDisp"], (P, H, E), args=("hielo", "HIELO"), pos=(-22, 113.6, 35.2), **C)
pieza("rejillaGoteo", "Bandeja de goteo", "rfRejillaGoteo", S, ("Rejilla sobre una bandeja pequeña.", "Recoge las gotas. No tiene desagüe: se vacía a mano.", "Va en el piso del nicho."), ["carcasaDisp"], (P, H), pos=(-26.5, 96.9, 39.6), **C)
pieza("ledDisp", "Luz del dispensador", "rfLedDisp", S, ("Luces LED pequeñas.", "Alumbra el vaso y sirve de luz nocturna.", "Va en el techo del nicho."), ["carcasaDisp"], (P, H, E), pos=(-20.4, 125, 41.4), **C)
pieza("panelDisp", "Panel de control del dispensador", "rfPanelDisp", S, ("Tarjeta con botones táctiles y luces.", "Aquí se elige agua, cubos o hielo triturado, la luz, el bloqueo y la temperatura.", "Va arriba del nicho."), ["carcasaDisp"], (P, H, E), pos=(-26.5, 131.5, 44.6), tapa=["retenManguera", "separadorDisp", "conducto"], numero=5, **C)
pieza("marcoDisp", "Marco frontal del dispensador", "rfMarcoDisp", S, ("Marco negro brillante.", "Cubre la unión entre la puerta y el dispensador.", "Se atornilla alrededor del nicho."), ["carcasaDisp"], (P, H), pos=(-26.5, 117, 44.9), numero=7, **C)
cable("arnesPuerta", "Arnés del dispensador", "arnesFino", S, [(-44, 173, 39), (-43, 168, 40.6), (-42.4, 150, 41), (-38.6, 139, 41.2), (-31, 137, 42.2), (-29, 133, 42.8), None, (-31, 137, 42.2), (-22, 137, 42.2), (-20.4, 127, 41.6)], ("Grupo de cables con conectores.", "Une el panel, las paletas y la luz con el control.", "Baja de la bisagra superior al dispensador."), ["panelDisp"], (P, H, E), numero=2, **C)

G = "Gabinete"
varias("bisagraSup", "Bisagra superior", "rfBisagraSup", G, ("Placa de acero con un pasador hacia abajo.", "Sostiene la puerta por arriba. La izquierda deja pasar los cables.", "Se atornilla al techo del gabinete: una por puerta."), ["gabinete"], ("gabinete", P), args=[(-1,), (1,)], pos=[(-44, 174.7, 39), (44, 174.7, 39)], sujeta="3 tornillos cada una", numero=9)
pieza("relleno", "Pieza de relleno frontal", "rfRelleno", G, ("Tapón de plástico.", "Cubre el hueco entre las dos puertas.", "Va abajo, al centro del gabinete."), ["gabinete"], ("gabinete", P), pos=(-7, 9.9, 36), numero=16)
pieza("rejilla", "Rejilla de la base", "rfRejilla", G, ("Panel gris con ranuras.", "Deja entrar aire al compresor y cubre los rodillos.", "Se encaja abajo, al frente."), ["gabinete"], ("gabinete", P), pos=(0, 4.8, 37), tapa=["rodillo1", "rodillo2", "ejeRodillo1", "ejeRodillo2", "tuboBisagra", "unionPuerta"], numero=17)
