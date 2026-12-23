"""Lee los textos de las piezas. Lo usan el catálogo y herramientas/cuerpo/, que prepara las mallas."""
from .corazon import CORAZON
from .encefalo import ENCEFALO, MEDULA
from .entero import ORGANOS
from .huesos import GENERADOS, HUESOS, UNIONES
from .musculos import MUSCULOS
from .organos import (BRONQUIOS, DIGESTIVO, ENDOCRINO, ESTOMAGO, GONADAS_HOMBRE, GONADAS_MUJER, HIGADO, LARINGE, MAMA, OTROS,
                      REPRODUCTOR_HOMBRE, REPRODUCTOR_MUJER, RESPIRATORIO, URINARIO)
from .piel import PIEL
from .sentidos import OIDO, OJO
from .vasos import ARTERIAS, GANGLIOS, NERVIOS, ORGANOS_LINFATICOS, VENAS

LOBULOS = 14          # los de la glándula mamaria del atlas

INCLUIDOS = {**GENERADOS, "LARINGE": lambda: LARINGE, "BRONQUIOS": lambda: BRONQUIOS, "ESTOMAGO": lambda: ESTOMAGO,
             "LOBULOS": lambda: (f"mama_lobulo_{i}|Lóbulo mamario {i}|Racimo de pequeñas bolsas que producen leche.|"
                                 "Fabrica la leche.|Alrededor del pezón, dentro de la grasa." for i in range(1, LOBULOS + 1))}

PALABRAS = {
    "hombre": {"uretra": "De la vejiga, por dentro de la próstata, hasta la punta del pene.", "gonada_a": "Arteria testicular {a}",
               "gonada_v": "Vena testicular {a}", "gonada_t": "el testículo"},
    "mujer": {"uretra": "De la vejiga al exterior, delante de la vagina.", "gonada_a": "Arteria ovárica {a}",
              "gonada_v": "Vena ovárica {a}", "gonada_t": "el ovario"},
}
LADOS = {"l": {"o": "izquierdo", "a": "izquierda", "os": "izquierdos", "as": "izquierdas"},
         "r": {"o": "derecho", "a": "derecha", "os": "derechos", "as": "derechas"}}

# Las arterias, venas y nervios llevan prefijo porque se dibujan con sus ramas; en los órganos van sin ellas.
GRUPOS = {
    "huesos": ("", lambda s: HUESOS), "uniones": ("", lambda s: UNIONES), "musculos": ("", lambda s: MUSCULOS),
    "corazon": ("", lambda s: CORAZON), "encefalo": ("", lambda s: ENCEFALO), "medula": ("", lambda s: MEDULA),
    "ojo": ("", lambda s: OJO), "oido": ("", lambda s: OIDO), "respiratorio": ("", lambda s: RESPIRATORIO),
    "digestivo": ("", lambda s: DIGESTIVO), "higado": ("", lambda s: HIGADO), "urinario": ("", lambda s: URINARIO),
    "reproductor": ("", lambda s: REPRODUCTOR_HOMBRE if s == "hombre" else REPRODUCTOR_MUJER),
    "mama": ("", lambda s: MAMA if s == "mujer" else ""),
    "endocrino": ("", lambda s: ENDOCRINO + (GONADAS_HOMBRE if s == "hombre" else GONADAS_MUJER)),
    "linfa": ("", lambda s: ORGANOS_LINFATICOS + OTROS), "ganglios": ("g_", lambda s: GANGLIOS),
    "arterias": ("a_", lambda s: ARTERIAS), "venas": ("v_", lambda s: VENAS), "nervios": ("n_", lambda s: NERVIOS),
    "piel": ("", lambda s: PIEL), "organos": ("", ORGANOS),
}
CORTOS = {
    "arterias": ("Tubo de pared gruesa y elástica que lleva la sangre desde el corazón.", "Lleva sangre a {}.", "{}."),
    "venas": ("Tubo de pared delgada que devuelve la sangre al corazón; muchas tienen válvulas.", "Recoge la sangre de {}.", "{}."),
    "nervios": ("Cable de fibras nerviosas envueltas en grasa y tejido.", "Lleva órdenes y sensaciones: {}.", "{}."),
    "ganglios": ("Bolitas de tejido de defensa, del tamaño de un frijol.", "Filtran la linfa que viene de {}.", "{}."),
}


def _lineas(texto):
    for linea in texto.splitlines() if isinstance(texto, str) else texto:
        linea = linea.strip()
        if linea.startswith("@"):
            yield from _lineas(INCLUIDOS[linea[1:]]())
        elif linea:
            yield linea


def _mayuscula(t):
    return t[:1].upper() + t[1:]


def leer(grupo, sexo):
    """Piezas de un grupo: clave, fuentes (None: la misma clave), seccion y textos."""
    prefijo, texto = GRUPOS[grupo]
    piezas, seccion = [], ""
    for linea in _lineas(texto(sexo)):
        if linea.startswith("#"):
            seccion = linea[1:].strip()
            continue
        for k, v in PALABRAS[sexo].items():
            linea = linea.replace("{" + k + "}", v)
        clave, *campos = linea.split("|")
        clave, _, fuentes = clave.partition("=")
        if grupo in CORTOS:
            que, uso, donde = CORTOS[grupo]
            nombre, territorio, origen = campos
            campos = [nombre, que, uso.format(territorio), donde.format(_mayuscula(origen))]
        par = clave.endswith("%")
        for n, lado in enumerate("lr" if par else [None]):
            de = fuentes.split(";")
            de = (de[n] if len(de) > 1 else de[0]).split(",") if fuentes else None
            if lado and de and ";" not in fuentes:
                de = [f"{d}_{lado}" for d in de]
            fin = f"_{lado}" if lado else ""
            textos = [c.format(**LADOS[lado]) if lado else c for c in campos]
            piezas.append({"clave": prefijo + clave.rstrip("%") + fin, "fuentes": de or [clave.rstrip("%") + fin],
                           "seccion": seccion, "grupo": grupo, "nombre": textos[0], "que": textos[1], "uso": textos[2],
                           "donde": textos[3]})
    return piezas
