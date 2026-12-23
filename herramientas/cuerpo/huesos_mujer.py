"""Devuelve su forma a los huesos de la mujer.

La adaptacion punto por punto tuerce los huesos. Aqui cada hueso (o bloque: craneo, torax, pelvis) se lleva entero, con un solo
giro y tamano, igual de los dos lados y con las articulaciones juntas; lo que lo rodea va con los huesos que tiene cerca.
"""
import re

import numpy as np
from scipy.spatial import ConvexHull, cKDTree

BLOQUES = [
    ("laringe", "hyoid|(arytenoid|corniculate|cricoid|thyroid)_cartilage"),
    ("torax", "_rib_|sternum|xiphoid|vertebra_t"),
    ("pelvis", "hip_bone|sacrum|coccyx"),
    ("cuello", "atlas_c1|axis_c2|vertebra_c"),
    ("lumbar", "vertebra_l"),
    ("escapula", "scapula"), ("clavicula", "clavicle"), ("humero", "humerus"), ("antebrazo", "radius|ulna"),
    ("carpo", "(capitate|hamate|lunate|pisiform|scaphoid|trapezium|trapezoid|triquetrum)_bone"),
    ("femur", "femur"), ("rotula", "patella"), ("pierna", "tibia|fibula"),
    ("pie", "calcaneus|cuboid|cuneiform|navicular|talus|sesamoid|metatarsal|of_foot"),
    ("dedo", "metacarpal|phalanx"),
    ("craneo", ""),
]
MEDIOS = {"laringe", "torax", "pelvis", "cuello", "lumbar", "craneo"}
CRANEO = "frontal_bone|parietal_bone_[lr]|occipital_bone|temporal_bone_[lr]|sphenoid_bone"
ESPEJO = np.array([-1, 1, 1])
# medido en la piel de la mujer (metros, lado izquierdo): centro de la cabeza del humero, codo y muneca
HOMBRO, CODO, MUNECA = [0.148, 1.297, -0.040], [0.181, 1.082, -0.034], [0.217, 0.851, -0.015]
CUELLO_TORAX, TORAX_LUMBAR, TORAX = [0, 1.353, -0.032], [0, 1.083, -0.040], [0.83, 0.82, 0.76]

MANO, BRAZO = 1.15, 0.88      # la adaptacion deja cortos los dedos
# el pie va entero sobre la planta: centro (x, z) y direccion en grados de la huella del hombre y de la mujer
PIE_H, PIE_M, PIE = ([0.0948, 0.0698], 8.3), ([0.1368, 0.0418], -3.4), [0.86, 0.90, 0.84]

# hasta donde manda un hueso en lo que lo rodea: ni la mano mueve el muslo, ni las vertebras el vientre
ALCANCE = {"carpo": 0.032, "antebrazo": 0.05, "lumbar": 0.05, "cuello": 0.06, "laringe": 0.03}


def clase(n):
    b = next(b for b, x in BLOQUES if re.search(x, n))
    return n[:-2] if b == "dedo" else b


def lineal(A, B, w, holgura):
    """Giro y tamano que llevan A a B; el tamano puede cambiar en cada eje, pero poco."""
    w = w / w.sum()
    a, b = w @ A, w @ B
    X = np.linalg.solve(((A - a) * w[:, None]).T @ (A - a) + 1e-9 * np.eye(3), ((A - a) * w[:, None]).T @ (B - b))
    U, S, V = np.linalg.svd(X.T)
    e, Q = np.linalg.eigh(V.T @ np.diag(S) @ V)
    k = np.cbrt(np.prod(S))
    return U @ V @ Q @ np.diag(np.clip(e, k / holgura, k * holgura)) @ Q.T, a, b


def estirar(v, u):
    """El giro mas corto de v a u, y el largo de u a lo largo de el."""
    a, b = v / np.linalg.norm(v), u / np.linalg.norm(u)
    c = np.cross(a, b)
    K = np.array([[0, -c[2], c[1]], [c[2], 0, -c[0]], [-c[1], c[0], 0]])
    R = np.eye(3) + K + K @ K / (1 + a @ b)
    return (np.eye(3) + (np.linalg.norm(u) / np.linalg.norm(v) - 1) * np.outer(b, b)) @ R


