"""Motor: 348.36 cc, 4 tiempos, un cilindro vertical, SOHC de 2 valvulas, enfriado por aire."""
from math import cos, pi, sin

from ._moto import pieza, serie

MOT, CIL = "hMotor", "hCil"
CIG, PRIM, SEC, BAL = (0, 0), (-11.2, 2), (-16.55, -2.5), (7.2, 1.5)
LOCO, MARCHA, TAMBOR, BARRA = (-5.2, 4.8), (-7.2, 8.2), (-8.5, -6), (-12.3, -6.6)
CAMBIO, BOMBA, FILTRO = (-4.6, -7.6), (2.5, -7.8), (6.7, 4.7)
G = {"grupos": "motor", "marco": MOT}
C = {"grupos": "motor", "marco": CIL}
BOLAS = "Rodamiento de bolas: dos aros de acero con bolas pulidas entre ellos."
RETEN = "Aro de hule con un labio que abraza el eje."
ORING = "Aro de hule de sección redonda."


def en(base, z=0):
    return (base[0], base[1], z)


def rodamiento(clave, nombre, seccion, eje, r, ri, ancho, z, apoyo, medida):
    pieza(clave, nombre, "rodamiento", seccion,
          (f"{BOLAS} Medida: {medida} mm.", "Sostiene el eje y lo deja girar casi sin fricción.",
           "Entra a presión en su alojamiento del cárter."),
          [apoyo], args=(r, ri, ancho), pos=en(eje, z), **G)


# ---------- Mitad izquierda del carter ----------
pieza("carterIzq", "Cárter izquierdo", "hCarter", "Cárter",
      ("Mitad izquierda de la caja de aluminio que contiene el motor.",
       "Sostiene los ejes. Una pared separa la cámara del cigüeñal de la caja de cambios para que las piezas no batan el aceite.",
       "Es la base del motor. Se une a la mitad derecha y se atornilla al cuadro."),
      args=(-1,), sujeta="9 pernos de 6×40, 6 de 6×75 y 2 pasadores guía", **G)
rodamiento("rodCigIzq", "Rodamiento izquierdo del cigüeñal", "Cigüeñal", CIG, 3.8, 1.6, 1.75, -4.85, "carterIzq", "32×76×17.5")
rodamiento("rodBalIzq", "Rodamiento izquierdo del balanceador (6303)", "Balanceadores", BAL, 2.35, 0.85, 1.4, -5.45, "carterIzq", "17×47×14")
rodamiento("rodPrimIzq", "Rodamiento izquierdo del eje primario", "Transmisión", PRIM, 2.1, 0.85, 1.2, -5.4, "carterIzq", "17×42×12")
rodamiento("rodSecIzq", "Rodamiento izquierdo del eje secundario (6305)", "Transmisión", SEC, 3.1, 1.25, 1.7, -5.9, "carterIzq", "25×62×17")
pieza("surtidor", "Surtidor de aceite del pistón", "hSurtidor", "Lubricación",
      ("Tubo pequeño con una boquilla.", "Rocía aceite por debajo del pistón para enfriarlo.",
       "Va dentro del cárter, junto al cigüeñal."), ["carterIzq"], pos=(5.6, 5.6, -2.4), sujeta="1 perno", **G)
pieza("oringSurtidor", "Anillo O del surtidor", "anilloO", "Lubricación",
      (ORING, "Evita que se pierda presión de aceite.", "Va en la base del surtidor."),
      ["carterIzq"], args=(0.26, 0.07), pos=(5.6, 5.3, -2.4), **G)
pieza("valvulaLamina", "Válvula de láminas", "hValvulaLamina", "Lubricación",
      ("Válvula de una sola vía con una lengüeta fina de acero.",
       "Saca el aceite usado de la cámara del cigüeñal hacia la caja de cambios y así reduce la fricción.",
       "Va en la pared que separa las dos cámaras."), ["carterIzq"], pos=(-3, -8.3, 0), sujeta="2 tornillos", **G)
pieza("colador", "Colador de aceite", "hColador", "Lubricación",
      ("Malla metálica fina.", "Detiene las partículas grandes antes de que lleguen a la bomba.",
       "Va en el fondo del cárter."), ["carterIzq"], pos=(-13, -8.4, 0), **G)

# ---------- Cigueñal y balanceadores ----------
S = "Cigüeñal"
pieza("ciguenal", "Cigüeñal con biela", "hCiguenal", S,
      ("Eje de acero con dos contrapesos. La biela es asimétrica porque el cilindro está corrido 10 mm hacia adelante.",
       "Convierte el sube y baja del pistón en giro. La carrera es larga: 90.5 mm.",
       "Va en el centro del cárter, sobre dos rodamientos."), ["rodCigIzq"], **G)
S = "Balanceadores"
pieza("ejeBalanceador", "Eje del balanceador delantero", "hEjeBalanceador", S,
      ("Eje de acero con una masa descentrada.", "Gira al revés que el cigüeñal y cancela su vibración.",
       "Va delante del cigüeñal."), ["rodBalIzq", "ciguenal"], pos=en(BAL), **G)

# ---------- Caja de cambios de 5 velocidades ----------
S = "Transmisión"
pieza("ejePrimario", "Eje primario (14 dientes)", "hEjePrimario", S,
      ("Eje de entrada de la caja. El engrane de 1.ª, de 14 dientes, es parte del eje.",
       "Recibe la fuerza del embrague y la pasa a los engranes del eje secundario.",
       "Va detrás del cigüeñal. En su punta derecha lleva el contrapeso trasero y el embrague."),
      ["rodPrimIzq"], pos=en(PRIM), **G)
pieza("ejeSecundario", "Eje secundario", "hEjeSecundario", S,
      ("Eje de salida, con estrías a lo largo.", "Lleva el giro de la velocidad elegida al piñón de la cadena.",
       "Va detrás y debajo del eje primario. Su punta izquierda sale del cárter."), ["rodSecIzq"], pos=en(SEC), **G)
RELACION = {2: (19, 37, 1.947), 3: (27, 38, 1.407), 4: (30, 33, 1.100), 5: (30, 27, 0.900)}


def arandela(clave, nombre, eje, z, r, ri, apoyo, g=0.12, dibujo="arandela", uso=None):
    pieza(clave, nombre, dibujo, S,
          ("Anillo de acero de medida exacta.", uso or "Mantiene la distancia entre los engranes para que giren sin rozarse.",
           f"Va en el eje {'primario' if eje is PRIM else 'secundario'}."),
          [apoyo], args=(r, ri, g) if dibujo == "arandela" else (r, ri), pos=en(eje, z), **G)


def seguro(clave, eje, z, r, apoyo, cantidad):
    pieza(clave, f"Seguro de {round(r * 20)} mm ({clave[-1]})", "hSeguro", S,
          ("Aro elástico abierto.", "Impide que los engranes se corran a lo largo del eje.",
           f"Entra en una ranura del eje {'primario' if eje is PRIM else 'secundario'}."),
          [apoyo], args=(r,), pos=en(eje, z), tipo=clave[:-1], cantidad=cantidad, **G)


def engrane(eje, v, apoyo, cubierta):
    m, s, rel = RELACION[v] if v > 1 else (14, 43, 3.071)
    prim = eje == "primario"
    propios, otros = (m, s) if prim else (s, m)
    pieza(f"{'M' if prim else 'C'}{v}", f"Engrane de {v}.ª, eje {eje} ({propios} dientes)", "hEngraneCaja", S,
          (f"Rueda dentada de {propios} dientes.",
           f"Da la {v}.ª velocidad al trabajar con el engrane de {otros} dientes del otro eje (relación {rel:.3f}).",
           f"Va en el eje {eje}. {cubierta}"),
          [apoyo], args=(eje, v), pos=en(PRIM if prim else SEC), **G)


FIJO, LIBRE = "Gira junto con el eje.", "Gira libre hasta que otro engrane lo acopla."
CORRE = "Se desliza sobre las estrías, empujado por una horquilla."
engrane("primario", 2, "ejePrimario", FIJO)
arandela("arandelaM1", "Arandela 22×29 (1)", PRIM, -2.42, 1.45, 1.1, "M2")
pieza("bujeM5", "Buje del engrane de 5.ª", "hCasquillo", S,
      ("Casquillo de acero pulido.", "Deja que el engrane de 5.ª gire libre sobre el eje.", "Va en el eje primario, dentro del engrane."),
      ["ejePrimario"], args=(1.24, 1.11, 1.3), pos=en(PRIM, -2.15), **G)
