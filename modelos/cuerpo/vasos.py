"""Arterias, venas, nervios y ganglios linfáticos.

Formato corto: clave | nombre | a dónde llega o qué recoge | de dónde sale o a dónde va. El resto de la
ficha se escribe solo. Las ramas del atlas que no están en la lista se dibujan con la rama de la que nacen.
"""

ARTERIAS = """
# Aorta
ascending_aorta|Aorta ascendente|todo el cuerpo, y con sus primeras ramas al corazón|Sale del ventrículo izquierdo
aortic_arch|Arco de la aorta|la cabeza y los brazos|Sigue a la aorta ascendente
thoracic_aorta|Aorta torácica|las costillas, el esófago y los bronquios|Sigue al arco de la aorta, junto a la columna
posterior_intercostal_arteries%|Arterias intercostales posteriores {as}|los músculos entre las costillas|Salen de la aorta torácica
subcostal_artery%|Arteria subcostal {a}|la pared del abdomen, debajo de la última costilla|Sale de la aorta torácica
superior_phrenic_arteries|Arterias frénicas superiores|el diafragma, por arriba|Salen de la aorta torácica
abdominal_aorta|Aorta abdominal|los órganos del abdomen y las piernas|Sigue a la torácica debajo del diafragma
inferior_phrenic_artery|Arterias frénicas inferiores|el diafragma, por abajo|Salen de la aorta abdominal
lumbar_arteries%|Arterias lumbares {as}|los músculos de la espalda baja|Salen de la aorta abdominal
median_sacral_artery|Arteria sacra media|el sacro|Sale del final de la aorta
# Cabeza y cuello
brachiocephalic_trunk|Tronco braquiocefálico|el brazo derecho y el lado derecho de la cabeza|Primera rama del arco de la aorta
carotida_comun%=left_common_carotid_artery;right_common_carotid_artery|Arteria carótida común {a}|la cabeza y el cuello; aquí se siente el pulso del cuello|Sube al lado de la tráquea
external_carotid_artery%|Arteria carótida externa {a}|la cara y el cuero cabelludo|Rama de la carótida común
ascending_pharyngeal_artery%|Arteria faríngea ascendente {a}|la garganta|Sale de la carótida externa
facial_artery%|Arteria facial {a}|la cara|Sale de la carótida externa y cruza la mandíbula
occipital_artery%|Arteria occipital {a}|la nuca|Sale de la carótida externa
maxillary_artery%|Arteria maxilar {a}|los dientes, la nariz y los músculos de masticar|Rama final de la carótida externa
middle_meningeal_artery%|Arteria meníngea media {a}|la duramadre; un golpe en la sien puede romperla|Sale de la arteria maxilar
superficial_temporal_artery%|Arteria temporal superficial {a}|el costado de la cabeza; se siente su pulso en la sien|Rama final de la carótida externa
internal_carotid_artery%|Arteria carótida interna {a}|el cerebro y el ojo|Rama de la carótida común; entra en el cráneo
ophthalmic_artery%|Arteria oftálmica {a}|el ojo|Sale de la carótida interna
anterior_cerebral_artery%|Arteria cerebral anterior {a}|la cara interna del cerebro|Sale de la carótida interna
middle_cerebral_artery_m1_segment%|Arteria cerebral media {a}|el costado del cerebro; es la más afectada en los derrames|Sale de la carótida interna
anterior_communicating_artery|Arteria comunicante anterior|el otro lado del cerebro, si falta sangre|Une las dos cerebrales anteriores
posterior_communicating_artery%|Arteria comunicante posterior {a}|la parte de atrás del cerebro|Une la carótida interna con la cerebral posterior
vertebral_artery%|Arteria vertebral {a}|el tronco del encéfalo y el cerebelo|Sale de la subclavia y sube por dentro de las vértebras
basilar_artery|Arteria basilar|el puente y el cerebelo|Se forma al unirse las dos vertebrales
posterior_cerebral_artery%|Arteria cerebral posterior {a}|la corteza de la vista|Sale de la arteria basilar
anterior_spinal_artery%|Arteria espinal anterior {a}|la médula espinal|Sale de la arteria vertebral
# Hombro y brazo
subclavia%=left_subclavian_artery;right_subclavian_artery|Arteria subclavia {a}|el brazo, y parte del cuello y el pecho|Pasa debajo de la clavícula
internal_thoracic_artery%|Arteria torácica interna {a}|el pecho; se usa en cirugías de puente coronario|Sale de la subclavia y baja junto al esternón
thyrocervical_trunk%|Tronco tirocervical {o}|la tiroides y el hombro|Sale de la subclavia
costocervical_trunk%|Tronco costocervical {o}|la nuca y las primeras costillas|Sale de la subclavia
axillary_artery%|Arteria axilar {a}|la axila y el hombro|Sigue a la subclavia
subscapular_artery%|Arteria subescapular {a}|la escápula y el dorsal ancho|Sale de la axilar
thoraco_acromial_artery%|Arteria toracoacromial {a}|los pectorales y el deltoides|Sale de la axilar
lateral_thoracic_artery%|Arteria torácica lateral {a}|el costado del pecho|Sale de la axilar
anterior_circumflex_humeral_artery%|Arteria circunfleja humeral anterior {a}|la cabeza del húmero|Sale de la axilar
posterior_circumflex_humeral_artery%|Arteria circunfleja humeral posterior {a}|el deltoides|Sale de la axilar
brachial_artery%|Arteria braquial {a}|el brazo; en ella se mide la presión|Sigue a la axilar
deep_brachial_artery%|Arteria braquial profunda {a}|el tríceps|Sale de la braquial
radial_artery%|Arteria radial {a}|el lado del pulgar; aquí se toma el pulso|Sale de la braquial en el codo
deep_palmar_arch%|Arco palmar profundo {o}|los huesos de la mano|Final de la arteria radial
ulnar_artery%|Arteria cubital {a}|el lado del meñique|Sale de la braquial en el codo
common_interosseous_artery%|Arteria interósea común {a}|los músculos profundos del antebrazo|Sale de la cubital
superficial_palmar_arch%|Arco palmar superficial {o}|los dedos de la mano|Final de la arteria cubital
# Abdomen
coeliac_trunk|Tronco celíaco|el estómago, el hígado y el bazo|Primera rama grande de la aorta abdominal
left_gastric_artery|Arteria gástrica izquierda|el estómago|Sale del tronco celíaco
splenic_artery|Arteria esplénica|el bazo y el páncreas|Sale del tronco celíaco
common_hepatic_artery|Arteria hepática común|el hígado, el estómago y el duodeno|Sale del tronco celíaco
superior_mesenteric_artery|Arteria mesentérica superior|el intestino delgado y la mitad del grueso|Sale de la aorta
ileocolic_artery|Arteria ileocólica|el íleon, el ciego y el apéndice|Sale de la mesentérica superior
right_colic_artery|Arteria cólica derecha|el colon ascendente|Sale de la mesentérica superior
middle_colic_artery|Arteria cólica media|el colon transverso|Sale de la mesentérica superior
marginal_artery|Arteria marginal del colon|todo el borde del colon|Une las arterias cólicas
inferior_mesenteric_artery|Arteria mesentérica inferior|la segunda mitad del colon y el recto|Sale de la aorta
arteria_renal%=left_renal_artery;right_renal_artery|Arteria renal {a}|el riñón|Sale de la aorta
arteria_gonadal%=left_testicular_artery;right_testicular_artery_r|{gonada_a}|{gonada_t}|Sale de la aorta, debajo de la renal
# Pelvis
common_iliac_artery%|Arteria ilíaca común {a}|la pelvis y la pierna|División final de la aorta
internal_iliac_artery%|Arteria ilíaca interna {a}|los órganos de la pelvis y los glúteos|Sale de la ilíaca común
external_iliac_artery%|Arteria ilíaca externa {a}|la pierna|Sale de la ilíaca común
# Pierna
femoral_artery%|Arteria femoral {a}|el muslo; es ancha y se siente en la ingle|Sigue a la ilíaca externa
deep_femoral_artery%|Arteria femoral profunda {a}|los músculos del muslo|Sale de la femoral
popliteal_artery%|Arteria poplítea {a}|la rodilla|Sigue a la femoral, detrás de la rodilla
anterior_tibial_artery%|Arteria tibial anterior {a}|el frente de la pierna|Sale de la poplítea
dorsalis_pedis_artery%|Arteria dorsal del pie {a}|el dorso del pie; aquí se toma el pulso del pie|Sigue a la tibial anterior
posterior_tibial_artery%|Arteria tibial posterior {a}|la pantorrilla y la planta|Sale de la poplítea
fibular_artery%|Arteria peronea {a}|el lado de afuera de la pierna|Sale de la tibial posterior
lateral_plantar_artery%|Arteria plantar lateral {a}|la planta del pie y los dedos|Sale de la tibial posterior
medial_plantar_artery%|Arteria plantar medial {a}|el arco del pie|Sale de la tibial posterior
"""

