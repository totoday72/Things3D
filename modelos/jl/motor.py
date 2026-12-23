"""Motor Pentastar V6 de 3.6 litros con levas de dos etapas, recirculacion de gases enfriada y placa flexible."""
from ._jl import forma, heredar, pieza

M = {"grupos": "motor", "marco": "jMotor"}
heredar("bloque", "arnesMotor", sin=("bombaDireccion", "poleaDireccion", "correaAcc", "volanteMotor", "cojinetePiloto"), cambios={
    "carterBajo": {"definicion": "Bandeja de acero negra.", "uso": "Guarda los 4.7 litros de aceite."},
    "bombaAgua": {"uso": "Hace circular 10.1 litros de refrigerante."},
    "alternador": {"definicion": "Generador de 12 voltios y 240 amperios."},
    "arranque": {"apoyos": ["placaFlexible", "bloque"], "definicion": "Motor eléctrico reforzado con solenoide y piñón.", "uso": "Hace girar el motor para encenderlo, también cuando se apaga solo en los semáforos."},
    "portaReten": {"uso": "Evita que el aceite salga hacia el convertidor."},
}, textos=(("SAE 5W-20", "SAE 0W-20"), ("Pasa el empuje de la leva a la válvula con poca fricción.", "Pasa el empuje de la leva a la válvula con poca fricción. En la admisión trabaja en dos etapas: abre poco para ahorrar y mucho para dar fuerza.")))
S = "Accesorios"
pieza("correaAcc", "Correa de accesorios", "jlCorrea", S, ("Correa acanalada de hule.", "Mueve el alternador, la bomba de agua y el aire acondicionado. La dirección ya no la usa.", "Va por fuera, al frente del motor."), ["damper", "poleaAgua", "poleaAlternador", "poleaCompresor", "tensorAcc", "locaAcc"], **M)
S = "Recirculación de gases"
forma("enfriadorEgr", "Enfriador de gases recirculados", [["caja", "aluminio", [6, 6, 15], [0, 0, 0], 1.2], *[["caja", "aluminio", [6.5, 0.5, 13], [0, -2 + i * 1.3, 0], 0.1] for i in range(4)], ["y", "fundicionClara", 1.2, 3, [0, 4, 5]], ["y", "fundicionClara", 1.2, 3, [0, 4, -5]], ["perno", "zinc", [0, 3.1, 0], "+y", 0.5]], S,
      ("Intercambiador de aluminio.", "Enfría con refrigerante parte de los gases de escape antes de volver a quemarlos.", "Va atrás del motor, sobre la culata derecha."), ["tapaDer"], pos=(-30, 28, -8), giro=(0, 0, 60), sujeta="pernos", **M)
forma("valvulaEgr", "Válvula de recirculación de gases (EGR)", [["z", "fundicionClara", 2.4, 5], ["z", "negro", 2.8, 4, [0, 0, 4.4]], ["caja", "negro", [3, 2, 2.6], [0, 3.2, 4.6], 0.5], ["caja", "fundicionClara", [8, 5, 1.2], [0, 0, -2.6], 0.6], ["perno", "zinc", [3, 0, -2], "+z", 0.5], ["perno", "zinc", [-3, 0, -2], "+z", 0.5]], S,
      ("Válvula con motor eléctrico.", "Regula cuánto gas de escape vuelve a la admisión para gastar menos y contaminar menos.", "Va delante de su enfriador."), ["enfriadorEgr"], pos=(-30, 28, 4), sujeta="2 pernos", grupos="motor", marco="jMotor")
pieza("placaFlexible", "Placa flexible", "jlPlacaFlexible", "Escape y unión con la caja", ("Disco delgado de acero con corona dentada.", "Une el cigüeñal con el convertidor de par y recibe el motor de arranque.", "Va en la parte trasera del cigüeñal."), ["ciguenal", "portaReten"], sujeta="8 pernos", **M)
