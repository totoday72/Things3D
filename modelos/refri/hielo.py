"""Fabrica de hielo, recipiente con triturador y su motor."""
from ._refri import cable, pieza, varias

H, E = "hielo", "electrico"
S = "Motor y recipiente de hielo"
pieza("soporteMotor", "Soporte del motor", "rfSoporteMotor", S, ("Placa de acero.", "Sostiene el motor del dispensador.", "Se atornilla arriba, en el fondo del congelador."), ["interiorCong"], H, pos=(-25, 146, -30.6), sujeta="4 tornillos", numero=1)
pieza("motorHielo", "Motor del dispensador de hielo", "rfMotorHielo", S, ("Motor con caja de engranajes.", "Gira el sinfín que empuja el hielo hacia la puerta.", "Va en el fondo, detrás del recipiente."), ["soporteMotor"], (H, E), pos=(-25, 146, -24.6), numero=2)
pieza("acopleMotor", "Acople del motor", "rfAcople", S, ("Pieza con dos aspas.", "Pasa el giro del motor al recipiente.", "Va en el eje del motor."), ["motorHielo"], H, args=(True,), pos=(-25, 146, -18.4), numero=8)
pieza("solenoide", "Solenoide de cubos o triturado", "rfSolenoide", S, ("Bobina con un émbolo.", "Al pedir hielo en cubos mueve una varilla que evita que se triture.", "Va junto al motor."), ["interiorCong"], (H, E), pos=(-37.4, 143, -26), numero=3)
varias("corredera", "Guía del recipiente", "rfCorrederaHielo", "Interior del congelador", ("Riel de plástico.", "El recipiente se desliza sobre ella.", "Va en cada pared del congelador."), ["interiorCong"], H, pos=[(-40, 142.3, 1), (-10, 142.3, 1)], giro=[(0, 180, 0), (0, 0, 0)], numero=13)
pieza("ledCong", "Luz LED del congelador", "rfModuloLed", S, ("Módulo con luces LED.", "Ilumina el congelador al abrir la puerta.", "Va en el techo del congelador."), ["interiorCong"], (H, E), pos=(-17, 169.3, 14), numero=4)

S = "Fábrica de hielo"
X = -35.6
pieza("soporteFabrica", "Soporte de la fábrica de hielo", "rfSoporteFabrica", S, ("Caja de plástico con brazo.", "Sostiene el molde y guarda el módulo de control.", "Se cuelga de la pared izquierda del congelador."), ["interiorCong"], H, pos=(X, 162.8, 11.6), sujeta="2 tornillos")
pieza("molde", "Molde con calentador", "rfMolde", S, ("Molde de aluminio con ocho cavidades de media luna y una resistencia por debajo.", "Congela el agua. Luego se calienta un momento para soltar los cubos.", "Va detrás del soporte."), ["soporteFabrica"], (H, E), pos=(X, 162.6, 0.8))
pieza("termostatoHielo", "Termostato de la fábrica", "rfTermostato", S, ("Interruptor sensible al frío.", "Inicia el ciclo cuando el molde llega a unos -8 °C.", "Se pega al frente del molde."), ["molde"], (H, E), pos=(X, 160.6, 10.6))
varias("retenTermostato", "Retén del termostato", "rfRetenTermostato", S, ("Grapa de acero.", "Aprieta el termostato contra el molde.", "Va a cada lado del termostato."), ["termostatoHielo"], H, pos=[(X + 1.3, 160.6, 11), (X - 1.3, 160.6, 11)], giro=[(0, 0, 0), (0, 0, 180)])
pieza("vaso", "Vaso de llenado y cojinete", "rfVaso", S, ("Vasito de plástico.", "Recibe el agua del tubo, la guía al molde y sostiene el eje expulsor.", "Va en el extremo trasero del molde."), ["molde"], H, pos=(X, 163.6, -11.4))
pieza("expulsor", "Expulsor", "rfExpulsor", S, ("Eje con ocho dedos.", "Gira y empuja los cubos fuera del molde.", "Va sobre el molde, entre el vaso y el módulo."), ["molde", "vaso"], H, pos=(X, 164.9, 0.8))
pieza("peine", "Peine guía", "rfPeine", S, ("Tira con dedos de plástico.", "Deja pasar los cubos y evita que regresen al molde.", "Va en el borde derecho del molde."), ["molde"], H, pos=(X + 2.4, 164, 0.8))
pieza("modulo", "Módulo con motor", "rfModulo", S, ("Motor pequeño con engranes y contactos.", "Controla el ciclo: congelar, soltar los cubos y volver a llenar.", "Va dentro del soporte, al frente."), ["soporteFabrica", "expulsor"], (H, E), pos=(X, 162.6, 14.4))
pieza("brazoCorte", "Brazo de paro", "rfBrazoCorte", S, ("Alambre de acero.", "Baja al recipiente y toca el hielo: si está lleno, detiene la fábrica. Subido, la apaga.", "Sale del módulo y corre junto al molde."), ["modulo"], H, pos=(X + 2.6, 162, 1))
pieza("tapaFabrica", "Cubierta de la fábrica de hielo", "rfTapaFabrica", S, ("Tapa de plástico blanco.", "Protege el módulo del hielo y la humedad.", "Se encaja al frente."), ["soporteFabrica"], H, pos=(X, 162.8, 17.8), tapa=["modulo"])
cable("arnesFabrica", "Arnés de la fábrica de hielo", "arnesFino", S, [(X + 4, 167.4, 13), (X + 4, 168.4, 8), (X + 3, 168.6, -14), (X + 2, 167, -26), (X + 2, 162, -30)], ("Grupo de cables con conectores.", "Lleva corriente a la fábrica y a su válvula.", "Va de la fábrica a la pared del fondo."), ["molde", "modulo"], (H, E))

