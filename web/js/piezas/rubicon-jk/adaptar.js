// Piezas del Wrangler de dos puertas que en la Rubicon son mas largas o llevan otro acabado.
import * as jpForma from './../jeep/forma.js';
import * as jpChasis from './../jeep/chasis.js';
import * as jpCarroceria from './../jeep/carroceria.js';
import * as jpInterior from './../jeep/interior.js';
import { R, estirar } from './medidas.js';
import { J } from './../jeep/medidas.js';

const PIEZAS = { ...jpForma, ...jpChasis, ...jpCarroceria, ...jpInterior };

// estira: puntos [x, x nueva]. angosta: lo mismo con el ancho, medido desde el centro. acabado: { material original: material nuevo }.
export function rkAdaptada(dibujo, args, { estira, angosta, acabado = {} } = {}) {
  const d = PIEZAS[dibujo](...args);
  for (const [de, a] of Object.entries(acabado)) {
    const lista = d.partes.get(J[de]);
    if (!lista) continue;
    d.partes.delete(J[de]);
    d.partes.set(R[a], [...(d.partes.get(R[a]) ?? []), ...lista]);
  }
  if (angosta) {
    const f = estirar(angosta);
    for (const lista of d.partes.values()) for (const g of lista) {
      const p = g.attributes.position;
      for (let i = 0; i < p.count; i++) p.setZ(i, Math.sign(p.getZ(i)) * f(Math.abs(p.getZ(i))));
    }
    if (d.cajas) d.cajas = d.cajas.map(([x, y, z, w, h, l, ...resto]) => { const c = Math.sign(z) * f(Math.abs(z)), m = z ? l : 2 * f(l / 2); return [x, y, c, w, h, m, ...resto]; });
  }
  if (!estira) return d;
  const f = estirar(estira);
  for (const lista of d.partes.values()) for (const g of lista) {
    const { position: p, normal: n } = g.attributes;
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), k = (f(x + 0.05) - f(x - 0.05)) / 0.1; // la normal se corrige con el estiramiento
      p.setX(i, f(x));
      const a = n.getX(i), b = n.getY(i) * k, c = n.getZ(i) * k, l = Math.hypot(a, b, c) || 1;
      n.setXYZ(i, a / l, b / l, c / l);
    }
  }
  if (d.cajas) d.cajas = d.cajas.map(([x, y, z, w, ...resto]) => { const a = f(x - w / 2), b = f(x + w / 2); return [(a + b) / 2, y, z, b - a, ...resto]; });
  return d;
}