VENAS = """
# Venas cavas
superior_vena_cava|Vena cava superior|la cabeza, el cuello, los brazos y el pecho|Entra en la aurícula derecha
inferior_vena_cava_thoracic_part|Vena cava inferior, parte torácica|el abdomen y las piernas|Atraviesa el diafragma y entra en la aurícula derecha
inferior_vena_cava_abdominal_part|Vena cava inferior, parte abdominal|las piernas, la pelvis y los riñones|Sube a la derecha de la aorta
venas_braquiocefalicas%=left_brachiocephalic_vein;right_brachiocephalic_vein|Vena braquiocefálica {a}|el brazo y la mitad de la cabeza|Forma la vena cava superior
azygos_vein|Vena ácigos|la pared del pecho, a la derecha|Va a la vena cava superior
hemi_azygos_vein|Vena hemiácigos|la pared del pecho, a la izquierda|Va a la vena ácigos
accessory_hemi_azygos_vein|Vena hemiácigos accesoria|las costillas de arriba, a la izquierda|Va a la vena ácigos
# Cabeza y cuello
superior_sagittal_sinus|Seno sagital superior|la superficie del cerebro|Corre por la línea media, bajo el cráneo
inferior_sagittal_sinus|Seno sagital inferior|la cara interna del cerebro|Va al seno recto
straight_sinus|Seno recto|el centro del cerebro|Va a la confluencia de los senos
occipital_sinus|Seno occipital|el cerebelo|Va a la confluencia de los senos
transverse_sinus%|Seno transverso {o}|la parte de atrás del cerebro|Va al seno sigmoideo
sigmoid_sinus%|Seno sigmoideo {o}|casi todo el cerebro|Va a la vena yugular interna
cavernous_sinus%|Seno cavernoso {o}|los ojos y la cara|A los lados de la hipófisis
inferior_petrosal_sinus%|Senos petrosos {os}|la base del cráneo|Van a la yugular interna
superior_ophthalmic_vein%|Vena oftálmica superior {a}|el ojo|Va al seno cavernoso
inferior_ophthalmic_vein%|Vena oftálmica inferior {a}|el piso de la órbita|Va al seno cavernoso
internal_jugular_vein%|Vena yugular interna {a}|el cerebro y la cara|Baja junto a la carótida
external_jugular_vein%|Vena yugular externa {a}|el cuero cabelludo y la cara; se ve en el cuello al hacer fuerza|Va a la vena subclavia
anterior_jugular_vein%|Vena yugular anterior {a}|el frente del cuello|Va a la yugular externa
facial_vein%|Vena facial {a}|la cara|Va a la yugular interna
retromandibular_vein%|Vena retromandibular {a}|la sien y la mandíbula|Pasa dentro de la glándula parótida
vertebral_vein%|Vena vertebral {a}|la nuca|Baja junto a las vértebras
# Brazo
subclavia_v%=left_subclavian_vein;right_subclavian_vein|Vena subclavia {a}|el brazo|Va a la vena braquiocefálica
axillary_vein%|Vena axilar {a}|el brazo y la axila|Va a la subclavia
brachial_veins%|Venas braquiales {as}|los músculos del brazo|Van a la axilar
cephalic_vein%|Vena cefálica {a}|la piel del lado del pulgar|Sube por fuera del brazo hasta la axilar
basilic_vein%|Vena basílica {a}|la piel del lado del meñique|Sube por dentro del brazo hasta la axilar
median_cubital_vein%|Vena mediana del codo {a}|el pliegue del codo; de aquí se saca sangre|Une la cefálica con la basílica
radial_veins%|Venas radiales {as}|el lado del pulgar|Van a las venas braquiales
ulnar_veins%|Venas cubitales {as}|el lado del meñique|Van a las venas braquiales
dorsal_venous_network_of_hand%|Red venosa del dorso de la mano {a}|los dedos; son las venas que se ven en la mano|Va a la cefálica y la basílica
subscapular_vein%|Vena subescapular {a}|la escápula|Va a la axilar
internal_thoracic_veins%|Venas torácicas internas {as}|el frente del pecho|Van a la braquiocefálica
# Abdomen
hepatic_portal_vein_2|Vena porta|el intestino, el estómago y el bazo|Lleva la sangre al hígado antes de volver al corazón
splenic_vein|Vena esplénica|el bazo|Forma la vena porta
superior_mesenteric_vein|Vena mesentérica superior|el intestino delgado|Forma la vena porta
inferior_mesenteric_vein|Vena mesentérica inferior|el final del colon|Va a la vena esplénica
hepatic_veins|Venas hepáticas|el hígado|Van a la vena cava inferior
vena_renal%=left_renal_vein;right_renal_vein|Vena renal {a}|el riñón|Va a la vena cava inferior
vena_gonadal%=left_testicular_vein;right_testicular_vein|{gonada_v}|{gonada_t}|Sube al abdomen
lumbar_veins%|Venas lumbares {as}|la espalda baja|Van a la vena cava inferior
# Pelvis y pierna
common_iliac_vein%|Vena ilíaca común {a}|la pelvis y la pierna|Forma la vena cava inferior
internal_iliac_vein%|Vena ilíaca interna {a}|los órganos de la pelvis|Va a la ilíaca común
external_iliac_vein%|Vena ilíaca externa {a}|la pierna|Va a la ilíaca común
femoral_vein%|Vena femoral {a}|el muslo|Va a la ilíaca externa
deep_femoral_vein%|Vena femoral profunda {a}|los músculos del muslo|Va a la femoral
great_saphenous_vein%|Vena safena mayor {a}|la piel de la pierna; es la vena más larga y la que más forma várices|Sube del tobillo a la ingle
popliteal_vein%|Vena poplítea {a}|la pierna|Va a la femoral
small_saphenous_vein%|Vena safena menor {a}|la piel de la pantorrilla|Va a la poplítea
dorsal_venous_arch_of_foot%|Arco venoso del dorso del pie {o}|los dedos del pie|Va a las venas safenas
anterior_tibial_veins%|Venas tibiales anteriores {as}|el frente de la pierna|Van a la poplítea
posterior_tibial_veins%|Venas tibiales posteriores {as}|la pantorrilla|Van a la poplítea
fibular_veins%|Venas peroneas {as}|el lado de afuera de la pierna|Van a las tibiales posteriores
lateral_plantar_veins%|Venas plantares laterales {as}|la planta del pie|Van a las tibiales posteriores
medial_plantar_veins%|Venas plantares mediales {as}|el arco del pie|Van a las tibiales posteriores
"""