engrane("primario", 5, "bujeM5", LIBRE)
arandela("arandelaEstM1", "Arandela estriada 22×28 (1)", PRIM, -0.86, 1.4, 1.05, "M5", dibujo="hArandelaEstriada")
seguro("seguroM1", PRIM, -0.7, 1.05, "arandelaEstM1", 2)
engrane("primario", 3, "ejePrimario", CORRE)
seguro("seguroM2", PRIM, 0.78, 1.05, "ejePrimario", 2)
arandela("arandelaEstM2", "Arandela estriada 22×28 (2)", PRIM, 0.92, 1.4, 1.05, "seguroM2", dibujo="hArandelaEstriada")
engrane("primario", 4, "ejePrimario", LIBRE)
arandela("arandelaM2", "Arandela 22×29 (2)", PRIM, 2.42, 1.45, 1.1, "M4")
arandela("arandelaM3", "Arandela 17×28", PRIM, -4.1, 1.4, 0.86, "M2")
pieza("bujeC2", "Buje del engrane de 2.ª", "hCasquillo", S,
      ("Casquillo de acero de 28 mm.", "Deja que el engrane de 2.ª gire libre.", "Va en el eje secundario, dentro del engrane."),
      ["ejeSecundario"], args=(1.52, 1.41, 1.3), pos=en(SEC, -3.75), **G)
engrane("secundario", 2, "bujeC2", LIBRE)
arandela("arandelaEstC3", "Arandela estriada 28×45", SEC, -4.05, 2.25, 1.38, "C2", dibujo="hArandelaEstriada")
arandela("arandelaEstC1", "Arandela estriada 28×34 (1)", SEC, -2.44, 1.7, 1.36, "C2", dibujo="hArandelaEstriada")
seguro("seguroC1", SEC, -2.28, 1.36, "arandelaEstC1", 2)
engrane("secundario", 5, "ejeSecundario", CORRE)
seguro("seguroC2", SEC, -0.78, 1.36, "ejeSecundario", 2)
arandela("arandelaEstC2", "Arandela estriada 28×34 (2)", SEC, -0.64, 1.7, 1.36, "seguroC2", dibujo="hArandelaEstriada")
pieza("bujeC3", "Buje estriado del engrane de 3.ª", "hCasquillo", S,
      ("Casquillo estriado de 28×11 mm.", "Gira con el eje y deja que el engrane de 3.ª gire sobre él.",
       "Va en el eje secundario."), ["ejeSecundario"], args=(1.52, 1.41, 1.1), pos=en(SEC, -0.45), **G)
engrane("secundario", 3, "bujeC3", LIBRE)
arandela("arandelaTraba", "Arandela de traba 28 mm", SEC, 0.8, 1.8, 1.36, "C3", dibujo="hArandelaEstriada",
         uso="Traba la arandela estriada para que no gire ni se salga.")
engrane("secundario", 4, "ejeSecundario", CORRE)
arandela("arandelaC1", "Arandela de empuje 20 mm (interior)", SEC, 2.5, 1.7, 1.01, "ejeSecundario")
pieza("bujeC1", "Buje del engrane de 1.ª", "hCasquillo", S,
      ("Casquillo de acero de 20×23×16.2 mm.", "Deja que el engrane de 1.ª gire libre.", "Va en la punta derecha del eje secundario."),
      ["arandelaC1"], args=(1.15, 1.01, 1.5), pos=en(SEC, 2.6), **G)
engrane("secundario", 1, "bujeC1", LIBRE)
arandela("arandelaC2", "Arandela de empuje 20 mm (exterior)", SEC, 4.0, 1.7, 1.01, "C1")
INTERIOR = ["M2", "M3", "M4", "M5", "C1", "C2", "C3", "C4", "C5", "arandelaM1", "arandelaM2", "arandelaM3", "arandelaEstM1",
            "arandelaEstM2", "seguroM1", "seguroM2", "arandelaEstC1", "arandelaEstC2", "arandelaEstC3", "seguroC1", "seguroC2",
            "arandelaTraba", "arandelaC1", "arandelaC2", "bujeM5", "bujeC1", "bujeC2", "bujeC3"]

S = "Selector de cambios"
pieza("tambor", "Tambor selector", "hTambor", S,
      ("Cilindro de acero con tres ranuras curvas.", "Al girar mueve las horquillas para meter cada velocidad.",
       "Va dentro del cárter, debajo del eje primario."), ["carterIzq"], pos=en(TAMBOR), **G)
for clave, nombre, destino, z, r, que in (
        ("horquillaIzq", "Horquilla izquierda", (-4.25, 4.1), -1.16, 2.2, "el engrane de 5.ª del eje secundario"),
        ("horquillaCen", "Horquilla central", (1.1, 8.6), 0.44, 2.2, "el engrane de 3.ª del eje primario"),
        ("horquillaDer", "Horquilla derecha", (-4.25, 4.1), 2.04, 2.2, "el engrane de 4.ª del eje secundario")):
    pieza(clave, nombre, "hHorquilla", S,
          ("Pieza de acero en forma de media luna.", f"Desliza {que} para acoplar la velocidad.",
           "Corre sobre la barra guía, con un perno metido en la ranura del tambor."),
          ["tambor", "M3", "C4", "C5"], args=(destino, z, r), pos=en(BARRA), **G)
pieza("barraGuia", "Barra guía de horquillas", "hVarilla", S,
      ("Varilla de acero pulido.", "Es el riel por donde se deslizan las tres horquillas.",
       "Atraviesa las horquillas y se apoya en las dos mitades del cárter."),
      ["horquillaIzq", "horquillaCen", "horquillaDer"], args=(8.8, 0.6), pos=en(BARRA), **G)

# ---------- Mitad derecha del carter ----------
pieza("carterDer", "Cárter derecho", "hCarter", "Cárter",
      ("Mitad derecha de la caja del motor.", "Cierra el motor y sostiene el otro extremo de todos los ejes.",
       "Se une al cárter izquierdo cuando lo de adentro ya está en su lugar."),
      ["carterIzq", "ciguenal", "ejeBalanceador", "ejePrimario", "ejeSecundario"], args=(1,),
      tapa=["ciguenal", "ejeBalanceador", "ejePrimario", "ejeSecundario", *INTERIOR, "tambor", "horquillaIzq",
            "horquillaCen", "horquillaDer", "barraGuia", "rodCigIzq", "rodBalIzq", "rodPrimIzq", "surtidor", "oringSurtidor",
            "valvulaLamina", "colador"], sujeta="los mismos 15 pernos del cárter", **G)
rodamiento("rodCigDer", "Rodamiento derecho del cigüeñal", "Cigüeñal", CIG, 4.25, 2, 2.32, 3.1, "carterDer", "40×85×23.2")
rodamiento("rodBalDer", "Rodamiento derecho del balanceador (6304)", "Balanceadores", BAL, 2.6, 1, 1.5, 3.95, "carterDer", "20×52×15")
rodamiento("rodPrimDer", "Rodamiento derecho del eje primario (62/22)", "Transmisión", PRIM, 2.5, 1.1, 1.4, 4.05, "carterDer", "22×50×14")
rodamiento("rodSecDer", "Rodamiento derecho del eje secundario (6204)", "Transmisión", SEC, 2.35, 1, 1.4, 4.15, "carterDer", "20×47×14")
rodamiento("rodTambor", "Rodamiento del tambor selector (6905)", "Selector de cambios", TAMBOR, 2.1, 1.25, 0.9, 4.5, "carterDer", "25×42×9")
pieza("seguroSec", "Seguro interior de 37 mm", "hSeguro", "Cárter",
      ("Aro elástico.", "Traba el rodamiento del eje secundario en el cárter.", "Va en una ranura del alojamiento."),
      ["rodSecDer"], args=(1.9,), pos=en(SEC, 5.58), **G)
for i, (x, y, g) in enumerate(((-14.3, 4.2, 35), (-8.2, 4.4, -40)), 1):
    pieza(f"placaRod{i}", f"Placa de retención {i}", "hPlacaRodamiento", "Transmisión",
          ("Placa pequeña de acero.", "Impide que el rodamiento del eje primario se salga.",
           "Se atornilla al cárter derecho, junto al rodamiento."),
          ["rodPrimDer"], pos=(x, y, 5.52), giro=(0, 0, g), tipo="placaRod", cantidad=2, sujeta="2 pernos", **G)
S = "Cárter"
pieza("tapaAceite", "Tapa del conducto de aceite", "hTapaAceite", S,
      ("Disco pequeño de acero.", "Cierra el conducto por donde pasa el aceite a presión.", "Va en el cárter izquierdo."),
      ["carterDer"], pos=(-13.2, 7.2, 0), sujeta="1 perno", **G)
pieza("tapon", "Tapón de drenaje de 12 mm", "hTapon", S,
      ("Perno grueso de cabeza hexagonal.", "Se quita para sacar el aceite usado en cada cambio.", "Va debajo del cárter."),
      ["arandelaTapon"], pos=(-10, -10.2, 0), **G)
pieza("arandelaTapon", "Arandela del tapón", "anilloO", S,
      ("Arandela blanda de aluminio.", "Se aplasta al apretar y evita fugas. Se cambia con el aceite.",
       "Va entre el tapón y el cárter."), ["carterDer"], args=(0.85, 0.14), pos=(-10, -10.05, 0), **G)

