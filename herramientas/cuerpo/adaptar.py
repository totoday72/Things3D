"""Calcula como pasan los puntos del atlas del hombre al cuerpo de la mujer: python3 adaptar.py TRABAJO

Usa lo que dejo leer.mjs. Escribe TRABAJO/svF.npy (los mismos puntos en la mujer), warp.npz (atlas -> BodyParts3D)
y bp3d/ (las valvas del corazon de BodyParts3D).
"""
import gzip
import json
import os
import re
import sys

import numpy as np
from scipy.interpolate import RBFInterpolator
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree

TRABAJO = sys.argv[1]
en = lambda *p: os.path.join(TRABAJO, *p)
np.seterr(over="ignore")


def cargar(d):
    P = np.fromfile(en(d, "p.bin"), "f4").reshape(-1, 3).astype("f8")
    I = np.fromfile(en(d, "i.bin"), "u4").reshape(-1, 3).astype("i8")
    return {m["name"]: (P[m["po"] // 3:][:m["v"]], I[m["io"] // 3:][:m["t"]]) for m in json.load(open(en(d, "m.json")))}


def bodyparts():
    """BodyParts3D completo, del paquete @dagno/anatomy-model."""
    raiz = en("node_modules", "@dagno", "anatomy-model", "model")
    atlas = json.load(open(os.path.join(raiz, "atlas.json")))
    trozos = [gzip.open(os.path.join(raiz, c["gzip"])).read() for c in atlas["chunks"]]
    out = []
    for p in atlas["parts"]:
        b, n = trozos[p["chunk"]], p["indexCount"]
        P = np.frombuffer(b, "f4", p["vertexCount"] * 3, p["positions"]).reshape(-1, 3).astype("f8")
        for t, ancho in (("u4", 4), ("u2", 2)):
            if p["indices"] + n * ancho <= len(b):
                I = np.frombuffer(b, t, n, p["indices"])
                if I.max() < p["vertexCount"]:
                    break
        out.append((p["name"], P, I.reshape(-1, 3).astype("i8")))
    return out


def huella(P, I, vueltas=14):
    """Un numero por vertice que depende solo de como esta conectado (Weisfeiler-Lehman)."""
    n = len(P)
    e = np.vstack([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]])
    A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)).tocsr()
    A.data[:] = 1
    B = A.T.tocsr()
    u = np.uint64
    h = (np.asarray(A.sum(1)).ravel() * 131 + np.asarray(B.sum(1)).ravel()).astype("u8")

    def mezcla(x):
        x = (x ^ (x >> u(30))) * u(0xbf58476d1ce4e5b9)
        x = (x ^ (x >> u(27))) * u(0x94d049bb133111eb)
        return x ^ (x >> u(31))
    (Ar, Ac), (Br, Bc) = A.nonzero(), B.nonzero()
    for _ in range(vueltas):
        m = mezcla(h + u(0x9e3779b97f4a7c15))
        a, b = np.zeros(n, "u8"), np.zeros(n, "u8")
        np.add.at(a, Ar, m[Ac])
        np.add.at(b, Br, mezcla(m[Bc] + u(7)))
        h = mezcla(h * u(31) + a + b * u(17))
    return h


def parejas():
    """Los dos cuerpos de open-anatomy-3d salen de las mismas mallas: se emparejan vertice con vertice."""
    om, of = cargar("om"), cargar("of")
    M, F = [], []
    for k in om:
        if k not in of or k == "skin" or len(om[k][0]) != len(of[k][0]):
            continue
        (ua, ia, ca), (ub, ib, cb) = (np.unique(huella(*x), return_index=True, return_counts=True) for x in (om[k], of[k]))
        _, x, y = np.intersect1d(ua[ca == 1], ub[cb == 1], return_indices=True)
        M.append(om[k][0][ia[ca == 1][x]])
        F.append(of[k][0][ib[cb == 1][y]])
    return np.vstack(M), np.vstack(F)


def candidatos(clave):
    n, lado = clave.split(".")[1], ""
    if n[-2:] in ("_l", "_r"):
        n, lado = n[:-2], {"l": "left ", "r": "right "}[n[-1]]
    n = n.replace("_", " ")
    return [lado + q for q in (n, n.replace(" bone", ""), n.replace(" muscle", ""), n.replace(" body", ""))]