NERVIOS = """
# Nervios craneales
olfactory_nerve_i%|Nervio olfatorio (I) {o}|percibir los olores|Va de la nariz al cerebro
optic_nerve_ii%|Nervio óptico (II) {o}|ver|Va del ojo al quiasma
oculomotor_nerve_iii%|Nervio oculomotor (III) {o}|mover el ojo, abrir el párpado y cerrar la pupila|Sale del mesencéfalo
trochlear_nerve_iv%|Nervio troclear (IV) {o}|mirar hacia abajo y adentro|Sale por detrás del mesencéfalo
trigeminal_nerve_v%|Nervio trigémino (V) {o}|sentir la cara y masticar|Sale del puente
ophthalmic_nerve%|Nervio oftálmico (V1) {o}|sentir la frente y el ojo|Primera rama del trigémino
maxillary_nerve%|Nervio maxilar (V2) {o}|sentir la mejilla y los dientes de arriba|Segunda rama del trigémino
abducens_nerve_vi%|Nervio abducens (VI) {o}|mover el ojo hacia afuera|Sale entre el puente y el bulbo
facial_nerve_vii%|Nervio facial (VII) {o}|hacer gestos y percibir el gusto|Sale del puente y se reparte por la cara
vestibulocochlear_nerve_viii%|Nervio vestibulococlear (VIII) {o}|oír y mantener el equilibrio|Va del oído interno al tronco
glossopharyngeal_nerve_ix%|Nervio glosofaríngeo (IX) {o}|tragar y sentir la garganta|Sale del bulbo
vagus_nerve_x%|Nervio vago (X) {o}|regular el corazón, la respiración y la digestión|Baja del bulbo hasta el abdomen
accessory_nerve_xi%|Nervio accesorio (XI) {o}|girar la cabeza y encoger los hombros|Sale de la médula del cuello
hypoglossal_nerve_xii%|Nervio hipogloso (XII) {o}|mover la lengua|Sale del bulbo
# Sistema autónomo
sympathetic_trunk%|Tronco simpático {o}|preparar al cuerpo para el esfuerzo|Cadena a los lados de la columna
sympathetic_nerves%|Nervios simpáticos {os}|regular los órganos y los vasos|Salen del tronco simpático
# Cuello y plexo braquial
roots_of_brachial_plexus%|Raíces del plexo braquial {as}|mover y sentir todo el brazo|Salen de C5 a T1
superior_trunk_of_brachial_plexus%|Tronco superior del plexo braquial {o}|mover el hombro|Une C5 y C6
middle_trunk_of_brachial_plexus%|Tronco medio del plexo braquial {o}|estirar el brazo|Sigue a C7
inferior_trunk_of_brachial_plexus%|Tronco inferior del plexo braquial {o}|mover la mano|Une C8 y T1
posterior_cord_of_brachial_plexus%|Fascículo posterior {o}|estirar el brazo y la mano|Del plexo braquial
dorsal_scapular_nerve%|Nervio dorsal de la escápula {o}|mover los romboides|De C5
long_thoracic_nerve%|Nervio torácico largo {o}|mover el serrato anterior|De C5 a C7
suprascapular_nerve%|Nervio supraescapular {o}|mover el supraespinoso y el infraespinoso|Del tronco superior
subclavian_nerve%|Nervio subclavio {o}|mover el músculo subclavio|Del tronco superior
lateral_pectoral_nerve%|Nervio pectoral lateral {o}|mover el pectoral mayor|Del fascículo lateral
medial_pectoral_nerve%|Nervio pectoral medial {o}|mover los pectorales|Del fascículo medial
superior_subscapular_nerve%|Nervio subescapular superior {o}|mover el subescapular|Del fascículo posterior
inferior_subscapular_nerve%|Nervio subescapular inferior {o}|mover el redondo mayor|Del fascículo posterior
thoracodorsal_nerve%|Nervio toracodorsal {o}|mover el dorsal ancho|Del fascículo posterior
# Brazo y mano
musculocutaneous_nerve%|Nervio musculocutáneo {o}|doblar el codo|Del fascículo lateral, atraviesa el coracobraquial
axillary_nerve%|Nervio axilar {o}|levantar el brazo (deltoides)|Rodea el cuello del húmero
radial_nerve%|Nervio radial {o}|estirar el codo, la muñeca y los dedos|Baja en espiral detrás del húmero
deep_branch_of_radial_nerve%|Rama profunda del nervio radial {a}|mover los extensores del antebrazo|Sale del radial en el codo
superficial_branch_of_radial_nerve%|Rama superficial del nervio radial {a}|sentir el dorso de la mano|Sale del radial en el codo
median_nerve%|Nervio mediano {o}|mover el pulgar y sentir los tres primeros dedos|Pasa por el túnel carpiano
anterior_interosseous_nerve_of_forearm%|Nervio interóseo anterior {o}|mover los flexores profundos|Sale del mediano
ulnar_nerve%|Nervio cubital {o}|mover los dedos y sentir el meñique; es el del «hueso de la risa»|Pasa detrás del codo
medial_brachial_cutaneous_nerve%|Nervio cutáneo medial del brazo {o}|sentir la piel interna del brazo|Del fascículo medial
medial_antebrachial_cutaneous_nerve%|Nervio cutáneo medial del antebrazo {o}|sentir la piel interna del antebrazo|Del fascículo medial
# Tronco
intercostal_nerves%|Nervios intercostales {os}|respirar y sentir la piel del pecho|Salen de T1 a T11
iliohypogastric_nerve%|Nervio iliohipogástrico {o}|sentir la piel sobre el pubis|Sale de L1
ilio_inguinal_nerve%|Nervio ilioinguinal {o}|sentir la ingle|Sale de L1
genitofemoral_nerve%|Nervio genitofemoral {o}|sentir la ingle y el muslo|Sale de L1 y L2
# Plexo lumbosacro
femoral_nerve%|Nervio femoral {o}|estirar la rodilla|De L2 a L4, pasa por la ingle
saphenous_nerve%|Nervio safeno {o}|sentir la parte interna de la pierna|Sale del femoral
lateral_femoral_cutaneous_nerve%|Nervio cutáneo lateral del muslo {o}|sentir el costado del muslo|De L2 y L3
obturator_nerve%|Nervio obturador {o}|juntar las piernas|De L2 a L4
superior_gluteal_nerve%|Nervio glúteo superior {o}|mover los glúteos medio y menor|Del plexo sacro
nerve_to_piriformis_muscle%|Nervio del piriforme {o}|mover el piriforme|Del plexo sacro
nerve_to_quadratus_femoris_muscle%|Nervio del cuadrado femoral {o}|mover el cuadrado femoral|Del plexo sacro
posterior_femoral_cutaneous_nerve%|Nervio cutáneo posterior del muslo {o}|sentir la parte de atrás del muslo|Del plexo sacro
pudendal_nerve%|Nervio pudendo {o}|la continencia y la sensibilidad del periné|De S2 a S4
# Pierna y pie
sciatic_nerve%|Nervio ciático {o}|mover y sentir casi toda la pierna; es el nervio más grueso del cuerpo|Baja por detrás del muslo
tibial_nerve%|Nervio tibial {o}|bajar la punta del pie|Sale del ciático
medial_plantar_nerve%|Nervio plantar medial {o}|sentir la planta del lado del dedo gordo|Sale del tibial
lateral_plantar_nerve%|Nervio plantar lateral {o}|mover los músculos de la planta|Sale del tibial
medial_sural_cutaneous_nerve%|Nervio sural {o}|sentir el borde externo del pie|Baja por la pantorrilla
common_fibular_nerve%|Nervio peroneo común {o}|levantar el pie|Sale del ciático y rodea el peroné
deep_fibular_nerve%|Nervio peroneo profundo {o}|levantar la punta del pie|Sale del peroneo común
superficial_fibular_nerve%|Nervio peroneo superficial {o}|voltear el pie hacia afuera|Sale del peroneo común
"""

