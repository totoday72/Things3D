"""Interior del case (gabinete) de una computadora, pieza por pieza.

El lado abierto mira hacia +z y el frente del case hacia +x.
"""
from ._montaje import Montaje

MEDIDAS = (46, 48, 21.4)            # largo, alto y ancho del case, en cm
DE_PIE = ("+x", "+z", "-y")         # pieza plana montada sobre la pared del fondo


def generar():
    m = Montaje(
        "Case por piezas", 0.2,
        vistas={"modelo": {"pos": [4.5, 8.2, 17.5], "centro": [0, 4.7, 0]},
                "piezas": {"pos": [-1, 24, 29], "centro": [-1, 0, 5.6]}},
        reparto={"ancho": 20, "adelante": 4, "atras": -4}, sacar=4.5)

    largo, alto, ancho = MEDIDAS
    m.pieza(
        "case", "Case (gabinete)", "chasis", MEDIDAS, (0, alto / 2, 0),
        ("Caja metálica que contiene y protege los componentes internos de la computadora. "
         "También se le llama gabinete, chasis o torre.",
         "Sujeta cada pieza en su sitio, guía el aire que las enfría y ofrece por fuera el botón "
         "de encendido y las bahías de los discos.",
         "Es la base del armado: todo lo demás se atornilla dentro de él."),
        base=True, cajas=[
            (0, -22.25, 0, 46, 0.5, 21), (0, 23.75, 0, 46, 0.5, 21),
            (0, 0, -10.4, 46, 47, 0.4), (-22.8, 0, 0, 0.4, 47, 21),
            (22.4, -5.5, 0, 1.0, 34, 21), (14, -0.4, 0, 16, 0.4, 13)])

    m.pieza(
        "fuente", "Fuente de poder", "fuente", (16, 8.6, 15), (-14.5, 6.5, 0),
        ("Convierte la corriente alterna del tomacorriente en la corriente continua de 12, 5 y "
         "3.3 voltios que usan los componentes.",
         "Alimenta de electricidad a toda la computadora. Su potencia se mide en watts y debe "
         "alcanzar para todas las piezas.",
         "Se atornilla abajo y atrás del case. De ella salen los cables de energía."),
        ["case"], ["tapa"])

    m.pieza(
        "placa", "Tarjeta madre", "placaMadre", (24.4, 4.6, 30.5), (-10.2, 30.75, -5.2),
        ("Circuito impreso principal de la computadora, también llamado placa base o motherboard.",
         "Comunica entre sí al procesador, la memoria, los discos y las tarjetas, y les reparte "
         "la energía.",
         "Se atornilla a la pared del case, con los puertos hacia atrás. Encima se instalan CPU, "
         "RAM, M.2 y tarjeta de video."),
        ["case"], ["tapa"], DE_PIE,
        cajas=[(0, -2.0, 0, 24.2, 0.5, 30.3), (-10.4, 0, -7.7, 3, 4.2, 13)])

    m.pieza(
        "cpu", "CPU (procesador)", "cpu", (3.75, 0.45, 3.75), (-13.2, 38.25, -6.78),
        ("Unidad central de procesamiento: un chip con miles de millones de transistores. Es el "
         "cerebro de la computadora.",
         "Ejecuta las instrucciones de los programas y hace los cálculos que coordinan al resto "
         "de las piezas.",
         "Va en el zócalo (socket) de la tarjeta madre, haciendo coincidir el triángulo dorado. "
         "Encima lleva el disipador."),
        ["placa"], ["disipador", "tapa"], DE_PIE)

    m.pieza(
        "disipador", "Disipador de calor del CPU", "disipador", (7.5, 15, 12), (-13.15, 38.25, 0.95),
        ("Torre de láminas de aluminio con tubos de cobre y un ventilador.",
         "Saca el calor del procesador y lo entrega al aire, para que no se sobrecaliente ni "
         "baje su velocidad.",
         "Se monta sobre el CPU, con una capa delgada de pasta térmica entre ambos."),
        ["placa", "cpu"], ["tapa"], DE_PIE,
        cajas=[(-0.05, -6.6, 0, 4.5, 1.6, 4.5), (0, 1.8, 0, 7.3, 11, 11.8)])

    for i, x in enumerate((-5.6, -3.6), 1):
        m.pieza(
            f"ram{i}", f"Memoria RAM {i}", "ram", (13.3, 0.75, 3.6), (x, 38.25, -5.2),
            ("Módulo de memoria de acceso aleatorio, muy rápida y temporal: se borra al apagar "
             "el equipo.",
             "Guarda los datos y programas que se están usando en este momento, para que el CPU "
             "los lea al instante.",
             "Entra a presión en las ranuras DIMM, a la derecha del CPU. En pareja trabajan en "
             "doble canal, que es más veloz."),
            ["placa"], ["tapa"], ("+y", "+x", "-z"))

    m.pieza(
        "m2", "Memoria M.2 (SSD)", "m2", (8, 0.35, 2.2), (-12.2, 29.95, -6.9),
        ("Unidad de estado sólido en forma de tarjeta pequeña, sin partes móviles ni cables.",
         "Almacena de forma permanente el sistema operativo y los programas. Es mucho más rápida "
         "que un disco duro.",
         "Se inserta inclinada en la ranura M.2 de la tarjeta madre y se fija con un tornillo."),
        ["placa"], ["tapa"], DE_PIE)

    m.pieza(
        "video", "Tarjeta de video", "tarjetaVideo", (24, 4, 12), (-10.5, 24.9, -1),
        ("Tarjeta con su propio procesador (GPU) y su propia memoria, dedicada a los gráficos.",
         "Genera la imagen que se ve en el monitor. Es clave para juegos, diseño 3D y video.",
         "Va en la ranura PCI Express x16 y se atornilla atrás del case. Necesita su propio cable "
         "de energía."),
        ["case", "placa"], ["tapa"], ("+x", "-y", "-z"),
        cajas=[(0.3, 0, -0.6, 23, 3.8, 10.6)])

    m.pieza(
        "disco", "Disco duro", "discoDuro", (14.7, 2.6, 10.2), (14.4, 25.3, 0),
        ("Unidad de almacenamiento magnético (HDD) con platos que giran a miles de vueltas por "
         "minuto.",
         "Guarda de forma permanente grandes cantidades de archivos: fotos, videos, documentos y "
         "respaldos.",
         "Se coloca en la bahía de 3.5 pulgadas y usa dos cables SATA: uno de datos y otro de "
         "energía."),
        ["case"], ["tapa"])

    m.pieza(
        "dvd", "Unidad DVD-ROM", "unidadDvd", (17, 4.1, 14.6), (14.5, 43, 0),
        ("Lector óptico que usa un láser rojo para leer discos DVD, de 4.7 a 8.5 GB. También lee CD.",
         "Sirve para ver películas, instalar programas y abrir archivos guardados en DVD.",
         "Se desliza en la bahía superior de 5.25 pulgadas. Lleva cable SATA de datos y de energía."),
        ["case"], ["tapa"])

    m.pieza(
        "cd", "Unidad CD-ROM", "unidadCd", (17, 4.1, 14.6), (14.5, 38.4, 0),
        ("Lector óptico que usa un láser infrarrojo para leer discos compactos de hasta 700 MB. "
         "No puede leer DVD.",
         "Sirve para escuchar música e instalar programas antiguos distribuidos en CD.",
         "Va en la segunda bahía de 5.25 pulgadas. Aquí usa conexión SATA; las más antiguas "
         "usaban cable plano IDE."),
        ["case"], ["tapa"])

    m.pieza(
        "ventilador", "Ventilador del case", "ventiladorCase", (12, 2.5, 12), (-21.25, 39, 3.7),
        ("Ventilador de 120 mm montado en la parte trasera del case.",
         "Expulsa el aire caliente del interior y ayuda a que entre aire fresco por el frente.",
         "Se fija con cuatro tornillos en la rejilla trasera."),
        ["case"], ["tapa"], ("+z", "+x", "+y"))

    # ---------- Cables ----------
    # Cada punto: x, y, z y la direccion en que se abren los hilos del cable.
    m.cable(
        "atx", "Cable de energía ATX de 24 pines", "atx", (6, 14, -4),
        [(-6.4, 7.2, -3, 0, 0, 1), (-2, 7.4, -3.6, 0, 0, 1), (3.6, 12, -5, 0.6, 0, 0.7),
         (5, 24, -5.2, 0.7, 0, 0.6), (4.2, 31, -3.6, 0.4, 0.8, 0), (1.9, 33.7, -2.4, 0, 1, 0),
         (1.2, 33.75, -5.5, 0, 1, 0)],
        ("Es el cable más ancho de la fuente, con un conector de 24 contactos.",
         "Lleva la energía principal a la tarjeta madre y, a través de ella, a la RAM, el M.2 y "
         "los puertos.",
         "Une la fuente de poder con el conector largo del borde derecho de la tarjeta madre."),
        ["fuente", "placa"], ["tapa"])
    m.cable(
        "eps", "Cable de energía del CPU (8 pines)", "eps", (-2, 11.8, 2),
        [(-6.4, 8.6, -5.6, 0, 0, 1), (-3.5, 9, -7, 0, 0, 1), (-4, 12.4, -9.2, 1, 0, 0),
         (-10, 28, -9.2, 1, 0, 0), (-17.2, 43, -9.2, 1, 0, 0), (-17.7, 46.8, -8.2, 1, 0, 0),
         (-17.7, 46.8, -5.6, 1, 0, 0), (-17.7, 46, -3.4, 1, 0, 0), (-17.7, 45.05, -3.9, 1, 0, 0),
         (-17.7, 45.05, -5.5, 1, 0, 0)],
        ("Cable de 12 voltios con conector de 8 contactos, también llamado EPS.",
         "Entrega la energía que consume el procesador.",
         "Sale de la fuente, pasa por detrás de la tarjeta madre y se conecta arriba a la "
         "izquierda, cerca del CPU."),
        ["fuente", "placa"], ["tapa"])
    m.cable(
        "pcie", "Cable de energía de la tarjeta de video", "pcie", (4, 12, 6),
        [(-6.4, 5.4, 0, 0, 1, 0), (-1, 6, 3, 0, 1, 0), (5.2, 13, 8, 0.7, 0.7, 0),
         (4.6, 22.5, 8.6, 1, 0, 0), (-1, 25, 8.4, 0.5, 0.8, 0), (-2, 25, 5.2, 1, 0, 0)],
        ("Cable PCI Express de 8 contactos y 12 voltios.",
         "Da a la tarjeta de video la energía extra que la ranura no alcanza a entregar.",
         "Une la fuente de poder con el conector del canto de la tarjeta de video."),
        ["fuente", "video"], ["tapa"])
    m.cable(
        "sataPoder", "Cable SATA de energía", "sataPoder", (9, 15, 3),
        [(-6.4, 3.8, 3, 0, 0, 1), (0, 4.2, 3.4, 0, 0, 1), (4, 12, 3.4, 0, 0, 1),
         (4.6, 20, 3, 0, 0, 1), (5.2, 25, 2.4, 0, 0, 1), (4.2, 31, 3, 0, 0, 1),
         (4.2, 38.2, 3, 0, 0, 1), (4.4, 42.9, 3, 0, 0, 1)],
        ("Cable con varios conectores planos de 15 contactos en forma de L.",
         "Alimenta de electricidad al disco duro y a las unidades de DVD y CD con una sola línea.",
         "Va de la fuente de poder a la parte trasera de los tres equipos."),
        ["fuente", "disco", "dvd", "cd"], ["tapa"])
    for clave, nombre, equipo, y0, fin, pos in (
            ("sataDisco", "disco duro", "disco", 21.75, (6.4, 25.3, -2.4), (10, 18, -3)),
            ("sataDvd", "DVD-ROM", "dvd", 20.25, (5.2, 42.9, -3.6), (13, 29, -4)),
            ("sataCd", "CD-ROM", "cd", 18.75, (5.2, 38.3, -3.6), (12, 32, 3))):
        x, y, z = fin
        medio = ([(4.6, y0 + 0.4, -6)] if equipo == "disco"
                 else [(5, y0 + 1, -6.4), (5.2, 30, -6.6), (3, y - 3, -5.6)])
        m.cable(
            clave, f"Cable SATA de datos ({nombre})", "sataDatos", pos,
            [(1.8, y0, -6.3, 0, 0, 1), *[(*p, 0, 0, 1) for p in medio],
             (x - 2.6, y, z, 0, 0, 1), (x, y, z, 0, 0, 1)],
            ("Cable plano y delgado de 7 contactos, para transferir datos hasta 6 Gb/s.",
             f"Lleva la información entre la unidad ({nombre}) y la tarjeta madre. No transporta "
             "energía.",
             "Va de un puerto SATA de la tarjeta madre a la parte trasera de la unidad."),
            ["placa", equipo], ["tapa"], dim=(10, 1.6, 9))
    m.cable(
        "frontal", "Cables del panel frontal", "frontal", (12, 10, -4),
        [(-1.2, 16.35, -6.1, 1, 0, 0), (-1.2, 16.2, -4.7, 1, 0, 0), (1, 14.8, -4.6, 0.7, 0.7, 0), (8, 15.4, -7, 0, 1, 0),
         (17, 21, -8.4, 0.7, 0.7, 0), (20.6, 30, -8.4, 1, 0, 0), (21.6, 34, -6, 0, 0, 1)],
        ("Grupo de cables delgados de colores que vienen del frente del case.",
         "Conectan el botón de encendido, el de reinicio y las luces indicadoras. Sin ellos la "
         "computadora no enciende con el botón.",
         "Van del frente del case a los pines de la esquina inferior derecha de la tarjeta madre."),
        ["case", "placa"], ["tapa"], dim=(10, 1.6, 9))

    m.pieza(
        "tapa", "Tapa lateral de vidrio", "tapa", (45.6, 0.4, 45.8), (0, 24.6, 10.5),
        ("Panel de vidrio templado que cierra el costado del case.",
         "Protege el interior del polvo, mantiene el flujo de aire y deja ver los componentes.",
         "Se fija al case con cuatro tornillos de mano. Es lo primero que se quita y lo último "
         "que se pone."),
        ["case"], (), DE_PIE, zona="atras")
    return m.terminar()
