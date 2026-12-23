"""Ejes Dana 44 con bloqueo, transferencia Rock-Trac, barra desconectable, ruedas y luces de la Rubicon."""
from ._base import L, _VEHICULO, RUBICON, cable, cambiar, forma, par, pieza, rotular
from .._vehiculo import ARRIBA, ATRAS, DEBAJO, DERECHA, FRENTE, IZQUIERDA, LADOS
from ..jeep.transmision import cardan, eje

# ---------- Transferencia Rock-Trac: baja de 4:1 en vez de 2.72:1 ----------
rotular("NV241", "NV241OR")
cambiar("ejeSolar", args=[23, 2.5, 3.4, 1.6])
cambiar("portaSatelites", args=[2.5, 2.5, 3, 4], que="Jaula con cuatro engranes.", uso="Gira 4 veces más lento que la entrada: es la marcha baja, la más corta de los Wrangler.")

# ---------- Ejes ----------
eje(_VEHICULO, "Del", "delantero", "Dana 44", 121.15, -23, -1, 13.5, 216, 4.10, 56, 3.4, True)
rotular("Dana 30", "Dana 44")
rotular("3.21", "4.10")
cardan("cardanDel", "Cardán delantero", (100, 41, -23), (33.5, 51.8, -17), 2.6, ("Tubo de acero con una cruceta en cada punta.", "Lleva el giro de la transferencia al eje delantero.", "Va por el lado izquierdo, junto a la caja."), ["bridaTransfDel"], v=_VEHICULO)
cardan("cardanTras", "Cardán trasero", (-5, 58, 0), (-101 - L, 42.6, 0), 3.4, ("Tubo de acero con una cruceta en cada punta.", "Lleva el giro de la transferencia al eje trasero. Es más largo que el de la versión de dos puertas.", "Va por el centro."), ["bridaTransfTras"], v=_VEHICULO)
for k, donde, x, zc, dr in (("Del", "delantero", 121.15, -23, -1), ("Tras", "trasero", -121.15 - L, 0, 1)):
    S = f"Eje {donde} Dana 44"
    A = {"grupos": "transmision", "mira": (-dr, 0.5, 0.6)}
    pieza(f"collarBloqueo{k}", f"Collar de bloqueo {donde}", "rkCollarBloqueo", S, ("Anillo de acero con dientes.", "Al acoplarse une los dos semiejes para que giren juntos.", "Va sobre la caja de satélites."), [f"cajaDif{k}"], pos=(x, 40, zc + 6.1), **A)
    pieza(f"bobinaBloqueo{k}", f"Bobina de bloqueo {donde}", "rkBobina", S, ("Electroimán en forma de anillo.", "Empuja el collar cuando el conductor activa el bloqueo.", "Va alrededor del rodamiento lateral."), [f"collarBloqueo{k}", f"rodDif{k}2"], pos=(x, 40, zc + 8.4), **A)
    forma(f"sensorBloqueo{k}", f"Sensor de bloqueo {donde}", [["y", "zinc", 1.1, 1.6, [0, 0, 0], 1.1, 6], ["y", "negro", 0.9, 3.4, [0, 2.2, 0]], ["caja", "negro", [2.4, 2, 2], [0, 4.4, 0], 0.4]], S, ("Interruptor roscado.", "Confirma en el tablero que el diferencial quedó bloqueado.", "Va arriba de la carcasa."), [f"carcasaEje{k}"], pos=(x - 2, 53.4, zc + 3), **{**A, "grupos": ("transmision", "electrico")})
    cable(f"cableBloqueo{k}", f"Cable del bloqueo {donde}", "control", S, [[x - 2, 58, zc + 3], [x - 8 * dr, 62, zc - 2], [x + 14, 62, -30], [x + 10, 60, -34]], ("Cable con conector.", "Lleva la corriente a la bobina y la señal del sensor.", "Va del eje al bastidor."), [f"sensorBloqueo{k}"], ("transmision", "electrico"), mira=ARRIBA)
    tapa = next(p for p in RUBICON.piezas[::-1] if p["clave"] == f"tapaEje{k}")
    tapa["_tapa"] += [f"collarBloqueo{k}", f"bobinaBloqueo{k}"]
    tapa["_apoyos"].append(f"bobinaBloqueo{k}")

