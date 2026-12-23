"""Órganos del pecho, el abdomen y la pelvis."""

RESPIRATORIO = """
# Nariz y faringe
mucosa_of_nasal_cavity|Mucosa nasal|Capa húmeda con muchos vasos.|Calienta, limpia y humedece el aire.|Cubre por dentro la nariz.
nasopharynx|Nasofaringe|Parte alta de la garganta.|Deja pasar el aire de la nariz.|Detrás de la nariz.
oropharynx|Orofaringe|Parte media de la garganta.|Deja pasar el aire y la comida.|Detrás de la boca.
laryngopharynx|Laringofaringe|Parte baja de la garganta.|Separa el camino del aire y el de la comida.|Detrás de la laringe.
# Laringe
@LARINGE
# Tráquea y bronquios
trachea|Tráquea|Tubo de 11 cm con anillos de cartílago en forma de C.|Lleva el aire a los pulmones y se mantiene siempre abierta.|De la laringe a los bronquios.
right_main_bronchus|Bronquio principal derecho|Tubo ancho y más vertical que el izquierdo; por eso ahí suelen caer los objetos aspirados.|Lleva aire al pulmón derecho.|De la tráquea al pulmón.
left_main_bronchus|Bronquio principal izquierdo|Tubo más largo y horizontal.|Lleva aire al pulmón izquierdo.|De la tráquea al pulmón.
@BRONQUIOS
# Arterias y venas del pulmón
arterias_pulmon_d|Arterias del pulmón derecho|Ramas de la arteria pulmonar derecha.|Traen sangre sin oxígeno hasta los alvéolos.|Acompañan a los bronquios.
arterias_pulmon_i|Arterias del pulmón izquierdo|Ramas de la arteria pulmonar izquierda.|Traen sangre sin oxígeno hasta los alvéolos.|Acompañan a los bronquios.
venas_pulmon_d|Venas del pulmón derecho|Ramas de las venas pulmonares derechas.|Llevan al corazón la sangre ya con oxígeno.|Entre los segmentos del pulmón.
venas_pulmon_i|Venas del pulmón izquierdo|Ramas de las venas pulmonares izquierdas.|Llevan al corazón la sangre ya con oxígeno.|Entre los segmentos del pulmón.
# Pulmones
superior_lobe_of_right_lung|Lóbulo superior del pulmón derecho|Tejido esponjoso lleno de alvéolos.|Pasa oxígeno a la sangre y saca dióxido de carbono.|Arriba del pulmón derecho.
middle_lobe_of_right_lung|Lóbulo medio del pulmón derecho|El lóbulo más pequeño; solo existe del lado derecho.|Pasa oxígeno a la sangre y saca dióxido de carbono.|Adelante, entre los otros dos.
inferior_lobe_of_right_lung|Lóbulo inferior del pulmón derecho|Tejido esponjoso lleno de alvéolos.|Pasa oxígeno a la sangre y saca dióxido de carbono.|Abajo y atrás; descansa en el diafragma.
superior_lobe_of_left_lung|Lóbulo superior del pulmón izquierdo|Tejido esponjoso, con una muesca para el corazón.|Pasa oxígeno a la sangre y saca dióxido de carbono.|Arriba del pulmón izquierdo.
inferior_lobe_of_left_lung|Lóbulo inferior del pulmón izquierdo|Tejido esponjoso lleno de alvéolos.|Pasa oxígeno a la sangre y saca dióxido de carbono.|Abajo y atrás; descansa en el diafragma.
pleura|Pleura|Membrana doble con un poco de líquido.|Permite que los pulmones se deslicen al respirar.|Envuelve los pulmones y forra el pecho.
diaphragm|Diafragma|Cúpula muscular que separa el pecho del abdomen.|Es el músculo principal de la respiración: al bajar, los pulmones se llenan.|Debajo de los pulmones.
"""

