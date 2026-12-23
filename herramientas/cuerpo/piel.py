"""Piel por regiones, con el exterior neutro de un maniqui de medicina."""
import re

import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

from formas import compactar, dividir, laplaciano, normales, rellenar, unir

# Primera que coincide con el nombre de la zona del atlas.
REGIONES = [
    ("unas_pie", "nail_plate_foot"), ("unas_mano", "nail_plate$"),
    ("piel_oreja", "auric|helix|concha|conchae|tragus|tragic|triangularis|scapha|triangular_fossa|fossa_antihelica"),
    ("piel_cuero_cabelludo", "parietal|occipital|^mastoid"), ("piel_cara", "frontal|^temporal|eyebrow$|buccal|orbit|mental|mentolabial|nas|^oral|mouth|labial|philtrum|lip|parotideo|zygomatic"),
    ("piel_cuello", "carotid|muscular_triangle|submandibular|submental|supraclavicular|of_neck|sternocleido"),
    ("piel_gluteo", "gluteal"), ("piel_pelvis", "hypogastric|inguinal|hip_region|sacral|anal|urogenital"),
    ("piel_abdomen", "epigastric|hypochondriac|of_abdomen|umbilic"), ("piel_espalda", "scapular|lumbar|auscultation|vertebral"),
    ("piel_pecho", "infraclavicular|pectoral_region|mammary|presternal|of_thorax"), ("piel_hombro", "deltoid|deltopectoral"),
    ("piel_antebrazo", "forearm"), ("piel_codo", "elbow|cubital"), ("piel_brazo", "arm$|bicipital"),
    ("piel_mano", "wrist|radial_foveola|hand|palm|perionyx$"), ("piel_muslo", "thigh|femoral"), ("piel_rodilla", "knee|popliteal"),
    ("piel_pierna", "of_leg"), ("piel_pie", "foot|heel|metatarsal|hallucial|sole|ankle|malleo"),
]
PELO = ("eyelashes", "hairs_of_eyebrow", "hairs_of_head", "pubic_hairs")


def _volumen(P, I):
    return (P[I[:, 0]] * np.cross(P[I[:, 1]], P[I[:, 2]])).sum()


class Volumen:
    """Que queda dentro y fuera del cuerpo, en cubos de 4 mm: se inunda el aire desde afuera hasta topar con la piel."""
    LADO = 0.004

    def __init__(self, P, I, relleno, sellar=2):
        """relleno: puntos o mallas (los ojos) que tambien tapan el paso del aire."""
        if isinstance(relleno, tuple):
            P, I = unir([(P, I), relleno])
            relleno = P[:1]
        a, b, c = P[I[:, 0]], P[I[:, 1]], P[I[:, 2]]
        n = np.ceil(np.maximum(np.linalg.norm(b - a, axis=1), np.linalg.norm(c - a, axis=1)) / (self.LADO * 0.45)).astype(int) + 1
        puntos = [P, relleno]
        for q in np.unique(n):
            k = n == q
            for i in range(q + 1):
                for j in range(q + 1 - i):
                    puntos.append(a[k] + (b - a)[k] * i / q + (c - a)[k] * j / q)
        puntos = np.vstack(puntos)
        self.origen = puntos.min(0) - 6 * self.LADO
        self.forma = tuple(((puntos.max(0) - self.origen) / self.LADO).astype(int) + 7)
        pared = np.zeros(self.forma, bool)
        pared[self._cubo(puntos)] = True
        # la pared se engruesa para tapar rendijas, y despues se le devuelve su grosor
        zonas, _ = ndimage.label(~ndimage.binary_dilation(pared, iterations=sellar) if sellar else ~pared)
        self.dentro = zonas != zonas[0, 0, 0]
        if sellar:
            self.dentro = ndimage.binary_erosion(self.dentro, iterations=sellar) | pared
        litros = self.dentro.sum() * self.LADO ** 3 * 1000
        assert litros > 25, f"la piel tiene un hueco: solo {litros:.0f} litros quedan dentro"
        print(f"volumen del cuerpo: {litros:.0f} litros")
        self.hondura = self._hondura(self.dentro)

    def _cubo(self, Q):
        i = np.floor((Q - self.origen) / self.LADO).astype(int)
        return tuple(np.clip(i, 0, np.array(self.forma) - 1).T)

    def _hondura(self, dentro):
        d = ndimage.distance_transform_edt
        return ((d(dentro) - d(~dentro)) * self.LADO).astype("f4")

    def solo(self, arbol, es):
        """Hondura contando nada mas los cubos cuya piel mas cercana cumple "es"."""
        i = np.argwhere(self.dentro)
        m = self.dentro.copy()
        m[tuple(i.T)] = es[arbol.query((i + 0.5) * self.LADO + self.origen, workers=-1)[1]]
        return self._hondura(m)

    def __call__(self, Q, hondura=None):
        return (self.hondura if hondura is None else hondura)[self._cubo(Q)]


