"""Lo que hereda del Wrangler de dos puertas: se quita, se corre hacia atras, se alarga o cambia de acabado."""
from ._base import L, RUBICON, adaptar, alargar_ruta, apoyar, cambiar, correr, quitar

quitar("insigniaSahara*", "insigniaJeep*", "emblemaJeep", "emblemaWrangler", "apliqueDef", "antena",
       "motorLimpiaTras", "limpiadorTras", "tetonPuerta*", "respaldoTras", "cabeceraTras*", "focoFaro*",
       "hebilla3", "hebilla4")

# ---------- Se corre completo ----------
correr(
    # Carroceria
    "pisoTras", "umbralTras", "guardapolvoTras*", "aletaTras*", "tornilloTecho*", "bisagraLuneta*", "luneta", "amortLuneta*",
    "manijaLuneta", "selloLuneta", "bisagraPorton*", "porton", "manijaPorton", "chapaPorton", "varillasPorton", "tetonPorton",
    "topePorton*", "escapeAire", "burletePorton", "soporteRepuesto", "topeRepuesto*", "refuerzoDefTras", "defensaTras",
    "gancho3", "tapaGasolinaExt", "taponGasolina", "costadoInt*",
    # Ejes, suspension y frenos
    "carcasaEjeTras", "pinonTras", "rodPinonTras*", "retenPinonTras", "bridaPinonTras", "cajaDifTras", "coronaTras", "planetaTras*",
    "sateliteTras*", "rodDifTras*", "pasadorTras", "tapaEjeTras", "respiraderoTras", "semiejeTras*", "rodSemieje*",
    "retenSemieje*", "placaSemieje*", "apoyoCuerpo4*", "apoyoCuerpo5*", "brazoInfTras*", "brazoSupTras*", "bujeInfTras*",
    "bujeSupTras*", "aislInfTras*", "aislSupTras*", "resorteTras*", "topeTras*", "amortTras*", "barraPanhardTras",
    "bujePanhard3", "bujePanhard4", "estabTras", "bujeEstTras*", "bieletaTras*", "protectorTras*", "zapata*", "discoTras*",
    "portaTras*", "pastillaTras*", "mordazaTras*", "pistonFrenoTras*", "purgaTras*", "sensorAbsTras*", "lineaTrasDer",
    "lineaTrasIzq", "rinTras*", "llantaTras*", "tapaRinTras*", "tuercaTras*", "rinRepuesto", "llantaRepuesto",
    "tapaRinRepuesto", "tuercaRepuesto*", "sensorPresion3", "sensorPresion4",
    # Escape y combustible
    "abrazaderaEsc2", "silenciador", "tuboCola", "puntaEscape", "colganteEsc*", "tuboLlenado", "canister", "mangCanister",
    # Interior y luces
    "alfombraTras", "barraTras", "forroPorton", "gato", "llaveRueda", "baseLuzTras*", "lenteRojo*", "lenteReversa*",
    "focoFreno*", "focoReversa*", "tercerStop", "subwoofer", "arnesPorton")
correr("tanque", "protectorTanque", "bombaGasolina", "anilloBomba", dx=-L + 16)
correr("retractorTras*", "cintaTras*", "anilloTras*", dx=-20)
correr("asaTecho3", "asaTecho4", dx=-30)
correr("soporteRepuesto", "topeRepuesto*", "rinRepuesto", "llantaRepuesto", "tapaRinRepuesto", "tuercaRepuesto*", "tercerStop", dx=-1, dy=-5)

# ---------- Se alarga ----------
RECTO = [[-28, -28], [-50, -50 - L]]               # tramo parejo de los largueros
adaptar("chasis", estira=RECTO)
adaptar("piso", estira=[[0, 0], [-50, -50 - L]])
adaptar("alfombraDel", estira=[[0, 0], [-50, -50 - L]])
adaptar("costadoInt*", estira=[[-50, -66.3], [-66, -67], [-70, -70]])
adaptar("barraLateral*", estira=[[-46, -46], [-100, -100 - L]])
adaptar("forroTecho*", estira=[[-60, -60], [-120, -120 - L]])
adaptar("tanque", "protectorTanque", estira=[[-46, -46], [-54, -70]])
alargar_ruta("tuboExt", "lineaTras", "cableMano*", "arnesChasis", "arnesBarra")
cambiar("lineaGasolina", ruta=[[-76, 55, -20], [-60, 56, -30], [40, 57, -33], [84, 66, -34], [90, 92, -20]])
cambiar("tanque", que="Depósito de plástico de 85 litros, más largo que el de la versión de dos puertas.")

# La puerta delantera es 8 cm mas corta que la del dos puertas.
CORTA = [[10, 10], [-30, -22]]
cambiar("puertaDer", "puertaIzq", dibujo="rkPuertaDel")
adaptar("vidrioPuerta*", "canalVidrio*", "burleteVidrio*", "burletePuerta*", "varillaPuerta*",
        "forroPuerta*", estira=CORTA)
correr("chapaPuerta*", dx=8)
for lado, s in (("Der", 1), ("Izq", -1)):
    cambiar(f"puerta{lado}", nombre=f"Puerta delantera {'derecha' if s > 0 else 'izquierda'}", donde="Va entre el pilar delantero y el central.")
    apoyar(f"puerta{lado}", f"pilar{lado}")
    cambiar(f"arnesPuerta{lado}", nombre=f"Cableado de la puerta delantera {'derecha' if s > 0 else 'izquierda'}")

# El porton y su vidrio son mas angostos, con esquinas anchas en la carroceria y el techo.
ANGOSTO = [[0, 0], [62, 56.4]]
adaptar("porton", "luneta", "selloLuneta", "umbralTras", "burletePorton", "forroPorton", angosta=ANGOSTO)
for clave in ("manijaPorton", "chapaPorton", "tetonPorton", "topePorton1", "topePorton2", "amortLunetaDer", "amortLunetaIzq"):
    for p in RUBICON.piezas:
        if p["clave"] == clave:
            p["pos"][2] = round(p["pos"][2] * 0.91, 1)

# ---------- Acabado negro rugoso, como en las fotos ----------
NEGRO = {"pintura": "textura"}
adaptar("panelLibre*", "bisagraFija*", "bisagraMovil*", "bisagraParabrisas*", **NEGRO)
cambiar("aletaTras*", dibujo="rkAletaTras", que="Pieza ancha de plástico con recubrimiento negro rugoso.")
cambiar("panelLibre*", que="Panel de fibra con aislante y recubrimiento negro rugoso.")
cambiar("bisagraFija*", que="Hoja de acero negra, a la vista.")
adaptar("parabrisas", "vidrioPuerta*", vidrioA="vidrioPolar")
