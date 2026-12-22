"""Catalogo de modelos 3D, agrupados por categoria.

Para agregar un modelo, crea un archivo con una funcion generar() que devuelva la
misma estructura que casa.py (bloques sueltos) o case.py (piezas que se fijan unas a
otras) y anotalo en su categoria. El menu se arma solo. Un modelo con "partes" muestra
un submenu con una opcion por parte.
"""
from . import apache, casa, case, computadora, crux, hness

CATEGORIAS = [
    {"nombre": "Edificios", "modelos": [
        {"id": "casa", "nombre": "Casa", "generar": casa.generar},
    ]},
    {"nombre": "Tecnología", "modelos": [
        {"id": "computadora", "nombre": "Computadora", "generar": computadora.generar},
        {"id": "case", "nombre": "Case por piezas", "generar": case.generar},
    ]},
    {"nombre": "Vehículos", "modelos": [
        {"id": "yamaha-crux", "nombre": "Motocicleta Yamaha Crux 110 (2022)", "partes": crux.PARTES},
        {"id": "honda-hness", "nombre": "Motocicleta Honda H'ness CB350 (2025)", "partes": hness.PARTES},
        {"id": "tvs-apache", "nombre": "Motocicleta TVS Apache RTR 200 4V (carburada)", "partes": apache.PARTES},
    ]},
]

MODELOS = {p["id"]: p["generar"]
           for c in CATEGORIAS for m in c["modelos"] for p in m.get("partes", [m])}


def catalogo():
    """Categorias y modelos, sin las funciones, para el menu de la web."""
    def datos(m):
        d = {"id": m["id"], "nombre": m["nombre"]}
        if "partes" in m:
            d["partes"] = [datos(p) for p in m["partes"]]
        return d
    return [{"nombre": c["nombre"], "modelos": [datos(m) for m in c["modelos"]]}
            for c in CATEGORIAS]
