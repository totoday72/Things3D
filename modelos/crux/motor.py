"""Motor: 110 cc, 4 tiempos, un cilindro, SOHC de 2 valvulas, enfriado por aire."""
from ._moto import pieza, serie

CIL, MOT = "cil", "motor"
PRIM, SEC, PAT = (-8.2, 1.8, 0), (-12.6, 0.1, 0), (-15.6, -5.2, 0)
LEVA, BARRA, CAMBIO, LOCO = (-7.4, -5.4, 0), (-11.2, -5.2, 0), (-3.2, -7.4, 0), (-5, 5.9, 0)
G = {"grupos": "motor"}


def en(base, z=0):
    return (base[0], base[1], z)


# ---------- Carter y cigueñal ----------
S = "Cárter"
pieza("carterIzq", "Cárter izquierdo", "carterIzq", S,
      ("Mitad izquierda de la caja de aluminio fundido que contiene el motor.",
       "Sostiene el cigüeñal y los ejes de la caja de cambios, y guarda el aceite que los lubrica.",
       "Es la base del motor. Se une a la mitad derecha y se atornilla al cuadro de la moto."),
      marco=MOT, **G)
S = "Cigüeñal y pistón"
RODAMIENTO = "Rodamiento de bolas: dos aros de acero con bolas pulidas entre ellos."
pieza("rodCigIzq", "Rodamiento izquierdo del cigüeñal", "rodamiento", S,
      (RODAMIENTO, "Deja girar el cigüeñal a más de 7500 vueltas por minuto casi sin fricción.",
       "Entra a presión en el cárter izquierdo."),
      ["carterIzq"], args=(2.5, 1.2, 1.2), marco=MOT, pos=(0, 0, -4.25), **G)
S = "Transmisión"
for clave, nombre, base, r, ri, en_z in (
        ("rodPrimIzq", "Rodamiento izquierdo del eje primario", PRIM, 1.7, 0.78, -4.2),
        ("rodSecIzq", "Rodamiento izquierdo del eje secundario", SEC, 1.8, 0.86, -4.2)):
    pieza(clave, nombre, "rodamiento", S,
          (RODAMIENTO, "Sostiene el eje de la caja de cambios y lo deja girar libre.",
           "Entra a presión en el cárter izquierdo."),
          ["carterIzq"], args=(r, ri, 1.1), marco=MOT, pos=en(base, en_z), **G)
S = "Cigüeñal y pistón"
pieza("ciguenal", "Cigüeñal con biela", "cigueñal", S,
      ("Eje de acero con dos contrapesos y una biela montada en un muñón descentrado.",
       "Convierte el sube y baja del pistón en giro. La carrera es de 56.2 mm.",
       "Va en el centro del cárter, sobre sus dos rodamientos. La biela sale hacia el cilindro."),
      ["carterIzq", "rodCigIzq"], marco=CIL, **G)

# ---------- Caja de cambios ----------
S = "Transmisión"
pieza("ejePrimario", "Eje primario", "ejePrimario", S,
      ("Eje de entrada de la caja, con los engranes de 11, 17, 21 y 24 dientes.",
       "Recibe la fuerza del embrague y la pasa a los engranes del eje secundario.",
       "Va detrás del cigüeñal. Su punta derecha lleva el embrague."),
      ["carterIzq", "rodPrimIzq"], marco=MOT, pos=PRIM, **G)
pieza("ejeSecundario", "Eje secundario", "ejeSecundario", S,
      ("Eje de salida de la caja de cambios, con estrías a lo largo.",
       "Recibe el giro del cambio elegido y lo lleva al piñón de la cadena.",
       "Va detrás del eje primario. Su punta izquierda sale del cárter."),
      ["carterIzq", "rodSecIzq"], marco=MOT, pos=SEC, **G)
for n, dientes, z, garras, par in ((2, 30, -2.1, 0, 17), (3, 25, -0.7, 3, 21), (4, 22, 0.7, 3, 24),
                                   (1, 36, 2.05, 0, 11)):
    pieza(f"engrane{n}", f"Engrane de {n}.ª ({dientes} dientes)", "engraneCaja", S,
          (f"Rueda dentada de {dientes} dientes del eje secundario.",
           f"Da la {n}.ª velocidad al trabajar con el engrane de {par} dientes del eje primario "
           f"(relación {dientes / par:.3f}).",
           "Se desliza sobre las estrías del eje secundario."),
          ["ejeSecundario"], args=(dientes, garras), marco=MOT, pos=en(SEC, z), **G)
pieza("collarin", "Collarín separador", "arandela", S,
      ("Anillo de acero de medida exacta.",
       "Mantiene la distancia entre los engranes para que no se rocen.",
       "Va en el eje secundario, junto al engrane de 1.ª."),
      ["engrane1"], args=(1.35, 0.98, 0.35), marco=MOT, pos=en(SEC, 2.68), **G)

S = "Selector de cambios"
pieza("tambor", "Tambor selector", "tamborCambios", S,
      ("Cilindro de acero con dos ranuras en forma de curva.",
       "Al girar, sus ranuras empujan las horquillas a un lado u otro para meter cada cambio.",
       "Va dentro del cárter, debajo de los ejes de la caja."),
      ["carterIzq"], marco=MOT, pos=LEVA, **G)
