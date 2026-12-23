"""Ojo y oído. Las capas del ojo que no están en el atlas las dibuja herramientas/cuerpo/extras.py."""
OJO = """
# Interior del ojo
ojo_vitreo|Cuerpo vítreo|Gelatina transparente; es casi toda agua.|Mantiene la forma del ojo y la retina en su sitio.|Llena el espacio detrás del cristalino.
ojo_retina|Retina|Capa delgada con unos 100 millones de células sensibles a la luz.|Convierte la luz en señales nerviosas.|Cubre por dentro el fondo del ojo.
ojo_macula|Mácula|Zona amarillenta de la retina, de unos 5 mm.|Da la visión de detalle: leer, reconocer caras.|En el centro del fondo, del lado de la sien.
ojo_fovea|Fóvea|Hoyito en el centro de la mácula, solo con conos.|Es el punto de visión más nítida.|En el centro de la mácula.
ojo_papila|Disco óptico|Punto por donde salen las fibras de la retina.|No tiene células de la luz: es el punto ciego.|En el fondo, del lado de la nariz.
ojo_arterias_retina|Arterias de la retina|Ramas de la arteria central.|Alimentan las capas internas de la retina.|Salen del disco óptico.
ojo_venas_retina|Venas de la retina|Ramas de la vena central.|Recogen la sangre de la retina.|Entran por el disco óptico.
ojo_nucleo_cristalino|Núcleo del cristalino|Centro duro del lente.|Dobla la luz. Con la edad se vuelve opaco: es la catarata.|En el centro del cristalino.
ojo_corteza_cristalino|Corteza del cristalino|Capas de fibras transparentes.|Cambia de forma para enfocar de cerca y de lejos.|Alrededor del núcleo.
ojo_capsula_cristalino|Cápsula del cristalino|Bolsa transparente y elástica.|Envuelve el lente y recibe el tirón de la zónula.|Alrededor del cristalino.
ojo_zonula|Zónula ciliar|Cientos de hilos muy finos.|Cuelga el cristalino y transmite el tirón que lo enfoca.|Del cuerpo ciliar al cristalino.
# Capa media
ojo_coroides|Coroides|Capa llena de vasos, de color oscuro.|Alimenta la retina y absorbe la luz sobrante.|Entre la esclera y la retina.
ojo_ora_serrata|Ora serrata|Borde dentado.|Es el límite donde termina la retina que ve.|Entre la retina y el cuerpo ciliar.
ojo_cuerpo_ciliar|Cuerpo ciliar|Anillo de músculo.|Cambia la forma del cristalino para enfocar.|Detrás del iris.
ojo_procesos_ciliares|Procesos ciliares|Unos 70 pliegues.|Producen el humor acuoso.|En la cara interna del cuerpo ciliar.
ojo_dilatador|Músculo dilatador de la pupila|Fibras en forma de rayos.|Abre la pupila cuando hay poca luz.|En la cara de atrás del iris.
ojo_esfinter|Músculo esfínter de la pupila|Anillo muscular muy fino.|Cierra la pupila cuando hay mucha luz.|En el borde de la pupila.
ojo_iris|Iris|Disco de color; su dibujo es único en cada persona.|Regula cuánta luz entra por la pupila.|Entre la córnea y el cristalino.
# Capa externa
ojo_esclera|Esclera|El «blanco del ojo»: capa fibrosa y resistente.|Protege el ojo y le da forma; en ella se insertan los músculos.|Cubre cinco sextas partes del ojo.
ojo_limbo|Limbo|Anillo de transición.|Guarda las células que renuevan la córnea.|Entre la córnea y la esclera.
ojo_canal_schlemm|Conducto de Schlemm|Canal circular muy fino.|Desagua el humor acuoso. Si se tapa sube la presión: es el glaucoma.|En el ángulo entre la córnea y el iris.
ojo_humor_acuoso|Humor acuoso|Líquido transparente.|Alimenta la córnea y el cristalino y mantiene la presión.|En la cámara anterior, entre la córnea y el iris.
ojo_endotelio|Endotelio de la córnea|Una sola capa de células; no se regenera.|Saca agua de la córnea para que sea transparente.|En la cara de atrás de la córnea.
ojo_estroma|Estroma de la córnea|La capa más gruesa, de fibras muy ordenadas.|Da dos tercios de la fuerza de enfoque del ojo.|En medio de la córnea.
ojo_epitelio|Epitelio de la córnea|Capa de células que se renueva cada semana.|Protege la córnea y sujeta la lágrima.|En la superficie de la córnea.
ojo_conjuntiva|Conjuntiva|Membrana transparente y húmeda.|Lubrica y protege el ojo.|Cubre la parte blanca visible y el revés de los párpados.
# Nervio y vasos
optic_nerve_ii_l|Nervio óptico|Cable de más de un millón de fibras.|Lleva la imagen al cerebro.|Del disco óptico al quiasma.
central_retinal_artery_l|Arteria central de la retina|Arteria muy fina.|Alimenta la retina.|Entra por el centro del nervio óptico.
short_posterior_ciliary_arteries_l|Arterias ciliares posteriores cortas|Arterias pequeñas.|Alimentan la coroides.|Rodean el nervio óptico.
long_posterior_ciliary_arteries_l|Arterias ciliares posteriores largas|Arterias finas.|Alimentan el iris y el cuerpo ciliar.|Recorren el ojo por los lados.
ophthalmic_artery_l|Arteria oftálmica|Arteria principal de la órbita.|Lleva sangre al ojo y sus músculos.|Nace de la carótida interna.
superior_ophthalmic_vein_l|Vena oftálmica superior|Vena de la órbita.|Saca la sangre del ojo.|Va hacia el seno cavernoso.
inferior_ophthalmic_vein_l|Vena oftálmica inferior|Vena de la órbita.|Saca la sangre del ojo.|En el piso de la órbita.
# Músculos del ojo
common_tendinous_ring_l|Anillo tendinoso común|Anillo fibroso.|Es el origen de los cuatro músculos rectos.|En el fondo de la órbita, alrededor del nervio óptico.
medial_rectus_muscle_l|Recto medial|Músculo en cinta.|Mueve el ojo hacia la nariz.|Del anillo tendinoso a la esclera.
lateral_rectus_muscle_l|Recto lateral|Músculo en cinta.|Mueve el ojo hacia afuera.|Del anillo tendinoso a la esclera.
superior_rectus_muscle_l|Recto superior|Músculo en cinta.|Mueve el ojo hacia arriba.|Del anillo tendinoso a la esclera.
inferior_rectus_muscle_l|Recto inferior|Músculo en cinta.|Mueve el ojo hacia abajo.|Del anillo tendinoso a la esclera.
superior_oblique_muscle_l|Oblicuo superior|Músculo que pasa por una polea.|Gira el ojo hacia abajo y hacia afuera.|Del fondo de la órbita, por la tróclea, a la esclera.
trochlea_of_superior_oblique_muscle_l|Tróclea|Polea de cartílago.|Cambia la dirección del tendón del oblicuo superior.|En la esquina de arriba de la órbita.
inferior_oblique_muscle_l|Oblicuo inferior|Músculo corto.|Gira el ojo hacia arriba y hacia afuera.|Del piso de la órbita a la esclera.
suspensory_ligament_of_eyeball_l|Ligamento suspensorio del ojo|Hamaca fibrosa.|Sostiene el ojo desde abajo.|De un lado al otro de la órbita.
levator_palpebrae_superioris_l|Elevador del párpado superior|Músculo delgado.|Abre el ojo.|Del fondo de la órbita al párpado.
# Párpados y lágrimas
lacrimal_gland_l|Glándula lagrimal|Glándula del tamaño de una almendra.|Produce las lágrimas.|Arriba y afuera del ojo.
superior_tarsus_l|Tarso superior|Lámina firme.|Da forma al párpado de arriba y contiene glándulas de grasa.|Dentro del párpado superior.
inferior_tarsus_l|Tarso inferior|Lámina firme.|Da forma al párpado de abajo.|Dentro del párpado inferior.
lacrimal_canaliculus_l=lacrimal_canaliculus_l,ampulla_of_lacrimal_canaliculus_l|Canalículos lagrimales|Tubos muy finos.|Recogen las lágrimas del borde del párpado.|En la esquina interna del ojo.
lacrimal_sac_l|Saco lagrimal|Bolsa pequeña.|Junta las lágrimas.|Junto a la nariz.
nasolacrimal_duct_l|Conducto nasolagrimal|Canal delgado.|Lleva las lágrimas a la nariz; por eso al llorar moquea.|Del saco lagrimal a la fosa nasal.
eyelashes_l|Pestañas|Pelos cortos y curvos.|Protegen el ojo del polvo.|En el borde de los párpados.
"""

