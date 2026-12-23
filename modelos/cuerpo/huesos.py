"""Huesos, dientes y cartílagos, y las uniones que los juntan.

Cada línea: clave | nombre | qué es | para qué sirve | dónde va. Con % al final de la clave hay
una pieza de cada lado; {o} y {a} se cambian por izquierdo/derecho o izquierda/derecha.
"""
HUESOS = """
# Cráneo
occipital_bone|Hueso occipital|Hueso plano que forma la parte de atrás y la base del cráneo.|Protege el cerebelo y deja pasar la médula espinal por el agujero magno.|Atrás y abajo del cráneo; descansa sobre la primera vértebra, el atlas.
sphenoid_bone|Hueso esfenoides|Hueso con forma de mariposa que toca a casi todos los del cráneo.|Une los huesos del cráneo entre sí y aloja la hipófisis en la silla turca.|En el centro de la base del cráneo, detrás de los ojos.
sinus_of_sphenoid_bone|Seno esfenoidal|Cavidad llena de aire dentro del esfenoides.|Aligera el cráneo y humedece el aire.|Dentro del cuerpo del esfenoides; se abre hacia la nariz.
ethmoid_bone|Hueso etmoides|Hueso liviano, con láminas muy delgadas.|Forma el techo de la nariz; por sus agujeritos pasan los nervios del olfato.|Entre los dos ojos, delante del esfenoides.
anterior_cells_of_ethmoid_bone%|Celdas etmoidales anteriores {as}|Pequeñas cavidades con aire.|Aligeran el hueso y dan resonancia a la voz.|En la parte delantera del etmoides.
middle_cells_of_ethmoid_bone%|Celdas etmoidales medias {as}|Pequeñas cavidades con aire.|Aligeran el hueso y dan resonancia a la voz.|En el centro del etmoides.
posterior_cells_of_ethmoid_bone%|Celdas etmoidales posteriores {as}|Pequeñas cavidades con aire.|Aligeran el hueso y dan resonancia a la voz.|En la parte de atrás del etmoides.
temporal_bone%|Hueso temporal {o}|Hueso del costado de la cabeza. Su parte interna es de las más duras del cuerpo.|Protege el oído y forma la articulación de la mandíbula.|A la altura de la oreja, debajo del parietal.
parietal_bone%|Hueso parietal {o}|Hueso plano y curvo.|Forma el techo y los costados del cráneo y protege el cerebro.|Se une con el otro parietal en la línea media, con el frontal adelante y el occipital atrás.
frontal_bone|Hueso frontal|Hueso plano de la frente.|Protege la parte delantera del cerebro y forma el techo de las órbitas.|Adelante y arriba del cráneo.
sinus_of_frontal_bone|Seno frontal|Cavidad con aire dentro del hueso frontal.|Aligera el cráneo. Cuando se inflama causa sinusitis.|Encima de las cejas; desemboca en la nariz.
palatine_bone%|Hueso palatino {o}|Hueso pequeño en forma de L.|Forma la parte de atrás del paladar duro y parte de la nariz.|Detrás del maxilar.
vomer|Vómer|Lámina ósea delgada y vertical.|Forma la parte de atrás y de abajo del tabique de la nariz.|En la línea media, entre el esfenoides y el paladar.
inferior_nasal_concha_bone%|Cornete nasal inferior {o}|Lámina de hueso enrollada.|Hace girar el aire para calentarlo, limpiarlo y humedecerlo.|En la pared lateral de la fosa nasal.
lacrimal_bone%|Hueso lagrimal {o}|El hueso más pequeño de la cara, delgado como una uña.|Aloja el saco lagrimal, donde se juntan las lágrimas.|En la pared interna de la órbita.
maxilla%|Maxilar {o}|Hueso principal de la cara.|Sostiene los dientes de arriba y forma el paladar y el piso de la órbita.|Entre la órbita y la boca, a cada lado de la nariz.
nasal_bone%|Hueso nasal {o}|Hueso pequeño y alargado.|Forma el puente de la nariz.|Debajo del frontal; se une con su pareja en la línea media.
zygomatic_bone%|Hueso cigomático {o}|Hueso del pómulo.|Da forma a la mejilla, protege el ojo y sirve de origen al masetero.|Entre el maxilar y el temporal.
mandible|Mandíbula|El hueso más fuerte de la cara y el único del cráneo que se mueve.|Permite masticar y hablar, y sostiene los dientes de abajo.|Se articula con los dos temporales, delante de las orejas.
hyoid_bone|Hueso hioides|Hueso en forma de U que no toca a ningún otro.|Sostiene la lengua y ayuda a tragar.|En el cuello, encima de la laringe; cuelga de músculos y ligamentos.
# Cartílagos de la nariz
nasal_septal_cartilage|Cartílago del tabique nasal|Lámina de cartílago.|Separa las dos fosas nasales y da forma a la nariz.|Delante del vómer y del etmoides.
lateral_process_of_nasal_septal_cartilage%|Cartílago lateral de la nariz {o}|Lámina de cartílago triangular.|Sostiene el costado de la nariz.|Debajo del hueso nasal.
major_alar_cartilage%|Cartílago alar mayor {o}|Cartílago curvo y flexible.|Mantiene abierta la fosa nasal.|En la punta y el ala de la nariz.
# Hombro y brazo
clavicle%|Clavícula {a}|Hueso alargado en forma de S.|Mantiene el hombro separado del pecho y transmite la fuerza del brazo al tronco.|Entre el esternón y el acromion de la escápula.
scapula%|Escápula {a}|Hueso plano y triangular, también llamado omóplato.|Da base a los músculos del hombro y forma la cavidad donde gira el húmero.|Atrás de las costillas, de la segunda a la séptima.
humerus%|Húmero {o}|Hueso largo del brazo.|Es la palanca del brazo: une el hombro con el codo.|De la escápula al radio y el cúbito.
radius%|Radio {o}|Hueso largo del antebrazo, del lado del pulgar.|Gira alrededor del cúbito para voltear la palma de la mano.|Del húmero a la muñeca.
ulna%|Cúbito {o}|Hueso largo del antebrazo, del lado del meñique. También se llama ulna.|Forma la bisagra del codo.|Del húmero a la muñeca; su punta de arriba es el codo.
# Mano
scaphoid_bone%|Escafoides {o}|Hueso de la muñeca con forma de barca.|Une las dos filas del carpo. Es el que más se fractura en la muñeca.|En la primera fila del carpo, del lado del pulgar.
lunate_bone%|Semilunar {o}|Hueso de la muñeca con forma de media luna.|Reparte la carga entre la mano y el radio.|En el centro de la primera fila del carpo.
triquetrum_bone%|Piramidal {o}|Hueso de la muñeca con forma de pirámide.|Ayuda a mover la muñeca hacia los lados.|En la primera fila del carpo, del lado del meñique.
pisiform_bone%|Pisiforme {o}|Hueso pequeño y redondo como un guisante.|Da mejor palanca al músculo flexor cubital del carpo.|Sobre el piramidal, del lado de la palma.
trapezium_bone%|Trapecio de la muñeca {o}|Hueso del carpo con forma de silla de montar.|Permite que el pulgar toque a los demás dedos.|En la base del pulgar.
trapezoid_bone%|Trapezoide {o}|Hueso pequeño del carpo.|Da una base firme al dedo índice.|Entre el trapecio y el hueso grande.
capitate_bone%|Hueso grande {o}|El hueso más grande de la muñeca.|Es el centro alrededor del cual gira la mano.|En medio de la segunda fila del carpo.
hamate_bone%|Hueso ganchoso {o}|Hueso del carpo con un saliente en forma de gancho.|Sostiene los dedos anular y meñique, y su gancho sujeta ligamentos.|En la segunda fila del carpo, del lado del meñique.
@METACARPO
@FALANGES_MANO
# Tórax
manubrium_of_sternum|Manubrio del esternón|Parte de arriba del esternón.|Une las clavículas y las dos primeras costillas con el centro del pecho.|Encima del cuerpo del esternón.
body_of_sternum|Cuerpo del esternón|Placa ósea del centro del pecho.|Protege el corazón y cierra la caja torácica por delante.|Entre el manubrio y el apéndice xifoides.
xiphoid_process|Apéndice xifoides|Punta de abajo del esternón. Es cartílago en los jóvenes y se vuelve hueso con la edad.|Sirve de anclaje al diafragma y a los músculos del abdomen.|En el extremo inferior del esternón.
@COSTILLAS
# Columna vertebral
atlas_c1|Atlas (C1)|Primera vértebra del cuello, en forma de anillo.|Sostiene la cabeza y permite decir que sí.|Entre el occipital y el axis.
axis_c2|Axis (C2)|Segunda vértebra del cuello, con un saliente llamado diente.|El atlas gira alrededor de su diente: permite decir que no.|Entre el atlas y C3.
@VERTEBRAS
sacrum|Sacro|Cinco vértebras soldadas en un solo hueso triangular.|Transmite el peso del tronco a la pelvis.|Entre los dos huesos coxales, debajo de L5.
coccyx|Cóccix|Tres a cinco vértebras pequeñas soldadas; es el resto de una cola.|Sirve de anclaje a músculos y ligamentos del piso de la pelvis.|En la punta de abajo del sacro.
# Pelvis y pierna
hip_bone%|Hueso coxal {o}|Hueso de la cadera: ilion, isquion y pubis soldados en uno.|Sostiene el tronco, protege los órganos de la pelvis y recibe la cabeza del fémur.|Se une atrás con el sacro y adelante con el otro coxal.
femur%|Fémur {o}|El hueso más largo y fuerte del cuerpo.|Carga el peso al estar de pie, caminar y correr.|De la cadera a la rodilla.
patella%|Rótula {a}|Hueso redondeado dentro del tendón del cuádriceps.|Protege la rodilla y da más fuerza para estirar la pierna.|Delante de la rodilla.
tibia%|Tibia {a}|Hueso grueso de la pierna, la espinilla.|Lleva casi todo el peso entre la rodilla y el tobillo.|Del fémur al astrágalo, del lado de adentro.
fibula%|Peroné {o}|Hueso delgado de la pierna. También se llama fíbula.|Da anclaje a los músculos y estabiliza el tobillo.|Al lado de afuera de la tibia.
# Pie
talus%|Astrágalo {o}|Hueso del tobillo. No tiene ningún músculo insertado.|Recibe el peso de la pierna y lo reparte al pie.|Entre la tibia, el peroné y el calcáneo.
calcaneus%|Calcáneo {o}|Hueso del talón, el más grande del pie.|Recibe el primer golpe al caminar y da palanca al tendón de Aquiles.|Debajo del astrágalo.
navicular_bone%|Navicular {o}|Hueso con forma de barquito.|Es la parte más alta del arco interno del pie.|Entre el astrágalo y las tres cuñas.
cuboid_bone%|Cuboides {o}|Hueso con forma de cubo.|Da firmeza al borde externo del pie.|Delante del calcáneo.
medial_cuneiform_bone%|Cuña medial {a}|Hueso en forma de cuña, la más grande de las tres.|Forma el arco del pie y sostiene el dedo gordo.|Entre el navicular y el primer metatarsiano.
intermediate_cuneiform_bone%|Cuña intermedia {a}|Hueso en forma de cuña, la más pequeña.|Traba el arco transversal del pie.|Entre el navicular y el segundo metatarsiano.
lateral_cuneiform_bone%|Cuña lateral {a}|Hueso en forma de cuña.|Forma parte del arco transversal del pie.|Entre el navicular y el tercer metatarsiano.
@METATARSO
@FALANGES_PIE
sesamoid_bones_of_foot%|Sesamoideos del pie {os}|Dos huesitos redondos dentro de un tendón.|Protegen el tendón y dan palanca al dedo gordo.|Debajo de la cabeza del primer metatarsiano.
# Dientes
@DIENTES
"""

