"""Músculos y tendones. Mismo formato que huesos.py; una clave=a,b junta varias mallas en una pieza."""

MUSCULOS = """
# Cabeza y cara
frontalis_muscle%|Músculo frontal {o}|Músculo plano de la frente.|Levanta las cejas y arruga la frente.|De la aponeurosis del cráneo a la piel de las cejas.
occipitalis_muscle%|Músculo occipital {o}|Músculo plano de la nuca.|Tira del cuero cabelludo hacia atrás.|Del occipital a la aponeurosis.
epicranial_aponeurosis%|Aponeurosis epicraneal {a}|Lámina fibrosa que cubre el cráneo como un casco.|Une el músculo frontal con el occipital.|Sobre el cráneo, debajo del cuero cabelludo.
temporoparietalis_muscle%|Músculo temporoparietal {o}|Músculo muy delgado.|Tensa el cuero cabelludo y mueve un poco la oreja.|Encima de la oreja.
temporalis_muscle%|Músculo temporal {o}|Músculo en abanico.|Cierra la boca y lleva la mandíbula hacia atrás.|Del costado del cráneo a la mandíbula.
masseter%=superficial_part_of_masseter,deep_part_of_masseter|Masetero {o}|Músculo corto y muy potente, con dos capas.|Cierra la mandíbula para masticar.|Del pómulo al ángulo de la mandíbula.
medial_pterygoid_muscle%|Pterigoideo medial {o}|Músculo de la masticación.|Cierra la boca y mueve la mandíbula de lado.|Del esfenoides a la cara interna de la mandíbula.
lateral_pterygoid%=superior_head_of_lateral_pterygoid_muscle,inferior_head_of_lateral_pterygoid_muscle|Pterigoideo lateral {o}|Músculo de la masticación, con dos cabezas.|Abre la boca y adelanta la mandíbula.|Del esfenoides al cuello de la mandíbula.
orbicularis_oculi%=orbital_part_of_orbicularis_oculi,palpebral_part_of_orbicularis_oculi|Orbicular del ojo {o}|Músculo en anillo.|Cierra los párpados y reparte las lágrimas.|Alrededor del ojo.
corrugator_supercilii%|Corrugador de la ceja {o}|Músculo pequeño.|Junta las cejas al fruncir el ceño.|Encima de la nariz, bajo la ceja.
procerus_muscle%|Prócer {o}|Músculo pequeño.|Arruga la piel entre las cejas.|En el puente de la nariz.
nasalis_muscle%|Músculo nasal {o}|Músculo delgado.|Estrecha y abre las fosas nasales.|A los lados de la nariz.
depressor_septi_nasi%|Depresor del tabique {o}|Músculo muy pequeño.|Baja la punta de la nariz.|Debajo de la nariz.
levator_nasolabialis%|Elevador del labio y del ala de la nariz {o}|Músculo delgado.|Levanta el labio y abre la nariz.|Al lado de la nariz.
levator_labii_superioris%|Elevador del labio superior {o}|Músculo plano.|Levanta el labio de arriba.|Del borde de la órbita al labio.
levator_anguli_oris%|Elevador del ángulo de la boca {o}|Músculo profundo.|Levanta la comisura al sonreír.|Del maxilar a la comisura.
zygomaticus_major_muscle%|Cigomático mayor {o}|Músculo alargado.|Es el principal músculo de la sonrisa.|Del pómulo a la comisura.
zygomaticus_minor_muscle%|Cigomático menor {o}|Músculo delgado.|Levanta el labio de arriba.|Del pómulo al labio.
risorius_muscle%|Risorio {o}|Músculo delgado.|Estira la comisura hacia un lado.|De la mejilla a la comisura.
bucinator%|Buccinador {o}|Músculo de la mejilla.|Mantiene la comida entre los dientes; también sirve para soplar.|Entre el maxilar y la mandíbula.
orbicularis_oris_muscle%|Orbicular de la boca {o}|Músculo que rodea la boca.|Cierra y adelanta los labios al besar, silbar o hablar.|Dentro de los labios.
depressor_anguli_oris%|Depresor del ángulo de la boca {o}|Músculo triangular.|Baja la comisura al estar triste.|De la mandíbula a la comisura.
depressor_labii_inferioris%|Depresor del labio inferior {o}|Músculo cuadrado.|Baja el labio de abajo.|De la mandíbula al labio.
mentalis_muscle%|Mentoniano {o}|Músculo del mentón.|Levanta la piel del mentón y adelanta el labio.|En la punta de la mandíbula.
genioglossus_muscle%|Geniogloso {o}|Músculo principal de la lengua.|Saca la lengua.|De la mandíbula a la lengua.
hyoglossus_muscle%|Hiogloso {o}|Músculo plano de la lengua.|Baja la lengua.|Del hioides a la lengua.
palatopharyngeus_muscle%|Palatofaríngeo {o}|Músculo del paladar.|Cierra el paso hacia la nariz al tragar.|Del paladar a la faringe.
# Cuello
platysma%|Platisma {o}|Lámina muscular muy delgada bajo la piel.|Tensa la piel del cuello y baja la mandíbula.|Del pecho a la cara.
sternocleidomastoid_muscle%|Esternocleidomastoideo {o}|Músculo largo y visible del cuello.|Gira la cabeza hacia el lado contrario y la inclina.|Del esternón y la clavícula al hueso detrás de la oreja.
digastric%=anterior_belly_of_digastric_muscle,intermediate_tendon_of_digastric_muscle,posterior_belly_of_digastric_muscle|Digástrico {o}|Músculo con dos vientres unidos por un tendón.|Abre la boca y levanta el hioides.|Del temporal al mentón, pasando por el hioides.
stylohyoid_muscle%|Estilohioideo {o}|Músculo delgado.|Sube el hioides al tragar.|Del temporal al hioides.
mylohyoid_muscle%|Milohioideo {o}|Lámina muscular.|Forma el piso de la boca.|De la mandíbula al hioides.
geniohyoid_muscle%|Genihioideo {o}|Músculo corto.|Adelanta el hioides al tragar.|Del mentón al hioides.
sternohyoid_muscle%|Esternohioideo {o}|Músculo en cinta.|Baja el hioides.|Del esternón al hioides.
omohyoid_muscle%|Omohioideo {o}|Músculo largo con dos vientres.|Baja el hioides.|De la escápula al hioides.
sternothyroid_muscle%|Esternotiroideo {o}|Músculo en cinta.|Baja la laringe.|Del esternón al cartílago tiroides.
thyrohyoid_muscle%|Tirohioideo {o}|Músculo corto.|Acerca la laringe al hioides al tragar.|Del cartílago tiroides al hioides.
superior_pharyngeal_constrictor%|Constrictor superior de la faringe {o}|Músculo en media luna.|Empuja la comida hacia abajo.|En la pared de la faringe, arriba.
middle_pharyngeal_constrictor%|Constrictor medio de la faringe {o}|Músculo en abanico.|Empuja la comida hacia abajo.|En la pared de la faringe.
inferior_pharyngeal_constrictor%|Constrictor inferior de la faringe {o}|El más grueso de los constrictores.|Empuja la comida hacia el esófago.|En la pared de la faringe, abajo.
stylopharyngeus_muscle%|Estilofaríngeo {o}|Músculo delgado.|Levanta la faringe al tragar.|Del temporal a la faringe.
scalenus_anterior_muscle%|Escaleno anterior {o}|Músculo profundo del cuello.|Levanta la primera costilla e inclina el cuello.|De las vértebras cervicales a la primera costilla.
scalenus_medius_muscle%|Escaleno medio {o}|El escaleno más largo.|Levanta la primera costilla e inclina el cuello.|De las vértebras cervicales a la primera costilla.
scalenus_posterior_muscle%|Escaleno posterior {o}|Músculo pequeño.|Levanta la segunda costilla.|De las vértebras cervicales a la segunda costilla.
longus_colli_muscle%|Largo del cuello {o}|Músculo profundo.|Dobla el cuello hacia adelante.|Por delante de las vértebras.
longus_capitis_muscle%|Largo de la cabeza {o}|Músculo profundo.|Dobla la cabeza hacia adelante.|De las vértebras cervicales al occipital.
rectus_anterior_capitis_muscle%|Recto anterior de la cabeza {o}|Músculo corto.|Estabiliza la cabeza al inclinarla.|Del atlas al occipital.
rectus_lateralis_capitis_muscle%|Recto lateral de la cabeza {o}|Músculo corto.|Inclina la cabeza de lado.|Del atlas al occipital.
# Nuca y espalda profunda
rectus_posterior_major_capitis_muscle%|Recto posterior mayor de la cabeza {o}|Músculo suboccipital.|Endereza y gira la cabeza.|Del axis al occipital.
rectus_posterior_minor_capitis_muscle%|Recto posterior menor de la cabeza {o}|Músculo suboccipital.|Ajusta la posición de la cabeza.|Del atlas al occipital.
obliquus_superior_capitis_muscle%|Oblicuo superior de la cabeza {o}|Músculo suboccipital.|Inclina la cabeza.|Del atlas al occipital.
obliquus_inferior_capitis_muscle%|Oblicuo inferior de la cabeza {o}|Músculo suboccipital.|Gira la cabeza.|Del axis al atlas.
splenius_capitis_muscle%|Esplenio de la cabeza {o}|Músculo plano.|Endereza y gira la cabeza.|De la columna al cráneo.
splenius_colli_muscle%|Esplenio del cuello {o}|Músculo plano.|Endereza y gira el cuello.|De la columna torácica a la cervical.
semispinalis%=semispinalis_colli_muscle,semispinalis_thoracis_muscle|Semiespinoso {o}|Músculo profundo de la espalda.|Endereza la columna.|A lo largo de la columna, del pecho al cuello.
iliocostalis_muscle%=iliocostalis_lumborum_muscle,iliocostalis_thoracis_muscle,iliocostalis_colli_muscle|Iliocostal {o}|La columna externa del erector de la espalda.|Mantiene la espalda erguida y la inclina.|De la pelvis a las costillas y el cuello.
longissimus%=longissimus_thoracis_muscle,longissimus_colli_muscle,longissimus_capitis_muscle|Longísimo {o}|La columna central del erector de la espalda, la más larga.|Mantiene la espalda y la cabeza erguidas.|De la pelvis al cráneo.
spinalis%=spinalis_thoracis_muscle,spinalis_colli_muscle,spinalis_capitis_muscle|Espinoso {o}|La columna interna del erector de la espalda.|Endereza la columna.|Junto a las apófisis espinosas.
multifidus%=multifidus_lumborum_muscle,multifidus_thoracis_muscle,multifidus_colli_muscle|Multífido {o}|Haces cortos y profundos.|Da estabilidad a cada vértebra.|Del sacro al cuello, pegado a la columna.
rotatores%|Rotadores {os}|Músculos muy cortos.|Informan la posición de la columna y la giran un poco.|De una vértebra a la siguiente.
interspinales%=interspinales_colli_muscles,interspinales_lumborum_muscles,interspinales_thoracis_muscles|Interespinosos {os}|Músculos muy cortos.|Ayudan a enderezar la columna.|Entre las apófisis espinosas.
intertransversarii%=dorsal_parts_of_lateral_intertransversarii_lumborum_muscles,ventral_parts_of_lateral_intertransversarii_lumborum_muscles|Intertransversos lumbares {os}|Músculos muy cortos.|Ayudan a inclinar la columna.|Entre las apófisis transversas lumbares.
serratus_posterior_superior_muscle%|Serrato posterior superior {o}|Músculo delgado.|Levanta las costillas al inspirar.|De la columna a las costillas de arriba.
serratus_posterior_inferior_muscle%|Serrato posterior inferior {o}|Músculo delgado.|Baja las costillas al espirar.|De la columna a las últimas costillas.
quadratus_lumborum_muscle%|Cuadrado lumbar {o}|Músculo profundo de la cintura.|Inclina el tronco y fija la última costilla.|De la pelvis a la duodécima costilla.
# Espalda superficial
levator_scapulae%|Elevador de la escápula {o}|Músculo alargado del cuello.|Encoge el hombro.|De las vértebras cervicales a la escápula.
rhomboid_minor_muscle%|Romboides menor {o}|Músculo pequeño.|Acerca la escápula a la columna.|De la columna a la escápula.
rhomboid_major_muscle%|Romboides mayor {o}|Músculo plano.|Acerca la escápula a la columna.|De la columna a la escápula.
latissimus_dorsi_muscle%|Dorsal ancho {o}|El músculo más ancho del cuerpo.|Baja el brazo y lo lleva atrás, como al nadar o trepar.|De la mitad inferior de la espalda al húmero.
trapezius%=ascending_part_of_trapezius_muscle,transverse_part_of_trapezius_muscle,descending_part_of_trapezius_muscle|Trapecio {o}|Músculo grande con tres partes.|Mueve y sostiene la escápula y ayuda a enderezar la cabeza.|Del cráneo y la columna a la clavícula y la escápula.
# Tórax
diaphragm|Diafragma|Cúpula muscular que separa el pecho del abdomen.|Es el músculo principal de la respiración: al bajar, los pulmones se llenan.|De las costillas y la columna a su tendón central.
transversus_thoracis_muscle%|Transverso del tórax {o}|Músculo delgado.|Baja las costillas al soplar.|Detrás del esternón.
innermost_intercostal_muscles%|Intercostales íntimos {os}|La capa más profunda entre las costillas.|Ayudan a sacar el aire.|Entre las costillas.
internal_intercostal_muscles%|Intercostales internos {os}|Capa media entre las costillas.|Bajan las costillas para sacar el aire.|Entre las costillas.
external_intercostal_muscles%|Intercostales externos {os}|Capa externa entre las costillas.|Levantan las costillas para tomar aire.|Entre las costillas.
levatores_costarum%=levatores_breves_costarum,levatores_longi_costarum|Elevadores de las costillas {os}|Músculos cortos en abanico.|Levantan las costillas.|De las vértebras a la costilla de abajo.
subclavius_muscle%|Subclavio {o}|Músculo pequeño.|Fija la clavícula.|De la primera costilla a la clavícula.
serratus_anterior_muscle%|Serrato anterior {o}|Músculo con dedos, como un serrucho.|Lleva la escápula hacia adelante al empujar.|De las costillas al borde de la escápula.
pectoralis_minor_muscle%|Pectoral menor {o}|Músculo triangular profundo.|Baja y adelanta el hombro.|De las costillas a la apófisis coracoides.
pectoralis_major%=abdominal_part_of_pectoralis_major_muscle,sternocostal_head_of_pectoralis_major_muscle,clavicular_head_of_pectoralis_major_muscle|Pectoral mayor {o}|Músculo grande del pecho, con tres partes.|Acerca el brazo al pecho, como al abrazar.|De la clavícula, el esternón y el abdomen al húmero.
# Abdomen y pelvis
transversus_abdominis_muscle%|Transverso del abdomen {o}|La capa más profunda del abdomen.|Aprieta el abdomen como una faja.|De la espalda a la línea alba.
internal_abdominal_oblique_muscle%|Oblicuo interno {o}|Capa media del abdomen.|Gira e inclina el tronco.|De la pelvis a las costillas y la línea alba.
rectus_abdominis_muscle%|Recto del abdomen {o}|Músculo largo con bandas de tendón que forman los «cuadritos».|Dobla el tronco hacia adelante.|Del pubis a las costillas.
pyramidalis_muscle%|Piramidal del abdomen {o}|Músculo pequeño y triangular; algunas personas no lo tienen.|Tensa la línea alba.|Del pubis a la línea alba.
linea_alba|Línea alba|Banda fibrosa sin músculo.|Une los músculos del abdomen de ambos lados.|En la línea media, del esternón al pubis.
external_abdominal_oblique_muscle%|Oblicuo externo {o}|Capa superficial del abdomen.|Gira e inclina el tronco.|De las costillas a la pelvis y la línea alba.
inguinal_ligament%|Ligamento inguinal {o}|Borde inferior del oblicuo externo.|Marca el límite entre el abdomen y el muslo.|De la cresta del ilion al pubis.
levator_ani%=iliococcygeus_muscle,pubo_analis_muscle,pubococcygeus_muscle,tendinous_arch_of_levator_ani|Elevador del ano {o}|Lámina muscular con tres partes.|Sostiene los órganos de la pelvis y ayuda a la continencia.|Forma el piso de la pelvis.
coccygeus_muscle%|Coccígeo {o}|Músculo triangular.|Completa el piso de la pelvis por detrás.|Del isquion al cóccix.
external_anal_sphincter%|Esfínter externo del ano {o}|Músculo en anillo que se controla a voluntad.|Mantiene cerrado el ano.|Alrededor del canal anal.
# Hombro
subscapularis_muscle%|Subescapular {o}|Músculo del manguito rotador.|Gira el brazo hacia adentro.|De la cara delantera de la escápula al húmero.
supraspinatus_muscle%|Supraespinoso {o}|Músculo del manguito rotador; su tendón es el que más se lesiona.|Empieza a levantar el brazo.|De la parte de arriba de la escápula al húmero.
infraspinatus_muscle%|Infraespinoso {o}|Músculo del manguito rotador.|Gira el brazo hacia afuera.|De la parte de atrás de la escápula al húmero.
teres_minor_muscle%|Redondo menor {o}|Músculo del manguito rotador.|Gira el brazo hacia afuera.|Del borde de la escápula al húmero.
teres_major_muscle%|Redondo mayor {o}|Músculo grueso.|Baja el brazo y lo gira hacia adentro.|De la punta de la escápula al húmero.
deltoid%=acromial_part_of_deltoid_muscle,clavicular_part_of_deltoid_muscle,scapular_spinal_part_of_deltoid_muscle|Deltoides {o}|Músculo que da la forma redonda al hombro.|Levanta el brazo en todas direcciones.|De la clavícula y la escápula al húmero.
# Brazo
coracobrachialis_muscle%|Coracobraquial {o}|Músculo delgado.|Acerca el brazo al cuerpo.|De la coracoides al húmero.
brachialis_muscle%|Braquial {o}|Músculo que está debajo del bíceps.|Es el que más fuerza hace para doblar el codo.|Del húmero al cúbito.
short_head_of_biceps_brachii%|Bíceps braquial, cabeza corta {a}|Una de las dos cabezas del bíceps.|Dobla el codo y voltea la palma hacia arriba.|De la coracoides al radio.
long_head_of_biceps_brachii%|Bíceps braquial, cabeza larga {a}|Una de las dos cabezas del bíceps.|Dobla el codo y voltea la palma hacia arriba.|De la cavidad del hombro al radio.
medial_head_of_triceps_brachii%|Tríceps, cabeza medial {a}|La cabeza más profunda del tríceps.|Estira el codo.|Del húmero a la punta del codo.
lateral_head_of_triceps_brachii%|Tríceps, cabeza lateral {a}|La cabeza externa del tríceps.|Estira el codo con fuerza.|Del húmero a la punta del codo.
long_head_of_triceps_brachii%|Tríceps, cabeza larga {a}|La única cabeza del tríceps que cruza el hombro.|Estira el codo y lleva el brazo atrás.|De la escápula a la punta del codo.
anconeus_muscle%|Ancóneo {o}|Músculo pequeño del codo.|Ayuda a estirar el codo.|Del húmero al cúbito.
# Antebrazo
pronator_quadratus%|Pronador cuadrado {o}|Músculo plano.|Voltea la palma hacia abajo.|Del cúbito al radio, cerca de la muñeca.
flexor_digitorum_profundus%|Flexor profundo de los dedos {o}|Músculo profundo con cuatro tendones.|Dobla la punta de los dedos.|Del cúbito a las falanges distales.
flexor_pollicis_longus%|Flexor largo del pulgar {o}|Músculo profundo.|Dobla la punta del pulgar.|Del radio al pulgar.
flexor_digitorum_superficialis%=humero_ulnar_head_of_flexor_digitorum_superficialis,radial_head_of_flexor_digitorum_superficialis|Flexor superficial de los dedos {o}|Músculo con cuatro tendones.|Dobla los dedos por la mitad.|Del húmero, el radio y el cúbito a las falanges medias.
pronator_teres%=superficial_head_of_pronator_teres,deep_head_of_pronator_teres|Pronador redondo {o}|Músculo con dos cabezas.|Voltea la palma hacia abajo.|Del húmero y el cúbito al radio.
flexor_carpi_radialis%|Flexor radial del carpo {o}|Músculo alargado.|Dobla la muñeca hacia el pulgar.|Del húmero a la base del segundo metacarpiano.
palmaris_longus_muscle%|Palmar largo {o}|Músculo delgado; una de cada siete personas no lo tiene.|Tensa la palma.|Del húmero a la aponeurosis palmar.
flexor_carpi_ulnaris%=humeral_head_of_flexor_carpi_ulnaris,ulnar_head_of_flexor_carpi_ulnaris|Flexor cubital del carpo {o}|Músculo con dos cabezas.|Dobla la muñeca hacia el meñique.|Del húmero y el cúbito al pisiforme.
palmar_aponeurosis%|Aponeurosis palmar {a}|Lámina fibrosa triangular.|Protege la palma y sujeta su piel.|En la palma, debajo de la piel.
flexor_retinaculum_of_wrist%|Retináculo flexor {o}|Banda fibrosa transversal.|Forma el techo del túnel carpiano.|En la muñeca, del lado de la palma.
supinator%|Supinador {o}|Músculo que envuelve el radio.|Voltea la palma hacia arriba.|Del cúbito al radio.
abductor_pollicis_longus%|Abductor largo del pulgar {o}|Músculo profundo.|Separa el pulgar.|Del radio y el cúbito al primer metacarpiano.
extensor_pollicis_brevis%|Extensor corto del pulgar {o}|Músculo profundo.|Estira la base del pulgar.|Del radio al pulgar.
extensor_pollicis_longus%|Extensor largo del pulgar {o}|Músculo profundo.|Estira la punta del pulgar.|Del cúbito al pulgar.
extensor_indicis%|Extensor del índice {o}|Músculo profundo.|Estira el índice solo, para señalar.|Del cúbito al índice.
extensor_carpi_radialis_brevis%|Extensor radial corto del carpo {o}|Músculo del dorso del antebrazo.|Levanta la mano; se irrita en el «codo de tenista».|Del húmero al tercer metacarpiano.
extensor_carpi_radialis_longus%|Extensor radial largo del carpo {o}|Músculo del dorso del antebrazo.|Levanta la mano hacia el pulgar.|Del húmero al segundo metacarpiano.
extensor_digitorum%|Extensor de los dedos {o}|Músculo con cuatro tendones.|Estira los dedos.|Del húmero al dorso de los dedos.
extensor_digiti_minimi%|Extensor del meñique {o}|Músculo delgado.|Estira el meñique.|Del húmero al meñique.
extensor_carpi_ulnaris%=humeral_head_of_extensor_carpi_ulnaris,ulnar_head_of_extensor_carpi_ulnaris|Extensor cubital del carpo {o}|Músculo con dos cabezas.|Levanta la mano hacia el meñique.|Del húmero y el cúbito al quinto metacarpiano.
brachioradialis_muscle%|Braquiorradial {o}|Músculo visible del antebrazo.|Dobla el codo con el pulgar hacia arriba, como al martillar.|Del húmero al radio, junto a la muñeca.
extensor_retinaculum_of_wrist%|Retináculo extensor {o}|Banda fibrosa transversal.|Mantiene los tendones pegados a la muñeca.|En el dorso de la muñeca.
# Mano
dorsal_interossei_muscles_of_hand%|Interóseos dorsales de la mano {os}|Cuatro músculos entre los metacarpianos.|Separan los dedos.|Entre los metacarpianos.
palmar_interossei_muscles%|Interóseos palmares {os}|Músculos delgados.|Juntan los dedos.|Entre los metacarpianos, del lado de la palma.
adductor_pollicis%=oblique_head_of_adductor_pollicis,transverse_head_of_adductor_pollicis|Aductor del pulgar {o}|Músculo con dos cabezas.|Acerca el pulgar a la palma para pellizcar.|Del tercer metacarpiano al pulgar.
opponens_pollicis_muscle%|Oponente del pulgar {o}|Músculo de la base del pulgar.|Lleva el pulgar frente a los otros dedos.|Del trapecio al primer metacarpiano.
flexor_pollicis_brevis%=superficial_head_of_flexor_pollicis_brevis,deep_head_of_flexor_pollicis_brevis|Flexor corto del pulgar {o}|Músculo con dos cabezas.|Dobla la base del pulgar.|De la muñeca al pulgar.
abductor_pollicis_brevis%|Abductor corto del pulgar {o}|Músculo superficial.|Separa el pulgar de la palma.|De la muñeca al pulgar.
opponens_digiti_minimi_muscle_of_hand%|Oponente del meñique {o}|Músculo profundo.|Ahueca la palma.|Del ganchoso al quinto metacarpiano.
flexor_digiti_minimi_of_hand%|Flexor corto del meñique {o}|Músculo pequeño.|Dobla la base del meñique.|Del ganchoso al meñique.
abductor_digiti_minimi_of_hand%|Abductor del meñique {o}|Músculo del borde de la mano.|Separa el meñique.|Del pisiforme al meñique.
lumbrical_muscles_of_hand%|Lumbricales de la mano {os}|Cuatro músculos con forma de lombriz.|Doblan los nudillos con los dedos estirados.|De los tendones flexores al dorso de los dedos.
# Cadera
iliacus_muscle%|Ilíaco {o}|Músculo plano de la pelvis.|Levanta el muslo.|De la cara interna del ilion al fémur.
psoas_major%|Psoas mayor {o}|Músculo largo y profundo.|Levanta el muslo y dobla el tronco.|De las vértebras lumbares al fémur.
piriformis_muscle%|Piriforme {o}|Músculo con forma de pera.|Gira el muslo hacia afuera. El nervio ciático pasa junto a él.|Del sacro al fémur.
superior_gemellus_muscle%|Gemelo superior {o}|Músculo pequeño.|Gira el muslo hacia afuera.|Del isquion al fémur.
obturator_internus%|Obturador interno {o}|Músculo en abanico.|Gira el muslo hacia afuera.|De la cara interna de la pelvis al fémur.
inferior_gemellus_muscle%|Gemelo inferior {o}|Músculo pequeño.|Gira el muslo hacia afuera.|Del isquion al fémur.
obturator_externus%|Obturador externo {o}|Músculo en abanico.|Gira el muslo hacia afuera.|De la cara externa de la pelvis al fémur.
quadratus_femoris_muscle%|Cuadrado femoral {o}|Músculo corto y cuadrado.|Gira el muslo hacia afuera.|Del isquion al fémur.
gluteus_minimus_muscle%|Glúteo menor {o}|El más profundo de los glúteos.|Separa la pierna y mantiene nivelada la pelvis al caminar.|Del ilion al fémur.
gluteus_medius_muscle%|Glúteo medio {o}|Músculo en abanico.|Separa la pierna y evita que la cadera caiga al caminar.|Del ilion al fémur.
gluteus_maximus_muscle%|Glúteo mayor {o}|El músculo más voluminoso del cuerpo.|Endereza la cadera al subir gradas, levantarse o correr.|Del sacro y el ilion al fémur y la cintilla iliotibial.
tensor_fasciae_latae%|Tensor de la fascia lata {o}|Músculo corto del costado de la cadera.|Tensa la cintilla iliotibial y estabiliza la rodilla.|Del ilion a la cintilla.
iliotibial_tract%|Cintilla iliotibial {a}|Banda fibrosa larga.|Estabiliza la rodilla por fuera.|De la cadera a la tibia.
# Muslo
vastus_intermedius_muscle%|Vasto intermedio {o}|Parte profunda del cuádriceps.|Estira la rodilla.|Del fémur a la rótula.
vastus_medialis_muscle%|Vasto medial {o}|Parte interna del cuádriceps.|Estira la rodilla y centra la rótula.|Del fémur a la rótula.
vastus_lateralis_muscle%|Vasto lateral {o}|La parte más grande del cuádriceps.|Estira la rodilla.|Del fémur a la rótula.
rectus_femoris_muscle%|Recto femoral {o}|La parte del cuádriceps que cruza la cadera.|Estira la rodilla y levanta el muslo.|De la pelvis a la rótula.
sartorius_muscle%|Sartorio {o}|El músculo más largo del cuerpo.|Permite cruzar las piernas.|De la cresta del ilion a la tibia, en diagonal.
pectineus_muscle%|Pectíneo {o}|Músculo plano y corto.|Acerca y levanta el muslo.|Del pubis al fémur.
adductor_brevis%|Aductor corto {o}|Músculo triangular.|Acerca el muslo.|Del pubis al fémur.
adductor_longus%|Aductor largo {o}|Músculo triangular superficial.|Acerca el muslo.|Del pubis al fémur.
adductor_minimus%|Aductor mínimo {o}|Parte alta del aductor mayor.|Acerca el muslo.|Del pubis al fémur.
adductor_magnus%|Aductor mayor {o}|El aductor más grande.|Acerca el muslo y ayuda a enderezar la cadera.|Del isquion al fémur.
gracilis_muscle%|Grácil {o}|Músculo largo y delgado.|Acerca el muslo y dobla la rodilla.|Del pubis a la tibia.
short_head_of_biceps_femoris%|Bíceps femoral, cabeza corta {a}|Parte del bíceps femoral que nace en el fémur.|Dobla la rodilla.|Del fémur al peroné.
long_head_of_biceps_femoris%|Bíceps femoral, cabeza larga {a}|Uno de los isquiotibiales.|Dobla la rodilla y endereza la cadera.|Del isquion al peroné.
semimembranosus_muscle%|Semimembranoso {o}|Uno de los isquiotibiales, con un tendón plano.|Dobla la rodilla y endereza la cadera.|Del isquion a la tibia.
semitendinosus_muscle%|Semitendinoso {o}|Uno de los isquiotibiales, con un tendón largo.|Dobla la rodilla y endereza la cadera.|Del isquion a la tibia.
# Pierna
popliteus_muscle%|Poplíteo {o}|Músculo corto detrás de la rodilla.|Desbloquea la rodilla para empezar a doblarla.|Del fémur a la tibia.
tibialis_posterior_muscle%|Tibial posterior {o}|El músculo más profundo de la pantorrilla.|Sostiene el arco del pie.|De la tibia y el peroné al navicular.
flexor_digitorum_longus%|Flexor largo de los dedos del pie {o}|Músculo profundo.|Dobla los dedos del pie.|De la tibia a los cuatro dedos pequeños.
flexor_hallucis_longus%|Flexor largo del dedo gordo {o}|Músculo profundo.|Impulsa el paso con el dedo gordo.|Del peroné al dedo gordo.
soleus_muscle%|Sóleo {o}|Músculo ancho y resistente de la pantorrilla.|Mantiene el equilibrio de pie y ayuda a que la sangre regrese al corazón.|De la tibia y el peroné al tendón de Aquiles.
plantaris_muscle%|Plantar delgado {o}|Músculo pequeño con un tendón muy largo.|Ayuda un poco a la pantorrilla.|Del fémur al calcáneo.
medial_head_of_gastrocnemius%|Gastrocnemio medial {o}|La mitad interna de los «gemelos».|Levanta el talón y dobla la rodilla.|Del fémur al tendón de Aquiles.
lateral_head_of_gastrocnemius%|Gastrocnemio lateral {o}|La mitad externa de los «gemelos».|Levanta el talón y dobla la rodilla.|Del fémur al tendón de Aquiles.
calcaneal_tendon%|Tendón de Aquiles {o}|El tendón más grueso y fuerte del cuerpo.|Transmite la fuerza de la pantorrilla al talón.|De los gastrocnemios y el sóleo al calcáneo.
tibialis_anterior_muscle%|Tibial anterior {o}|Músculo junto a la espinilla.|Levanta la punta del pie al caminar.|De la tibia a la cuña medial.
extensor_hallucis_longus%|Extensor largo del dedo gordo {o}|Músculo delgado.|Levanta el dedo gordo.|Del peroné al dedo gordo.
extensor_digitorum_longus%=extensor_digitorum_longus,tendon_of_extensor_digitorum_longus|Extensor largo de los dedos del pie {o}|Músculo con cuatro tendones.|Levanta los dedos del pie.|De la tibia y el peroné a los dedos.
fibularis_tertius_muscle%|Tercer peroneo {o}|Músculo pequeño.|Levanta el borde externo del pie.|Del peroné al quinto metatarsiano.
fibularis_brevis_muscle%|Peroneo corto {o}|Músculo del costado de la pierna.|Voltea la planta hacia afuera.|Del peroné al quinto metatarsiano.
fibularis_longus_muscle%|Peroneo largo {o}|Músculo del costado de la pierna.|Voltea la planta hacia afuera y sostiene el arco.|Del peroné, por debajo del pie, al primer metatarsiano.
# Pie
dorsal_interossei_muscles_of_foot%|Interóseos dorsales del pie {os}|Músculos entre los metatarsianos.|Separan los dedos.|Entre los metatarsianos.
plantar_interossei_muscles%|Interóseos plantares {os}|Músculos delgados.|Juntan los dedos.|Debajo de los metatarsianos.
adductor_hallucis%=oblique_head_of_adductor_hallucis,transverse_head_of_adductor_hallucis|Aductor del dedo gordo {o}|Músculo con dos cabezas.|Acerca el dedo gordo y sostiene el arco.|En la planta, hacia el dedo gordo.
flexor_hallucis_brevis%=medial_head_of_flexor_hallucis_brevis,lateral_head_of_flexor_hallucis_brevis|Flexor corto del dedo gordo {o}|Músculo con dos cabezas.|Dobla la base del dedo gordo.|En la planta, sobre los sesamoideos.
opponens_digiti_minimi_muscle_of_foot%|Oponente del dedo pequeño del pie {o}|Músculo pequeño.|Acerca el quinto metatarsiano.|En el borde externo de la planta.
flexor_digiti_minimi_of_foot%|Flexor corto del dedo pequeño del pie {o}|Músculo pequeño.|Dobla el dedo pequeño.|En el borde externo de la planta.
quadratus_plantae_muscle%|Cuadrado plantar {o}|Músculo de la planta.|Endereza el tirón del flexor largo.|Del calcáneo al tendón del flexor largo.
lumbrical_muscles_of_foot%|Lumbricales del pie {os}|Cuatro músculos pequeños.|Doblan la base de los dedos.|De los tendones flexores a los dedos.
abductor_hallucis%|Abductor del dedo gordo {o}|Músculo del borde interno.|Separa el dedo gordo.|Del calcáneo al dedo gordo.
flexor_digitorum_brevis%|Flexor corto de los dedos del pie {o}|Músculo central de la planta.|Dobla los dedos.|Del calcáneo a los dedos.
abductor_digiti_minimi_of_foot%|Abductor del dedo pequeño del pie {o}|Músculo del borde externo.|Separa el dedo pequeño.|Del calcáneo al dedo pequeño.
extensor_digitorum_brevis%|Extensor corto de los dedos del pie {o}|Músculo del dorso del pie.|Levanta los dedos.|Del calcáneo a los dedos.
extensor_hallucis_brevis%|Extensor corto del dedo gordo {o}|Músculo del dorso del pie.|Levanta el dedo gordo.|Del calcáneo al dedo gordo.
plantar_aponeurosis%|Fascia plantar {a}|Lámina fibrosa gruesa.|Sostiene el arco del pie como una cuerda. Si se inflama duele el talón.|Del calcáneo a los dedos.
"""