S = "Motor y recipiente de hielo"
pieza("recipiente", "Recipiente de hielo", "rfRecipiente", S, ("Cubeta de plástico transparente.", "Guarda los cubos listos para servir.", "Se desliza en las guías, debajo de la fábrica de hielo."), ["corredera1", "corredera2"], H, pos=(-25, 139.6, 1.5), numero=11)
pieza("acopleRecipiente", "Acople del recipiente", "rfAcople", S, ("Pieza con dos aspas.", "Encaja con el acople del motor; al sacar el recipiente se separan solos.", "Va detrás del recipiente."), ["recipiente"], H, args=(False,), pos=(-25, 146, -15.8), giro=(0, 0, 90), numero=33)
pieza("sinfin", "Sinfín", "rfSinfin", S, ("Alambre grueso en forma de espiral.", "Al girar empuja los cubos hacia el frente.", "Va a lo largo del recipiente."), ["recipiente", "acopleRecipiente"], H, pos=(-25, 146, 1.5), numero=21)
pieza("cajaTriturador", "Caja del triturador", "rfCajaTriturador", S, ("Carcasa abierta por abajo.", "Encierra las cuchillas y deja caer el hielo.", "Va al frente del recipiente."), ["recipiente"], H, pos=(-25, 146, 24), numero=29)
pieza("espaciadorCaja", "Espaciador de la caja del triturador", "rfEmpaque", S, ("Marco delgado.", "Ajusta la caja al recipiente.", "Va entre los dos."), ["cajaTriturador"], H, args=(16, 15.4), pos=(-25, 146, 18.6), numero=5)
pieza("ejeTriturador", "Eje de las cuchillas", "rfEjeTriturador", S, ("Barra hexagonal de acero.", "Hace girar las cuchillas junto con el sinfín.", "Continúa el sinfín hacia el frente."), ["sinfin", "cajaTriturador"], H, pos=(-25, 146, 23.6))
pieza("pasadorSinfin", "Pasador del sinfín", "rfPasador", S, ("Pasador de acero.", "Une el sinfín con el eje de las cuchillas.", "Cruza la unión de los dos."), ["sinfin", "ejeTriturador"], H, args=(2.6,), pos=(-25, 146, 16.4), numero=20)
pieza("tambor", "Tambor", "rfTambor", S, ("Anillo con tres paletas.", "Reparte los cubos hacia las cuchillas.", "Va en el eje, justo después del sinfín."), ["ejeTriturador"], H, pos=(-25, 146, 17.6), numero=22)
pieza("bloqueCuchillas", "Bloque de las cuchillas fijas", "rfBloqueCuchillas", S, ("Bloque de plástico con ranuras.", "Mantiene quietas las cuchillas fijas.", "Va en el costado de la caja."), ["cajaTriturador"], H, pos=(-31.6, 145.6, 23.4), numero=19)
CUCHILLA = "Lámina de acero dentada que gira."
UBICA = "Va en el eje, entre las cuchillas fijas."
eje = ["ejeTriturador", "bloqueCuchillas"]
for clave, nombre, dibujo, args, z, giro, info, n in (
        ("sepEscalon", "Espaciador escalonado", "rfSeparador", (0.7,), 20.3, 0, ("Buje de plástico.", "Mantiene la distancia entre el tambor y las cuchillas.", "Va en el eje."), 12),
        ("cuchillaA", "Cuchilla giratoria A", "rfCuchilla", (), 21, 25, (CUCHILLA, "Rompe el hielo contra las cuchillas fijas.", UBICA), 14),
        ("fija1", "Cuchilla fija 1", "rfCuchillaFija", (), 21.7, 0, ("Lámina de acero dentada que no gira.", "Detiene los cubos para que las giratorias los rompan.", "Se sujeta en el bloque de cuchillas."), 18),
        ("cuchillaB", "Cuchilla giratoria B", "rfCuchilla", (), 22.5, 65, (CUCHILLA, "Rompe el hielo contra las cuchillas fijas.", UBICA), 15),
        ("fija2", "Cuchilla fija 2", "rfCuchillaFija", (), 23.3, 0, ("Lámina de acero dentada que no gira.", "Detiene los cubos para que las giratorias los rompan.", "Se sujeta en el bloque de cuchillas."), 18),
        ("cuchillaC", "Cuchilla giratoria C", "rfCuchilla", (), 24.1, 105, (CUCHILLA, "Rompe el hielo contra las cuchillas fijas.", UBICA), 16),
        ("fija3", "Cuchilla fija 3", "rfCuchillaFija", (), 24.9, 0, ("Lámina de acero dentada que no gira.", "Detiene los cubos para que las giratorias los rompan.", "Se sujeta en el bloque de cuchillas."), 18),
        ("sepPlano", "Espaciador plano", "rfSeparador", (0.8,), 25.6, 0, ("Buje de plástico.", "Separa la última cuchilla de la arandela.", "Va en el eje."), 13),
        ("arandela1", "Arandela de la leva superior 1", "rfArandela", (1.5, 0.52), 26.2, 0, ("Arandela de acero.", "Reduce el roce.", "Va en el eje."), 17),
        ("arandela2", "Arandela de la leva superior 2", "rfArandela", (1.5, 0.52), 26.5, 0, ("Arandela de acero.", "Reduce el roce.", "Va en el eje."), 31),
        ("tuercaEje", "Tuerca cojinete", "rfTuerca", (), 27.2, 0, ("Tuerca de latón.", "Aprieta el conjunto y sirve de cojinete.", "Va en la punta del eje."), 24),
        ("anilloReten", "Anillo de retención", "rfAnilloReten", (), 28, 0, ("Seguro de acero.", "Impide que las piezas se salgan del eje.", "Entra en la ranura de la punta."), 32)):
    tipo = {"fija": "cuchillaFija", "aran": "arandelaEje"}.get(clave[:4], clave)
    pieza(clave, nombre, dibujo, S, info, eje, H, args=args, pos=(-25, 146, z), giro=(0, 0, giro), numero=n, tipo=tipo, cantidad={"cuchillaFija": 3, "arandelaEje": 2}.get(tipo, 1))
