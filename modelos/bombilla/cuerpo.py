"""Funda, carcasa y copa que enfria la placa de LEDs."""
from ._bombilla import BOMBILLA, pieza

S = "Cuerpo"
_electronica = [p["clave"] for p in BOMBILLA.piezas if "controlador" in p["_grupos"]]
pieza("funda", "Funda aislante del controlador", "focoFunda", S,
      ("Cono de plástico que no conduce la electricidad.",
       "Separa los componentes, que trabajan al voltaje de la red, de la copa de aluminio.",
       "Rodea el controlador, dentro de la copa."), ["tarjeta"], "cuerpo", acostar="y",
      tapa=[c for c in _electronica if c not in ("fusible", "termo", "cableNeutro")])
pieza("carcasa", "Carcasa plástica", "focoCarcasa", S,
      ("Cuerpo exterior de plástico blanco resistente al calor. Lleva impresos el voltaje, la potencia y "
       "el tono de luz.",
       "Protege de tocar las partes con electricidad y pasa al aire el calor que recibe del aluminio.",
       "Su cuello entra a presión en el casquillo."), ["casquillo"], "cuerpo", acostar="y",
      tapa=["funda", *_electronica])
pieza("copa", "Copa de aluminio (disipador)", "focoCopa", S,
      ("Vaso de aluminio de pared delgada, con la cara de arriba plana.",
       "Recoge el calor de la placa de LEDs y lo reparte por toda la carcasa. Un LED fresco dura más y "
       "alumbra mejor.", "Encajada a presión dentro de la carcasa, sobre la funda."),
      ["carcasa"], ("cuerpo", "placa"), acostar="y", tapa=["funda", *_electronica])