def afin(a, b, vueltas=25):
    """Acerca a hacia b con un ajuste afin por puntos mas cercanos, partiendo de sus cajas."""
    centro = lambda x: (x.min(0) + x.max(0)) / 2
    x = (a - centro(a)) * (np.ptp(b, 0) / np.maximum(np.ptp(a, 0), 1e-5)).clip(0.6, 1.6) + centro(b)
    tb = cKDTree(b)
    for _ in range(vueltas):
        d1, j = tb.query(x)
        d2, i = cKDTree(x).query(b)
        A, B, d = np.vstack([x, x[i]]), np.vstack([b[j], b]), np.r_[d1, d2]
        w = np.exp(-(d / (np.median(d) * 3 + 1e-6)) ** 2)[:, None]
        H = np.c_[A, np.ones(len(A))]
        r = 1e-3 * w.sum() * np.diag([1e-3, 1e-3, 1e-3, 0])
        X = np.linalg.solve((H * w).T @ H + r, (H * w).T @ B + r @ np.vstack([np.eye(3), np.zeros(3)]))
        x = H @ X
    return x, tb.query(x)[0]


def aligerar(A, B, paso):
    u = np.unique((A / paso).round().astype(int), axis=0, return_index=True)[1]
    return A[u], B[u]


def por_partes(f, P):
    return np.vstack([f(P[i:i + 50000]) for i in range(0, len(P), 50000)])


bp = bodyparts()
hojas = [(n, P, I) for n, P, I in bp if "leaflet" in n.lower()]
os.makedirs(en("bp3d"), exist_ok=True)
meta, a, b = [], 0, 0
with open(en("bp3d", "p.bin"), "wb") as fp, open(en("bp3d", "i.bin"), "wb") as fi:
    for n, P, I in hojas:
        meta.append({"name": n, "v": len(P), "t": len(I), "po": a, "io": b})
        a, b = a + P.size, b + I.size
        fp.write(P.astype("<f4").tobytes())
        fi.write(I.astype("<u4").tobytes())
json.dump(meta, open(en("bp3d", "m.json"), "w"))

hacia_mujer = RBFInterpolator(*aligerar(*parejas(), 0.004), neighbors=40, kernel="linear", smoothing=1e-4)

# el atlas (Z-Anatomy) y BodyParts3D tienen casi las mismas piezas, en otra postura: se alinean por nombre
por_nombre = {}
for n, P, _ in bp:
    por_nombre.setdefault(n.lower(), []).append(P)
S, T = [], []
for clave, (a, _) in cargar("svs").items():
    if clave.startswith(("regions", "insertions", "joints")):
        continue
    if clave.startswith(("cardiovascular", "nervous")) and not re.search("heart|ventricle|atrium|gyrus|thalamus|pons|midbrain|putamen|caudate|cornea|sclera|lens", clave):
        continue
    b = next((por_nombre[q][0] for q in candidatos(clave) if len(por_nombre.get(q, ())) == 1), None)
    if b is None:
        continue
    talla = np.ptp(b, 0) / np.maximum(np.ptp(a, 0), 1e-5)
    if talla.max() > 1.5 or talla.min() < 0.68:
        continue
    x, error = afin(a, b)
    if np.median(error) > 0.004:
        continue
    i = np.random.RandomState(0).choice(len(a), min(len(a), 60 if clave.startswith("skeletal") else 25), False)
    S.append(a[i])
    T.append(x[i])
S, T = aligerar(np.vstack(S), np.vstack(T), 0.003)
hacia_bp = RBFInterpolator(S, T, neighbors=80, kernel="linear", smoothing=3e-3)
print(len(S), "puntos de control; error mediano", round(np.median(np.linalg.norm(hacia_bp(S) - T, axis=1)) * 1000, 2), "mm")
P = np.fromfile(en("svs", "p.bin"), "f4").reshape(-1, 3).astype("f8")
np.savez(en("warp.npz"), S=S, T=T)
np.save(en("svF.npy"), por_partes(hacia_mujer, por_partes(hacia_bp, P)).astype("f4"))