LARINGE = """
# Cartílagos de la laringe
cricoid_cartilage|Cartílago cricoides|Anillo completo, con forma de sello.|Es la base de la laringe.|Encima de la tráquea.
thyroid_cartilage|Cartílago tiroides|El cartílago más grande; su punta es la «manzana de Adán».|Protege las cuerdas vocales.|Encima del cricoides.
arytenoid_cartilage%|Cartílago aritenoides {o}|Cartílago con forma de pirámide.|Mueve la cuerda vocal.|Sobre la parte de atrás del cricoides.
corniculate_cartilage%|Cartílago corniculado {o}|Cartílago muy pequeño.|Da apoyo al pliegue de la entrada de la laringe.|En la punta del aritenoides.
epiglottis|Epiglotis|Lámina de cartílago elástico con forma de hoja.|Cierra la laringe al tragar, para no atragantarse.|Detrás de la lengua.
# Cuerdas y membranas
cuerda_vocal%|Cuerda vocal {a}|Pliegue con un ligamento y un músculo.|Vibra con el aire y produce la voz.|Del aritenoides al cartílago tiroides.
median_cricothyroid_ligament|Ligamento cricotiroideo medio|Lámina elástica.|Une los dos cartílagos. Por aquí se abre una vía de aire en emergencias.|Por delante de la laringe.
quadrangular_membrane%|Membrana cuadrangular {a}|Lámina delgada.|Sostiene la entrada de la laringe.|De la epiglotis al aritenoides.
median_thyrohyoid_ligament|Ligamento tirohioideo medio|Banda fibrosa.|Cuelga la laringe del hioides.|Entre el hioides y el tiroides.
lateral_thyrohyoid_ligament%|Ligamento tirohioideo lateral {o}|Cordón fibroso.|Cuelga la laringe del hioides.|Entre los cuernos del hioides y del tiroides.
# Músculos de la laringe
posterior_crico_arytenoid_muscle%|Cricoaritenoideo posterior {o}|Músculo pequeño.|Es el único que abre las cuerdas vocales para respirar.|Atrás del cricoides.
lateral_crico_arytenoid_muscle%|Cricoaritenoideo lateral {o}|Músculo pequeño.|Cierra las cuerdas vocales.|Al costado del cricoides.
transverse_arytenoid_muscle|Aritenoideo transverso|Músculo pequeño.|Junta los dos aritenoides.|Atrás, entre los aritenoides.
oblique_arytenoid%=ary_epiglottic_part_of_oblique_arytenoid_muscle|Aritenoideo oblicuo {o}|Músculo delgado.|Estrecha la entrada de la laringe.|Del aritenoides a la epiglotis.
thyro_arytenoid%=external_part_of_thyro_arytenoid_muscle,thyro_epiglottic_part_of_thyro_arytenoid_muscle|Tiroaritenoideo {o}|Músculo de la cuerda vocal.|Relaja la cuerda para hacer la voz más grave.|Junto a la cuerda vocal.
cricothyroid%=straight_part_of_cricothyroid_muscle,oblique_part_of_cricothyroid_muscle|Cricotiroideo {o}|Músculo en abanico.|Tensa las cuerdas para hacer la voz más aguda.|Por delante, del cricoides al tiroides.
"""

BRONQUIOS = """
right_superior_lobar_bronchus=right_superior_lobar_bronchus,apical_segmental_bronchus_of_right_lung_bi,posterior_segmental_bronchus_of_right_lung_bii,anterior_segmental_bronchus_of_right_lung_biii|Bronquios del lóbulo superior derecho|Bronquio lobar y sus tres ramas: apical, posterior y anterior.|Reparten el aire en el lóbulo superior.|Del bronquio principal derecho al lóbulo superior.
bronquio_medio_d|Bronquios del lóbulo medio|Bronquio lobar y sus ramas lateral y medial.|Reparten el aire en el lóbulo medio.|Del bronquio principal derecho al lóbulo medio.
bronquio_inferior_d|Bronquios del lóbulo inferior derecho|Bronquio lobar y sus cinco ramas: superior y basales.|Reparten el aire en el lóbulo inferior.|Del bronquio principal derecho al lóbulo inferior.
left_superior_lobar_bronchus=left_superior_lobar_bronchus,anterior_segmental_bronchus_of_left_lung_biii,apicoposterior_segmental_bronchus_of_left_lung_bi_bii,inferior_lingular_segmental_bronchus_of_left_lung_bv,superior_lingular_segmental_bronchus_of_left_lung_biv|Bronquios del lóbulo superior izquierdo|Bronquio lobar y sus ramas, incluidas las de la língula.|Reparten el aire en el lóbulo superior.|Del bronquio principal izquierdo al lóbulo superior.
bronquio_inferior_i|Bronquios del lóbulo inferior izquierdo|Bronquio lobar y sus ramas: superior y basales.|Reparten el aire en el lóbulo inferior.|Del bronquio principal izquierdo al lóbulo inferior.
"""

