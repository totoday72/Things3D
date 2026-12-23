// Ruedas, bloqueos y desconexion de la barra estabilizadora de la Rubicon de las fotos.
import * as THREE from 'three';
import { impreso } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, polar } from './../moto/forma.js';
import { Moto, lados, redonda } from './../jeep/medidas.js';
import { R, LARGO } from './medidas.js';

const TAU = Math.PI * 2, tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));

// Letras en relieve blanco sobre el costado de la llanta. textos: [texto, angulo del centro en grados].
function rotulo(clave, textos, r0, r1, z, tam) {
  const N = 1024, m = impreso(clave, N, N, (c) => {
    c.font = `900 ${tam}px Arial, sans-serif`; c.textAlign = 'center'; c.lineWidth = tam * 0.09; c.strokeStyle = '#e9e9e4';
    for (const [t, g] of textos) { const r = (r0 + r1) / 2 / r1 * N / 2, paso = [...t].map((l) => c.measureText(l).width + tam * 0.14), total = paso.reduce((a, b) => a + b, 0); let s = -total / 2;
      [...t].forEach((l, i) => { const a = (s + paso[i] / 2) / r - g * Math.PI / 180 + Math.PI / 2; s += paso[i]; c.save(); c.translate(N / 2 + Math.cos(a - Math.PI / 2) * r, N / 2 + Math.sin(a - Math.PI / 2) * r); c.rotate(a); c.strokeText(l, 0, 0); c.restore(); }); }
  }, { transparent: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });
  const g = new THREE.RingGeometry(r0, r1, 96, 6), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) p.setZ(i, z(Math.hypot(p.getX(i), p.getY(i))) + 0.12); g.computeVertexNormals(); return [m, g];
}

// ---------- Rin 20 x 10 y llanta 33x12.50 R20. z = 0 es la cara que apoya en la maza; + hacia afuera ----------
const RA = 25.4, ZC = 1.9, RL = 41.7, AN = 31.8;
export function rkRin() { // profundo, negro, con diez aspas maquinadas en espiral
  const d = redonda(), z = (v) => ZC + v, M = R.rinNegro;
  d.torno(M, [[RA + 1.7, 12.8], [RA + 0.4, 12.6], [RA - 1.6, 11.6], [RA - 2.4, 9], [RA - 3, 2], [RA - 3.4, -4], [RA - 1.6, -10], [RA, -12.6], [RA + 1.7, -12.8], [RA + 1.7, -13.4], [RA - 0.8, -13.2], [RA - 2.6, -10], [RA - 4.4, -4], [RA - 4, 2], [RA - 3.4, 9]].map(([r, v]) => [r, z(v)]), [0, 0, 0], 'z', 96);
  d.torno(M, [[RA - 1.8, z(11.6)], [RA - 1.4, z(12.8)], [RA + 1, z(13.4)], [RA + 1.8, z(13)]], [0, 0, 0], 'z', 96);
  for (let i = 0; i < 24; i++) d.cil(R.acero, 0.34, 0.5, [...polar(RA - 0.1, i * TAU / 24), z(13.3)], 'z', 10);
  // Cinco brazos que se abren en dos puntas curvas; la cara va maquinada
  const punto = (r, a) => polar(r, a);
  for (let i = 0; i < 5; i++) for (const [giro, fin] of [[0.1, 0.5], [0.1, -0.12]]) {
    const n = 14, eje = (t) => [6.4 + (RA - 9.2) * t, i * TAU / 5 + giro + (fin - giro) * t ** 1.3 + 0.42 * t], cara = (t) => 5.4 + 3 * Math.sin(Math.min(1, t * 1.15) * Math.PI) * 0.7 - 1.6 * t;
    const w = (t) => (1.7 - 0.5 * t) + (t > 0.8 ? (t - 0.8) * 5 : 0);
    const an = (t, k, za, zb) => { const [r, a] = eje(t), [x, y] = punto(r, a), [x2, y2] = punto(r + 0.2, a + (fin - giro) * 0.02 + 0.006), l = Math.hypot(x2 - x, y2 - y), nx = -(y2 - y) / l, ny = (x2 - x) / l, q = w(t) * k; return [[x + nx * q, y + ny * q, za], [x + nx * q, y + ny * q, zb], [x - nx * q, y - ny * q, zb], [x - nx * q, y - ny * q, za]]; };
    d.piel(M, tira(n, (t) => an(t, 1, cara(t) - 4.4, cara(t)))).piel(R.maquinado, tira(n, (t) => an(t, 0.8, cara(t) - 0.1, cara(t) + 0.12)));
  }
  const cubo = conHuecos(circulo(9.4), hueco(3.58), ...Array.from({ length: 5 }, (_, i) => hueco(1.3, ...polar(6.35, i * TAU / 5 + Math.PI / 2 + TAU / 10))));
  d.extr(M, cubo, 0, 3.4, 0.4, 40); return d.cil(R.negroMate, 0.5, 3.4, [RA - 4.6, 0, z(9)], 'z', 12); }
