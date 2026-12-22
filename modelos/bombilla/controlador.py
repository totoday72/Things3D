"""Controlador (driver): convierte la corriente de la red en la que necesitan los LEDs."""
from ._bombilla import pieza

G = "controlador"
S = "Entrada de corriente"
pieza("tarjeta", "Tarjeta del controlador", "focoTarjeta", S,
      ("Circuito impreso de fibra de vidrio (FR-4) con pistas de cobre.",
       "Sostiene y conecta los componentes que convierten la corriente alterna de la red en corriente "
       "continua y constante para los LEDs.",
       "Va de pie dentro de la bombilla, deslizada en los rieles del cuello."),
      ["casquillo"], G)
pieza("fusible", "Resistencia fusible", "focoFusible", S,
      ("Resistencia de 10 Ω y 1 W, hecha para abrirse como un fusible.",
       "Limita el golpe de corriente al encender y corta el paso si algo se pone en corto.",
       "En serie con la fase: une el contacto central del casquillo con la tarjeta."),
      ["tarjeta"], G, tapa=())
pieza("termo", "Tubo termorretráctil", "focoTermorretractil", S,
      ("Funda de plástico que se encoge con el calor.",
       "Aísla la resistencia fusible para que no toque el metal del casquillo.",
       "Cubre la resistencia fusible."), ["fusible"], G)
pieza("cableNeutro", "Cable del neutro", "focoCableNeutro", S,
      ("Hilo de cobre con aislamiento y la punta pelada.", "Lleva el neutro del casquillo a la tarjeta.",
       "Soldado a la tarjeta (N); la punta se dobla sobre el cuello y queda prensada contra la rosca."),
      ["tarjeta"], G)
pieza("varistor", "Varistor 7D471K", "focoVaristor", S,
      ("Disco de óxido metálico. A partir de unos 470 V deja de aislar y conduce.",
       "Absorbe los picos de voltaje de la red, por ejemplo durante una tormenta.",
       "Entre fase y neutro, después de la resistencia fusible (RV1)."), ["tarjeta"], G)
pieza("puente", "Puente rectificador ABS10", "focoPuente", S,
      ("Cuatro diodos dentro de una sola cápsula, para 1000 V y 1 A.",
       "Endereza la corriente alterna: a la salida siempre circula en el mismo sentido.",
       "Soldado en la cara de atrás de la tarjeta, junto a la entrada."), ["tarjeta"], G)

S = "Filtro"
pieza("pelicula", "Condensador de película 0.1 µF", "focoPelicula", S,
      ("Condensador de polipropileno de 0.1 µF y 400 V.",
       "Junto con el inductor L2, evita que el ruido eléctrico del controlador salga a la red y moleste a "
       "radios y otros equipos.", "En la tarjeta, después del puente rectificador (CX1)."), ["tarjeta"], G)
pieza("filtro", "Inductor de filtro 820 µH", "focoFiltro", S,
      ("Alambre de cobre enrollado en un tambor de ferrita. El número 821 indica 820 µH.",
       "Frena los cambios rápidos de corriente y completa el filtro contra interferencias.",
       "En la tarjeta, entre el condensador de película y el de entrada (L2)."), ["tarjeta"], G)
pieza("condEntrada", "Condensador electrolítico de entrada 8.2 µF", "focoCondensadorEntrada", S,
      ("Condensador de aluminio de 8.2 µF y 400 V.",
       "Guarda energía y alisa la corriente rectificada, para que la luz no parpadee. Con el tiempo se "
       "seca: es de las piezas que más suelen fallar.",
       "Acostado en el cuello, la zona más fresca de la bombilla (C1)."), ["tarjeta"], G)

S = "Regulación de la corriente"
pieza("integrado", "Circuito integrado BP2832A", "focoIntegrado", S,
      ("Chip controlador en cápsula SOP-8, con un transistor de potencia de 500 V adentro. Trabaja con "
       "redes de 85 a 265 V.",
       "Conecta y desconecta la bobina miles de veces por segundo para mantener constante la corriente "
       "de los LEDs.", "En el centro de la cara de atrás de la tarjeta (U1)."), ["tarjeta"], G)