for n, destino, z, cual in ((1, (3.0, 7.0), 0, "primario"), (2, (-1.4, 5.3), -0.7, "secundario")):
    pieza(f"horquilla{n}", f"Horquilla de cambio {n}", "horquillaCambio", S,
          ("Pieza de acero en forma de media luna.",
           f"Abraza un engrane del eje {cual} y lo desliza para acoplar la velocidad.",
           "Corre sobre la barra guía, con un perno metido en la ranura del tambor."),
          ["tambor", "ejePrimario", "ejeSecundario"], args=(destino, z), marco=MOT, pos=BARRA, **G)
pieza("barraGuia", "Barra guía de horquillas", "barraGuia", S,
      ("Varilla de acero pulido.", "Es el riel por donde se deslizan las dos horquillas.",
       "Atraviesa las horquillas y se apoya en las dos mitades del cárter."),
      ["horquilla1", "horquilla2"], marco=MOT, pos=BARRA, **G)

# ---------- Arranque a pedal ----------
S = "Arranque a pedal"
pieza("ejePatada", "Eje del pedal de arranque", "ejePatada", S,
      ("Eje de acero con estrías en la punta que sale del motor.",
       "Recibe la patada y la lleva a los engranes que hacen girar el motor.",
       "Va en la parte baja y trasera del cárter; sale por la tapa derecha."),
      ["carterIzq"], marco=MOT, pos=PAT, **G)
pieza("engranePatada", "Engrane del pedal de arranque", "engranePatada", S,
      ("Rueda dentada que gira suelta sobre el eje del pedal.",
       "Al dar la patada se acopla al trinquete y mueve el motor.",
       "Se monta sobre el eje del pedal y engrana con la rueda de 1.ª."),
      ["ejePatada"], marco=MOT, pos=PAT, sujeta="1 seguro y 2 arandelas", **G)
pieza("trinquete", "Rueda de trinquete", "trinquete", S,
      ("Rueda con dientes inclinados que solo empujan en un sentido.",
       "Une el eje con el engrane durante la patada y se suelta cuando el motor arranca.",
       "Va junto al engrane del pedal de arranque, con su propio resorte."),
      ["ejePatada"], marco=MOT, pos=PAT, **G)

pieza("carterDer", "Cárter derecho", "carterDer", "Cárter",
      ("Mitad derecha de la caja del motor.",
       "Cierra el motor y sostiene el otro extremo del cigüeñal y de los ejes.",
       "Se une al cárter izquierdo cuando todo lo de adentro ya está en su lugar."),
      ["carterIzq", "ciguenal", "ejePrimario", "ejeSecundario"], marco=MOT,
      sujeta="11 pernos y 2 pasadores guía",
      tapa=["ciguenal", "ejePrimario", "ejeSecundario", "engrane1", "engrane2", "engrane3",
            "engrane4", "collarin", "tambor", "horquilla1", "horquilla2", "barraGuia",
            "ejePatada", "engranePatada", "trinquete", "rodCigIzq", "rodPrimIzq", "rodSecIzq"], **G)
for clave, nombre, base, r, ri, sec in (
        ("rodCigDer", "Rodamiento derecho del cigüeñal", (0, 0, 0), 2.6, 1.2, "Cigüeñal y pistón"),
        ("rodPrimDer", "Rodamiento derecho del eje primario", PRIM, 1.7, 0.78, "Transmisión"),
        ("rodSecDer", "Rodamiento derecho del eje secundario", SEC, 1.8, 0.86, "Transmisión")):
    pieza(clave, nombre, "rodamiento", sec,
          (RODAMIENTO, "Sostiene la punta derecha del eje y la deja girar libre.",
           "Entra a presión en el cárter derecho."),
          ["carterDer"], args=(r, ri, 1.1), marco=MOT, pos=en(base, 3.12), **G)
pieza("resortePatada", "Resorte de retorno del pedal", "resortePatada", "Arranque a pedal",
      ("Resorte en espiral de acero grueso.", "Regresa el pedal de arranque a su sitio después de cada patada.",
       "Se enrolla alrededor del eje del pedal, por fuera del cárter derecho."),
      ["ejePatada", "carterDer"], marco=MOT, pos=PAT, **G)
pieza("guiaPatada", "Guía del resorte", "guiaResorte", "Arranque a pedal",
      ("Buje de plástico con ceja.", "Centra el resorte para que no se cierre sobre el eje.",
       "Entra en el eje del pedal, dentro del resorte."),
      ["resortePatada"], marco=MOT, pos=PAT, **G)

# ---------- Cilindro y piston ----------
S = "Cigüeñal y pistón"
pieza("piston", "Pistón", "piston", S,
      ("Cilindro de aluminio de 50 mm con ranuras para los anillos.",
       "Recibe la fuerza de la explosión y la empuja hacia abajo, a la biela.",
       "Va unido a la punta de la biela y se mueve dentro del cilindro."),
      ["ciguenal", "carterDer"], marco=CIL, pos=(0, 10.2, 0), **G)