# ---------- Piston, cilindro y culata ----------
S = "Pistón"
pieza("piston", "Pistón de 70 mm", "hPiston", S,
      ("Cilindro de aluminio con ranuras para los anillos.", "Recibe la fuerza de la explosión y la pasa a la biela.",
       "Va unido a la punta de la biela y se mueve dentro del cilindro."), ["ciguenal", "carterDer"], pos=(-0.88, 19.525, 0), **C)
pieza("anillos", "Juego de anillos", "hAnillos", S,
      ("Dos anillos de compresión y uno de aceite.", "Sellan los gases y limpian el aceite de la pared.",
       "Van en las ranuras del pistón, con las aberturas repartidas."), ["piston"], pos=(-0.88, 19.525, 0), **C)
pieza("pasador", "Pasador del pistón", "hPasador", S,
      ("Tubo corto de acero muy duro, de 17 mm.", "Une el pistón con la biela y deja que esta se incline.",
       "Atraviesa el pistón y el ojo de la biela."), ["piston"], pos=(-0.88, 19.525, 0), **C)
serie(2, "seguroPiston", "Seguro del pasador", "seguro", S,
      ("Aro de alambre de acero abierto.", "Evita que el pasador se salga y raye el cilindro.",
       "Entra en una ranura del pistón, uno a cada lado."), ["pasador"], args=lambda i: (0.84, 0.08),
      pos=lambda i: (-0.88, 19.525, (-2.9, 2.9)[i]), **C)
S = "Cilindro"
pieza("juntaBase", "Empaque del cilindro", "hJunta", S,
      ("Lámina delgada de fibra.", "Sella el aceite entre el cárter y el cilindro.", "Va debajo del cilindro."),
      ["carterDer"], args=("base", 10.2), **C)
pieza("cilindro", "Cilindro", "hCilindro", S,
      ("Bloque de aluminio negro con nueve aletas que se ensanchan hacia arriba y camisa de hierro.",
       "Es el tubo donde sube y baja el pistón. Las aletas entregan el calor al aire.",
       "Va vertical sobre el cárter, corrido 10 mm hacia adelante."), ["juntaBase", "piston", "anillos"],
      tapa=["piston", "anillos", "pasador", "seguroPiston1", "seguroPiston2", "juntaBase"],
      sujeta="1 perno de 6×65 y 2 pasadores guía", **C)
for i, (x, z, largo) in enumerate(((-4.9, 4.7, 22.6), (4.9, 4.7, 22.6), (-4.9, -4.4, 23.75), (4.9, -4.4, 23.75)), 1):
    pieza(f"esparrago{i}", f"Espárrago de {largo * 10:g} mm ({i})", "hEsparrago", S,
          ("Varilla larga con rosca en las dos puntas.", "Aprieta juntos el cárter, el cilindro y la culata.",
           "Se enrosca en el cárter y atraviesa el cilindro."), ["cilindro"], args=(largo,), pos=(x, 27.8 - largo, z),
          tipo=f"esparrago{largo}", cantidad=2, **C)
pieza("juntaCulata", "Empaque de culata", "hJunta", S,
      ("Lámina de acero de varias capas.", "Sella la presión de la explosión.", "Va entre el cilindro y la culata."),
      ["cilindro"], args=("culata", 23), **C)
S = "Culata y válvulas"
pieza("culata", "Culata", "hCulata", S,
      ("Tapa del cilindro, con los conductos de gases y seis aletas de canto brillante.",
       "Forma la cámara donde se quema la gasolina. Un conducto de aceite enfría la zona más caliente.",
       "Se monta sobre el cilindro. La admisión queda atrás y el escape adelante."),
      ["juntaCulata", "esparrago1", "esparrago2", "esparrago3", "esparrago4"], tapa=["juntaCulata"],
      sujeta="4 tuercas de 10 mm con arandela, 2 pernos de 6×65 y 4 pasadores guía", **C)
for clave, nombre, marco, r, que in (
        ("Adm", "admisión", "hAdm", 1.66, "Abre para dejar entrar el aire y la gasolina."),
        ("Esc", "escape", "hEsc", 1.38, "Abre para dejar salir los gases quemados.")):
    V = {"grupos": "motor", "marco": marco}
    pieza(f"guiaValvula{clave}", f"Guía de válvula ({nombre})", "hGuiaValvula", S,
          ("Tubo de metal con un seguro.", "Mantiene derecha la válvula mientras sube y baja.",
           "Entra a presión en la culata."), ["culata"], tipo="guiaValvula", cantidad=2, sujeta="1 seguro", **V)
    pieza(f"valvula{clave}", f"Válvula de {nombre}", "hValvula", S,
          ("Disco de acero resistente al calor, con vástago largo.", que,
           "Entra por debajo de la culata y asoma arriba, donde lleva el resorte."), [f"guiaValvula{clave}"], args=(r,), **V)
    for parte, titulo, dibujo, definicion, uso, donde, antes in (
            ("asiento", "Asiento del resorte", "hAsientoResorte", "Arandela de acero.", "Protege la culata del roce del resorte.", "Va debajo del resorte.", "valvula"),
            ("sello", "Sello de válvula", "hSelloValvula", "Capuchón de hule con un resorte fino.",
             "Impide que el aceite baje por el vástago y se queme.", "Se encaja en la guía.", "asiento"),
            ("resorte", "Resorte de válvula", "hResorteValvula", "Resorte de acero de alta resistencia.",
             "Cierra la válvula apenas la leva la suelta.", "Rodea el vástago.", "sello"),
            ("platillo", "Platillo de válvula", "hPlatillo", "Disco con un agujero cónico.",
             "Sujeta el resorte comprimido contra la válvula.", "Va encima del resorte.", "resorte")):
        pieza(f"{parte}{clave}", f"{titulo} ({nombre})", dibujo, S, (definicion, uso, donde), [f"{antes}{clave}"],
              tipo=f"{parte}Valvula", cantidad=2, **V)
    for n, lado in ((1, 1), (2, -1)):
        pieza(f"cuna{clave}{n}", f"Seguro de válvula {n} ({nombre})", "hCuna", S,
              ("Media luna cónica de acero, muy pequeña.", "Traba el platillo al vástago. Trabajan en pareja.",
               "Entra en la ranura del vástago."), [f"platillo{clave}"], args=(lado,), tipo=f"cuna{lado}", cantidad=4, **V)

S = "Distribución"
pieza("engraneCig", "Engrane de distribución (17 dientes)", "hEngrane", S,
      ("Rueda dentada pequeña.", "Mueve la cadena de distribución. Tiene la mitad de dientes que el del árbol de levas.",
       "Va en la punta izquierda del cigüeñal."), ["carterDer"], args=(17, 2.12, -6.8, -6.2, 1.31), **G)
pieza("guiaCadena", "Guía de la cadena", "hGuiaCadena", S,
      ("Riel de plástico duro con respaldo de acero.", "Evita que la cadena vibre.",
       "Va fija en el túnel, del lado del escape."), ["culata"], args=(1,), marco=MOT, grupos="motor")
pieza("tensora", "Guía tensora de la cadena", "hGuiaCadena", S,
      ("Riel articulado en su base.", "El tensor la empuja para mantener la cadena estirada.",
       "Va en el túnel, del lado de la admisión."), ["culata"], args=(-1,), marco=MOT, grupos="motor")
pieza("placaTensora", "Placa de la guía tensora", "hPlacaTensor", S,
      ("Placa pequeña de acero.", "Sujeta la base de la guía tensora.", "Se atornilla al cárter, sobre la bisagra."),
      ["tensora"], pos=(-2.5, 5.2, 0), sujeta="1 perno de 6×16", **G)
pieza("soporteLevas", "Soporte del árbol de levas", "hSoporteLevas", S,
      ("Pieza de aluminio con dos apoyos.", "Sostiene el árbol de levas y los ejes de los balancines.",
       "Se atornilla dentro de la culata."), ["culata"], sujeta="las 4 tuercas de la culata y 2 espárragos de 8×25", **C)
pieza("arbolLevas", "Árbol de levas", "hArbolLevas", S,
      ("Eje con dos lóbulos y un rodamiento.", "Abre las válvulas en el momento exacto. Gira a la mitad de vueltas que el cigüeñal.",
       "Va acostado en su soporte, entre las dos válvulas."), ["soporteLevas"], pos=(0, 31.6, 0), **C)
pieza("engraneLevas", "Engrane del árbol de levas (34 dientes)", "hEngraneLevas", S,
      ("Rueda dentada con marcas de sincronización.", "Recibe el giro de la cadena y mueve el árbol de levas.",
       "Se atornilla en la punta izquierda del árbol."), ["arbolLevas"], pos=(0, 31.6, 0), sujeta="2 pernos especiales de 6 mm", **C)
pieza("cadenilla", "Cadena de distribución", "hCadenilla", S,
      ("Cadena fina de acero, bañada en aceite.", "Sincroniza las válvulas con el pistón.",
       "Pasa por el túnel del lado izquierdo del cilindro."), ["engraneLevas", "engraneCig"], **G)
