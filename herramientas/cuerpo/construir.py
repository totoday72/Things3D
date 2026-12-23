"""Junta las mallas de cada pieza, para el hombre y la mujer.

python3 herramientas/cuerpo/construir.py TRABAJO
TRABAJO tiene lo que dejan leer.mjs y adaptar.py. Escribe TRABAJO/salida/{hombre,mujer}/, que empacar.mjs reduce y comprime.
"""
import collections
import json
import os
import re
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, "..", "..")]
import extras  # noqa: E402
import huesos_mujer  # noqa: E402
import piel  # noqa: E402
from formas import compactar, dividir, soldar, tubo, unir  # noqa: E402
from modelos.cuerpo.fichas import GRUPOS, leer  # noqa: E402

TRABAJO = sys.argv[1]
VASOS = {"arterias": "cardiovascular", "venas": "cardiovascular", "nervios": "nervous"}
SOLO_HOMBRE = re.compile("penis|penile|testi|scrot|prostat|ductus_deferens|cremaster|deferential|seminal|epididym|ejaculat|dorsal_nerve_of_p|bulb_of_p")
FUERA = re.compile("penis|penile|scrot|cremaster|dorsal_nerve_of_p|bulb_of_p|testi")
# Organos completos: piezas de otros grupos, por clave o por seccion.
JUNTAR = {
    "cerebro_entero": lambda p: p["grupo"] == "encefalo" and p["seccion"] not in ("Tronco del encéfalo", "Cerebelo", "Meninges"),
    "cerebelo_entero": lambda p: p["grupo"] == "encefalo" and p["seccion"] == "Cerebelo",
    "tronco_entero": lambda p: p["grupo"] == "encefalo" and p["seccion"] == "Tronco del encéfalo",
    "laringe_entera": lambda p: p["grupo"] == "respiratorio" and re.search("laringe|Cuerdas", p["seccion"]),
    "bronquios_enteros": lambda p: "bronch" in p["clave"] or p["clave"].startswith("bronquio_"),
    "pulmon_entero_r": lambda p: "of_right_lung" in p["clave"] and "lobe" in p["clave"],
    "pulmon_entero_l": lambda p: "of_left_lung" in p["clave"] and "lobe" in p["clave"],
    "corazon_entero": lambda p: p["grupo"] == "corazon" and re.search("Cavidades|coronarias|Venas del", p["seccion"]),
    "utero_entero": lambda p: p["clave"] in ("uterus", "utero_cuello"),
    "trompa_entera_l": lambda p: re.match("trompa_.*_l$", p["clave"]), "trompa_entera_r": lambda p: re.match("trompa_.*_r$", p["clave"]),
}


def leer_mallas(carpeta):
    lee = lambda n, t: np.fromfile(os.path.join(TRABAJO, carpeta, n), t).reshape(-1, 3)
    m = json.load(open(os.path.join(TRABAJO, carpeta, "m.json")))
    return m, lee("p.bin", "f4").astype("f8"), lee("i.bin", "u4").astype("i8")


META, PUNTOS, TRIS = leer_mallas("svs")
PUNTOS_MUJER = np.load(os.path.join(TRABAJO, "svF.npy")).astype("f8")
MANIFIESTO = {k["id"]: k for k in json.load(open(os.path.join(TRABAJO, "manifest.json")))["structures"]}
POR_NOMBRE = {m["name"].split(".", 1)[1]: m for m in META}