pieza("pasador", "Pasador del pistón (bulón)", "pasador", S,
      ("Tubo corto de acero muy duro.", "Une el pistón con la biela y deja que esta se incline.",
       "Atraviesa el pistón y el ojo de la biela."),
      ["piston"], marco=CIL, pos=(0, 12.2, 0), **G)
serie(2, "seguroPiston", "Seguro del pasador", "seguro", S,
      ("Aro de alambre de acero abierto.", "Evita que el pasador se salga y raye el cilindro.",
       "Entra en una ranura del pistón, uno a cada lado del pasador."),
      ["pasador"], marco=CIL, pos=lambda i: (0, 12.2, (-2.2, 2.2)[i]), **G)
pieza("anillos", "Juego de anillos del pistón", "anillosPiston", S,
      ("Tres anillos: dos de compresión y uno de aceite.",
       "Sellan los gases de la explosión y limpian el aceite de la pared del cilindro.",
       "Van en las ranuras del pistón, con las aberturas repartidas."),
      ["piston"], marco=CIL, pos=(0, 10.2, 0), **G)
S = "Cilindro"
pieza("juntaBase", "Empaque del cilindro", "junta", S,
      ("Lámina delgada de fibra.", "Sella la unión para que no se escape el aceite.",
       "Va entre el cárter y el cilindro."),
      ["carterDer"], args=("base", 6.9), marco=CIL, **G)
pieza("cilindro", "Cilindro", "cilindro", S,
      ("Bloque de aluminio con aletas y una camisa de hierro por dentro.",
       "Es el tubo donde sube y baja el pistón. Las aletas entregan el calor al aire.",
       "Se coloca sobre el cárter, con el pistón y sus anillos adentro."),
      ["juntaBase", "piston"], marco=CIL, sujeta="2 pernos laterales y 2 pasadores guía",
      tapa=["piston", "pasador", "seguroPiston1", "seguroPiston2", "anillos", "juntaBase"], **G)
serie(4, "esparrago", "Espárrago del cilindro", "esparrago", S,
      ("Varilla larga con rosca en las dos puntas.",
       "Aprieta juntos el cárter, el cilindro y la culata.",
       "Se enrosca en el cárter y atraviesa el cilindro. Arriba lleva una tuerca."),
      ["cilindro"], marco=CIL,
      pos=lambda i: ((-3.9, 3.9, -3.9, 3.9)[i], 0, (3.4, 3.4, -3.4, -3.4)[i]), **G)
pieza("juntaCulata", "Empaque de culata", "junta", S,
      ("Lámina de acero de varias capas.",
       "Sella la presión de la explosión entre el cilindro y la culata.",
       "Va encima del cilindro, alrededor de los espárragos."),
      ["cilindro"], args=("culata", 14.41), marco=CIL, **G)

# ---------- Culata y valvulas ----------
pieza("culata", "Culata (cabeza del cilindro)", "culata", S,
      ("Tapa superior del cilindro, con los conductos de entrada y salida de gases.",
       "Forma la cámara donde se quema la gasolina y sostiene las válvulas y el árbol de levas.",
       "Se monta sobre el cilindro. La admisión queda atrás y el escape adelante."),
      ["juntaCulata", "esparrago1", "esparrago2", "esparrago3", "esparrago4"], marco=CIL,
      sujeta="4 tuercas, 2 pernos allen y 2 pasadores guía", tapa=["juntaCulata"], **G)
S = "Válvulas"
for clave, nombre, marco, r, que in (
        ("Adm", "admisión", "valAdm", 1.25, "Abre para dejar entrar la mezcla de aire y gasolina."),
        ("Esc", "escape", "valEsc", 1.08, "Abre para dejar salir los gases quemados.")):
    pieza(f"valvula{clave}", f"Válvula de {nombre}", "valvula", S,
          ("Disco de acero resistente al calor, con un vástago largo.", que,
           "Entra por debajo de la culata y su vástago asoma arriba, donde lleva el resorte."),
          ["culata"], args=(r,), marco=marco, **G)
    pieza(f"asiento{clave}", f"Asiento del resorte ({nombre})", "asientoResorte", S,
          ("Arandela de acero.", "Protege el aluminio de la culata del roce del resorte.",
           "Va en el fondo, debajo del resorte de la válvula."),
          [f"valvula{clave}"], marco=marco, tipo="asientoValvula", cantidad=2, **G)
    pieza(f"sello{clave}", f"Sello de válvula ({nombre})", "selloValvula", S,
          ("Capuchón de hule con un resorte fino.",
           "Impide que el aceite baje por el vástago y se queme. Si falla, la moto echa humo azul.",
           "Se encaja en la guía de la válvula."),
          [f"asiento{clave}"], marco=marco, tipo="selloValvula", cantidad=2, **G)
    pieza(f"resorte{clave}", f"Resorte de válvula ({nombre})", "resorteValvula", S,
          ("Resorte de acero de alta resistencia.", "Cierra la válvula apenas la leva la suelta.",
           "Rodea el vástago, entre el asiento y el platillo."),
          [f"sello{clave}"], marco=marco, tipo="resorteValvula", cantidad=2, **G)
    pieza(f"platillo{clave}", f"Platillo de válvula ({nombre})", "platillo", S,
          ("Disco con un agujero cónico.", "Sujeta el resorte comprimido contra la válvula.",
           "Va encima del resorte."),
          [f"resorte{clave}"], marco=marco, tipo="platilloValvula", cantidad=2, **G)
    for lado in (1, -1):
        pieza(f"cuna{clave}{1 if lado > 0 else 2}", f"Seguro de válvula {1 if lado > 0 else 2} ({nombre})",
              "cuna", S,
              ("Media luna cónica de acero, muy pequeña.",
               "Traba el platillo al vástago de la válvula. Trabajan en pareja.",
               "Entra en la ranura del vástago, dentro del platillo."),
              [f"platillo{clave}"], args=(lado,), marco=marco, tipo=f"cuna{lado}", cantidad=4, **G)