export const rkTapaRin = () => { // taza alta con cara dorada
  const d = redonda(); d.torno(R.rinNegro, [[5, 0.6], [5, 6], [4.6, 9.6], [3.9, 10.4], [3.5, 10.4]], [0, 0, 0], 'z', 40).cil(R.dorado, 3.6, 0.4, [0, 0, 10.3], 'z', 40); for (let i = 0; i < 5; i++) d.en([0, 0, 0], [0, 0, i * 72 + 18], (q) => q.suave(R.rinNegro, [2.4, 1.6, 6], [5, 0, 5], 0.4));
  return d.suave(R.rojo, [4.6, 1, 0.16], [0, 0, 10.56], 0.05).suave(R.rojo, [1.1, 3.6, 0.16], [0, 0, 10.56], 0.05); };
const PERFIL = [[-0.38, 0.02], [-0.44, 0.1], [-0.5, 0.4], [-0.505, 0.6], [-0.49, 0.8], [-0.455, 0.9], [-0.34, 0.92], [0, 0.93], [0.34, 0.92], [0.455, 0.9], [0.49, 0.8], [0.505, 0.6], [0.5, 0.4], [0.44, 0.1], [0.38, 0.02]];
const costadoZ = (ra, h, w, zc) => (r) => { const v = (r - ra) / h, l = PERFIL.filter(([u]) => u > 0.35).map(([u, k]) => [k, u]).sort((a, b) => a[0] - b[0]); let i = 0; while (i < l.length - 2 && v > l[i + 1][0]) i++; const t = Math.min(1, Math.max(0, (v - l[i][0]) / (l[i + 1][0] - l[i][0]))); return zc + w * (l[i][1] + (l[i + 1][1] - l[i][1]) * t); };
export function rkLlanta() { // para lodo: tacos grandes y separados que bajan por el costado
  const d = redonda(), h = RL - RA, H = R.hule; d.tornoSuave(H, PERFIL.map(([u, v]) => [RA + h * v, u * AN + ZC]), [0, 0, 0], 'z', 96);
  const n = 26, L = TAU * RL / n, bloque = (q, pts, r0, r1) => { const b = pts.map(([y, z]) => [y, z]); q.piel(H, [b.map(([y, z]) => [r0, y, z]), b.map(([y, z]) => [r1, y * 0.94 + 0.02, z])]); };
  for (let i = 0; i < n; i++) d.en([0, 0, ZC], [0, 0, i * 360 / n], (q) => {
    lados((s) => { const k = s > 0 ? 0 : L / 2, y = (v) => v * L + k - L / 4;
      bloque(q, [[y(-0.34), s * 9.4], [y(0.3), s * 8.6], [y(0.4), s * 15.4], [y(-0.26), s * 15.6]], RL - 2.2, RL - (i % 2 ? 0 : 0.25));       // hombro
      bloque(q, [[y(-0.02), s * 1], [y(0.3), s * 3.6], [y(0.62), s * 2.4], [y(0.66), s * 7.6], [y(0.18), s * 8], [y(-0.1), s * 5.4]], RL - 2.2, RL);  // centro en zigzag
      q.suave(H, [i % 2 ? 6 : 4, L * 0.54, 1.6], [RL - (i % 2 ? 4.2 : 3.2), y(0.06), s * 15.5], 0.4, [0, 0, s * 6]); }); });
  lados((s) => d.aro(H, RA + h * 0.16, 0.24, [0, 0, ZC + s * AN * 0.46], 'z', 80));
  return d.geo(...rotulo('rubicon-comforser', [['COMFORSER', -75], ['CF3000', 65]], RA + h * 0.2, RA + h * 0.66, costadoZ(RA, h, AN, ZC), 58)); }

