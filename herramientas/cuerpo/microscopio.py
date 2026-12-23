"""Modelos ampliados de lo que no se ve a simple vista. Son dibujos propios, en centimetros, sin escala real.

python3 herramientas/cuerpo/microscopio.py TRABAJO  ->  TRABAJO/salida/ampliado/
"""
import json
import os
import sys

import numpy as np
from scipy.interpolate import PchipInterpolator

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, "..", "..")]
from formas import esfera, losa, normales, tubo, unir  # noqa: E402

V = np.array
azar = np.random.RandomState(7)


def gajo(ext, inte, a0=-180, a1=0, lados=56):
    """Pared de revolucion alrededor de y, abierta entre los angulos: el corte mira hacia +z con los valores dados."""
    A, B = np.asarray(ext, float), np.asarray(inte, float)
    t = np.linspace(0, 1, 34 if max(len(A), len(B)) > 3 else 2)
    muestra = lambda Q: np.stack([PchipInterpolator(np.linspace(0, 1, len(Q)), Q[:, k])(t) for k in (0, 1)], 1)
    A, B = muestra(A), muestra(B)
    n = len(t)
    a = np.radians(np.linspace(a0, a1, lados))
    capa = lambda Q: np.stack([np.outer(Q[:, 0], np.cos(a)), np.repeat(Q[:, 1:], lados, 1), np.outer(Q[:, 0], np.sin(a))], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(lados - 1), indexing="ij")
    i, j = i.ravel(), j.ravel()
    q = i * lados + j
    cara = np.vstack([np.c_[q, q + lados, q + lados + 1], np.c_[q, q + lados + 1, q + 1]])
    mallas = [(capa(A), cara), (capa(B), cara[:, ::-1])]
    for k in (0, lados - 1):          # caras del corte
        P = np.vstack([capa(A)[k::lados][:n], capa(B)[k::lados][:n]])
        b = np.arange(n - 1)
        I = np.vstack([np.c_[b, b + 1, b + n + 1], np.c_[b, b + n + 1, b + n]])
        mallas.append((P, I if k else I[:, ::-1]))
    for k in (0, n - 1):              # bordes de arriba y abajo
        P = np.vstack([capa(A)[k * lados:(k + 1) * lados], capa(B)[k * lados:(k + 1) * lados]])
        b = np.arange(lados - 1)
        I = np.vstack([np.c_[b, b + 1, b + lados + 1], np.c_[b, b + lados + 1, b + lados]])
        mallas.append((P, I if k else I[:, ::-1]))
    return unir(mallas)


def solido(perfil, a0=-180, a1=0, lados=56):
    P = np.asarray(perfil, float)
    return gajo(P, P * [0, 1], a0, a1, lados)


def huevo(rx, ry, n=26, r0=1.0):
    t = np.linspace(0.001, np.pi - 0.001, n)
    return np.c_[rx * np.sin(t), ry * np.cos(t)] * r0


def anillo(c, r, grueso, eje=(0, 1, 0), lados=24):
    eje = V(eje, float) / np.linalg.norm(eje)
    u = np.cross(eje, [0.3, 0.2, 0.9])
    u /= np.linalg.norm(u)
    a = np.linspace(0, 2 * np.pi, lados + 1)
    return tubo(V(c) + r * (np.outer(np.cos(a), u) + np.outer(np.sin(a), np.cross(eje, u))), grueso, 8, lados * 2, False)