S = "Árbol de levas y cadena"
pieza("arbolLevas", "Árbol de levas", "arbolLevas", S,
      ("Eje con dos lóbulos y un rodamiento en la punta.",
       "Abre las válvulas en el momento exacto. Gira a la mitad de vueltas que el cigüeñal.",
       "Va acostado en lo alto de la culata, entre las dos válvulas."),
      ["culata"], marco=CIL, sujeta="1 perno y 1 placa de tope", **G)
pieza("guiaCadenaDel", "Guía delantera de la cadena", "guiaCadena", S,
      ("Riel de plástico duro con respaldo de acero.", "Evita que la cadena vibre y golpee el cilindro.",
       "Va fija en el túnel de la cadena, del lado del escape."),
      ["culata"], args=(1,), marco=CIL, **G)
pieza("guiaCadenaTras", "Guía trasera de la cadena", "guiaCadena", S,
      ("Riel de plástico duro, articulado en su base.",
       "El tensor la empuja para mantener la cadena estirada.",
       "Va en el túnel de la cadena, del lado de la admisión."),
      ["culata"], args=(-1,), marco=CIL, sujeta="1 perno", **G)
pieza("engraneLevas", "Engrane del árbol de levas", "engraneLevas", S,
      ("Rueda dentada con marcas para sincronizar el motor.",
       "Recibe el giro de la cadena y mueve el árbol de levas.",
       "Se atornilla en la punta izquierda del árbol de levas."),
      ["arbolLevas"], marco=CIL, sujeta="1 perno y 1 arandela", **G)
pieza("cadenilla", "Cadena de distribución", "cadenilla", S,
      ("Cadena fina de acero, bañada en aceite.",
       "Une el cigüeñal con el árbol de levas para que válvulas y pistón vayan sincronizados.",
       "Pasa por el túnel del lado izquierdo del cilindro."),
      ["engraneLevas", "ciguenal"], marco=CIL, **G)
pieza("juntaTensor", "Empaque del tensor", "juntaTensor", S,
      ("Lámina de fibra.", "Sella el aceite en la base del tensor.",
       "Va entre el tensor y la parte trasera del cilindro."), ["cilindro"], marco=CIL, **G)
pieza("tensor", "Tensor de la cadena", "tensor", S,
      ("Émbolo con resorte y trinquete.", "Compensa el desgaste de la cadena y la mantiene tensa sin ajustes.",
       "Se atornilla detrás del cilindro y empuja la guía trasera."),
      ["juntaTensor", "guiaCadenaTras"], marco=CIL, sujeta="2 pernos", tapa=["juntaTensor"], **G)
S = "Válvulas"
for clave, nombre, s in (("Adm", "admisión", -1), ("Esc", "escape", 1)):
    pieza(f"balancin{clave}", f"Balancín de {nombre}", "balancin", S,
          ("Palanca de acero que pivota en el centro.",
           f"La leva levanta un extremo y el otro empuja la válvula de {nombre}.",
           "Va sobre el árbol de levas, montado en su eje."),
          ["arbolLevas", f"cuna{clave}1", f"cuna{clave}2"], args=(s,), marco=CIL, cantidad=2, **G)
    pieza(f"ejeBalancin{clave}", f"Eje del balancín de {nombre}", "ejeBalancin", S,
          ("Varilla de acero pulido.", "Es el punto fijo donde gira el balancín.",
           "Atraviesa la culata y el balancín."),
          [f"balancin{clave}"], args=(s,), marco=CIL, sujeta="1 perno", **G)
    pieza(f"ajustador{clave}", f"Tornillo de ajuste ({nombre})", "ajustador", S,
          ("Tornillo fino con contratuerca.",
           "Regula la holgura entre el balancín y la válvula. Se revisa en el mantenimiento.",
           "Va en la punta del balancín, tocando la válvula."),
          [f"balancin{clave}"], args=(s,), marco=CIL, cantidad=2, sujeta="1 tuerca", **G)
S = "Cilindro"
pieza("juntaTapa", "Empaque de la tapa de culata", "junta", S,
      ("Aro de hule con la forma de la tapa.", "Evita fugas de aceite en lo más alto del motor.",
       "Va entre la culata y su tapa."), ["culata"], args=("tapa", 19.81), marco=CIL, **G)