pieza("deflectorHielo", "Deflector de hielo", "rfDeflectorHielo", S, ("Rampa de plástico.", "Guía el hielo hacia la salida.", "Va debajo de las cuchillas."), ["cajaTriturador"], H, pos=(-25, 140.6, 24), numero=30)
pieza("flotante", "Aleta selectora", "rfFlotante", S, ("Compuerta que mueve la varilla de control.", "Abierta deja caer los cubos enteros; cerrada los obliga a pasar por las cuchillas.", "Va debajo de las cuchillas, a un lado."), ["cajaTriturador"], H, pos=(-21, 139.6, 24.6), giro=(0, 90, 0), numero=23)
pieza("puertaHielo", "Puerta de salida del recipiente", "rfPuertaHielo", S, ("Tapa con bisagra.", "Cierra la salida cuando nadie pide hielo.", "Va en la boca inferior de la caja del triturador."), ["cajaTriturador"], H, pos=(-25, 138.4, 24.4), numero=10)
pieza("brazoControl", "Varilla de control", "rfBrazoControl", S, ("Varilla larga de acero.", "Lleva el movimiento del solenoide a la aleta selectora.", "Corre al lado del recipiente."), ["solenoide", "recipiente"], H, pos=(-39.4, 139.4, 3.6), numero=25)
pieza("resorteRetorno", "Resorte de retorno", "rfResorteRetorno", S, ("Resorte de acero.", "Regresa la varilla a la posición de hielo triturado.", "Une la varilla con el recipiente."), ["brazoControl"], H, pos=(-39.2, 141.8, 22.6), numero=26)
pieza("grapaVarilla", "Grapa de la varilla", "rfGrapaVarilla", S, ("Grapa de plástico.", "Guía la varilla de control.", "Va en el costado del recipiente."), ["brazoControl"], H, pos=(-39.4, 139.4, -6), numero=27)
pieza("cubos", "Cubos de hielo", "rfCubos", S, ("Hielo en forma de media luna, como sale del molde.", "Enfría las bebidas.", "Cae de la fábrica al recipiente."), ["recipiente", "sinfin"], H, pos=(-25, 140.2, 1.5))
pieza("tapaRecipiente", "Frente del recipiente", "rfTapaRecipiente", S, ("Tapa blanca con agarre.", "Cubre el triturador. Se jala de ella para sacar el hielo.", "Va al frente del recipiente."), ["recipiente", "cajaTriturador"], H, pos=(-25, 148.4, 30.6), numero=9)
cable("arnesMotorHielo", "Arnés del dispensador de hielo", "arnesFino", S, [(-28.4, 148, -26.6), (-31, 151, -28), (-36, 155, -30), (-37, 158, -30.4), None, (-31, 151, -28), (-36, 146, -29), (-37.4, 140.6, -25.6)], ("Grupo de cables con conectores.", "Lleva corriente al motor y al solenoide.", "Va del fondo del congelador al motor."), ["motorHielo", "solenoide"], (H, E), numero=6)