UNIONES = """
# Columna vertebral
@DISCOS
anterior_longitudinal_ligament|Ligamento longitudinal anterior|Cinta ancha y resistente.|Evita que la columna se doble demasiado hacia atrás.|Por delante de los cuerpos de las vértebras, del cráneo al sacro.
posterior_longitudinal_ligament|Ligamento longitudinal posterior|Cinta más angosta que la anterior.|Evita que la columna se doble demasiado hacia adelante y contiene los discos.|Dentro del canal vertebral, detrás de los cuerpos.
ligamenta_flava|Ligamentos amarillos|Ligamentos elásticos, amarillos por su elastina.|Ayudan a enderezar la espalda.|Unen la parte de atrás de cada vértebra con la siguiente.
interspinous_ligaments|Ligamentos interespinosos|Láminas delgadas.|Limitan la flexión de la espalda.|Entre las apófisis espinosas.
supraspinous_ligament|Ligamento supraespinoso|Cordón fuerte.|Limita la flexión de la espalda.|Une las puntas de las apófisis espinosas.
nuchal_ligament|Ligamento nucal|Lámina elástica en la línea media de la nuca.|Ayuda a sostener la cabeza sin cansar los músculos.|Del occipital a C7.
intertransverse_ligaments%|Ligamentos intertransversos {os}|Bandas delgadas.|Limitan la inclinación hacia el otro lado.|Entre las apófisis transversas.
# Tórax
costotransverse_ligament%|Ligamentos costotransversos {os}|Ligamentos cortos.|Sujetan cada costilla a la apófisis de su vértebra.|En la espalda, entre costilla y vértebra.
radiate_ligament_of_head_of_rib%|Ligamentos radiados {os}|Ligamentos en abanico.|Fijan la cabeza de la costilla.|De la costilla a los cuerpos vertebrales.
external_intercostal_membrane%|Membrana intercostal externa {a}|Lámina fibrosa.|Completa el espacio entre costillas donde ya no hay músculo externo.|Adelante, junto al esternón.
internal_intercostal_membrane%|Membrana intercostal interna {a}|Lámina fibrosa.|Completa el espacio entre costillas donde ya no hay músculo interno.|Atrás, junto a la columna.
# Mandíbula
articular_disc_of_temporomandibular_joint%|Disco de la mandíbula {o}|Disco de fibrocartílago.|Amortigua y permite que la mandíbula gire y se deslice.|Entre la mandíbula y el temporal.
articular_capsule_of_temporomandibular_joint%|Cápsula de la mandíbula {a}|Funda fibrosa.|Encierra la articulación y el líquido que la lubrica.|Delante de la oreja.
lateral_temporomandibular_ligament%|Ligamento temporomandibular {o}|Ligamento corto y fuerte.|Evita que la mandíbula se vaya hacia atrás.|Por fuera de la cápsula.
stylomandibular_ligament%|Ligamento estilomandibular {o}|Cinta fibrosa.|Limita el avance de la mandíbula.|Del temporal al ángulo de la mandíbula.
sphenomandibular_ligament%|Ligamento esfenomandibular {o}|Cinta delgada.|Sostiene la mandíbula por dentro.|Del esfenoides a la mandíbula.
stylohyoid_ligament%|Ligamento estilohioideo {o}|Cordón fibroso.|Cuelga el hioides del cráneo.|Del temporal al hioides.
# Hombro
articular_capsule_of_glenohumeral_joint%|Cápsula del hombro {a}|Funda fibrosa y amplia.|Encierra la articulación más móvil del cuerpo.|De la escápula al cuello del húmero.
glenoid_labrum%|Rodete glenoideo {o}|Anillo de fibrocartílago.|Hace más profunda la cavidad del hombro.|En el borde de la cavidad de la escápula.
coracohumeral_ligament%|Ligamento coracohumeral {o}|Banda ancha.|Sostiene el peso del brazo colgando.|De la apófisis coracoides al húmero.
superior_glenohumeral_ligament%|Ligamento glenohumeral superior {o}|Refuerzo de la cápsula.|Da estabilidad con el brazo abajo.|Por delante del hombro.
middle_glenohumeral_ligament%|Ligamento glenohumeral medio {o}|Refuerzo de la cápsula.|Da estabilidad con el brazo a media altura.|Por delante del hombro.
inferior_glenohumeral_ligament%|Ligamento glenohumeral inferior {o}|Refuerzo de la cápsula.|Da estabilidad con el brazo levantado.|Por debajo del hombro.
transverse_humeral_ligament%|Ligamento transverso del húmero {o}|Puente fibroso corto.|Mantiene en su canal el tendón del bíceps.|Entre los dos tubérculos del húmero.
coraco_acromial_ligament%|Ligamento coracoacromial {o}|Banda triangular.|Forma un techo que protege el hombro.|De la coracoides al acromion.
conoid_ligament%|Ligamento conoideo {o}|Ligamento en forma de cono.|Sujeta la clavícula a la escápula.|De la coracoides a la clavícula.
trapezoid_ligament%|Ligamento trapezoideo {o}|Ligamento plano.|Sujeta la clavícula a la escápula.|De la coracoides a la clavícula, por fuera del conoideo.
acromioclavicular_ligament%|Ligamento acromioclavicular {o}|Refuerzo fibroso.|Une la clavícula con el acromion.|Encima del hombro.
articular_disc_of_sternoclavicular_joint%|Disco esternoclavicular {o}|Disco de fibrocartílago.|Amortigua entre la clavícula y el esternón.|Dentro de esa articulación.
anterior_sternoclavicular_ligament%|Ligamento esternoclavicular anterior {o}|Banda fibrosa.|Une la clavícula al esternón.|Por delante de la articulación.
costoclavicular_ligament%|Ligamento costoclavicular {o}|Ligamento corto y fuerte.|Evita que la clavícula se levante.|De la primera costilla a la clavícula.
# Codo, antebrazo y mano
articular_capsule_of_elbow_joint%|Cápsula del codo {a}|Funda fibrosa.|Encierra las tres articulaciones del codo.|Alrededor del húmero, el radio y el cúbito.
annular_ligament_of_radius%|Ligamento anular del radio {o}|Anillo fibroso.|Mantiene la cabeza del radio junto al cúbito mientras gira.|Rodea la cabeza del radio.
radial_collateral_ligament%|Ligamento colateral radial {o}|Banda triangular.|Impide que el codo se abra hacia afuera.|Del húmero al ligamento anular.
ulnar_collateral_ligament%|Ligamento colateral cubital {o}|Banda triangular.|Impide que el codo se abra hacia adentro.|Del húmero al cúbito.
interosseous_membrane_of_forearm%|Membrana interósea del antebrazo {a}|Lámina fibrosa.|Une el radio con el cúbito y reparte la carga.|Entre los dos huesos.
articular_disc_of_distal_radio_ulnar_joint%|Disco de la muñeca {o}|Disco triangular de fibrocartílago.|Une el radio y el cúbito y amortigua la muñeca.|Entre el cúbito y el carpo.
articular_capsule_of_radiocarpal_joint%|Cápsula de la muñeca {a}|Funda fibrosa.|Encierra la articulación de la muñeca.|Del radio a la primera fila del carpo.
dorsal_radiocarpal_ligament%|Ligamento radiocarpiano dorsal {o}|Banda fibrosa.|Hace que la mano siga al radio cuando gira.|En el dorso de la muñeca.
radiate_carpal_ligament%|Ligamento radiado del carpo {o}|Fibras en estrella.|Une el hueso grande con sus vecinos.|En la palma de la muñeca.
collateral_metacarpophalangeal_ligaments%|Ligamentos colaterales de los nudillos {os}|Cordones cortos.|Evitan que los dedos se doblen de lado.|A los lados de cada nudillo.
collateral_interphalangeal_ligaments_of_hand%|Ligamentos colaterales de los dedos {os}|Cordones cortos.|Evitan que las falanges se doblen de lado.|A los lados de cada articulación del dedo.
deep_transverse_metacarpal_ligament%|Ligamento metacarpiano transverso profundo {o}|Bandas transversales.|Mantiene juntas las cabezas de los metacarpianos.|En la palma, a la altura de los nudillos.
# Pelvis y cadera
interpubic_disc|Disco de la sínfisis del pubis|Disco de fibrocartílago.|Une los dos huesos de la cadera y amortigua. En el embarazo se ablanda.|Entre los dos pubis.
superior_pubic_ligament|Ligamento púbico superior|Banda fibrosa.|Refuerza la sínfisis.|Encima del disco.
inferior_pubic_ligament|Ligamento púbico inferior|Arco fibroso.|Refuerza la sínfisis.|Debajo del disco.
anterior_sacro_iliac_ligament%|Ligamento sacroilíaco anterior {o}|Lámina fibrosa.|Une el sacro con el ilion.|Por delante de la articulación.
interosseous_sacro_iliac_ligament%|Ligamento sacroilíaco interóseo {o}|El ligamento más fuerte de la articulación.|Soporta el peso del tronco.|Entre el sacro y el ilion.
posterior_sacro_iliac_ligament%|Ligamento sacroilíaco posterior {o}|Haces fibrosos.|Une el sacro con el ilion.|Por detrás de la articulación.
iliolumbar_ligament%|Ligamento iliolumbar {o}|Banda gruesa.|Fija la última vértebra lumbar a la pelvis.|De L5 a la cresta del ilion.
sacrospinous_ligament%|Ligamento sacroespinoso {o}|Ligamento triangular.|Evita que el sacro bascule.|Del sacro a la espina del isquion.
sacrotuberous_ligament%|Ligamento sacrotuberoso {o}|Ligamento largo y fuerte.|Evita que el sacro bascule.|Del sacro a la tuberosidad del isquion.
obturator_membrane%|Membrana obturatriz {a}|Lámina fibrosa.|Cierra el agujero del coxal y da anclaje a dos músculos.|En el agujero obturador.
acetabular_labrum%|Rodete del acetábulo {o}|Anillo de fibrocartílago.|Hace más profunda la cavidad de la cadera y la sella.|En el borde del acetábulo.
ligament_of_head_of_femur%|Ligamento de la cabeza del fémur {o}|Cinta corta dentro de la articulación.|Lleva una pequeña arteria a la cabeza del fémur.|Del fondo del acetábulo a la cabeza del fémur.
articular_capsule_of_hip_joint%|Cápsula de la cadera {a}|Funda fibrosa muy resistente.|Encierra la articulación de la cadera.|Del acetábulo al cuello del fémur.
descending_part_of_iliofemoral_ligament%|Ligamento iliofemoral {o}|Uno de los ligamentos más fuertes del cuerpo.|Impide que el tronco se vaya hacia atrás al estar de pie.|Por delante de la cadera.
pubofemoral_ligament%|Ligamento pubofemoral {o}|Banda fibrosa.|Evita que la pierna se abra demasiado.|Por delante y por debajo de la cadera.
ischiofemoral_ligament%|Ligamento isquiofemoral {o}|Banda en espiral.|Limita el giro hacia adentro.|Por detrás de la cadera.
# Rodilla
medial_meniscus%|Menisco medial {o}|Media luna de fibrocartílago, en forma de C.|Amortigua y reparte el peso. Es el que más se lesiona.|Entre el fémur y la tibia, del lado de adentro.
lateral_meniscus%|Menisco lateral {o}|Media luna de fibrocartílago, casi cerrada.|Amortigua y reparte el peso.|Entre el fémur y la tibia, del lado de afuera.
anterior_cruciate_ligament%|Ligamento cruzado anterior {o}|Cordón fuerte dentro de la rodilla.|Impide que la tibia se vaya hacia adelante.|Cruza por el centro de la rodilla, del fémur a la tibia.
posterior_cruciate_ligament%|Ligamento cruzado posterior {o}|Cordón más grueso que el anterior.|Impide que la tibia se vaya hacia atrás.|Cruza por detrás del anterior.
superficial_part_of_tibial_collateral_ligament%|Ligamento colateral medial {o}|Banda ancha y plana.|Impide que la rodilla se abra hacia adentro.|Del fémur a la tibia, por dentro.
fibular_collateral_ligament%|Ligamento colateral lateral {o}|Cordón redondo.|Impide que la rodilla se abra hacia afuera.|Del fémur al peroné.
transverse_ligament_of_knee%|Ligamento transverso de la rodilla {o}|Cinta delgada.|Une los dos meniscos por delante.|Delante de los meniscos.
infrapatellar_fat_pad%|Grasa infrarrotuliana {a}|Almohadilla de grasa.|Amortigua los golpes en la rodilla.|Debajo de la rótula.
articular_capsule_of_knee_joint%|Cápsula de la rodilla {a}|Funda fibrosa.|Encierra la articulación más grande del cuerpo.|Alrededor del fémur, la tibia y la rótula.
oblique_popliteal_ligament%|Ligamento poplíteo oblicuo {o}|Banda diagonal.|Refuerza la rodilla por detrás.|En la parte de atrás de la cápsula.
# Pierna y pie
interosseous_membrane_of_leg%|Membrana interósea de la pierna {a}|Lámina fibrosa.|Une la tibia con el peroné y separa los músculos.|Entre los dos huesos.
anterior_tibiofibular_ligament%|Ligamento tibioperoneo anterior {o}|Banda fibrosa.|Mantiene juntos la tibia y el peroné.|Encima del tobillo, por delante.
posterior_tibiofibular_ligament%|Ligamento tibioperoneo posterior {o}|Banda fibrosa.|Mantiene juntos la tibia y el peroné.|Encima del tobillo, por detrás.
anterior_talofibular_ligament%|Ligamento talofibular anterior {o}|Cinta corta.|Evita la torcedura del tobillo. Es el que más se lesiona en un esguince.|Del peroné al astrágalo.
calcaneofibular_ligament%|Ligamento calcaneofibular {o}|Cordón.|Sujeta el tobillo por fuera.|Del peroné al calcáneo.
posterior_talofibular_ligament%|Ligamento talofibular posterior {o}|Ligamento fuerte.|Sujeta el tobillo por detrás.|Del peroné al astrágalo.
tibiocalcaneal_ligament%|Ligamento tibiocalcáneo {o}|Parte del ligamento deltoideo.|Sujeta el tobillo por dentro.|De la tibia al calcáneo.
tibionavicular_ligament%|Ligamento tibionavicular {o}|Parte del ligamento deltoideo.|Sujeta el tobillo por dentro.|De la tibia al navicular.
posterior_tibiotalar_ligament%|Ligamento tibioastragalino posterior {o}|Parte profunda del ligamento deltoideo.|Sujeta el tobillo por dentro.|De la tibia al astrágalo.
talocalcaneal_interosseous_ligament%|Ligamento astragalocalcáneo {o}|Ligamento corto y fuerte.|Une los dos huesos más grandes del pie.|Entre el astrágalo y el calcáneo.
plantar_calcaneonavicular_ligament%|Ligamento de resorte {o}|Ligamento calcaneonavicular plantar.|Sostiene el arco interno del pie.|Del calcáneo al navicular.
long_plantar_ligament%|Ligamento plantar largo {o}|El ligamento más largo del pie.|Sostiene el arco externo del pie.|Del calcáneo a los metatarsianos.
deep_transverse_metatarsal_ligament%|Ligamento metatarsiano transverso profundo {o}|Bandas transversales.|Mantiene juntas las cabezas de los metatarsianos.|En la planta, cerca de los dedos.
"""

