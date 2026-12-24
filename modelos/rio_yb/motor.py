"""Motor Kappa 1.4 MPI (G4LC): 1368 cc, 72 x 84 mm, cuatro cilindros en linea, 16 valvulas e inyeccion en el multiple."""
from math import asin, cos, degrees, radians, sin, sqrt

from ..rio.motor import DECK, MUNON, Z
from ._rio_yb import CAMBIO, forma, heredar, pieza

M = {"grupos": "motor", "marco": "kCil"}
RADIO, CARRERA, BIELA, LX = 3.6, 4.2, 13.6, 4.6     # medio diametro, media carrera, biela y centro de las levas
PINON = 3.5
Q = {}
for n, z in enumerate(Z, 1):                        # altura de cada piston y giro de su biela
    d = radians(MUNON[n - 1] - 40 - 90)
    p = [0, round(CARRERA * cos(d) + sqrt(BIELA ** 2 - (CARRERA * sin(d)) ** 2), 3), z]
    g = [0, 0, round(-degrees(asin(CARRERA * sin(d) / BIELA)), 3)]
    Q[f"cojineteBiela{n}"] = {"pos": (round(-CARRERA * sin(d), 3), round(CARRERA * cos(d), 3), z)}
    Q[f"biela{n}"] = Q[f"tapaBiela{n}"] = {"pos": p, "giro": g}
    Q[f"piston{n}"] = {"pos": p, "args": (RADIO, True), "definicion": "Pistón de aluminio de 72 mm, con cuatro rebajes para las válvulas en la corona."}
    Q[f"pasador{n}"] = {"pos": p}
    Q[f"anillos{n}"] = {"pos": p, "args": (RADIO,)}
    for c, s in (("a", 1), ("b", -1)):
        Q[f"seguroPasador{n}{c}"] = {"pos": (0, p[1], z + s * 2.95)}


def bastidor():
    pieza("bastidor", "Bastidor inferior del bloque", "kyBastidor", "Bloque y cigüeñal",
          ("Marco de aluminio en forma de escalera, con los cinco apoyos en una sola pieza.", "Sujeta el cigüeñal y da rigidez al bloque, en lugar de tapas sueltas.", "Va debajo del bloque, sobre el cárter."),
          [f"cojineteInf{i}" for i in range(1, 6)], sujeta="10 pernos al centro y 10 en el borde", **M)