pieza("tapaCulata", "Tapa de culata", "tapaCulata", S,
      ("Cubierta de aluminio con costillas y dos tapones de registro.",
       "Cierra la parte alta del motor. Por los registros se ajustan las válvulas.",
       "Se atornilla encima de la culata."),
      ["juntaTapa", "engraneLevas", "ejeBalancinAdm", "ejeBalancinEsc"], marco=CIL,
      sujeta="4 pernos",
      tapa=["arbolLevas", "engraneLevas", "cadenilla", "guiaCadenaDel", "guiaCadenaTras", "juntaTapa"]
      + [f"{p}{c}" for c in ("Adm", "Esc") for p in ("valvula", "asiento", "sello", "resorte",
                                                    "platillo", "balancin", "ejeBalancin", "ajustador")]
      + [f"cuna{c}{n}" for c in ("Adm", "Esc") for n in (1, 2)], **G)

# ---------- Lubricacion ----------
S = "Bomba de aceite"
pieza("colador", "Colador de aceite", "coladorAceite", S,
      ("Malla metálica fina con marco de plástico.",
       "Detiene las partículas para que no lleguen a la bomba. Se limpia, no se cambia.",
       "Va en el fondo del cárter, donde se junta el aceite."),
      ["carterDer"], marco=MOT, **G)
pieza("bombaAceite", "Bomba de aceite", "bombaAceite", S,
      ("Bomba pequeña de rotores, movida por un engrane.",
       "Envía el aceite a presión al cigüeñal, al cilindro y al árbol de levas.",
       "Se atornilla al cárter derecho, debajo del cigüeñal."),
      ["carterDer", "colador"], marco=MOT, sujeta="2 tornillos", **G)

# ---------- Embrague ----------
S = "Embrague"
pieza("chavetaEmb", "Chaveta del engrane primario", "chaveta", S,
      ("Cuña pequeña de acero.", "Traba el engrane al cigüeñal para que giren juntos.",
       "Entra en una ranura en la punta derecha del cigüeñal."),
      ["carterDer"], marco=MOT, pos=(0, 1.1, 5.4), **G)
pieza("engranePrimario", "Engrane primario (19 dientes)", "engranePrimario", S,
      ("Rueda dentada pequeña de 19 dientes.",
       "Pasa la fuerza del cigüeñal al embrague y reduce la velocidad 3.4 veces.",
       "Se monta en la punta derecha del cigüeñal."),
      ["chavetaEmb"], marco=MOT, sujeta="1 tuerca y 1 arandela", tapa=["chavetaEmb"], **G)
pieza("bujeEmb", "Buje de la campana", "arandela", S,
      ("Casquillo de acero pulido.", "Deja que la campana gire libre sobre el eje primario.",
       "Va en el eje primario, dentro de la campana."),
      ["carterDer"], args=(1.2, 0.8, 1.3), marco=MOT, pos=en(PRIM, 4.6), **G)
pieza("campana", "Campana del embrague (65 dientes)", "campana", S,
      ("Tambor con corona de 65 dientes y ranuras en su pared.",
       "Gira siempre con el motor y arrastra los discos de fricción.",
       "Va sobre el eje primario, engranada con el engrane primario."),
      ["bujeEmb", "engranePrimario"], marco=MOT, pos=PRIM, tapa=["bujeEmb"], **G)
pieza("placaEmpuje", "Placa de empuje", "arandela", S,
      ("Arandela gruesa de acero.", "Separa la campana de la maza para que no se desgasten.",
       "Va en el eje primario, entre ambas."),
      ["campana"], args=(1.9, 0.8, 0.12), marco=MOT, pos=en(PRIM, 6.02), **G)
pieza("maza", "Maza del embrague", "mazaEmbrague", S,
      ("Cubo de aluminio con estrías y cuatro torres para los resortes.",
       "Recibe la fuerza de los discos y la pasa al eje de la caja de cambios.",
       "Se fija al eje primario, dentro de la campana."),
      ["placaEmpuje"], marco=MOT, pos=PRIM, sujeta="1 tuerca y 1 arandela de seguridad",
      tapa=["placaEmpuje"], **G)
for i, z in enumerate((6.45, 7.0, 7.55), 1):
    pieza(f"discoFriccion{i}", f"Disco de fricción {i}", "discoFriccion", S,
          ("Aro de aluminio forrado con pasta de corcho.",
           "Al apretarse contra los discos de acero transmite la fuerza; al soltarse la corta.",
           "Sus orejas entran en las ranuras de la campana. Se alterna con los de acero."),
          ["maza"] if i == 1 else [f"discoAcero{i - 1}"], marco=MOT, pos=en(PRIM, z),
          tipo="discoFriccion", cantidad=3, **G)
    if i < 3:
        pieza(f"discoAcero{i}", f"Disco de acero {i}", "discoAcero", S,
              ("Aro liso de acero con dientes por dentro.",
               "Gira con la maza y recibe la fuerza de los discos de fricción.",
               "Sus dientes entran en la maza, entre dos discos de fricción."),
              [f"discoFriccion{i}"], marco=MOT, pos=en(PRIM, z + 0.33), tipo="discoAcero",
              cantidad=2, **G)