pieza("juntaTensor", "Empaque del tensor", "hJuntaTensor", S,
      ("Lámina de fibra.", "Sella el aceite en la base del tensor.", "Va entre el tensor y el cilindro."), ["cilindro"], **C)
pieza("tensor", "Tensor automático", "hTensor", S,
      ("Émbolo con resorte y trinquete.", "Compensa el desgaste de la cadena sin necesidad de ajustes.",
       "Se atornilla detrás del cilindro y empuja la guía tensora."), ["juntaTensor", "tensora"], tapa=["juntaTensor"],
      sujeta="2 pernos de 6×22, 1 tornillo y 1 anillo O", **C)
for clave, nombre, s in (("Adm", "admisión", -1), ("Esc", "escape", 1)):
    pieza(f"balancin{clave}", f"Balancín de {nombre}", "hBalancin", S,
          ("Palanca de acero con un rodillo.", f"La leva levanta el rodillo y la otra punta empuja la válvula de {nombre}.",
           "Va montado en su eje, junto al árbol de levas."), ["arbolLevas", f"cuna{clave}1", f"cuna{clave}2"], args=(s,), cantidad=2, **C)
    pieza(f"ejeBalancin{clave}", f"Eje del balancín de {nombre}", "hEjeBalancin", S,
          ("Varilla de acero pulido.", "Es el punto fijo donde gira el balancín.", "Atraviesa el soporte de levas y el balancín."),
          [f"balancin{clave}"], args=(s,), cantidad=2, **C)
    pieza(f"ajustador{clave}", f"Tornillo de ajuste ({nombre})", "hAjustador", S,
          ("Tornillo fino con contratuerca.", "Regula la holgura entre el balancín y la válvula.",
           "Va en la punta del balancín."), [f"balancin{clave}"], args=(s,), cantidad=2, sujeta="1 tuerca", **C)
S = "Culata y válvulas"
pieza("sensorTemp", "Sensor de temperatura del aceite", "hSensorTemp", "Eléctrico",
      ("Sensor de rosca con conector.", "Dice a la computadora qué tan caliente está el motor, para dosificar la gasolina.",
       "Se enrosca en la culata."), ["culata"], grupos=("motor", "electrico"), marco=CIL, pos=(-5.2, 28.6, 6.9), giro=(80, 0, 0),
      sujeta="1 arandela de sello")
pieza("bujia", "Bujía NGK MR6K-9", "bujia", "Eléctrico",
      ("Electrodo de metal con aislante de porcelana.", "Produce la chispa que enciende la mezcla.",
       "Se enrosca en el lado derecho de la culata."), ["culata"], grupos=("motor", "electrico"), marco=CIL,
      pos=(0, 24.4, 3.7), giro=(46, 0, 0))
pieza("juntaTapa", "Empaque de la tapa de culata", "hJunta", S,
      ("Aro de hule con la forma de la tapa.", "Evita fugas de aceite en lo más alto del motor.", "Va entre la culata y su tapa."),
      ["culata"], args=("tapa", 31), **C)
LADOS = ("Adm", "Esc")
pieza("tapaCulata", "Tapa de culata", "hTapaCulata", S,
      ("Cubierta de aluminio negra.", "Cierra la parte alta del motor y guarda el aceite.", "Se atornilla encima de la culata."),
      ["juntaTapa", "engraneLevas", "ejeBalancinAdm", "ejeBalancinEsc"],
      tapa=["soporteLevas", "arbolLevas", "engraneLevas", "cadenilla", "guiaCadena", "tensora", "juntaTapa"]
      + [f"{p}{c}" for c in LADOS for p in ("guiaValvula", "valvula", "asiento", "sello", "resorte", "platillo", "balancin",
                                            "ejeBalancin", "ajustador")]
      + [f"cuna{c}{n}" for c in LADOS for n in (1, 2)], sujeta="4 pernos con goma y 1 pasador guía", **C)

# ---------- Lado derecho ----------
S = "Bomba de aceite"
pieza("rotores", "Rotores de la bomba", "hRotores", S,
      ("Dos ruedas de lóbulos, una dentro de otra.", "Al girar aspiran el aceite y lo empujan a presión.",
       "Van en su hueco del cárter derecho."), ["carterDer", "colador"], pos=en(BOMBA), **G)
pieza("ejeBomba", "Eje de la bomba", "hEjeBomba", S,
      ("Eje delgado de acero.", "Hace girar los rotores.", "Atraviesa los rotores y su tapa."), ["rotores"], pos=en(BOMBA), **G)
pieza("tapaBomba", "Tapa de la bomba", "hTapaBomba", S,
      ("Placa de aluminio.", "Cierra la bomba para que haga presión.", "Se atornilla sobre los rotores."),
      ["ejeBomba"], pos=en(BOMBA), tapa=["rotores"], sujeta="3 pernos de 6×25 y 2 pasadores guía", **G)
pieza("retenBomba", "Retén de la bomba", "reten", S,
      (RETEN, "Evita que se pierda presión por el eje.", "Va sobre el eje, en la tapa de la bomba."),
      ["tapaBomba"], args=(0.72, 0.4, 0.4), pos=en(BOMBA, 6.85), sujeta="1 seguro de 24 mm", **G)
S = "Balanceadores"
pieza("engraneCigBal", "Engrane del contrapeso trasero (58 dientes)", "hEngrane", S,
      ("Rueda dentada de 58 dientes.", "Mueve el contrapeso trasero a la misma velocidad que el cigüeñal, en sentido contrario.",
       "Va en el lado derecho del cigüeñal."), ["carterDer", "rodCigDer"], args=(58, 1.96, 5.65, 6.35, 1.61, 6), **G)
pieza("agujasContrapeso", "Rodamiento de agujas del contrapeso", "hAgujas", S,
      ("Jaula con rodillos finos, 28×33×16.8 mm.", "Deja que el contrapeso gire a otra velocidad que el eje primario.",
       "Va sobre el eje primario, dentro del contrapeso."), ["carterDer", "rodPrimDer"], args=(1.4, 1.65, 1.4), pos=en(PRIM, 6.25),
      tipo="agujas28", cantidad=2, **G)
pieza("contrapesoTras", "Contrapeso trasero (58 dientes)", "hContrapesoTrasero", S,
      ("Rueda dentada con una masa a un lado.",
       "Cancela la vibración que el balanceador delantero no puede quitar solo. Es una solución propia de este motor.",
       "Gira sobre el eje primario, detrás del embrague."), ["agujasContrapeso", "engraneCigBal"], pos=en(PRIM), **G)
pieza("chavetaPrim", "Chaveta del cigüeñal (25×18)", "hChaveta", "Cigüeñal",
      ("Media luna de acero.", "Traba el engrane primario al cigüeñal.", "Entra en una ranura del cigüeñal."),
      ["carterDer"], args=(1.8,), pos=(0, 1.15, 7.9), **G)
pieza("engranePrimario", "Engrane primario (42 dientes)", "hEngrane", "Cigüeñal",
      ("Rueda dentada de 42 dientes.", "Pasa la fuerza del cigüeñal al embrague y reduce la velocidad 2.095 veces.",
       "Va en la punta derecha del cigüeñal."), ["chavetaPrim", "engraneCigBal"], args=(42, 1.75, 7.2, 8.6, 1.12, 5),
      tapa=["chavetaPrim"], **G)
arandelas = (("arandelaCig1", "Arandela del engrane primario (22 mm)", 1.9, 1.12, 0.2, 6.75, "engraneCigBal"),
             ("arandelaCig2", "Arandela de la tuerca (16 mm)", 1.5, 0.82, 0.25, 8.75, "engranePrimario"))
for clave, nombre, r, ri, g, z, apoyo in arandelas:
    pieza(clave, nombre, "arandela", "Cigüeñal", ("Anillo plano de acero.", "Reparte la presión de la tuerca.",
          "Va en la punta derecha del cigüeñal."), [apoyo], args=(r, ri, g), pos=(0, 0, z), **G)
pieza("tuercaPrim", "Tuerca del cigüeñal (16 mm)", "hTuerca", "Cigüeñal",
      ("Tuerca de seguridad.", "Aprieta el engrane primario.", "Va en la punta derecha del cigüeñal."),
      ["arandelaCig2"], args=(1.4, 0.8, 0.9), pos=(0, 0, 9.05), **G)
pieza("chavetaBal", "Chaveta del balanceador (4 mm)", "hChaveta", S,
      ("Media luna pequeña de acero.", "Fija la posición exacta del engrane.", "Entra en la punta derecha del eje del balanceador."),
      ["carterDer"], args=(1.3,), pos=en((7.2, 2.25), 7.9), **G)
pieza("engraneBal", "Engrane del balanceador delantero (42 dientes)", "hEngrane", S,
      ("Rueda dentada de 42 dientes.", "Trabaja con el engrane primario y hace girar el balanceador delantero.",
       "Va en la punta derecha de su eje."), ["chavetaBal", "engranePrimario"], args=(42, 1.75, 7.2, 8.4, 0.72, 5), pos=en(BAL),
      tapa=["chavetaBal"], **G)
