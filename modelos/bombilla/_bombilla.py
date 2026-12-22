"""Componentes de una bombilla LED A60 de 9 W, 100 a 240 V, con casquillo E27.

Es un modelo de referencia, no la copia de una marca: junta las piezas que aparecen al
desarmar bombillas comunes (ver README) con un controlador reductor no aislado de tipo
BP2832A. Medidas en centimetros; y = 0 en el contacto central.
"""
from .._moto import Catalogo

ORIGINAL = "En la bombilla original"
BOMBILLA = Catalogo(grupos={"cuerpo", "controlador", "placa"}, lugar="la bombilla")
pieza, serie = BOMBILLA.pieza, BOMBILLA.serie
