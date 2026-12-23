# Cómo se hacen las mallas del cuerpo humano

Esto no hace falta para usar el programa: las mallas ya están en `web/datos/cuerpo/`. Sirve para volver a
construirlas o corregirlas. Necesita Node, Python y unos 2 GB libres.

```
mkdir trabajo && cd trabajo && npm init -y
npm install @authorod/svitylo-3d-anatomy-data@1.2.0 open-anatomy-3d@0.1.0 @dagno/anatomy-model@0.1.2 \
            @gltf-transform/core@4 @gltf-transform/extensions@4 meshoptimizer@1
pip install numpy scipy
cd ..
node herramientas/cuerpo/leer.mjs trabajo            # lee los atlas
python3 herramientas/cuerpo/adaptar.py trabajo       # calcula cómo pasar el atlas al cuerpo de la mujer
python3 herramientas/cuerpo/construir.py trabajo     # junta cada pieza del hombre y de la mujer
python3 herramientas/cuerpo/microscopio.py trabajo   # dibuja los nueve modelos ampliados
python3 herramientas/cuerpo/indice.py trabajo        # medidas y apoyos: modelos/cuerpo/medidas.json
node herramientas/cuerpo/empacar.mjs trabajo web/datos/cuerpo
```

| Archivo | Qué hace |
| --- | --- |
| `construir.py` | Decide qué mallas del atlas lleva cada pieza y reparte las ramas de vasos y nervios |
| `extras.py` | Capas y partes que el atlas no separa: ojo, corazón, estómago, vejiga, útero, mama, oído |
| `piel.py` | La piel por regiones, y lo que mantiene músculos y vasos debajo de ella |
| `microscopio.py` | Piel, diente, hueso, nefrona, alvéolos, vellosidad, neurona, ovario y testículo ampliados |
| `formas.py` | Operaciones con mallas |

Los nombres y las explicaciones están en `modelos/cuerpo/`. Cada línea de esos catálogos es
`mallas|nombre|qué es|para qué sirve|dónde va`. Si agregas una pieza, corre desde `construir.py`.

Las fuentes y licencias están en `web/datos/cuerpo/LICENCIA.md`.

`huesos_mujer.py` lo usa `construir.py`: lleva cada hueso del atlas entero al cuerpo de la mujer, unido por sus articulaciones, y lo que
lo rodea va con los huesos que tiene cerca.
