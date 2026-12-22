"""Un LED 2835 por dentro, ampliado. En sus dibujos, 1 cm equivale a 1 mm del LED real."""
from .._moto import Catalogo, banco

LED = Catalogo(grupos={"led"}, lugar="cada LED")
pieza, G = LED.pieza, "led"

S = "Encapsulado"
pieza("contactoGrande", "Contacto grande (positivo)", "ledContactoGrande", S,
      ("Lámina de cobre plateada, la más ancha de las dos.",
       "Conduce la corriente y, sobre todo, baja el calor del chip hacia la placa.",
       "En el fondo del LED. Se suelda a la placa y sobre ella se pega el chip."), (), G, acostar="y")
pieza("contactoChico", "Contacto chico (negativo)", "ledContactoChico", S,
      ("Lámina de cobre plateada.", "Es el otro polo del LED, por donde sale la corriente.",
       "En el fondo del LED, separada del contacto grande."), (), G, acostar="y")
pieza("encapsulado", "Encapsulado blanco", "ledEncapsulado", S,
      ("Marco de plástico blanco resistente al calor, de 3.5 × 2.8 mm.",
       "Sujeta los contactos, protege el chip y refleja la luz hacia arriba con sus paredes inclinadas.",
       "Moldeado alrededor de los dos contactos."), ["contactoGrande", "contactoChico"], G, acostar="y")

S = "Chip"
pieza("adhesivo", "Pegamento del chip", "ledAdhesivo", S,
      ("Capa muy delgada de resina.", "Pega el chip y deja pasar su calor.", "Entre el chip y el contacto grande."),
      ["encapsulado"], G, acostar="y")
pieza("espejo", "Espejo del chip", "ledEspejo", S,
      ("Capas alternadas de óxidos que juntas funcionan como un espejo.",
       "Devuelve hacia arriba la luz que el chip emite hacia abajo.", "En la cara de abajo del zafiro."),
      ["adhesivo"], G, acostar="y")
pieza("zafiro", "Base de zafiro", "ledZafiro", S,
      ("Cristal transparente de óxido de aluminio.",
       "Es el suelo sobre el que se hacen crecer las capas que producen la luz.", "Sobre el espejo."),
      ["espejo"], G, acostar="y")
pieza("capaN", "Capa N", "ledCapaN", S,
      ("Nitruro de galio con un poco de silicio, que le da electrones de sobra.",
       "Entrega los electrones que participan en la producción de luz.", "Crece sobre el zafiro."),
      ["zafiro"], G, acostar="y")
pieza("pozos", "Pozos cuánticos", "ledPozos", S,
      ("Capas de nitruro de indio y galio de unos pocos nanómetros. Son la zona activa.",
       "Aquí nace la luz: cada electrón que cae en un hueco suelta luz azul, de unos 450 nm.",
       "Entre la capa N y la capa P."), ["capaN"], G, acostar="y")
pieza("capaP", "Capa P", "ledCapaP", S,
      ("Nitruro de galio con un poco de magnesio, que le deja huecos sin electrones.",
       "Entrega los huecos donde caen los electrones.", "Sobre los pozos cuánticos."), ["pozos"], G, acostar="y")
pieza("transparente", "Capa conductora transparente", "ledTransparente", S,
      ("Óxido de indio y estaño (ITO). Conduce la electricidad y deja pasar la luz.",
       "Reparte la corriente por toda la capa P para que el chip brille parejo.", "Encima de la capa P."),
      ["capaP"], G, acostar="y")
pieza("electrodoP", "Electrodo positivo", "ledElectrodoP", S,
      ("Punto de metal dorado con un brazo delgado.", "Recibe el hilo de oro del polo positivo.",
       "Sobre la capa transparente."), ["transparente"], G, acostar="y")
pieza("electrodoN", "Electrodo negativo", "ledElectrodoN", S,
      ("Punto de metal dorado.", "Recibe el hilo de oro del polo negativo.",
       "Sobre la capa N, en la esquina donde se recortaron las capas de arriba."), ["capaN"], G, acostar="y")

S = "Conexión y color"
for clave, signo, donde, apoyo, positivo in (
        ("hiloPos", "positivo", "al contacto grande", "electrodoP", True),
        ("hiloNeg", "negativo", "al contacto chico", "electrodoN", False)):
    pieza(clave, f"Hilo de oro {signo}", "ledHilo", S,
          ("Hilo de oro más delgado que un cabello, soldado con ultrasonido.",
           "Conecta el chip con el contacto. Si se rompe, el LED se apaga, y con él todos los de la serie.",
           f"Va del electrodo {signo} {donde}, en forma de arco."), [apoyo, "encapsulado"], G, args=(positivo,))
pieza("fosforo", "Silicona con fósforo", "ledFosforo", S,
      ("Silicona transparente mezclada con polvo de fósforo amarillo.",
       "Transforma parte de la luz azul en amarilla y roja. La mezcla se ve blanca; con más fósforo rojizo, más "
       "cálida.", "Llena la copa del encapsulado y protege el chip y los hilos."),
      ["encapsulado", "hiloPos", "hiloNeg"], G, acostar="y",
      tapa=["adhesivo", "espejo", "zafiro", "capaN", "pozos", "capaP", "transparente", "electrodoP", "electrodoN", "hiloPos",
            "hiloNeg"])


def generar():
    m = LED.modelo(
        "LED 2835 por dentro (ampliado)", lambda p: True, escala=1.5, origen=(0, -1.1, 0),
        vistas={"modelo": {"pos": [4, 9.5, 10], "centro": [0, 1, 0.5]},
                "piezas": {"pos": [-1, 16, 19], "centro": [-1, 0, 2.6]}},
        reparto={"ancho": 15, "adelante": 3.6, "atras": -3.6, "repartir": True}, sacar=2,
        banco=banco("ledBanco", "moto"))
    m["original"] = "En el LED original"
    return m