# ---------- Barra estabilizadora desconectable ----------
S = "Suspensión delantera"
C = {"grupos": "chasis"}
pieza("estabDel", "Barra estabilizadora delantera", "sfBarra", S, ("Barra de acero de resorte partida al centro.", "Reduce la inclinación en las curvas. Se desconecta para que las ruedas suban y bajen más en terreno difícil.", "Va adelante, debajo del bastidor."), ["chasis"], args=([[134, 66, 58], [148, 62, 57.5], [158, 53.6, 54], [165, 50.4, 46], [165, 50.4, 20]], 1.4), sujeta="2 abrazaderas", mira=FRENTE, **C)
cambiar("bujeEstDelDer", pos=[165, 50.4, 38], giro=[180, 0, 0])
cambiar("bujeEstDelIzq", pos=[165, 50.4, -38], giro=[180, 0, 0])
pieza("desconectorEstab", "Desconectador de la barra estabilizadora", "rkDesconector", S, ("Motor eléctrico con embrague dentro de un cilindro.", "Separa las dos mitades de la barra a baja velocidad.", "Va al centro de la barra delantera."), ["estabDel"], pos=(165, 50.4, 0), sujeta="estrías y seguros", mira=FRENTE, grupos=("chasis", "electrico"))
forma("interruptorBloqueo", "Interruptores de bloqueo y de la barra", [["caja", "negro", [12, 4.4, 4], [0, 0, -1.6], 0.5], ["caja", "negroMate", [4.8, 3.2, 1], [-2.9, 0, 0.6], 0.4], ["caja", "negroMate", [4.8, 3.2, 1], [2.9, 0, 0.6], 0.4], ["caja", "blanco", [2.6, 0.4, 0.1], [-2.9, 0.4, 1.12], 0], ["caja", "blanco", [2.6, 0.4, 0.1], [2.9, 0.4, 1.12], 0]], "Tablero", ("Panel con dos interruptores.", "Uno bloquea los diferenciales y el otro desconecta la barra estabilizadora. Es propio de la Rubicon.", "Va al pie del tablero, junto a la toma de 12 voltios."), ["tablero"], pos=(41.4, 76.6, 11), giro=(0, -90, 0), sujeta="grapas", mira=(-1, 0.6, 0.3), grupos=("interior", "electrico"))

# ---------- Ruedas ----------
S = "Ruedas"
POS = {"DelDer": (121.15, 1), "DelIzq": (121.15, -1), "TrasDer": (-121.15 - L, 1), "TrasIzq": (-121.15 - L, -1)}
for suf, (x, s) in POS.items():
    lugar = f"{'delantera' if suf[:3] == 'Del' else 'trasera'} {'derecha' if s > 0 else 'izquierda'}"
    o = {"pos": (x, 40, s * 83), "giro": (0, 0 if s > 0 else 180, 0), "cantidad": 4, "mira": DERECHA if s > 0 else IZQUIERDA, **C}
    masculino = lugar.replace("era ", "ero ").replace("recha", "recho").replace("quierda", "quierdo")
    pieza(f"rin{suf}", f"Rin {masculino}", "rkRin", S, ("Rin profundo de aluminio negro, de unas 20 x 10 pulgadas, con aspas maquinadas en espiral.", "Sostiene la llanta y se une al vehículo con cinco tuercas.", "Va sobre el disco de freno."), [f"disco{suf}"], tipo="rin", sujeta="5 tuercas", **o)
    pieza(f"llanta{suf}", f"Llanta {lugar}", "rkLlanta", S, ("Llanta Comforser CF3000 para lodo, medida aproximada 33x12.50 R20.", "Sus tacos grandes agarran en lodo y piedra.", "Va montada en el rin y sobresale de la aleta."), [f"rin{suf}"], tipo="llanta", **o)
    pieza(f"tapaRin{suf}", f"Tapa central {lugar}", "rkTapaRin", S, ("Taza negra con cara dorada.", "Cubre el centro del rin y la maza.", "Va en el agujero central."), [f"rin{suf}"], tipo="tapaRin", **o)