def girar(eje, t):
    K = np.array([[0, -eje[2], eje[1]], [eje[2], 0, -eje[0]], [-eje[1], eje[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K


def enteros(meta, hombre, mujer, holgura=1.1):
    """Puntos del atlas en la mujer, con los huesos enteros."""
    trozo = {m["name"].split(".", 1)[1]: slice(m["po"] // 3, m["po"] // 3 + m["v"]) for m in meta}
    grupos = {}
    for m in meta:
        n = m["name"].split(".", 1)[1]
        if m["name"].startswith("skeletal.") and not (n.endswith("_r") and clase(n) not in MEDIOS):
            grupos.setdefault(clase(n), []).append(n)
    puntos = lambda X, b: np.vstack([X[trozo[n]] for n in grupos[b]])
    f, simetrico = {}, lambda v: np.array([0, v[1], v[2]])

    def en_mujer(b):
        """Donde deja la adaptacion a un hueso, promediado con el del otro lado."""
        if b in MEDIOS:
            return puntos(hombre, b), puntos(mujer, b)
        H, M = (np.vstack([X[trozo[n[:-1] + "r"]] * ESPEJO for n in grupos[b]]) for X in (hombre, mujer))
        return np.vstack([puntos(hombre, b), H]), np.vstack([puntos(mujer, b), M])

    def junta(a, b):
        """Punto de contacto de dos huesos: en el hombre, y donde queda en la mujer sin corregir."""
        A, B = puntos(hombre, a), puntos(hombre, b)
        d, j = cKDTree(B).query(A)
        k = d <= np.sort(d)[max(8, len(d) // 50)]
        h = (A[k].mean(0) + B[j[k]].mean(0)) / 2
        M = (puntos(mujer, a)[k].mean(0) + puntos(mujer, b)[j[k]].mean(0)) / 2
        return h, M

    def medio(b, peso_ojos=0, tamano=1):
        A, B = en_mujer(b)
        w = np.ones(len(A))
        if peso_ojos:
            for l in "lr":
                s = trozo[f"sclera_{l}"]
                A, B, w = np.vstack([A, hombre[s]]), np.vstack([B, mujer[s]]), np.r_[w, np.full(s.stop - s.start, peso_ojos * len(w) / (s.stop - s.start))]
        return lineal(np.vstack([A, A * ESPEJO]), np.vstack([B, B * ESPEJO]), np.r_[w, w], holgura)

    def poner(b, L, h, m):
        f[b] = lambda P: (P - h) @ L.T + m

    def cadena(b, h1, m1, h2=None, m2=None, k=1):
        """Un hueso entre dos articulaciones; el largo lo dan ellas y el grueso, la adaptacion."""
        L = (medio(b) if b in MEDIOS else lineal(*en_mujer(b), np.ones(len(en_mujer(b)[0])), holgura))[0] * k
        if h2 is not None:
            L = estirar(L @ (h2 - h1), m2 - m1) @ L
        poner(b, L, h1, m1)

    # craneo: manda el sitio de los ojos; un poco menor, para que quepa bajo la piel
    L, a, b = medio("craneo", 0.5)
    ojo = simetrico(hombre[trozo["sclera_l"]].mean(0))
    poner("craneo", L * 0.955, ojo, simetrico(mujer[trozo["sclera_l"]].mean(0)) - [0, 0, 0.003])
    # torax, entre la ultima vertebra del cuello y la primera lumbar
    h1, h2 = simetrico(junta("cuello", "torax")[0]), simetrico(junta("torax", "lumbar")[0])
    L = np.diag(TORAX).astype(float)
    u = np.subtract(TORAX_LUMBAR, CUELLO_TORAX)
    L[1, 1] = u[1] / (h2 - h1)[1]
    L[2, 1] = (u[2] - L[2, 2] * (h2 - h1)[2]) / (h2 - h1)[1]
    poner("torax", L, h1, np.array(CUELLO_TORAX))
    poner("pelvis", *medio("pelvis"))
    poner("laringe", *medio("laringe"))
    de = lambda a, b: simetrico(junta(a, b)[0])
    j = de("lumbar", "pelvis")
    cadena("lumbar", h2, f["torax"](h2), j, f["pelvis"](j))
    j = de("cuello", "craneo")
    cadena("cuello", h1, f["torax"](h1), j, f["craneo"](j))
    # hombro y brazo
    H = puntos(hombre, "humero")
    cabeza = H[H[:, 1] > H[:, 1].max() - 0.04]
    X = np.linalg.lstsq(np.c_[2 * cabeza, np.ones(len(cabeza))], (cabeza ** 2).sum(1), rcond=None)[0][:3]
    poner("escapula", np.diag([1.05, 1, 1]) @ L, X, np.array(HOMBRO))
    sc, ac, gh = junta("clavicula", "torax")[0], junta("clavicula", "escapula")[0], junta("humero", "escapula")[0]
    cadena("clavicula", sc, f["torax"](sc), ac, f["escapula"](ac))
    codo, muneca = junta("humero", "antebrazo")[0], junta("antebrazo", "carpo")[0]
    cadena("carpo", muneca, np.array(MUNECA), k=MANO)
    # el codo mira hacia atras y la palma hacia el muslo: el brazo gira un poco y el antebrazo se tuerce el resto
    gm, cm, mm = f["escapula"](gh), np.array(CODO), np.array(MUNECA)
    Lb, La = (estirar(BRAZO * (y - x), v - u) * BRAZO for x, y, u, v in ((gh, codo, gm, cm), (codo, muneca, cm, mm)))
    eje, eje_b = ((v - u) / np.linalg.norm(v - u) for u, v in ((cm, mm), (gm, cm)))
    recto = lambda M: (lambda U, _, V: U @ V)(*np.linalg.svd(M))
    mano = recto(f["carpo"](np.eye(3)).T - f["carpo"](np.zeros((1, 3))).T)
    angulos = np.radians(np.arange(-180, 180))
    total = angulos[np.argmax([np.trace(mano.T @ girar(eje, t) @ recto(La)) for t in angulos])]
    print("giro de la mano", np.degrees(total).round())
    poner("humero", girar(eje_b, total * 0.35) @ Lb, gh, gm)

    def antebrazo(P):
        t = np.clip((P - codo) @ (muneca - codo) / ((muneca - codo) @ (muneca - codo)), 0, 1)
        q, g = (P - codo) @ La.T, total * (0.35 + 0.65 * t * t * (3 - 2 * t))
        c, z = np.cos(g)[:, None], np.sin(g)[:, None]
        return cm + q * c + np.cross(eje, q) * z + np.outer(q @ eje, eje) * (1 - c)
    f["antebrazo"] = antebrazo
    # pierna
    g = np.radians(PIE_M[1] - PIE_H[1])
    a = np.radians(PIE_H[1])
    giro = lambda t: np.array([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]])
    poner("pie", giro(g + a) @ np.diag(PIE) @ giro(-a), np.insert(PIE_H[0], 1, 0), np.insert(PIE_M[0], 1, 0.001))
    cadera, (rodilla, rm), tobillo = junta("femur", "pelvis")[0], junta("femur", "pierna"), junta("pierna", "pie")[0]
    cadena("femur", cadera, f["pelvis"](cadera), rodilla, rm)
    cadena("pierna", rodilla, rm, tobillo, f["pie"](tobillo))
    j = junta("rotula", "femur")[0]
    cadena("rotula", j, f["femur"](j))
    # dedos de la mano
    for o in ("first", "second", "third", "fourth", "fifth"):
        huesos = [f"{o}_metacarpal_bone"] + [f"{x}_phalanx_of_{o}_finger_of_hand" for x in ("proximal", "middle", "distal")]
        huesos = ["carpo"] + [h for h in huesos if h in grupos]
        for a, b, c in zip(huesos, huesos[1:], huesos[2:] + [None]):
            h1 = junta(a, b)[0]
            h2, m2 = junta(b, c) if c else (None, None)
            cadena(b, h1, f[a](h1), h2, c and MUNECA + (m2 - MUNECA) * MANO, MANO)

    out, hechos = mujer.copy(), []
    for b, nombres in grupos.items():
        for n in nombres:
            for lado, q in (("l", 1), ("r", ESPEJO)) if b not in MEDIOS else ((n[-1], 1),):
                s = trozo[n[:-1] + lado]
                out[s] = f[b](hombre[s] * q) * q
                hechos.append(np.arange(s.start, s.stop))
    hechos = np.concatenate(hechos)
    resto = np.ones(len(hombre), bool)
    resto[hechos] = False
    for l in "lr":
        resto[trozo[f"sclera_{l}"]] = False         # el ojo ya esta en su lugar, entre los parpados
    # lo que esta dentro del craneo va con el
    casco = ConvexHull(np.vstack([hombre[s] for n, s in trozo.items() if re.fullmatch(CRANEO, n)])).equations
    r = np.flatnonzero(resto)
    r = r[hombre[r, 1] > hombre[trozo["atlas_c1"], 1].min()]
    dentro = r[(hombre[r] @ casco[:, :3].T + casco[:, 3]).max(1) < 0]
    out[dentro] = f["craneo"](hombre[dentro])
    resto[dentro] = False
    # lo demas va con los huesos que tiene cerca, cada uno segun su distancia
    r = np.flatnonzero(resto)
    Q, suma, peso = hombre[r], 0, 0
    for b, nombres in grupos.items():
        for q in (1,) if b in MEDIOS else (1, ESPEJO):
            d = cKDTree(np.vstack([hombre[trozo[n]] for n in nombres])[::4]).query(Q * q, workers=-1)[0]
            w = ((np.exp(-(d / ALCANCE.get(b, 0.032 if b.endswith("bone") or "phalanx" in b else 9)) ** 4) + 1e-9) / (d + 4e-3) ** 3)[:, None]
            suma, peso = suma + w * f[b](Q * q) * q, peso + w
    out[r] = suma / peso
    return out