DIGESTIVO = """
# Boca
soft_palate|Paladar blando|Pliegue de músculo y mucosa.|Cierra el paso a la nariz al tragar.|Atrás del paladar duro.
uvula_of_palate|Úvula|La «campanilla».|Ayuda a cerrar la nariz al tragar y a pronunciar.|Cuelga del paladar blando.
gingiva|Encías|Mucosa firme y rosada.|Sujetan y protegen la base de los dientes.|Alrededor de los dientes.
dentadura|Dentadura|Los 28 dientes de este modelo; no incluye las muelas del juicio.|Cortan, desgarran y muelen la comida.|En el maxilar y la mandíbula.
tongue|Lengua|Órgano de músculo cubierto de papilas.|Siente los sabores, mueve la comida y forma las palabras.|En el piso de la boca.
# Glándulas salivales
parotid_gland%=parotid_gland,accessory_parotid_gland|Glándula parótida {a}|La glándula salival más grande.|Produce saliva líquida que empieza a digerir el almidón.|Delante de la oreja.
parotid_duct%|Conducto parotídeo {o}|Tubo delgado.|Lleva la saliva a la boca, junto a las muelas de arriba.|De la parótida a la mejilla.
submandibular_gland%|Glándula submandibular {a}|Glándula que da la mayor parte de la saliva.|Humedece la boca.|Debajo de la mandíbula.
submandibular_duct%|Conducto submandibular {o}|Tubo delgado.|Lleva la saliva debajo de la lengua.|Por el piso de la boca.
sublingual_gland%|Glándula sublingual {a}|La glándula salival mayor más pequeña.|Produce saliva espesa.|Debajo de la lengua.
# Garganta y esófago
faringe=nasopharynx,oropharynx,laryngopharynx|Faringe|Tubo de músculo de la garganta.|Empuja la comida hacia el esófago.|Detrás de la nariz, la boca y la laringe.
oesophagus|Esófago|Tubo muscular de 25 cm.|Lleva la comida al estómago con ondas de contracción.|De la faringe al estómago, atravesando el diafragma.
# Estómago
@ESTOMAGO
# Hígado, vesícula y páncreas
liver|Hígado|El órgano interno más grande: pesa kilo y medio.|Limpia la sangre, fabrica bilis y guarda energía. Tiene más de 500 funciones.|Arriba a la derecha del abdomen, bajo el diafragma.
gallbladder|Vesícula biliar|Bolsa verde con forma de pera.|Guarda la bilis y la suelta para digerir la grasa.|Debajo del hígado.
bile_duct|Vías biliares|Tubos que llevan la bilis.|Conducen la bilis del hígado y la vesícula al duodeno.|Del hígado al duodeno.
pancreas|Páncreas|Glándula alargada.|Produce jugos digestivos e insulina.|Detrás del estómago.
pancreatic_duct=pancreatic_duct,accessory_pancreatic_duct|Conductos pancreáticos|Tubos dentro del páncreas.|Llevan los jugos digestivos al duodeno.|A lo largo del páncreas.
# Intestino delgado
duodenum|Duodeno|Primeros 25 cm del intestino delgado, en forma de C.|Mezcla la comida con bilis y jugo pancreático.|Del estómago al yeyuno; rodea la cabeza del páncreas.
yeyuno|Yeyuno|Segunda parte del intestino delgado, de unos 2.5 m.|Absorbe la mayor parte de los alimentos.|Arriba a la izquierda del abdomen.
ileon|Íleon|Última parte del intestino delgado, de unos 3.5 m.|Absorbe la vitamina B12 y las sales de la bilis.|Abajo a la derecha; termina en el ciego.
# Intestino grueso
ciego|Ciego|Primera parte del intestino grueso, en forma de bolsa.|Recibe lo que llega del intestino delgado.|Abajo a la derecha del abdomen.
vermiform_appendix|Apéndice|Tubo delgado y cerrado.|Tiene tejido de defensa. Si se inflama hay apendicitis.|Cuelga del ciego.
ascending_colon|Colon ascendente|Parte del intestino grueso.|Absorbe agua y sales.|Sube por el lado derecho.
transverse_colon|Colon transverso|Parte del intestino grueso.|Sigue absorbiendo agua.|Cruza el abdomen de derecha a izquierda.
descending_colon|Colon descendente|Parte del intestino grueso.|Guarda las heces.|Baja por el lado izquierdo.
sigmoid_colon|Colon sigmoide y recto|Último tramo, en forma de S.|Guarda las heces hasta evacuar.|Del colon descendente al ano.
taeniae_coli=free_taenia,mesocolic_taenia,omental_taenia|Tenias del colon|Tres cintas de músculo.|Fruncen el colon y forman sus abolladuras.|A lo largo del intestino grueso.
# Peritoneo
lesser_omentum|Epiplón menor|Lámina delgada.|Sujeta el estómago al hígado.|Entre el hígado y el estómago.
mesocolon=mesocolon,meso_appendix|Mesocolon|Lámina con vasos.|Sujeta el colon y le lleva sangre.|Del colon a la pared de atrás.
greater_omentum|Epiplón mayor|Delantal de grasa.|Protege los intestinos y rodea las infecciones.|Cuelga del estómago por delante de los intestinos.
"""

