"""Corazón y grandes vasos."""
CORAZON = """
# Cavidades
right_ventricle|Ventrículo derecho|Cavidad de pared delgada, con forma de media luna.|Bombea la sangre sin oxígeno hacia los pulmones.|Adelante; recibe sangre de la aurícula derecha.
left_ventricle|Ventrículo izquierdo|Cavidad de pared muy gruesa.|Bombea la sangre con oxígeno a todo el cuerpo.|A la izquierda y abajo; forma la punta del corazón.
right_atrium|Aurícula derecha|Cavidad de pared delgada. También se llama atrio.|Recibe la sangre que regresa de todo el cuerpo.|Arriba a la derecha; en ella entran las dos venas cavas.
left_atrium|Aurícula izquierda|Cavidad de pared delgada. También se llama atrio.|Recibe la sangre con oxígeno de los pulmones.|Atrás y arriba; en ella entran las cuatro venas pulmonares.
# Válvula tricúspide
inferior_leaflet_of_right_atrioventricular_valve|Valva inferior de la tricúspide|Lámina delgada de tejido fibroso.|Se cierra para que la sangre no regrese a la aurícula derecha.|Entre la aurícula y el ventrículo derechos.
septal_leaflet_of_right_atrioventricular_valve|Valva septal de la tricúspide|Lámina delgada de tejido fibroso.|Se cierra para que la sangre no regrese a la aurícula derecha.|Del lado del tabique.
valva_anterior_tricuspide|Valva anterior de la tricúspide|La valva más grande de las tres.|Se cierra para que la sangre no regrese a la aurícula derecha.|Del lado de adelante.
anterior_papillary_muscle_of_right_ventricle|Músculo papilar anterior derecho|Saliente de músculo dentro del ventrículo.|Tira de las cuerdas para que la válvula no se voltee.|En la pared delantera del ventrículo derecho.
inferior_papillary_muscle_of_right_ventricle|Músculo papilar inferior derecho|Saliente de músculo dentro del ventrículo.|Tira de las cuerdas para que la válvula no se voltee.|En la pared inferior del ventrículo derecho.
septal_papillary_muscle_of_right_ventricle|Músculo papilar septal|Saliente pequeña de músculo.|Tira de las cuerdas de la valva septal.|En el tabique.
cuerdas_tricuspide|Cuerdas tendinosas de la tricúspide|Hilos fibrosos muy resistentes.|Sujetan las valvas como las cuerdas de un paracaídas.|De los músculos papilares al borde de las valvas.
# Válvula mitral
posterior_leaflet_of_left_atrioventricular_valve|Valva posterior de la mitral|Lámina delgada de tejido fibroso.|Se cierra para que la sangre no regrese a la aurícula izquierda.|Entre la aurícula y el ventrículo izquierdos.
valva_anterior_mitral|Valva anterior de la mitral|La valva más ancha de las dos.|Se cierra para que la sangre no regrese a la aurícula izquierda.|Junto a la salida de la aorta.
inferior_papillary_muscle_of_left_ventricle|Músculo papilar inferior izquierdo|Saliente gruesa de músculo.|Tira de las cuerdas de la mitral.|En la pared inferior del ventrículo izquierdo.
cuerdas_mitral|Cuerdas tendinosas de la mitral|Hilos fibrosos muy resistentes.|Evitan que las valvas se volteen hacia la aurícula.|Del músculo papilar al borde de las valvas.
# Válvulas de salida
left_coronary_leaflet|Valva coronaria izquierda de la aorta|Bolsillo de tejido delgado.|Impide que la sangre regrese al ventrículo izquierdo.|En la raíz de la aorta; junto a ella nace la coronaria izquierda.
right_coronary_leaflet|Valva coronaria derecha de la aorta|Bolsillo de tejido delgado.|Impide que la sangre regrese al ventrículo izquierdo.|En la raíz de la aorta; junto a ella nace la coronaria derecha.
non_coronary_leaflet|Valva no coronaria de la aorta|Bolsillo de tejido delgado.|Impide que la sangre regrese al ventrículo izquierdo.|En la raíz de la aorta, del lado de atrás.
anterior_semilunar_leaflet_of_pulmonary_valve|Valva anterior de la pulmonar|Bolsillo de tejido delgado.|Impide que la sangre regrese al ventrículo derecho.|En la raíz del tronco pulmonar.
left_semilunar_leaflet_of_pulmonary_valve|Valva izquierda de la pulmonar|Bolsillo de tejido delgado.|Impide que la sangre regrese al ventrículo derecho.|En la raíz del tronco pulmonar.
right_semilunar_leaflet_of_pulmonary_valve|Valva derecha de la pulmonar|Bolsillo de tejido delgado.|Impide que la sangre regrese al ventrículo derecho.|En la raíz del tronco pulmonar.
# Sistema eléctrico del corazón
nodo_sinusal|Nodo sinusal|Grupo de células que se activan solas. Es el marcapasos natural.|Marca el ritmo: unas 60 a 100 veces por minuto en reposo.|En la aurícula derecha, junto a la vena cava superior.
vias_internodales|Vías internodales|Haces de células que conducen la señal.|Llevan la señal por las aurículas.|Del nodo sinusal al auriculoventricular.
nodo_av|Nodo auriculoventricular|Grupo de células especializadas.|Retrasa la señal un instante, para que las aurículas terminen de vaciarse.|Entre las aurículas y los ventrículos.
haz_his|Haz de His|Cordón conductor.|Es el único paso normal de la señal hacia los ventrículos.|Del nodo auriculoventricular al tabique.
rama_derecha|Rama derecha del haz de His|Cordón conductor delgado.|Lleva la señal al ventrículo derecho.|Baja por el lado derecho del tabique.
rama_izquierda|Rama izquierda del haz de His|Cordón conductor.|Lleva la señal al ventrículo izquierdo.|Baja por el lado izquierdo del tabique.
purkinje|Fibras de Purkinje|Red de fibras muy rápidas.|Hacen que los ventrículos se contraigan de abajo hacia arriba.|En la pared interna de los ventrículos.
# Arterias coronarias
left_coronary_artery|Arteria coronaria izquierda|Primera rama de la aorta, junto con la derecha.|Alimenta la mayor parte del músculo del corazón.|Nace de la aorta, junto a la valva coronaria izquierda.
anterior_interventricular_artery|Arteria interventricular anterior|Rama de la coronaria izquierda (descendente anterior).|Alimenta el frente del corazón y el tabique.|Baja por el surco de adelante hasta la punta.
septal_branches_of_anterior_interventricular_artery|Ramas septales|Ramas pequeñas que entran en el músculo.|Alimentan el tabique.|De la arteria interventricular anterior al tabique.
circumflex_artery_of_heart|Arteria circunfleja|Rama de la coronaria izquierda.|Alimenta el costado y la parte de atrás del ventrículo izquierdo.|Rodea el corazón por el surco izquierdo.
right_coronary_artery|Arteria coronaria derecha|Rama de la aorta.|Alimenta el lado derecho y, casi siempre, los nodos.|Nace de la aorta y rodea el corazón por la derecha.
right_inferolateral_branch_of_right_coronary_artery|Rama inferolateral derecha|Rama de la coronaria derecha.|Alimenta la cara inferior del corazón.|En la cara que descansa sobre el diafragma.
# Venas del corazón
coronary_sinus|Seno coronario|Vena ancha y corta.|Junta la sangre usada por el músculo del corazón.|Atrás; desemboca en la aurícula derecha.
great_cardiac_vein|Vena cardíaca mayor|La vena más larga del corazón.|Recoge la sangre del frente.|Sube junto a la arteria interventricular anterior.
middle_cardiac_vein|Vena cardíaca media|Vena del surco de atrás.|Recoge la sangre de la parte de atrás.|Va de la punta al seno coronario.
venas_ventriculo=inferior_vein_of_left_ventricle,inferior_vein_of_left_ventricle_posterior,unnamed|Venas inferiores del ventrículo izquierdo|Venas pequeñas.|Recogen la sangre del ventrículo izquierdo.|Desembocan en el seno coronario.
# Grandes vasos
ascending_aorta|Aorta ascendente|Primer tramo de la arteria más grande del cuerpo.|Recibe toda la sangre que sale del ventrículo izquierdo.|Del ventrículo izquierdo al arco de la aorta.
aortic_arch|Arco de la aorta|Curva de la aorta sobre el corazón.|De él salen las arterias de la cabeza y los brazos.|Entre la aorta ascendente y la torácica.
pulmonary_trunk=pulmonary_trunk,bifurcation_of_pulmonary_trunk|Tronco pulmonar|Arteria gruesa que lleva sangre sin oxígeno.|Lleva la sangre del ventrículo derecho hacia los pulmones.|Sale del ventrículo derecho y se divide en dos.
left_pulmonary_artery|Arteria pulmonar izquierda|Rama del tronco pulmonar.|Lleva sangre a oxigenarse en el pulmón izquierdo.|Del tronco pulmonar al pulmón izquierdo.
right_pulmonary_artery|Arteria pulmonar derecha|Rama del tronco pulmonar.|Lleva sangre a oxigenarse en el pulmón derecho.|Pasa por debajo del arco de la aorta.
superior_vena_cava|Vena cava superior|Vena grande y corta.|Trae la sangre de la cabeza, el cuello y los brazos.|Entra por arriba en la aurícula derecha.
inferior_vena_cava_thoracic_part|Vena cava inferior, parte torácica|Último tramo de la vena más ancha del cuerpo.|Trae la sangre del abdomen y las piernas.|Atraviesa el diafragma y entra en la aurícula derecha.
left_superior_pulmonary_vein|Vena pulmonar superior izquierda|Vena que lleva sangre con oxígeno.|Trae la sangre del lóbulo superior izquierdo.|Desemboca en la aurícula izquierda.
left_inferior_pulmonary_vein|Vena pulmonar inferior izquierda|Vena que lleva sangre con oxígeno.|Trae la sangre del lóbulo inferior izquierdo.|Desemboca en la aurícula izquierda.
right_superior_pulmonary_vein|Vena pulmonar superior derecha|Vena que lleva sangre con oxígeno.|Trae la sangre de los lóbulos superior y medio.|Desemboca en la aurícula izquierda.
right_inferior_pulmonary_vein|Vena pulmonar inferior derecha|Vena que lleva sangre con oxígeno.|Trae la sangre del lóbulo inferior derecho.|Desemboca en la aurícula izquierda.
# Envoltura
pericardio|Pericardio|Bolsa fibrosa de doble pared con un poco de líquido.|Protege el corazón, lo sujeta y evita el roce al latir.|Envuelve el corazón y el inicio de los grandes vasos.
"""
