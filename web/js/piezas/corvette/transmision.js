// Embrague, tubo de torsion, caja T56, diferencial y semiejes del Corvette 1998.
// La caja va atras, unida al diferencial; el tubo la une con el motor. Marco vCaja: z = 0 en el frente de la caja.
import * as THREE from 'three';
import { circulo, hueco, conHuecos, polar } from './../moto/forma.js';
import { C, Moto, par, lados, redonda } from './medidas.js';

const A = C.fundicionClara, TAU = Math.PI * 2;
const vuelta = (n, f) => Array.from({ length: n }, (_, i) => f(i / n * TAU, i));

export function cvCampana() {                  // en el marco del motor
  const d = new Moto(), a = (r, z, k = 0.96) => vuelta(48, (t) => { const [x, y] = polar(r, t); return [x, y < 0 ? y * k : y, z]; });
  d.piel(A, [a(19.8, -24.8), a(19.8, -25.8), a(18.9, -26.6), a(18.4, -32), a(15.6, -37), a(10.4, -41), a(10.4, -42), a(9.4, -42), a(9.6, -40.6), a(14.8, -36.4), a(17.6, -31.6), a(18.8, -24.8), a(19.8, -24.8)], { tapas: false });
  for (let i = 0; i < 10; i++) d.perno([...polar(19, i * TAU / 10 + 0.3).map((v, k) => (k && v < 0 ? v * 0.96 : v)), -25.9], '-z', 0.6); for (let i = 0; i < 10; i++) d.en([0, 0, 0], [0, 0, i * 36 + 12], (q) => q.en([16.4, 0, -35], [0, 40, 0], (w) => w.caja(A, [0.9, 0.7, 10], [1, 0, 0]))); return d;
}
export function cvTuboTorsion() {              // une el motor con la caja y mantiene los dos en linea
  const d = new Moto(); d.torno(A, [[6, 1.4], [10, 1.4], [10, 0], [6, 0], [5.4, 8], [5.2, 60], [5.4, 124], [6.6, 133], [10, 133.6], [10, 135], [6, 135], [5, 125], [4.8, 60], [5, 8], [6, 1.4]], [0, 0, 0], 'z', 48);
  for (const z of [0.2, 134.8]) for (let i = 0; i < 8; i++) d.perno([...polar(8.8, i * TAU / 8), z ? z : 0], z < 1 ? '+z' : '-z', 0.55); for (let i = 0; i < 6; i++) d.en([0, 0, 0], [0, 0, i * 60], (q) => { q.caja(A, [2.4, 0.5, 10], [6.6, 0, 6]).caja(A, [2.4, 0.5, 9], [6.8, 0, 129]); }); return d.suave(A, [9, 4, 12], [0, -6.4, 40], 0.8);
}
export const cvFlecha = () => { const d = redonda(); d.cil(C.aluminio, 3, 110, [0, 0, 67], 'z', 36).cil(C.aceroPulido, 1.6, 134, [0, 0, 66], 'z', 24); for (const z of [11, 123]) d.torno(C.aluminio, [[1.6, z - 1], [4.2, z - 0.6], [4.2, z + 0.6], [1.6, z + 1]], [0, 0, 0], 'z', 36); return d; };
export const cvCople = () => { const d = redonda(); d.torno(C.hule, [[1.8, -1.3], [4.3, -1.3], [4.5, 0], [4.3, 1.3], [1.8, 1.3], [1.8, -1.3]], [0, 0, 0], 'z', 40); for (let i = 0; i < 6; i++) d.cil(C.zinc, 0.55, 3.4, [...polar(3.2, i * TAU / 6), 0], 'z', 14); return d; };
export function cvPlacaTras() { const d = new Moto(); d.extr(A, conHuecos(circulo(11), hueco(3.6)), -0.6, 0.6, 0.15, 44); for (let i = 0; i < 8; i++) d.perno([...polar(10, i * TAU / 8 + 0.2), 0.6], '+z', 0.5); return d; }
// Diferencial. Ejes del auto; origen en el centro de las ruedas traseras.
export function cvCarcasaDif() {
  const d = new Moto(); d.torno(A, [[9.6, 24.6], [10.6, 24.6], [10.6, 23], [8.4, 21], [8, 14], [11, 10], [13, 6], [13, -4], [12.2, -6], [11.4, -6], [12, -4], [12, 6], [10, 9.6], [7, 13.6], [7.4, 21.6], [9.6, 24.6]], [0, 0, 0], 'x', 48);
  lados((s) => d.torno(A, [[9.6, s * 9], [8.4, s * 11], [5, s * 13], [5, s * 15.4], [3.8, s * 15.4], [3.8, s * 13], [7.6, s * 10.4], [8.8, s * 8.4]], [0, 0, 0], 'z', 44));
  for (let i = 0; i < 10; i++) d.en([0, 0, 0], [i * 36 + 10, 0, 0], (q) => q.caja(A, [12, 2.6, 0.7], [15, 9, 0])); return d.suave(A, [8, 4, 24], [-2, 12.6, 0], 0.9).cil(C.zinc, 1.4, 1, [6, -4, 12], 'z', 6);
}
export function cvTapaDif() { const d = new Moto(), c = (x, k) => vuelta(44, (g) => [x, Math.sin(g) * 12.6 * k, Math.cos(g) * 12.6 * k]); d.piel(A, [c(-6.1, 1), c(-7.2, 1), c(-7.4, 0.9), c(-10.6, 0.84), c(-12.6, 0.62), c(-13, 0.1)]); for (let i = 0; i < 10; i++) d.perno([-7.3, ...polar(12, i * TAU / 10 + 0.2)], '-x', 0.5); for (let i = -4; i < 5; i++) d.caja(A, [2.6, 14, 0.5], [-12.4, 0, i * 1.9]); return d; }
export const cvEmbragueDif = () => { const d = redonda(); for (let i = 0; i < 9; i++) d.buje(i % 2 ? C.acero : C.balata, i % 2 ? 4.1 : 3.9, 2, i * 0.2, i * 0.2 + 0.17); return d; };
export const cvBridaDif = par(() => { const d = new Moto(); d.cil(C.aceroPulido, 1.7, 14, [0, 0, 10], 'z', 28).engrane(C.aceroPulido, 28, 1.8, 3.4, 7, [0, 0], 0.8, { alto: 0.16 }).torno(C.hierro, [[1.6, 15.6], [3.6, 15.6], [3.6, 17], [5.6, 17.4], [5.6, 18.6], [0, 18.6]], [0, 0, 0], 'z', 40); return d; });
const JUNTA = { int: [18.8, 28], ext: [54, 62] };
export const cvJuntaInt = par(() => { const d = new Moto(), [a, b] = JUNTA.int; d.torno(C.hierro, [[0, a], [5.4, a], [5.4, b], [4.9, b], [4.9, a + 1], [0, a + 1]], [0, 0, 0], 'z', 44); for (let i = 0; i < 6; i++) d.perno([...polar(4.4, i * TAU / 6), a], '-z', 0.42); return d; });
export const cvTripode = par(() => { const d = new Moto(), z = 24; d.buje(C.aceroPulido, 2, 1.3, z - 1.3, z + 1.3); for (let i = 0; i < 3; i++) d.en([0, 0, z], [0, 0, i * 120], (q) => q.cil(C.aceroPulido, 0.9, 2, [2.6, 0, 0], 'x', 18).cil(C.aceroPulido, 1.6, 1.6, [3.7, 0, 0], 'x', 28)); return d; });
export const cvSemieje = par(() => new Moto().cil(C.acero, 1.45, 37, [0, 0, 41], 'z', 28).engrane(C.aceroPulido, 28, 1.42, 22.6, 25.4, [0, 0], 0.7, { alto: 0.14 }).engrane(C.aceroPulido, 28, 1.42, 56.6, 59.4, [0, 0], 0.7, { alto: 0.14 }));
export const cvJuntaExt = par(() => new Moto().tornoSuave(C.hierro, [[4.4, 54], [4.9, 55], [4.9, 59], [4.2, 61.6], [2.6, 62.6], [1.7, 63]], [0, 0, 0], 'z', 44).cil(C.aceroPulido, 1.55, 10, [0, 0, 67], 'z', 28).engrane(C.aceroPulido, 33, 1.62, 63.6, 70, [0, 0], 0.8, { alto: 0.16 }).cil(C.aceroPulido, 1.1, 3, [0, 0, 72.6], 'z', 20));
export const cvFuelleEje = par((ext) => { const p = [], [a, b, r] = ext ? [53.8, 45, 4.8] : [28, 37, 5.3], n = 6; for (let i = 0; i <= n * 2; i++) { const t = i / (n * 2), q = r + (1.9 - r) * t; p.push([i % 2 ? q * 0.82 : q, a + (b - a) * t]); } return new Moto().tornoSuave(C.hule, p, [0, 0, 0], 'z', 40).aro(C.acero, r + 0.12, 0.18, [0, 0, a + (b - a) * 0.05], 'z', 40).aro(C.acero, 1.9, 0.16, [0, 0, b], 'z', 30); });
export const cvPalanca = () => new Moto().tubo(C.cuadro, [[0, 0, 0], [-0.4, 6, 0], [-3, 13, 0.3], [-4, 18, 0.4]], 0.75, 40, 14).geo(C.aceroPulido, new THREE.SphereGeometry(1.7, 24, 16), [0, 1, 0]);
export const cvTorreta = () => { const d = new Moto(); d.suave(A, [22, 2, 9], [0, 0, 0], 0.6).torno(A, [[4, 1], [3.4, 4], [2.4, 4], [2.4, 1]], [6, 0, 0], 'y', 32); for (const x of [-9, 0]) lados((s) => d.perno([x, 1, s * 3.6], '+y', 0.42)); return d; };
