"""Figuras y operaciones de mallas: (puntos, triangulos) con numpy."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components, dijkstra
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree


def unir(mallas):
    P, I, n = [], [], 0
    for p, i in mallas:
        P.append(p)
        I.append(i + n)
        n += len(p)
    return np.vstack(P), np.vstack(I)


def soldar(P, I, paso=2e-5):
    """Une los vertices repetidos y quita los triangulos sin area."""
    _, a, b = np.unique((P / paso).round().astype("i8"), axis=0, return_index=True, return_inverse=True)
    J = b.ravel()[I]
    J = J[(J[:, 0] != J[:, 1]) & (J[:, 1] != J[:, 2]) & (J[:, 0] != J[:, 2])]
    return compactar(P[a], J)


def compactar(P, I):
    u, j = np.unique(I, return_inverse=True)
    return P[u], j.reshape(-1, 3)


def aristas(I):
    return np.vstack([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]])


def grafo(P, I):
    e = aristas(I)
    d = np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1) + 1e-9
    g = sp.coo_matrix((d, (e[:, 0], e[:, 1])), (len(P), len(P))).tocsr()
    return g.maximum(g.T)


def normales(P, I):
    n = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
    N = np.zeros_like(P)
    for k in range(3):
        np.add.at(N, I[:, k], n)
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)


def laplaciano(P, I):
    g = grafo(P, I)
    g.data[:] = 1
    return sp.diags(1 / np.maximum(np.asarray(g.sum(1)).ravel(), 1)) @ g - sp.identity(len(P))


def rellenar(P, I, libres, grado=1):
    """Recalcula los vertices libres como una superficie tensa (1) o suave (2) entre los demas."""
    L = laplaciano(P, I).tocsr()
    A = L if grado == 1 else L.T @ L
    A = A[libres]
    # el termino pequeno deja en su lugar los pedazos sueltos, que no tocan ningun borde
    e = 1e-7
    B = -A[:, ~libres] @ P[~libres] - e * P[libres] * (1 if grado == 1 else -1)
    P = P.copy()
    P[libres] = spsolve((A[:, libres] - (1 if grado == 1 else -1) * e * sp.identity(libres.sum())).tocsc(), B).reshape(-1, 3)
    return P


def suavizar(P, I, veces=5, fuerza=0.5):
    L = laplaciano(P, I)
    for _ in range(veces):
        P = P + fuerza * (L @ P)
        P = P - (fuerza + 0.03) * (L @ P)
    return P


def desplazar(P, I, d, vueltas=3):
    """Copia paralela a la distancia d (negativa: hacia adentro)."""
    N = normales(P, I)
    L = laplaciano(P, I)
    for _ in range(vueltas):
        N = N + 0.5 * (L @ N)
        N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    return P + N * d, I


def recortar(P, I, quedan):
    """Conserva los triangulos cuyos tres vertices cumplen."""
    return compactar(P, I[quedan[I].all(1)])


def cortar(P, I, f):
    """Conserva la parte donde f, un valor por vertice, es positivo, y corta los triangulos del borde."""
    P, f = list(P), np.asarray(f, float)
    nuevos, T = {}, []

    def cruce(a, b):
        k = (min(a, b), max(a, b))
        if k not in nuevos:
            t = f[k[0]] / (f[k[0]] - f[k[1]])
            P.append(P[k[0]] * (1 - t) + P[k[1]] * t)
            nuevos[k] = len(P) - 1
        return nuevos[k]

    for t in I:
        s = f[t] > 0
        n = s.sum()
        if n == 3:
            T.append(t)
        elif n:
            k = int(np.argmax(s if n == 1 else ~s))
            a, b, c = t[k], t[(k + 1) % 3], t[(k + 2) % 3]
            ab, ac = cruce(a, b), cruce(a, c)
            T += [[a, ab, ac]] if n == 1 else [[ab, b, c], [ab, c, ac]]
    return compactar(np.array(P), np.array(T))


def componentes(P, I):
    c = connected_components(grafo(P, I), False)[1][I[:, 0]]
    return [compactar(P, I[c == k]) for k in np.unique(c)]


def geodesica(P, I, desde):
    d = dijkstra(grafo(P, I), False, desde)
    return d.min(0) if d.ndim > 1 else d


def afuera(P, I):
    """Triangulos de la cara exterior: su normal no vuelve a tocar la malla."""
    A, B, C = P[I[:, 0]], P[I[:, 1]], P[I[:, 2]]
    n = np.cross(B - A, C - A)
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-15
    o = (A + B + C) / 3 + n * 2e-5
    e1, e2 = B - A, C - A
    libre = np.ones(len(I), bool)
    for k in range(len(I)):
        h = np.cross(n[k], e2)
        a = (e1 * h).sum(1)
        with np.errstate(all="ignore"):
            f = 1 / a
            s = o[k] - A
            u = f * (s * h).sum(1)
            q = np.cross(s, e1)
            v = f * (q @ n[k])
            t = f * (e2 * q).sum(1)
        libre[k] = not ((np.abs(a) > 1e-14) & (u > 0) & (v > 0) & (u + v < 1) & (t > 1e-5)).any()
    return libre


# ---------- Figuras ----------
def torno(perfil, lados=48, cerrado=False):
    """Solido de revolucion alrededor de z. perfil: [radio, z]."""
    r = np.array(perfil, float)
    m = len(r)
    a = np.arange(lados) * 2 * np.pi / lados
    P = np.stack([np.outer(r[:, 0], np.cos(a)), np.outer(r[:, 0], np.sin(a)), np.repeat(r[:, 1:], lados, 1)], -1).reshape(-1, 3)
    I = []
    for i in range(m if cerrado else m - 1):
        j = (i + 1) % m
        for k in range(lados):
            q = (k + 1) % lados
            I += [[i * lados + k, i * lados + q, j * lados + q], [i * lados + k, j * lados + q, j * lados + k]]
    return P, np.array(I)


def casquete(r1, r2, a0, a1, lados=48, pasos=20, centro=0.0):
    """Capa esferica entre dos radios, del angulo a0 al a1 (grados desde +z)."""
    t = np.radians(np.linspace(a0, a1, pasos))
    fuera = [[r1 * np.sin(x), centro + r1 * np.cos(x)] for x in t]
    dentro = [[r2 * np.sin(x), centro + r2 * np.cos(x)] for x in t[::-1]]
    P, I = torno(fuera + dentro, lados, True)
    return P, I[:, ::-1]


def esfera(centro, r, lados=16):
    t = np.linspace(0.001, np.pi - 0.001, max(6, lados // 2 + 1))
    P, I = torno(np.c_[np.sin(t), np.cos(t)], lados)
    return P * np.asarray(r) + centro, I[:, ::-1]


def tubo(puntos, r, lados=8, tramos=None, tapas=True):
    """Tubo suave por los puntos. r: numero o un radio por punto."""
    Q = np.asarray(puntos, float)
    r = np.broadcast_to(np.asarray(r, float), (len(Q),)).copy()
    if len(Q) > 2 or tramos:
        from scipy.interpolate import PchipInterpolator, make_interp_spline
        t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1) + 1e-9)]
        u = np.linspace(0, t[-1], tramos or len(Q) * 5)
        curva = make_interp_spline(t, Q, k=min(3, len(Q) - 1))
        r = PchipInterpolator(t, r)(u)
        Q = curva(u)
    T = np.gradient(Q, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
    n = np.cross(T[0], [0.3, 0.5, 0.8])
    n /= np.linalg.norm(n)
    a = np.arange(lados) * 2 * np.pi / lados
    anillos = []
    for q, d, k in zip(Q, T, r):
        n = n - d * (n @ d)
        n /= np.linalg.norm(n)
        anillos.append(q + k * (np.outer(np.cos(a), n) + np.outer(np.sin(a), np.cross(d, n))))
    m = len(Q)
    i, k = np.meshgrid(np.arange(m - 1), np.arange(lados), indexing="ij")
    i, k, q = i.ravel(), k.ravel(), (k.ravel() + 1) % lados
    I = np.vstack([np.c_[i * lados + k, i * lados + q, (i + 1) * lados + q], np.c_[i * lados + k, (i + 1) * lados + q, (i + 1) * lados + k]])
    P = np.vstack(anillos)
    if tapas:
        P = np.vstack([P, Q[:1], Q[-1:]])
        b = np.arange(lados)
        I = np.vstack([I, np.c_[(b + 1) % lados, b, np.full(lados, m * lados)],
                       np.c_[(m - 1) * lados + b, (m - 1) * lados + (b + 1) % lados, np.full(lados, m * lados + 1)]])
    return P, I


def losa(x, y, z, fz=None, fz2=None, n=24, m=16):
    """Bloque con caras de arriba y abajo onduladas. fz(x, y) se suma arriba y fz2, abajo."""
    u = np.linspace(x[0], x[1], n)
    v = np.linspace(y[0], y[1], m)
    U, V = np.meshgrid(u, v, indexing="ij")
    arriba = np.stack([U, V, z[1] + (fz(U, V) if fz else 0 * U)], -1).reshape(-1, 3)
    abajo = np.stack([U, V, z[0] + (fz2(U, V) if fz2 else 0 * U)], -1).reshape(-1, 3)
    I, k = [], n * m
    for i in range(n - 1):
        for j in range(m - 1):
            a, b, c, d = i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1
            I += [[a, b, c], [a, c, d], [k + a, k + c, k + b], [k + a, k + d, k + c]]
    borde = [i * m for i in range(n)] + [(n - 1) * m + j for j in range(1, m)] + [i * m + m - 1 for i in range(n - 2, -1, -1)] + [j for j in range(m - 2, 0, -1)]
    # las caras laterales no comparten vertices con las otras, para que las aristas queden vivas
    P = np.vstack([arriba, abajo, arriba[borde], abajo[borde]])
    b0, b1, q = 2 * k, 2 * k + len(borde), len(borde)
    for a in range(q):
        c = (a + 1) % q
        I += [[b0 + a, b1 + a, b1 + c], [b0 + a, b1 + c, b0 + c]]
    return P, np.array(I)


def cerca(P, punto):
    return P[cKDTree(P).query(punto)[1]]


def dividir(P, I):
    """Parte cada triangulo en cuatro."""
    lados = np.sort(np.vstack([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1)
    u, k = np.unique(lados, axis=0, return_inverse=True)
    a, b, c = k.reshape(3, -1) + len(P)
    return np.vstack([P, P[u].mean(1)]), np.vstack([np.c_[I[:, 0], a, c], np.c_[a, I[:, 1], b], np.c_[c, b, I[:, 2]], np.c_[a, b, c]])