// ---------- Repuesto: rin de 17 x 7.5 y llanta LT255/75 R17 ----------
const R17 = 21.59, Z17 = -4.4, RR = 40.7, A17 = 25.5;
export function rkRinRepuesto() { // cinco rayos anchos, todo negro
  const d = redonda(), M = R.rinMate, z = (v) => Z17 + v;
  d.torno(M, [[R17 + 1.7, 9.8], [R17 + 0.1, 9.4], [R17 - 0.8, 7.6], [R17 - 2, 4], [R17 - 2.4, -2], [R17 - 1.4, -7], [R17, -9.4], [R17 + 1.7, -9.8], [R17 + 1.7, -10.3], [R17 - 0.6, -10.2], [R17 - 2.2, -7], [R17 - 3.2, -2], [R17 - 2.8, 4.6]].map(([r, v]) => [r, z(v)]), [0, 0, 0], 'z', 96);
  for (let i = 0; i < 5; i++) d.en([0, 0, 0], [0, 0, i * 72 + 90], (q) => q.piel(M, [[5, 3.4, 4], [9, 3.3, 4.2], [14, 3.7, 3.7], [18, 4.7, 3.1], [R17 - 1.4, 6.6, 2.4]].map(([x, w, v]) => [[x, -w, v - 3.4], [x, -w, v - 0.7], [x, -w + 0.7, v], [x, w - 0.7, v], [x, w, v - 0.7], [x, w, v - 3.4]])));
  const cubo = conHuecos(circulo(8.8), hueco(3.58), ...Array.from({ length: 5 }, (_, i) => hueco(1.5, ...polar(6.35, i * TAU / 5 + Math.PI / 2 + TAU / 10)))); return d.extr(M, cubo, 0, 3.8, 0.4, 40); }
export function rkLlantaRepuesto() {
  const d = redonda(), h = RR - R17, H = R.hule; d.tornoSuave(H, PERFIL.map(([u, v]) => [R17 + h * v, u * A17 + Z17]), [0, 0, 0], 'z', 96); const n = 54, L = TAU * RR / n;
  for (let i = 0; i < n; i++) d.en([0, 0, Z17], [0, 0, i * 360 / n], (q) => { lados((s) => q.caja(H, [1.6, L * 0.68, 5.4], [RR - 0.8, s * L * 0.14, s * 9], [s * 5, -s * 9, 0]).caja(H, [1.4, L * 0.66, 3.4], [RR - 0.7, -s * L * 0.12, s * 3.8], [s * 18, 0, 0]).caja(H, [3, L * 0.5, 0.6], [RR - 3.2, s * L * 0.14, s * 12.3], [0, -s * 10, 0])); q.caja(H, [1.3, L * 0.62, 2.6], [RR - 0.65, 0, 0], [-16, 0, 0]); });
  return d.geo(...rotulo('rubicon-goodyear', [['WRANGLER', 165], ['GOODYEAR', -15]], R17 + h * 0.3, R17 + h * 0.76, costadoZ(R17, h, A17, Z17), 74)); }

// ---------- Bloqueo del diferencial y desconexion de la barra ----------
export const rkBobina = () => { const d = redonda(); d.torno(R.negro, [[4.95, -1.3], [6.4, -1.3], [6.4, 1.3], [4.95, 1.3], [4.95, -1.3]], [0, 0, 0], 'z', 44).torno(R.bobinado, [[5.2, 1.32], [6.1, 1.32]], [0, 0, 0], 'z', 44); return d.tubo(R.negro, [[0, 6.2, 0.4], [0, 8.4, 0.6], [-2, 10.4, 1]], 0.4, 14, 8); };
export const rkCollarBloqueo = () => { const d = redonda(); d.torno(R.aceroPulido, [[3.3, -0.7], [5.2, -0.7], [5.2, 0.7], [3.3, 0.7], [3.3, -0.7]], [0, 0, 0], 'z', 44); for (let i = 0; i < 8; i++) d.en([0, 0, 0], [0, 0, i * 45], (q) => q.caja(R.aceroPulido, [1.2, 1.2, 1], [4.3, 0, -1.1])); return d; };
export const rkDesconector = () => { const d = new Moto(); d.cil(R.fundicion, 3.6, 14, [0, 0, 0], 'z', 32); for (const z of [-7, 7]) d.cil(R.fundicion, 4.2, 1.2, [0, 0, z], 'z', 32); lados((s) => d.torno(R.hule, [[2.6, 7.6], [1.5, 9.6]].map(([r, z]) => [r, s * z]), [0, 0, 0], 'z', 24)); return d.suave(R.negro, [5, 5, 8], [4.6, 0, 0], 0.8).cil(R.negro, 1.2, 2.4, [6.6, 2.6, 0], 'y', 18); };
export function rkCaballetes() { // iguales a los del Jeep de dos puertas, con la llanta mas grande
  const d = new Moto(); for (const [x, y] of [[152, 53.4], [-158 - LARGO, 55.6]]) lados((s) => { const p = (h, w) => [[x + w, h, s * 38 + w], [x - w, h, s * 38 + w], [x - w, h, s * 38 - w], [x + w, h, s * 38 - w]]; d.piel(R.amarillo, [p(-1.7, 13), p(30, 4.4)]).cil(R.acero, 1.9, y - 26, [x, (y + 26) / 2, s * 38], 'y', 18).suave(R.acero, [6, 1.6, 9], [x, y - 0.8, s * 38], 0.4); }); return d; }