ESTOMAGO = """
mucosa_of_stomach|Mucosa del estómago|Capa interna, con pliegues.|Produce ácido y enzimas, y moco que la protege del ácido.|Por dentro del estómago.
estomago_submucosa|Submucosa del estómago|Capa de tejido con vasos y nervios.|Alimenta la mucosa.|Entre la mucosa y el músculo.
estomago_oblicua|Capa muscular oblicua|Capa de músculo en diagonal; solo la tiene el estómago.|Ayuda a batir la comida.|La más interna de las tres capas de músculo.
estomago_circular|Capa muscular circular|Capa de músculo en anillos.|Aprieta y empuja; al final forma el píloro.|En medio de las tres capas.
estomago_longitudinal|Capa muscular longitudinal|Capa de músculo a lo largo.|Acorta el estómago para mezclar.|La más externa de las tres capas.
stomach|Serosa del estómago|Capa externa, lisa y brillante.|Permite que el estómago se deslice junto a otros órganos.|Por fuera del estómago.
"""

HIGADO = """
# Segmentos del hígado
posterior_segment_of_liver_i|Segmento I (lóbulo caudado)|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre. Cada segmento se puede operar por separado.|Atrás, junto a la vena cava.
left_posterior_lateral_segment_of_liver_ii|Segmento II|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre y fabrica bilis.|A la izquierda, arriba.
left_anterior_lateral_segment_of_liver_iii|Segmento III|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre y fabrica bilis.|A la izquierda, abajo.
left_medial_segment_of_liver_iv|Segmento IV|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre y fabrica bilis.|En el centro.
anterior_medial_segment_of_liver_v|Segmento V|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre y fabrica bilis.|A la derecha, adelante y abajo.
anterior_lateral_segment_of_liver_vi|Segmento VI|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre y fabrica bilis.|A la derecha, abajo.
posterior_lateral_segment_of_liver_vii|Segmento VII|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre y fabrica bilis.|A la derecha, atrás y arriba.
posterior_medial_segment_of_liver_viii|Segmento VIII|Parte del hígado con su propia sangre y su bilis.|Limpia la sangre y fabrica bilis.|A la derecha, arriba.
# Vasos del hígado
hepatic_portal_vein_2|Vena porta|Vena gruesa.|Trae al hígado la sangre con lo que se absorbió en el intestino.|Del intestino y el bazo al hígado.
proper_hepatic_artery=common_hepatic_artery,proper_hepatic_artery|Arteria hepática|Rama del tronco celíaco.|Trae sangre con oxígeno al hígado.|De la aorta al hígado.
hepatic_veins|Venas hepáticas|Venas cortas y anchas.|Sacan la sangre ya limpia.|Del hígado a la vena cava inferior.
"""

