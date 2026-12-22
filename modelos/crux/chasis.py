"""Cuadro, suspension trasera, apoyos, tanque, asiento, plasticos, filtro de aire y escape."""
from ._moto import cable, en_motor, pieza, serie

C, CT = "chasis", ("chasis", "trasera")

S = "Cuadro"
pieza("cuadro", "Cuadro (chasis tipo diamante)", "cuadro", S,
      ("Esqueleto de tubos de acero soldados. En el tipo diamante, el motor también forma parte de la estructura.",
       "Sostiene todas las piezas y mantiene alineadas las dos ruedas.",
       "Es la base del armado: todo lo demás se fija a él."), grupos=C)

S = "Suspensión trasera"
pieza("basculante", "Basculante (brazo trasero)", "basculante", S,
      ("Horquilla de acero con dos brazos.", "Sostiene la rueda trasera y la deja subir y bajar 100 mm.",
       "Se articula en el cuadro, detrás del motor."), ["cuadro"], CT)
serie(2, "bujeBasculante", "Buje del basculante", "bujeBasculante", S,
      ("Casquillo de hule y metal.", "Permite que el basculante gire suave y absorbe vibraciones.",
       "Entra en los extremos del tubo del basculante."),
      ["basculante"], CT, pos=lambda i: (-17.2, 31.5, (3.6, -3.6)[i]),
      giro=lambda i: ((0, 0, 0), (0, 180, 0))[i])
pieza("ejePivote", "Eje del basculante", "ejePivote", S,
      ("Perno largo de acero.", "Es la bisagra donde gira el basculante.",
       "Atraviesa el cuadro y el basculante de lado a lado."),
      ["bujeBasculante1", "bujeBasculante2"], CT, pos=(-17.2, 31.5, 0), sujeta="1 tuerca de seguridad y arandelas")
serie(2, "amortiguador", "Amortiguador trasero", "amortiguador", S,
      ("Resorte de acero con un cilindro de aceite por dentro.",
       "Absorbe los golpes del camino y evita que la moto rebote.",
       "Une el basculante con el cuadro, uno a cada lado."),
      ["basculante", "ejePivote"], CT, pos=lambda i: (-57.5, 32.6, (12.6, -12.6)[i]),
      giro=lambda i: (0, 0, -15.63), sujeta="2 pernos con arandela")

S = "Soportes del motor"
MOTOR = ["carterIzq", "carterDer"]
pieza("soporteMotor1", "Soporte delantero del motor", "soporteMotor", "Cuadro",
      ("Par de placas de acero.", "Une el frente del motor con el tubo delantero del cuadro.",
       "Va entre el cuadro y el cárter, adelante."), ["cuadro", *MOTOR], C, (1,),
      sujeta="pernos y tuercas con brida")
pieza("soporteMotor2", "Soporte inferior del motor", "soporteMotor", "Cuadro",
      ("Par de placas de acero.", "Da un segundo punto de apoyo al frente del motor.",
       "Va debajo del soporte delantero."), ["cuadro", *MOTOR], C, (2,),
      sujeta="pernos y tuercas con brida")

S = "Caballetes y reposapiés"
pieza("caballeteCentral", "Caballete central", "caballeteCentral", S,
      ("Base de dos patas de tubo.", "Levanta la moto derecha y deja la rueda trasera en el aire para darle servicio.",
       "Se articula abajo del cuadro."), ["cuadro"], C)
pieza("ejeCaballete", "Eje del caballete central", "ejeCaballete", S,
      ("Varilla de acero con pasadores.", "Es la bisagra del caballete y del pedal de freno.",
       "Atraviesa el cuadro y el caballete."), ["caballeteCentral"], C, sujeta="2 chavetas y 2 arandelas")
