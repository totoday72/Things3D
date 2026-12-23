"""Que piezas lleva cada modelo del cuerpo. Tambien lo usa herramientas/cuerpo/indice.py."""
import re

from .ampliado import AMPLIADOS
from .fichas import GRUPOS, leer

SEXOS = {"hombre": "Hombre", "mujer": "Mujer"}

# Organos que van tal cual en el cuerpo entero; los demas van completos, desde entero.py.
_ORGANOS = {
    "digestivo": "tongue|gingiva|parotid_gland|submandibular_gland|sublingual_gland|faringe|oesophagus|liver|gallbladder|bile_duct|pancreas$|"
                 "duodenum|yeyuno|ileon|ciego|vermiform|.*_colon$",
    "respiratorio": "trachea|diaphragm", "urinario": "fibrous_capsule|suprarenal_gland|ureter|urinary_bladder",
    "endocrino": "superior_parathyroid|inferior_parathyroid|thyroid_gland|timo", "linfa": "spleen",
    "reproductor": "prostate|seminal_gland|ovary|vagina|urethra",
}
# Lo que en el hombre queda fuera de la piel, que en el cuerpo entero es la de un maniqui neutro.
_FUERA = re.compile("a_arteria_gonadal|v_vena_gonadal|cremaster|urethra$")


def _todo(sexo):
    organos = leer("organos", sexo)
    for grupo, claves in _ORGANOS.items():
        organos += [p for p in leer(grupo, sexo) if re.match(claves, p["clave"])]
    discos = [p for p in leer("uniones", sexo) if p["clave"].startswith("intervertebral_disc")]
    capas = [("Huesos", leer("huesos", sexo) + discos), ("Órganos", organos), ("Arterias", leer("arterias", sexo)), ("Venas", leer("venas", sexo)),
             ("Nervios", leer("nervios", sexo)), ("Músculos", leer("musculos", sexo)), ("Piel", leer("piel", sexo))]
    return [{**p, "capa": capa, "seccion": f"{capa}: {p['seccion'].lower()}"} for capa, piezas in capas for p in piezas
            if not (sexo == "hombre" and _FUERA.match(p["clave"]))]


def _junta(*grupos):
    return lambda sexo: [{**p, "capa": capa} if capa else p for grupo, capa in (g if isinstance(g, tuple) else (g, None) for g in grupos)
                         for p in leer(grupo, sexo)]


# id, nombre en el menu, titulo, piezas y lo que se dibuja alrededor como silueta.
PARTES = [
    ("todo", "Todo el cuerpo", "cuerpo completo", _todo, None),
    ("esqueleto", "Esqueleto", "esqueleto", _junta("huesos"), None),
    ("ligamentos", "Huesos, ligamentos y discos", "huesos y articulaciones", _junta(("huesos", "Huesos"), ("uniones", "Ligamentos y discos")), None),
    ("musculos", "Músculos", "músculos", _junta("musculos"), "huesos"),
    ("corazon", "Corazón", "corazón", _junta("corazon"), None),
    ("cerebro", "Cerebro", "encéfalo", _junta("encefalo"), None),
    ("medula", "Médula espinal", "médula espinal", _junta("medula"), "vertebras"),
    ("ojo", "Ojo", "ojo izquierdo", _junta("ojo"), None),
    ("oido", "Oído", "oído izquierdo", _junta("oido"), None),
    ("respiratorio", "Pulmones y vías respiratorias", "sistema respiratorio", _junta("respiratorio"), None),
    ("digestivo", "Aparato digestivo", "aparato digestivo", _junta("digestivo"), None),
    ("higado", "Hígado por segmentos", "hígado", _junta("higado"), None),
    ("urinario", "Riñones y vías urinarias", "sistema urinario", _junta("urinario"), None),
    ("reproductor", "Sistema reproductor", "sistema reproductor", _junta("reproductor"), None),
    ("mama", "Glándula mamaria", "glándula mamaria", _junta("mama"), None),
    ("endocrino", "Glándulas y hormonas", "sistema endocrino", _junta("endocrino"), "piel"),
    ("vasos", "Arterias y venas", "arterias y venas", _junta(("arterias", "Arterias"), ("venas", "Venas")), "piel"),
    ("nervios", "Nervios", "nervios", _junta("nervios"), "piel"),
    ("linfa", "Sistema linfático", "sistema linfático", _junta("linfa", "ganglios"), "piel"),
    ("piel", "Piel, uñas y pelo", "piel", _junta("piel"), None),
]


def partes(sexo):
    return [p for p in PARTES if sexo == "mujer" or p[0] != "mama"]


def silueta(cual, sexo):
    if cual == "vertebras":
        return [p for p in leer("huesos", sexo) if re.match("vertebra_|atlas|axis|sacrum|coccyx", p["clave"])]
    return leer(cual, sexo) if cual else []


def ampliadas(grupo):
    """Piezas de un modelo ampliado, con el mismo formato que leer()."""
    piezas, seccion = [], ""
    for linea in AMPLIADOS[grupo][2].strip().splitlines():
        if linea.startswith("#"):
            seccion = linea[1:].strip()
            continue
        clave, nombre, que, uso, donde = linea.split("|")
        piezas.append({"clave": f"{grupo}_{clave}", "seccion": seccion, "grupo": grupo, "nombre": nombre, "que": que, "uso": uso, "donde": donde})
    return piezas


__all__ = ["GRUPOS", "PARTES", "SEXOS", "ampliadas", "partes", "silueta"]