class Superficie:
    """La piel terminada, para acomodar lo que va debajo o encima de ella."""

    def __init__(self, P, I, eti, relleno, sellar):
        libre = np.array([region(e) if not e.startswith(("piel_", "unas_")) else e for e in np.unique(eti)])
        nombre = libre[np.unique(eti, return_inverse=True)[1]]
        ok = np.isin(nombre, ["piel_oreja", "unas_mano", "unas_pie"], invert=True)
        zona = nombre[ok]
        self.P, self.I = compactar(P, I[ok])
        while np.linalg.norm(self.P[self.I[:, 0]] - self.P[self.I[:, 1]], axis=1).mean() > 0.004:
            self.P, self.I = dividir(self.P, self.I)        # puntos mas juntos, para medir bien
            zona = np.tile(zona, 4)
        self.N = normales(self.P, self.I)

        def de(nombres):
            m = np.zeros(len(self.P), bool)
            m[self.I[np.isin(zona, nombres)]] = True
            return m
        self.brazo, pierna, x = de(["piel_mano", "piel_antebrazo", "piel_codo", "piel_brazo"]), de(["piel_muslo", "piel_rodilla", "piel_pierna", "piel_pie"]), self.P[:, 0]
        # las manos quedan junto a la cadera y los muslos se tocan: cada pieza se compara solo con la piel de su parte del cuerpo
        self.volumen = v = Volumen(P, I, relleno, sellar)
        self.partes = {"todo": (cKDTree(self.P), self.P, self.N, v.hondura)}
        self.cuales = {"brazo": self.brazo, "tronco": ~self.brazo, "izquierda": ~self.brazo & ~(pierna & (x < 0)), "derecha": ~self.brazo & ~(pierna & (x > 0))}

    def _parte(self, q):
        if q not in self.partes:
            m = self.cuales[q]
            self.partes[q] = cKDTree(self.P[m]), self.P[m], self.N[m], self.volumen.solo(self.partes["todo"][0], m)
        return self.partes[q]

    def altura(self, Q, k=6, parte="todo"):
        """Distancia a la piel (positiva: afuera), su normal y el punto mas cercano, promediados."""
        arbol, P, N, hondura = self._parte(parte)
        d, j = arbol.query(Q, [1] if k == 1 else k, workers=-1)
        w = 1 / (d + 5e-4) ** 2
        w /= w.sum(1, keepdims=True)
        n = (N[j] * w[..., None]).sum(1)
        largo = np.linalg.norm(n, axis=1)
        n /= largo[:, None] + 1e-9
        pie = (P[j] * w[..., None]).sum(1)
        # entre dos pieles que se miran (los muslos) manda la mas cercana
        n[largo < 0.7], pie[largo < 0.7] = N[j[largo < 0.7, 0]], P[j[largo < 0.7, 0]]
        h = ((Q - pie) * n).sum(1)
        # lejos de la piel, el signo lo dice el volumen
        v = self.volumen(Q, hondura)
        return np.where(v > 0.009, -np.abs(h) - 0.005, np.where(v < -0.007, np.abs(h) + 0.001, h)), n, pie

    def parte(self, Q):
        """A que piel pertenece una pieza: la del brazo, la del resto (con una pierna o las dos), o toda."""
        dentro = self.volumen(Q) > 0
        cerca = self.brazo[self.partes["todo"][0].query(Q[dentro] if dentro.any() else Q)[1]].mean()
        if cerca > 0.3:
            return "brazo" if cerca > 0.7 else "todo"
        lado = (Q[:, 0] > 0).mean()
        return "izquierda" if lado > 0.95 else "derecha" if lado < 0.05 else "tronco"

    def debajo(self, Q, parte, hondo=0.003):
        """Mete debajo de la piel lo que se sale. Manda el punto de la piel mas cercano: en un pliegue, el promedio engana."""
        entero, cerca = Q.copy(), self.volumen(Q, self._parte(parte)[3]) < 0.012      # lo hondo no se toca
        Q = Q[cerca]
        for _ in range(4 if len(Q) else 0):
            h, n, pie = self.altura(Q, 1, parte)
            Q = np.where((h > -hondo)[:, None], np.where((h > 0.02)[:, None], pie, Q - n * h[:, None]) - n * hondo, Q)
        entero[cerca] = Q
        return entero


    def asomados(self, P, I):
        """Parte los triangulos que cruzan un pliegue (ingle, axila) y mete debajo de la piel los puntos nuevos.

        Devuelve tambien esos puntos, para que al reducir la malla no se quiten."""
        nuevos = [np.zeros((0, 3))]
        for vuelta in range(4):
            c = P[I].mean(1)
            m = np.zeros(len(I), bool)
            cerca = np.flatnonzero(self.volumen(c) < 0.009)
            if len(cerca):
                m[cerca] = self.altura(c[cerca], 1)[0] > -0.0015
            if not m.any() or (vuelta == 3 and m.all()):
                break
            if vuelta == 3:         # lo poco que queda en el aire se quita
                I = I[~m]
                break
            Q, J = dividir(*compactar(P, I[m]))
            Q = self.debajo(Q, "todo")
            nuevos.append(Q)
            P, I = unir([(P, I[~m]), (Q, J)])
        return P, I, np.vstack(nuevos)