OIDO = """
# Oído externo
oreja|Pabellón de la oreja|Lámina de cartílago cubierta de piel.|Recoge el sonido y ayuda a saber de dónde viene.|Al costado de la cabeza.
conducto_auditivo|Conducto auditivo externo|Tubo de unos 2.5 cm, con cera y vellos.|Lleva el sonido al tímpano y lo protege.|De la oreja al tímpano.
tympanic_membrane_l|Tímpano|Membrana muy delgada, de 1 cm.|Vibra con el sonido.|Al fondo del conducto auditivo.
# Oído medio
malleus_l|Martillo|Huesecillo pegado al tímpano.|Recibe la vibración del tímpano.|Entre el tímpano y el yunque.
incus_l|Yunque|Huesecillo intermedio.|Pasa la vibración al estribo.|Entre el martillo y el estribo.
stapes_l|Estribo|El hueso más pequeño del cuerpo: mide 3 mm.|Empuja el líquido del oído interno.|Sobre la ventana oval.
auditory_tube_l|Trompa auditiva|Canal que une el oído con la garganta.|Iguala la presión; se abre al tragar.|Del oído medio a la nasofaringe.
# Oído interno
vestibule_l|Vestíbulo|Cámara central del laberinto.|Siente la gravedad y el movimiento en línea recta.|Entre la cóclea y los conductos semicirculares.
scala_vestibuli_l|Rampa vestibular de la cóclea|Canal en espiral con líquido.|Sube la vibración hasta la punta de la cóclea.|En la mitad de arriba de la cóclea.
scala_tympani_l|Rampa timpánica de la cóclea|Canal en espiral con líquido.|Baja la vibración y la libera.|En la mitad de abajo de la cóclea.
organo_corti|Órgano de Corti|Cinta en espiral con unas 16 000 células ciliadas.|Convierte la vibración en señal nerviosa: aquí se oye.|Entre las dos rampas de la cóclea.
anterior_semicircular_canal_l|Conducto semicircular anterior|Tubo en arco con líquido.|Siente el giro de decir que sí.|En el oído interno.
posterior_semicircular_canal_l|Conducto semicircular posterior|Tubo en arco con líquido.|Siente la inclinación hacia el hombro.|En el oído interno.
lateral_semicircular_canal_l|Conducto semicircular lateral|Tubo en arco con líquido.|Siente el giro de decir que no.|En el oído interno.
common_bony_limb_l|Rama ósea común|Unión de dos conductos.|Junta el líquido de los conductos anterior y posterior.|Entre ambos conductos y el vestíbulo.
# Nervio
cochlear_nerve_l|Nervio coclear|Rama del octavo nervio.|Lleva el sonido al cerebro.|De la cóclea al tronco del encéfalo.
vestibular_nerve_l|Nervio vestibular|Rama del octavo nervio.|Lleva la señal del equilibrio.|Del vestíbulo al tronco del encéfalo.
"""
