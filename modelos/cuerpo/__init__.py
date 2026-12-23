"""Cuerpo humano: hombre y mujer, completos y por partes, y modelos ampliados de lo microscópico.

Las mallas estan en web/datos/cuerpo/ y salen de atlas abiertos; ver herramientas/cuerpo/LEEME.md. Aqui van las
fichas y el orden de armado: de adentro hacia afuera, y cada pieza se apoya en la mas cercana ya puesta.
"""
import json
import math
import re
from pathlib import Path

from .._moto import banco, variante
from .ampliado import AMPLIADOS
from .fichas import GRUPOS
from .partes import SEXOS, ampliadas, partes, silueta

MEDIDAS = json.loads((Path(__file__).parent / "medidas.json").read_text(encoding="utf-8"))

COLORES = [variante(id, nombre, detalle, [piel, pelo], {"cuerpoPiel": {"color": piel}, "cuerpoPelo": {"color": pelo}, "cuerpoUna": {"color": una}})
           for id, nombre, detalle, piel, pelo, una in (
               ("trigueno", "Piel trigueña", "Cabello castaño oscuro.", "#c68e6a", "#2e201a", "#e0b09a"),
               ("clara", "Piel clara", "Cabello castaño claro.", "#e6bda2", "#7a5434", "#f0cdbd"),
               ("muy-clara", "Piel muy clara", "Cabello rojizo.", "#f2d3c0", "#9a4a24", "#f5d9cd"),
               ("morena", "Piel morena", "Cabello negro.", "#9c6442", "#17120f", "#c4917a"),
               ("oscura", "Piel oscura", "Cabello negro.", "#5f3a26", "#100d0c", "#a87b69"),
               ("maniqui", "Maniquí", "Gris neutro, como un modelo de estudio.", "#b9bcbd", "#8b8f92", "#cfd2d3"))]

# Pieza -> modelo que la muestra por dentro. Va la primera que coincide.
DETALLES = [(re.compile(x), m, t) for x, m, t in (
    ("cerebro_entero|cerebelo_entero|tronco_entero", "cerebro", "Ver el cerebro por partes"), ("medula_entera", "medula", "Ver la médula por partes"),
    ("ojo_entero|iris_entero|pupila_entera", "ojo", "Ver el ojo por partes"), ("oido_entero", "oido", "Ver el oído por partes"),
    ("laringe_entera|bronquios_enteros|pulmon_entero|trachea|diaphragm", "respiratorio", "Ver los pulmones por partes"),
    ("corazon_entero", "corazon", "Ver el corazón por partes"), ("estomago_entero", "digestivo", "Ver el aparato digestivo por partes"),
    ("liver$", "higado", "Ver el hígado por segmentos"), ("utero_entero|trompa_entera|prostate|seminal_gland|vagina", "reproductor", "Ver el sistema reproductor"),
    ("fibrous_capsule_of_kidney|ureter|urinary_bladder", "urinario", "Ver los riñones por partes"), ("thyroid_gland|suprarenal_gland", "endocrino", "Ver las glándulas"),
    ("(upper|lower)_.*(incisor|canine|molar)|dentadura", "+diente", "Ver un diente por dentro"), ("femur|humerus|tibia", "+hueso", "Ver un hueso por dentro"),
    ("piel_", "+piel", "Ver la piel por capas"), ("renal_pyramids|renal_cortex|glomer", "+nefrona", "Ver una nefrona"),
    (".*lobe_of_.*_lung", "+alveolos", "Ver los alvéolos"), ("yeyuno|ileon|duodenum", "+vellosidad", "Ver una vellosidad del intestino"),
    ("n_|.*gyrus", "+neurona", "Ver una neurona"), ("ovary", "+ovario", "Ver el ovario por dentro"), ("testis", "+testiculo", "Ver el testículo por dentro"))]

# Lo que el atlas no trae y se dibujo o calculo para este programa.
CALCULADAS = re.compile("ojo_(?!entero)|estomago_(?!entero)|cuerdas_|nodo_|vias_internodales|haz_his|rama_(derecha|izquierda)|purkinje|pericardio|conducto_auditivo|"
                        "organo_corti|cuerda_vocal|vejiga_|utero_(endo|mio)|ligamento_ovario|suprarrenal_medula|mama_(senos|ligamentos|grasa)")


def _medida(t):
    return " × ".join(f"{v:.1f}" if v < 10 else f"{v:.0f}" for v in sorted((max(x, 0.1) for x in t), reverse=True))