pieza("pesoBal", "Contrapeso delantero", "hPesoDelantero", S,
      ("Media luna pesada de acero.", "Aporta la masa que cancela la vibración del pistón.",
       "Va en la punta izquierda del eje del balanceador."), ["carterDer"], pos=en(BAL), **G)
for i, (z, apoyo) in enumerate(((8.5, "engraneBal"), (-7.65, "pesoBal")), 1):
    pieza(f"arandelaBal{i}", f"Arandela del balanceador {i}", "arandela", S,
          ("Anillo plano de 14.2×24 mm.", "Reparte la presión de la tuerca.", "Va en una punta del eje."), [apoyo],
          args=(1.2, 0.71, 0.2), pos=en(BAL, z), tipo="arandelaBal", cantidad=2, **G)
    pieza(f"tuercaBal{i}", f"Tuerca del balanceador {i}", "hTuerca", S,
          ("Tuerca hexagonal de 14 mm.", "Aprieta la pieza contra el eje.", "Va en una punta del eje."), [f"arandelaBal{i}"],
          args=(1.2, 0.7, 0.75), pos=en(BAL, 8.72 if i == 1 else -8.45), tipo="tuercaBal", cantidad=2, **G)

S = "Embrague"
pieza("arandelaEmb1", "Arandela 20×40", "arandela", S,
      ("Arandela gruesa de acero.", "Separa el contrapeso de la campana.", "Va en el eje primario."),
      ["contrapesoTras"], args=(2, 1.11, 0.12), pos=en(PRIM, 7.0), **G)
pieza("guiaCampana", "Guía de la campana", "hCasquillo", S,
      ("Casquillo de acero pulido.", "Es la pista donde gira la campana.", "Va en el eje primario."),
      ["arandelaEmb1"], args=(1.4, 1.11, 1.7), pos=en(PRIM, 7.15), **G)
pieza("agujasCampana", "Rodamiento de agujas de la campana", "hAgujas", S,
      ("Jaula con rodillos finos, 28×33×16.8 mm.", "Deja girar la campana sin fricción cuando el embrague está suelto.",
       "Va sobre la guía, dentro de la campana."), ["guiaCampana"], args=(1.4, 1.65, 1.6), pos=en(PRIM, 8), tipo="agujas28", cantidad=2, **G)
pieza("campana", "Campana del embrague (88 dientes)", "hCampana", S,
      ("Tambor con corona de 88 dientes y resortes amortiguadores.", "Gira siempre con el motor y arrastra los discos de fricción.",
       "Va engranada con el engrane primario."), ["agujasCampana", "engranePrimario"], pos=en(PRIM), **G)
pieza("arandelaEmb2", "Arandela de empuje 22×40", "arandela", S,
      ("Arandela gruesa de acero.", "Separa la campana de la maza.", "Va en el eje primario."),
      ["campana"], args=(2, 1.11, 0.14), pos=en(PRIM, 8.83), **G)
pieza("maza", "Maza del embrague", "hMaza", S,
      ("Cubo de aluminio con estrías y rampas.",
       "Recibe la fuerza de los discos. Sus rampas aprietan al acelerar y sueltan un poco al reducir, para que la rueda no patine.",
       "Se fija al eje primario, dentro de la campana."), ["arandelaEmb2"], pos=en(PRIM), **G)
pieza("asientoMuelle", "Asiento del aro elástico", "arandela", S,
      ("Aro plano de acero.", "Da apoyo al aro elástico.", "Va en el fondo de la maza."), ["maza"], args=(5.05, 4.78, 0.06), pos=en(PRIM, 9.31), **G)
pieza("aroMuelle", "Aro elástico antivibración", "hAroMuelle", S,
      ("Aro de acero en forma de cono.", "Hace que el embrague acople suave, sin tirones.", "Va antes del primer disco."),
      ["asientoMuelle"], args=(5.05, 4.78, 0.05), pos=en(PRIM, 9.38), **G)
pieza("discos", "Juego de discos del embrague", "hDiscos", S,
      ("Discos forrados de fricción, alternados con discos lisos de acero.",
       "Apretados transmiten la fuerza; sueltos la cortan. Trabajan bañados en aceite.",
       "Van entre la campana y la maza. El catálogo los vende como un solo juego."), ["aroMuelle"], pos=en(PRIM), **G)
pieza("arandelaEmb3", "Arandela 18×32", "arandela", S,
      ("Arandela de acero.", "Reparte la presión de la tuerca.", "Va sobre la maza."), ["maza"], args=(1.6, 0.92, 0.2), pos=en(PRIM, 12.32), **G)
pieza("tuercaEmb", "Tuerca del embrague (18 mm)", "hTuerca", S,
      ("Tuerca de seguridad.", "Fija la maza al eje primario.", "Va en la punta del eje primario."),
      ["arandelaEmb3"], args=(1.5, 0.9, 0.7), pos=en(PRIM, 12.52), **G)
pieza("platoPresion", "Plato de presión", "hPlatoPresion", S,
      ("Tapa de aluminio.", "Aprieta todos los discos entre sí.", "Cierra el paquete de discos."),
      ["discos", "tuercaEmb"], pos=en(PRIM), tapa=["discos", "arandelaEmb3", "tuercaEmb"], **G)


def torre(i, z):
    a = i / 3 * 2 * pi + 0.5
    return (round(PRIM[0] + 3 * cos(a), 3), round(PRIM[1] + 3 * sin(a), 3), z)


serie(3, "asientoResEmb", "Asiento de resorte", "hAsientoMuelle", S,
      ("Copa pequeña de acero.", "Centra el resorte del embrague.", "Va en el hueco de cada resorte."),
      ["platoPresion"], pos=lambda i: torre(i, 11.05), **G)
serie(3, "resorteEmb", "Resorte del embrague", "hResorteEmbrague", S,
      ("Resorte de compresión.", "Mantiene los discos apretados mientras no se jala la palanca.",
       "Va en cada torre de la maza."), ["platoPresion"], pos=lambda i: torre(i, 11.2), **G)
pieza("piezaUnion", "Pieza de unión del embrague", "hPiezaUnion", S,
      ("Tope pequeño de acero.", "Recibe el empuje de la varilla.", "Va en el centro de la placa de ajuste."),
      ["platoPresion"], pos=en(PRIM, 13.2), **G)
pieza("placaAjuste", "Placa de los resortes", "hPlacaAjuste", S,
      ("Placa de acero de tres brazos.", "Sujeta los tres resortes contra el plato de presión.", "Se atornilla en las torres de la maza."),
      ["resorteEmb1", "resorteEmb2", "resorteEmb3", "piezaUnion"], pos=en(PRIM, 13.15), sujeta="3 pernos de 6×25", **G)
pieza("varillaEmb", "Varilla de empuje", "hVarilla", S,
      ("Varilla corta de acero.", "Empuja el plato de presión para soltar el embrague.",
       "Va entre la leva y la pieza de unión."), ["piezaUnion"], args=(1.4, 0.35), pos=en(PRIM, 13.5), **G)
S = "Selector de cambios"
serie(2, "rodillo", "Rodillo del tambor", "hVarilla", S,
      ("Rodillo de acero de 3×8.5 mm.", "Traba la estrella en la posición correcta sobre el tambor.",
       "Va entre el tambor y la estrella."), ["tambor", "carterDer"], args=lambda i: (0.85, 0.15),
      pos=lambda i: en((TAMBOR[0] + (0.75, -0.75)[i], TAMBOR[1]), 5.75), **G)
pieza("estrella", "Estrella del selector", "hEstrella", S,
      ("Placa con seis puntas y pasadores.", "Convierte cada pisada del pedal en un paso del tambor.",
       "Se atornilla en la punta derecha del tambor."), ["rodillo1", "rodillo2", "rodTambor"], pos=en(TAMBOR), **G)
pieza("pernoEstrella", "Perno de la estrella (6×20)", "hPerno", S,
      ("Perno hexagonal.", "Fija la estrella al tambor.", "Va en el centro de la estrella."), ["estrella"], args=(1.6, 0.3), pos=en(TAMBOR, 5.5), **G)
TOPE = (-12.4, -4.2)
pieza("pivoteTope", "Pivote del tope", "hPerno", S,
      ("Perno con un hombro liso.", "Es la bisagra de la palanca de tope.", "Se enrosca en el cárter derecho."),
      ["tope"], args=(1.4, 0.38), pos=en(TOPE, 5.6), **G)
pieza("tope", "Palanca de tope", "hTope", S,
      ("Brazo con un rodillo.", "Mantiene cada velocidad en su sitio; es el «clic» que se siente al cambiar.",
       "Apoya su rodillo en la estrella."), ["estrella"], pos=en(TOPE), giro=(0, 0, -115), **G)
pieza("arandelaTope", "Arandela del tope", "arandela", S,
      ("Arandela de acero.", "Da holgura a la palanca de tope.", "Va detrás de la palanca."), ["estrella"], args=(0.8, 0.4, 0.1), pos=en(TOPE, 5.54), **G)
