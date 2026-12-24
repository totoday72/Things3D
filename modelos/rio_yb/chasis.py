"""Suspension, direccion, frenos de tambor atras, ruedas de 16 pulgadas, escape, combustible y refrigeracion."""
from ._rio_yb import CAMBIO, DEBAJO, DERECHA, IZQUIERDA, LADOS, forma, heredar, pieza

XT, Y = -129.5, 31                             # eje trasero


def atras(x):
    """El eje trasero queda un centimetro mas atras que en el sedan."""
    return x - 1 if x == -81 or x < -100 else x


# ---------- Freno trasero de tambor ----------
def tambores():
    s = "Frenos"
    for suf, k in LADOS:
        lado, mira = ("derecho", DERECHA) if k > 0 else ("izquierdo", IZQUIERDA)
        g = {"pos": (XT, Y, 66 * k), "giro": (0, 0 if k > 0 else 180, 0), "grupos": "chasis", "mira": mira}
        plato, maza = f"platoFreno{suf}", f"mazaTras{suf}"
        pieza(plato, f"Plato del freno trasero {lado}", "kyPlatoFreno", s, ("Disco de acero estampado.", "Sostiene las zapatas y el cilindro, y no deja entrar agua ni polvo.", "Va atornillado al eje trasero, detrás del tambor."), ["ejeTras", f"rodRuedaTras{suf}"], sujeta="4 pernos", tipo="platoFreno", cantidad=2, **g)
        pieza(f"cilindroRueda{suf}", f"Cilindro de rueda {lado}", "kyCilindroRueda", s, ("Cilindro de hierro con dos pistones y tornillo de purga.", "El líquido de frenos separa los pistones, que empujan las zapatas.", "Va arriba del plato."), [plato], sujeta="2 pernos", tipo="cilindroRueda", cantidad=2, **g)
        for n, (t, nom) in enumerate(((1, "delantera"), (-1, "trasera")), 1):
            pieza(f"zapata{suf}{n}", f"Zapata {nom} del freno {lado}", "kyZapata", s, ("Media luna de acero con material de fricción.", "Se abre contra el tambor para frenar.", "Va sobre el plato."), [plato, f"cilindroRueda{suf}"], args=(t * k,), tipo=f"zapata{t * k}", cantidad=2, **g)
        pieza(f"ajustadorFreno{suf}", f"Ajustador del freno {lado}", "kyAjustadorFreno", s, ("Barra con rosca y una rueda dentada.", "Se alarga sola cuando la zapata se gasta.", "Va entre las dos zapatas, bajo el cilindro."), [f"zapata{suf}1", f"zapata{suf}2"], tipo="ajustadorFreno", cantidad=2, **g)
        for n, (y, w, nom) in enumerate(((6.6, 6.2, "superior"), (-6.6, 5.4, "inferior")), 1):
            pieza(f"resorteFreno{suf}{n}", f"Resorte {nom} de las zapatas, freno {lado}", "kyResorteFreno", s, ("Resorte de acero con ganchos.", "Regresa las zapatas al soltar el pedal.", "Une las dos zapatas."), [f"zapata{suf}1", f"zapata{suf}2"], args=(y, w), tipo=f"resorteFreno{n}", cantidad=2, **g)
            h = {**g, "pos": (XT + (8.1 if n == 1 else -8.1), Y, 66 * k)}
            pieza(f"sujetaZapata{suf}{n}", f"Seguro de la zapata {n}, freno {lado}", "kySujetaZapata", s, ("Pasador con resorte y plato.", "Mantiene la zapata pegada al plato.", "Atraviesa el centro de la zapata."), [f"zapata{suf}{n if k > 0 else 3 - n}"], tipo="sujetaZapata", cantidad=4, **h)
        pieza(f"palancaTambor{suf}", f"Palanca del freno de mano, lado {lado}", "kyPalancaTambor", s, ("Palanca de acero.", "Abre las zapatas cuando se jala el freno de mano.", "Va junto a una de las zapatas."), [f"zapata{suf}2"], tipo="palancaTambor", cantidad=2, **g)
        pieza(f"tambor{suf}", f"Tambor de freno {lado}", "kyTambor", s, ("Tambor de hierro de 20.3 cm.", "Gira con la rueda; las zapatas lo frenan por dentro.", "Va sobre la maza trasera."), [maza, f"palancaTambor{suf}", f"ajustadorFreno{suf}", f"resorteFreno{suf}1", f"resorteFreno{suf}2", f"sujetaZapata{suf}1", f"sujetaZapata{suf}2"],
              sujeta="2 tornillos", tipo="tambor", cantidad=2, tapa=[f"{c}{suf}{n}" for c in ("zapata", "resorteFreno", "sujetaZapata") for n in (1, 2)] + [f"{c}{suf}" for c in ("cilindroRueda", "ajustadorFreno", "palancaTambor")], **g)


