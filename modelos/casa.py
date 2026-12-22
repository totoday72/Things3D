"""Casa hecha de bloques solidos.

Ejes: x = ancho, y = alto, z = fondo (la fachada mira hacia +z).
Los muros se calculan sobre una cuadricula de celdas de medio metro.
"""

C = 0.5                 # tamano de una celda
ANCHO, FONDO = 16, 10   # medidas de la casa, en celdas
HILADAS = 7             # filas de ladrillos en los muros
HILADA_DINTEL = 4       # fila de los dinteles, sobre puerta y ventanas

# Por muro: (primera celda, ultima celda, primera hilada) de cada hueco.
PUERTA = (7, 8, 0)
VENTANAS_FRENTE = [(3, 4, 2), (11, 12, 2)]
VENTANA_LADO = [(4, 5, 2)]
HUECOS = {
    "frente": [PUERTA] + VENTANAS_FRENTE,
    "atras": VENTANAS_FRENTE,
    "izquierda": VENTANA_LADO,
    "derecha": VENTANA_LADO,
}

DENSIDAD = {"ladrillo": 1.8, "dintel": 1.8, "madera": 0.6, "teja": 0.7,
            "relleno": 0.5, "puerta": 0.6, "vidrio": 0.8}


def _tramos(muro, hilada):
    """Devuelve los bloques (celda inicial, largo, nombre, material) de una fila."""
    largo_muro = ANCHO if muro in ("frente", "atras") else FONDO
    es_frontal = muro in ("frente", "atras")
    # Los ladrillos van en columnas, sin trabarse entre filas: asi, al quitar uno,
    # la columna de arriba pierde su apoyo y cae.
    origen = 0 if es_frontal else 1
    celdas = set(range(origen, largo_muro - origen))
    tramos = []

    for inicio, fin, primera in HUECOS[muro]:
        if primera <= hilada < HILADA_DINTEL:
            celdas -= set(range(inicio, fin + 1))
        elif hilada == HILADA_DINTEL:
            celdas -= set(range(inicio - 1, fin + 2))
            tramos.append((inicio - 1, fin - inicio + 3, "Dintel", "dintel"))

    while celdas:
        c = min(celdas)
        celdas.remove(c)
        # Solo se unen dos celdas si forman pareja en el patron de esa fila.
        if (c - origen) % 2 == 0 and c + 1 in celdas:
            celdas.remove(c + 1)
            tramos.append((c, 2, "Ladrillo", "ladrillo"))
        else:
            tramos.append((c, 1, "Medio ladrillo", "ladrillo"))
    return tramos


def generar():
    bloques = []
    x0, z0 = -ANCHO * C / 2, -FONDO * C / 2

    def agregar(nombre, material, dim, pos, giro=0, forma="caja"):
        bloques.append({
            "id": len(bloques), "nombre": nombre, "material": material,
            "forma": forma, "dim": dim, "pos": pos, "giro": giro,
            "densidad": DENSIDAD[material],
        })

    def en_muro(muro, centro, y):
        """Convierte una posicion a lo largo del muro en coordenadas y giro."""
        if muro == "frente":
            return [x0 + centro, y, -z0 - C / 2], 0
        if muro == "atras":
            return [x0 + centro, y, z0 + C / 2], 0
        if muro == "izquierda":
            return [x0 + C / 2, y, z0 + centro], 90
        return [-x0 - C / 2, y, z0 + centro], 90

    # Muros
    for hilada in range(HILADAS):
        for muro in HUECOS:
            for celda, largo, nombre, material in _tramos(muro, hilada):
                pos, giro = en_muro(muro, (celda + largo / 2) * C, (hilada + 0.5) * C)
                agregar(nombre, material, [largo * C, C, C], pos, giro)

    # Puerta y ventanas: un poco mas bajas que el hueco para que no carguen peso
    holgura = 0.03
    for muro, huecos in HUECOS.items():
        for inicio, fin, primera in huecos:
            alto = (HILADA_DINTEL - primera) * C - holgura
            pos, giro = en_muro(muro, (inicio + fin + 1) / 2 * C, primera * C + alto / 2)
            es_puerta = primera == 0
            agregar("Puerta" if es_puerta else "Ventana",
                    "puerta" if es_puerta else "vidrio",
                    [(fin - inicio + 1) * C - 0.04, alto, 0.24], pos, giro)

    # Vigas del techo, de muro a muro con alero
    y = HILADAS * C
    fondo_techo = FONDO * C + 2 * C
    for i in range(int(ANCHO * C)):
        agregar("Viga", "madera", [fondo_techo, C, 1.0], [x0 + i + 0.5, y + C / 2, 0], 90)
    y += C

    # Techo a dos aguas: tejas en los bordes y relleno en medio
    capas, segmentos = int(fondo_techo), 4
    largo = ANCHO * C / segmentos
    for capa in range(capas):
        fondo = fondo_techo - capa
        for s in range(segmentos):
            x = x0 + (s + 0.5) * largo
            yc = y + (capa + 0.5) * C
            borde = fondo / 2 - C / 2
            agregar("Teja", "teja", [largo, C, C], [x, yc, borde], 0, "cuna")
            agregar("Teja", "teja", [largo, C, C], [x, yc, -borde], 180, "cuna")
            if fondo > 1:
                agregar("Relleno", "relleno", [largo, C, fondo - 1], [x, yc, 0])

    _calcular_apoyos(bloques)
    return {"nombre": "Casa", "bloques": bloques}


def _calcular_apoyos(bloques):
    """Anota sobre que bloques descansa cada uno (lista vacia = sobre el suelo)."""
    def caja(b):
        dx, dy, dz = b["dim"]
        if b["giro"] % 180 == 90:
            dx, dz = dz, dx
        x, y, z = b["pos"]
        return x - dx / 2, x + dx / 2, z - dz / 2, z + dz / 2, y - dy / 2, y + dy / 2

    cajas = [caja(b) for b in bloques]
    e = 0.01
    for b, a in zip(bloques, cajas):
        b["apoyos"] = [
            o["id"] for o, c in zip(bloques, cajas)
            if abs(c[5] - a[4]) < e
            and min(a[1], c[1]) - max(a[0], c[0]) > e
            and min(a[3], c[3]) - max(a[2], c[2]) > e
        ]