pieza("resorteCentral", "Resorte del caballete central", "resorteTension", S,
      ("Resorte de tensión con ganchos.", "Mantiene el caballete recogido mientras se maneja.",
       "Va del caballete al cuadro."), ["ejeCaballete"], C, (11,), pos=(-21, 13.4, -5.4), giro=(0, 0, -22))
pieza("caballeteLateral", "Caballete lateral (pata)", "caballeteLateral", S,
      ("Pata de tubo con una base plana.", "Sostiene la moto inclinada al estacionarla.",
       "Se articula en el lado izquierdo del cuadro. Aquí aparece recogida."),
      ["cuadro"], C, sujeta="1 perno y 1 tuerca")
pieza("resorteLateral", "Resorte del caballete lateral", "resorteTension", S,
      ("Resorte de tensión con una funda.", "Mantiene la pata arriba o abajo, sin puntos intermedios.",
       "Va de la pata al cuadro."), ["caballeteLateral"], C, (9.5, 0.6), pos=(-17.4, 17.6, -10), giro=(0, 0, -68))
pieza("reposapies", "Barra de reposapiés", "reposapies", S,
      ("Tubo de acero que cruza bajo el motor.", "Sostiene los pies del conductor en ambos lados.",
       "Se atornilla por debajo del cárter."), ["cuadro", *MOTOR], C, sujeta="4 pernos con brida")
for i, (s, lado) in enumerate(((1, "derecho"), (-1, "izquierdo")), 1):
    pieza(f"huleReposapies{i}", f"Hule del reposapiés {lado}", "huleReposapies", S,
          ("Funda de hule con estrías.", "Evita que el pie resbale y reduce la vibración.",
           "Se mete en la punta de la barra."), ["reposapies"], C, (s,), cantidad=2)
for i, (s, lado) in enumerate(((1, "derecho"), (-1, "izquierdo")), 1):
    pieza(f"refuerzoPie{i}", f"Refuerzo {lado}", "refuerzoPie", S,
          ("Placa pequeña de acero.", "Reparte la carga del soporte lateral sobre el cuadro.",
           "Va entre el cuadro y el protector del reposapiés."), ["cuadro"], C, (s,))
    pieza(f"protectorPie{i}", f"Protector y reposapiés trasero {lado}", "protectorPie", S,
          ("Armazón de tubo negro.",
           "Da apoyo a los pies del acompañante y los aleja de la rueda y del escape.",
           "Se atornilla al cuadro, detrás del conductor."), [f"refuerzoPie{i}"], C, (s,),
          sujeta="2 pernos con brida y 2 arandelas")
pieza("pedalFreno", "Pedal de freno", "pedalFreno", S,
      ("Palanca de acero con una pisadera estriada.", "Con el pie derecho acciona el freno trasero.",
       "Gira en el eje del caballete central, del lado derecho."), ["ejeCaballete"], C)
pieza("resortePedal", "Resorte del pedal de freno", "resorteTorsion", S,
      ("Resorte de torsión.", "Regresa el pedal a su posición al soltarlo.",
       "Se enrolla en el buje del pedal."), ["pedalFreno"], C, pos=(-16.6, 22.4, 13))
pieza("varillaFreno", "Varilla del freno trasero", "varillaFreno", S,
      ("Varilla larga con rosca en la punta.", "Lleva el movimiento del pedal hasta el freno trasero.",
       "Va del pedal al brazo del freno, por el lado derecho."),
      ["pedalFreno", "platoFrenoTras"], ("chasis", "trasera"), sujeta="1 chaveta y 1 arandela")
pieza("resorteVarilla", "Resorte de la varilla", "resorteVarilla", S,
      ("Resorte de compresión.", "Separa el brazo del freno cuando se suelta el pedal.",
       "Va en la punta de la varilla."), ["varillaFreno"], ("chasis", "trasera"), pos=(-60.9, 18.8, 8.7), giro=(0, 14, 0))