def helice(a, b, r, vueltas, grosor, lados=7, pasos=None):
    a, b = V(a, float), V(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    u = np.cross(d, [0.2, 0.3, 0.9])
    u /= np.linalg.norm(u)
    w = np.cross(d, u)
    n = pasos or int(vueltas * 14)
    t = np.linspace(0, 1, n)
    ang = t * vueltas * 2 * np.pi
    return tubo(a + np.outer(t, b - a) + r * (np.outer(np.cos(ang), u) + np.outer(np.sin(ang), w)), grosor, lados, n * 2)


def ovillo(c, r, grosor, vueltas=9, puntos=130, seed=1):
    """Tubo enrollado dentro de una bola."""
    t = np.linspace(0, 1, puntos)
    f = np.arccos(1 - 2 * (0.02 + 0.96 * t))
    a = vueltas * 2 * np.pi * t
    k = r * (0.72 + 0.26 * np.sin(17 * t * np.pi + seed))
    return tubo(V(c) + np.stack([k * np.sin(f) * np.cos(a), k * np.cos(f), k * np.sin(f) * np.sin(a)], 1), grosor, 8, puntos * 2)


def bolas(centros, r, lados=12):
    return unir([esfera(c, r if np.ndim(r) == 0 else r[i], lados) for i, c in enumerate(centros)])


def ramas(desde, hasta, r, sigue=2, largo=0.5, abre=0.6, seed=0):
    """Arbol que se divide."""
    rng = np.random.RandomState(seed)
    desde, hasta = V(desde, float), V(hasta, float)
    d = hasta - desde
    q = desde + d * 0.5 + rng.normal(0, 0.07 * np.linalg.norm(d), 3)
    m = [tubo([desde, q, hasta], [r, r * 0.8, r * 0.62], 8, 12)]
    if sigue:
        for s in (-1, 1):
            lado = np.cross(d, rng.normal(0, 1, 3))
            lado /= np.linalg.norm(lado) + 1e-9
            m.append(ramas(hasta - d * 0.02, hasta + d * largo + lado * s * abre * np.linalg.norm(d) * largo, r * 0.6, sigue - 1, largo * 0.95, abre, seed * 3 + s + 2))
    return unir(m)


def piel():
    onda = lambda A: lambda x, y: A * (np.sin(x * 2.1) * np.cos(y * 2.1))
    X, Z = (-8, 8), (-5, 5)

    def capa(a, b, f=None, g=None):
        P, I = losa(X, Z, (a, b), f, g, 54, 36)
        return np.c_[P[:, 0], P[:, 2], -P[:, 1]], I
    pap = onda(0.55)
    out = {"hipodermis": capa(-9, -4.6, None, None), "dermis_reticular": capa(-4.6, -0.2), "dermis_papilar": capa(-0.2, 1.6, pap),
           "estrato_basal": capa(1.62, 1.95, pap, pap), "estrato_espinoso": capa(1.97, 3.0, onda(0.25), pap), "estrato_granuloso": capa(3.02, 3.5, onda(0.1), onda(0.25)),
           "estrato_lucido": capa(3.52, 3.75, onda(0.1), onda(0.1)), "estrato_corneo": capa(3.77, 4.6, onda(0.14), onda(0.1))}
    # lo que atraviesa las capas se ve en la cara de adelante
    z = 5.05
    out["pelo"] = tubo([[-3.6, -5.2, z], [-3.2, -1, z], [-2.6, 3, z + 0.1], [-1.2, 8.5, z + 0.6]], [0.32, 0.28, 0.24, 0.08], 14, 40)
    out["foliculo"] = tubo([[-3.7, -6.2, z], [-3.62, -5.3, z], [-3.4, -3, z], [-3.05, 0.4, z], [-2.55, 3.6, z + 0.05]], [0.75, 0.8, 0.52, 0.5, 0.46], 18, 40, False)
    out["papila_pilosa"] = esfera([-3.66, -5.75, z], [0.4, 0.55, 0.4], 14)
    out["glandula_sebacea"] = bolas([[-2.35 + 0.42 * np.cos(a) * k, 0.4 + 0.75 * np.sin(a) * k, z + 0.15 * np.sin(3 * a)] for k in (0.5, 1) for a in np.linspace(0, 6.28, 9)[:-1]], 0.36)
    out["musculo_erector"] = tubo([[-3.75, -3.0, z], [-5.2, -0.6, z + 0.1], [-6.4, 1.2, z]], [0.22, 0.4, 0.2], 10, 24)
    out["glandula_sudoripara"] = ovillo([3.2, -5.6, z], 1.0, 0.2, 8, 120)
    out["conducto_sudoriparo"] = tubo([[3.2, -4.7, z], [3.35, -2, z], [3.1, 0.5, z], [3.35, 1.9, z], [3.05, 2.6, z], [3.35, 3.3, z], [3.05, 3.9, z], [3.2, 4.75, z]], 0.17, 9, 70)
    for k, y, x in (("arteria", -3.9, 0), ("vena", -4.4, 0.18)):
        base = [[-7.8, y, z], [-4, y - 0.15, z + 0.1], [0, y + 0.1, z], [4, y - 0.1, z + 0.1], [7.8, y, z]]
        m = [tubo(base, 0.24 if k == "arteria" else 0.3, 10, 50)]
        for q in (-6.2, -0.8, 0.7, 5.4):
            m.append(tubo([[q + x, y, z], [q + x + 0.15, y + 2, z], [q + x - 0.1, y + 4, z], [q + x + 0.1 + (0.25 if k == "vena" else 0), 1.35, z]], [0.16, 0.13, 0.1, 0.07], 8, 24))
        out[k] = unir(m)
    out["nervio"] = unir([tubo([[-7.8, -5.6, z], [-1, -5.3, z], [1.6, -5.2, z], [7.8, -5.5, z]], 0.26, 10, 40), tubo([[1.6, -5.2, z], [1.9, -2, z], [1.6, 0.9, z]], [0.16, 0.12, 0.08], 8, 30),
                          tubo([[5, -5.4, z], [5.9, -6, z], [6.2, -6.6, z]], [0.16, 0.12, 0.1], 8, 16)])
    out["corpusculo_meissner"] = unir([esfera([1.6, 1.25, z], [0.26, 0.45, 0.26], 14)] + [anillo([1.6, 1.25 + k * 0.14, z], 0.26, 0.045) for k in (-2, -1, 0, 1, 2)])
    out["corpusculo_pacini"] = unir([esfera([6.3, -7.3, z], V([0.55, 0.85, 0.55]) * k, 18) for k in (1, 0.75, 0.5)] + [anillo([6.3, -7.3 + y, z], 0.56 * np.sqrt(1 - (y / 0.87) ** 2), 0.05) for y in (-0.6, -0.3, 0, 0.3, 0.6)])
    mel = []
    for x in (-6.5, -4.6, -0.6, 0.8, 4.6, 6.6):
        c = V([x, 1.95 + 0.55 * np.sin(x * 2.1) * np.cos(10.5), z])
        mel.append(esfera(c, 0.17, 12))
        mel += [tubo([c, c + [dx, 0.45, 0.05], c + [dx * 1.7, 0.85, 0]], [0.07, 0.05, 0.03], 6, 10) for dx in (-0.35, 0, 0.35)]
    out["melanocitos"] = unir(mel)
    out["grasa"] = bolas([[x + (j % 2) * 0.55, -8.5 + j * 0.8, z - 0.25 + azar.rand() * 0.2] for j in range(3) for x in np.arange(-7.3, 5 if j else 7.5, 1.1)], 0.52, 14)
    return out


def diente():
    # corona arriba; una muela de dos raices, abierta por el frente
    corona = [[0.01, 5.0], [1.3, 5.5], [2.6, 5.6], [3.5, 4.6], [3.8, 3.0], [3.5, 1.4], [3.05, 0.3]]
    dentina = [[0.01, 4.0], [1.3, 4.3], [2.3, 4.2], [2.9, 3.4], [3.1, 2.4], [3.05, 1.2], [3.0, 0.25]]
    pulpa = [[0.01, 2.2], [0.8, 2.9], [1.5, 2.6], [1.6, 1.6], [1.4, 0.4], [1.2, -0.8]]
    corte = dict(a0=-200, a1=20)
    out = {}
    raiz = lambda s, r0, r1, y1: tubo([[s * 1.5, 0.2, 0], [s * 1.9, -3, 0], [s * 1.75, y1, 0]], [r0, r0 * 0.75, r1], 26, 40)

    def abierta(s, r0, r1, fin, r2, r3):
        """Raiz con el conducto a la vista: media caña."""
        P, I = tubo([[s * 1.5, 0.3, 0], [s * 1.9, -3, 0], [s * 1.75, fin, 0]], [r0, r0 * 0.75, r1], 40, 40, False)
        Q, _ = tubo([[s * 1.5, 0.3, 0], [s * 1.9, -3, 0], [s * 1.75, fin, 0]], [r2, r2 * 0.75, r3], 40, 40, False)
        z = np.vstack([P, Q])
        J = np.vstack([I, I[:, ::-1] + len(P)])
        atras = z[J].mean(1)[:, 2] < 0.12
        m = [(z, J[atras])]
        for lado in (0, 1):       # caras planas del corte
            filas = []
            for k in range(40):
                p, q = P[k * 40:(k + 1) * 40], Q[k * 40:(k + 1) * 40]
                sel = [i for i in range(40) if p[i, 2] < 0.12]
                e = max(sel, key=lambda i: (1 if lado else -1) * p[i, 0])
                filas.append((p[e], q[e]))
            F = V(filas).reshape(-1, 3)
            b = np.arange(39) * 2
            m.append((F, np.vstack([np.c_[b, b + 1, b + 3], np.c_[b, b + 3, b + 2]])))
        return unir(m)
    out["pulpa"] = unir([solido(pulpa, -180, 180), *[tubo([[s * 0.9, 0.4, 0], [s * 1.6, -1, 0], [s * 1.9, -3, 0], [s * 1.75, -7.4, 0]], [0.6, 0.45, 0.34, 0.14], 16, 40) for s in (-1, 1)]])
    out["dentina"] = unir([gajo(dentina, [[0.01, 2.35], [0.95, 3.05], [1.65, 2.75], [1.75, 1.6], [1.6, 0.8], [1.5, 0.25]], **corte), *[abierta(s, 1.45, 0.42, -7.4, 0.62, 0.17) for s in (-1, 1)]])
    out["esmalte"] = gajo(corona, dentina, **corte)
    out["cemento"] = unir([abierta(s, 1.6, 0.56, -7.6, 1.47, 0.44) for s in (-1, 1)])
    out["ligamento"] = unir([abierta(s, 1.8, 0.75, -7.9, 1.62, 0.58) for s in (-1, 1)])
    P, I = losa((-6, 6), (-2.8, 0.05), (-10.5, -1.0), lambda x, y: 0.25 * np.cos(x * 0.9), None, 60, 14)
    out["hueso_alveolar"] = np.c_[P[:, 0], P[:, 2], P[:, 1] - 0.9], I
    out["encia"] = gajo([[3.9, 1.6], [4.6, 0.6], [5.4, -0.3], [6.0, -1.0]], [[3.6, 1.5], [3.4, 0.4], [3.3, -0.4], [3.2, -1.0]], **corte)
    for k, dx, r in (("arteria", -0.12, 0.085), ("vena", 0.02, 0.1), ("nervio", 0.16, 0.08)):
        out[k] = unir([tubo([[s * 1.75 + dx * 0.6, -10.6, 0.3], [s * 1.75 + dx * 0.6, -7.6, 0.25], [s * 1.9 + dx, -3, 0.42], [s * 1.0 + dx, 0.2, 0.9], [s * 0.6 + dx * 2, 1.9, 1.35]], [r * 1.2, r, r, r, r * 0.6], 8, 60) for s in (-1, 1)])
    return out


def hueso():
    out = {}
    cania = [[2.6, 8.2], [1.75, 5.5], [1.5, 0], [1.75, -5.5], [2.6, -8.2]]
    dentro = [[2.35, 8.2], [1.2, 5.5], [0.95, 0], [1.2, -5.5], [2.35, -8.2]]
    corte = dict(a0=-215, a1=35)
    e = lambda k: V(k, float)
    out["medula_amarilla"] = solido([[0.01, 5.2], [0.85, 5.0], [0.8, 0], [0.85, -5.0], [0.01, -5.2]], -180, 180)
    out["endostio"] = gajo(e(dentro) - [0.01, 0], e(dentro) - [0.09, 0], **corte)
    out["hueso_compacto"] = gajo(cania, dentro, **corte)
    out["periostio"] = gajo(e(cania) + [0.16, 0], e(cania) + [0.04, 0], a0=-180, a1=0)
    for n, s in (("superior", 1), ("inferior", -1)):
        perfil = V([[2.6, 8.3], [3.4, 9.3], [3.5, 10.6], [2.6, 12.0], [0.01, 12.5]]) * [1, s]
        # tejido esponjoso: red de barras dentro de la punta
        red = V([[x, y, z] for x in np.arange(-3, 3.1, 0.62) for y in np.arange(6.4, 12.2, 0.62) for z in np.arange(-3, 1.3, 0.62)])
        pts = [p for p in red + azar.normal(0, 0.1, red.shape)
               if np.hypot(p[0], p[2]) < np.interp(p[1], [6, 8.3, 9.3, 10.6, 12.0, 12.5], [1.4, 2.3, 3.1, 3.2, 2.2, 0.1])]
        pts = V(pts)
        barras = []
        for i, p in enumerate(pts):
            d = np.linalg.norm(pts - p, axis=1)
            for j in np.argsort(d)[1:5]:
                if j > i and d[j] < 0.95:
                    barras.append(tubo([p, pts[j]], 0.11, 5))
        P, I = unir(barras)
        out[f"esponjoso_{n}"] = (P * [1, s, 1], I[:, ::s])
        P, I = bolas(pts[::2] + 0.3, 0.17, 7)
        out[f"medula_roja_{n}"] = (P * [1, s, 1], I[:, ::s])
        out[f"corteza_{n}"] = gajo(perfil, perfil * [0.94, 0.985], **corte)
        out[f"linea_{n}"] = gajo([[3.0, s * 8.75], [0.01, s * 8.55]], [[3.0, s * 8.6], [0.01, s * 8.4]], -200, 20)
        out[f"cartilago_{n}"] = gajo(perfil[2:] * [1.09, 1] + [0, s * 0.3], perfil[2:] * [1.01, 1.005], **corte)
    ost = []
    for x, y in ((-0.0, 0), (0.42, 0.1), (-0.42, 0.12), (0.2, 0.4), (-0.22, 0.42)):
        for r in (0.2, 0.14, 0.08):
            h = 1.7 + (0.2 - r) * 6
            ost.append(gajo([[r, 2.2 + h], [r, 2.2]], [[r - 0.045, 2.2 + h], [r - 0.045, 2.2]], -180, 180, 22))
            ost[-1] = ost[-1][0] + [1.95 + x, -1.2, 0.95 + y], ost[-1][1]
    out["osteonas"] = unir(ost)
    out["arteria_nutricia"] = unir([tubo([[3.8, -2.4, 1.0], [2.2, -1.9, 0.9], [1.2, -1.3, 0.7], [0.5, -0.6, 0.9]], [0.16, 0.15, 0.13, 0.12], 10, 30),
                                    tubo([[0.5, -0.6, 0.9], [0.3, 1.5, 0.95], [0.1, 4.6, 0.9]], [0.1, 0.08, 0.05], 8, 26), tubo([[0.5, -0.6, 0.9], [0.2, -2.6, 0.95], [0, -4.7, 0.9]], [0.1, 0.08, 0.05], 8, 26)])
    return out


def nefrona():
    g = V([-4, 6, 0])
    out = {"arteriola_aferente": tubo([[-9, 9.4, 0], [-7, 8.6, 0.1], [-5.4, 7.7, 0.1], g + [-0.4, 1.0, 0]], 0.42, 14, 40),
           "glomerulo": unir([ovillo(g, 1.55, 0.2, 9, 150, 1), ovillo(g, 1.2, 0.18, 7, 120, 3)]),
           "arteriola_eferente": tubo([g + [0.5, 1.0, 0], [-3.3, 8.2, 0.1], [-2.2, 9.3, 0.2], [-0.6, 9.2, 0.4]], 0.28, 12, 40)}
    P, I = gajo(huevo(2.35, 2.35), huevo(2.2, 2.2), -210, 30, 60)
    out["capsula_bowman"] = P + g, I
    enrolla = [[-4, 3.8, 0], [-3.6, 2.8, 0.3], [-2.4, 3.2, 0.9], [-1.6, 4.4, 0.8], [-0.7, 5.2, 0.1], [0.1, 4.4, -0.6], [-0.4, 3.3, -0.7], [-1.5, 2.6, -0.3], [-2.4, 1.7, 0.2], [-1.6, 0.9, 0.8], [-0.6, 1.2, 0.6], [-0.3, 0.0, 0]]
    out["tubulo_proximal"] = tubo(enrolla, 0.52, 16, 160)
    out["asa_descendente"] = tubo([[-0.3, 0, 0], [-0.4, -2, 0], [-0.4, -6, 0], [-0.3, -9.6, 0], [0.3, -10.6, 0]], [0.5, 0.34, 0.24, 0.24, 0.24], 12, 80)
    out["asa_ascendente"] = tubo([[0.3, -10.6, 0], [0.95, -9.6, 0], [1.05, -6, 0], [1.05, -2.5, 0], [1.0, 1, -0.2], [0.6, 6.4, -0.3], [-1.2, 7.9, -0.6], [-3.3, 7.85, -0.75]], [0.24, 0.25, 0.34, 0.42, 0.42, 0.42, 0.4, 0.38], 12, 130)
    out["macula_densa"] = bolas([[-3.75 + k * 0.28, 7.78 + (j - 1) * 0.24, -0.38 + 0.08 * j] for k in range(5) for j in range(3)], 0.17, 9)
    out["tubulo_distal"] = tubo([[-3.3, 7.85, -0.75], [-2.4, 6.9, -1.4], [-0.8, 6.8, -1.2], [0.4, 7.7, -0.6], [1.5, 7.0, 0.1], [1.9, 5.8, 0.6], [2.9, 5.6, 0.4], [3.5, 6.6, 0], [4.5, 6.9, 0]], 0.42, 14, 130)
    out["conducto_colector"] = unir([tubo([[4.8, 8.4, 0], [4.8, 2, 0], [4.8, -5, 0], [4.7, -11.6, 0]], [0.55, 0.62, 0.72, 0.9], 20, 60, False), tubo([[6.6, 5.4, 0.2], [5.6, 4.9, 0.1], [4.8, 4.2, 0]], 0.38, 12, 20)])
    red = [tubo([[-0.6, 9.2, 0.4], [0.9, 8.6, 1.2], [1.6, 6, 1.3], [0.8, 3.6, 1.2], [0.4, 0, 0.9]], [0.26, 0.22, 0.18, 0.16, 0.14], 9, 60)]
    for s in range(4):
        red.append(helice([-1.4 + 0.2 * s, 5.6 - s * 1.2, 0], [0.9, 4.8 - s * 1.2, 0], 1.25, 1.5, 0.1, 6))
    for x in (-0.95, 1.6):
        red.append(tubo([[0.4, 0, 0.9], [x, -2, 0.5], [x, -6, 0.4], [x * 0.8 + 0.1, -10.2, 0.3], [0.3, -11.2, 0.2]], [0.13, 0.12, 0.1, 0.1, 0.1], 7, 60))
    red += [tubo([[-0.95, y, 0.45], [0.3, y - 0.35, 0.8], [1.6, y, 0.45]], 0.075, 6, 12) for y in np.arange(-9, -1, 1.1)]
    out["capilares_peritubulares"] = unir(red)
    return out


def alveolos():
    out = {}
    dir_ = V([[0, -1, 0], [0.8, -0.5, 0.2], [-0.8, -0.5, 0.2], [0.15, -0.35, 0.95], [0.1, -0.35, -0.95], [0.7, 0.35, 0.6], [-0.7, 0.35, 0.6], [0.7, 0.35, -0.6], [-0.7, 0.35, -0.6], [0.95, 0.1, -0.2], [-0.95, 0.1, -0.2]], float)
    dir_ /= np.linalg.norm(dir_, axis=1, keepdims=True)
    sacos = V([[-3.6, -4.6, 0], [3.4, -4.4, 0], [0, -7.6, 0.4]])
    out["bronquiolo_terminal"] = tubo([[0, 10, 0], [0.1, 7, 0], [0, 4.6, 0]], [1.15, 1.05, 1.0], 24, 30, False)
    out["musculo_liso"] = helice([0, 9.6, 0], [0, 4.9, 0], 1.17, 9, 0.17, 7)
    out["bronquiolo_respiratorio"] = tubo([[0, 4.6, 0], [0, 2.8, 0], [0, 0.6, 0]], [1.0, 0.9, 0.8], 22, 24, False)
    out["conductos_alveolares"] = unir([tubo([[0, 0.8, 0], c * 0.45 + [0, -0.2, 0], c + [0, 1.6, 0] if abs(c[0]) > 1 else c + [0, 1.8, 0]], [0.75, 0.68, 0.7], 18, 26, False) for c in sacos])
    cerr = [c + d * 1.55 for c in sacos[[0, 2]] for d in dir_] + [V([x, y, z]) for x, y, z in ((1.25, 3.4, 0.2), (-1.2, 2.4, 0.3), (0.5, 1.8, 1.15), (-1.15, 3.7, -0.4))]
    out["alveolos"] = bolas(cerr, 1.05, 22)
    ab = []
    for d in dir_:          # el saco de la derecha se dibuja abierto
        P, I = gajo(huevo(1.05, 1.05, 18), huevo(0.93, 0.93, 18), -200, 20, 30)
        ab.append((P + sacos[1] + d * 1.55, I))
    P, I = unir(ab)
    out["alveolos_abiertos"] = P, I[(P[I].mean(1)[:, 2] < 0.75)]
    red = []
    for c in cerr[:22]:
        for k in range(3):
            e = azar.normal(0, 1, 3)
            red.append(anillo(c, 1.09, 0.075, e, 16))
    out["red_capilar"] = unir(red)
    out["arteriola_pulmonar"] = unir([tubo([[1.9, 10, 0.5], [1.7, 5, 0.8], [1.6, 1, 1.2], [-1, -1.6, 1.9], [-3.4, -2.6, 2.3]], [0.42, 0.38, 0.33, 0.24, 0.14], 12, 60), tubo([[1.6, 1, 1.2], [1.3, -3, 2.0], [0.4, -5.4, 2.7]], [0.28, 0.2, 0.12], 10, 30)])
    out["venula_pulmonar"] = unir([tubo([[-2.3, 10, 0.3], [-2.4, 5, 0.6], [-3.4, 0.5, 0.9], [-5.6, -2.6, 1.0], [-5.9, -4.4, 0.9]], [0.46, 0.42, 0.36, 0.26, 0.14], 12, 60), tubo([[-3.4, 0.5, 0.9], [-1.9, -4.6, 1.5], [-1.5, -7, 1.9]], [0.3, 0.22, 0.12], 10, 30)])
    c = sacos[1]
    out["neumocitos_2"] = bolas([c + [1.2, -1.3, 0.05], c + [-1.0, 0.6, -0.2], c + [0.4, -2.2, -0.3], c + [1.6, 0.9, 0], c + [-1.5, -0.9, -0.1]], 0.2, 12)
    m = c + V([0.1, 0.1, 0.2])
    out["macrofago"] = unir([esfera(m, [0.42, 0.36, 0.3], 16)] + [tubo([m, m + V([np.cos(a), np.sin(a), 0.1]) * 0.75], [0.17, 0.05], 7) for a in np.arange(0, 6.2, 0.9)])
    return out


def vellosidad():
    ext = [[4.6, -1.5], [2.7, -0.9], [2.35, 0.6], [2.3, 4], [2.2, 8], [1.6, 9.9], [0.7, 10.7], [0.01, 10.9]]
    inte = [[4.4, -1.9], [2.2, -1.4], [1.8, 0.5], [1.75, 4], [1.65, 7.8], [1.1, 9.3], [0.5, 10.0], [0.01, 10.15]]
    corte = dict(a0=-205, a1=25)
    out = {"epitelio": gajo(ext, inte, **corte)}
    mic = []
    for y in np.arange(0.4, 9.6, 0.42):
        r = np.interp(y, [0.6, 4, 8, 9.9], [2.35, 2.3, 2.2, 1.6])
        for a in np.radians(np.arange(-205, 26, 11)):
            d = V([np.cos(a), 0, np.sin(a)])
            mic.append(tubo([d * r + [0, y, 0], d * (r + 0.32) + [0, y, 0]], [0.065, 0.05], 5))
    out["microvellosidades"] = unir(mic)
    cal = []
    for y in np.arange(0.9, 9, 1.35):
        r = np.interp(y, [0.6, 4, 8, 9.9], [2.08, 2.03, 1.93, 1.35])
        for a in np.radians([-203, -150, -90, -30, 23]):
            cal.append(esfera([r * np.cos(a), y + (a % 0.7), r * np.sin(a)], [0.27, 0.4, 0.27], 12))
    out["celulas_caliciformes"] = unir(cal)
    out["vaso_quilifero"] = tubo([[0, -4.6, 0.1], [0, -1, 0.15], [0.05, 4, 0.2], [0, 8.4, 0.15], [0, 8.9, 0.15]], [0.45, 0.42, 0.45, 0.4, 0.1], 18, 50)
    art = [[-3.4, -4.7, 0.3], [-1.5, -3.6, 0.4], [-1.15, 0, 0.45], [-1.15, 5, 0.45], [-0.75, 8.7, 0.35]]
    ven = [[3.4, -4.9, 0.3], [1.5, -3.8, 0.4], [1.15, 0, 0.45], [1.15, 5, 0.45], [0.75, 8.7, 0.35]]
    out["arteriola"], out["venula"] = tubo(art, [0.3, 0.26, 0.22, 0.18, 0.13], 10, 60), tubo(ven, [0.34, 0.3, 0.26, 0.2, 0.13], 10, 60)
    red = [tubo([[-1.15, y, 0.45], [-0.6, y + 0.35, 0.95], [0, y + 0.15, 1.05], [0.6, y + 0.4, 0.95], [1.15, y + 0.1, 0.45]], 0.075, 6, 26) for y in np.arange(-0.4, 8.2, 0.85)]
    red += [tubo([[x, -0.3, 0.98], [x + 0.1, 4, 1.03], [x * 0.6, 8.6, 0.75]], 0.06, 6, 40) for x in (-0.5, 0.05, 0.55)]
    red.append(tubo([[-0.75, 8.7, 0.35], [0, 9.5, 0.45], [0.75, 8.7, 0.35]], 0.1, 7, 20))
    out["red_capilar"] = unir(red)
    crip, pan = [], []
    for x in (-3.9, 3.9):
        P, I = gajo([[0.95, -1.5], [0.9, -3], [0.85, -4.2], [0.01, -4.8]], [[0.42, -1.5], [0.38, -3], [0.35, -3.9], [0.01, -4.25]], -205, 25, 32)
        crip.append((P + [x, 0, 0], I))
        pan += [[x + 0.62 * np.cos(a), -4.05 + 0.1 * np.sin(3 * a), 0.62 * np.sin(a)] for a in np.radians([-200, -150, -90, -30, 20])]
    out["criptas"] = unir(crip)
    out["celulas_paneth"] = bolas(pan, 0.24, 12)

    def capa(y0, y1, g=0):
        P, I = losa((-5.6, 5.6), (-2.4, 2.4), (y0, y1), (lambda x, y: g * np.sin(x * 3)) if g else None, None, 60, 14)
        return np.c_[P[:, 0], P[:, 2], -P[:, 1]], I
    out["muscular_mucosa"], out["submucosa"] = capa(-5.15, -4.75, 0.05), capa(-6.8, -5.17)
    out["musculo_circular"], out["musculo_longitudinal"], out["serosa"] = capa(-8.1, -6.82), capa(-9.1, -8.12), capa(-9.35, -9.12)
    return out


def neurona():
    out = {"nucleo": esfera([-8, 2, 0.1], 0.95, 24), "nucleolo": esfera([-7.8, 2.15, 0.85], 0.3, 14)}
    P, I = esfera([0, 0, 0], 1, 64)
    b = 1 + 0.16 * np.sin(P[:, 0] * 4 + 1) * np.cos(P[:, 1] * 5) + 0.35 * np.clip(P[:, 0], 0, 1) ** 6
    P = P * b[:, None] * [2.1, 2.0, 1.6] + [-8, 2, 0]
    atras = P[I].mean(1)[:, 2] < 0.55
    out["soma"] = P, I[atras]
    dend, esp = [], []
    for k, (d, s) in enumerate((((-0.9, 0.7, 0.1), 1), ((-1, -0.1, 0.3), 2), ((-0.7, -0.9, 0), 3), ((-0.1, 1.1, 0.2), 4), ((0.1, -1.1, 0.2), 5), ((-0.5, 0.9, -0.6), 6), ((-0.6, -0.5, -0.7), 7))):
        d = V(d) / np.linalg.norm(d)
        m = ramas(V([-8, 2, 0]) + d * 1.7, V([-8, 2, 0]) + d * 4.4, 0.42, 3, 0.62, 0.8, s)
        dend.append(m)
        N = normales(*m)
        for j in azar.choice(len(m[0]), 26, False):
            esp.append(esfera(m[0][j] + N[j] * 0.1, 0.09, 7))
    out["dendritas"], out["espinas"] = unir(dend), unir(esp)
    eje = lambda x: V([x, 2 - 0.9 * np.sin((x + 6) * 0.22) - 0.06 * (x + 6), 0.25 * np.sin(x * 0.3)])
    out["cono_axonico"] = tubo([eje(-6.3), eje(-5.6), eje(-4.9)], [0.95, 0.5, 0.26], 18, 16)
    out["axon"] = tubo([eje(x) for x in np.linspace(-5, 13, 24)], 0.24, 12, 140)
    vainas, nucleos, nodos = [], [], []
    for x in np.arange(-4.4, 12, 2.9):
        vainas.append(tubo([eje(x + t * 2.5) for t in np.linspace(0, 1, 9)], [0.3, 0.55, 0.62, 0.62, 0.62, 0.62, 0.62, 0.55, 0.3], 20, 46))
        nucleos.append(esfera(eje(x + 1.25) + [0, 0.62, 0.1], [0.42, 0.17, 0.25], 14))
        nodos.append(tubo([eje(x + 2.55), eje(x + 2.85)], 0.29, 12))
    out["mielina"], out["celulas_schwann"], out["nodos_ranvier"] = unir(vainas), unir(nucleos), unir(nodos)
    fin = eje(13)
    ter, bot, ves = [], [], []
    for a, q in ((0.9, 0.2), (0.3, 0.7), (-0.35, 0.3), (-0.95, -0.2)):
        p = fin + V([2.6, a * 2.6, q])
        ter.append(tubo([fin, fin + [1.2, a * 0.9, q * 0.5], p], [0.2, 0.15, 0.12], 9, 20))
        bot.append(esfera(p + [0.2, 0, 0], [0.42, 0.46, 0.42], 18))
        ves += list(p + [0.45, 0, 0.12] + azar.normal(0, 1, (9, 3)) * [0.06, 0.2, 0.16])
    out["ramas_terminales"], out["botones"] = unir(ter), unir(bot)
    out["neurotransmisores"] = bolas(V(ves) + [0.35, 0, 0], 0.075, 8)
    P, I = esfera([0, 0, 0], 1, 40)
    out["neurona_siguiente"] = P * (1 + 0.1 * np.sin(P[:, 1:2] * 6)) * [1.5, 4.0, 1.5] + fin + [5.1, 0, 0.2], I
    mit = []
    for c in ([-9.3, 2.9, 0.4], [-8.9, 0.9, 0.5], [-6.7, 1.2, 0.5], [-7.0, 3.1, 0.4], [-9.5, 1.7, 0.5]):
        mit.append(esfera(c, [0.34, 0.17, 0.17], 12))
    out["mitocondrias"] = unir(mit)
    out["reticulo"] = unir([tubo([V([-8, 2, 0.35]) + (1.18 + 0.17 * k) * V([np.cos(a), np.sin(a), 0]) for a in np.linspace(2.4 + k * 0.2, 5.4 - k * 0.15, 12)], 0.06, 6, 40) for k in range(3)])
    return out


def ovario():
    corte = dict(a0=-180, a1=0)
    out = {}

    def girar(m, c=(0, 0, 0)):          # el eje largo va de lado a lado
        P, I = m
        return np.c_[P[:, 1], -P[:, 0], P[:, 2]] + V(c), I
    out["medula"] = girar(gajo(huevo(2.7, 5.2), huevo(0.02, 5.2), -180, 0))
    out["corteza"] = girar(gajo(huevo(4.7, 7.6), huevo(2.75, 5.25), **corte))
    out["tunica_albuginea"] = girar(gajo(huevo(4.92, 7.85), huevo(4.72, 7.62), **corte))
    out["epitelio_superficial"] = girar(gajo(huevo(5.05, 8.0), huevo(4.94, 7.88), **corte))
    z = 0.35
    en = lambda a, k=1.0: V([np.cos(np.radians(a)) * 6.4 * k, np.sin(np.radians(a)) * 3.7 * k, z])
    out["foliculos_primordiales"] = bolas([en(a, 1.08) + azar.normal(0, 0.08, 3) * [1, 1, 0.3] for a in np.arange(150, 212, 7)], 0.2, 12)
    out["foliculos_primarios"] = unir([esfera(en(a), 0.42, 18) for a in (132, 118)] + [anillo(en(a) + [0, 0, 0.1], 0.42, 0.09, (0, 0, 1)) for a in (132, 118)])
    c = en(94, 0.98)
    media = lambda r, r2: gajo(huevo(r, r, 20), huevo(r2, r2, 20), -200, 20, 36)
    P, I = media(0.85, 0.6)
    out["foliculo_secundario"] = unir([(P + c, I), esfera(c + [-0.15, 0.1, 0.1], 0.3, 16)])
    g = V([3.3, 2.0, 0.3])
    P, I = media(2.0, 1.62)
    out["foliculo_graaf"] = P + g, I
    P, I = media(1.6, 1.42)
    cel = [g + V([1.05, 0.55, 0.1]) + d for d in azar.normal(0, 0.2, (26, 3))]
    out["celulas_granulosas"] = unir([(P + g, I), bolas(cel, 0.17, 9)])
    out["antro"] = esfera(g + [0, 0, -0.35], [1.38, 1.38, 0.9], 28)
    o = g + V([0.85, 0.4, 0.45])
    out["ovulo"] = esfera(o, 0.36, 20)
    out["zona_pelucida"] = anillo(o, 0.44, 0.08, (0, 0, 1), 28)
    P, I = esfera([0, 0, 0], 1, 48)
    b = 1 + 0.09 * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 9) * np.hypot(P[:, 0], P[:, 1])
    out["cuerpo_luteo"] = P * b[:, None] * [1.75, 1.35, 0.9] + [2.6, -2.45, 0.1], I
    out["cuerpo_blanco"] = P * b[:, None] * [0.85, 0.6, 0.5] + [-1.6, -3.55, 0.3], I
    for k, y, s in (("arteria", 0.3, 5), ("vena", -0.5, 9)):
        r = 0.32 if k == "arteria" else 0.4
        out[k] = unir([tubo([[-9.6, y * 1.6, 0.2], [-7.6, y * 1.4, 0.3], [-5, y, 0.35]], r, 12, 24), *[ramas([-5, y, 0.35], q, r * 0.7, 2, 0.5, 0.5, s + i) for i, q in enumerate(([-2.4, y + 0.9, 0.4], [-1.6, y - 0.4, 0.4], [-2.8, y - 1.0, 0.4]))]])
        P, I = out[k]
        out[k] = P * [1, 1, 0.4] + [0, 0, 0.25], I
    return out