def encima(Q, propia, original, Q0, alza):
    """Pone pelo y unas sobre otra piel, a la misma altura que tenian en la original (Q0)."""
    h0 = np.maximum(original.altura(Q0)[0], -0.0005)
    _, n, pie = propia.altura(Q)
    lado = (Q - pie) - n * ((Q - pie) * n).sum(1)[:, None]
    return pie + lado + n * (h0 + alza)[:, None]


def region(nombre):
    n = re.sub("_[lr]$", "", nombre)
    return next(r for r, x in REGIONES if re.search(x, n))


def _alisar(P, I, centro, radio, grado=2):
    libres = np.linalg.norm(P - centro, axis=1) < radio
    return rellenar(P, I, libres, grado) if 3 < libres.sum() < len(P) - 10 else P


def _pelvis(P, I, eti, ok):
    """Cambia la zona urogenital por una superficie lisa tendida entre los muslos y el vientre."""
    uro = np.char.startswith(eti, "urogenital")
    Q = P[np.unique(I[uro])]
    # la cara interna de los muslos, que mira hacia el medio, se queda
    n = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
    x = P[I].mean(1)[:, 0]
    muslo = uro & ok & (-np.sign(x) * n[:, 0] > 0.6 * np.linalg.norm(n, axis=1)) & (np.abs(x) > 0.004)
    uro &= ~muslo
    R, J = compactar(P, I[~uro & ok])
    borde = R[cKDTree(Q).query(R)[0] < 0.003]
    borde[:, 0] = np.abs(borde[:, 0])
    alto = borde[:, 1].max()
    arco = borde[borde[:, 1] > alto - 0.018]
    parabola = [np.polyfit(arco[:, 0] ** 2, arco[:, k], 1) for k in (1, 2)]
    atras = borde[np.argmin(borde[:, 2])]
    # cada larguero baja desde el vientre, da la vuelta entre los muslos y sube hacia atras
    x = np.linspace(-0.058, 0.058, 25)
    t = np.linspace(0, 1, 40)[:, None]
    ys, zs = (np.polyval(p, np.minimum(np.abs(x), 0.034) ** 2) for p in parabola)
    zs += 1.5 * x ** 2 - 0.0015        # a los lados sale un poco, hasta tocar los muslos
    curva = lambda p: p[0] * (1 - t) ** 3 + 3 * p[1] * t * (1 - t) ** 2 + 3 * p[2] * t ** 2 * (1 - t) + p[3] * t ** 3
    Y = curva([ys + 0.003, ys - 0.03, 0 * x + alto - 0.096 + 1.5 * x ** 2, 0 * x + atras[1] + 1.5 * x ** 2])
    Z = curva([zs, zs - 0.012, zs - 0.03, 0 * x + atras[2]])
    G = np.stack([np.broadcast_to(x, Y.shape), Y, Z], -1)
    i, j = np.meshgrid(np.arange(39), np.arange(24), indexing="ij")
    a = (i * 25 + j).ravel()
    T = np.vstack([np.c_[a, a + 25, a + 26], np.c_[a, a + 26, a + 1]])
    lado = np.where(T.mean(1) % 25 > 12, "urogenital_region_l", "urogenital_region_r")
    return np.vstack([R, G.reshape(-1, 3)]), np.vstack([J, T + len(R)]), np.r_[eti[~uro & ok], lado]