pieza("perillaFreno", "Pasador y tuerca de ajuste", "perilla", S,
      ("Tuerca con un pasador cilíndrico.", "Regula el juego del pedal, que debe ser de 20 a 30 mm.",
       "Va al final de la varilla, detrás del brazo del freno."),
      ["resorteVarilla"], ("chasis", "trasera"), pos=(-65.2, 18.8, 7.7))

S = "Cubrecadena"
for i, lado, info in ((1, "superior", "arriba"), (2, "inferior", "abajo")):
    pieza(f"cubrecadena{i}", f"Cubrecadena {lado}", "cubrecadena", "Suspensión trasera",
          ("Guarda de plástico negro.", "Cubre la cadena para que no atrape la ropa ni salpique grasa.",
           f"Se atornilla al basculante, por {info} de la cadena."),
          ["basculante", "ejePivote"], CT, (i,), sujeta="2 pernos con brida")

# ---------- Filtro de aire ----------
S = "Admisión"
CAJA = (-24, 52.5, 3)
pieza("filtroCaja", "Caja del filtro de aire", "filtroCaja", S,
      ("Caja de plástico con tubo de drenaje.", "Guarda el filtro y calma el aire que aspira el motor.",
       "Va en el centro del cuadro, detrás del carburador."), ["cuadro"], C, pos=CAJA, sujeta="2 pernos con brida")
pieza("filtroUnion", "Unión del filtro de aire", "filtroUnion", S,
      ("Tubo flexible de hule con abrazadera.", "Conecta la caja del filtro con el carburador.",
       "Va entre los dos."), ["filtroCaja"], C, pos=(-17.2, 53.5, 0))
pieza("filtroElemento", "Elemento del filtro de aire", "filtroElemento", S,
      ("Cartucho de papel plegado.", "Atrapa el polvo antes de que llegue al motor. Se cambia en el servicio.",
       "Entra en la caja, del lado derecho."), ["filtroCaja"], C, pos=CAJA)
pieza("filtroSello", "Sello de la caja del filtro", "bandaHule", S,
      ("Banda de hule.", "Impide que entre polvo por la orilla de la tapa.",
       "Va entre la caja y su tapa."), ["filtroElemento"], C, (10.4, 12.2), pos=(-24, 52.5, 6.6))
pieza("filtroTapa", "Tapa del filtro de aire", "filtroTapa", S,
      ("Cubierta de plástico.", "Cierra la caja y permite cambiar el filtro.",
       "Se atornilla del lado derecho de la caja."), ["filtroSello"], C, pos=(-24, 52.5, 3.4),
      sujeta="4 tornillos", tapa=["filtroElemento", "filtroSello"])

# ---------- Escape ----------
S = "Escape"
pieza("juntaEscape", "Empaque del escape", "juntaEscape", S,
      ("Aro de cobre y fibra.", "Sella la unión para que no se escapen los gases.",
       "Va entre la culata y el tubo de escape."), ["cuadro", "culata"], C, marco="cil", pos=(6.75, 16.3, 0), giro=(0, 90, 0))
pieza("escape", "Escape (tubo y silenciador)", "escape", S,
      ("Tubo de acero negro que termina en el silenciador.",
       "Saca los gases quemados hacia atrás y reduce el ruido del motor.",
       "Sale del frente de la culata, pasa bajo el motor y corre por el lado derecho."),
      ["juntaEscape", "cuadro"], C, sujeta="3 tuercas y 1 perno con brida")
pieza("protectorEscape", "Protector del silenciador", "protectorEscape", S,
      ("Cubierta negra con ranuras.", "Evita quemaduras en la pierna del acompañante.",
       "Se atornilla sobre el silenciador."), ["escape"], C, sujeta="2 pernos con brida")
serie(2, "gomaEscape", "Goma del silenciador", "taponGoma", S,
      ("Cilindro de hule.", "Aísla la vibración del escape.", "Va en el soporte del silenciador."),
      ["escape"], C, args=lambda i: (1.1, 1.4), pos=lambda i: (-36, 30.4, (10.9, 13.6)[i]))