def _modelo(titulo, piezas, carpeta, clave, propio, fondo=(), ampliado=False):
    datos = MEDIDAS[carpeta]
    m = datos["modelos"][clave]
    medidas = [datos["piezas"][p["clave"]] for p in piezas]
    alto, ancho, hondo = m["max"][1] - m["min"][1], m["max"][0] - m["min"][0], m["max"][2] - m["min"][2]
    entero = alto > 150
    escala = 8.7 / alto if entero else min(7.2 / alto, 9.5 / ancho, 9.5 / hondo)
    pie = 0.18 if entero else 0.75       # lo que levanta el soporte, en unidades de la escena
    origen = [(m["min"][0] + m["max"][0]) / 2, m["min"][1] - pie / escala, (m["min"][2] + m["max"][2]) / 2]

    def cuerpo(p):
        return {"dibujo": "cuPieza", "args": [f"{carpeta}/{p['grupo_malla']}", p["clave"]], "marco": "moto", "pos": [0, 0, 0], "giro": [0, 0, 0]}

    bloques, area = [], 0
    for i, (p, t) in enumerate(zip(piezas, medidas)):
        nota = " Dibujo ampliado, sin escala real." if ampliado else f" Mide {_medida(t)} cm en este cuerpo."
        if not ampliado and CALCULADAS.match(p["clave"]):
            nota += " El atlas no la trae separada: se dibujó para este programa."
        b = {"id": i, **cuerpo(p), "clave": p["clave"], "nombre": p["nombre"], "tipo": p["clave"], "seccion": p["seccion"], "capa": p.get("capa") or p["seccion"],
             "forma": "pieza", "material": "pieza", "densidad": 1.0, "apoyos": [m["apoyos"][i]] if i else [], "despejar": [], "base": i == 0,
             "info": {"definicion": p["que"], "uso": p["uso"], "conexion": p["donde"], "original": f"{p['seccion']}.{nota}"}}
        for x, destino, texto in DETALLES:
            if x.match(p["clave"]) and destino != propio:
                b["detalle"] = [f"cuerpo-ampliado-{destino[1:]}" if destino[0] == "+" else f"cuerpo-{carpeta}-{destino}", texto]
                break
        bloques.append(b)
        t = sorted(v * escala for v in t)
        area += (t[1] + 0.4) * (t[2] + 0.4)
    mesa = min(44, max(14, math.sqrt(area * 1.9)))
    lejos = max(alto * 1.75, ancho * 1.25) * escala + hondo * escala / 2
    lejos = max(lejos, 11)
    lejos *= 1.16
    centro = [0, round(pie + alto * escala / 2 - lejos * 0.075, 2), 0]        # abajo van los botones
    largo = area * 1.25 / mesa + hondo * escala     # lo que ocupan las filas, de adelante a atras
    vista = max(mesa * 0.8, largo * 1.05, 16)
    adelante = round(hondo * escala / 2 + 1, 2)
    return {
        "nombre": titulo, "montaje": True, "moto": True, "escala": round(escala, 5), "origen": [round(v, 3) for v in origen],
        "vistas": {"modelo": {"pos": [round(lejos * 0.3, 2), round(centro[1] + lejos * 0.1, 2), round(lejos * 0.95, 2)], "centro": centro},
                   "piezas": {"pos": [0, round(min(vista * 0.8, 36), 2), round(min(vista * 0.62, 26), 2)], "centro": [0, 0, 0]}},
        "reparto": {"ancho": round(mesa, 2), "adelante": adelante, "atras": -adelante, "repartir": True}, "sacar": 3,
        "fondo": [cuerpo(p) for p in fondo], "banco": banco("cuSoporte", "moto"), "bloques": bloques,
        "original": "En este modelo" if ampliado else "En el cuerpo", "corte": True, "enciende": False,
        "mallas": sorted({p["args"][0] for p in bloques} | {f"{carpeta}/{p['grupo_malla']}" for p in fondo}),
        "_banco": [round(1 / escala, 3), entero, m["bajo"], round(ancho, 2), round(hondo, 2)],
    }


def _con_banco(m):
    m["banco"]["args"] = [*m.pop("_banco"), m["origen"]]
    return m


def _archivos(sexo):
    """Clave -> archivo con su malla: el del primer grupo que la nombra."""
    from .fichas import leer
    donde = {}
    for grupo in GRUPOS:
        for p in leer(grupo, sexo):
            donde.setdefault(p["clave"], grupo)
    return donde


def _generar(sexo, parte):
    id, _, titulo, elegir, fondo = parte

    def generar():
        donde = _archivos(sexo)
        poner = lambda lista: [{**p, "grupo_malla": donde[p["clave"]]} for p in lista]
        piezas = poner(elegir(sexo))
        dentro = {p["clave"] for p in piezas}
        alrededor = [p for p in poner(silueta(fondo, sexo)) if p["clave"] not in dentro]
        return _con_banco(_modelo(f"{SEXOS[sexo]}: {titulo}", piezas, sexo, id, id, alrededor))
    return generar


def _ampliar(grupo):
    def generar():
        piezas = [{**p, "grupo_malla": grupo} for p in ampliadas(grupo)]
        return _con_banco(_modelo(AMPLIADOS[grupo][1], piezas, "ampliado", grupo, "+" + grupo, ampliado=True))
    return generar


HOMBRE, MUJER = ([{"id": f"cuerpo-{s}-{p[0]}", "nombre": p[1], "generar": _generar(s, p)} for p in partes(s)] for s in SEXOS)
AMPLIADO = [{"id": f"cuerpo-ampliado-{g}", "nombre": v[0], "generar": _ampliar(g)} for g, v in AMPLIADOS.items()]