def _por_cara(I, n, mira, eti):
    """Promedia "mira" en cada lado de la lamina: las caras vecinas que no doblan un canto votan juntas."""
    area = np.linalg.norm(n, axis=1)
    u = n / (area[:, None] + 1e-15)
    lados = np.sort(np.vstack([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1)
    cara = np.tile(np.arange(len(I)), 3)
    orden = np.lexsort((lados[:, 1], lados[:, 0], np.unique(eti, return_inverse=True)[1][cara]))
    a, b = orden[:-1], orden[1:]
    juntos = (lados[a] == lados[b]).all(1) & (eti[cara[a]] == eti[cara[b]])
    a, b = cara[a[juntos]], cara[b[juntos]]
    liso = (u[a] * u[b]).sum(1) > 0.35
    k = connected_components(coo_matrix((np.ones(liso.sum()), (a[liso], b[liso])), (len(I),) * 2), False)[1]
    voto = np.bincount(k, area * mira) / (np.bincount(k, area) + 1e-15)
    # los cantos de la lamina no se ven; una cara grande que no se decide se deja
    zona = np.unique(eti, return_inverse=True)[1]
    parte = np.bincount(k, area)[k] / np.bincount(zona, area)[zona]
    return (voto[k] > 0.3) | ((voto[k] > -0.3) & (parte > 0.004))


def hombre(zonas, interior, sellar=1):
    """zonas: nombre -> malla. interior: puntos de musculos, huesos y ojos. Devuelve la piel y la zona de cada triangulo."""
    mallas, eti = [], []
    for n, (P, I) in zonas.items():
        if n.startswith(PELO):
            continue
        if _volumen(P, I) < 0:          # las zonas del lado izquierdo vienen al reves
            I = I[:, ::-1]
        mallas.append((P, I))
        eti += [n] * len(I)
    P, I = unir(mallas)
    eti = np.array(eti)
    _, a, b = np.unique((P / 2e-5).round().astype("i8"), axis=0, return_index=True, return_inverse=True)
    P, I = P[a], b.ravel()[I]
    ok = (I[:, 0] != I[:, 1]) & (I[:, 1] != I[:, 2]) & (I[:, 0] != I[:, 2])
    I, eti = I[ok], eti[ok]
    # cada zona es una lamina con grosor: solo se usa la cara de afuera, la que mira hacia el aire
    c = P[I].mean(1)
    n = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
    u = n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-15) * 0.006
    v = Volumen(P, I, interior, sellar)
    mira = np.clip((v(c - u) - v(c + u)) / 0.009, -1, 1)
    gruesa = np.array([region(e) in ("piel_oreja", "unas_mano", "unas_pie") or e.startswith("nasal") for e in np.unique(eti)])[np.unique(eti, return_inverse=True)[1]]
    ok = gruesa | _por_cara(I, n, mira, eti)
    P, I, eti = _pelvis(P, I, eti, ok)
    for l, s in (("l", 1), ("r", -1)):
        m = P[I[eti == f"mammary_region_{l}"]].reshape(-1, 3)
        c = m[np.argmin(np.linalg.norm(m[:, :2] - (m.min(0) + m.max(0))[:2] / 2, axis=1))]
        P = _alisar(P, I, c, 0.024)
    return P, I, eti


def mujer(P, I, varon):
    """Piel de la mujer: cada triangulo toma la region del varon, adaptado a ella, que le queda mas cerca."""
    P0, I0, eti0 = varon
    _, a, b = np.unique((P / 1e-6).round().astype("i8"), axis=0, return_index=True, return_inverse=True)
    P, I = P[a], b.ravel()[I]
    c0, c = P0[I0].mean(1), P[I].mean(1)
    # solo se comparan caras que miran hacia el mismo lado
    n0, n = (np.cross(X[J[:, 1]] - X[J[:, 0]], X[J[:, 2]] - X[J[:, 0]]) for X, J in ((P0, I0), (P, I)))
    n0, n = (x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-15) for x in (n0, n))
    k = cKDTree(np.c_[c0, n0 * 0.02]).query(np.c_[c, n * 0.02])[1]
    eti = eti0[k]
    # se suavizan los bordes: cada vertice promedia la region de sus vecinos
    nombres, j = np.unique([region(e) for e in np.unique(eti)], return_inverse=True)
    de = j[np.unique(eti, return_inverse=True)[1]]
    L = laplaciano(P, I)
    V = np.zeros((len(P), len(nombres)))
    for q in range(3):
        np.add.at(V, (I[:, q], de), 1)
    V /= V.sum(1, keepdims=True) + 1e-9
    for _ in range(60):
        V = V + 0.6 * (L @ V)
    unas = np.char.startswith(nombres[de].astype(str), "unas")
    V[:, np.char.startswith(nombres.astype(str), "unas")] = 0
    suave = nombres[V[I].sum(1).argmax(1)]
    return P, I, _sin_islas(I, np.where(unas, nombres[de], suave), P[I].mean(1)[:, 0] > 0)


