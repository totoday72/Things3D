"""Placa de LEDs por capas, y el difusor que la cubre."""
from ._bombilla import pieza, serie

S, G = "Placa de LEDs", "placa"
pieza("pasta", "Pasta térmica", "focoPasta", S,
      ("Compuesto blando de silicona que conduce bien el calor.",
       "Rellena los huecos de aire que quedan entre la placa y la copa, para que el calor pase mejor.",
       "Una capa delgada sobre la cara plana de la copa de aluminio."), ["copa"], G, acostar="y")
pieza("baseAluminio", "Base de aluminio de la placa", "focoBaseAluminio", S,
      ("Disco de aluminio de 50 mm de diámetro y 1 mm de grueso. Es la base del circuito impreso.",
       "Saca el calor de los LEDs mucho mejor que una tarjeta común de fibra de vidrio.",
       "Sobre la pasta térmica, sujeta con dos tornillos."), ["pasta"], G, acostar="y", tapa=["pasta"])
pieza("dielectrico", "Capa aislante de la placa", "focoDielectrico", S,
      ("Película delgada de resina con relleno cerámico (dieléctrico).",
       "Deja pasar el calor, pero no la electricidad, entre el cobre y el aluminio.",
       "Pegada sobre la base de aluminio. En la fábrica las capas vienen unidas; aquí se separan para "
       "poder verlas."), ["baseAluminio"], G, acostar="y")
pieza("cobre", "Pistas de cobre", "focoCobre", S,
      ("Lámina de cobre recortada en islas.",
       "Conecta los 18 LEDs uno tras otro, en serie, y reparte su calor.",
       "Sobre la capa aislante. Cada LED hace de puente entre dos islas."), ["dielectrico"], G, acostar="y",
      tapa=["dielectrico"])
pieza("mascara", "Máscara blanca", "focoMascara", S,
      ("Capa de pintura aislante blanca, con las marcas de polaridad y el número de cada LED.",
       "Protege el cobre, refleja la luz hacia afuera y deja libres solo los puntos donde se suelda.",
       "Cubre las pistas de cobre."), ["cobre"], G, acostar="y", tapa=["cobre"])
serie(18, "led", "LED 2835", "focoLed", S,
      ("Diodo emisor de luz de 3.5 × 2.8 mm. Un chip azul cubierto de fósforo amarillo: la mezcla se ve blanca.",
       "Convierte la electricidad en luz. Cada uno trabaja con unos 3 V y 0.45 W; los 18 en serie suman "
       "unos 54 V.",
       "Soldado sobre la placa: 12 en el aro de afuera y 6 en el de adentro. Puedes ver uno por dentro en el "
       "submenú."), ["mascara"], G, args=lambda i: (i,), acostar="y")
for clave, signo, x in (("conPos", "positivo", -0.35), ("conNeg", "negativo", 0.35)):
    pieza(clave, f"Conector {signo}", "focoConector", S,
          ("Conector pequeño con láminas de metal que aprietan el poste.",
           f"Recibe el polo {signo} del controlador.",
           "Soldado en el centro de la placa; el poste entra desde abajo."), ["mascara"], G, args=(x,),
          acostar="y")
serie(2, "tornillo", "Tornillo de la placa", "focoTornillo", S,
      ("Tornillo de acero de 1.5 mm con cabeza de cruz.",
       "Aprieta la placa contra la copa para que el calor pase bien.",
       "Atraviesa la placa y se enrosca en la copa de aluminio."), ["mascara"], G, args=lambda i: (i,),
      acostar="y")

S = "Difusor"
_debajo = ["mascara", *(f"led{i + 1}" for i in range(18)), "conPos", "conNeg", "tornillo1", "tornillo2", "copa", "pasta",
           "baseAluminio"]
pieza("silicona", "Sello de silicona", "focoSilicona", S,
      ("Cordón de pegamento de silicona.", "Pega el difusor a la carcasa y evita que entren polvo e insectos.",
       "En el borde de arriba de la carcasa."), ["carcasa"], "cuerpo", acostar="y",
      tapa=["copa", "pasta", "baseAluminio"])
pieza("difusor", "Difusor (bulbo)", "focoDifusor", S,
      ("Cúpula de policarbonato blanco lechoso de 60 mm de diámetro. No es de vidrio.",
       "Reparte la luz de los LEDs para que no encandile y tapa las partes con electricidad.",
       "Encaja en el borde de la carcasa y se pega con el sello de silicona."), ["carcasa", "silicona"],
      "cuerpo", acostar="y", tapa=[*_debajo, "silicona"])