_ORD = ["primer", "segundo", "tercer", "cuarto", "quinto"]
_EN = ["first", "second", "third", "fourth", "fifth"]
_MANO = ["pulgar", "índice", "dedo medio", "anular", "meñique"]
_PIE = ["dedo gordo del pie", "segundo dedo del pie", "tercer dedo del pie", "cuarto dedo del pie", "dedo pequeño del pie"]
_COSTILLA = ["Primera", "Segunda", "Tercera", "Cuarta", "Quinta", "Sexta", "Séptima", "Octava", "Novena", "Décima",
             "Undécima", "Duodécima"]
_RIB = _EN + ["sixth", "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth"]


def _metacarpo():
    for e, o, d in zip(_EN, _ORD, _MANO):
        yield (f"{e}_metacarpal_bone%|{o.capitalize()} metacarpiano {{o}}|Hueso largo de la palma de la mano.|"
               f"Sostiene la palma y sirve de base al {d}.|De la muñeca al nudillo del {d}.")


def _metatarso():
    for e, o, d in zip(_EN, _ORD, _PIE):
        yield (f"{e}_metatarsal_bone%|{o.capitalize()} metatarsiano {{o}}|Hueso largo de la planta del pie.|"
               f"Lleva el peso hacia la punta del pie y sostiene el {d}.|Del tarso a la base del {d}.")