for i, y in enumerate((4.28, 3.98), 1):
    pieza(f"sensor{i}", f"Resistencia sensora {i} (2.7 Ω)", "focoResistencia", S,
          ("Resistencia de montaje superficial de 2.7 Ω, tamaño 1206.",
           "El integrado mide el voltaje en las dos, que trabajan en paralelo (1.35 Ω), y así fija la "
           "corriente de los LEDs en unos 150 mA.", "Junto al integrado, en la cara de atrás."),
          ["tarjeta"], G, args=(-0.6, y, 1206, "2R7"), cantidad=2, tipo="sensor")
pieza("rovp", "Resistencia de protección por sobrevoltaje", "focoResistencia", S,
      ("Resistencia de montaje superficial, tamaño 0805.",
       "Le indica al integrado a qué voltaje debe detenerse si un LED se abre o se desconecta la placa.",
       "Al lado del integrado, en la cara de atrás."), ["tarjeta"], G, args=(0.66, 4.3, 805, "154"))
pieza("condVcc", "Condensador cerámico del integrado", "focoCeramico", S,
      ("Condensador cerámico de 1 µF, tamaño 0805.", "Mantiene estable la alimentación interna del integrado.",
       "Muy cerca del integrado, en la cara de atrás."), ["tarjeta"], G, args=(0.1, 4.8))
pieza("diodo", "Diodo rápido ES1J", "focoDiodo", S,
      ("Diodo de recuperación rápida para 600 V y 1 A.",
       "Da paso a la corriente de la bobina durante el instante en que el integrado está desconectado.",
       "En la cara de atrás, entre la bobina y el positivo."), ["tarjeta"], G)

S = "Bobina principal"
pieza("carrete", "Carrete de la bobina", "focoCarrete", S,
      ("Armazón de plástico resistente al calor, con cuatro terminales.",
       "Da forma al devanado y lo sujeta a la tarjeta.", "Soldado en el centro de la tarjeta (L1)."),
      ["tarjeta"], G)
pieza("devanado", "Devanado de cobre", "focoDevanado", S,
      ("Alambre de cobre esmaltado, con muchas vueltas. Forma una inductancia de unos 3 mH.",
       "Almacena energía en forma de campo magnético y la entrega pareja a los LEDs.",
       "Enrollado en el carrete; sus puntas se sueldan a dos terminales."), ["carrete"], G)
pieza("cintaBobina", "Cinta aislante del devanado", "focoCintaBobina", S,
      ("Cinta de poliéster amarilla.", "Aísla el devanado del núcleo y lo mantiene apretado.",
       "Da la vuelta al devanado."), ["devanado"], G)
for i, lado, donde in ((1, -1, "por el lado de la tarjeta"), (2, 1, "por el lado de afuera")):
    pieza(f"nucleo{i}", f"Núcleo de ferrita EE10, mitad {i}", "focoNucleo", S,
          ("Pieza de ferrita, una cerámica magnética, en forma de E.",
           "Concentra el campo magnético para que la bobina sea pequeña y eficiente.",
           f"Entra en el hueco del carrete {donde} y se enfrenta con la otra mitad."),
          ["carrete"], G, args=(lado,), cantidad=2)
pieza("cintaNucleo", "Cinta del núcleo", "focoCintaNucleo", S,
      ("Cinta de poliéster amarilla.", "Mantiene unidas las dos mitades del núcleo.",
       "Rodea el núcleo por fuera."), ["nucleo1", "nucleo2"], G)

S = "Salida hacia los LEDs"
pieza("condSalida", "Condensador electrolítico de salida 4.7 µF", "focoCondensadorSalida", S,
      ("Condensador de aluminio de 4.7 µF y 100 V.", "Alisa la corriente que llega a los LEDs.",
       "En la tarjeta, en paralelo con los LEDs (C3)."), ["tarjeta"], G)
pieza("descarga", "Resistencia de descarga", "focoResistencia", S,
      ("Resistencia de montaje superficial, tamaño 1206.",
       "Vacía el condensador de salida al apagar, para que los LEDs no queden con un brillo tenue.",
       "En la cara de atrás, junto a la salida."), ["tarjeta"], G, args=(-0.62, 5.2, 1206, "104"))
for clave, signo, x in (("postePos", "positivo", -0.35), ("posteNeg", "negativo", 0.35)):
    pieza(clave, f"Poste de salida {signo}", "focoPoste", S,
          ("Pin de latón cuadrado con base de plástico.",
           f"Lleva el polo {signo} a la placa de LEDs sin usar cables.",
           "Soldado en el borde de arriba de la tarjeta; se enchufa en el conector de la placa de LEDs."),
          ["tarjeta"], G, args=(x,), tipo=clave, cantidad=1)
