// Lo propio del motor Kappa 1.4 MPI (G4LC) del Rio hatchback: cuatro cilindros de 72 x 84 mm e inyeccion en
// el multiple. Lo demas se comparte con el motor del sedan (rio/motor.js), en el mismo marco kCil.
import * as THREE from 'three';
import { contorno, polar, rad } from './../moto/forma.js';
import { DECK } from './../rio/medidas.js';
import { Y, Moto, lados } from './medidas.js';

const CIL = [12.6, 4.2, -4.2, -12.6], APOYOS = [16.8, 8.4, 0, -8.4, -16.8], H0 = DECK + 0.1;
const COLOR = Y.fundicionClara;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));

export function kyBastidor() {                 // marco de escalera: las cinco tapas del cigueñal en una sola pieza
  const d = new Moto(), arco = tira(18, (t) => polar(2.62, Math.PI * (1 + t)));
  for (const z of APOYOS) {
    const w = Math.abs(z) > 16 ? 1.3 : 0.95, s = contorno([[-9.2, 0], ...arco, [9.2, 0], [9.6, -5.6], [5, -5.6], [3.4, -4.6], [-3.4, -4.6], [-5, -5.6], [-9.6, -5.6]], 0.1);
    d.extr(COLOR, s, z - w, z + w, 0.12, 18); lados((k) => d.perno([k * 4.4, -5, z], '-y', 0.62).perno([k * 7.4, -5.7, z], '-y', 0.4));
  }
  lados((s) => {
    d.caja(COLOR, [0.9, 5.8, 36.4], [s * 9.2, -2.9, 0]).caja(COLOR, [0.8, 4.6, 36.4], [s * 9.5, -8.2, 0]);
    for (const z of [-14, -9.6, -4.2, 0, 4.2, 9.6, 14]) d.caja(COLOR, [0.7, 9.6, 0.7], [s * 9.9, -5.4, z]);
    d.caja(COLOR, [1.6, 0.7, 37], [s * 9.4, -0.4, 0]);
  });
  const m = (w, z0, z1, r) => contorno([[-w, z0], [w, z0], [w, z1], [-w, z1]], r), a = m(10.2, -19.2, 19, 1.4); a.holes.push(new THREE.Path(m(8.7, -17.9, 17.8, 1.2).getPoints(6).reverse()));
  d.placa(COLOR, a, -10.6, -9.8, 0.1);         // cara donde sella el carter
  for (const x of [-9.4, 9.4]) for (const y of [-3, -8]) d.cil(COLOR, 1.2, 2.4, [x, y, -18.2], 'z', 16).cil(Y.negroMate, 0.5, 0.1, [x, y, -19.42], 'z', 12);
  return Object.assign(d, { cajas: [[0, -8, 0, 19, 5, 37]] });
}

// Ajustador y balancin de rodillo, en el marco de cada valvula. s: 1 en admision, -1 en escape (hacia afuera).
const AJ = 2.5;
export const kyAjustador = (s) => new Moto().cil(Y.aceroPulido, 0.6, 3, [s * AJ, 3.5, 0], 'y', 22).aro(Y.oscuroMetal, 0.6, 0.05, [s * AJ, 4, 0], 'y', 22).geo(Y.aceroPulido, new THREE.SphereGeometry(0.42, 14, 10), [s * AJ, 5.1, 0]);
export function kyBalancin(s) {
  const d = new Moto();
  lados((k) => d.extr(Y.zinc, contorno([[s * -0.55, 5.8], [s * 0.6, 5.6], [s * 2.9, 5.2], [s * 3, 5.8], [s * 1.9, 6.3], [s * 0.2, 6.4], [s * -0.6, 6.2]], 0.2), k * 0.52 - 0.1, k * 0.52 + 0.1));
  return d.cil(Y.aceroPulido, 0.55, 0.8, [s * 1.05, 6.07, 0], 'z', 26).cil(Y.acero, 0.28, 1.3, [s * 1.05, 6.07, 0], 'z', 14).caja(Y.zinc, [0.9, 0.22, 1], [0, 6, 0]).geo(Y.zinc, new THREE.SphereGeometry(0.55, 14, 8, 0, 6.29, 0, 1.6), [s * AJ, 5.25, 0]);
}

// ---------- Inyeccion en el multiple ----------
const PUERTO = [10.3, H0 + 9.4], GIRO = -24;   // inclinado: la punta mira hacia la valvula de admision
export const kyInyector = () => new Moto().en([...PUERTO, 0], [0, 0, GIRO], (q) => q.cil(Y.negro, 0.62, 2, [0, -0.6, 0], 'y', 20).aro(Y.hule, 0.64, 0.14, [0, -1.1, 0], 'y', 20).cil(Y.acero, 0.42, 0.8, [0, -1.9, 0], 'y', 16).cil(Y.negro, 0.85, 2.4, [0, 1.3, 0], 'y', 20).cil(Y.acero, 0.5, 1.3, [0, 3, 0], 'y', 18).aro(Y.hule, 0.52, 0.15, [0, 3.3, 0], 'y', 20).suave(Y.negro, [2.2, 1.3, 1.5], [1.4, 1.7, 0], 0.25));
export function kyRielInyectores() {           // tubo de baja presion con cuatro copas
  const d = new Moto();
  for (const z of CIL) d.en([...PUERTO, z], [0, 0, GIRO], (q) => q.cil(Y.zinc, 0.8, 1.5, [0, 3.5, 0], 'y', 22).cil(Y.zinc, 0.7, 1, [0, 4.6, 0], 'y', 20));
  const [x, y] = [PUERTO[0] + 5.4 * Math.sin(rad(24)), PUERTO[1] + 5.4 * Math.cos(rad(24))];
  d.cil(Y.zinc, 0.95, 33, [x, y, 0], 'z', 24).cil(Y.zinc, 0.5, 3, [x, y, -17.6], 'z', 16).cil(Y.plastico, 0.95, 1.6, [x, y, -18.4], 'z', 18);
  for (const z of [-8.4, 8.4]) d.suave(Y.zinc, [0.6, 5, 2], [x + 0.9, y - 2.2, z], 0.15).suave(Y.zinc, [2.4, 0.5, 2], [x + 1.6, y - 4.6, z], 0.15).perno([x + 1.9, y - 4.3, z], '+y', 0.4);
  return d;
}
export const kyClipInyector = () => new Moto().en([...PUERTO, 0], [0, 0, GIRO], (q) => q.tubo(Y.acero, [[-0.7, 2.7, 0.75], [0.7, 2.7, 0.9], [1, 3.1, 0], [0.7, 2.7, -0.9], [-0.7, 2.7, -0.75]], 0.09, 24, 6));
