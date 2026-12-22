# Things3D

Programa en Python con interfaz web para armar y desarmar modelos 3D hechos de
bloques sólidos. Cada bloque se puede mover, y si se quita uno la física afecta
al resto.

## Instalar y ejecutar (Windows)

Necesitas [Python](https://www.python.org/downloads/) 3.9 o superior.

1. Abre `instalar.bat` una sola vez (necesita internet).
2. Abre `ejecutar.bat`. El programa se abre en el navegador.
3. Elige un modelo en el menú, por ejemplo **Edificios › Casa**.

En Linux o macOS: `pip install -r requirements.txt` y luego `python app.py`.

## Controles

| Acción | Resultado |
| --- | --- |
| Arrastrar un bloque | Moverlo; los huecos donde encaja se marcan en azul |
| Rueda al arrastrar | Alejar o acercar el bloque |
| Q / E al arrastrar | Girar el bloque |
| Doble clic o Supr | Quitar el bloque |
| Ctrl+Z | Deshacer |
| Arrastrar el fondo, rueda, clic derecho | Girar, acercar y desplazar la vista |

## Agregar un modelo

1. Crea `modelos/mi_modelo.py` con una función `generar()` que devuelva la misma
   estructura que `modelos/casa.py`.
2. Anótalo en su categoría dentro de `CATEGORIAS`, en `modelos/__init__.py`.

El menú se actualiza solo al reiniciar el programa.

## Estructura

- `app.py`: servidor web (Flask y Waitress).
- `modelos/`: definición de los modelos y sus categorías.
- `web/`: interfaz; el dibujo usa Three.js y la física Rapier, ambos incluidos en `web/lib/`.