pieza("resorteTope", "Resorte del tope", "hResorte", S,
      ("Resorte pequeño de acero.", "Empuja la palanca contra la estrella.", "Va en el pivote del tope."),
      ["pivoteTope"], args=(0.62, 0.5, 3, 0.09), pos=en(TOPE, 5.98), **G)
pieza("ejeCambio", "Eje de cambios", "hEjeCambio", S,
      ("Eje largo con un brazo de gancho.", "Lleva el movimiento del pedal hasta la estrella.",
       "Cruza el cárter por abajo y sale por el lado izquierdo."), ["estrella"], pos=en(CAMBIO), **G)
pieza("resorteCambio", "Resorte de retorno", "hResorteRetorno", S,
      ("Resorte con dos patas.", "Regresa el pedal al centro después de cada cambio.", "Va en el eje de cambios."),
      ["ejeCambio"], pos=en(CAMBIO, 7), **G)
pieza("pasadorCambio", "Pasador del resorte de retorno", "hPerno", S,
      ("Perno fijo de acero.", "Es el punto donde se apoyan las patas del resorte.", "Se enrosca en el cárter."),
      ["ejeCambio"], args=(1.6, 0.3), pos=(-7, -7.4, 6.1), **G)
for clave, nombre, dibujo, args, z, apoyo in (
        ("arandelaCambio", "Arandela de 14 mm del eje de cambios", "arandela", (1.1, 0.72, 0.1), -5.72, "ejeCambio"),
        ("seguroCambio", "Seguro de 14 mm del eje de cambios", "hSeguro", (0.68,), -5.95, "arandelaCambio")):
    pieza(clave, nombre, dibujo, S, ("Anillo de acero.", "Impide que el eje se corra a lo largo.",
          "Va en el lado izquierdo del eje de cambios."), [apoyo], args=args, pos=en(CAMBIO, z), **G)

S = "Tapas del motor"
pieza("palancaEmb", "Leva del embrague", "hLevaEmbrague", "Embrague",
      ("Eje vertical con un brazo.", "El cable la jala; al girar empuja la varilla que separa los discos.",
       "Va en la tapa derecha. El brazo queda por fuera, arriba."), ["varillaEmb"], pos=(-11.2, 1, 13.6), giro=(0, 0, 0), **G)
serie(2, "agujasLeva", "Rodamiento de agujas de la leva", "hAgujas", "Embrague",
      ("Jaula con rodillos finos, 12×16×10 mm.", "Hace suave el movimiento de la leva.", "Van en el eje de la leva."),
      ["palancaEmb"], args=lambda i: (0.6, 0.8, 1), pos=lambda i: (-11.2, (4.6, 8.4)[i], 13.6), giro=lambda i: (90, 0, 0), **G)
pieza("retenLeva", "Retén de la leva", "reten", "Embrague",
      (RETEN, "Impide que salga aceite por la leva.", "Va arriba, donde la leva sale de la tapa."),
      ["palancaEmb"], args=(0.9, 0.6, 0.4), pos=(-11.2, 13.4, 13.6), giro=(-90, 0, 0), **G)
pieza("juntaDer", "Empaque de la tapa derecha", "hJuntaTapa", S,
      ("Lámina de fibra con la forma de la tapa.", "Sella el aceite del lado del embrague.", "Va entre el cárter y la tapa derecha."),
      ["carterDer"], args=(1,), **G)
pieza("tapaDer", "Tapa derecha del motor", "hTapaDerecha", S,
      ("Cubierta negra de aluminio.", "Encierra el embrague, la bomba y los engranes en aceite.", "Se atornilla al cárter derecho."),
      ["juntaDer", "placaAjuste", "varillaEmb", "tapaBomba", "tuercaPrim"], sujeta="15 pernos de 6×35, 2 de 6×25 y 2 pasadores guía",
      tapa=["juntaDer", "retenBomba", "tapaBomba", "engraneCigBal", "contrapesoTras", "engranePrimario", "tuercaPrim", "engraneBal",
            "campana", "maza", "platoPresion", "placaAjuste", "varillaEmb", "estrella", "tope", "ejeCambio", "resorteCambio",
            "rodCigDer", "rodBalDer", "rodPrimDer", "rodSecDer", "rodTambor", "agujasLeva1", "retenLeva"], **G)
pieza("resortePalanca", "Resorte de la leva", "hResortePalanca", "Embrague",
      ("Resorte de torsión.", "Regresa la leva cuando se suelta la palanca.", "Va arriba de la leva, por fuera."),
      ["tapaDer"], pos=(-11.2, 14.9, 13.6), **G)
pieza("soporteCable", "Soporte del cable del embrague", "hSoporteCable", "Embrague",
      ("Escuadra de acero.", "Sostiene la funda del cable.", "Se atornilla arriba de la tapa derecha."),
      ["tapaDer"], pos=(-9.4, 13.4, 6.6), sujeta="1 perno", **G)
S = "Filtro de aceite"
pieza("resorteFiltro", "Resorte del filtro", "hResorte", S,
      ("Resorte de compresión.", "Presiona el filtro contra su asiento.", "Va detrás del filtro."), ["tapaDer"],
      args=(1.2, 1.1, 3, 0.13), pos=en(FILTRO, 9.6), **G)
pieza("filtro", "Filtro de aceite", "hFiltroAceite", S,
      ("Cartucho de papel plegado.", "Atrapa las partículas finas del aceite. Se cambia en el servicio.",
       "Entra en la tapa derecha, abajo."), ["resorteFiltro"], pos=en(FILTRO, 12.6), **G)
pieza("oringFiltro", "Anillo O de la tapa del filtro (51 mm)", "anilloO", S, (ORING, "Evita fugas de aceite.", "Va en la tapa del filtro."),
      ["tapaDer"], args=(2.65, 0.12), pos=en(FILTRO, 14.55), giro=(90, 0, 0), **G)
pieza("tapaFiltro", "Tapa del filtro de aceite", "hTapaFiltro", S,
      ("Tapa redonda negra.", "Cierra el filtro y permite cambiarlo.", "Se atornilla en la tapa derecha."),
      ["filtro", "oringFiltro"], pos=en(FILTRO, 14.6), tapa=["filtro", "resorteFiltro", "oringFiltro"], sujeta="2 pernos", **G)
pieza("oringMedidor", "Anillo O del medidor (18 mm)", "anilloO", "Lubricación", (ORING, "Sella la entrada de aceite.", "Va en el cuello del medidor."),
      ["tapaDer"], args=(1.0, 0.15), pos=(-1.6, -7.2, 14.4), giro=(90, 0, 0), **G)
pieza("medidor", "Tapón con medidor de aceite", "medidorAceite", "Lubricación",
      ("Tapón de plástico con una varilla marcada.", "Por ahí se echa el aceite y se revisa su nivel.", "Se enrosca en la tapa derecha."),
      ["oringMedidor"], pos=(-1.6, -7.2, 14.5), **G)


def cromada(lado, s, eje):
    """Tapa redonda cromada con sus gomas, collarines y emblema."""
    nombre = "derecha" if s > 0 else "izquierda"
    c, tapa = "D" if s > 0 else "I", "tapaDer" if s > 0 else "tapaIzq"

    def pos(i, z):
        a = pi / 2 + i * 2 * pi / 3
        return (round(eje[0] + 5.7 * cos(a), 3), round(eje[1] + 5.7 * sin(a), 3), s * z)
    serie(3, f"gomaCromada{c}", f"Goma de la tapa {nombre}", "hTaponGoma", S,
          ("Aro de hule.", "Aísla la tapa de la vibración.", "Va entre la tapa del motor y la tapa cromada."),
          [tapa], pos=lambda i: pos(i, 15.05 if s > 0 else 15.55), **G)
    serie(3, f"collarCromada{c}", f"Collarín de la tapa {nombre}", "hCasquillo", S,
          ("Tubo corto de acero.", "Evita que el perno aplaste la goma.", "Va dentro de cada goma."),
          [f"gomaCromada{c}1"], args=lambda i: (0.41, 0.3, 0.5), pos=lambda i: pos(i, 15.05 if s > 0 else 15.55), **G)
    pieza(f"cromada{c}", f"Tapa cromada {nombre}", "hTapaCromada", S,
          ("Disco cromado y pulido.", "Adorna el motor y ayuda a reducir su ruido.",
           f"Va sobre la tapa {nombre} del motor."), [f"gomaCromada{c}{i}" for i in (1, 2, 3)], args=(s,), pos=en(eje, s * 15.2),
          tapa=[f"{p}{c}{i}" for p in ("gomaCromada", "collarCromada") for i in (1, 2, 3)], sujeta="3 pernos especiales de 6×14", **G)
    pieza(f"emblemaTapa{c}", f"Emblema Honda del motor ({nombre})", "hEmblemaTapa", S,
          ("Rótulo de metal con la marca.", "Identifica al fabricante.", "Va en el centro de la tapa cromada."),
          [f"cromada{c}"], args=(s,), pos=en(eje, s * 17.12), cantidad=2, **G)


