"""Órganos completos, para el modelo de todo el cuerpo. Cada uno se abre en su propio modelo por partes."""

COMUNES = """
# Sistema nervioso
cerebro_entero|Cerebro|Los dos hemisferios y las estructuras de su centro; pesa cerca de 1.4 kg con todo el encéfalo.|Piensa, siente, recuerda y ordena los movimientos.|Llena la parte alta del cráneo.
cerebelo_entero|Cerebelo|Órgano de láminas muy finas; tiene más de la mitad de las neuronas.|Da equilibrio y precisión a los movimientos.|Atrás y abajo del cerebro.
tronco_entero|Tronco del encéfalo|Mesencéfalo, puente y bulbo raquídeo.|Mantiene la respiración, el pulso y el sueño.|Entre el cerebro y la médula espinal.
medula_entera|Médula espinal|Cordón de neuronas y fibras, de unos 45 cm.|Une el cerebro con el cuerpo y maneja los reflejos.|Dentro del canal de las vértebras.
ojo_entero%|Ojo {o}|Esfera de 24 mm.|Enfoca la luz y la convierte en señales para el cerebro.|En la órbita.
iris_entero%|Iris del ojo {o}|Disco de color; su dibujo es único en cada persona.|Regula cuánta luz entra.|Delante del cristalino.
pupila_entera%|Pupila y cristalino del ojo {o}|La pupila es el hueco del iris; detrás está el lente.|Deja pasar la luz y la enfoca.|En el centro del iris.
oido_entero%|Oído medio e interno {o}|Tres huesecillos, la cóclea y los conductos semicirculares.|Permite oír y mantener el equilibrio.|Dentro del hueso temporal.
# Cuello y pecho
laringe_entera|Laringe|Caja de cartílagos con las cuerdas vocales.|Produce la voz y protege la entrada del aire.|En el cuello, encima de la tráquea.
bronquios_enteros|Bronquios|Árbol de tubos que se dividen.|Reparten el aire en los pulmones.|Dentro de los dos pulmones.
pulmon_entero_r|Pulmón derecho|Órgano esponjoso con tres lóbulos.|Pasa oxígeno a la sangre y saca dióxido de carbono.|En el lado derecho del pecho.
pulmon_entero_l|Pulmón izquierdo|Órgano esponjoso con dos lóbulos y un espacio para el corazón.|Pasa oxígeno a la sangre y saca dióxido de carbono.|En el lado izquierdo del pecho.
corazon_entero|Corazón|Músculo hueco del tamaño de un puño, con cuatro cavidades y cuatro válvulas.|Bombea unos 5 litros de sangre por minuto.|En el centro del pecho, con la punta hacia la izquierda.
# Abdomen
estomago_entero|Estómago|Bolsa de músculo; se estira hasta litro y medio.|Mezcla la comida con ácido y enzimas.|Arriba a la izquierda del abdomen, bajo el diafragma.
"""
MUJER = """
# Pelvis
utero_entero|Útero|Órgano hueco de músculo, con forma de pera.|Aloja y protege al bebé en el embarazo.|Entre la vejiga y el recto.
trompa_entera%|Trompa uterina {a}|Tubo de unos 11 cm.|Lleva el óvulo del ovario al útero.|Del útero al ovario.
"""


def ORGANOS(sexo):
    return COMUNES + (MUJER if sexo == "mujer" else "")