def _falanges(miembro, dedos):
    partes = (("proximal", "Falange proximal", "la primera, junto a la base"), ("middle", "Falange media", "la de en medio"),
              ("distal", "Falange distal", "la de la punta, bajo la uña"))
    for e, d in zip(_EN, dedos):
        for clave, nombre, cual in partes:
            if clave == "middle" and e == "first":
                continue
            yield (f"{clave}_phalanx_of_{e}_finger_of_{miembro}%|{nombre} del {d} {{a}}|Hueso pequeño del dedo: {cual}.|"
                   f"{'Permite doblar el dedo para agarrar' if miembro == 'hand' else 'Ayuda a impulsar el paso y a mantener el equilibrio'}.|"
                   f"{'En el extremo' if clave == 'distal' else 'En el centro' if clave == 'middle' else 'En la base'} del {d}.")


def _costillas():
    for i, (e, n) in enumerate(zip(_RIB, _COSTILLA)):
        clase = ("Costilla verdadera: llega al esternón con su propio cartílago." if i < 7 else
                 "Costilla falsa: su cartílago se une al de la costilla de arriba." if i < 10 else
                 "Costilla flotante: su punta queda libre.")
        yield (f"{e}_rib%|{n} costilla {{a}}|{clase}|Protege los pulmones y el corazón, y se levanta para respirar.|"
               f"Se articula atrás con la vértebra T{i + 1}.")
        if i < 10:
            yield (f"costal_cartilage_of_{e}_rib%|Cartílago de la {n.lower()} costilla {{o}}|Barra de cartílago flexible.|"
                   f"Da elasticidad al pecho para respirar.|Entre la costilla y "
                   f"{'el esternón' if i < 7 else 'el cartílago de arriba'}.")