S = "Tapas del motor"
cromada("derecha", 1, PRIM)

# ---------- Lado izquierdo ----------
S = "Selector de cambios"
pieza("resorteContacto", "Resorte del contacto", "hResorte", S,
      ("Resorte muy pequeño.", "Empuja el contacto contra el interruptor.", "Va en la punta izquierda del tambor."),
      ["tambor", "carterDer"], args=(0.18, 0.7, 5, 0.04), pos=en(TAMBOR, -4.2), **G)
pieza("tapaContacto", "Contacto del selector", "hVarilla", S,
      ("Capuchón pequeño de metal.", "Cierra el circuito de la velocidad que está puesta.", "Va sobre su resorte, en el tambor."),
      ["resorteContacto"], args=(0.4, 0.22), pos=en(TAMBOR, -5.1), **G)
pieza("contactoCambios", "Interruptor de velocidades", "hContactoCambios", "Eléctrico",
      ("Disco de plástico con seis contactos.", "Dice al tablero qué velocidad está puesta y cuándo está en neutro.",
       "Va en el cárter izquierdo, frente al tambor."), ["carterIzq"], grupos=("motor", "electrico"), marco=MOT,
      pos=en(TAMBOR, -5.9), sujeta="1 perno y 1 anillo O")
S = "Transmisión"
pieza("retenSec", "Retén del eje secundario (25×36)", "reten", S, (RETEN, "Impide que el aceite salga por el eje.",
      "Va en el cárter izquierdo, detrás del piñón."), ["carterDer", "rodSecIzq"], args=(1.8, 1.27, 0.5), pos=en(SEC, -6.45), **G)
pieza("bujePinon", "Collarín estriado de 25 mm", "hCasquillo", S,
      ("Casquillo con estrías.", "Da la separación exacta del piñón.", "Va en el eje secundario, antes del piñón."),
      ["retenSec"], args=(1.6, 1.3, 1.9), pos=en(SEC, -8.5), **G)
pieza("pinon", "Piñón de salida (14 dientes)", "hPinon", S,
      ("Rueda dentada de 14 dientes con goma silenciadora.", "Mueve la cadena que lleva la fuerza a la rueda trasera.",
       "Va en la punta izquierda del eje secundario."), ["bujePinon"], grupos=("motor", "trasera"), marco=MOT, pos=en(SEC))
pieza("placaPinon", "Placa de fijación del piñón", "hPlacaPinon", S,
      ("Placa de acero con dos agujeros.", "Impide que el piñón se salga del eje.", "Se atornilla frente al piñón."),
      ["pinon"], grupos=("motor", "trasera"), marco=MOT, pos=en(SEC), sujeta="2 pernos de 6×12")
S = "Arranque eléctrico"
pieza("arandelaArr", "Arandela de 35 mm", "arandela", S,
      ("Arandela de acero.", "Separa la rueda de arranque del engrane de distribución.", "Va en el cigüeñal, lado izquierdo."),
      ["engraneCig"], args=(2.4, 1.56, 0.12), pos=(0, 0, -7.35), **G)
pieza("agujasArr", "Rodamiento de agujas de arranque", "hAgujas", S,
      ("Jaula con rodillos finos, 35×42×20 mm.", "Deja que la rueda de arranque se quede quieta cuando el motor ya encendió.",
       "Va en el cigüeñal, dentro de la rueda de arranque."), ["arandelaArr"], args=(1.75, 2.1, 1.3), pos=(0, 0, -8.1), **G)
pieza("ruedaArranque", "Rueda de arranque (79 dientes)", "hEngrane", S,
      ("Corona dentada grande.", "Recibe la fuerza del motor de arranque y hace girar el cigüeñal.",
       "Va del lado izquierdo, detrás del volante."), ["agujasArr"], args=(79, 1.5, -8.5, -7.7, 2.11, 7), **G)
pieza("engraneDoble", "Engrane reductor (15 y 62 dientes)", "hEngraneDoble", S,
      ("Dos ruedas dentadas en una sola pieza.", "Reduce la velocidad del motor de arranque y multiplica su fuerza.",
       "Va entre el motor de arranque y la rueda de arranque."), ["ruedaArranque"], pos=en(LOCO), **G)
pieza("ejeDoble", "Eje del engrane reductor", "hVarilla", S,
      ("Perno liso de acero.", "Sostiene el engrane reductor.", "Entra en el cárter y atraviesa el engrane."),
      ["engraneDoble"], args=(5.6, 0.5), pos=en(LOCO, -8), **G)
pieza("embragueArr", "Embrague de arranque", "hEmbragueArranque", S,
      ("Aro con rodillos que traban en un solo sentido.", "Une el arranque al cigüeñal y se suelta solo cuando la moto enciende.",
       "Se atornilla en la cara interior del volante."), ["ruedaArranque"], sujeta="6 pernos allen de 8×20", **G)
S = "Generador"
pieza("volante", "Volante con imanes", "hVolante", S,
      ("Campana de acero con imanes por dentro y dientes por fuera.",
       "Genera electricidad al girar, da impulso al motor y marca su posición para el sensor.",
       "Va en la punta izquierda del cigüeñal."), ["embragueArr"], tapa=["embragueArr", "ruedaArranque"], grupos=("motor", "electrico"), marco=MOT)
pieza("arandelaVol", "Arandela del volante", "arandela", S,
      ("Arandela gruesa de 12.5×30×5 mm.", "Reparte la fuerza del perno.", "Va en el centro del volante."),
      ["volante"], args=(1.5, 0.62, 0.5), pos=(0, 0, -12.55), **G)
pieza("pernoVol", "Perno del volante (12×55)", "hPerno", S,
      ("Perno grueso con brida.", "Aprieta el volante contra el cigüeñal.", "Va en el centro del volante."),
      ["arandelaVol"], args=(3, 0.6), pos=(0, 0, -11.05), giro=(0, 180, 0), **G)
pieza("estator", "Estator", "hEstator", S,
      ("Doce bobinas de cobre sobre un núcleo de hierro.", "Los imanes que giran a su alrededor producen la corriente.",
       "Se atornilla dentro de la tapa izquierda y queda dentro del volante."), ["pernoVol"], tapa=["arandelaVol", "pernoVol"],
      grupos=("motor", "electrico"), marco=MOT, sujeta="3 pernos de 6×30")
pieza("grapaEstator", "Grapa del cable del estator", "hGrapa", S,
      ("Lámina doblada.", "Sujeta el cable para que no toque el volante.", "Va dentro de la tapa izquierda."),
      ["estator"], pos=(-5.8, 8, -13.2), giro=(0, 180, 40), sujeta="1 perno de 6×14", **G)
pieza("sensorCig", "Sensor del cigüeñal", "hSensorCiguenal", "Eléctrico",
      ("Sensor magnético con conector.", "Lee los dientes del volante y dice a la computadora cuándo dar la chispa y la gasolina.",
       "Va en el cárter, junto al volante."), ["volante"], grupos=("motor", "electrico"), marco=MOT, pos=(8.4, 1.6, -11.4), giro=(0, 0, 11),
      sujeta="1 perno y 1 anillo O")
S = "Tapas del motor"
pieza("juntaIzq", "Empaque de la tapa izquierda", "hJuntaTapa", S,
      ("Lámina de fibra con la forma de la tapa.", "Sella el aceite del lado del generador.", "Va entre el cárter y la tapa izquierda."),
      ["carterDer"], args=(-1,), **G)
pieza("tapaIzq", "Tapa izquierda del motor", "hTapaIzquierda", S,
      ("Cubierta negra de aluminio.", "Encierra el generador, el arranque y la cadena de distribución.", "Se atornilla al cárter izquierdo."),
      ["juntaIzq", "estator", "engraneDoble", "cadenilla", "pesoBal"], sujeta="10 pernos de 6×35, 2 de 6×28 y 2 pasadores guía",
      tapa=["juntaIzq", "volante", "estator", "grapaEstator", "sensorCig", "engraneDoble", "ejeDoble", "engraneCig", "cadenilla",
            "pesoBal", "arandelaBal2", "tuercaBal2", "placaTensora", "arandelaCambio", "seguroCambio"], **G)
pieza("retenCambio", "Retén del eje de cambios (14×22)", "reten", "Selector de cambios", (RETEN, "Impide que el aceite salga por el eje.",
      "Va donde el eje de cambios sale del motor."), ["tapaIzq", "ejeCambio"], args=(1.1, 0.7, 0.5), pos=en(CAMBIO, -14.3), **G)
for clave, nombre, r, x, y, uso in (
        ("oringRegistro1", "Anillo O del registro chico (13.8 mm)", 0.78, -6, 6.6, "1"), ("oringRegistro2", "Anillo O del registro central (37.5 mm)", 1.75, 0, 0, "2")):
    pieza(clave, nombre, "anilloO", S, (ORING, "Evita que salga aceite por el registro.", "Va bajo el tapón."),
          ["tapaIzq"], args=(r, 0.12), pos=(x, y, -14.72 if uso == "2" else -14.55), giro=(90, 0, 0), **G)
