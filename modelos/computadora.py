"""Computadora de escritorio completa. El case se abre y se arma en case.py."""
from ._montaje import Montaje

MESA = 74       # altura de la superficie del escritorio, en cm


def generar():
    m = Montaje(
        "Computadora", 0.1,
        vistas={"modelo": {"pos": [-8, 13, 18], "centro": [0, 7.2, 0]},
                "piezas": {"pos": [-1, 20, 28], "centro": [-1, 2, 4.5]}},
        reparto={"ancho": 19, "adelante": 5, "atras": -5}, sacar=1.5)

    m.pieza(
        "escritorio", "Escritorio", "escritorio", (140, MESA, 70), (0, MESA / 2, 0),
        ("Mesa de trabajo donde se instala la computadora.",
         "Sostiene el equipo a una altura cómoda para trabajar sentado.",
         "Todo lo demás se coloca encima. Si lo quitas, el equipo se cae."),
        base=True, cajas=[(0, 35.25, 0, 140, 3.5, 70), (-64, -2, 0, 5, 70, 60), (64, -2, 0, 5, 70, 60)])
    m.pieza(
        "case", "Case (gabinete) armado", "caseArmado", (46, 48, 21.4), (48, MESA + 24, -10),
        ("Es la computadora en sí: la caja que guarda el procesador, la memoria, los discos y las "
         "demás piezas internas.",
         "Procesa la información que recibe del teclado y el mouse, y envía el resultado al "
         "monitor y las bocinas.",
         "Lleva atrás los cables de energía, video y USB. Puedes abrirlo y armarlo por separado."),
        ["escritorio"], ejes=("+z", "+y", "-x"), abre="case")
    m.pieza(
        "monitor", "Monitor", "monitor", (61.5, 48, 20), (-8, MESA + 24, -14),
        ("Pantalla que muestra las imágenes que genera la computadora.",
         "Permite ver el sistema, los programas, los videos y los juegos.",
         "Recibe la imagen por el cable HDMI y la electricidad por su cable de poder."),
        ["escritorio"],
        cajas=[(0, 5.75, 2, 61.5, 36.5, 4), (0, -23.3, 0, 25, 1.4, 19), (0, -12, -3, 6, 22, 4)])
    m.pieza(
        "teclado", "Teclado", "teclado", (44, 3, 14), (-9, MESA + 1.5, 18),
        ("Dispositivo de entrada con teclas de letras, números y funciones.",
         "Sirve para escribir y dar órdenes a la computadora.",
         "Se conecta por USB en la parte trasera del case."),
        ["escritorio"])
    m.pieza(
        "alfombrilla", "Alfombrilla", "alfombrilla", (22, 0.3, 20), (25.5, MESA + 0.15, 20),
        ("Superficie de tela con base de goma antideslizante.",
         "Hace que el mouse se deslice parejo y que su sensor lea bien el movimiento.",
         "Va sobre el escritorio, junto al teclado."),
        ["escritorio"], ["mouse"])
    m.pieza(
        "mouse", "Mouse", "raton", (6.4, 3.8, 11.5), (25.5, MESA + 2.2, 20),
        ("Dispositivo señalador con dos botones, rueda y sensor óptico.",
         "Mueve el puntero en la pantalla para seleccionar, abrir y arrastrar.",
         "Se conecta por USB en la parte trasera del case."),
        ["escritorio", "alfombrilla"])
    for clave, lado, x in (("bocinaIzq", "izquierda", -46), ("bocinaDer", "derecha", 29.7)):
        m.pieza(
            clave, f"Bocina {lado}", "bocina", (9, 18, 10), (x, MESA + 9, -8),
            ("Altavoz que convierte la señal eléctrica en sonido.",
             "Reproduce la música, los videos y los avisos del sistema.",
             "Se conecta a la salida de audio verde del case."),
            ["escritorio"])
    m.pieza(
        "regleta", "Regleta de corriente", "regleta", (34, 4, 6), (12, 2, -24),
        ("Extensión con varios tomacorrientes y un interruptor general.",
         "Reparte la electricidad a varios equipos y los protege de subidas de voltaje.",
         "Se enchufa a la pared. Aquí se conectan el case y el monitor."))

    # ---------- Cables ----------
    m.cable(
        "poderCase", "Cable de poder del case", "poder", (40, MESA + 3, -40),
        [(44, 80.5, -35), (44, 79, -39), (41, 60, -40), (32, 20, -36), (21, 9, -27), (20, 4.6, -24)],
        ("Cable grueso de tres hilos con enchufe a tierra.",
         "Lleva la corriente del tomacorriente a la fuente de poder.",
         "Une la regleta con la entrada de la fuente, atrás del case."),
        ["case", "regleta"], dim=(18, 3, 15))
    m.cable(
        "poderMonitor", "Cable de poder del monitor", "poder", (-14, MESA + 3, -30),
        [(-14, 98, -16.5), (-14, 88, -21), (-12, 79, -31), (-10, 70, -38), (-2, 22, -36),
         (5, 9, -27), (6, 4.6, -24)],
        ("Cable grueso de tres hilos con enchufe a tierra.",
         "Lleva la corriente del tomacorriente al monitor.",
         "Une la regleta con la entrada de energía, detrás del monitor."),
        ["monitor", "regleta"], dim=(18, 3, 15))
    m.cable(
        "hdmi", "Cable HDMI", "hdmi", (10, MESA + 3, -27),
        [(47.8, 100.1, -34.4), (47.8, 98, -39), (38, 86, -38), (22, 76.5, -30), (4, 76.5, -27),
         (-2, 86, -21), (-3, 98, -16.5)],
        ("Cable digital de alta definición.",
         "Transmite la imagen y el sonido desde la tarjeta de video hasta el monitor.",
         "Va de la salida de la tarjeta de video, atrás del case, a la entrada del monitor."),
        ["case", "monitor"], dim=(16, 2.4, 14))
    m.cable(
        "usbTeclado", "Cable USB del teclado", "usb", (-9, MESA + 3, 3),
        [(-9, 75.6, 11), (-9, 74.6, 7), (2, 74.4, 2), (18, 74.6, -14), (30, 74.8, -25),
         (37, 77.5, -35), (46, 92, -39), (53.4, 116, -38), (53.4, 118, -34.4)],
        ("Cable USB delgado, de cuatro hilos.",
         "Alimenta el teclado y envía a la computadora cada tecla presionada.",
         "Va del teclado a un puerto USB trasero del case."),
        ["teclado", "case"], dim=(14, 2, 12))
    m.cable(
        "usbMouse", "Cable USB del mouse", "usb", (26, MESA + 3, 3),
        [(25.5, 75.6, 14.4), (25.5, 74.8, 9), (24.6, 74.4, 4), (24, 74.5, -8), (31, 74.8, -24),
         (37, 78, -36), (45, 90, -40), (53.4, 114.4, -38), (53.4, 116.35, -34.4)],
        ("Cable USB delgado y flexible, de cuatro hilos.",
         "Alimenta el mouse y envía sus movimientos y clics.",
         "Va del mouse a un puerto USB trasero del case."),
        ["mouse", "case"], dim=(14, 2, 12))
    m.cable(
        "audio", "Cable de audio", "audio", (-30, MESA + 3, -28),
        [(-46, 78, -13), (-46, 74.6, -18), (-34, 74.4, -24), (0, 74.4, -30), (26, 74.4, -26),
         (38, 80, -37), (54.4, 105.6, -38), (54.4, 107.65, -34.4), None,
         (26, 74.4, -26), (28, 74.4, -21), (29.7, 74.8, -17), (29.7, 78, -13)],
        ("Cable con conector de 3.5 mm que termina en dos ramales, uno por bocina.",
         "Lleva la señal de sonido de la tarjeta madre a las bocinas.",
         "Va de la salida de audio verde, atrás del case, a las dos bocinas."),
        ["bocinaIzq", "bocinaDer", "case"], dim=(14, 2, 12))
    return m.terminar()
