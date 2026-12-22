"""Catalogo de modelos 3D, agrupados por categoria.

Para agregar un modelo, crea un archivo con una funcion generar() que devuelva la
misma estructura que casa.py (bloques sueltos) o case.py (piezas que se fijan unas a
otras) y anotalo en su categoria. El menu se arma solo.
"""
from . import casa, case, computadora

CATEGORIAS = [
    {"nombre": "Edificios", "modelos": [
        {"id": "casa", "nombre": "Casa", "generar": casa.generar},
    ]},
    {"nombre": "Tecnología", "modelos": [
        {"id": "computadora", "nombre": "Computadora", "generar": computadora.generar},
        {"id": "case", "nombre": "Case por piezas", "generar": case.generar},
    ]},
]

MODELOS = {m["id"]: m["generar"] for c in CATEGORIAS for m in c["modelos"]}


def catalogo():
    """Categorias y modelos, sin las funciones, para el menu de la web."""
    return [
        {"nombre": c["nombre"],
         "modelos": [{"id": m["id"], "nombre": m["nombre"]} for m in c["modelos"]]}
        for c in CATEGORIAS
    ]
