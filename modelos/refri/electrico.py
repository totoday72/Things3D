"""Luces, interruptores, arneses y cordon de corriente."""
from ._refri import ATRAS, cable, pieza

E = "electrico"
S = "Interior del refrigerador"
pieza("ledRefri", "Luz LED del refrigerador", "rfModuloLed", S, ("Módulo con luces LED.", "Ilumina los alimentos al abrir la puerta.", "Va en el techo del refrigerador."), ["interiorRefri"], E, args=(7,), pos=(17, 169.3, 6), numero=7)
pieza("lente", "Lente de la luz", "rfLente", S, ("Cubierta transparente con estrías.", "Reparte la luz y protege el módulo.", "Se encaja debajo del módulo LED."), ["ledRefri"], E, pos=(17, 168.4, 6), tapa=["ledRefri"], numero=2)
SW = ("Interruptor de balancín.", "Enciende la luz al abrir la puerta y detiene el ventilador.", "Va en el techo, cerca del frente.")
pieza("interruptorRefri", "Interruptor de la puerta del refrigerador", "rfInterruptor", S, SW, ["interiorRefri"], E, pos=(-1.6, 169.2, 31), tipo="interruptor", cantidad=2, numero=8)
pieza("interruptorCong", "Interruptor de la puerta del congelador", "rfInterruptor", "Interior del congelador", ("Interruptor de balancín.", "Enciende la luz del congelador y evita que caiga hielo con la puerta abierta.", "Va en el techo, cerca del frente."), ["interiorCong"], (E, "hielo"), pos=(-12.6, 169.2, 31), tipo="interruptor", cantidad=2, numero=4)
S = "Unidad"
V = {"mira": ATRAS}
cable("arnesUnidad", "Arnés de la unidad", "arnesFino", S, [(-37, 13.4, -30.6), (-34, 10.8, -33.4), (-10, 10.8, -34.2), (8, 9.4, -34.2), (15, 9.6, -33), (15.4, 13.6, -26), None, (4, 9.4, -34.2), (8.6, 12, -28), (7.4, 14.6, -22.6), None, (15, 9.6, -33), (30, 9.6, -34.4), (38, 11, -34.6), (39, 18.4, -29)], ("Grupo de cables con ramales.", "Conecta el control con el compresor, el ventilador y la válvula de agua.", "Corre por la base de la unidad."), ["tarjeta", "arranque", "motorVent"], (E, "frio"), numero=39, **V)
cable("arnesPrincipal", "Arnés del gabinete", "arnes", S, [(-38, 23.4, -30.6), (-39, 27.6, -34), (-41, 34, -36.6), (-41.6, 80, -36.6), (-41.6, 150, -36.6), (-42, 171, -36.6), (-42.6, 175.6, -33), (-43, 175.6, 0), (-43.8, 175.8, 36), None, (-41.6, 76, -36.6), (-39, 78, -34), (-37.6, 78, -29), (-31, 80, -28), (-26.4, 84.2, -29), None, (-41.6, 164, -36.6), (-14, 168, -36.6), (4, 171.6, -36), (10, 171.4, -20), (13, 170.2, 5), None, (-41.6, 150, -36.6), (-38.6, 158, -34), (-36, 160, -30.6)], ("Haz principal de cables con ramales.", "Lleva energía y señales a las luces, sensores, ventilador, fábrica de hielo y puerta.", "Sube por la espalda del refrigerador y pasa por la bisagra superior izquierda."), ["tarjeta", "gabinete"], (E, "frio"), **V)
cable("cordon", "Cordón de corriente", "cordon", S, [(-34, 13, -31), (-33, 10.4, -34), (-34, 9, -38), (-44, 10, -42), (-54, 18, -46), (-58, 28, -48)], ("Cable con enchufe de tres patas.", "Conecta el refrigerador al tomacorriente de 115 V con tierra.", "Sale por abajo y atrás."), ["tarjeta"], (E, "frio"), **V)