pieza("registro1", "Tapón de registro de 14 mm", "hTaponRegistro", S,
      ("Tapón pequeño de rosca.", "Deja ver la marca del volante para revisar el tiempo.", "Va en la tapa izquierda, arriba."),
      ["oringRegistro1"], args=(1,), pos=(-6, 6.6, -14.65), **G)
pieza("registro2", "Tapón de registro de 38 mm", "hTaponRegistro", S,
      ("Tapón de rosca.", "Permite girar el cigüeñal a mano para ajustar las válvulas.", "Va en el centro de la tapa izquierda."),
      ["oringRegistro2"], args=(1.9,), pos=(0, 0, -14.8), **G)
cromada("izquierda", -1, CIG)
pieza("tapaPinon", "Tapa trasera izquierda (piñón)", "hTapaPinon", S,
      ("Cubierta negra de aluminio.", "Protege el piñón y evita que la cadena atrape algo.", "Va detrás de la tapa izquierda."),
      ["placaPinon"], tapa=["pinon", "placaPinon", "bujePinon"], sujeta="2 pernos de 6×28", **G)

# ---------- Motor de arranque ----------
S = "Motor de arranque"
M = {"grupos": ("motor", "electrico"), "marco": MOT}
pieza("motorArranque", "Motor de arranque", "hMotorArranque", S,
      ("Motor eléctrico compacto.", "Hace girar el motor de gasolina al presionar el botón.", "Va detrás del cilindro, sobre el cárter."),
      ["carterDer", "engraneDoble"], pos=en(MARCHA), sujeta="2 pernos de 6×28 y 2 pernos pasantes", **M)
pieza("oringArranque", "Anillo O del motor de arranque", "anilloO", S, (ORING, "Sella la entrada al cárter.", "Va en la nariz del motor de arranque."),
      ["motorArranque"], args=(1.52, 0.13), pos=en(MARCHA, -5.6), giro=(90, 0, 0), **G)
pieza("portaEscobillas", "Portaescobillas", "hPorta", S,
      ("Placa aislante con cuatro alojamientos.", "Sostiene las escobillas contra el rotor.", "Va en la tapa derecha del motor de arranque."),
      ["motorArranque"], pos=en(MARCHA, 7.1), **G)


def escobilla(i, z):
    a = pi / 4 + i * pi / 2
    return (round(MARCHA[0] + 1.45 * cos(a), 3), round(MARCHA[1] + 1.45 * sin(a), 3), z)


for i in range(3):
    positiva = i == 0
    pieza(f"escobilla{i}", "Escobilla positiva" if positiva else f"Escobilla negativa {i}", "hEscobilla", S,
          ("Bloque de carbón con un cable de cobre.", "Pasa la corriente al rotor mientras gira.", "Va en el portaescobillas."),
          ["portaEscobillas"], pos=escobilla(i, 7.65), giro=(0, 0, 45 + i * 90), tipo="escobillaMas" if positiva else "escobillaMenos",
          cantidad=1 if positiva else 2, **G)
serie(4, "resorteEscobilla", "Resorte de escobilla", "hResorte", S,
      ("Resorte pequeño.", "Aprieta la escobilla contra el rotor.", "Va detrás de cada escobilla."), ["portaEscobillas"],
      args=lambda i: (0.28, 0.6, 3, 0.05), pos=lambda i: escobilla(i, 8.1), **G)

# ---------- Admision e inyeccion ----------
S = "Inyección de gasolina"
E = {"grupos": ("motor", "electrico"), "marco": CIL}
for i, x in enumerate((-8.8, -12.9), 1):
    pieza(f"oringAdm{i}", f"Anillo O de admisión {i}", "anilloO", S, (ORING, "Evita que entre aire sin medir.", "Va en una punta del tubo de admisión."),
          ["culata"], args=(1.95, 0.13), pos=(x, 27.2 if i == 1 else 28.3, 0), giro=(0, 0, 90), tipo="oringAdm", cantidad=2, **C)
pieza("aislador", "Aislador térmico", "hAislador", S,
      ("Placa gruesa de baquelita.", "Impide que el calor del motor llegue a la gasolina.", "Va entre la culata y el tubo de admisión."),
      ["culata"], **C)
pieza("multiple", "Tubo de admisión", "hMultiple", S,
      ("Tubo de aluminio.", "Lleva el aire desde el cuerpo de aceleración hasta la culata.", "Se atornilla detrás de la culata."),
      ["aislador", "oringAdm1"], sujeta="2 pernos de 6×25", **C)
pieza("selloInyector", "Sello del inyector", "anilloO", S, (ORING, "Sella el inyector contra el tubo de admisión.", "Va en la punta del inyector."),
      ["multiple"], args=(0.62, 0.14), pos=(-11.1, 30.3, 0), giro=(0, 0, 28), **C)
pieza("inyector", "Inyector de gasolina", "hInyector", S,
      ("Válvula eléctrica con agujeros finísimos.", "Rocía la gasolina en la cantidad que ordena la computadora.",
       "Va en el tubo de admisión."), ["selloInyector"], pos=(-11.2, 30.6, 0), giro=(0, 0, 28), **E)
pieza("oringInyector", "Anillo O del inyector (7.8 mm)", "anilloO", S, (ORING, "Sella la entrada de gasolina.", "Va en la parte alta del inyector."),
      ["inyector"], args=(0.44, 0.1), pos=(-12.85, 33.7, 0), giro=(0, 0, 28), **C)
pieza("unionInyector", "Unión del inyector", "hUnionInyector", S,
      ("Conector de aluminio.", "Une la manguera de gasolina con el inyector.", "Va encima del inyector."),
      ["oringInyector"], pos=(-13, 34, 0), giro=(0, 0, 28), sujeta="2 pernos especiales de 5×12", **C)
TB = (-16, 29.1, 0)
pieza("cuerpoAcel", "Cuerpo de aceleración", "hCuerpoAcelerador", S,
      ("Tubo de aluminio con una mariposa que gira.", "Regula cuánto aire entra al motor según el acelerador.",
       "Va detrás del tubo de admisión."), ["multiple", "oringAdm2"], pos=TB, sujeta="2 pernos de 6×22", **C)
pieza("sensores", "Juego de sensores (MAP, IAT y TPS)", "hSensores", S,
      ("Módulo con tres sensores.", "Mide la presión y la temperatura del aire y la posición del acelerador.",
       "Va a un lado del cuerpo de aceleración."), ["cuerpoAcel"], pos=(-16, 29.6, 3.5), sujeta="3 tornillos", **E)
pieza("oringSensor", "Anillo O del sensor", "anilloO", S, (ORING, "Sella el sensor de presión.", "Va entre el sensor y el cuerpo de aceleración."),
      ["cuerpoAcel"], args=(0.55, 0.08), pos=(-15.2, 29.9, 2.62), giro=(90, 0, 0), **C)
pieza("ralenti", "Válvula de marcha mínima", "hValvulaRalenti", S,
      ("Motor pequeño con una punta móvil.", "Deja pasar un poco de aire para que el motor no se apague al soltar el acelerador.",
       "Va arriba del cuerpo de aceleración."), ["cuerpoAcel"], pos=(-16.4, 33.4, 0.6), sujeta="2 tornillos y 1 placa", **E)
pieza("soporteCables", "Soporte de los cables del acelerador", "hSoporteCables", S,
      ("Escuadra de acero.", "Sostiene las fundas de los dos cables.", "Va a la izquierda del cuerpo de aceleración."),
      ["cuerpoAcel"], pos=(-15, 32.2, -3.8), sujeta="1 tornillo de 5×12", **C)
for i, (s, lado) in enumerate(((1, "derecha"), (-1, "izquierda")), 1):
    pieza(f"soporteTapaAcel{i}", f"Soporte de la cubierta {lado}", "hSoporteTapaAcel", S,
          ("Placa de acero.", "Sostiene la cubierta del cuerpo de aceleración.", f"Va del lado de la mano {lado}."),
          ["cuerpoAcel"], args=(s,), pos=(-16, 26.2, s * 5), sujeta="2 pernos de 6×12", **C)
    pieza(f"gomaTapaAcel{i}", f"Goma de la cubierta {lado}", "hTaponGoma", S,
          ("Aro de hule.", "Quita la vibración de la cubierta.", "Va en el soporte de la cubierta."),
          [f"soporteTapaAcel{i}"], pos=(-18.4, 31.2, s * 5.1 - 0.25), tipo="gomaTapaAcel", cantidad=2, sujeta="1 collarín", **C)
    pieza(f"tapaAcel{i}", f"Cubierta {lado} del cuerpo de aceleración", "hTapaAcelerador", S,
          ("Tapa cromada en dos partes, con una ranura.", "Protege y oculta la inyección.", f"Va del lado de la mano {lado}, bajo el tanque."),
          [f"gomaTapaAcel{i}"], args=(s,), pos=(-16.4, 28.6, s * 5.5), **C)