GANGLIOS = """
# Cabeza y cuello
occipital_nodes%|Ganglios occipitales {os}|el cuero cabelludo de atrás|En la nuca
mastoid_nodes%|Ganglios mastoideos {os}|la oreja y el cuero cabelludo|Detrás de la oreja
superficial_parotid_nodes%|Ganglios parotídeos superficiales {os}|la frente y los párpados|Delante de la oreja
deep_parotid_nodes%=infra_auricular_nodes,intraglandular_parotid_nodes,pre_auricular_nodes|Ganglios parotídeos profundos {os}|el oído y la parótida|Dentro de la glándula parótida
facial_nodes%=bucinator_node,mandibular_node,nasolabial_node|Ganglios faciales {os}|la cara|En la mejilla
submandibular_nodes%|Ganglios submandibulares {os}|la boca y los dientes; se inflaman con una infección dental|Debajo de la mandíbula
submental_nodes%|Ganglios submentonianos {os}|el labio y la punta de la lengua|Debajo del mentón
retropharyngeal_nodes%|Ganglios retrofaríngeos {os}|la nariz y la garganta|Detrás de la faringe
superficial_lateral_cervical_nodes%|Ganglios cervicales superficiales {os}|la piel del cuello|Junto a la yugular externa
jugulares_superiores%=jugulodigastric_node,lateral_superior_jugular_node|Ganglios yugulares superiores {os}|las amígdalas; se inflaman en la amigdalitis|Junto a la yugular interna, arriba
jugulares_inferiores%=inferior_deep_lateral_cervical_nodes,anterior_inferior_jugular_nodes|Ganglios yugulares inferiores {os}|la lengua y la laringe|Junto a la yugular interna, abajo
supraclavicular_nodes%|Ganglios supraclaviculares {os}|el pecho y el abdomen|Encima de la clavícula
cervicales_anteriores=paratracheal_cervical_nodes,pretracheal_nodes_l,pretracheal_nodes_r,thyroid_nodes_l,thyroid_nodes_r,superficial_anterior_cervical_nodes|Ganglios cervicales anteriores|la tiroides y la tráquea|Delante del cuello
# Brazo
axilares_a%=anterior_axillary_nodes|Ganglios axilares anteriores {os}|la mama y el pecho; se revisan en el cáncer de mama|En la axila, adelante
axilares_c%=central_axillary_nodes|Ganglios axilares centrales {os}|el resto de los ganglios de la axila|En el centro de la axila
axilares_l%=lateral_axillary_nodes|Ganglios axilares laterales {os}|el brazo|En la axila, junto a la vena
axilares_p%=posterior_axillary_nodes|Ganglios axilares posteriores {os}|la espalda y el hombro|En la axila, atrás
axilares_ap%=apical_axillary_nodes,infraclavicular_nodes,interpectoral_nodes|Ganglios axilares apicales {os}|todos los ganglios de la axila|Debajo de la clavícula
brachial_nodes%|Ganglios braquiales {os}|el brazo|Junto a la arteria braquial
cubital_nodes%=cubital_nodes,supratrochlear_nodes|Ganglios del codo {os}|la mano y el antebrazo|En la cara interna del codo
# Tórax
mediastinicos=brachiocephalic_nodes,node_of_arch_of_azygos_vein,node_of_ligamentum_arteriosum,juxta_oesophageal_nodes|Ganglios del mediastino|el corazón, el timo y el esófago|En el centro del pecho
traqueobronquiales=inferior_tracheobronchial_nodes,superior_tracheobronchial_nodes,paratracheal_thoracic_nodes|Ganglios traqueobronquiales|los pulmones|Donde se divide la tráquea
intrapulmonary_nodes|Ganglios intrapulmonares|los pulmones|Dentro de los pulmones, junto a los bronquios
pericardicos=lateral_pericardial_nodes,prepericardial_nodes,superior_diaphragmatic_nodes|Ganglios pericárdicos y del diafragma|el pericardio y el diafragma|Sobre el diafragma
intercostal_nodes%|Ganglios intercostales {os}|la pared del pecho|Junto a la columna
parasternal_nodes%|Ganglios paraesternales {os}|la parte interna del pecho|Junto al esternón
prevertebral_nodes|Ganglios prevertebrales|el esófago|Delante de la columna
# Abdomen
lumbares_i=lateral_aortic_nodes,pre_aortic_nodes,retro_aortic_nodes|Ganglios lumbares izquierdos|el riñón, la pelvis y la pierna izquierda|Alrededor de la aorta
lumbares_d=lateral_caval_nodes,precaval_nodes,retrocaval_nodes,intermediate_lumbar_nodes|Ganglios lumbares derechos|el riñón, la pelvis y la pierna derecha|Alrededor de la vena cava
coeliac_nodes|Ganglios celíacos|el estómago, el hígado y el páncreas|Junto al tronco celíaco
gastricos=right_gastric_nodes,right_gastro_omental_nodes,retropyloric_nodes,subpyloric_nodes,suprapyloric_node|Ganglios gástricos|el estómago|A lo largo del estómago
pancreaticos=inferior_pancreatic_nodes,superior_pancreatic_nodes,superior_pancreaticoduodenal_nodes,splenic_nodes,cystic_node|Ganglios del páncreas, el bazo y la vesícula|el páncreas, el bazo y la vesícula|Alrededor del páncreas
mesentericos_s=central_superior_mesenteric_nodes,juxta_intestinal_mesenteric_nodes,ileocolic_nodes,appendicular_nodes,precaecal_nodes,retrocaecal_nodes|Ganglios mesentéricos superiores|el intestino delgado y el ciego|En el mesenterio
colicos=middle_colic_nodes,right_colic_nodes,paracolic_superior_mesenteric_nodes,left_colic_nodes,sigmoid_nodes|Ganglios cólicos|el colon|Junto al colon
epigastricos%=inferior_epigastric_nodes|Ganglios epigástricos {os}|la pared del abdomen|En la pared del abdomen, abajo
inferior_diaphragmatic_nodes|Ganglios diafragmáticos inferiores|el diafragma|Debajo del diafragma
# Pelvis y pierna
iliacos_comunes=intermediate_common_iliac_nodes,lateral_common_iliac_nodes,medial_common_iliac_nodes,median_sacral_nodes,subaortic_nodes|Ganglios ilíacos comunes|la pelvis y las piernas|Junto a las arterias ilíacas comunes
iliacos_externos%=intermediate_lacunar_node,lateral_lacunar_node,medial_lacunar_node,intermediate_external_iliac_nodes,medial_external_iliac_nodes,obturator_nodes|Ganglios ilíacos externos {os}|la vejiga y la pierna|Junto a la arteria ilíaca externa
iliacos_internos%=inferior_gluteal_nodes,superior_gluteal_nodes,lateral_sacral_nodes|Ganglios ilíacos internos {os}|los órganos de la pelvis|Junto a la arteria ilíaca interna
vesicales=lateral_vesical_nodes_l,lateral_vesical_nodes_r,postvesical_nodes,prevesical_nodes,pararectal_nodes|Ganglios de la vejiga y el recto|la vejiga y el recto|En la pelvis
inguinales_p%=intermediate_deep_inguinal_node,proximal_deep_inguinal_node|Ganglios inguinales profundos {os}|la pierna|En la ingle, junto a la vena femoral
inguinales_s%=inferior_superficial_inguinal_nodes,superolateral_superficial_inguinal_nodes,superomedial_superficial_inguinal_nodes|Ganglios inguinales superficiales {os}|la piel de la pierna; se sienten al tacto|En la ingle, debajo de la piel
popliteos%=deep_popliteal_nodes,superficial_popliteal_nodes|Ganglios poplíteos {os}|la pierna y el pie|Detrás de la rodilla
tibiales%=anterior_tibial_node,fibular_node,posterior_tibial_node|Ganglios de la pierna {os}|el pie|En la pierna
"""

ORGANOS_LINFATICOS = """
# Órganos linfáticos
timo%=left_lobe_of_thymus;right_lobe_of_thymus|Lóbulo {o} del timo|Órgano grande en la niñez, que se achica con la edad.|En él maduran los linfocitos T.|Detrás del esternón.
palatine_tonsil%|Amígdala palatina {a}|Masa de tejido de defensa.|Atrapa microbios que entran por la boca.|A los lados de la garganta.
spleen|Bazo|Órgano blando y rojo oscuro.|Filtra la sangre y ayuda a las defensas.|Arriba a la izquierda del abdomen.
"""