def seguidores(v, s):
    que = "admisión" if v == "Adm" else "escape"

    def agrega(i):
        def f():
            n = f"{v}{i}"
            m = {"grupos": "motor", "marco": f"k{v}", "pos": (0, 0, round(Z[(i - 1) // 2] + (1.8 if i % 2 else -1.8), 2)), "args": (s,), "cantidad": 8}
            pieza(f"ajustador{n}", f"Ajustador hidráulico de {que} {i}", "kyAjustador", "Válvulas", ("Cilindro pequeño lleno de aceite, con punta de bola.", "Quita la holgura de la válvula sin necesidad de calibrarla.", "Va en la culata, a un lado de la válvula."),
                  ["culata"], tipo=f"ajustador{v}", **m)
            pieza(f"balancin{n}", f"Balancín de rodillo de {que} {i}", "kyBalancin", "Válvulas", ("Palanca de acero con un rodillo.", "La leva empuja el rodillo y la punta abre la válvula, con poca fricción.", "Va del ajustador a la válvula."),
                  [f"cunas{n}", f"ajustador{n}"], tipo=f"balancin{v}", **m)
        return f
    return {f"taque{v}{i}": agrega(i) for i in range(1, 9)}


def inyeccion():
    s = "Admisión y combustible"
    for n, z in enumerate(Z, 1):
        pieza(f"inyector{n}", f"Inyector {n}", "kyInyector", s, ("Válvula eléctrica.", "Rocía la gasolina en el conducto de admisión, detrás de las válvulas: es la inyección multipunto (MPI).", f"Va en el múltiple, junto al cilindro {n}."),
              ["multipleAdm"], pos=(0, 0, z), cantidad=4, tipo="inyector", **M)
        pieza(f"clipInyector{n}", f"Seguro del inyector {n}", "kyClipInyector", s, ("Grapa de alambre.", "Traba el inyector en el riel.", "Va en la punta del inyector."), [f"inyector{n}"], pos=(0, 0, z), tipo="clipInyector", cantidad=4, **M)
    pieza("rielInyectores", "Riel de inyectores", "kyRielInyectores", s, ("Tubo de acero con cuatro copas.", "Reparte la gasolina a los cuatro inyectores.", "Va arriba del múltiple de admisión."), [f"inyector{n}" for n in range(1, 5)], sujeta="2 pernos", **M)
    forma("amortRiel", "Amortiguador de pulsos del riel", [["y", "zinc", 1.3, 0.8], ["y", "zinc", 1, 0.6, [0, 0.6, 0]], ["y", "zinc", 0.5, 1, [0, -0.7, 0]]], s, ("Cápsula de acero con un diafragma.", "Suaviza los pulsos de presión y el ruido de los inyectores.", "Va sobre el riel."),
          ["rielInyectores"], pos=(12.5, DECK + 16, -8.4), sujeta="1 seguro", **M)


CAMBIO.update({f"tapaApoyo{i}": "bastidor" for i in range(1, 6)}, carterAlto="bastidor", **{f"taque{v}{i}": f"balancin{v}{i}" for v in ("Adm", "Esc") for i in range(1, 9)})
AJUSTES = {v: [f"{c}{v}{i}" for i in range(1, 9) for c in ("balancin", "ajustador", "cunas", "platillo", "resorte", "sello", "asiento")] for v in ("Adm", "Esc")}
heredar(
    "bloque", "arranque",
    sin=("tapaApoyo*", "carterAlto", "taqueAdm*", "taqueEsc*", "inyector*", "clipInyector*", "rielInyectores", "sensorRiel", "taqueBomba", "bombaAlta", "tuboAlta"),
    despues={"tapaApoyo5": bastidor, "multipleAdm": inyeccion, **seguidores("Adm", 1), **seguidores("Esc", -1)},
    cambios={
        **Q,
        "bloque": {"args": (RADIO, True), "definicion": "Bloque de aluminio fundido a presión, con cuatro cilindros en línea y camisas de hierro."},
        "ciguenal": {"args": (CARRERA,)},
        "cojineteInf*": {"conexion": "Va en el bastidor inferior."},
        "biela?": {"uso": "Lleva la fuerza del pistón al cigüeñal."},
        "junta": {"args": (RADIO,)},
        "culata": {"args": (LX, False), "uso": "Forma las cámaras donde se quema la mezcla y aloja los balancines."},
        "arbolAdm": {"args": (False, LX, False), "definicion": "Eje de hierro con ocho levas.", "conexion": "Va sobre los balancines, del lado del radiador.", "apoyos": [f"balancinAdm{i}" for i in range(1, 9)], "tapa": AJUSTES["Adm"]},
        "arbolEsc": {"args": (True, LX, False), "conexion": "Va sobre los balancines, del lado de la cabina.", "apoyos": [f"balancinEsc{i}" for i in range(1, 9)], "tapa": AJUSTES["Esc"]},
        **{f"puente{v}{i}": {"pos": (x, DECK + 8.7, Z[i - 1])} for v, x in (("Adm", LX), ("Esc", -LX)) for i in range(1, 5)},
        "puenteDoble": {"args": (True, LX)},
        "variadorAdm": {"args": (False, LX, PINON)}, "variadorEsc": {"args": (True, LX, PINON)},
        "cadena": {"args": (LX, PINON), "definicion": "Cadena silenciosa de acero que trabaja con aceite."},
        "carterBajo": {"nombre": "Cárter", "apoyos": ["bastidor", "colador", "tapaDist"]},
        "colador": {"apoyos": ["bastidor", "tapaDist"]},
        "sensorLevasAdm": {"pos": (LX, DECK + 8.1, -20)}, "sensorLevasEsc": {"pos": (-LX, DECK + 8.1, -20)},
        "multipleAdm": {"apoyos": ["juntaAdm"], "definicion": "Pieza de plástico con una cámara, cuatro conductos y los huecos de los inyectores."},
        "arranque": {"sujeta": "2 pernos"},
    })