for suf, _ in LADOS:
    CAMBIO.update({f"discoTras{suf}": f"tambor{suf}", f"mordazaTras{suf}": f"cilindroRueda{suf}", f"palancaMordaza{suf}": f"palancaTambor{suf}"})
CONTROL = "Aprieta las zapatas traseras."
heredar(
    "puenteDel", "ductoAire", mover=atras,
    sin=("protectorTras*", "discoTras*", "portaTras*", "pastillaTras*", "mordazaTras*", "pistonFrenoTras*", "palancaMordaza*"),
    despues={"tuercaTrasIzq": tambores},
    cambios={
        "ejeTras": {"pos": (-1, 0, 0)},
        "sensorAbsTras*": {"conexion": "Va junto al rodamiento de la rueda, detrás del plato del freno."},
        "lineaTrasDer": {"ruta": [[105, 67.4, 44], [101.5, 40, 40], [92, 24, 34], [60, 20.6, 33], [-50, 20.6, 33], [-74, 25, 42], [-104, 39.4, 54], [-124, 42, 59], [-130.5, 38.6, 67]]},
        "lineaTrasIzq": {"ruta": [[105, 67.4, 42], [101.5, 40, 30], [92, 24, 31], [60, 20.2, 31], [-46, 20.2, 31], [-60, 20.4, 0], [-64, 21, -40], [-80, 28, -51], [-104, 39.4, -54], [-124, 42, -59], [-128.5, 38.6, -67]]},
        "cableManoDer": {"ruta": [[-28, 43, -4], [-42, 38, 5], [-52, 22, 27], [-60, 20.4, 40], [-80, 26, 50], [-112, 25, 49], [-127, 22, 58], [-132.9, 23.7, 71]], "uso": CONTROL},
        "cableManoIzq": {"ruta": [[-28, 43, -6.8], [-42, 38, -5], [-52, 22, -27], [-60, 20.4, -40], [-80, 26, -50], [-112, 25, -49], [-121, 22, -58], [-126.1, 23.7, -71]], "uso": CONTROL},
        "rin[DT]*": {"dibujo": "kyRin", "definicion": "Rin de aleación de 16 × 6 pulgadas, con cinco rayos dobles que se abren en horquilla."},
        "llanta[DT]*": {"dibujo": "kyLlanta", "nombre": lambda p: p["nombre"].replace("185/65 R15", "195/55 R16")},
        "valvulaAire*Der": {"pos": lambda p: (p["pos"][0] + 1.2, *p["pos"][1:])}, "valvulaAire*Izq": {"pos": lambda p: (p["pos"][0] - 1.2, *p["pos"][1:])},
        "rinRep": {"pos": (-151, 35.4, 0), "conexion": "Va en el hueco del piso de la zona de carga."}, "llantaRep": {"pos": (-151, 35.4, 0)}, "mariposaRep": {"pos": (-151, 38.6, 0)},
        "tuboCentral": {"args": lambda p: [[[64, 26, 0], [40, 27, 0], [0, 26, 0], [-34, 24, 6], [-54, 22, 26.6], [-76, 21.6, 27.6], [-104, 21.6, 28], [-122, 22.4, 33], [-136, 25.4, 42], [-147, 28, 47]], *p["args"][1:]]},
        "silenciador": {"args": (32, 18, 13), "pos": (-162, 28, 48)},
        "colaEscape": {"args": lambda p: [[[-177, 27, 50], [-181, 23.6, 50.6], [-183, 16.4, 51]], *p["args"][1:]], "conexion": "Va al final del silenciador y termina hacia abajo, escondida por la defensa."},
        "gomaEscape3": {"pos": (-146, 34, 46)}, "gomaEscape4": {"pos": (-178, 33, 50)},
        "escudoSilenciador": {"pos": (-162, 37.4, 48)},
        "tanque": {"definicion": "Tanque de 45 litros."},
        "canister": {"pos": (-152, 31, -47)},
        "lineaGasolina": {"ruta": [[-79, 42, -12], [-62, 41, -20], [-56, 22, -24], [-40, 20.6, -33], [60, 20.6, -33], [92, 24, -33], [101.5, 40, -28], [103, 62, -22], [110, 79, -8], [126, 85, 8], [142, 85, 18], [150, 82, 21], [150.7, 79.4, 21.4]]},
    })
