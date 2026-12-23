"""Estructuras que el atlas no trae o trae en una sola pieza: se calculan a partir de sus mallas.

Todo en metros, en la postura del atlas: y hacia arriba, z hacia adelante, la izquierda del cuerpo en +x.
"""
import numpy as np
from scipy.spatial import cKDTree

from formas import (afuera, casquete, cerca, compactar, componentes, cortar, desplazar, esfera, geodesica, normales, recortar, soldar,
                    suavizar, torno, tubo, unir)

MM = 0.001


def ojo(esclera, nervio, lado=1):
    """Globo ocular por capas, en milimetros y mirando a +z; se coloca al final."""
    c = (esclera[0].min(0) + esclera[0].max(0)) / 2
    papila = nervio[0][np.argmin(np.linalg.norm(nervio[0] - c, axis=1))] - c
    papila = papila / np.linalg.norm(papila)
    papila = np.array([-0.28 * lado, papila[1] * 0.3, -1])
    papila /= np.linalg.norm(papila)
    macula = np.array([0.12 * lado, -0.04, -1.0])
    macula /= np.linalg.norm(macula)

    def parche(d, r, ancho, grueso):
        P, I = casquete(r, r - grueso, 0.05, np.degrees(ancho / r), 32, 8)
        z = d
        x = np.cross([0, 1, 0], z)
        x /= np.linalg.norm(x)
        return P @ np.array([x, np.cross(z, x), z]), I

    def vasos(r, grosor, corrido):
        partes = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                camino = []
                for t in np.linspace(0, 1, 9):
                    lejos = 1.25 if sx > 0 else 0.95
                    ang = t * lejos
                    lado = np.array([sx * np.cos(1.05 * (1 - t * 0.9)) , sy * (np.sin(1.05 * (1 - t * 0.55))) + corrido, 0])
                    d = papila * np.cos(ang) + (lado - papila * (lado @ papila)) * np.sin(ang)
                    camino.append(d / np.linalg.norm(d) * r)
                partes.append(tubo(camino, np.linspace(grosor, grosor * 0.35, 9), 6, 30))
                for k in (3, 5, 6):
                    base = camino[k]
                    sale = camino[k + 1] - camino[k - 1]
                    lat = np.cross(base, sale)
                    lat /= np.linalg.norm(lat)
                    for s in (-1, 1):
                        rama = [base + lat * s * w * 3.2 + sale * w * 0.6 for w in (0, 0.35, 0.7, 1)]
                        partes.append(tubo([p / np.linalg.norm(p) * r for p in rama], np.linspace(grosor * 0.5, grosor * 0.15, 4), 5, 10))
        return unir(partes)

    def cornea(r1, r2):
        z0 = 5.3
        a = np.degrees(np.arcsin(5.85 / 7.8))
        return casquete(r1, r2, 0.05, a, 56, 16, z0)

    iris = torno([[2, 9.1], [3.8, 9.35], [6.0, 9.0], [6.0, 8.7], [3.8, 8.95], [2, 8.8]], 72, True)
    a = np.arange(72) * 2 * np.pi / 72
    ciliar = torno([[6.1, 9.0], [7.6, 8.2], [9.4, 5.6], [8.9, 5.4], [7.0, 7.2]], 72, True)
    procesos = unir([tubo([[6.0 * np.cos(t), 6.0 * np.sin(t), 8.1], [6.7 * np.cos(t), 6.7 * np.sin(t), 7.4], [7.9 * np.cos(t), 7.9 * np.sin(t), 6.2]],
                          [0.12, 0.26, 0.12], 6, 6) for t in np.arange(70) * 2 * np.pi / 70])
    zonula = unir([tubo([[4.55 * np.cos(t), 4.55 * np.sin(t), 6.9 + dz], [6.7 * np.cos(t), 6.7 * np.sin(t), 7.3 - dz * 0.6]], 0.035, 4)
                   for t in np.arange(90) * 2 * np.pi / 90 for dz in (-0.45, 0.45)])
    dilatador = unir([tubo([[2.9 * np.cos(t), 2.9 * np.sin(t), 8.75], [5.8 * np.cos(t), 5.8 * np.sin(t), 8.6]], 0.09, 5)
                      for t in np.arange(60) * 2 * np.pi / 60])
    t = np.radians(np.repeat(np.arange(0, 360, 5), 1))
    ora_r = np.where(np.arange(72) % 2, 9.0, 8.3)
    dientes = []
    for k in range(72):
        q = (k + 1) % 72
        r0, r1 = ora_r[k], ora_r[q]
        zs = [np.sqrt(10.7 ** 2 - r ** 2) for r in (r0, r1)]
        dientes.append(tubo([[r0 * np.cos(t[k]), r0 * np.sin(t[k]), zs[0]], [r1 * np.cos(t[q]), r1 * np.sin(t[q]), zs[1]]], 0.16, 5))
    vitreo = torno([[0.01, 4.2], [4.2, 4.6], [8.2, 5.6], *[[10.3 * np.sin(x), 10.3 * np.cos(x)] for x in np.radians(np.linspace(57, 179.9, 24))]], 48)
    acuoso = torno([[0.01, 12.25], *[[7.0 * np.sin(x), 5.3 + 7.0 * np.cos(x)] for x in np.radians(np.linspace(5, 52, 12))],
                    [5.6, 9.3], [3.8, 9.5], [2, 9.25], [0.01, 9.2]], 48)

    def lente(k):
        x = np.linspace(0.02, np.pi - 0.02, 26)
        z = np.where(np.cos(x) > 0, 1.75, 2.35)
        return torno(np.c_[4.5 * k * np.sin(x), 7.0 + z * k * np.cos(x)], 48)

    volteadas = lambda m: (m[0], m[1][:, ::-1])
    piezas = {
        "ojo_vitreo": volteadas(vitreo), "ojo_retina": casquete(10.75, 10.45, 56, 179.9), "ojo_macula": parche(macula, 10.44, 2.6, 0.06),
        "ojo_fovea": parche(macula, 10.37, 0.75, 0.08), "ojo_papila": parche(papila, 10.44, 0.95, 0.15),
        "ojo_arterias_retina": vasos(10.36, 0.13, 0), "ojo_venas_retina": vasos(10.33, 0.17, 0.16),
        "ojo_nucleo_cristalino": volteadas(lente(0.55)), "ojo_corteza_cristalino": volteadas(lente(0.93)),
        "ojo_capsula_cristalino": volteadas(lente(1.0)), "ojo_zonula": zonula, "ojo_coroides": casquete(11.15, 10.85, 40, 179.9),
        "ojo_ora_serrata": unir(dientes), "ojo_cuerpo_ciliar": ciliar, "ojo_procesos_ciliares": procesos, "ojo_dilatador": dilatador,
        "ojo_esfinter": torno([[2.05, 8.75], [2.9, 8.85], [2.9, 8.65], [2.05, 8.55]], 48, True), "ojo_iris": iris,
        "ojo_esclera": casquete(12.0, 11.25, 29.5, 179.9, 64, 28), "ojo_limbo": torno([[5.9 + 0.3 * np.cos(x), 10.35 + 0.3 * np.sin(x)] for x in a[::9]], 56, True),
        "ojo_canal_schlemm": torno([[5.75 + 0.14 * np.cos(x), 9.75 + 0.14 * np.sin(x)] for x in a[::12]], 56, True),
        "ojo_humor_acuoso": volteadas(acuoso), "ojo_endotelio": cornea(7.16, 7.08), "ojo_estroma": cornea(7.72, 7.18),
        "ojo_epitelio": cornea(7.82, 7.74), "ojo_conjuntiva": casquete(12.2, 12.05, 31, 78, 56, 12),
    }
    return {k: (P * MM + c, I) for k, (P, I) in piezas.items()}