URINARIO = """
# Riñones por dentro
renal_papillae%|Papilas renales {as}|Puntas de las pirámides.|Por ellas gotea la orina.|En la punta de cada pirámide.
renal_pyramids%|Pirámides renales {as}|Conos de tubos muy finos.|Concentran la orina y ahorran agua.|En la médula del riñón.
renal_columns%|Columnas renales {as}|Corteza que entra entre las pirámides.|Dan paso a los vasos.|Entre las pirámides.
minor_calices%|Cálices menores {os}|Copas pequeñas.|Reciben la orina de las papilas.|En la punta de cada papila.
major_calices%|Cálices mayores {os}|Unión de varios cálices menores.|Juntan la orina.|Entre los cálices menores y la pelvis renal.
renal_pelvis%|Pelvis renal {a}|Embudo.|Lleva la orina al uréter.|En el centro del riñón.
intrarenal_arteries%=intrarenal_arteries_of_left_kidney;intrarenal_arteries_of_right_kidney|Arterias internas del riñón {o}|Ramas de la arteria renal.|Llevan la sangre a filtrar.|Entre las pirámides.
intrarenal_veins%=intrarenal_veins_of_left_kidney;intrarenal_veins_of_right_kidney|Venas internas del riñón {o}|Ramas de la vena renal.|Sacan la sangre ya filtrada.|Entre las pirámides.
renal_cortex%|Corteza renal {a}|Capa externa, con un millón de filtros llamados nefronas.|Filtra la sangre: unos 180 litros al día.|Debajo de la cápsula.
fibrous_capsule_of_kidney%=fibrous_capsule_of_kidney,hilum_of_kidney|Cápsula fibrosa del riñón {o}|Envoltura resistente.|Protege el riñón.|Cubre el riñón por fuera.
suprarenal_gland%|Glándula suprarrenal {a}|Glándula con forma de gorro.|Produce adrenalina y cortisol.|Encima del riñón.
# Vasos
abdominal_aorta|Aorta abdominal|La arteria principal del abdomen.|Reparte sangre a los órganos y las piernas.|Delante de la columna.
inferior_vena_cava_abdominal_part|Vena cava inferior|La vena más ancha del cuerpo.|Devuelve la sangre del abdomen y las piernas.|A la derecha de la aorta.
renal_artery%=left_renal_artery,anterior_branch_of_renal_artery_l,posterior_branch_of_renal_artery_l;right_renal_artery,anterior_branch_of_renal_artery_r,posterior_branch_of_renal_artery_r|Arteria renal {a}|Arteria ancha: por las dos pasa la quinta parte de la sangre.|Lleva la sangre al riñón.|De la aorta al riñón.
renal_vein%=left_renal_vein;right_renal_vein|Vena renal {a}|Vena ancha.|Devuelve la sangre filtrada.|Del riñón a la vena cava.
# Vías urinarias
ureter%|Uréter {o}|Tubo muscular de unos 25 cm.|Lleva la orina a la vejiga con pequeñas ondas.|Del riñón a la vejiga.
vejiga_mucosa|Mucosa de la vejiga|Capa interna con pliegues.|Se estira cuando la vejiga se llena y resiste la orina.|Por dentro de la vejiga.
vejiga_trigono|Trígono de la vejiga|Triángulo liso entre los dos uréteres y la uretra.|Avisa que la vejiga está llena.|En el piso de la vejiga.
urinary_bladder|Vejiga|Bolsa de músculo (el detrusor).|Guarda hasta medio litro de orina y la expulsa.|Detrás del pubis.
urethra|Uretra|Tubo que sale de la vejiga.|Saca la orina del cuerpo.|{uretra}
"""

