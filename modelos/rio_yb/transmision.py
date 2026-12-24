"""Caja manual de 6 velocidades del 1.4: la misma del sedan con sus propias relaciones."""
from ._rio_yb import heredar

CENTRO = 7.65                                  # distancia entre los dos ejes
DIENTES = {1: (13, 49), 2: (22, 45), 3: (27, 37), 4: (28, 29), 5: (31, 26), 6: (37, 26)}   # eje de entrada y de salida
RELACION = {1: "3.769", 2: "2.045", 3: "1.370", 4: "1.036", 5: "0.839", 6: "0.703"}
PINON, CORONA = (15, 2.49), (64, 10.6)


def radio(m, eje):
    e, s = DIENTES[m]
    return round(CENTRO * (e, s)[eje] / (e + s), 3)


def engrane(m, eje):
    """Cambia los dientes y el radio, y conserva el ancho, el hueco y el lado del cono."""
    return {"args": lambda p: [DIENTES[m][eje], radio(m, eje), *p["args"][2:]]}


heredar(
    "discoEmbrague", "tuercaSemiejeIzq",
    cambios={
        "ejeEntrada": {"args": (radio(1, 0), DIENTES[2][0], radio(2, 0))},
        "ejeSalida": {"args": PINON},
        **{f"fijo{m}": engrane(m, 1) for m in range(3, 7)},
        **{f"engrane{m}": {**engrane(m, 1 if m < 3 else 0), "uso": f"Da la {m}.ª marcha, con relación {RELACION[m]} a 1."} for m in DIENTES},
        "engraneReversa": {"uso": "Al ponerse en medio, cambia el sentido de giro y el auto retrocede, con relación 3.700 a 1."},
        "coronaDif": {"args": CORONA, "uso": "Reduce la velocidad 4.267 veces y multiplica la fuerza."},
    })