def _vertebras():
    for letra, cuantas, zona, uso in (
            ("C", 7, "del cuello", "Sostiene la cabeza y protege la médula espinal, con mucho movimiento."),
            ("T", 12, "del pecho", "Protege la médula espinal y sostiene un par de costillas."),
            ("L", 5, "de la cintura", "Soporta el peso del tronco; las lumbares son las vértebras más grandes.")):
        for n in range(3 if letra == "C" else 1, cuantas + 1):
            sigue = {"C7": "T1", "T12": "L1", "L5": "el sacro"}.get(f"{letra}{n}", f"{letra}{n + 1}")
            antes = {"T1": "C7", "L1": "T12"}.get(f"{letra}{n}", f"{letra}{n - 1}")
            extra = " Su punta se siente en la base de la nuca." if f"{letra}{n}" == "C7" else ""
            yield (f"vertebra_{letra.lower()}{n}|Vértebra {letra}{n}|Vértebra {zona}, con un cuerpo adelante y un arco atrás."
                   f"{extra}|{uso}|Entre {antes} y {sigue}.")


def _discos():
    orden = [f"C{i}" for i in range(2, 8)] + [f"T{i}" for i in range(1, 13)] + [f"L{i}" for i in range(1, 6)] + ["S1"]
    for a, b in zip(orden, orden[1:]):
        k = f"{a.lower()}_{b.lower()}"
        yield (f"nucleus_pulposus_{k}|Núcleo pulposo {a}-{b}|Centro blando del disco, como gelatina.|"
               f"Reparte la presión en todas direcciones. Cuando se sale es una hernia de disco.|En el centro del disco {a}-{b}.")
        yield (f"intervertebral_disc_{k}|Disco intervertebral {a}-{b}|Anillo de fibrocartílago en capas.|"
               f"Amortigua los golpes y permite que la columna se doble.|Entre {a} y {b}.")


