// Porton trasero del Rio hatchback: lamina, vidrio, aleron, limpiador y lo que lo sostiene.
import * as THREE from 'three';
import { contorno, rect } from './../moto/forma.js';
import { Y, Moto, par, lados, suave, tira, huecoDe, ATRAS, bordePorton, zC, cola, COLA, qDe, techo, techoW, FIN_TECHO } from './medidas.js';

const sim = (pts) => [...pts, ...[...pts].reverse().map(([z, y]) => [-z, y])];
const enCola = (z, y, k = 0) => { const p = cola(qDe(cola, z || 0.001, y), y); return [p[0] + k, y, p[2]]; };
const VIDRIO = [[45.6, 132], [49.6, 125], [53, 115], [55, 108], [54, 105.4], [47, 104], [24, 103], [0, 102.8]];
const orilla = (k) => sim([...VIDRIO.slice(0, -1).map(([z, y]) => [z + k, y + (y < 107 ? -k : y > 130 ? k : 0)])]);
const aCola = (pts) => pts.map(([z, y]) => zC(z, y));

export function kyPorton() {
  const d = new Moto(), op = { paso: 3.4, dentro: ATRAS };
  const fuera = [136, 125, 115, 107, 102, 94, 86, 80, 76].map((y) => [bordePorton(y), y]);
  const s = contorno(aCola(sim([...fuera, [44.4, 75], [24, 74.8]])), 0.6); s.holes.push(huecoDe(aCola(orilla(-1.6)), 1.4));
  d.lamina(Y.pintura, s, (q, y) => { const p = cola(q, y), k = 0.9 * suave((82 - y) / 4) * suave((44 - Math.abs(p[2])) / 6); return [p[0] + k, y, p[2]]; }, { ...op, canto: 2.4 });
  // Refuerzo interior, con huecos de acceso
  const r = contorno([[-46, 78], [46, 78], [50, 100], [-50, 100]], 4); r.holes.push(huecoDe([[-38, 82], [-10, 82], [-10, 96], [-40, 96]], 3), huecoDe([[10, 82], [38, 82], [40, 96], [10, 96]], 3));
  d.lamina(Y.imprimado, r, (z, y) => enCola(z, y, 6), { canto: 0, paso: 8, dentro: ATRAS });
  lados((k) => d.tubo(Y.imprimado, [[bordePorton(102) - 3, 102], [bordePorton(115) - 4, 115], [bordePorton(132) - 4, 132]].map(([z, y]) => { const p = enCola(z, y, 4); p[2] *= k; return p; }), 2, 24, 10));
  return Object.assign(d, { cajas: [[-184, 88, 0, 10, 28, 100], [-172, 134, 0, 8, 5, 90]] });
}
const formaVidrio = (k) => contorno(aCola(orilla(k)), 3);
export function kyLuneta() {                   // vidrio con franja negra en la orilla y hilos calefactores
  const d = new Moto().lamina(Y.vidrioOsc, formaVidrio(0), cola, { paso: 5, canto: 0.6, alza: 0.25, dentro: ATRAS });
  const f = formaVidrio(-0.2); f.holes.push(new THREE.Path(formaVidrio(-3.4).getPoints(8).reverse())); d.lamina(Y.negroMate, f, cola, { paso: 5, canto: 0, alza: -0.35, dentro: ATRAS });
  for (let i = 0; i < 9; i++) { const y = 108 + i * 2.4, w = bordePorton(y) - 7; d.tubo(Y.naranja, tira(16, (t) => enCola(-w + 2 * w * t, y, 0.35)), 0.06, 28, 4); }
  return d;
}
export function kyMolduraLuneta() { const p = formaVidrio(0.3).getPoints(5).map((q) => cola(q.x, q.y)); return new Moto().tubo(Y.hule, p, 0.4, 170, 6); }
const LARGO_A = 21;                            // vuelo del aleron desde el techo
export function kyAleron() {                   // sigue la linea del techo y tapa el borde del vidrio
  const d = new Moto(), W = 24, borde = (t) => { const u = 2 * t - 1; return u * techoW(FIN_TECHO); };
  const sale = (z) => LARGO_A - 4.6 * (Math.abs(z) / 50) ** 2.4;
  const an = (k) => tira(W, (t) => { const z = borde(t), x = FIN_TECHO - 0.6 - sale(z) * k, p = techo(x, z * (1 - 0.06 * k)); return [p[0], p[1] + 0.8 * k * k, p[2]]; });
  const filas = tira(8, an); for (let i = 0; i < 8; i++) d.entre(Y.pintura, filas[i], filas[i + 1], 0, [-150, 60, 0]);
  const abajo = tira(W, (t) => { const z = borde(t) * 0.94; return [COLA(133.4) + 0.4 + 5 * (Math.abs(z) / 50) ** 2.6, 133.2 - 1.6 * (Math.abs(z) / 50) ** 2, z]; }), canto = filas[8].map(([x, y, z]) => [x + 0.2, y - 1.5, z]);
  d.entre(Y.pintura, filas[8], canto, 0, ATRAS).entre(Y.pintura, canto, abajo, 0, [-150, 200, 0]);
  lados((s) => { const i = s > 0 ? W : 0, lado = tira(8, (k) => filas[Math.round(k * 8)][i]), pie = lado.map(([x, y, z], j) => { const yy = y - 2.4 - 3.4 * j / 8; return [x, yy, z + s * (1.8 + 0.6 * j / 8)]; }); d.entre(Y.pintura, lado, pie, 0.4, ATRAS); });
  return d;
}
export function kyTercerStop() { const z = 13, x = FIN_TECHO - LARGO_A + 0.6, y = techo(x, 0)[1] + 0.2; return new Moto().suave(Y.plastico, [5, 1.8, z * 2], [x + 3, y - 1, 0], 0.5).suave(Y.rojoLente, [0.8, 1.7, z * 2 - 1.4], [x + 0.3, y - 0.9, 0], 0.35); }
export function kyManijaPorton() {             // hueco con el pulsador, bajo el emblema
  const [x] = enCola(0, 87), d = new Moto(); d.suave(Y.negroMate, [1.4, 3.6, 15], [x + 0.3, 86.8, 0], 1.2).suave(Y.pintura, [1.8, 1.4, 14], [x - 0.3, 88.7, 0], 0.6).suave(Y.hule, [0.8, 1.5, 7], [x - 0.6, 86.8, 0], 0.4);
  return d.suave(Y.plastico, [4, 4, 9], [x + 3, 87, 0], 0.6);
}
export const kyForroPorton = () => {           // tapizado interior, con la manija para cerrar
  const s = contorno([[-46, 77.4], [46, 77.4], [50, 100.6], [-50, 100.6]], 4), d = new Moto(); s.holes.push(huecoDe([[-30, 80], [-20, 80], [-20, 85], [-30, 85]], 1.4));
  d.lamina(Y.interiorOscuro, s, (z, y) => enCola(z, y, 7.4 + 1.6 * suave((y - 80) / 6) * suave((98 - y) / 6)), { canto: 1, paso: 6, dentro: [-300, 90, 0] });
  return d.suave(Y.negroMate, [2, 4, 9], [enCola(-25, 82.5)[0] + 6.4, 82.5, -25], 0.8);
};
export const kyForroMarco = par(() => { const f = (k, h) => tira(12, (t) => { const y = 102 + 30 * t; return enCola(bordePorton(y) - k, y, h); }); return new Moto().entre(Y.interiorOscuro, f(1.6, 6), f(7.4, 5), 0.5, [-300, 110, 0]); });
export const kyBisagraPorton = par(() => { const y = techo(FIN_TECHO, 34)[1]; return new Moto().suave(Y.chasis, [9, 1, 4.4], [-143.6, y - 2.6, 34], 0.3).cil(Y.galvanizado, 0.8, 5, [-150, y - 2.4, 34], 'z', 16).tubo(Y.chasis, [[-150, y - 2.4, 34], [-154, y - 3.6, 34], [-161, y - 3.4, 34]], 0.9, 16, 10).perno([-145.6, y - 2, 34], '+y', 0.5).perno([-141.6, y - 2, 34], '+y', 0.5); });
export function kyEmpaquePorton() { // rodea la boca de carga
  const p = sim([...[131, 122, 112, 104, 94, 84, 77].map((y) => [bordePorton(y) - 2.4, y]), [40, 73.4], [20, 73]]).map(([z, y]) => enCola(z, y, 7)); return new Moto().tubo(Y.hule, [...p, p[0]], 0.85, 200, 8);
}
export function kyMotorLimpiaTras() { const [x] = enCola(0, 99.4), d = new Moto(); return d.suave(Y.aluminio, [6, 6, 12], [x + 6.6, 97, -3], 1).cil(Y.negroMate, 2.6, 9, [x + 7, 96.4, 6.4], 'z', 28).cil(Y.aceroPulido, 0.6, 7, [x + 3, 99.4, -5], 'x', 16).suave(Y.zinc, [1, 3, 20], [x + 9.6, 98, 0], 0.3); }
export function kyPlumillaTras() { // brazo corto que descansa acostado en la base del vidrio
  const e = (z, y, h) => enCola(z, y, -h), d = new Moto(), a = -5; d.suave(Y.plastico, [3.4, 4, 5], e(a, 101.6, 1.2), 1.2).tubo(Y.plastico, [e(a, 102, 2.2), e(a + 6, 105, 2.4), e(a + 16, 107.6, 2)], 0.8, 20, 10);
  return d.tubo(Y.hule, tira(8, (t) => e(a - 6 + 34 * t, 105.6 + 2.6 * t, 0.8)), 0.45, 30, 6).tubo(Y.negroMate, tira(8, (t) => e(a - 4 + 30 * t, 106 + 2.4 * t, 1.5)), 0.5, 30, 6);
}
export function kyBandeja() {                  // repisa rigida que tapa el equipaje y sube con el porton
  const d = new Moto(), s = contorno([[-122, -51], [-122, 51], [-140, 51.6], [-160, 49], [-168, 44], [-172, 0], [-168, -44], [-160, -49], [-140, -51.6]], 3);
  d.lamina(Y.interiorOscuro, s, (x, z) => [x, 98.6 + 0.6 * suave((Math.abs(z) - 40) / 6), z], { canto: 2.2, paso: 10, dentro: [-140, 40, 0] }); for (const x of [-132, -146, -160]) d.caja(Y.negroMate, [0.6, 0.3, 76], [x, 98.8, 0]); return d;
}
