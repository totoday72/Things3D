"""Modelos ampliados: lo que forma los órganos y no se ve a simple vista. Mismo formato que huesos.py."""
AMPLIADOS = {
    "piel": ("Piel por capas", "Piel por capas, vista de cerca", """
# Hipodermis
hipodermis|Hipodermis|Capa más profunda, de grasa y tejido suelto.|Guarda energía, abriga y amortigua los golpes.|Debajo de la dermis, sobre los músculos.
grasa|Células de grasa|Células redondas llenas de grasa; se llaman adipocitos.|Guardan energía.|Dentro de la hipodermis.
corpusculo_pacini|Corpúsculo de Pacini|Terminación nerviosa envuelta en capas, como una cebolla.|Siente la vibración y la presión fuerte.|En lo profundo de la piel.
# Dermis
dermis_reticular|Dermis reticular|Capa gruesa de colágeno y fibras elásticas.|Da resistencia y elasticidad; su daño deja estrías.|Encima de la hipodermis.
arteria|Arterias de la piel|Red de arterias con ramas hacia arriba.|Alimentan la piel y sueltan calor.|Entre la dermis y la hipodermis.
vena|Venas de la piel|Red de venas junto a las arterias.|Recogen la sangre; guardan calor cuando hace frío.|Entre la dermis y la hipodermis.
nervio|Nervios de la piel|Fibras nerviosas con ramas.|Llevan el tacto, la temperatura y el dolor.|Por la dermis, hasta los corpúsculos.
glandula_sudoripara|Glándula sudorípara|Tubo enrollado como un ovillo.|Produce el sudor que enfría el cuerpo.|En el fondo de la dermis.
conducto_sudoriparo|Conducto del sudor|Tubo que sube en espiral.|Saca el sudor por un poro.|De la glándula a la superficie.
dermis_papilar|Dermis papilar|Capa delgada con ondas llamadas papilas.|Alimenta la epidermis y forma las huellas digitales.|Encima de la dermis reticular.
corpusculo_meissner|Corpúsculo de Meissner|Terminación nerviosa ovalada.|Siente el tacto suave.|En las papilas de la dermis.
# Pelo
papila_pilosa|Papila del pelo|Botón con vasos.|Alimenta la raíz del pelo.|En el fondo del folículo.
foliculo|Folículo piloso|Funda de la que nace el pelo.|Fabrica el pelo y lo sujeta.|Atraviesa la dermis.
pelo|Pelo|Fibra de queratina.|Protege y abriga.|Sale del folículo.
glandula_sebacea|Glándula sebácea|Racimo de células llenas de grasa.|Produce el sebo que protege el pelo y la piel.|Al costado del folículo.
musculo_erector|Músculo erector del pelo|Músculo muy pequeño.|Levanta el pelo con el frío: es la «piel de gallina».|Del folículo a la dermis papilar.
# Epidermis
estrato_basal|Estrato basal|Una fila de células que se dividen sin parar.|Renueva toda la epidermis cada mes.|Es la capa más profunda de la epidermis.
melanocitos|Melanocitos|Células con brazos que producen melanina.|Dan el color de la piel y la protegen del sol.|En el estrato basal.
estrato_espinoso|Estrato espinoso|Varias filas de células unidas entre sí.|Da firmeza a la piel.|Encima del basal.
estrato_granuloso|Estrato granuloso|Células que se llenan de queratina.|Impide que la piel pierda agua.|Encima del espinoso.
estrato_lucido|Estrato lúcido|Capa transparente.|Refuerza la piel gruesa.|Solo existe en las palmas y las plantas.
estrato_corneo|Estrato córneo|Células muertas y planas, llenas de queratina.|Es la barrera contra el roce, el agua y los microbios.|En la superficie.
"""),
    "diente": ("Diente por dentro", "Muela partida a la mitad", """
# Soporte
hueso_alveolar|Hueso alveolar|Hueso del maxilar o la mandíbula.|Sostiene la raíz.|Alrededor de la raíz.
encia|Encía|Mucosa firme y rosada.|Sella la base del diente contra las bacterias.|Sobre el hueso, alrededor del cuello del diente.
ligamento|Ligamento periodontal|Fibras de un cuarto de milímetro.|Sujeta el diente y amortigua la mordida.|Entre la raíz y el hueso.
cemento|Cemento|Capa parecida al hueso.|Ancla las fibras del ligamento a la raíz.|Cubre la raíz.
# Interior
nervio|Nervio del diente|Fibras nerviosas finas.|Siente el dolor, el frío y el calor.|Entra por la punta de la raíz.
arteria|Arteria del diente|Arteria muy fina.|Alimenta la pulpa.|Entra por la punta de la raíz.
vena|Vena del diente|Vena muy fina.|Recoge la sangre de la pulpa.|Sale por la punta de la raíz.
pulpa|Pulpa y conductos de la raíz|Tejido blando con vasos y nervios.|Mantiene vivo el diente. Se retira en un tratamiento de conducto.|En el centro del diente.
# Corona
dentina|Dentina|Tejido duro y amarillento con canales microscópicos.|Forma la mayor parte del diente y absorbe la fuerza.|Entre la pulpa y el esmalte.
esmalte|Esmalte|El material más duro del cuerpo; no se regenera.|Protege el diente al morder.|Cubre la corona.
"""),
    "hueso": ("Hueso largo por dentro", "Hueso largo abierto", """
# Centro
medula_amarilla|Médula ósea amarilla|Tejido con mucha grasa.|Guarda energía.|En el canal del centro.
arteria_nutricia|Arteria nutricia|Arteria que atraviesa la pared del hueso.|Alimenta la médula y el hueso por dentro.|Entra por la parte media.
endostio|Endostio|Membrana muy delgada.|Contiene células que forman y deshacen hueso.|Forra el canal.
# Pared
hueso_compacto|Hueso compacto|Hueso denso y duro.|Da la resistencia: aguanta más que el concreto.|Forma la pared de la caña.
osteonas|Osteonas (ampliadas)|Cilindros de capas alrededor de un vaso.|Son las unidades del hueso compacto; reparten la carga.|Dentro del hueso compacto.
periostio|Periostio|Membrana con vasos y nervios.|Alimenta el hueso y repara las fracturas; por ella duele un golpe.|Cubre el hueso por fuera.
# Punta superior
esponjoso_superior|Hueso esponjoso superior|Red de barras delgadas.|Resiste con poco peso.|Dentro de la punta de arriba.
medula_roja_superior|Médula ósea roja superior|Tejido entre las barras.|Fabrica las células de la sangre.|En los huecos del hueso esponjoso.
linea_superior|Línea epifisaria superior|Resto del cartílago de crecimiento.|Marca dónde creció el hueso en la niñez.|Entre la punta y la caña.
corteza_superior|Corteza de la epífisis superior|Capa delgada de hueso compacto.|Protege el hueso esponjoso.|Cubre la punta de arriba.
cartilago_superior|Cartílago articular superior|Cartílago liso y resbaloso.|Evita el roce entre los huesos. Su desgaste es la artrosis.|En la superficie de la articulación.
# Punta inferior
esponjoso_inferior|Hueso esponjoso inferior|Red de barras delgadas.|Resiste con poco peso.|Dentro de la punta de abajo.
medula_roja_inferior|Médula ósea roja inferior|Tejido entre las barras.|Fabrica las células de la sangre.|En los huecos del hueso esponjoso.
linea_inferior|Línea epifisaria inferior|Resto del cartílago de crecimiento.|Marca dónde creció el hueso en la niñez.|Entre la punta y la caña.
corteza_inferior|Corteza de la epífisis inferior|Capa delgada de hueso compacto.|Protege el hueso esponjoso.|Cubre la punta de abajo.
cartilago_inferior|Cartílago articular inferior|Cartílago liso y resbaloso.|Evita el roce entre los huesos.|En la superficie de la articulación.
"""),
    "nefrona": ("Nefrona, el filtro del riñón", "Nefrona ampliada", """
# Filtro
arteriola_aferente|Arteriola aferente|Arteria muy fina.|Trae la sangre que se va a filtrar.|Entra al glomérulo.
glomerulo|Glomérulo|Ovillo de capilares.|Filtra la sangre: deja pasar agua y sales, y retiene células y proteínas.|Dentro de la cápsula de Bowman.
arteriola_eferente|Arteriola eferente|Vaso más angosto que el de entrada.|Al ser angosto mantiene la presión del filtro.|Sale del glomérulo.
capsula_bowman|Cápsula de Bowman|Copa de doble pared.|Recoge el líquido filtrado.|Rodea el glomérulo.
# Túbulo
tubulo_proximal|Túbulo contorneado proximal|Tubo enrollado.|Recupera la glucosa y dos tercios del agua.|Sigue a la cápsula.
asa_descendente|Rama descendente del asa de Henle|Tubo delgado que baja.|Deja salir agua.|De la corteza a la médula del riñón.
asa_ascendente|Rama ascendente del asa de Henle|Tubo que sube.|Saca sal, y así permite concentrar la orina.|De la médula a la corteza.
macula_densa|Mácula densa|Grupo de células sensoras.|Mide la sal y regula la presión del filtro.|Donde el túbulo toca al glomérulo.
tubulo_distal|Túbulo contorneado distal|Tubo enrollado.|Ajusta las sales según las hormonas.|Sigue a la rama ascendente.
conducto_colector|Conducto colector|Tubo que recibe muchas nefronas.|Hace el último ajuste de agua y lleva la orina a la papila.|Baja hacia la pelvis renal.
capilares_peritubulares|Capilares peritubulares y vasos rectos|Red de capilares.|Devuelven a la sangre lo que se recupera.|Alrededor de los túbulos.
"""),
    "alveolos": ("Alvéolos del pulmón", "Alvéolos pulmonares ampliados", """
# Vías de aire
bronquiolo_terminal|Bronquiolo terminal|Tubo de medio milímetro, sin cartílago.|Lleva el aire a la zona donde se respira.|Al final del árbol bronquial.
musculo_liso|Músculo liso del bronquiolo|Fibras en espiral.|Abre o cierra el paso; en el asma se cierra.|Alrededor del bronquiolo.
bronquiolo_respiratorio|Bronquiolo respiratorio|Tubo con algunos alvéolos en su pared.|Empieza el intercambio de gases.|Sigue al bronquiolo terminal.
conductos_alveolares|Conductos alveolares|Pasillos rodeados de alvéolos.|Reparten el aire en los sacos.|Entre el bronquiolo y los sacos.
# Alvéolos
alveolos|Alvéolos|Bolsas de un cuarto de milímetro; hay unos 400 millones.|Pasan oxígeno a la sangre y sacan dióxido de carbono.|En racimos, al final de los conductos.
alveolos_abiertos|Alvéolos abiertos|Los mismos alvéolos, cortados para ver por dentro.|Muestran su pared, más delgada que un cabello.|Al final del conducto.
neumocitos_2|Neumocitos tipo II|Células redondeadas.|Producen surfactante, que evita que el alvéolo se cierre.|En la pared del alvéolo.
macrofago|Macrófago alveolar|Célula de defensa que se mueve.|Se come el polvo y los microbios.|Dentro del alvéolo.
# Vasos
arteriola_pulmonar|Arteriola pulmonar|Rama de la arteria pulmonar.|Trae sangre sin oxígeno.|Acompaña al bronquiolo.
red_capilar|Red capilar|Capilares muy finos.|En ellos la sangre recoge el oxígeno en menos de un segundo.|Envuelve los alvéolos.
venula_pulmonar|Vénula pulmonar|Rama de las venas pulmonares.|Lleva al corazón la sangre con oxígeno.|Sale de la red capilar.
"""),
    "vellosidad": ("Vellosidad del intestino", "Vellosidad intestinal y capas de la pared", """
# Capas de la pared
serosa|Serosa|Capa externa, lisa.|Permite que los intestinos se deslicen.|Por fuera del intestino.
musculo_longitudinal|Músculo longitudinal|Fibras a lo largo.|Acorta el intestino para mover la comida.|Debajo de la serosa.
musculo_circular|Músculo circular|Fibras en anillo.|Aprieta y empuja la comida.|Entre el longitudinal y la submucosa.
submucosa|Submucosa|Tejido con vasos y nervios.|Alimenta la mucosa.|Debajo de la mucosa.
muscular_mucosa|Muscular de la mucosa|Capa muscular muy delgada.|Mueve las vellosidades.|En la base de la mucosa.
# Interior de la vellosidad
vaso_quilifero|Vaso quilífero|Vaso linfático cerrado en la punta.|Absorbe las grasas.|En el centro de la vellosidad.
arteriola|Arteriola|Arteria muy fina.|Trae sangre con oxígeno.|Sube por la vellosidad.
venula|Vénula|Vena muy fina.|Lleva al hígado los azúcares y las proteínas absorbidas.|Baja por la vellosidad.
red_capilar|Red capilar|Capilares muy finos.|Recogen los nutrientes.|Debajo del epitelio.
# Superficie
epitelio|Epitelio|Una sola fila de células que se renueva cada cinco días.|Absorbe los nutrientes.|Cubre la vellosidad.
celulas_caliciformes|Células caliciformes|Células con forma de copa.|Producen moco.|Entre las células del epitelio.
microvellosidades|Microvellosidades|Pelitos microscópicos; aquí se ven mucho más grandes.|Multiplican la superficie que absorbe.|En la superficie del epitelio.
criptas|Criptas de Lieberkühn|Hoyos entre las vellosidades.|En ellas nacen las células nuevas.|En la base de las vellosidades.
celulas_paneth|Células de Paneth|Células con gránulos.|Producen sustancias que matan bacterias.|En el fondo de las criptas.
"""),
    "neurona": ("Neurona", "Neurona motora ampliada", """
# Cuerpo de la neurona
nucleolo|Nucléolo|Esfera dentro del núcleo.|Fabrica las piezas de los ribosomas.|Dentro del núcleo.
nucleo|Núcleo|Esfera con el ADN.|Dirige la célula.|En el centro del cuerpo.
reticulo|Cuerpos de Nissl|Membranas con ribosomas.|Fabrican proteínas.|Alrededor del núcleo.
mitocondrias|Mitocondrias|Cápsulas pequeñas.|Producen la energía de la célula.|En el cuerpo de la neurona.
soma|Cuerpo de la neurona|También llamado soma; aquí está abierto.|Suma las señales que llegan.|Entre las dendritas y el axón.
# Entrada
dendritas|Dendritas|Ramas del cuerpo.|Reciben las señales de otras neuronas.|Alrededor del cuerpo.
espinas|Espinas dendríticas|Botones muy pequeños.|Cada una recibe un contacto; cambian al aprender.|Sobre las dendritas.
# Axón
cono_axonico|Cono axónico|Base del axón.|En él se dispara el impulso.|Donde el axón sale del cuerpo.
axon|Axón|Fibra que puede medir un metro.|Lleva el impulso eléctrico.|Del cuerpo a los botones.
mielina|Vaina de mielina|Capas de grasa.|Aísla el axón y acelera el impulso. Se daña en la esclerosis múltiple.|Alrededor del axón, por tramos.
celulas_schwann|Núcleos de las células de Schwann|Cada célula fabrica un tramo de mielina.|Forman la mielina y ayudan a reparar el nervio.|Sobre la mielina.
nodos_ranvier|Nodos de Ranvier|Espacios sin mielina.|El impulso salta de uno a otro.|Entre los tramos de mielina.
# Salida
ramas_terminales|Ramas terminales|División final del axón.|Llevan la señal a varios puntos.|Al final del axón.
botones|Botones sinápticos|Puntas redondeadas.|Sueltan los neurotransmisores.|Al final de cada rama.
neurotransmisores|Neurotransmisores|Moléculas mensajeras.|Pasan la señal a la célula siguiente.|En el espacio entre las dos células.
neurona_siguiente|Célula siguiente|Otra neurona o una fibra de músculo.|Recibe la señal.|Frente a los botones.
"""),
    "ovario": ("Ovario por dentro", "Ovario abierto, con las etapas del óvulo", """
# Tejido
medula|Médula del ovario|Centro con vasos.|Alimenta el ovario.|En el centro.
arteria|Ramas de la arteria ovárica|Vasos enrollados.|Traen sangre y hormonas.|Entran por el hilio.
vena|Ramas de la vena ovárica|Vasos de salida.|Llevan las hormonas al cuerpo.|Salen por el hilio.
corteza|Corteza del ovario|Tejido donde están los folículos.|Protege y madura los óvulos.|Alrededor de la médula.
# Etapas del folículo
foliculos_primordiales|Folículos primordiales|Óvulos en reposo; hay cientos de miles al nacer.|Son la reserva de toda la vida.|En el borde de la corteza.
foliculos_primarios|Folículos primarios|Folículos que empezaron a crecer.|Rodean al óvulo con nuevas células.|En la corteza.
foliculo_secundario|Folículo secundario|Folículo con varias capas.|Empieza a producir estrógenos.|En la corteza.
antro|Antro folicular|Cavidad con líquido.|Alimenta y protege el óvulo.|Dentro del folículo maduro.
ovulo|Óvulo|La célula más grande del cuerpo: una décima de milímetro.|Si se une con un espermatozoide forma un embrión.|Dentro del folículo maduro.
zona_pelucida|Zona pelúcida|Capa transparente.|Deja entrar a un solo espermatozoide.|Alrededor del óvulo.
celulas_granulosas|Células de la granulosa|Capas de células.|Producen estrógenos y alimentan al óvulo.|Forran el folículo.
foliculo_graaf|Folículo de Graaf|Folículo maduro, de unos 2 cm.|Se rompe y suelta el óvulo: es la ovulación.|Junto a la superficie.
cuerpo_luteo|Cuerpo lúteo|Lo que queda del folículo después de ovular; es amarillo.|Produce progesterona para un posible embarazo.|En la corteza.
cuerpo_blanco|Cuerpo blanco|Cicatriz del cuerpo lúteo.|Aparece cuando no hay embarazo.|En la corteza.
# Envolturas
tunica_albuginea|Túnica albugínea|Capa fibrosa.|Da forma al ovario.|Debajo del epitelio.
epitelio_superficial|Epitelio superficial|Una fila de células.|Cubre y protege el ovario.|En la superficie.
"""),
    "testiculo": ("Testículo por dentro", "Testículo abierto", """
# Interior
tabiques|Tabiques|Láminas fibrosas.|Dividen el testículo en unos 250 lobulillos.|De la albugínea al centro.
tubulos_seminiferos|Túbulos seminíferos|Tubos muy enrollados; juntos miden cientos de metros.|Producen los espermatozoides.|Dentro de los lobulillos.
leydig|Células de Leydig|Grupos de células.|Producen testosterona.|Entre los túbulos.
red_testicular|Red testicular|Malla de canales.|Junta los espermatozoides de todos los túbulos.|Hacia el borde de atrás.
conductillos_eferentes|Conductillos eferentes|Tubos en espiral.|Llevan los espermatozoides al epidídimo.|De la red al epidídimo.
# Epidídimo y salida
cabeza_epididimo|Cabeza del epidídimo|Parte ancha del tubo enrollado.|Recibe los espermatozoides.|Arriba y atrás.
cuerpo_epididimo|Cuerpo del epidídimo|Parte media.|En ella los espermatozoides aprenden a nadar.|Detrás del testículo.
cola_epididimo|Cola del epidídimo|Parte final.|Guarda los espermatozoides.|Abajo y atrás.
conducto_deferente|Conducto deferente|Tubo de pared gruesa.|Lleva los espermatozoides hacia la próstata.|Sube desde la cola del epidídimo.
# Vasos
arteria_testicular|Arteria testicular|Arteria larga y enrollada.|Trae la sangre.|Dentro del cordón espermático.
plexo_venoso|Plexo pampiniforme|Red de venas.|Enfría la sangre que llega. Si se dilata es un varicocele.|Alrededor de la arteria.
# Envolturas
tunica_albuginea|Túnica albugínea|Capa blanca y resistente.|Protege y da forma.|Rodea el tejido.
tunica_vaginal|Túnica vaginal|Membrana doble con líquido.|Permite que el testículo se mueva sin roce.|Por fuera de la albugínea.
"""),
}