REP = {"pos": (-220 - L, 103, 0), "giro": (0, -90, 0), "puerta": "porton", "mira": ATRAS, "grupos": ("chasis", "carroceria")}
pieza("rinRepuesto", "Rin de repuesto", "rkRinRepuesto", S, ("Rin de aluminio de 17 x 7.5 pulgadas, de cinco rayos anchos y todo negro.", "Sostiene la llanta de repuesto.", "Va en el soporte del portón."), ["soporteRepuesto"], sujeta="3 tuercas", **REP)
pieza("llantaRepuesto", "Llanta de repuesto", "rkLlantaRepuesto", S, ("Llanta Goodyear Wrangler LT255/75 R17, la medida original de la Rubicon.", "Reemplaza a una llanta dañada.", "Va montada en el rin de repuesto."), ["rinRepuesto"], **REP)
for p in RUBICON.piezas:
    if p["clave"].startswith("sensorPresion"):
        p["pos"][0] += 1.6

# ---------- Luces ----------
S = "Luces delanteras"
KE = {"grupos": ("electrico", "carroceria")}
for suf, s in LADOS:
    d = "derecho" if s > 0 else "izquierdo"
    m = {"mira": FRENTE, "cantidad": 2}
    pieza(f"faro{suf}", f"Faro LED {d}", "rkFaro", S, ("Cuerpo redondo de 7 pulgadas con seis proyectores LED.", "Da la luz baja y la luz alta. Reemplaza al faro original de bombillo.", "Va en la parrilla."), ["parrilla"], args=(0,), pos=(174, 92, s * 44.4), tipo="faro", sujeta="3 tornillos de ajuste", **m, **KE)
    pieza(f"lenteFaro{suf}", f"Lente del faro {d}", "rkFaro", S, ("Cubierta transparente.", "Protege los proyectores del agua y el polvo.", "Va al frente del faro."), [f"faro{suf}"], args=(1,), pos=(174.4, 92, s * 44.4), tipo="lenteFaro", **m, **KE)
    pieza(f"aroFaro{suf}", f"Aro de luz diurna {d}", "rkFaro", S, ("Aro blanco iluminado con borde negro.", "Hace visible el vehículo de día.", "Va alrededor del lente."), [f"lenteFaro{suf}"], args=(2,), pos=(175.2, 92, s * 44.4), giro=(0, -s * 9, 0), tipo="aroFaro", sujeta="4 tornillos", **m, **KE)
    cambiar(f"niebla{suf}", pos=[187.6, 55.4, s * 23])
    cambiar(f"focoNiebla{suf}", pos=[181, 55.4, s * 23])
    forma(f"lateral{suf}", f"Luz lateral {'derecha' if s > 0 else 'izquierda'}", [["torno", "ambarLente", [[3.3, 0], [3, 0.9], [1.8, 1.4], [0, 1.5]]], ["torno", "negro", [[3.5, 0.2], [3.5, -1], [0, -1.4]]]], S, ("Lámpara ámbar redonda.", "Hace visible el vehículo de lado.", "Va en la aleta delantera."), [f"aletaDel{suf}"], pos=(165.4, 85, s * 94.4), giro=(0, 0 if s > 0 else 180, 0), tipo="luzLateral", sujeta="1 grapa", mira=(0.6, 0.3, s), cantidad=2, **KE)
par("protectorFarol", "Protector del farol trasero", "rkProtectorFarol", "Luces traseras", ("Placa negra calada con una estrella.", "Protege el farol de ramas y golpes.", "Va sobre el farol trasero."), ["lenteRojo*", "lenteReversa*"], sujeta="4 tornillos", mira=ATRAS, **KE)