def enderezar(P):
    """En los datos de origen, el interior de la cabeza de la mujer esta girado respecto a su piel: se endereza."""
    ojo = lambda l: (lambda m: P[m["po"] // 3:m["po"] // 3 + m["v"]].mean(0))(POR_NOMBRE[f"sclera_{l}"])
    a, b = ojo("l"), ojo("r")
    g = np.arctan2(a[2] - b[2], a[0] - b[0])
    centro = np.array([(a[0] + b[0]) / 2, 0, (a[2] + b[2]) / 2 - 0.075])
    w = np.clip((P[:, 1] - 1.36) / 0.09, 0, 1)
    w = (w * w * (3 - 2 * w))
    q, ang = P - centro, w * g
    x = q[:, 0] * np.cos(ang) + q[:, 2] * np.sin(ang)
    z = -q[:, 0] * np.sin(ang) + q[:, 2] * np.cos(ang)
    # el eje de giro queda en el plano medio
    out = np.c_[x + centro[0] + 0, P[:, 1], z + centro[2]]
    ojos = [(lambda m: out[m["po"] // 3:m["po"] // 3 + m["v"]].mean(0))(POR_NOMBRE[f"sclera_{l}"]) for l in "lr"]
    out[:, 0] -= w * (ojos[0][0] + ojos[1][0]) / 2
    # y los ojos, a la altura de los parpados
    out[:, 1] += np.clip((P[:, 1] - 1.42) / 0.06, 0, 1) * (1.5149 - (ojos[0][1] + ojos[1][1]) / 2)
    # y con la separacion de los parpados: se corre la orbita, cada vez menos al alejarse del ojo
    for c, lado in ((ojos[0], 1), (ojos[1], -1)):
        m = POR_NOMBRE[f"sclera_{'l' if lado > 0 else 'r'}"]
        c = out[m["po"] // 3:m["po"] // 3 + m["v"]].mean(0)
        d = np.maximum(np.linalg.norm(out - c, axis=1) - 0.014, 0)
        out[:, 0] += (lado * 0.0289 - c[0]) * np.exp(-(d / 0.014) ** 2)
    print("cabeza girada", np.degrees(g).round(1), "grados; ojos", np.round(ojos, 4).tolist())
    return out


PUNTOS_MUJER = huesos_mujer.enteros(META, PUNTOS, enderezar(PUNTOS_MUJER))


class Atlas:
    def __init__(self, puntos):
        self.P = puntos
        self.cambios = {}       # mallas que reemplazan a las del atlas

    def __call__(self, nombre):
        if nombre in self.cambios:
            return self.cambios[nombre]
        m = POR_NOMBRE.get(nombre)
        if m:
            a = m["po"] // 3
            i = m["io"] // 3
            return self.P[a:a + m["v"]], TRIS[i:i + m["t"]]
        # falta de un lado: se refleja la del otro
        otro = nombre[:-1] + {"l": "r", "r": "l"}[nombre[-1]]
        P, I = self(otro)
        return P * [-1, 1, 1], I[:, ::-1]


def entero(M, varon, a_mujer, nombres, cuanto):
    """Lleva un organo a la mujer con un mismo giro y tamano para todas sus piezas (Umeyama), mezclado con la adaptacion."""
    nombres = [n for n in nombres if n in POR_NOMBRE]
    A, B = (np.vstack([X(n)[0] for n in nombres]) for X in (varon, M))
    a, b = A.mean(0), B.mean(0)
    U, S, V = np.linalg.svd((B - b).T @ (A - a))
    d = [1, 1, np.sign(np.linalg.det(U @ V))]
    R = U @ np.diag(d) @ V
    k = np.cbrt(np.prod(np.linalg.eigvalsh(np.cov(B.T)) / np.linalg.eigvalsh(np.cov(A.T))) ** 0.5)

    def f(piezas):
        return {n: (cuanto * ((P - a) @ R.T * k + b) + (1 - cuanto) * a_mujer(P), I) for n, (P, I) in piezas.items()}
    print("organo entero, tamano", round(k, 3))
    M.cambios.update(f({n: varon(n) for n in nombres}))
    return f


def valva_de(ref, a_svitylo):
    """Trae una valva de BodyParts3D al espacio del atlas con un ajuste afin local."""
    S, T = a_svitylo["S"], a_svitylo["T"]

    def f(nombre):
        P, I = ref[nombre]
        k = np.argsort(np.linalg.norm(T - P.mean(0), axis=1))[:260]
        X = np.linalg.lstsq(np.c_[T[k], np.ones(len(k))], S[k], rcond=None)[0]
        return np.c_[P, np.ones(len(P))] @ X, I
    return f


def ramas(grupo, lista, sexo):
    """Reparte todos los vasos del atlas: cada rama que no esta en la lista va con la rama de la que nace."""
    prefijo = GRUPOS[grupo][0]
    dueno = {f: p["clave"] for p in lista for f in p["fuentes"]}
    otras = {"arterias": "venas", "venas": "arterias"}.get(grupo)
    ajenas = {f for p in leer(otras, sexo) for f in p["fuentes"]} if otras else set()
    reparto, sueltas = collections.defaultdict(list), []
    for m in META:
        sistema, n = m["name"].split(".", 1)
        if sistema != VASOS[grupo] or (sexo == "mujer" and SOLO_HOMBRE.search(n) and n not in dueno):
            continue
        k = m["name"]
        if sexo == "hombre" and FUERA.search(n) and n not in dueno:
            continue        # saldrian de la piel, que es neutra
        while k and k.split(".")[-1] not in dueno and k.split(".")[-1] not in ajenas:
            k = MANIFIESTO[k]["parent"]
        if k and k.split(".")[-1] in dueno:
            reparto[dueno[k.split(".")[-1]]].append(n)
        else:
            sueltas.append(n)
    return reparto, sueltas, prefijo


def hacer(sexo):
    mujer = sexo == "mujer"
    M = Atlas(PUNTOS_MUJER if mujer else PUNTOS)
    varon = Atlas(PUNTOS)
    a_mujer = None
    if mujer:
        arbol = cKDTree(PUNTOS)

        def a_mujer(P):
            d, k = arbol.query(P, 12)
            w = 1 / (d + 1e-4) ** 2
            return P + ((PUNTOS_MUJER - PUNTOS)[k] * (w / w.sum(1, keepdims=True))[..., None]).sum(1)
    ref_m, ref_p, ref_i = leer_mallas("bp3d")
    ref = {m["name"]: (ref_p[m["po"] // 3:][:m["v"]], ref_i[m["io"] // 3:][:m["t"]]) for m in ref_m}
    lleva = (lambda d: {k: (a_mujer(P), I) for k, (P, I) in d.items()}) if mujer else (lambda d: d)

    # ---------- piezas calculadas ----------
    zonas = {m["name"][8:]: M(m["name"][8:]) for m in META if m["name"].startswith("regions.")}
    relleno = lambda A: np.vstack([A(m["name"].split(".", 1)[1])[0] for m in META if m["name"].startswith(("muscular", "skeletal")) or "sclera" in m["name"]])
    entera = piel.hombre(zonas, relleno(M), 2 if mujer else 1)
    E = {}
    if mujer:
        of_m, of_p, of_i = leer_mallas("of")
        hra = {m["name"]: (of_p[m["po"] // 3:][:m["v"]], of_i[m["io"] // 3:][:m["t"]]) for m in of_m}
        # en los datos de origen los organos de la pelvis quedan un poco bajos para estos huesos
        for k in ("uterus", "vagina", "ovary_l", "ovary_r", "fallopian_tubes"):
            hra[k] = hra[k][0] + [0, 0.02, 0], hra[k][1]
        P, I, eti = piel.mujer(*hra["skin"], entera)
        P = piel.neutral_mujer(P, I)
        entera = P, I, eti
        c = P[I].mean(1)
        frente = np.where((c[:, 0] > 0.03) & (np.abs(c[:, 1] - 1.17) < 0.12), c[:, 2], -1)
        busto = (np.linalg.norm((c - c[np.argmax(frente)])[:, :2], axis=1) < 0.062) & (c[:, 2] > 0.03)
        E.update(extras.utero(hra["uterus"], hra["vagina"], (hra["ovary_l"], hra["ovary_r"]), hra["fallopian_tubes"]))
        mama, n = extras.mama(hra["breast_l"], compactar(P, I[busto]))
        print("lobulos", n)
        E.update(mama)
    pieles = piel.separar(*entera)
    if mujer:
        # las unas se traen del atlas: la piel de la mujer no las tiene aparte
        for l in "lr":
            pieles[f"unas_mano_{l}"] = M(f"nail_plate_{l}")
            pieles[f"unas_pie_{l}"] = M(f"nail_plate_foot_{l}")
    E.update(pieles)
    al_corazon = al_oido = lleva
    if mujer:
        # el corazon y el oido se achican enteros, para que la adaptacion no los aplaste
        propias = lambda g: [f for p in leer(g, sexo) for f in p["fuentes"] if f in POR_NOMBRE]
        al_corazon = entero(M, varon, a_mujer, propias("corazon"), 0.75)
        al_oido = entero(M, varon, a_mujer, propias("oido"), 1)
        entero(M, varon, a_mujer, [f[:-1] + "r" for f in propias("oido")], 1)
    warp = np.load(os.path.join(TRABAJO, "warp.npz"))
    for l in "lr":
        capas = extras.ojo(varon(f"sclera_{l}"), varon(f"optic_nerve_ii_{l}"), 1 if l == "l" else -1)
        if l == "l":
            P, I = varon("eyelashes_l")     # el atlas las trae en el otro ojo
            capas["eyelashes_l"] = P * [-1, 1, 1], I[:, ::-1]
        if mujer:
            # todo el ojo se mueve junto, para que siga siendo una esfera
            a, b = varon(f"sclera_{l}")[0], M(f"sclera_{l}")[0]
            k = np.cbrt(np.prod(np.ptp(b, 0) / np.ptp(a, 0)))
            capas = {q: ((P - (a.min(0) + a.max(0)) / 2) * k + (b.min(0) + b.max(0)) / 2, I) for q, (P, I) in capas.items()}
        if l == "l":
            E.update(capas)
        E[f"ojo_entero_{l}"] = unir([capas["ojo_esclera"], capas["ojo_limbo"]])
        E[f"iris_entero_{l}"] = capas["ojo_iris"]
        P, I = capas["ojo_corteza_cristalino"]
        E[f"pupila_entera_{l}"] = P, I
        E[f"oido_entero_{l}"] = unir([M(f"{x}_{l}") for x in ("malleus", "incus", "stapes", "vestibule", "scala_vestibuli", "scala_tympani",
                                                             "anterior_semicircular_canal", "posterior_semicircular_canal", "lateral_semicircular_canal", "common_bony_limb")])
    E.update(al_corazon(extras.corazon(varon, valva_de(ref, warp))))
    E["estomago_entero"] = M("stomach")
    if mujer:
        M.cambios.update(vejiga_mujer(M, E))
        E.update(femenino(M, E))
        M.cambios["urethra"] = E["urethra"]
    E.update(extras.urinario(M))
    for f in (extras.digestivo, extras.laringe, extras.suprarrenal):
        E.update(lleva(f(varon)))
    E.update(al_oido(extras.oido(varon, piel_oreja(varon))))
    E["dentadura"] = unir([M(p["fuentes"][0]) for p in leer("huesos", sexo) if p["seccion"] == "Dientes" or re.match("(upper|lower)_.*(incisor|canine|molar)", p["clave"])])
    lobar = lambda x: [m["name"].split(".", 1)[1] for m in META if x(m["name"].split(".", 1)[1])]
    arbol_b = {"bronquio_medio_d": "middle_lobar.*|(lateral|medial)_segmental_bronchus_of_right", "bronquio_inferior_d": "right_inferior_lobar.*|(superior|medial_basal|anterior_basal|lateral_basal|posterior_basal)_segmental_bronchus_of_right.*",
               "bronquio_inferior_i": "left_inferior_lobar.*|(superior|medial_basal|anterior_basal|lateral_basal|posterior_basal|anteromedial_basal)_segmental_bronchus_of_left.*"}
    for k, x in arbol_b.items():
        n = lobar(lambda q: re.match(x, q) and "bronch" in q)
        assert n, k
        E[k] = unir([M(q) for q in n])
    for k, padre in (("arterias_pulmon_d", "right_pulmonary_artery"), ("arterias_pulmon_i", "left_pulmonary_artery"), ("venas_pulmon_d", "right_(superior|inferior)_pulmonary_vein"), ("venas_pulmon_i", "left_(superior|inferior)_pulmonary_vein")):
        n = []
        for m in META:
            q, sube = m["name"], []
            while q:
                sube.append(q.split(".")[-1])
                q = MANIFIESTO[q]["parent"]
            if m["name"].startswith("cardiovascular") and any(re.fullmatch(padre, s) for s in sube[1:]):
                n.append(sube[0])
        assert n, k
        E[k] = unir([M(q) for q in n])

    # ---------- reparto por grupos ----------
    piezas, lista, huerfanas, usadas, origen = {}, [], set(), set(), {}
    for grupo in GRUPOS:
        fichas = leer(grupo, sexo)
        if grupo in VASOS:
            reparto, sueltas, _ = ramas(grupo, fichas, sexo)
            huerfanas |= set(sueltas)
            usadas |= {n for q in reparto.values() for n in q}
        for p in fichas:
            c = p["clave"]
            if c in piezas:
                continue
            if c in JUNTAR:
                malla = unir([piezas[q["clave"]] for q in lista if JUNTAR[c](q)])
            elif c == "medula_entera":
                malla = unir([piezas[q["clave"]] for q in lista if q["grupo"] == "medula" and q["seccion"] == leer("medula", sexo)[0]["seccion"]])
            elif c in E:
                malla = E[c]
            elif mujer and c in FEMENINO:
                malla = E[FEMENINO[c]]
            else:
                fuentes = reparto[c] if grupo in VASOS else p["fuentes"]
                malla = unir([M(f) for f in fuentes])
                origen[c] = fuentes
            piezas[c] = soldar(*malla, 2e-6)
            lista.append(p)
    usadas |= {f for g in GRUPOS for p in leer(g, sexo) for f in p["fuentes"]}
    print("vasos y nervios que no salen:", sorted(n for n in huerfanas - usadas if "of_right_lung" not in n and "of_left_lung" not in n))
    # lo que asoma se mete debajo de la piel; pelo y unas van encima
    # (en la mujer algunos musculos se salen: ahi solo los ojos tapan los huecos de la piel)
    superficie = original = piel.Superficie(*entera, unir([E["ojo_entero_l"], E["ojo_entero_r"]]) if mujer else relleno(M), 0 if mujer else 2)
    if mujer:
        original = piel.Superficie(*piel.hombre({k: varon(k) for k in zonas}, relleno(varon)), relleno(varon), 2)
    for p in lista:
        c, (P, I) = p["clave"], piezas[p["clave"]]
        if (p["grupo"] in DEBAJO and p["seccion"] != "Dientes" and (mujer or p["grupo"] != "huesos")) or c.startswith("parotid"):
            # en el atlas las manos cuelgan lejos de la cadera, asi que ahi se decide de que parte es cada pieza
            parte = original.parte(np.vstack([varon(f)[0] for f in origen[c]])) if c in origen else superficie.parte(P)
            if mujer and P[:, 1].max() > {"brazo": 1.1}.get(parte, 0.85):
                parte = "todo"          # cerca del hombro y de la cadera no hay que elegir: el hueso ya esta en su sitio
            P, I, nuevos = superficie.asomados(superficie.debajo(P, parte), I)
            piezas[c] = P, I = soldar(*compactar(P, I), 2e-6)
            if len(nuevos):
                p["fijos"] = np.flatnonzero(cKDTree(nuevos).query(P)[0] < 1e-5).tolist()
        elif mujer and p["grupo"] == "piel" and not c.startswith("piel_"):
            espejo = [-1, 1, 1] if c == "hairs_of_eyebrow_r" else [1, 1, 1]      # las cejas, simetricas
            P0, I0 = soldar(*unir([varon(f[:-1] + "l" if espejo[0] < 0 else f) for f in fuentes_piel(p)]), 2e-6)
            ceja = "eyebrow" in c
            if ceja:
                P0, I0 = dividir(*dividir(P0, I0))
            P = a_mujer(P0) * espejo + ([0, 0.009, 0.012] if ceja else 0)      # sobre el arco, no en el parpado
            if c.startswith("unas_pie"):
                P = unas_en_dedos(P, I0)
            piezas[c] = soldar(piel.encima(P, superficie, original, P0, 0.0014 if ceja else 0.0006), I0[:, ::espejo[0]], 2e-6)
    guardar(sexo, piezas, lista)


# punta de cada dedo del pie en la piel de la mujer: x, z
PUNTAS = [(0.109, 0.1475), (0.130, 0.1465), (0.143, 0.1385), (0.158, 0.1269), (0.170, 0.109)]


def unas_en_dedos(P, I):
    """Centra cada una del pie en la punta de su dedo."""
    grupo = connected_components(coo_matrix((np.ones(2 * len(I)), (np.r_[I[:, 0], I[:, 1]], np.r_[I[:, 1], I[:, 2]])), (len(P),) * 2), False)[1]
    lado, P = np.sign(P[:, 0].mean()), P.copy()
    unas = sorted((np.flatnonzero(grupo == g) for g in np.unique(grupo)), key=lambda k: abs(P[k, 0].mean()))
    for k, (x, z) in zip(unas, PUNTAS):
        a, b = P[k].min(0), P[k].max(0)
        P[k] = (P[k] - (a + b) / 2) * 0.85 + [lado * x, (a[1] + b[1]) / 2, z - 0.002 - (b[2] - a[2]) * 0.425]
    return P


DEBAJO = ("huesos", "uniones", "musculos", "arterias", "venas", "nervios", "ganglios")


def fuentes_piel(p):
    c = p["clave"]
    return [f"nail_plate_{c[-1]}"] if c.startswith("unas_mano") else [f"nail_plate_foot_{c[-1]}"] if c.startswith("unas_pie") else p["fuentes"]


def piel_oreja(M):
    n = [m["name"].split(".", 1)[1] for m in META if m["name"].startswith("regions.") and m["name"].endswith("_l")]
    return unir([M(k) for k in n if not k.startswith(piel.PELO) and piel.region(k) == "piel_oreja"])


FEMENINO = {"a_arteria_gonadal_l": "ovarian_artery_l", "a_arteria_gonadal_r": "ovarian_artery_r", "v_vena_gonadal_l": "ovarian_vein_l", "v_vena_gonadal_r": "ovarian_vein_r"}


def vejiga_mujer(M, E):
    """La vejiga queda debajo del cuerpo del utero y delante de la vagina; los ureteres se alargan hasta ella."""
    P, I = M("urinary_bladder")
    P0 = Atlas(PUNTOS)("urinary_bladder")[0]
    ut = E["uterus"][0]
    vag = E["vagina"][0]
    c = np.array([ut[:, 0].mean(), ut[:, 1].min() - 0.018, vag[:, 2].max() + 0.023])
    Q = (P0 - (P0.min(0) + P0.max(0)) / 2) / np.ptp(P0, 0) * [0.056, 0.036, 0.042] + c
    out = {"urinary_bladder": (Q, I)}
    for l, s in (("l", 1), ("r", -1)):
        U, J = M(f"ureter_{l}")
        fin = U[np.argsort(U[:, 1])[:10]].mean(0)
        llega = Q[np.argmin(np.linalg.norm(Q - (c + [s * 0.02, 0.004, -0.03]), axis=1))]
        out[f"ureter_{l}"] = unir([(U, J), tubo([fin, fin * 0.6 + llega * 0.4 + [s * 0.008, -0.004, -0.004], llega], 0.0021, 10, 20)])
    return out


def femenino(M, E):
    """Uretra corta y vasos de los ovarios."""
    mm = 0.001
    vej, vag = M("urinary_bladder")[0], E["vagina"][0]
    bajo = vej[np.argsort(vej[:, 1])[:12]].mean(0)
    bajo[0] = vej[:, 0].mean()
    fin = vag[np.argsort(vag[:, 1])[:20]].mean(0) + [0, 0.004, 0.016]
    fin[0] = vag[:, 0].mean()
    out = {"urethra": tubo([bajo + [0, 0.004, 0], bajo * 0.5 + fin * 0.5 + [0, 0, 0.002], fin], [3.4 * mm, 2.8 * mm, 3 * mm], 14, 20)}
    aorta, cava = M("abdominal_aorta")[0], M("inferior_vena_cava_abdominal_part")[0]
    for l, s in (("l", 1), ("r", -1)):
        ov = E[f"ovary_{l}"][0].mean(0)
        renal = M(f"{'left' if s > 0 else 'right'}_renal_vein")[0]
        y = renal[:, 1].min() - 0.02
        for n, tronco, r, dx in (("ovarian_artery", aorta, 1.1, 0), ("ovarian_vein", cava if s < 0 else renal, 1.7, 0.004)):
            q = tronco[np.argsort(np.abs(tronco[:, 1] - y) if tronco is not renal else np.abs(tronco[:, 0] - (renal[:, 0].min() + renal[:, 0].max()) / 2))[:30]]
            a = q.mean(0)
            psoas = M(f"ureter_{l}")[0]
            medios = []
            for t in (0.3, 0.6, 0.82):
                h = a[1] * (1 - t) + ov[1] * t
                u = psoas[np.argsort(np.abs(psoas[:, 1] - h))[:8]].mean(0)
                medios.append(u + [s * (0.006 + 0.012 * t + dx), 0, 0.006])
            out[f"{n}_{l}"] = tubo([a, *medios, ov + [s * 0.012, 0.004, 0]], r * mm, 8, 50)
    return out


def guardar(sexo, piezas, lista):
    d = os.path.join(TRABAJO, "salida", sexo)
    os.makedirs(d, exist_ok=True)
    meta, po, io = [], 0, 0
    with open(os.path.join(d, "p.bin"), "wb") as fp, open(os.path.join(d, "i.bin"), "wb") as fi:
        for p in lista:
            P, I = piezas[p["clave"]]
            assert len(I) and np.isfinite(P).all(), p["clave"]
            fp.write(P.astype("<f4").tobytes())
            fi.write(I.astype("<u4").tobytes())
            meta.append({"clave": p["clave"], "grupo": p["grupo"], "v": len(P), "t": len(I), "po": po, "io": io, "fijos": p.get("fijos", [])})
            po += len(P)
            io += len(I)
    json.dump(meta, open(os.path.join(d, "m.json"), "w"))
    t = collections.Counter()
    for m in meta:
        t[m["grupo"]] += m["t"]
    print(sexo, len(meta), dict(t), sum(t.values()))


if __name__ == "__main__":
    for s in sys.argv[2:] or ("hombre", "mujer"):
        hacer(s)