pieza("topeCaballete", "Tope del caballete", "topeCaballete", S,
      ("Bloque de hule.", "Amortigua el golpe del caballete central al recogerse.",
       "Va debajo del tubo de escape."), ["escape"], C, pos=(-19, 16.6, 12.4))

# ---------- Tanque ----------
S = "Tanque de gasolina"
serie(2, "gomaTanque", "Goma delantera del tanque", "taponGoma", S,
      ("Tope redondo de hule.", "Sostiene el tanque y evita que vibre contra el cuadro.",
       "Va en el soporte del cuadro, una a cada lado."), ["cuadro"], C,
      args=lambda i: (1.5, 2), pos=lambda i: (28, 69, (2.4, -4.4)[i]))
pieza("soporteTanque", "Soporte trasero del tanque", "soporteTanque", S,
      ("Lámina doblada de acero.", "Sujeta la parte trasera del tanque.",
       "Se atornilla al cuadro, bajo la punta del asiento."), ["cuadro"], C, sujeta="1 perno con brida")
pieza("gomaTanqueTras", "Goma trasera del tanque", "taponGoma", S,
      ("Tope de hule.", "Aísla el tanque del soporte.", "Va entre el tanque y su soporte trasero."),
      ["soporteTanque"], C, (1.3, 1.2), pos=(-10.8, 66.3, 0), giro=(-90, 0, 0))
pieza("tanque", "Tanque de gasolina (7.2 litros)", "tanque", S,
      ("Depósito de lámina de acero pintada.", "Guarda 7.2 litros de gasolina, con 1 litro de reserva.",
       "Se apoya en gomas sobre el cuadro, delante del asiento."),
      ["gomaTanque1", "gomaTanque2", "gomaTanqueTras"], C, sujeta="pernos con brida, 2 collarines y arandelas")
pieza("tapaTanque", "Tapa del tanque con llave", "tapaTanque", S,
      ("Tapa cromada con cerradura.", "Cierra el tanque y evita robos de gasolina.",
       "Va arriba del tanque."), ["tanque"], C, pos=(10.6, 87.6, 0))
pieza("grifo", "Llave de paso de gasolina", "grifo", S,
      ("Válvula manual de tres posiciones.", "ON deja pasar la gasolina, OFF la corta y RES usa la reserva.",
       "Va debajo del tanque, del lado izquierdo."), ["tanque"], C, pos=(4, 61.8, -5.6), sujeta="2 tornillos y 2 arandelas")
cable("manguera", "Manguera de gasolina", "manguera", S,
      [(2, 59.6, -5.6), (-0.6, 59, -6), (-3.4, 56.6, -6), (-4.6, 53.6, -5), (-4.7, 52.7, -4)],
      ("Tubo de hule resistente a la gasolina.", "Lleva la gasolina del tanque al carburador, por su propio peso.",
       "Va de la llave de paso al carburador."), ["grifo", "carburador"], C, rollo=(9, 1.8, 8))
for i, (s, lado) in enumerate(((1, "derecha"), (-1, "izquierda")), 1):
    pieza(f"costado{i}", f"Cubierta {lado} del tanque", "costadoTanque", S,
          ("Panel de plástico pintado.", "Da forma al costado de la moto y guía aire hacia el motor.",
           f"Se fija al lado de la mano {lado} del tanque."), ["tanque"], C, (s,),
          sujeta="2 tornillos, con gomas y arandelas")
    pieza(f"grafico{i}", f"Calcomanía {lado} del tanque", "graficoTanque", S,
          ("Lámina adhesiva impresa.", "Decora la moto e identifica su versión.",
           "Se pega sobre la cubierta del tanque."), [f"costado{i}"], C, (s,), cantidad=2)
    pieza(f"emblema{i}", f"Emblema Yamaha ({lado})", "emblema", S,
          ("Disco con los tres diapasones de la marca.", "Identifica al fabricante.", "Va en la cubierta del tanque."),
          [f"costado{i}"], C, (s,))