pieza("platoPresion", "Plato de presión", "platoPresion", S,
      ("Tapa de aluminio con un rodamiento al centro.", "Aprieta todos los discos entre sí.",
       "Cierra el paquete de discos, empujado por los cuatro resortes."),
      ["discoFriccion3"], marco=MOT, pos=en(PRIM, 8.05), **G)
serie(4, "resorteEmbrague", "Resorte del embrague", "resorteEmbrague", S,
      ("Resorte de compresión con su tornillo.",
       "Mantiene los discos apretados mientras no se jala la palanca.",
       "Va en cada torre de la maza, sobre el plato de presión."),
      ["platoPresion"], marco=MOT, giro=lambda i: (90, 0, 0), sujeta="1 tornillo",
      pos=lambda i: (-8.2 + (1.73, -1.73, -1.73, 1.73)[i], 1.8 + (1.73, 1.73, -1.73, -1.73)[i], 8.1), **G)
pieza("varillaEmpuje", "Varilla de empuje", "varillaEmpuje", S,
      ("Varilla corta de acero.", "Empuja el plato de presión hacia afuera para soltar el embrague.",
       "Va en el centro del plato, contra el rodamiento."),
      ["platoPresion"], marco=MOT, pos=en(PRIM, -0.75), **G)

# ---------- Lado derecho ----------
S = "Tapas del motor"
pieza("juntaDer", "Empaque de la tapa derecha", "juntaTapa", S,
      ("Lámina de fibra con la forma de la tapa.", "Sella el aceite del lado del embrague.",
       "Va entre el cárter derecho y su tapa."), ["carterDer"], args=(1,), marco=MOT, **G)
pieza("palancaEmbrague", "Palanca de empuje del embrague", "palancaEmbrague", "Embrague",
      ("Eje vertical con un brazo y un resorte de retorno.",
       "El cable del embrague la jala; al girar empuja la varilla que separa los discos.",
       "Va en la tapa derecha. El brazo queda por fuera, arriba."),
      ["varillaEmpuje"], marco=MOT, pos=(-6, 4.4, 8.6), sujeta="1 retén de aceite", **G)
pieza("tapaEmbrague", "Tapa derecha (embrague)", "tapaEmbrague", S,
      ("Cubierta grande de aluminio del lado derecho.",
       "Encierra el embrague y la bomba en aceite, y sostiene el eje del pedal de arranque.",
       "Se atornilla al cárter derecho sobre su empaque."),
      ["juntaDer", "resorteEmbrague1", "varillaEmpuje", "bombaAceite", "guiaPatada"], marco=MOT,
      sujeta="9 pernos y 2 pasadores guía",
      tapa=["juntaDer", "bombaAceite", "engranePrimario", "campana", "maza", "platoPresion",
            "discoFriccion1", "discoFriccion2", "discoFriccion3", "discoAcero1", "discoAcero2",
            "varillaEmpuje", "resortePatada", "guiaPatada", "rodCigDer", "rodPrimDer", "rodSecDer",
            "palancaEmbrague"] + [f"resorteEmbrague{i}" for i in range(1, 5)], **G)
pieza("retenPatada", "Retén del eje de arranque", "reten", "Arranque a pedal",
      ("Aro de hule con labio interior.", "Impide que el aceite salga por el eje del pedal.",
       "Entra a presión en la tapa derecha."),
      ["tapaEmbrague"], args=(1.65, 0.88, 0.5), marco=MOT, pos=en(PAT, 9.95), **G)
pieza("pedalArranque", "Pedal de arranque", "pedalArranque", "Arranque a pedal",
      ("Palanca cromada con un estribo plegable.",
       "Enciende el motor con el pie si la batería está descargada.",
       "Se fija a las estrías del eje, del lado derecho."),
      ["retenPatada"], marco=MOT, pos=en(PAT, 0.4), sujeta="1 perno", **G)
pieza("medidorAceite", "Tapón con medidor de aceite", "medidorAceite", S,
      ("Tapón de plástico con una varilla marcada.",
       "Por ahí se echa el aceite 10W-40 (0.90 litros) y se revisa su nivel.",
       "Se enrosca en la tapa derecha, abajo."),
      ["tapaEmbrague"], marco=MOT, pos=(1.4, -4.6, 10), **G)
pieza("oringMedidor", "Anillo O del medidor", "anilloO", S,
      ("Aro de hule de sección redonda.", "Sella el tapón del aceite.", "Va en el cuello del medidor de aceite."),
      ["tapaEmbrague"], args=(0.95,), marco=MOT, pos=(1.4, -4.6, 9.95), giro=(90, 0, 0), **G)

# ---------- Lado izquierdo ----------
S = "Selector de cambios"
pieza("segmento", "Estrella del selector", "segmentoCambios", S,
      ("Placa con cinco puntas y pasadores.", "Convierte cada pisada del pedal en un paso del tambor.",
       "Se atornilla en la punta izquierda del tambor selector."),
      ["tambor", "carterDer"], marco=MOT, pos=LEVA, sujeta="1 tornillo y 2 pasadores", **G)
