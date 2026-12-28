"""Catalogo de modelos 3D, agrupados por categoria.

Para agregar un modelo, crea un archivo con una funcion generar() que devuelva la
misma estructura que casa.py (bloques sueltos) o case.py (piezas que se fijan unas a
otras) y anotalo en su categoria. El menu se arma solo. Un modelo con "partes" muestra
un submenu con una opcion por parte y, si tiene "colores", un selector de color.
"""
from . import africa, apache, bluebird, bombilla, casa, case, computadora, corvette, crux, cuerpo, hness, jeep, jl, refri, rio, rio_yb, rubicon_jk, santafe

CATEGORIAS = [
    {"nombre": "Edificios", "modelos": [
        {"id": "casa", "nombre": "Casa", "generar": casa.generar},
    ]},
    {"nombre": "Tecnología", "modelos": [
        {"id": "computadora", "nombre": "Computadora", "generar": computadora.generar},
        {"id": "case", "nombre": "Case por piezas", "generar": case.generar},
    ]},
    {"nombre": "Hogar", "modelos": [
        {"id": "refrigerador", "nombre": "Refrigerador con dispensador de hielo", "partes": refri.PARTES, "colores": refri.COLORES},
        {"id": "bombilla-led-a60", "nombre": "Bombilla LED", "partes": bombilla.PARTES},
    ]},
    {"nombre": "Vehículos", "modelos": [
        {"id": "yamaha-crux", "nombre": "Motocicleta Yamaha Crux 110 (2022)", "partes": crux.PARTES, "colores": crux.COLORES},
        {"id": "honda-hness", "nombre": "Motocicleta Honda H'ness CB350 (2025)", "partes": hness.PARTES, "colores": hness.COLORES},
        {"id": "tvs-apache", "nombre": "Motocicleta TVS Apache RTR 200 4V (carburada)", "partes": apache.PARTES, "colores": apache.COLORES},
        {"id": "honda-africa-twin", "nombre": "Motocicleta Honda Africa Twin Adventure Sports (2025)", "partes": africa.PARTES, "colores": africa.COLORES},
        {"id": "hyundai-santafe", "nombre": "Hyundai Santa Fe (2006)", "partes": santafe.PARTES, "colores": santafe.COLORES},
        {"id": "kia-rio", "nombre": "Kia Rio Sedán (2017)", "partes": rio.PARTES, "colores": rio.COLORES},
        {"id": "kia-rio-yb", "nombre": "Kia Rio Hatchback 1.4 (2017)", "partes": rio_yb.PARTES, "colores": rio_yb.COLORES},
        {"id": "jeep-wrangler", "nombre": "Jeep Wrangler Sahara (2016)", "partes": jeep.PARTES, "colores": jeep.COLORES},
        {"id": "jeep-rubicon-jk", "nombre": "Jeep Wrangler Rubicon de cuatro puertas (JK modificado)", "partes": rubicon_jk.PARTES, "colores": rubicon_jk.COLORES},
        {"id": "jeep-rubicon-jl", "nombre": "Jeep Wrangler Rubicon de fábrica (2026)", "partes": jl.PARTES, "colores": jl.COLORES},
        {"id": "chevrolet-corvette", "nombre": "Chevrolet Corvette (1998)", "partes": corvette.PARTES, "colores": corvette.COLORES},
        {"id": "blue-bird-conventional", "nombre": "Bus escolar Blue Bird con cofre (Conventional)", "partes": bluebird.CON_COFRE, "colores": bluebird.COLORES},
        {"id": "blue-bird-all-american", "nombre": "Bus escolar Blue Bird sin cofre (All American, motor trasero)", "partes": bluebird.SIN_COFRE, "colores": bluebird.COLORES},
    ]},
    {"nombre": "Cuerpo humano", "modelos": [
        {"id": "cuerpo-hombre", "nombre": "Hombre", "partes": cuerpo.HOMBRE, "colores": cuerpo.COLORES},
        {"id": "cuerpo-mujer", "nombre": "Mujer", "partes": cuerpo.MUJER, "colores": cuerpo.COLORES},
        {"id": "cuerpo-ampliado", "nombre": "Lo que no se ve a simple vista", "partes": cuerpo.AMPLIADO},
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
            d["colores"] = m.get("colores", [])
        return d
    return [{"nombre": c["nombre"], "modelos": [datos(m) for m in c["modelos"]]}
            for c in CATEGORIAS]