# ---------- Interior ----------
S = "Asiento trasero"
R = {"mira": (0.8, 0.8, 0.5), "grupos": "interior"}
X = -22                                            # el asiento trasero queda delante de los pasos de rueda
forma("baseTras", "Estructura del asiento trasero", [["caja", "chasis", [40, 3, 2.4], [0, 0, 38], 0.4], ["caja", "chasis", [40, 3, 2.4], [0, 0, -38], 0.4], ["z", "chasis", 1.4, 80, [16, 1, 0]], ["z", "chasis", 1.4, 80, [-16, 1, 0]], *[["caja", "chasis", [3, a, 3], [x, -a / 2, z], 0.4] for x, a in ((16, 17), (-16, 9)) for z in (-38, 38)]], S, ("Marco de acero con seguros.", "Sostiene el asiento.", "Va sobre el piso, delante de la zona de carga."), ["alfombraTras", "alfombraDel"], pos=(-92 + X, 79, 0), sujeta="4 seguros", **R)
pieza("cojinTras", "Cojín trasero", "jpCojin", S, ("Espuma tapizada en cuero para tres personas.", "Asiento de la segunda fila.", "Va sobre su estructura."), ["baseTras"], args=(46, 104, 14, 0, 0, 3), pos=(-114 + X, 81, 0), giro=(0, 0, 4), **R)
for n, (nom, w, z) in enumerate((("angosto", 41, 31.6), ("ancho", 62, -20.6))):
    pieza(f"respaldoTras{n + 1}", f"Respaldo trasero {nom}", "jpCojin", S, ("Espuma tapizada en cuero sobre un panel de acero.", "Se pliega hacia adelante por separado para llevar carga larga.", "Va detrás del cojín."), ["cojinTras"], args=(54, w, 11, 0, 0, 1 if not n else 2), pos=(-114 + X, 84, z), giro=(0, 180, 74), sujeta="2 seguros", **R)
for n, z in enumerate((34, 0, -34)):
    pieza(f"cabeceraTras{n + 1}", f"Apoyacabezas trasero {n + 1}", "jpCabecera", S, ("Cojín con dos varillas.", "Protege el cuello.", "Va arriba del respaldo trasero."), ["respaldoTras1" if not n else "respaldoTras2"], args=(21,), pos=(-127.8 + X, 138, z), giro=(0, 180, 75), tipo="cabeceraTras", cantidad=3, **R)
for n, z in enumerate((-10, -4, 4, 10)):
    pieza(f"hebillaTras{n + 1}", f"Hebilla trasera {n + 1}", "sfHebilla", "Cinturones de seguridad", ("Caja con botón rojo.", "Traba la lengüeta del cinturón.", "Va entre el cojín y el respaldo."), ["baseTras"], pos=(-106 + X, 90, z), tipo="hebillaTras", cantidad=4, sujeta="1 perno", mira=ARRIBA, grupos=("interior", "electrico"))
par("forroPuertaTras", "Tapizado de la puerta trasera", "rkForroTras", "Tapizados", ("Panel con descansabrazos y bolsa de red.", "Cubre el mecanismo de la puerta.", "Va por dentro de la puerta trasera."), ["puertaTras*", "elevadorTras*"], sujeta="tornillos y grapas", puerta="tras*", grupos="interior")
par("manijaIntTras", "Manija interior trasera", [["caja", "plata", [9, 2, 1], [0, 0, 0], 0.6], ["caja", "negroMate", [11, 4, 0.8], [0, 0, 0.7], 0.6]], "Tapizados", ("Manija con marco.", "Abre la puerta desde adentro.", "Va adelante en el tapizado."), ["forroPuertaTras*"], genero="a", pos=(-62, 102, 70), sujeta="1 tornillo", puerta="tras*", grupos="interior")
for suf, s in LADOS:
    pieza(f"arnesPuertaTras{suf}", f"Cableado de la puerta trasera {'derecha' if s > 0 else 'izquierda'}", "sfCableado", "Cableado", ("Cables con conectores.", "Lleva corriente al vidrio y a la cerradura.", "Va dentro de la puerta trasera."), [f"puertaTras{suf}", f"elevadorTras{suf}"], args=([[-43, 92, s * 70], [-52, 88, s * 72], [-66, 84, s * 72.6], [-94, 92, s * 72.6], [-109, 96, s * 72]], [[[-66, 84, s * 72.6], [-66, 76, s * 72]]]), puerta=f"tras{suf}", mira=DERECHA if s > 0 else IZQUIERDA, grupos="electrico")
cambiar("arnesFrente", args=[[[142, 88, 52], [158, 80, 55], [167, 74, 50], [170, 68, 30], [170, 68, -30], [167, 74, -50], [158, 82, -55], [126, 82, -52]],
        [[[167, 74, 50], [166, 84, 47], [163, 91, 45]], [[167, 74, -50], [166, 84, -47], [163, 91, -45]], [[170, 68, 30], [176, 60, 26], [179, 56, 23]], [[170, 68, -30], [176, 60, -26], [179, 56, -23]],
         [[170, 68, 30], [168, 64, 46]], [[170, 68, -30], [168, 64, -46]]]])
