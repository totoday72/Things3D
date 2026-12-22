"""Compresor hermetico por dentro.

El fabricante lo vende sellado, sin despiece: este interior es el de un compresor reciproco
comun para refrigerador domestico. Origen: el fondo de la carcasa (marco rfComp).
"""
from ._refri import pieza, varias

C, S, M = "compresor", "Compresor por dentro", {"marco": "rfComp"}
pieza("carcasaInf", "Carcasa inferior", "rfCarcasaInf", S, ("Media cápsula de acero con patas y tres tubos de cobre.", "Contiene el mecanismo y el aceite. De fábrica va soldada.", "Se apoya en cuatro amortiguadores."), (), C, **M)
pieza("bornes", "Bornes eléctricos", "rfBornes", S, ("Tres contactos aislados con vidrio.", "Dejan pasar la electricidad sin que escape el gas.", "Van soldados en el costado de la carcasa."), ["carcasaInf"], C, pos=(-9.1, 6.4, 0), **M)
varias("topeComp", "Tope de resorte", "rfTopeComp", S, ("Base de hule con pasador.", "Centra el resorte.", "Va en el fondo de la carcasa."), ["carcasaInf"], C, pos=[(a * 4.6, 1.5, b * 4.4) for a in (-1, 1) for b in (-1, 1)], **M)
varias("resorteComp", "Resorte de suspensión", "rfResorteComp", S, ("Resorte de acero.", "El motor cuelga sobre cuatro de ellos y así casi no se oye.", "Va entre la carcasa y el estator."), ["topeComp1", "topeComp2", "topeComp3", "topeComp4"], C, pos=[(a * 4.6, 1.8, b * 4.4) for a in (-1, 1) for b in (-1, 1)], **M)
pieza("aceite", "Aceite del compresor", "rfAceite", S, ("Aceite para refrigeración.", "Lubrica las partes que se mueven y ayuda a enfriarlas.", "Se junta en el fondo de la carcasa."), ["carcasaInf"], C, **M)
pieza("estator", "Estator", "rfEstator", S, ("Paquete de láminas de acero con bobinas de cobre.", "Crea el campo magnético que hace girar al rotor.", "Se atornilla debajo del bloque."), ["resorteComp1", "resorteComp2", "resorteComp3", "resorteComp4"], C, pos=(0, 4.4, 0), sujeta="4 pernos", **M)
pieza("rotor", "Rotor", "rfRotor", S, ("Cilindro de acero y aluminio.", "Gira unas 3500 vueltas por minuto y mueve el cigüeñal.", "Va dentro del estator, a presión en el cigüeñal."), ["estator"], C, pos=(0, 4.5, 0), **M)
pieza("cigueComp", "Cigüeñal", "rfCiguenalComp", S, ("Eje de acero con una punta descentrada.", "Convierte el giro del motor en el vaivén del pistón.", "Cruza el rotor y el bloque."), ["rotor"], C, pos=(0, 2.6, 0), **M)
pieza("bombaAceite", "Tubo de lubricación", "rfBombaAceite", S, ("Pieza hueca en forma de cono.", "Al girar sube el aceite por dentro del cigüeñal.", "Va en la punta inferior del cigüeñal."), ["cigueComp"], C, pos=(0, 3, 0), **M)
pieza("bloqueComp", "Bloque del cilindro", "rfBloque", S, ("Pieza de hierro fundido.", "Contiene el cilindro y sostiene el cigüeñal.", "Va encima del estator."), ["estator"], C, pos=(0, 9.3, 0), **M)
pieza("biela", "Biela", "rfBiela", S, ("Brazo de aluminio con dos anillos.", "Une el cigüeñal con el pistón.", "El anillo grande va en la punta del cigüeñal."), ["cigueComp", "bloqueComp"], C, pos=(1.05, 11.9, 0), **M)
pieza("piston", "Pistón", "rfPiston", S, ("Cilindro pequeño de hierro.", "Aspira el gas del evaporador y lo comprime.", "Se mueve dentro del cilindro del bloque."), ["bloqueComp", "biela"], C, pos=(4.2, 11.9, 0), **M)
pieza("pernoPiston", "Pasador del pistón", "rfPernoPiston", S, ("Tubo corto de acero.", "Articula la biela con el pistón.", "Cruza el pistón."), ["piston"], C, pos=(3.95, 11.9, 0), **M)
pieza("juntaCil", "Junta del cilindro", "rfJunta", S, ("Lámina delgada de sellado.", "Evita fugas entre el cilindro y la placa de válvulas.", "Va sobre la cara del cilindro."), ["bloqueComp"], C, args=(0,), pos=(6.28, 11.9, 0), **M)
pieza("lengSuccion", "Válvula de succión", "rfLengueta", S, ("Lámina de acero con una lengüeta.", "Se abre cuando el pistón baja, para que entre el gas.", "Va entre la junta y la placa."), ["juntaCil"], C, args=(False,), pos=(6.38, 11.9, 0), **M)
pieza("placaValv", "Placa de válvulas", "rfPlacaValvulas", S, ("Placa de acero con dos orificios.", "Separa el gas que entra del que sale.", "Cierra el cilindro."), ["lengSuccion"], C, pos=(6.6, 11.9, 0), **M)
pieza("lengEscape", "Válvula de descarga", "rfLengueta", S, ("Lengüeta de acero.", "Se abre cuando el gas alcanza la presión del condensador.", "Va en la cara externa de la placa."), ["placaValv"], C, args=(True,), pos=(6.81, 11.5, 0), **M)
pieza("juntaCulata", "Junta de la culata", "rfJunta", S, ("Lámina delgada de sellado.", "Evita fugas en la culata.", "Va entre la placa y la culata."), ["placaValv", "lengEscape"], C, args=(1,), pos=(6.9, 11.9, 0), **M)
pieza("culataComp", "Culata", "rfCulataComp", S, ("Tapa de aluminio.", "Reúne el gas comprimido y lo manda al silenciador.", "Cubre la placa de válvulas."), ["juntaCulata"], C, pos=(6.97, 11.9, 0), tapa=["piston", "pernoPiston", "juntaCil", "lengSuccion", "placaValv", "lengEscape", "juntaCulata"], **M)
varias("pernoCulata", "Perno de la culata", "rfPernoCulata", S, ("Perno de acero.", "Aprieta la culata contra el bloque.", "Va en una esquina de la culata."), ["culataComp"], C, pos=[(7.45, 11.9 + a * 1.8, b * 1.9) for a in (-1, 1) for b in (-1, 1)], **M)
pieza("silSuccion", "Silenciador de succión", "rfSilenciadorSuccion", S, ("Cámara de plástico.", "Apaga el ruido del gas que entra.", "Va junto a la culata."), ["culataComp"], C, pos=(3.7, 9.4, 4.7), **M)
pieza("silEscape", "Silenciador de descarga", "rfSilenciadorEscape", S, ("Cámara de acero.", "Apaga los golpes del gas comprimido.", "Va sobre el bloque."), ["bloqueComp"], C, pos=(1, 11.2, -4), **M)
pieza("tuboEscape", "Tubo interno de descarga", "rfTuboEscape", S, ("Tubo delgado con una vuelta larga.", "Lleva el gas comprimido a la salida. Su curva absorbe la vibración.", "Une el silenciador con el tubo de la carcasa."), ["silEscape", "carcasaInf"], C, **M)
pieza("carcasaSup", "Carcasa superior", "rfCarcasaSup", S, ("Domo de acero.", "Cierra la cápsula. De fábrica va soldada para que no escape el refrigerante.", "Tapa la carcasa inferior."), ["carcasaInf"], C, tapa=["bloqueComp", "biela", "culataComp", "silSuccion", "silEscape", "tuboEscape", "estator", "aceite", "cigueComp", "pernoCulata1", "pernoCulata2", "pernoCulata3", "pernoCulata4", "rotor", "resorteComp1", "resorteComp2", "resorteComp3", "resorteComp4", "topeComp1", "topeComp2", "topeComp3", "topeComp4", "bombaAceite"], **M)