def corazon(M, valva):
    """M(clave): malla del atlas. valva(nombre): malla traida de BodyParts3D."""
    piezas = {"valva_anterior_tricuspide": valva("Anterior leaflet of tricuspid valve"), "valva_anterior_mitral": valva("Anterior leaflet of mitral valve")}
    vd, vi, ad, ai = (M(k)[0] for k in ("right_ventricle", "left_ventricle", "right_atrium", "left_atrium"))

    def cuerdas(papilares, valvas, cuantas):
        partes = []
        for p in papilares:
            q = M(p)[0]
            anillo = np.vstack([v[0] for v in valvas])
            punta = q[np.argsort(np.linalg.norm(q - anillo.mean(0), axis=1))[:4]].mean(0)
            for v in valvas:
                borde = v[0][np.argsort(np.linalg.norm(v[0] - punta, axis=1))[:max(20, len(v[0]) // 5)]]
                for b in borde[np.linspace(0, len(borde) - 1, cuantas).astype(int)]:
                    partes.append(tubo([punta, (punta + b) / 2 + (borde.mean(0) - b) * 0.12, b], [0.5 * MM, 0.35 * MM, 0.25 * MM], 5, 8))
        return unir(partes)

    piezas["cuerdas_tricuspide"] = cuerdas(
        ["anterior_papillary_muscle_of_right_ventricle", "inferior_papillary_muscle_of_right_ventricle", "septal_papillary_muscle_of_right_ventricle"],
        [M("inferior_leaflet_of_right_atrioventricular_valve"), M("septal_leaflet_of_right_atrioventricular_valve"), piezas["valva_anterior_tricuspide"]], 5)
    piezas["cuerdas_mitral"] = cuerdas(["inferior_papillary_muscle_of_left_ventricle"],
                                       [M("posterior_leaflet_of_left_atrioventricular_valve"), piezas["valva_anterior_mitral"]], 9)
    # Sistema de conduccion: sobre las paredes reales.
    cava = M("superior_vena_cava")[0]
    sinusal = cerca(ad, cava[cava[:, 1] < cava[:, 1].min() + 0.006].mean(0) + [-0.006, -0.004, 0.006])
    av = cerca(ad, M("septal_leaflet_of_right_atrioventricular_valve")[0].mean(0))
    piezas["nodo_sinusal"] = esfera(sinusal, [2.5 * MM, 6 * MM, 2.2 * MM])
    piezas["nodo_av"] = esfera(av, [3 * MM, 3 * MM, 2.2 * MM])
    arbol = cKDTree(ad)

    def pared(a, b, lado):
        pts = [a]
        for t in (0.25, 0.5, 0.75):
            pts.append(ad[arbol.query(a * (1 - t) + b * t + lado)[1]])
        return tubo([*pts, b], 0.8 * MM, 6, 24)

    piezas["vias_internodales"] = unir([pared(sinusal, av, np.array(l)) for l in ([0.012, 0.004, 0.01], [0.006, 0, 0], [-0.004, -0.006, -0.012])])
    punta = vi[np.argmax(np.linalg.norm(vi - ai.mean(0), axis=1))]
    tabique = vi[np.argsort(cKDTree(vd).query(vi)[0])[:max(40, len(vi) // 6)]]
    eje = punta - av
    prof = (tabique - av) @ eje / (eje @ eje)
    linea = [tabique[np.abs(prof - t) < 0.12].mean(0) if (np.abs(prof - t) < 0.12).any() else av + eje * t for t in (0.2, 0.42, 0.62)]
    piezas["haz_his"] = tubo([av, (av + linea[0]) / 2, linea[0]], 1.3 * MM, 8, 12)
    hacia = vd.mean(0) - vi.mean(0)
    hacia /= np.linalg.norm(hacia)
    ramas = {}
    for k, s in (("rama_derecha", 1), ("rama_izquierda", -1)):
        ramas[k] = [linea[0], linea[1] + hacia * s * 2.5 * MM, linea[2] + hacia * s * 3 * MM, av + eje * 0.8 + hacia * s * 4 * MM]
        piezas[k] = tubo(ramas[k], np.linspace(1.1, 0.8, 4) * MM, 7, 24)
    fibras = []
    for k, P in (("rama_derecha", vd), ("rama_izquierda", vi)):
        c = P.mean(0)
        dentro = c + (P - c) * 0.8
        arb = cKDTree(dentro)
        rng = np.random.RandomState(3)
        for j in range(16):
            a = ramas[k][1 + j % 3] if j % 4 else ramas[k][-1]
            b = dentro[rng.randint(len(dentro))]
            medio = [dentro[arb.query(a * (1 - t) + b * t)[1]] for t in (0.35, 0.7)]
            fibras.append(tubo([a, *medio, b], [0.55 * MM, 0.45 * MM, 0.35 * MM, 0.2 * MM], 5, 14))
    piezas["purkinje"] = unir(fibras)
    # Pericardio: envoltura con la distancia maxima en cada direccion.
    todo = np.vstack([vd, vi, ad, ai])
    c = (todo.min(0) + todo.max(0)) / 2
    d = todo - c
    r = np.linalg.norm(d, axis=1)
    S, I = esfera([0, 0, 0], 1, 56)
    cos = S @ (d / r[:, None]).T
    R = np.where(cos > 0.955, r[None], 0).max(1) + 0.004
    P = suavizar(*soldar(c + S * R[:, None], I), 12), soldar(c + S * R[:, None], I)[1]
    piezas["pericardio"] = P
    return piezas


def capas(malla, distancias, ventanas, frente):
    """Capas de un organo hueco, cada una con una ventana mas grande que la de adentro."""
    P, I = malla
    centro = P[np.argmax((P - P.mean(0)) @ frente)]
    d = np.linalg.norm(P - centro, axis=1)
    return [cortar(desplazar(P, I, x)[0], I, d - w) for x, w in zip(distancias, ventanas)]


def digestivo(M):
    est = soldar(*M("stomach"))
    frente = np.array([0.15, 0, 1.0])
    ser, lon, cir, obl, sub = capas(est, [0, -0.5 * MM, -1.0 * MM, -1.5 * MM, -2.0 * MM], [0.046, 0.038, 0.030, 0.022, 0.014], frente)
    piezas = {"stomach": ser, "estomago_longitudinal": lon, "estomago_circular": cir, "estomago_oblicua": obl, "estomago_submucosa": sub,
              "mucosa_of_stomach": desplazar(*est, -2.6 * MM)}
    P, I = soldar(*M("jejunum"))
    inicio = cKDTree(P).query(M("duodenum")[0])
    g = geodesica(P, I, inicio[1][np.argmin(inicio[0])])
    g = np.where(np.isfinite(g), g, 0) / g[np.isfinite(g)].max()
    # el atlas dibuja yeyuno e ileon como un solo tubo: se corta a dos quintos de su largo
    piezas["yeyuno"], piezas["ileon"] = cortar(P, I, 0.42 - g), cortar(P, I, g - 0.42)
    P, I = soldar(*M("ascending_colon"))
    y = P[:, 1] - P[:, 1].min() - 0.058
    piezas["ciego"], piezas["ascending_colon"] = cortar(P, I, -y), cortar(P, I, y)
    return piezas


def urinario(M):
    vej = soldar(*M("urinary_bladder"))
    dentro = desplazar(*vej, -3 * MM)
    ur = [cerca(vej[0], M(f"ureter_{l}")[0][np.argmin(M(f"ureter_{l}")[0][:, 1])]) for l in "lr"]
    ure = M("urethra")[0]
    cuello = cerca(vej[0], ure[np.argmin(np.linalg.norm(ure - vej[0].mean(0), axis=1))])
    P, I = desplazar(*vej, -3.8 * MM)
    # triangulo entre los ureteres y la uretra, sobre la pared
    A = np.array([*ur, cuello])
    n = np.cross(A[1] - A[0], A[2] - A[0])
    n /= np.linalg.norm(n)
    T = np.linalg.pinv(np.c_[A[1] - A[0], A[2] - A[0], n])
    b = (P - A[0]) @ T.T
    ok = (b[:, 0] > -0.12) & (b[:, 1] > -0.12) & (b[:, 0] + b[:, 1] < 1.12) & (np.abs(b[:, 2]) < 0.02)
    trig = recortar(P, I, ok) if ok.sum() > 12 else esfera(A.mean(0), [0.012, 0.002, 0.012])
    return {"vejiga_mucosa": dentro, "vejiga_trigono": trig}


def oido(M, oreja):
    timp = M("tympanic_membrane_l")[0].mean(0)
    P = oreja[0]
    concha = cerca(P, timp + [0.03, 0, 0.004])
    piezas = {"oreja": oreja, "conducto_auditivo": tubo([concha, concha * 0.6 + timp * 0.4 + [0, 0.002, 0], timp + (concha - timp) * 0.04], [4.5 * MM, 3.6 * MM, 4.3 * MM], 20, 26, False)}
    a, b = M("scala_tympani_l"), M("scala_vestibuli_l")
    d = cKDTree(b[0]).query(a[0])[0]
    q = recortar(*a, d < np.percentile(d, 45))
    piezas["organo_corti"] = unir([desplazar(*q, 0.05 * MM), desplazar(*q, 0.15 * MM)])
    return piezas


def laringe(M):
    piezas = {}
    tir = M("thyroid_cartilage")[0]
    adelante = tir[tir[:, 2] > np.percentile(tir[:, 2], 80)]
    for l, s in (("l", 1), ("r", -1)):
        ari = M(f"arytenoid_cartilage_{l}")[0]
        proc = ari[np.argmax(ari[:, 2])]
        fin = np.array([s * 0.0008, proc[1] + 0.001, adelante[np.abs(adelante[:, 1] - proc[1]) < 0.006][:, 2].min() if (np.abs(adelante[:, 1] - proc[1]) < 0.006).any() else adelante[:, 2].min()])
        piezas[f"cuerda_vocal_{l}"] = tubo([proc, (proc + fin) / 2 + [s * 0.0006, 0, 0], fin], [1.3 * MM, 1.7 * MM, 1.2 * MM], 10, 16)
    return piezas


def suprarrenal(M):
    out = {}
    for l in "lr":
        P, I = soldar(*M(f"suprarenal_gland_{l}"))
        c = P.mean(0)
        q = desplazar(P, I, -1.6 * MM)[0]
        out[f"suprarrenal_medula_{l}"] = (c + (q - c) * 0.72, I)
    return out


# ---------- Mujer ----------
def utero(utero_, vagina, ovarios, trompas):
    P, I = soldar(*utero_)
    fuera = afuera(P, I)
    ext = componentes(*compactar(P, I[fuera]))
    P, I = max(ext, key=lambda m: len(m[1]))
    corte = -0.027       # donde empieza el cuello
    cuerpo, cuello = cortar(P, I, P[:, 2] - corte), cortar(P, I, corte - P[:, 2])
    c = cuerpo[0].mean(0)
    # la cavidad es aplanada y con forma de triangulo
    piezas = {"uterus": cuerpo, "utero_cuello": cuello, "vagina": vagina, "utero_miometrio": desplazar(*cuerpo, -1.2 * MM)}
    q = desplazar(*cuerpo, -2 * MM)[0]
    piezas["utero_endometrio"] = (c + (q - c) * [0.62, 0.32, 0.72], cuerpo[1])
    for o, l in ((ovarios[0], "l"), (ovarios[1], "r")):
        piezas[f"ovary_{l}"] = o
    comp = componentes(*soldar(*trompas))
    comp = sorted(sorted(comp, key=lambda m: -len(m[1]))[:2], key=lambda m: -m[0].mean(0)[0])
    for (P, I), l, o in zip(comp, "lr", ovarios):
        g = geodesica(P, I, int(np.argmin(np.abs(P[:, 0] - c[0]))))
        g = np.where(np.isfinite(g), g, 0)
        g = g / g.max()
        for k, a, b in (("istmo", -1, 0.45), ("ampolla", 0.45, 0.86), ("fimbrias", 0.86, 2)):
            piezas[f"trompa_{k}_{l}"] = cortar(P, I, np.minimum(g - a, b - g))
        esquina = cerca(cuerpo[0], P[np.argmin(np.abs(P[:, 0] - c[0]))])
        cerca_o = cerca(o[0], esquina)
        piezas[f"ligamento_ovario_{l}"] = tubo([esquina, (esquina + cerca_o) / 2 - [0, 0.004, 0], cerca_o], 1.3 * MM, 8, 14)
    return piezas


def _acomodar(P, I, piel):
    """Coloca la glandula dentro del busto: en los datos de origen queda corrida hacia el otro lado."""
    punta, vertice = P[np.argmax(P[:, 2])], piel[np.argmax(piel[:, 2])]
    medio = (P.min(0) + P.max(0)) / 2
    centro = (piel.min(0) + piel.max(0)) / 2
    fondo = (P[:, 2] - P[:, 2].min()) / np.ptp(P[:, 2])
    Q = P.copy()
    for k in (0, 1):
        q = centro[k] + (P[:, k] - medio[k]) * 0.85
        Q[:, k] = q + (vertice[k] - centro[k] - (punta[k] - medio[k]) * 0.85) * fondo ** 1.5
    d, j = cKDTree(piel[:, :2]).query(Q[:, :2], 6)
    w = 1 / (d + 1e-3)
    techo = (piel[j, 2] * w).sum(1) / w.sum(1) - 0.004
    atras = np.percentile(piel[:, 2], 8) - 0.002
    Q[:, 2] = atras + fondo * np.maximum(techo - atras, 0.001)
    return Q, I


def mama(malla, piel, costado=1):
    """Lobulos y conductos reales, mas la grasa y los ligamentos que los sostienen."""
    P, I = soldar(*malla)
    antes = componentes(P, I)
    comp = componentes(*_acomodar(P, I, piel[0]))
    areola = int(np.argmax([m[0][:, 2].max() for m in antes]))
    punta = lambda P: P[np.argsort(-P[:, 2])[:30]].mean(0)
    pezon, pezon0 = punta(comp[areola][0]), punta(antes[areola][0])
    tubos, lobulos = [], []
    for j, (m, (P, I)) in enumerate(zip(comp, antes)):
        if j != areola:
            corto = np.linalg.norm(P - pezon0, axis=1).min() < 0.016
            (tubos if corto and np.ptp(P, 0).max() > 0.012 and len(I) < 1500 else lobulos).append(m)
    piezas = {}
    lobulos = sorted(lobulos, key=lambda m: -len(m[1]))
    lobulos.sort(key=lambda m: np.arctan2(*(m[0].mean(0) - pezon)[:2]))
    for j, m in enumerate(lobulos, 1):
        piezas[f"mama_lobulo_{j}"] = m
    base = pezon - [0, 0, 0.006]
    finos = [tubo([cerca(P, base), (cerca(P, base) + base) / 2, base], [0.9 * MM, 0.8 * MM, 0.6 * MM], 6, 10) for P, I in lobulos]
    piezas["mama_conductos"] = unir(tubos + finos)
    piezas["mama_senos"] = unir([esfera(base + (cerca(P, base) - base) * min(0.3, 0.008 / (np.linalg.norm(cerca(P, base) - base) + 1e-6)), 1.6 * MM, 10) for P, I in lobulos])
    P, I = soldar(*piel)
    N = normales(P, I)
    dentro = P - N * 2.5 * MM
    plano = np.percentile(P[:, 2], 8) - 0.004
    fondo = dentro.copy()
    fondo[:, 2] = np.minimum(plano - 0.002, dentro[:, 2] - 0.002)
    piezas["mama_grasa"] = unir([(dentro, I), (fondo, I[:, ::-1])])
    rng = np.random.RandomState(5)
    lig = []
    for v in rng.choice(len(dentro), 34, False):
        p = dentro[v]
        fin = np.array([p[0] * 0.75 + pezon[0] * 0.25, p[1] + 0.006, plano])
        if p[2] - plano > 0.008:
            lig.append(tubo([p, (p + fin) / 2 + [0, -0.003, 0], fin], [0.7 * MM, 0.35 * MM, 0.7 * MM], 5, 10))
    piezas["mama_ligamentos"] = unir(lig)
    return piezas, len(lobulos)
