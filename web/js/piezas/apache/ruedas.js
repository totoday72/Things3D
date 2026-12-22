// Rines, discos y transmision final de la Apache. Centro de la rueda en el origen, eje z.
import * as THREE from 'three';
import { contorno, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { Moto, A, lados } from './medidas.js';

const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
export const ARO = 21.6;       // radio del rin de 17 pulgadas

// Rin de aluminio de 10 brazos delgados, en pares, con filete de color.
export function aRin(delantero) {
  const d = redonda(), R = ARO, a = delantero ? 3 : 4.5, m = A.rinNegro;
  d.torno(m, [[R - 2, -a + 0.7], [R + 0.9, -a - 0.3], [R + 1.05, -a + 0.15], [R, -a + 0.7], [R - 1.2, -1], [R - 1.2, 1], [R, a - 0.7], [R + 1.05, a - 0.15], [R + 0.9, a + 0.3],
    [R - 2, a - 0.7], [R - 2.5, a - 1.5], [R - 2.5, -a + 1.5], [R - 2, -a + 0.7]], [0, 0, 0], 'z', 112);
  lados((s) => d.torno(A.filete, [[R - 0.35, s * (a + 0.02)], [R + 0.35, s * (a + 0.26)]], [0, 0, 0], 'z', 112));
  const r0 = delantero ? 3 : 5.4;
  for (let i = 0; i < 5; i++) lados((s) => d.en([0, 0, 0], [0, 0, i * 72 + 90 + s * 11], (q) => {
    const k = s * -1.3;   // cada par se abre hacia el aro
    q.extr(m, contorno([[r0 - 0.4, k - 0.75], [R * 0.6, -0.55], [R - 2.8, s * 0.5 - 0.65], [R - 2, s * 0.8 - 1.2], [R - 2, s * 0.8 + 1.2], [R - 2.8, s * 0.5 + 0.65], [R * 0.6, 0.55], [r0 - 0.4, k + 0.75]], 0.4), -1, 1, 0.35);
  }));
  if (delantero) {
    d.buje(m, 3.5, 2.12, -4.6, 4.6);
    for (let i = 0; i < 5; i++) d.cil(m, 0.95, 4.4, [...polar(5.4, rad(90 + i * 72)), 3.1], 'z', 18);
    d.torno(m, [[3, 1], [6.2, 1], [6.2, 2], [3, 2.4]], [0, 0, 0], 'z', 48);
  } else {
    d.buje(m, 3.4, 2.13, -2, 7.4).torno(m, [[2.6, -1.6], [8, -1.6], [8, -6.4], [7.3, -6.4], [7.3, -2.2], [2.6, -2.2], [2.6, -1.6]].reverse(), [0, 0, 0], 'z', 64);
    d.torno(m, [[2.4, 7], [2.4, 5.4], [6, 1], [6.6, 1.2], [6.6, 1.8], [3.6, 7], [2.4, 7]], [0, 0, 0], 'z', 56);
    for (let i = 0; i < 5; i++) d.cil(m, 0.95, 3.6, [...polar(5, rad(90 + i * 72)), 6.4], 'z', 18).caja(m, [3.8, 0.6, 3.6], [...polar(5.4, rad(36 + i * 72)), -4], [0, 0, 36 + i * 72]);
  }
  return d;
}
// Disco de petalos: 270 mm adelante y 240 mm atras.
export function aDisco(delantero) {
  const d = redonda(), R = delantero ? 13.5 : 12, r = delantero ? 9.6 : 8.4, n = 5, rp = delantero ? 5.4 : 5, z = delantero ? [5.3, 5.75] : [8.3, 8.75];
  const PET = 10, N = 320, s = new THREE.Shape(), dentro = new THREE.Path();
  for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2, o = Math.max(0, Math.cos(a * PET)); const p = polar(R - 0.75 * o ** 3, a); if (i) s.lineTo(...p); else s.moveTo(...p); }
  s.closePath();
  for (let i = 0; i < N; i++) { // cinco brazos unen la pista con la maza
    const g = -i / N * 360, k = Math.abs(((g - 90) * n % 360 + 540) % 360 - 180) / n, w = 11;
    const t = Math.min(1, Math.max(0, (k - w) / 7)), q = 3.8 + (r - 3.8) * t * t * (3 - 2 * t), p = polar(q, rad(g));
    if (i) dentro.lineTo(...p); else dentro.moveTo(...p);
  }
  dentro.closePath(); s.holes.push(dentro);
  for (let i = 0; i < 30; i++) s.holes.push(hueco(0.36, ...polar(r + (R - r) * (0.28 + (i % 3) * 0.2), (i + 0.5) / 30 * Math.PI * 2)));
  for (let i = 0; i < n; i++) s.holes.push(hueco(0.4, ...polar(rp, rad(90 + i * 72))));
  d.extr(A.disco, s, ...z, 0, 5);
  for (let i = 0; i < n; i++) d.allen([...polar(rp, rad(90 + i * 72)), z[1]], '+z', 0.55);
  return d;
}
export function aPortaCorona() {
  const d = redonda();
  d.extr(A.fundicion, conHuecos(circulo(7.6), hueco(2.62)), -7.3, -6.6, 0.12, 40).buje(A.fundicion, 3.7, 2.62, -8.4, -6.8);
  for (let i = 0; i < 5; i++) d.caja(A.fundicion, [3, 0.9, 3.8], [...polar(5.3, rad(i * 72)), -4.9], [0, 0, i * 72]).cil(A.fundicion, 0.95, 0.7, [...polar(5.8, rad(i * 72 + 36)), -7.6], 'z', 18);
  return d;
}
export function aCorona() {
  const d = redonda(), h = [];
  for (let i = 0; i < 5; i++) h.push(hueco(0.45, ...polar(5.8, rad(i * 72 + 36))), hueco(0.8, ...polar(6.2, rad(i * 72))));
  d.engrane(A.acero, 43, 8.7, -8.55, -7.95, [0, 0], 7.4, { alto: 0.75, recto: false }).extr(A.acero, conHuecos(circulo(7.5), hueco(4), ...h), -8.55, -7.95, 0, 40);
  for (let i = 0; i < 5; i++) d.perno([...polar(5.8, rad(i * 72 + 36)), -8.55], '-z', 0.55);
  return d;
}
export function aTensorCadena(s) { return new Moto().extr(A.zinc, conHuecos(contorno([[-4.4, -1.6], [2.4, -1.6], [2.4, 1.6], [-4.4, 1.6]], 0.4), hueco(0.95)), ...(s > 0 ? [12.65, 13.05] : [-13.05, -12.65])).caja(A.zinc, [0.4, 3, 2.4], [-4.8, 0, s * 11.6]).cil(A.zinc, 0.38, 4.4, [-4.4, 0, s * 11.4], 'x', 14).cil(A.zinc, 0.7, 0.6, [-5.6, 0, s * 11.4], 'x', 6); }
export function aCauchoMaza() { // juego de cinco cuñas
  const d = new Moto(), g = new THREE.Shape();
  g.absarc(0, 0, 7, rad(-29), rad(29), false); g.absarc(0, 0, 3.6, rad(27), rad(-27), true); g.closePath();
  for (let i = 0; i < 5; i++) d.en([0, 0, 0], [0, 0, i * 72], (q) => q.extr(A.hule, g, -5.9, -2.3, 0.3));
  return d;
}