def testiculo():
    corte = dict(a0=-200, a1=20)
    out = {"tunica_vaginal": gajo(huevo(4.35, 6.0), huevo(4.2, 5.85), **corte), "tunica_albuginea": gajo(huevo(4.12, 5.75), huevo(3.85, 5.45), **corte)}
    hilio = V([-2.7, 0.8, 0])
    tab, tub = [], []
    ang = np.radians(np.linspace(-128, 118, 9))
    borde = lambda a, k=1.0: V([3.7 * np.cos(a) * k, 5.25 * np.sin(a) * k, 0])
    for i, a in enumerate(ang):
        tab.append(tubo([hilio, (hilio + borde(a)) / 2, borde(a)], [0.1, 0.1, 0.14], 8, 14))
    for i, (a, b) in enumerate(zip(ang[:-1], ang[1:])):
        m = (a + b) / 2
        fin, ini = borde(m, 0.9), hilio + (borde(m) - hilio) * 0.22
        lar = np.linalg.norm(fin - ini)
        t = np.linspace(0, 1, 90)
        d = (fin - ini) / lar
        n = V([-d[1], d[0], 0])
        ancho = (0.12 + 0.95 * t) * lar * np.sin((b - a) / 2) * 0.72
        pts = ini + np.outer(t * lar, d) + np.outer(np.sin(t * 2 * np.pi * 8) * ancho, n) + np.outer(0.28 * np.cos(t * 2 * np.pi * 12), [0, 0, 1])
        tub.append(tubo(pts, 0.17, 8, 260))
        tub.append(tubo(pts * [1, 1, -1] + [0, 0, -0.75], 0.17, 8, 260))
    out["tabiques"], out["tubulos_seminiferos"] = unir(tab), unir(tub)
    red = []
    for k in range(16):
        p = hilio + azar.normal(0, 1, 3) * [0.22, 0.85, 0.2]
        q = hilio + azar.normal(0, 1, 3) * [0.22, 0.85, 0.2]
        red.append(tubo([p, (p + q) / 2 + azar.normal(0, 0.15, 3), q], 0.11, 7, 12))
    out["red_testicular"] = unir(red)
    out["conductillos_eferentes"] = unir([helice(hilio + [-0.1, 0.4 + k * 0.25, 0.1], [-4.3 + k * 0.28, 4.4 + k * 0.42, 0], 0.16, 7, 0.1, 6) for k in range(5)])

    def enrollado(puntos, r, vueltas, g):
        Q = V(puntos, float)
        from scipy.interpolate import make_interp_spline
        t = np.linspace(0, 1, vueltas * 9)
        c = make_interp_spline(np.linspace(0, 1, len(Q)), Q, k=2)(t)
        R = np.interp(t, np.linspace(0, 1, len(r)), r)
        T = np.gradient(c, axis=0)
        T /= np.linalg.norm(T, axis=1, keepdims=True)
        n = np.cross(T, [0, 0, 1.0])
        a = t * vueltas * 2 * np.pi
        return tubo(c + (np.cos(a) * R)[:, None] * n + (np.sin(a) * R)[:, None] * [0, 0, 1.0], g, 7, vueltas * 18)
    out["cabeza_epididimo"] = enrollado([[-3.0, 6.6, 0], [-4.3, 5.6, 0], [-4.9, 4.0, 0]], [0.5, 0.8, 0.6], 22, 0.14)
    out["cuerpo_epididimo"] = enrollado([[-4.9, 4.0, 0], [-5.3, 0.5, 0], [-4.7, -3.2, 0]], [0.55, 0.4, 0.42], 34, 0.14)
    out["cola_epididimo"] = enrollado([[-4.7, -3.2, 0], [-3.9, -5.0, 0], [-2.6, -6.1, 0]], [0.45, 0.65, 0.4], 18, 0.17)
    out["conducto_deferente"] = tubo([[-2.6, -6.1, 0], [-4.2, -6.4, -0.3], [-6.1, -4.6, -0.4], [-6.5, 0, -0.4], [-5.9, 5, -0.4], [-5.3, 9.5, -0.4]], 0.32, 14, 80)
    out["arteria_testicular"] = helice([-4.0, 9.5, 0.3], [-3.3, 2.2, 0.5], 0.3, 4, 0.17, 9)
    v = [helice([-4.3 + 0.45 * k, 9.5, 0.3 - 0.25 * k], [-3.6 + 0.25 * k, 3.0, 0.4 - 0.2 * k], 0.45, 5 + k, 0.13, 8) for k in range(3)]
    out["plexo_venoso"] = unir(v)
    out["leydig"] = bolas([borde(a, k) + [0, 0, 0.42] for a in ang[1:-1] for k in (0.45, 0.7)], 0.13, 9)
    return out


MODELOS = {"piel": piel, "diente": diente, "hueso": hueso, "nefrona": nefrona, "alveolos": alveolos, "vellosidad": vellosidad,
           "neurona": neurona, "ovario": ovario, "testiculo": testiculo}

if __name__ == "__main__":
    d = os.path.join(sys.argv[1], "salida", "ampliado")
    os.makedirs(d, exist_ok=True)
    meta, po, io = [], 0, 0
    with open(os.path.join(d, "p.bin"), "wb") as fp, open(os.path.join(d, "i.bin"), "wb") as fi:
        for grupo, f in MODELOS.items():
            for clave, (P, I) in f().items():
                fp.write((P / 100).astype("<f4").tobytes())
                fi.write(I.astype("<u4").tobytes())
                meta.append({"clave": f"{grupo}_{clave}", "grupo": grupo, "v": len(P), "t": len(I), "po": po, "io": io})
                po += len(P)
                io += len(I)
            print(grupo, sum(m["t"] for m in meta if m["grupo"] == grupo), sum(m["grupo"] == grupo for m in meta))
    json.dump(meta, open(os.path.join(d, "m.json"), "w"))