REPRODUCTOR_HOMBRE = """
# Glándulas
prostate|Próstata|Glándula del tamaño de una nuez.|Produce parte del líquido del semen.|Debajo de la vejiga, alrededor de la uretra.
seminal_gland%|Vesícula seminal {a}|Glándula alargada.|Produce la mayor parte del líquido del semen.|Detrás de la vejiga.
# Testículo y conductos
testis%|Testículo {o}|Glándula ovalada.|Produce espermatozoides y testosterona.|En el escroto, más fresco que el resto del cuerpo.
epididymis%|Epidídimo {o}|Tubo muy enrollado de unos 6 m.|En él maduran los espermatozoides.|Detrás del testículo.
ductus_deferens%|Conducto deferente {o}|Tubo muscular de unos 40 cm.|Lleva los espermatozoides. Es el que se corta en la vasectomía.|Del epidídimo a la próstata.
ejaculatory_duct%|Conducto eyaculador {o}|Tubo corto.|Une el conducto deferente y la vesícula seminal con la uretra.|Dentro de la próstata.
testicular_artery%=left_testicular_artery;right_testicular_artery_r|Arteria testicular {a}|Arteria larga y fina.|Lleva sangre al testículo.|Nace de la aorta, cerca de los riñones.
testicular_vein%=left_testicular_vein;right_testicular_vein|Vena testicular {a}|Vena larga.|Devuelve la sangre y enfría la que llega.|Sube al abdomen.
# Pene
corpus_cavernosum_of_penis|Cuerpos cavernosos|Dos cilindros de tejido esponjoso.|Se llenan de sangre en la erección.|A lo largo del pene, arriba.
corpus_spongiosum_of_penis|Cuerpo esponjoso|Cilindro de tejido esponjoso.|Rodea y protege la uretra.|A lo largo del pene, abajo.
glans_penis|Glande|Punta del cuerpo esponjoso.|Tiene muchas terminaciones nerviosas.|En el extremo del pene.
# Vías urinarias vecinas
ureter%|Uréter {o}|Tubo muscular.|Lleva la orina a la vejiga.|Del riñón a la vejiga.
urinary_bladder|Vejiga|Bolsa de músculo.|Guarda la orina.|Encima de la próstata.
urethra|Uretra|Tubo de unos 20 cm.|Saca la orina y el semen.|De la vejiga a la punta del pene.
"""

REPRODUCTOR_MUJER = """
# Útero
utero_endometrio|Endometrio|Capa interna del útero.|Se engrosa cada mes para recibir un embarazo; si no lo hay, sale en la menstruación.|Por dentro del útero.
utero_miometrio|Miometrio|Capa gruesa de músculo.|Se contrae en el parto.|En medio de la pared del útero.
uterus|Perimetrio (superficie del útero)|Capa externa del útero, delgada y lisa.|Protege el útero y lo separa de otros órganos.|Entre la vejiga y el recto.
utero_cuello|Cuello del útero|Parte baja y estrecha del útero, también llamada cérvix.|Se mantiene cerrado en el embarazo y se abre en el parto.|Entre el cuerpo del útero y la vagina.
# Trompas y ovarios
trompa_istmo%|Istmo de la trompa uterina {a}|Tramo angosto de la trompa.|Conduce el óvulo hacia el útero.|Junto al útero.
trompa_ampolla%|Ampolla de la trompa uterina {a}|Tramo más ancho de la trompa.|Aquí suele ocurrir la fecundación.|Entre el istmo y las fimbrias.
trompa_fimbrias%|Fimbrias de la trompa uterina {as}|Flecos en la punta de la trompa.|Atrapan el óvulo que sale del ovario.|Junto al ovario.
ovary%|Ovario {o}|Glándula del tamaño de una almendra.|Guarda y madura los óvulos y produce estrógenos y progesterona.|A cada lado del útero.
ligamento_ovario%|Ligamento propio del ovario {o}|Cordón fibroso.|Sujeta el ovario al útero.|Del ovario al útero.
ovarian_artery%=left_testicular_artery;right_testicular_artery_r|Arteria ovárica {a}|Arteria larga y fina.|Lleva sangre al ovario.|Nace de la aorta, cerca de los riñones.
ovarian_vein%=left_testicular_vein;right_testicular_vein|Vena ovárica {a}|Vena larga.|Devuelve la sangre del ovario.|Sube al abdomen.
# Vagina
vagina|Vagina|Tubo de músculo y mucosa, muy elástico.|Une el útero con el exterior; es el canal del parto.|Entre la uretra y el recto.
# Vías urinarias vecinas
ureter%|Uréter {o}|Tubo muscular.|Lleva la orina a la vejiga.|Del riñón a la vejiga.
urinary_bladder|Vejiga|Bolsa de músculo.|Guarda la orina.|Delante del útero.
urethra|Uretra|Tubo de unos 4 cm.|Saca la orina.|De la vejiga al exterior, delante de la vagina.
"""

