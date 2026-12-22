"""Casquillo E27: la parte que se enrosca y toma la corriente."""
from ._bombilla import pieza

S, G = "Casquillo", "cuerpo"
pieza("casquillo", "Casquillo roscado E27", "focoCasquillo", S,
      ("Vaso de metal niquelado con rosca Edison de 27 mm de diámetro.",
       "Fija la bombilla al portalámparas y es uno de sus dos contactos eléctricos: el del neutro.",
       "Abraza el cuello de la carcasa y se engasta con puntos de presión. El hilo del neutro queda "
       "prensado por dentro."), (), G, acostar="y", sujeta="12 puntos de engaste")
pieza("aislador", "Aislador del casquillo", "focoAislador", S,
      ("Anillo de vidrio o plástico negro que no conduce la electricidad.",
       "Separa la rosca (neutro) del contacto central (fase). Sin él habría un cortocircuito.",
       "Cierra el fondo del casquillo."), ["casquillo"], G, acostar="y")
pieza("contacto", "Contacto central", "focoContacto", S,
      ("Disco de metal en la punta del casquillo.", "Recibe la fase desde la lengüeta del portalámparas.",
       "En el centro del aislador."), ["aislador"], G, acostar="y")
pieza("remache", "Remache del contacto", "focoRemache", S,
      ("Clavo hueco de metal que se mete a presión.",
       "Prensa el hilo de la fase contra el contacto central, sin necesidad de soldadura.",
       "Atraviesa el contacto y el aislador por el centro."), ["contacto"], G, acostar="y")
