# Things3D

Programa en Python con interfaz web para armar y desarmar modelos 3D. Cada pieza
se puede mover, y si se quita una la física afecta al resto.

![Honda H'ness CB350 armada en Things3D](docs/imagenes/hness.jpg)

Modelos incluidos:

- **Edificios › Casa**: bloques sólidos apilados.
- **Tecnología › Computadora**: el equipo completo sobre un escritorio, con sus cables.
- **Tecnología › Case por piezas**: el interior del case, con 22 piezas. También se
  abre desde la Computadora: selecciona el case y presiona *Abrir y armar el case*.
  Lo que armes ahí se ve en la Computadora; el monitor enciende al completar todo.

- **Hogar › Refrigerador con dispensador de hielo**: dos puertas verticales, fábrica de hielo y
  dispensador de hielo y agua. Un submenú para armar todo (243 piezas; el compresor cuenta como
  una), el gabinete (67), el sistema de enfriamiento (62), el compresor por dentro (33), la
  fábrica y el dispensador de hielo (64), el sistema de agua (25), las puertas (51) o el sistema
  eléctrico (37). El botón *Cerrar puertas* las cierra o las abre. Sigue la lista de repuestos
  de Whirlpool; ver *Fuentes del refrigerador*.
- **Hogar › Bombilla LED**: una bombilla A60 de 9 W con casquillo E27. El submenú permite
  armar toda la bombilla (61 piezas), el casquillo y el cuerpo (9), el controlador (25), la
  placa de LEDs por capas (28) o un LED por dentro, ampliado (15). Al completarla, enciende.
  Ver *Fuentes de la bombilla*.
- **Vehículos › Motocicleta Yamaha Crux 110 (2022)**: un submenú para armar toda la
  moto (228 piezas), el motor (121), el sistema eléctrico (64), la parte frontal (93),
  la parte trasera (58) o el chasis (70). Las piezas y cantidades siguen el catálogo de
  repuestos de la YD110D-4. Lo que armes en el motor se ve en la moto completa.
- **Vehículos › Motocicleta Honda H'ness CB350 (2025)**: el mismo submenú para toda la
  moto (512 piezas), el motor (246), el sistema eléctrico (113), la parte frontal (185),
  la parte trasera (151) o el chasis (166). Sigue el catálogo de repuestos de Honda; ver
  *Fuentes de la H'ness*.
- **Vehículos › Motocicleta TVS Apache RTR 200 4V (carburada)**: el mismo submenú para
  toda la moto (516 piezas), el motor (236), el sistema eléctrico (81), la parte frontal
  (167), la parte trasera (107) o el chasis (241). Sigue el catálogo de repuestos de la
  versión con carburador; ver *Fuentes de la Apache*.
- **Vehículos › Motocicleta Honda Africa Twin Adventure Sports (2025)**: la CRF1100L con caja de doble
  embrague (DCT). El mismo submenú para toda la moto (782 piezas; el motor cuenta como una), el motor
  (461), el sistema eléctrico (180), la parte frontal (260), la parte trasera (247) o el chasis (323).
  Son 1242 piezas distintas. Ver *Fuentes de la Africa Twin*.
- **Vehículos › Hyundai Santa Fe (2006)**: primera generación, V6 de 2.7 litros, automática y
  4x4. Un submenú para armar todo el vehículo (616 piezas; el motor cuenta como una), el motor
  (343), la transmisión 4x4 (102), la suspensión, dirección, frenos y ruedas (230), la carrocería
  (155), el interior (127) o el sistema eléctrico y las luces (101). Son 958 piezas distintas.
  *Abrir puertas* abre las cuatro puertas, el cofre y el portón. Ver *Fuentes del Santa Fe*.
- **Vehículos › Kia Rio Sedán (2017)**: la generación UB renovada, con motor Gamma 1.6 GDI y caja manual
  de 6 velocidades. Un submenú para armar todo el vehículo (627 piezas; el motor cuenta como una), el
  motor (289), la caja manual y el embrague (114), la suspensión, dirección, frenos y ruedas (203), la
  carrocería (154), el interior (134) o el sistema eléctrico y las luces (116). Son 915 piezas distintas.
  *Abrir puertas* abre las cuatro puertas, el cofre y la cajuela. Ver *Fuentes del Kia Rio*.
- **Vehículos › Kia Rio Hatchback 1.4 (2017)**: la generación siguiente (YB), con motor Kappa 1.4 MPI y caja
  manual de 6 velocidades. Un submenú para armar todo el vehículo (634 piezas; el motor cuenta como una), el
  motor (296), la caja manual y el embrague (114), la suspensión, dirección, frenos y ruedas (209), la
  carrocería (155), el interior (133) o el sistema eléctrico y las luces (122). Son 929 piezas distintas.
  *Abrir puertas* abre las cuatro puertas, el cofre y el portón. Ver *Fuentes del Kia Rio Hatchback*.
- **Vehículos › Jeep Wrangler Sahara (2016)**: el JK de dos puertas, con V6 Pentastar de 3.6 litros,
  caja manual de 6 velocidades y 4x4. Un submenú para armar todo el vehículo (702 piezas; el motor
  cuenta como una), el motor (402), la transmisión y los ejes (153), la suspensión, dirección, frenos
  y ruedas (275), la carrocería (190), el interior (117) o el sistema eléctrico y las luces (112).
  Son 1101 piezas distintas. *Abrir puertas* abre las dos puertas, el cofre, el portón y el vidrio
  trasero. Ver *Fuentes del Jeep*.
- **Vehículos › Jeep Wrangler Rubicon de cuatro puertas (JK modificado)**: hecho a partir de fotos, con
  parrilla agresiva, snorkel, estribos con escalones, techo negro y llantas para lodo. Un submenú para
  armar todo el vehículo (780 piezas; el motor cuenta como una), el motor (402), la transmisión y los
  ejes con bloqueo (161), la suspensión, dirección, frenos y ruedas (276), la carrocería (251), el
  interior (130) o el sistema eléctrico y las luces (128). Son 1181 piezas distintas. *Abrir puertas*
  abre las cuatro puertas, el cofre, el portón y el vidrio trasero. Ver *Fuentes de la Rubicon JK*.
- **Vehículos › Jeep Wrangler Rubicon de fábrica (2026)**: el JL de cuatro puertas sin accesorios, con V6
  de 3.6 litros, caja automática de 8 velocidades, ejes Dana 44 con bloqueo y techo negro. Un submenú para
  armar todo el vehículo (757 piezas; el motor cuenta como una), el motor (401), la transmisión y los
  ejes (155), la suspensión, dirección, frenos y ruedas (283), la carrocería (234), el interior (131) o
  el sistema eléctrico y las luces (132). Son 1157 piezas distintas. *Abrir puertas* abre las cuatro
  puertas, el cofre, el portón y el vidrio trasero. Ver *Fuentes del Jeep 2026*.
- **Vehículos › Bus escolar Blue Bird con cofre (Conventional)**: carrocería Blue Bird sobre chasis International
  3800, con motor diésel DT466E de 7.6 litros adelante y caja automática Allison 2000. Un submenú para armar todo
  el bus (930 piezas; el motor cuenta como una), el motor (339), la caja, el cardán y el eje trasero (93), la
  suspensión, dirección, frenos de aire y ruedas (232), la carrocería (347), el interior (224) o el sistema
  eléctrico y las luces (113). Son 1268 piezas distintas. *Abrir puertas* abre el cofre, la puerta de pasajeros y la
  de emergencia. Ver *Fuentes de los buses Blue Bird*.
- **Vehículos › Bus escolar Blue Bird sin cofre (All American, motor trasero)**: frente plano, motor diésel Cummins
  ISL de 8.9 litros atrás y caja automática Allison 3000. El mismo submenú: todo el bus (981 piezas; el motor
  cuenta como una), el motor (442), la caja, el cardán y el eje trasero (87), la suspensión, dirección, frenos y
  ruedas (236), la carrocería (369), el interior (249) o el sistema eléctrico y las luces (122). Son 1422 piezas
  distintas. *Abrir puertas* abre la puerta de pasajeros, la de emergencia lateral, la ventana de emergencia, la tapa
  del motor, la señal de alto y el brazo de cruce.
- **Vehículos › Chevrolet Corvette 1998 (C5)**: cupé de luneta grande y techo desmontable, motor LS1 V8 de 5.7 litros
  y caja manual T56 de seis marchas, montada atrás junto al diferencial. El mismo submenú: todo el auto (584 piezas; el
  motor cuenta como una), el motor (335), el embrague, el tubo de torsión, la caja y el diferencial (111), la suspensión,
  dirección, frenos y ruedas (222), la carrocería (136), el interior (110) o el sistema eléctrico y las luces (169). Son
  918 piezas distintas. *Abrir puertas* abre las dos puertas, el cofre y la luneta, y levanta los faros escondidos. Ver
  *Fuentes del Corvette*.

- **Cuerpo humano › Hombre** y **Mujer**: el cuerpo completo (1112 y 1120 piezas) y un submenú para verlo por partes:
  esqueleto (265), huesos con ligamentos y discos (466), músculos (384), corazón (50), cerebro (242), médula espinal (38),
  ojo (50), oído (17), pulmones (49), aparato digestivo (41), hígado por segmentos (11), riñones y vías urinarias (34),
  sistema reproductor (22 y 23), glándulas (22), arterias y venas (217), nervios (122), sistema linfático (78) y piel, uñas
  y pelo (43). La mujer tiene además la glándula mamaria (19). Son 1923 piezas distintas entre los dos, cada una con su
  medida. En el cuerpo completo un órgano cuenta como una pieza: al seleccionarlo, un botón lo abre por partes.
- **Cuerpo humano › Lo que no se ve a simple vista**: nueve modelos ampliados, con 129 piezas: la piel por capas, un
  diente, un hueso largo, una nefrona, los alvéolos, una vellosidad del intestino, una neurona, el ovario y el testículo.
  Ver *Fuentes del cuerpo humano*.

Cada motocicleta se puede armar en sus colores reales: 3 la Crux, 10 la H'ness, 9 la Apache
y 4 la Africa Twin.
Se eligen con los círculos de *Elige el color*, en el submenú de la moto, antes de armar o en
cualquier momento, sin perder lo armado.

El refrigerador también tiene sus acabados reales: acero inoxidable, blanco, negro y acero negro.
El Santa Fe tiene sus ocho colores de fábrica de 2006, con interior gris o beige.
El Kia Rio Sedán y el Hatchback tienen ocho colores de fábrica de 2017 cada uno, con interior negro.
El Jeep Sahara tiene diez colores de fábrica de 2016. La Rubicon JK tiene esos diez y el gris de las fotos.
La Rubicon 2026 tiene los diez de su guía de pedidos, siempre con techo y aletas negros.
Los dos buses Blue Bird tienen cuatro combinaciones: amarillo escolar, con techo blanco, con rieles amarillos y blanco.
El Corvette tiene los once colores que llevó el cupé en 1998, con interior negro, gris, roble claro o rojo.

El cuerpo humano tiene seis tonos: cinco de piel y uno gris, de maniquí.

En todos los modelos, menos la casa, al seleccionar una pieza un cuadro explica qué es, para qué se
utiliza y dónde va. Cada pieza queda fija mientras siga puesto lo que la sostiene.

El botón **Adherencia** decide qué pasa con las piezas sin apoyo. Activa: cada pieza se
queda donde la dejas y nada se cae al quitar o arrastrar otra. Apagada: la física hace
caer lo que se queda sin apoyo. La casa empieza apagada y los demás modelos, activa.

El panel **Armar por pasos** funciona en todos los modelos. *Desde cero* desarma todo,
*Automático* coloca las piezas una por una en orden de armado (y se puede pausar), y
*Paso anterior* y *Siguiente paso* avanzan de una en una. Se puede elegir la velocidad y
si la vista se acerca a cada pieza (en *Rápida* queda fija).

El panel **Capas y corte** aparece en el cuerpo humano. Cada capa (piel, músculos, nervios, venas, arterias, órganos y
huesos) se puede ver, dejar transparente u ocultar, y *Cortar el modelo* lo parte por donde quieras para ver el interior.

El botón *Ver de cerca* de las motocicletas, el Santa Fe, el Kia Rio, el Jeep, los buses, el refrigerador y la bombilla acerca la vista a la pieza seleccionada.

## Galería

### Casa y computadora

| Casa | Computadora | Case por piezas |
| --- | --- | --- |
| ![Casa](docs/imagenes/casa.jpg) | ![Computadora](docs/imagenes/computadora.jpg) | ![Case por piezas](docs/imagenes/case.jpg) |

### Refrigerador con dispensador de hielo

| Puertas abiertas | Fábrica de hielo y triturador | Compresor y condensador |
| --- | --- | --- |
| ![Puertas abiertas](docs/imagenes/refri.jpg) | ![Fábrica de hielo](docs/imagenes/refri-hielo.jpg) | ![Compresor](docs/imagenes/refri-atras.jpg) |

![Acabados del refrigerador](docs/imagenes/colores-refri.jpg)

### Yamaha Crux 110

| Moto completa | Motor | Sistema eléctrico |
| --- | --- | --- |
| ![Moto completa](docs/imagenes/crux.jpg) | ![Motor](docs/imagenes/crux-motor.jpg) | ![Sistema eléctrico](docs/imagenes/crux-electrico.jpg) |

![Colores de la Crux](docs/imagenes/colores-crux.jpg)

### Honda H'ness CB350

| Detalle del lado derecho | Lado izquierdo | Motor abierto |
| --- | --- | --- |
| ![Detalle del lado derecho](docs/imagenes/hness-lateral.jpg) | ![Lado izquierdo](docs/imagenes/hness-izquierda.jpg) | ![Motor abierto](docs/imagenes/hness-motor.jpg) |

![Tablero visto desde el asiento](docs/imagenes/hness-tablero.jpg)

![Colores de la H'ness](docs/imagenes/colores-hness.jpg)

### TVS Apache RTR 200 4V

| Lado derecho | Lado izquierdo | Motor abierto |
| --- | --- | --- |
| ![Lado derecho](docs/imagenes/apache.jpg) | ![Lado izquierdo](docs/imagenes/apache-izquierda.jpg) | ![Motor abierto](docs/imagenes/apache-motor.jpg) |

![Colores de la Apache](docs/imagenes/colores-apache.jpg)

### Honda Africa Twin Adventure Sports 2025

![Honda Africa Twin](docs/imagenes/africa.jpg)

| Lado izquierdo | Por atrás |
| --- | --- |
| ![Lado izquierdo](docs/imagenes/africa-izquierda.jpg) | ![Por atrás](docs/imagenes/africa-atras.jpg) |

| Motor | Motor abierto |
| --- | --- |
| ![Motor](docs/imagenes/africa-motor.jpg) | ![Motor abierto](docs/imagenes/africa-motor-abierto.jpg) |

| Sistema eléctrico | Chasis y carrocería |
| --- | --- |
| ![Sistema eléctrico](docs/imagenes/africa-electrico.jpg) | ![Chasis](docs/imagenes/africa-chasis.jpg) |

![Colores de la Africa Twin](docs/imagenes/colores-africa.jpg)

### Hyundai Santa Fe 2006

| Vehículo completo | Puertas abiertas | Por debajo |
| --- | --- | --- |
| ![Vehículo completo](docs/imagenes/santafe.jpg) | ![Puertas abiertas](docs/imagenes/santafe-abierto.jpg) | ![Por debajo](docs/imagenes/santafe-debajo.jpg) |

| Motor V6 | Suspensión, frenos y ruedas | Tablero, sin respaldos | Sistema eléctrico |
| --- | --- | --- | --- |
| ![Motor V6](docs/imagenes/santafe-motor.jpg) | ![Chasis](docs/imagenes/santafe-chasis.jpg) | ![Tablero](docs/imagenes/santafe-interior.jpg) | ![Sistema eléctrico](docs/imagenes/santafe-electrico.jpg) |

![Colores del Santa Fe](docs/imagenes/colores-santafe.jpg)

### Kia Rio Sedán 2017

![Kia Rio](docs/imagenes/rio.jpg)

| Por atrás | Lado derecho | Puertas abiertas |
| --- | --- | --- |
| ![Por atrás](docs/imagenes/rio-atras.jpg) | ![Lado derecho](docs/imagenes/rio-derecha.jpg) | ![Puertas abiertas](docs/imagenes/rio-abierto.jpg) |

| Tablero | Bajo el cofre | Por debajo |
| --- | --- | --- |
| ![Tablero](docs/imagenes/rio-interior.jpg) | ![Bajo el cofre](docs/imagenes/rio-cofre.jpg) | ![Por debajo](docs/imagenes/rio-debajo.jpg) |

| Motor 1.6 GDI | Caja manual | Engranes de la caja |
| --- | --- | --- |
| ![Motor](docs/imagenes/rio-motor.jpg) | ![Caja manual](docs/imagenes/rio-transmision.jpg) | ![Engranes](docs/imagenes/rio-engranes.jpg) |

| Suspensión, frenos y ruedas | Sistema eléctrico |
| --- | --- |
| ![Chasis](docs/imagenes/rio-chasis.jpg) | ![Sistema eléctrico](docs/imagenes/rio-electrico.jpg) |

![Colores del Kia Rio](docs/imagenes/colores-rio.jpg)

### Kia Rio Hatchback 1.4 2017

![Kia Rio Hatchback](docs/imagenes/rio-yb.jpg)

| Por delante | Lado derecho | Puertas abiertas |
| --- | --- | --- |
| ![Por delante](docs/imagenes/rio-yb-frente.jpg) | ![Lado derecho](docs/imagenes/rio-yb-derecha.jpg) | ![Puertas abiertas](docs/imagenes/rio-yb-abierto.jpg) |

| Portón abierto | Bajo el cofre | Tablero |
| --- | --- | --- |
| ![Portón abierto](docs/imagenes/rio-yb-porton.jpg) | ![Bajo el cofre](docs/imagenes/rio-yb-cofre.jpg) | ![Tablero](docs/imagenes/rio-yb-interior.jpg) |

| Motor 1.4 | Motor por dentro | Freno de tambor |
| --- | --- | --- |
| ![Motor 1.4](docs/imagenes/rio-yb-motor.jpg) | ![Motor por dentro](docs/imagenes/rio-yb-motor-interior.jpg) | ![Freno de tambor](docs/imagenes/rio-yb-tambor.jpg) |

| Suspensión, frenos y ruedas | Sistema eléctrico |
| --- | --- |
| ![Suspensión, frenos y ruedas](docs/imagenes/rio-yb-chasis.jpg) | ![Sistema eléctrico](docs/imagenes/rio-yb-electrico.jpg) |

![Colores del Kia Rio Hatchback](docs/imagenes/colores-rio-yb.jpg)

### Jeep Wrangler Sahara 2016

| Vehículo completo | Por atrás | Puertas abiertas |
| --- | --- | --- |
| ![Vehículo completo](docs/imagenes/jeep.jpg) | ![Por atrás](docs/imagenes/jeep-atras.jpg) | ![Puertas abiertas](docs/imagenes/jeep-abierto.jpg) |

| Motor V6 | Transmisión y ejes | Suspensión, frenos y ruedas |
| --- | --- | --- |
| ![Motor V6](docs/imagenes/jeep-motor.jpg) | ![Transmisión y ejes](docs/imagenes/jeep-transmision.jpg) | ![Chasis](docs/imagenes/jeep-chasis.jpg) |

| Tablero | Sistema eléctrico | Por debajo |
| --- | --- | --- |
| ![Tablero](docs/imagenes/jeep-interior.jpg) | ![Sistema eléctrico](docs/imagenes/jeep-electrico.jpg) | ![Por debajo](docs/imagenes/jeep-debajo.jpg) |

![Colores del Jeep](docs/imagenes/colores-jeep.jpg)

### Jeep Wrangler Rubicon JK de cuatro puertas

| Vehículo completo | Con el snorkel a la vista | Por atrás |
| --- | --- | --- |
| ![Vehículo completo](docs/imagenes/rubicon-jk.jpg) | ![Lado derecho](docs/imagenes/rubicon-jk-derecha.jpg) | ![Por atrás](docs/imagenes/rubicon-jk-atras.jpg) |

| Puertas abiertas | Interior | Sistema eléctrico |
| --- | --- | --- |
| ![Puertas abiertas](docs/imagenes/rubicon-jk-abierto.jpg) | ![Interior](docs/imagenes/rubicon-jk-interior.jpg) | ![Sistema eléctrico](docs/imagenes/rubicon-jk-electrico.jpg) |

| Transmisión y ejes | Suspensión, frenos y ruedas | Por debajo |
| --- | --- | --- |
| ![Transmisión y ejes](docs/imagenes/rubicon-jk-transmision.jpg) | ![Chasis](docs/imagenes/rubicon-jk-chasis.jpg) | ![Por debajo](docs/imagenes/rubicon-jk-debajo.jpg) |

![Colores de la Rubicon JK](docs/imagenes/colores-rubicon-jk.jpg)

### Jeep Wrangler Rubicon 2026 de fábrica

| Vehículo completo | Por atrás | Puertas abiertas |
| --- | --- | --- |
| ![Vehículo completo](docs/imagenes/rubicon-2026.jpg) | ![Por atrás](docs/imagenes/rubicon-2026-atras.jpg) | ![Puertas abiertas](docs/imagenes/rubicon-2026-abierto.jpg) |

| Motor V6 | Transmisión y ejes | Suspensión, frenos y ruedas |
| --- | --- | --- |
| ![Motor V6](docs/imagenes/rubicon-2026-motor.jpg) | ![Transmisión y ejes](docs/imagenes/rubicon-2026-transmision.jpg) | ![Suspensión, frenos y ruedas](docs/imagenes/rubicon-2026-chasis.jpg) |

| Tablero | Sistema eléctrico | Por debajo |
| --- | --- | --- |
| ![Tablero](docs/imagenes/rubicon-2026-interior.jpg) | ![Sistema eléctrico](docs/imagenes/rubicon-2026-electrico.jpg) | ![Por debajo](docs/imagenes/rubicon-2026-debajo.jpg) |

![Colores de la Rubicon 2026](docs/imagenes/colores-rubicon-2026.jpg)

### Bus escolar Blue Bird con cofre

![Bus Blue Bird con cofre](docs/imagenes/bus-cofre.jpg)

| Por atrás | Lado derecho | Cofre abierto |
| --- | --- | --- |
| ![Por atrás](docs/imagenes/bus-cofre-atras.jpg) | ![Lado derecho](docs/imagenes/bus-cofre-derecha.jpg) | ![Cofre abierto](docs/imagenes/bus-cofre-abierto.jpg) |

| Tablero | Sin techo | Sistema eléctrico |
| --- | --- | --- |
| ![Tablero](docs/imagenes/bus-cofre-tablero.jpg) | ![Sin techo](docs/imagenes/bus-cofre-sin-techo.jpg) | ![Sistema eléctrico](docs/imagenes/bus-cofre-electrico.jpg) |

| Motor DT466E | Motor por dentro |
| --- | --- |
| ![Motor DT466E](docs/imagenes/bus-cofre-motor.jpg) | ![Motor por dentro](docs/imagenes/bus-cofre-motor-dentro.jpg) |

| Caja automática | Suspensión, frenos y ruedas |
| --- | --- |
| ![Caja automática](docs/imagenes/bus-cofre-transmision.jpg) | ![Suspensión, frenos y ruedas](docs/imagenes/bus-cofre-chasis.jpg) |

![Colores de los buses](docs/imagenes/colores-bus.jpg)

### Bus escolar Blue Bird sin cofre

![Bus Blue Bird sin cofre](docs/imagenes/bus-frontal.jpg)

| Por atrás | Lado derecho | Puertas abiertas |
| --- | --- | --- |
| ![Por atrás](docs/imagenes/bus-frontal-atras.jpg) | ![Lado derecho](docs/imagenes/bus-frontal-derecha.jpg) | ![Puertas abiertas](docs/imagenes/bus-frontal-abierto.jpg) |

| Tablero | Sin techo | Sistema eléctrico |
| --- | --- | --- |
| ![Tablero](docs/imagenes/bus-frontal-tablero.jpg) | ![Sin techo](docs/imagenes/bus-frontal-sin-techo.jpg) | ![Sistema eléctrico](docs/imagenes/bus-frontal-electrico.jpg) |

| Motor Cummins ISL | Motor por dentro |
| --- | --- |
| ![Motor Cummins ISL](docs/imagenes/bus-frontal-motor.jpg) | ![Motor por dentro](docs/imagenes/bus-frontal-motor-dentro.jpg) |

| Caja automática | Suspensión, frenos y ruedas |
| --- | --- |
| ![Caja automática](docs/imagenes/bus-frontal-transmision.jpg) | ![Suspensión, frenos y ruedas](docs/imagenes/bus-frontal-chasis.jpg) |

### Chevrolet Corvette 1998

![Chevrolet Corvette 1998](docs/imagenes/corvette.jpg)

| Por atrás | Abierto, con los faros arriba | Luneta abierta |
| --- | --- | --- |
| ![Por atrás](docs/imagenes/corvette-atras.jpg) | ![Abierto, con los faros arriba](docs/imagenes/corvette-abierto.jpg) | ![Luneta abierta](docs/imagenes/corvette-abierto-atras.jpg) |

| Interior | Suspensión, frenos y ruedas | Sistema eléctrico |
| --- | --- | --- |
| ![Interior](docs/imagenes/corvette-interior.jpg) | ![Suspensión, frenos y ruedas](docs/imagenes/corvette-chasis.jpg) | ![Sistema eléctrico](docs/imagenes/corvette-electrico.jpg) |

| Motor LS1 | Embrague, caja y diferencial |
| --- | --- |
| ![Motor LS1](docs/imagenes/corvette-motor.jpg) | ![Embrague, caja y diferencial](docs/imagenes/corvette-transmision.jpg) |

![Colores del Corvette](docs/imagenes/colores-corvette.jpg)

### Cuerpo humano

| Hombre | Mujer | Con piel y músculos transparentes |
| --- | --- | --- |
| ![Hombre](docs/imagenes/cuerpo-hombre.jpg) | ![Mujer](docs/imagenes/cuerpo-mujer.jpg) | ![Capas transparentes](docs/imagenes/cuerpo-capas.jpg) |

| Esqueleto | Músculos | Arterias y venas |
| --- | --- | --- |
| ![Esqueleto](docs/imagenes/cuerpo-esqueleto.jpg) | ![Músculos](docs/imagenes/cuerpo-musculos.jpg) | ![Arterias y venas](docs/imagenes/cuerpo-vasos.jpg) |

| Corazón cortado | Cerebro cortado | Ojo cortado |
| --- | --- | --- |
| ![Corazón](docs/imagenes/cuerpo-corazon.jpg) | ![Cerebro](docs/imagenes/cuerpo-cerebro.jpg) | ![Ojo](docs/imagenes/cuerpo-ojo.jpg) |

| Oído | Aparato digestivo | Útero, ovarios y vejiga |
| --- | --- | --- |
| ![Oído](docs/imagenes/cuerpo-oido.jpg) | ![Aparato digestivo](docs/imagenes/cuerpo-digestivo.jpg) | ![Sistema reproductor](docs/imagenes/cuerpo-reproductor.jpg) |

| Piel por capas | Diente por dentro | Nefrona |
| --- | --- | --- |
| ![Piel por capas](docs/imagenes/cuerpo-micro-piel.jpg) | ![Diente](docs/imagenes/cuerpo-micro-diente.jpg) | ![Nefrona](docs/imagenes/cuerpo-micro-nefrona.jpg) |

![Tonos de piel](docs/imagenes/colores-cuerpo.jpg)

### Bombilla LED

| Encendida | Controlador | Placa de LEDs | Un LED por dentro |
| --- | --- | --- | --- |
| ![Bombilla encendida](docs/imagenes/bombilla.jpg) | ![Controlador](docs/imagenes/bombilla-controlador.jpg) | ![Placa de LEDs](docs/imagenes/bombilla-placa.jpg) | ![Un LED por dentro](docs/imagenes/bombilla-led.jpg) |

### Armar por pasos

![Apache a medio armar con el panel Armar por pasos](docs/imagenes/armar-por-pasos.jpg)

## Instalar y ejecutar (Windows)

Necesitas [Python](https://www.python.org/downloads/) 3.9 o superior.

1. Abre `instalar.bat` una sola vez (necesita internet).
2. Abre `ejecutar.bat`. El programa se abre en el navegador.
3. El menú empieza con las categorías cerradas: abre una y elige un modelo, por ejemplo
   **Edificios › Casa**.

En Linux o macOS: `pip install -r requirements.txt` y luego `python app.py`.

## Controles

| Acción | Resultado |
| --- | --- |
| Clic en una pieza | Seleccionarla y ver su explicación |
| Arrastrar una pieza | Moverla; los huecos donde encaja se marcan en azul |
| Rueda al arrastrar | Alejar o acercar la pieza |
| Q / E al arrastrar | Girar la pieza |
| Doble clic o Supr | Quitar la pieza |
| Ctrl+Z | Deshacer |
| Arrastrar el fondo, rueda, clic derecho | Girar, acercar y desplazar la vista |

## Agregar un modelo

1. Crea `modelos/mi_modelo.py` con una función `generar()` que devuelva la misma
   estructura que `modelos/casa.py` (bloques que se apilan) o `modelos/case.py`
   (piezas detalladas que se fijan unas a otras).
2. Anótalo en su categoría dentro de `CATEGORIAS`, en `modelos/__init__.py`.

Un modelo con `partes` muestra un submenú; mira `modelos/crux/`, `modelos/hness/`, `modelos/apache/`, `modelos/africa/`,
`modelos/refri/`, `modelos/santafe/`, `modelos/rio/`, `modelos/jeep/`, `modelos/rubicon_jk/` y
`modelos/jl/` (los dos últimos parten de las piezas del primer Jeep y cambian las que son distintas; `modelos/rio_yb/` hace lo mismo con las del Rio Sedán). `modelos/bluebird/` arma los dos buses con los mismos módulos. `modelos/corvette/` es el Corvette. Los carros comparten `modelos/_vehiculo.py`. Un modelo con `puertas` muestra el botón para abrirlas y
cerrarlas: giran sobre un eje vertical o, con `"eje": "z"`, sobre uno horizontal, como un cofre. Con
`puertasCerradas` empiezan cerradas.

Las piezas detalladas se dibujan con una función en `web/js/piezas/`; el campo
`dibujo` de cada pieza dice cuál.

El menú se actualiza solo al reiniciar el programa.

## Estructura

- `app.py`: servidor web (Flask y Waitress).
- `modelos/`: definición de los modelos y sus categorías.
- `herramientas/cuerpo/`: con qué se hicieron las mallas del cuerpo humano; no hace falta para usar el programa.
- `web/`: interfaz; el dibujo usa Three.js y la física Rapier, ambos incluidos en `web/lib/`.

Para darle colores a una moto, agrega un `colores.py` como el de `modelos/crux/` y pasa su lista
en `colores`, dentro de `CATEGORIAS`. Los materiales que cambian se registran con `pintable()` y
los colores de las calcomanías se piden con `tinta()`, ambos en `web/js/piezas/pintura.js`.

## Fuentes del refrigerador

- Piezas y nombres: lista de repuestos W11737096 (Rev. A, mayo de 2024) del Whirlpool WRS325SDH.
  La ficha de cada pieza indica su lámina y su número. Las piezas sin número salen del manual de
  servicio W11296289 (compuerta, válvula de agua, conducto de hielo) o de los despieces de la
  fábrica de hielo modular de Whirlpool.
- Medidas generales, repisas, cajones y anaqueles: fichas del fabricante.
- Esa lista no trae cantidades: las de tornillos, soportes, grapas y piezas pequeñas son una
  estimación. La forma y el lugar exactos de cada pieza son aproximados.
- El compresor se vende sellado y sin despiece: su interior es el de un compresor recíproco común.

## Fuentes de los colores

- Crux: azul, rojo y negro, según los distribuidores de Yamaha en Honduras y República
  Dominicana. El azul y el negro siguen fotos. Del rojo solo se confirmó el nombre de fábrica
  (Deep Red Metallic K); sus calcomanías son las del azul.
- H'ness: las ocho combinaciones de 2025, según BikeDekho, Rushlane y 91Wheels, más el
  rojo y el verde mate con guardabarros gris de las fotos de referencia, anteriores a esa
  lista. Las franjas de la DLX Pro Chrome siguen las fotos de Rushlane.
- Apache: los cinco esquemas de 2018 y cuatro colores mate de 2016, según BikeDekho, BikeWale y
  Motoroids. Solo la negra mate sigue una foto; en las demás, el reparto de los colores entre
  los paneles es aproximado.
- Africa Twin: los dos colores de 2025 y los dos de 2024 de la Adventure Sports, según Honda,
  Visordown, Young Machine y Rushlane. La tricolor de 2025 sigue una foto; en las demás, el
  reparto de los colores entre los paneles es aproximado.
- Los tonos exactos son aproximados: los fabricantes no publican sus códigos de pintura.

## Fuentes de la H'ness

- Motor, frente, ruedas, tanque y escape: catálogo de repuestos Honda CB350 13K0ZT01
  (septiembre de 2025), con nombres y cantidades.
- Reposapiés, caballetes, basculante, guardabarros trasero, luces traseras, batería, arnés
  y cuadro: láminas F-29 a F-39 del catálogo de la GB350. Esas láminas no dan
  cantidades, así que las cantidades de esas piezas son una estimación.
- Medidas generales: ficha técnica y folleto de Honda. La forma de cada pieza y su lugar
  exacto son aproximados, porque los catálogos no traen planos.
- Costados: el lado derecho (motor, tapas, tanque, soporte del reposapiés) sigue una foto de la
  moto real. El izquierdo repite ese estilo, sin foto de referencia.
- Tablero, puente superior, sujetador y manubrio: siguen otra foto de una moto real. El cromo y
  el aluminio de esa foto se aplican a los diez colores. La toma USB se colocó donde la foto
  muestra una pieza negra, junto al tablero, sin confirmar que sea esa.

## Fuentes de la Apache

- Piezas, nombres y cantidades: catálogo de partes de Auteco para la Apache RTR 200 4V
  (43 figuras), con la lámina del carburador (12A).
- Medidas generales: ficha técnica y manuales de TVS (197.75 cc, 66 × 57.8 mm, discos de
  270 y 240 mm, llantas 90/90-17 y 130/70-17, distancia entre ejes de 1353 mm).
- Exterior: foto de la versión negra mate con franjas rojas.
- Aproximado: la forma y el lugar exactos de cada pieza, los dientes de los engranajes de
  la caja que no están publicados y los espejos, que no salen en la foto. Se omitieron los
  "piñones de arranque" de la figura 10, porque el catálogo no aclara cuáles son.

## Fuentes de la Africa Twin

- Medidas y datos: comunicado de prensa de Honda Europa del modelo 2024 y ficha de Honda Powersports de
  la Adventure Sports ES DCT 2025 (1084 cc, 92.0 × 81.5 mm, 10.5:1, caja DCT de 6 velocidades, distancia
  entre ejes de 1570 mm, tanque de 24.8 litros, llantas 110/80R19 y 150/70R18).
- Piezas, nombres y cantidades del embrague doble, la caja, el tambor de cambios, los solenoides, la tapa
  derecha, el cárter de aceite y el freno de estacionamiento: lista de repuestos de la Africa Twin DCT 2024
  en revzilla.com. El resto: lista de la CRF1100L Adventure Sports 2021 en fortnine.ca, de la misma
  generación; puede haber diferencias menores con la de 2025.
- Exterior: foto de la Adventure Sports 2025 blanca tricolor.
- Aproximado: la forma y el lugar exactos de cada pieza, los dientes de los engranajes primarios (deducidos
  de las relaciones publicadas), el interior de la mordaza del freno de estacionamiento y las direccionales
  delanteras, que se dibujaron dentro de los faros como parecen verse en la foto.
- La mordaza trasera se dibujó con un pistón, como en la lista de repuestos; el comunicado de prensa dice dos.

## Fuentes del Santa Fe

- Piezas y nombres: catálogo de repuestos de Hyundai para el Santa Fe 2006 de carrocería anterior,
  en hyundaipartsdeal.com. Se consultaron bloque, árboles de levas, tapa delantera, admisión,
  suspensión, freno delantero, parrilla, defensas, luces, molduras, diferencial trasero, tablero y portón. Muchas de
  esas láminas no traen cantidades: las que faltan son una estimación.
- Cigüeñal, culata, frenos traseros, escape, soportes, asientos y transferencia: no se pudieron
  consultar sus láminas. Siguen la construcción habitual de este tipo de vehículo.
- La caja automática y la transferencia por dentro son una versión simplificada.
- Medidas: 4.50 × 1.82 × 1.675 m, 2.62 m entre ejes, trochas de 1.54 m, motor de 86.7 × 75 mm
  (auto-data.net); frenos, llantas 225/70 R16 y colores (Cars.com).
- Colores: los ocho nombres de 2006 de Cars.com, con códigos de AutomotiveTouchup y PaintScratch.
  Los tonos y qué moldura e interior acompañan a cada color son aproximados.
- Exterior: foto de una unidad plateada con defensas y parte baja gris oscuro, y fotos de repuestos
  originales (faro, farol trasero, parrilla y defensa delantera) del mismo catálogo.
- Aproximado: las medidas de cada panel, la forma del interior y el lugar exacto de cada pieza. No
  se trabajó sobre planos.

## Fuentes del Kia Rio

- Exterior e interior: fotos de un sedán plateado con caja manual. Es la carrocería anterior (UB) con el
  frente renovado; la siguiente llegó a México como modelo 2018 (motor.es, Motorpasión México).
- Equipo de la versión EX mexicana: Motorpasión México y Autocosmos. Seis bolsas de aire, pantalla de
  7 pulgadas, botón de encendido, sensores y cámara de reversa.
- Medidas y mecánica: Kia Media, Rio 2017. 4.369 × 1.72 × 1.455 m, 2.57 m entre ejes, motor de
  77 × 85.44 mm, relaciones de la caja (3.615 a 0.703, reversa 3.700, final 4.059), discos de 256 y
  262 mm, llantas 185/65 R15, repuesto T125/80 D15 y tanque de 43 litros. Son datos de la versión de EE. UU.
- Piezas y nombres del motor, la caja manual, los semiejes, el amortiguador delantero y el escape: catálogo
  de repuestos de kiapartsnow.com para el Rio 2017. Las demás cantidades son una estimación.
- Colores: nombres y códigos de PaintScratch; interior de Cars.com. Los tonos son aproximados y no se
  comprobó cuáles se vendieron en cada país. Solo el plateado sigue las fotos.
- Aproximado: la forma de cada panel, las piezas internas que no se ven en las fotos, los dientes de cada
  engrane y el lugar exacto de cada pieza. No se trabajó sobre planos. La placa dice THINGS3D.

## Fuentes del Kia Rio Hatchback

- Exterior: foto de una unidad blanca vista por atrás y, para el frente, una foto libre de un Rio YB en
  Wikimedia Commons, solo como referencia. Diseño (parrilla, luces, pilar, tablero): comunicado de Kia Europa.
- Medidas y mecánica: ficha técnica de Kia Europa de febrero de 2017 y auto-data.net. 4.065 × 1.725 × 1.45 m,
  2.58 m entre ejes, vías de 1.518 y 1.524 m, 1368 cm³, 72 × 84 mm, 10.5:1, 100 PS y 133 Nm, relaciones de la
  caja (3.769 a 0.703, reversa 3.700, final 4.267), disco delantero de 256 mm, tambor trasero, llantas
  185/65 R15 y tanque de 45 litros. Son datos de la versión europea.
- Motor Kappa (G4LC): bloque de aluminio con bastidor inferior, cadena de distribución, doble variador de
  levas, balancines de rodillo con ajustador hidráulico e inyección en el múltiple (mymotorlist.com).
- Colores: nombres y códigos de PaintColourChart y Vernici Spray. Los tonos son aproximados y no se comprobó
  cuáles se vendieron en cada país. Solo el blanco sigue la foto.
- Aproximado: no se usaron fotos del interior ni del compartimiento del motor, así que esas formas, los
  dientes de cada engrane, parte de las cantidades y el lugar exacto de cada pieza son una estimación. La
  versión puede traer frenos de disco atrás o rines más grandes. La placa dice THINGS3D.

## Fuentes del Jeep

- Medidas y mecánica: fichas del Wrangler 2016 y 2017 de Quadratec y de Stellantis. 4.16 × 1.87 × 1.84 m,
  2.42 m entre ejes, 285 hp, 96 × 83 mm, caja NSG370, transferencia NV241 (2.72:1), ejes Dana 30 y
  Dana 44, discos de 302 y 316 mm, llantas 255/70 R18.
- Piezas y nombres: catálogos de repuestos de Mopar (moparpartsgiant.com y jeeppartsdeal.com).
  Muchas cantidades no están publicadas; las que faltan son una estimación.
- Colores: lista de 2016 de Quadratec, contrastada con PaintScratch. Los tonos son aproximados y no se
  confirmó que todos se ofrecieran en la versión Sahara.
- Aproximado: la forma y el lugar exactos de cada pieza. No se trabajó sobre planos ni se pudo comparar
  con fotos reales. Se eligieron la versión de dos puertas, la caja manual y el techo rígido del color
  de la carrocería.

## Fuentes de la Rubicon JK

- Forma, accesorios y color: tres fotos de una unidad modificada. La placa es inventada y no se
  reprodujo el golpe de la defensa.
- Medidas y mecánica: fichas de la Unlimited Rubicon 2016 de
  [Quadratec](https://www.quadratec.com/c/reference/2016-jeep-wrangler-jk-specs) y
  [Edmunds](https://www.edmunds.com/jeep/wrangler/2016/suv/st-200747775/features-specs): 2.95 m entre
  ejes, ejes Dana 44 con bloqueo eléctrico y barra estabilizadora delantera que se desconecta.
- Supuesto, porque no se ve en las fotos: motor V6 de 3.6 litros, caja manual y relación 4.10.
- Aproximado: medida de las llantas y los rines (33x12.50 R20), y la forma y el lugar exactos de cada
  pieza. No se trabajó sobre planos.

## Fuentes del Jeep 2026

- Medidas y mecánica: [ficha técnica de Stellantis](https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/2026_JP_Wrangler_SPl4u58u77eeicb0t51n2lc8s5fg.pdf)
  del Wrangler 2026. 4.785 × 1.877 × 1.868 m, 3.008 m entre ejes, 285 hp, caja 850RE, transferencia
  NV241OR (4.0:1), ejes Dana 44 con relación 4.10, discos de 330 y 342 mm, llantas LT285/70 R17.
- Equipo y colores: folleto de la Rubicon y guía de pedidos de 2026. Los tonos son aproximados.
- Piezas: las que no cambiaron vienen del modelo de 2016. Muchas cantidades no están publicadas; las que
  faltan son una estimación.
- Se eligieron las cuatro puertas, el motor V6 con caja automática y el techo rígido negro.
- Aproximado: la forma y el lugar exactos de cada pieza. No se trabajó sobre planos ni se pudo comparar
  con fotos reales.

## Fuentes de los buses Blue Bird

- Exterior: dos láminas de referencia con las vistas de cada bus. La placa dice THINGS3D.
- Con cofre: se tomó como un Blue Bird Conventional sobre [International 3800](https://en.wikipedia.org/wiki/International_3800)
  (de 1989 a 2004), por la forma del cofre y la parrilla. Las láminas no dicen el modelo ni el año. Distancia entre ejes
  de 7.01 m y ancho de 2.44 m. [Blue Bird Conventional](https://en.wikipedia.org/wiki/Blue_Bird_Conventional).
- Motor [DT466E](https://en.wikipedia.org/wiki/Navistar_DT_engine): seis cilindros en línea, 7.6 litros, 117 × 119 mm,
  inyección hidráulica controlada por computadora (HEUI). Caja [Allison 2000](https://en.wikipedia.org/wiki/Allison_1000_transmission)
  de cinco marchas.
- Sin cofre: se tomó como un [All American de motor trasero](https://en.wikipedia.org/wiki/Blue_Bird_All_American) T3RE
  (de 2014 en adelante), por el parabrisas, la toma de aire con ranuras y los faros redondos. Medidas de la
  [ficha de Blue Bird](https://d20zhcxsm1cs5t.cloudfront.net/uploads/documents/type-d-blue-bird-aare/Blue-Bird-T3RE-Diesel-Spec-Sheet.pdf):
  6.93 m entre ejes, 2.44 m de ancho, llantas 11R22.5, ballestas adelante y frenos de tambor con aire.
- Motor [Cummins ISL](https://en.wikipedia.org/wiki/Cummins_L9): seis cilindros en línea, 8.9 litros, 114 × 144.5 mm y 24
  válvulas. Caja Allison 3000 de seis marchas ([medidas](https://www.rvtechlibrary.com/transmissions/specs.pdf)).
- Equipo escolar y techo blanco: [especificación de Florida](https://www.fldoe.org/file/7585/2026FLSchoolBusSpec.pdf). La señal
  de alto y el brazo de cruce solo están en el bus sin cofre; la lámina del bus con cofre no los trae.
- Aproximado: las láminas solo muestran el exterior. El interior, la estructura, el despiece de los motores y de las cajas,
  los dientes de los engranes, parte de las cantidades y el lugar exacto de cada pieza son una estimación. Los tonos son
  aproximados, y los rieles amarillos y el blanco no se comprobaron contra un catálogo de Blue Bird.

## Fuentes del Corvette

- Exterior: dos fotos de referencia de un Corvette C5 azul. Se hizo el cupé de fábrica de 1998. La placa dice THINGS3D.
- Medidas y llantas: [ficha de 1998](https://www.corvetteactioncenter.com/specs/c5/1998/98specs.html) y
  [CorvSport](https://www.corvsport.com/1998-c5-corvette/): 265.4 cm entre ejes, 456.4 de largo, 186.9 de ancho y 121.2
  de alto. Llantas P245/45ZR17 adelante y P275/40ZR18 atrás, que ruedan sin aire; por eso no lleva repuesto.
- Motor [LS1](https://www.corvetteactioncenter.com/tech/knowledgebase/pdf-386.html): 5,665 cc, 99 × 92 mm, compresión
  10.1:1, 16 válvulas con varillas de empuje, 345 hp a 5,600 rpm y orden de encendido 1-8-7-2-6-5-4-3.
- Caja [T56](https://en.wikipedia.org/wiki/T-56): 2.66, 1.78, 1.30, 1.00, 0.74 y 0.50, con diferencial 3.42.
  La automática fue la más vendida ese año; se eligió la manual.
- Chasis: [Driving Line](https://www.drivingline.com/) y [Corvette Story](https://www.corvettestory.com/). Módulos
  eléctricos: [Corvette Forum](https://www.corvetteforum.com/forums/c5-tech/2086558-modules-and-locations.html) y el
  [manual del dueño](https://www.corvetteactioncenter.com/tech/c5/1998/1998corvette.pdf).
- Colores y cantidades: las mismas fichas de Corvette Action Center y CorvSport. El morado del Pace Car no está, porque solo
  se vendió en el convertible.
- Aproximado: el interior y el compartimiento del motor no se compararon con fotos. El despiece, los dientes de los
  engranes, parte de las cantidades, el lugar exacto de cada pieza y los tonos son una estimación.

## Fuentes del cuerpo humano

Las mallas salen de atlas anatómicos abiertos: [Z-Anatomy](https://github.com/Z-Anatomy/Models-of-human-anatomy) y
[BodyParts3D](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html), © The Database Center for Life Science,
[Human Reference Atlas](https://humanatlas.io/3d-reference-library), [Brain for Blender](https://brainder.org/research/brain-for-blender/),
[OpenEar](https://doi.org/10.5281/zenodo.4362584) y [MakeHuman](https://github.com/makehumancommunity/makehuman), leídos de
[Svitylo 3D Anatomy Atlas](https://github.com/authorOd/3d-anatomy-atlas), [open-anatomy-3d](https://github.com/MervinR07/open-anatomy-3d) y Dagno.
Las mallas de `web/datos/cuerpo/` se comparten con licencia [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/);
los créditos completos y los cambios están en [LICENCIA.md](web/datos/cuerpo/LICENCIA.md).

Es un modelo para aprender, no para diagnosticar, y ningún profesional de la salud lo ha revisado. Lo que conviene saber:

- El atlas original es de un hombre. En la mujer, la piel, el útero, los ovarios, las trompas, la vagina y la mama son
  propios; los huesos, los músculos y los demás órganos se adaptaron de los del hombre a su tamaño y forma.
- El exterior es neutro, como un maniquí de medicina. Los órganos reproductores externos del hombre se ven solo en
  *Sistema reproductor*.
- No están las muelas del juicio. Los vasos, nervios y ganglios más pequeños van unidos a la rama de la que salen.
- Lo que el atlas no separa, como las capas del ojo o el sistema eléctrico del corazón, se dibujó para este programa; la
  ficha de esas piezas lo dice. Los modelos ampliados son dibujos sin escala real.

## Fuentes de la bombilla

- Es una bombilla de referencia, no la copia de una marca. Reúne las piezas descritas en
  desarmes publicados: [EcoSmart, Sylvania y Feit](https://www.eeworldonline.com/led-bulbs-then-and-now-teardown-of-the-ecosmart-feit-and-sylvania-60-w-equivalent-led-bulbs/),
  [Philips y TCP](https://news.sparkfun.com/1821) y [A19 con varistor y filtro](https://www.radiolocman.com/review/article.html?di=532893).
- Medidas y luz (60 mm de diámetro, unos 112 mm de largo, 806 lm, 2700 K): similares a la
  [LEDVANCE Classic A 60](https://www.ledvance.com/en/product-datasheet/6798/164104) de 8.5 W.
- Controlador: reductor no aislado con integrado de tipo [BP2832A](https://datasheetspdf.com/datasheet/BP2832A.html)
  (85 a 265 V, transistor de 500 V).
- Aproximado: los valores de los componentes, el recorrido de las pistas y el lugar exacto
  de cada pieza. En el LED ampliado, las capas del chip son mucho más gruesas que las reales
  para que se puedan ver.