pieza("cubiertaTanque", "Cubierta superior", "cubiertaSuperior", S,
      ("Pieza de plástico negro.", "Cubre el espacio entre el tanque y el manubrio.",
       "Se atornilla en la punta delantera del tanque."), ["tanque"], C, sujeta="2 tornillos")

# ---------- Asiento y costados ----------
S = "Asiento"
serie(6, "almohadilla", "Goma del asiento", "almohadilla", S,
      ("Tope de hule.", "Apoya el asiento sobre el cuadro sin que vibre.",
       "Van en los rieles del cuadro, tres por lado."), ["cuadro"], C,
      pos=lambda i: ((-24, -46, -70)[i % 3], (65.8, 67.5, 70.6)[i % 3], 9.6 if i < 3 else -9.6))
pieza("asiento", "Asiento doble", "asiento", S,
      ("Base de plástico con espuma y forro de vinilo.", "Da comodidad al conductor y a un acompañante.",
       "Se apoya en el cuadro, detrás del tanque."),
      [f"almohadilla{i}" for i in range(1, 7)], C, sujeta="2 pernos con brida y 2 arandelas")
pieza("agarradera", "Parrilla y agarradera trasera", "agarradera", S,
      ("Armazón de tubo negro detrás del asiento.", "Lleva carga ligera, da al acompañante de dónde sujetarse y ayuda a subir la moto al caballete.",
       "Se atornilla a los lados del cuadro."), ["cuadro"], CT, sujeta="2 pernos con brida y 2 arandelas")
S = "Costados"
pieza("cajaBateria", "Caja de la batería", "cajaBateria", S,
      ("Caja de plástico abierta de un lado.", "Sostiene la batería y las piezas eléctricas cercanas.",
       "Va del lado izquierdo, junto al filtro de aire."), ["cuadro"], ("chasis", "electrico"),
      pos=(-26, 55, -5.8), sujeta="3 pernos con brida y 3 collarines")
pieza("herramientas", "Juego de herramientas", "herramientas", S,
      ("Estuche con llaves y desarmador.", "Sirve para los ajustes básicos en el camino.",
       "Va detrás del panel izquierdo."), ["cuadro"], C, pos=(-41, 62.6, -9.8), giro=(0, 0, 0))
for i, (s, lado) in enumerate(((-1, "izquierdo"), (1, "derecho")), 1):
    pieza(f"panel{i}", f"Panel {lado}", "tapaPanel", S,
          ("Cubierta de plástico negro con un inserto color plata.",
           "Tapa la batería, el fusible y las herramientas." if s < 0 else "Tapa el filtro de aire.",
           f"Va en el costado {lado}, bajo el asiento."), ["cuadro"], C, (s,), sujeta="2 tornillos y 1 goma guía")
    pieza(f"graficoPanel{i}", f"Calcomanía Yamaha del panel ({lado})", "graficoPanel", S,
          ("Lámina adhesiva con el nombre de la marca.", "Identifica al fabricante.",
           f"Se pega en el panel {lado}."), [f"panel{i}"], C, (s,))
pieza("chapa", "Cerradura del panel", "chapa", S,
      ("Cerradura pequeña con lengüeta.", "Impide abrir el panel sin la llave.",
       "Va en el panel izquierdo."), ["panel1"], C, pos=(-39, 61, -12.2), giro=(0, 180, 0), sujeta="1 tornillo")
pieza("resorteChapa", "Seguro de la cerradura", "resorteChapa", S,
      ("Lámina de acero en forma de U.", "Traba la cerradura en el panel.", "Entra por detrás de la cerradura."),
      ["chapa"], C, pos=(-39, 61, -11.4))