MAMA = """
# Glándula mamaria
@LOBULOS
mama_conductos|Conductos galactóforos|Tubos que se juntan hacia el pezón.|Llevan la leche.|De los lóbulos al pezón.
mama_senos|Senos galactóforos|Pequeños ensanchamientos de los conductos.|Juntan la leche antes de salir.|Debajo de la areola.
# Sostén y envoltura
mama_ligamentos|Ligamentos suspensorios (de Cooper)|Láminas fibrosas.|Sostienen la mama y le dan forma.|De la piel al músculo pectoral.
mama_grasa|Tejido adiposo|Grasa entre los lóbulos.|Da volumen y protege la glándula.|Rodea la glándula.
pectoralis_major_l=abdominal_part_of_pectoralis_major_muscle_l,sternocostal_head_of_pectoralis_major_muscle_l,clavicular_head_of_pectoralis_major_muscle_l|Pectoral mayor|Músculo del pecho.|Es la base sobre la que descansa la mama.|Detrás de la mama.
"""

ENDOCRINO = """
# Cabeza
hypothalamus|Hipotálamo|Región pequeña del cerebro.|Dirige a la hipófisis: une los nervios con las hormonas.|Debajo del tálamo.
adenohypophysis|Adenohipófisis|Parte delantera de la hipófisis.|Produce la hormona del crecimiento y las que mandan a otras glándulas.|En la silla turca del cráneo.
neurohypophysis|Neurohipófisis|Parte de atrás de la hipófisis.|Suelta oxitocina y vasopresina.|En la silla turca del cráneo.
pineal_gland|Glándula pineal|Glándula del tamaño de un grano de arroz.|Produce melatonina, la hormona del sueño.|En el centro del cerebro.
# Cuello y pecho
thyroid_cartilage|Cartílago tiroides (referencia)|Cartílago de la laringe.|Sirve para ubicar la glándula tiroides.|En el cuello.
trachea|Tráquea (referencia)|Tubo del aire.|Sirve para ubicar la tiroides y el timo.|En el cuello y el pecho.
superior_parathyroid_gland%|Glándula paratiroides superior {a}|Glándula del tamaño de una lenteja.|Regula el calcio de la sangre.|Detrás de la tiroides, arriba.
inferior_parathyroid_gland%|Glándula paratiroides inferior {a}|Glándula del tamaño de una lenteja.|Regula el calcio de la sangre.|Detrás de la tiroides, abajo.
thyroid_gland|Glándula tiroides|Glándula con forma de mariposa.|Regula la velocidad del metabolismo.|Delante de la tráquea.
timo%=left_lobe_of_thymus;right_lobe_of_thymus|Lóbulo {o} del timo|Órgano grande en la niñez, que se achica con la edad.|En él maduran los linfocitos T.|Detrás del esternón.
# Abdomen y pelvis
suprarrenal_medula%|Médula suprarrenal {a}|Centro de la glándula.|Produce adrenalina en un susto o un esfuerzo.|Dentro de la glándula suprarrenal.
suprarenal_gland%|Corteza suprarrenal {a}|Capa externa de la glándula.|Produce cortisol y aldosterona.|Encima del riñón.
fibrous_capsule_of_kidney%=fibrous_capsule_of_kidney,hilum_of_kidney|Riñón {o} (también produce hormonas)|Órgano que filtra la sangre.|Produce eritropoyetina, que ordena fabricar glóbulos rojos.|Debajo de la suprarrenal.
pancreas|Páncreas|Glándula alargada, con un millón de islotes que producen hormonas.|Produce insulina y glucagón, que regulan el azúcar.|Detrás del estómago.
"""
GONADAS_HOMBRE = """
testis%|Testículo {o}|Glándula ovalada.|Produce testosterona.|En el escroto.
"""
GONADAS_MUJER = """
ovary%|Ovario {o}|Glándula del tamaño de una almendra.|Produce estrógenos y progesterona.|A cada lado del útero.
"""
OTROS = """
# Otros
spleen|Bazo|Órgano blando y rojo oscuro.|Filtra la sangre, retira glóbulos viejos y ayuda a las defensas.|Arriba a la izquierda, detrás del estómago.
"""