def _dientes():
    tipos = (("medial_incisor", "Incisivo central", "Diente de borde afilado.", "Corta los alimentos."),
             ("lateral_incisor", "Incisivo lateral", "Diente de borde afilado, más angosto que el central.", "Corta los alimentos."),
             ("canine", "Canino", "Diente puntiagudo, con la raíz más larga de todas.", "Desgarra los alimentos."),
             ("first_premolar", "Primer premolar", "Diente con dos puntas.", "Aplasta los alimentos."),
             ("second_premolar", "Segundo premolar", "Diente con dos o tres puntas.", "Aplasta los alimentos."),
             ("first_molar_tooth", "Primer molar", "Muela grande; es la primera definitiva que sale, a los 6 años.", "Muele los alimentos."),
             ("second_molar_tooth", "Segundo molar", "Muela grande; sale cerca de los 12 años.", "Muele los alimentos."))
    for lado, hueso, donde in (("upper", "superior", "el maxilar"), ("lower", "inferior", "la mandíbula")):
        for clave, nombre, que, uso in tipos:
            yield f"{lado}_{clave}%|{nombre} {hueso} {{o}}|{que}|{uso}|Su raíz está encajada en {donde}."


GENERADOS = {"METACARPO": _metacarpo, "METATARSO": _metatarso, "FALANGES_MANO": lambda: _falanges("hand", _MANO),
             "FALANGES_PIE": lambda: _falanges("foot", _PIE), "COSTILLAS": _costillas, "VERTEBRAS": _vertebras,
             "DISCOS": _discos, "DIENTES": _dientes}