pieza("tope", "Palanca de tope", "estrellaTope", S,
      ("Brazo con un rodillo y un resorte.",
       "Mantiene cada velocidad en su sitio; es el «clic» que se siente al cambiar.",
       "Va junto a la estrella, apoyando su rodillo en ella."),
      ["segmento"], marco=MOT, pos=(-3.4, -8.2, 0), sujeta="1 perno y 1 resorte", **G)
pieza("ejeCambio", "Eje de cambios", "ejeCambio", S,
      ("Eje con un brazo de gancho y un resorte de centrado.",
       "Lleva el movimiento del pedal hasta la estrella del selector.",
       "Cruza el cárter por abajo y sale por el lado izquierdo."),
      ["segmento"], marco=MOT, pos=CAMBIO, sujeta="1 seguro", **G)
pieza("neutro", "Interruptor de neutro", "interruptorNeutro", "Eléctrico",
      ("Sensor pequeño con un contacto de cobre.",
       "Enciende la luz verde N del tablero cuando no hay ninguna velocidad puesta.",
       "Va en el cárter izquierdo, frente al tambor selector."),
      ["carterIzq"], marco=MOT, pos=(-10.6, -7.4, 0), grupos=("motor", "electrico"), sujeta="1 tornillo")
S = "Arranque eléctrico"
pieza("chavetaRotor", "Chaveta del rotor", "chaveta", "Cigüeñal y pistón",
      ("Media luna de acero.", "Fija la posición exacta del rotor para que la chispa salte a tiempo.",
       "Entra en la punta izquierda del cigüeñal."),
      ["carterDer"], marco=MOT, pos=(0, 0.95, -8.3), **G)
pieza("jaula", "Rodamiento de agujas", "jaulaAgujas", S,
      ("Jaula con rodillos finos.", "Deja que la rueda de arranque gire libre cuando el motor ya encendió.",
       "Va en el cigüeñal, dentro de la rueda de arranque."),
      ["carterDer"], marco=MOT, **G)
pieza("ruedaArranque", "Rueda de arranque", "ruedaArranque", S,
      ("Corona dentada grande.", "Recibe la fuerza del motor de arranque y hace girar el cigüeñal.",
       "Va del lado izquierdo, detrás del rotor."),
      ["jaula"], marco=MOT, tapa=["jaula"], **G)
pieza("engraneLoco", "Engrane intermedio", "engraneLoco", S,
      ("Rueda dentada de paso.", "Une el piñón del motor de arranque con la rueda de arranque.",
       "Va arriba de la rueda de arranque, en su propio eje."),
      ["ruedaArranque"], marco=MOT, pos=LOCO, **G)
pieza("ejeLoco", "Eje del engrane intermedio", "ejeLoco", S,
      ("Perno liso de acero.", "Sostiene el engrane intermedio.", "Entra en el cárter y atraviesa el engrane."),
      ["engraneLoco"], marco=MOT, pos=LOCO, **G)
pieza("placaLoco", "Placa del engrane intermedio", "placaLoco", S,
      ("Placa de acero con dos agujeros.", "Impide que el engrane intermedio se salga.",
       "Se atornilla frente al engrane."),
      ["ejeLoco"], marco=MOT, pos=LOCO, sujeta="2 pernos", **G)
pieza("embragueArranque", "Embrague de arranque", "embragueArranque", S,
      ("Aro con rodillos que traban en un solo sentido.",
       "Une el motor de arranque al cigüeñal y se suelta solo cuando la moto enciende.",
       "Se atornilla en la cara interior del rotor."),
      ["ruedaArranque"], marco=MOT, sujeta="3 pernos", **G)
S = "Generador"
pieza("rotor", "Rotor del magneto (volante)", "rotor", S,
      ("Campana de acero con imanes por dentro.",
       "Al girar alrededor del estator genera electricidad. Su peso suaviza la marcha del motor.",
       "Va en la punta izquierda del cigüeñal."),
      ["embragueArranque", "chavetaRotor"], marco=MOT, sujeta="1 tuerca y 1 arandela",
      grupos=("motor", "electrico"), tapa=["chavetaRotor", "embragueArranque", "ruedaArranque"])
pieza("estator", "Estator con sensor de pulsos", "estator", S,
      ("Núcleo con ocho bobinas de cobre y un sensor.",
       "Produce la corriente que carga la batería y avisa a la unidad TCI cuándo dar la chispa.",
       "Queda dentro del rotor, sujeto a la tapa izquierda."),
      ["rotor"], marco=MOT, sujeta="4 tornillos", grupos=("motor", "electrico"))
S = "Tapas del motor"
pieza("juntaIzq", "Empaque de la tapa izquierda", "juntaTapa", S,
      ("Lámina de fibra con la forma de la tapa.", "Sella el aceite del lado del magneto.",
       "Va entre el cárter izquierdo y su tapa."), ["carterIzq"], args=(-1,), marco=MOT, **G)
pieza("tapaMagneto", "Tapa izquierda (magneto)", "tapaMagneto", S,
      ("Cubierta de aluminio con el nombre Yamaha.",
       "Protege el magneto y los engranes de arranque del agua y el polvo.",
       "Se atornilla al cárter izquierdo sobre su empaque."),
      ["juntaIzq", "estator", "placaLoco"], marco=MOT, sujeta="8 pernos y 2 pasadores guía",
      tapa=["juntaIzq", "rotor", "estator", "engraneLoco", "ejeLoco", "placaLoco", "cadenilla"], **G)