def _sin_islas(I, eti, izquierda):
    """Los pedazos sueltos de una region (un dedo tomado por muslo) pasan a la region que los rodea."""
    lados = np.sort(np.vstack([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1)
    cara = np.tile(np.arange(len(I)), 3)
    orden = np.lexsort((lados[:, 1], lados[:, 0]))
    a, b = orden[:-1], orden[1:]
    juntos = (lados[a] == lados[b]).all(1)
    a, b = cara[a[juntos]], cara[b[juntos]]
    eti = eti.copy()
    for _ in range(6):
        nombres, e = np.unique(eti, return_inverse=True)
        igual = (e[a] == e[b]) & (izquierda[a] == izquierda[b])
        k = connected_components(coo_matrix((np.ones(igual.sum()), (a[igual], b[igual])), (len(I),) * 2), False)[1]
        n = np.bincount(k)[k]
        grupo = e * 2 + izquierda
        mayor = np.zeros(grupo.max() + 1, int)
        np.maximum.at(mayor, grupo, n)
        isla = (n < 0.25 * mayor[grupo]) & ~np.char.startswith(eti.astype(str), "unas")
        votos = np.zeros((k.max() + 1, len(nombres)))
        for x, y in ((a, b), (b, a)):
            q = isla[x] & (e[x] != e[y])
            np.add.at(votos, (k[x[q]], e[y[q]]), 1)
        cambia = isla & (votos[k].sum(1) > 0)
        if not cambia.any():
            break
        eti[cambia] = nombres[votos[k[cambia]].argmax(1)]
    return eti


def neutral_mujer(P, I):
    for s in (1, -1):
        busto = (np.sign(P[:, 0]) == s) & (np.abs(P[:, 0]) < 0.14) & (P[:, 1] > 1.05) & (P[:, 1] < 1.3)
        c = P[busto][np.argmax(P[busto][:, 2])]
        P = _alisar(P, I, c, 0.026)
    return P


def separar(P, I, eti):
    """Una malla por region y lado."""
    x = P[I].mean(1)[:, 0]
    # la piel de la mujer ya trae la region; la del hombre, la zona del atlas
    nombre = np.array([e if e.startswith(("piel_", "unas_")) else region(e) for e in np.unique(eti)])[np.unique(eti, return_inverse=True)[1]]
    lado = np.where(np.char.endswith(eti, "_l"), "l", np.where(np.char.endswith(eti, "_r"), "r", np.where(x > 0, "l", "r")))
    return {f"{n}_{l}": compactar(P, I[(nombre == n) & (lado == l)]) for n in np.unique(nombre) for l in "lr"
            if ((nombre == n) & (lado == l)).any()}
