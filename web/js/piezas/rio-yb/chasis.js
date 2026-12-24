// Frenos de tambor y ruedas de 16 pulgadas del Rio hatchback. Lo demas del chasis se comparte con el sedan.
import * as THREE from 'three';
import { contorno, hueco, polar, rad } from './../moto/forma.js';
import { krGoma } from './../rio/chasis.js';
import { Y, Moto, lados, redonda } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));

// ---------- Freno de tambor: z = 0 queda a 66 cm del centro del auto y +z hacia afuera ----------
const R = 10.15;                               // radio interior del tambor, de 8 pulgadas
export function kyPlatoFreno() {
  const d = redonda(); d.torno(Y.oscuroMetal, [[5.2, 0], [6.8, 0], [7.8, 2.9], [10.2, 3.2], [10.75, 4.6], [10.6, 4.7], [10.1, 3.45], [7.7, 3.15], [6.7, 0.25], [5.2, 0.25], [5.2, 0]], [0, 0, 0], 'z', 64);
  for (let i = 0; i < 4; i++) d.perno([...polar(6, i * Math.PI / 2 + 0.78), 0.2], '+z', 0.42);
  d.suave(Y.hierro, [3.6, 2, 2.6], [0, -8.4, 4.4], 0.3).cil(Y.hule, 0.9, 0.5, [-5, -7, 3], 'z', 18);
  for (const a of [35, 90, 145, 215, 270, 325]) d.suave(Y.aceroPulido, [1.4, 1, 0.3], [...polar(9, rad(a)), 3.4], 0.1, [0, 0, a]);
  return d;
}
export function kyZapata(s) {                  // s: 1 la de adelante, -1 la de atras
  const d = new Moto(), aro = (r0, r1, a, z0, z1, m) => { const q = new THREE.Shape(), g = s > 0 ? 0 : Math.PI; q.absarc(0, 0, r1, g - rad(a), g + rad(a), false); q.absarc(0, 0, r0, g + rad(a), g - rad(a), true); q.closePath(); d.extr(m, q, z0, z1, 0.03, 34); };
  aro(9.5, 9.66, 66, 5, 8.2, Y.cuadro); aro(9.67, 10.05, 54, 5.1, 8.1, Y.balata);
  const g = tira(20, (t) => polar(9.55, rad(-66 + 132 * t))).map(([x, y]) => [s * x, y]), h = tira(20, (t) => polar(7.2 - 0.9 * Math.sin(Math.PI * t), rad(68 - 136 * t))).map(([x, y]) => [s * x, y]);
  const w = contorno([...g, ...h], 0.1); w.holes.push(hueco(0.5, s * 8.1, 0), hueco(0.35, s * 6.2, 5), hueco(0.35, s * 5.4, -6)); d.extr(Y.cuadro, w, 6.4, 6.75, 0.04, 20);
  return d;
}
export const kyCilindroRueda = () => new Moto().cil(Y.hierro, 1.35, 4.6, [0, 7.9, 5.3], 'x', 28).suave(Y.hierro, [4, 3, 1.6], [0, 7.9, 3.9], 0.4).cil(Y.hule, 1.25, 0.7, [2.6, 7.9, 5.3], 'x', 22).cil(Y.hule, 1.25, 0.7, [-2.6, 7.9, 5.3], 'x', 22).cil(Y.aceroPulido, 0.6, 7, [0, 7.9, 5.3], 'x', 18).cil(Y.zinc, 0.42, 2.4, [1, 8.4, 2.2], 'z', 6).cil(Y.hule, 0.5, 1, [1, 8.4, 1], 'z', 12).cil(Y.zinc, 0.55, 1.4, [-1, 7.6, 2.4], 'z', 6);
export function kyAjustadorFreno() {           // barra que se alarga sola a medida que la balata se gasta
  const d = new Moto(); d.cil(Y.zinc, 0.42, 9.4, [0, 5.4, 6.6], 'x', 16).cil(Y.acero, 0.6, 4, [-2.4, 5.4, 6.6], 'x', 18).en([1.4, 5.4, 6.6], [0, 90, 0], (q) => q.engrane(Y.acero, 16, 1, -0.2, 0.2, [0, 0], 0.4, { alto: 0.2, recto: true }));
  lados((s) => d.caja(Y.zinc, [1.6, 1.3, 0.24], [s * 5.2, 5.4, 6.3]).caja(Y.zinc, [1.6, 1.3, 0.24], [s * 5.2, 5.4, 6.95])); return d.caja(Y.acero, [2.8, 0.5, 0.16], [2.6, 6.2, 7.2], [0, 0, -24]);
}
export function kyResorteFreno(y, w) {         // une las dos zapatas de lado a lado
  const d = new Moto(); d.en([0, y, 7.2], [0, 0, 90], (q) => q.resorte(Y.acero, 0.42, -w * 0.45, w * 0.45, 12, 0.11)); lados((s) => d.tubo(Y.acero, [[s * w * 0.45, y + 0.3, 7.2], [s * (w - 0.3), y, 7.2], [s * w, y, 6.7]], 0.11, 12, 6)); return d;
}
export function kyPalancaTambor() {            // la jala el cable del freno de mano
  const s = contorno([[-6.9, 6], [-5.6, 6.2], [-5.4, 1], [-4.6, -5], [-3, -7], [-3.8, -7.8], [-6, -5.4], [-6.8, 1]], 0.5); return new Moto().extr(Y.zinc, s, 5.8, 6.1, 0.04).cil(Y.aceroPulido, 0.5, 1.4, [-6.2, 5, 6.2], 'z', 18).cil(Y.acero, 0.34, 1.2, [-3.4, -7.3, 5.8], 'z', 14);
}
export const kySujetaZapata = () => { const d = new Moto(); d.cil(Y.acero, 0.16, 4.8, [0, 0, 5.2], 'z', 10).cil(Y.acero, 0.4, 0.2, [0, 0, 2.9], 'z', 14).cil(Y.zinc, 0.75, 0.2, [0, 0, 7.5], 'z', 20); return d.en([0, 0, 6.8], [90, 0, 0], (q) => q.resorte(Y.acero, 0.5, 0, 0.7, 3, 0.1)); };
export function kyTambor() {
  const d = redonda(); d.torno(Y.tambor, [[3.1, 11.4], [9.6, 11.4], [10.15, 10.8], [10.15, 5.1], [10.95, 5.1], [10.95, 6.2], [11.3, 6.3], [11.3, 7], [10.9, 7.1], [10.9, 11], [10.3, 12], [3.1, 12], [3.1, 11.4]], [0, 0, 0], 'z', 72);
  d.torno(Y.disco, [[10.14, 5.2], [10.14, 10.7]], [0, 0, 0], 'z', 72); for (let i = 0; i < 4; i++) d.cil(Y.negroMate, 0.7, 0.06, [...polar(5, i * Math.PI / 2 + Math.PI / 4), 12.02], 'z', 14); for (const a of [0, 180]) d.cil(Y.zinc, 0.45, 0.16, [...polar(5, rad(a)), 12.05], 'z', 6);
  return d;
}