pieza("motorArranque", "Motor de arranque", "motorArranque", "Arranque eléctrico",
      ("Motor eléctrico de 12 voltios con dos carbones.",
       "Hace girar el motor al presionar el botón de encendido.",
       "Va encima del cárter, detrás del cilindro."),
      ["carterDer"], marco=MOT, pos=(-7, 8.6, 0), sujeta="2 pernos y 1 anillo O",
      grupos=("motor", "electrico"))
S = "Transmisión"
pieza("retenSalida", "Retén del eje de salida", "reten", S,
      ("Aro de hule con labio interior.", "Evita que se fugue aceite hacia la cadena.",
       "Entra en el cárter izquierdo, detrás del piñón."),
      ["carterDer"], args=(1.8, 0.88, 0.6), marco=MOT, pos=en(SEC, -4.95), **G)
pieza("retenCambio", "Retén del eje de cambios", "reten", "Selector de cambios",
      ("Aro de hule con labio interior.", "Evita que se fugue aceite por el eje del pedal de cambios.",
       "Entra en el cárter izquierdo, alrededor del eje."),
      ["ejeCambio"], args=(1.15, 0.63, 0.45), marco=MOT, pos=en(CAMBIO, -11.0), **G)
pieza("pinon", "Piñón de salida (14 dientes)", "pinonSalida", S,
      ("Rueda dentada de 14 dientes.", "Mueve la cadena que lleva la fuerza a la rueda trasera.",
       "Va en la punta izquierda del eje secundario."),
      ["retenSalida"], marco=MOT, pos=SEC, **G)
pieza("seguroPinon", "Seguro del piñón", "seguroPinon", S,
      ("Placa de acero con dos orejas.", "Impide que el piñón se salga del eje.",
       "Se atornilla en la cara del piñón."),
      ["pinon"], marco=MOT, pos=SEC, sujeta="1 perno con brida", **G)
pieza("tapaCadena", "Tapa del piñón", "tapaCadena", "Tapas del motor",
      ("Cubierta pequeña de aluminio.", "Protege el pie del conductor y el piñón de las piedras.",
       "Se atornilla al cárter izquierdo, sobre el piñón."),
      ["seguroPinon"], marco=MOT, sujeta="2 pernos", tapa=["pinon", "seguroPinon", "retenSalida"], **G)
pieza("pedalCambio", "Pedal de cambios", "pedalCambio", "Selector de cambios",
      ("Palanca con punta de hule.", "Con el pie izquierdo se eligen las cuatro velocidades.",
       "Se fija a la punta del eje de cambios, del lado izquierdo."),
      ["retenCambio"], marco=MOT, pos=CAMBIO, sujeta="1 perno", **G)
pieza("tapon", "Tapón de drenaje de aceite", "tapon", "Tapas del motor",
      ("Tornillo grueso de cabeza hexagonal.", "Se quita para vaciar el aceite usado.",
       "Va en el punto más bajo del cárter."),
      ["carterIzq"], marco=MOT, pos=(-3, -10.4, -1.8), **G)
pieza("oringTapon", "Anillo O del tapón", "anilloO", "Tapas del motor",
      ("Aro de hule.", "Sella el tapón de drenaje.", "Va en el cuello del tapón."),
      ["carterIzq"], args=(0.95,), marco=MOT, pos=(-3, -10.3, -1.8), **G)

# ---------- Alimentacion y bujia ----------
S = "Admisión"
pieza("oringMultiple", "Anillo O del múltiple", "anilloO", S,
      ("Aro de hule resistente a la gasolina.", "Evita que entre aire falso, que haría fallar el motor.",
       "Va entre la culata y el múltiple de admisión."),
      ["culata"], args=(1.35,), marco=CIL, pos=(-7.15, 17, 0), giro=(0, 0, 90), **G)
pieza("multiple", "Múltiple de admisión", "multiple", S,
      ("Tubo corto de aluminio.", "Lleva la mezcla del carburador a la culata.",
       "Se atornilla detrás de la culata."),
      ["oringMultiple"], marco=MOT, pos=(-0.5, 0, 0), sujeta="2 pernos allen y 2 pernos con brida", **G)
pieza("carburador", "Carburador VM17", "carburador", "Carburador",
      ("Aparato con cuba, flotador, aguja y surtidores (bajas 12.5 y altas 98.8).",
       "Mezcla la gasolina con el aire en la proporción justa. El acelerador abre su cortina.",
       "Va detrás del cilindro, entre el múltiple y el filtro de aire."),
      ["multiple"], marco=MOT, pos=(-8.7, 19, 0), sujeta="2 pernos", **G)
pieza("bujia", "Bujía NGK CR6HSA", "bujia", "Cilindro",
      ("Electrodo con aislante de porcelana.",
       "Da la chispa que enciende la mezcla. Su separación correcta es de 0.6 a 0.7 mm.",
       "Se enrosca en el lado derecho de la culata."),
      ["culata"], marco=CIL, pos=(1.2, 16.4, 5.2), giro=(90, 0, 0), grupos=("motor", "electrico"))