// ---------- Ruedas ----------
const RA = 20.3;                               // radio del asiento, 16 pulgadas
export function kyRin() {                      // cinco rayos dobles que se abren en horquilla hacia el aro
  const d = redonda();
  d.torno(Y.rinA, [[RA + 1.3, 7.8], [RA + 1.5, 8.1], [RA + 0.1, 8.1], [RA - 0.7, 7.4], [RA - 1, 4.8], [RA - 1.5, 0], [RA - 1.3, -6.8], [RA + 1.3, -7.7], [RA + 1.5, -8], [RA + 0.1, -8], [RA - 0.4, -7], [RA, -3], [RA - 0.6, 0], [RA, 5.2], [RA + 0.2, 7.2], [RA + 1.3, 7.8]], [0, 0, 0], 'z', 96);
  const alto = (r) => 5.6 + 1.7 * Math.min(1, Math.max(0, (r - 3.5) / 9)) - 0.5 * Math.max(0, (r - 15) / 5), rayo = (ps, ws) => { // ps: [radio, angulo]; ws: medio ancho
    const p = ps.map(([r, a]) => polar(r, rad(a))); d.piel(Y.rinA, ps.map(([r], i) => { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]), n = [-(b[1] - a[1]) / l, (b[0] - a[0]) / l], z = alto(r), w = ws[i]; return [[-w * 1.15, z - 2.4], [-w, z - 0.35], [-w * 0.6, z], [w * 0.6, z], [w, z - 0.35], [w * 1.15, z - 2.4]].map(([u, h]) => [p[i][0] + n[0] * u, p[i][1] + n[1] * u, h]); }));
  };
  for (let i = 0; i < 5; i++) for (const s of [-1, 1]) {
    const c = i * 72 + 90, f = (r, a) => [r, c + s * a];
    rayo([f(3.4, 30), f(6, 21), f(9, 17.4), f(12, 16)], [1.1, 0.95, 0.85, 0.95]);
    rayo([f(11.4, 16.2), f(14, 12), f(17, 8.8), f(19.4, 7.2)], [0.62, 0.55, 0.6, 0.85]);
    rayo([f(11.4, 15.8), f(14, 20.6), f(17, 24.6), f(19.4, 26.8)], [0.62, 0.55, 0.6, 0.85]);
  }
  d.torno(Y.rinA, [[3, 2.8], [7, 2.8], [7, 4.4], [6, 6], [3, 6.2], [3, 2.8]], [0, 0, 0], 'z', 48);
  for (let i = 0; i < 4; i++) { const p = polar(5, i * Math.PI / 2 + Math.PI / 4); d.torno(Y.rinA, [[1.9, 4.8], [1.7, 6.3], [1.3, 6.3], [1.3, 5]], [...p, 0], 'z', 22).cil(Y.negroMate, 1.3, 0.1, [...p, 6.12], 'z', 18); }
  return d;
}
export function kyLlanta() { const d = krGoma(redonda(), 31.05, 19.5, 66, RA); lados((s) => d.aro(Y.hule, RA + 6.8, 0.16, [0, 0, s * 9.6], 'z', 80)); return d; }
