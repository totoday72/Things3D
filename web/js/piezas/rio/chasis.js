// Suspension, direccion, frenos, ruedas, escape y combustible del Kia Rio.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { K, Moto, par, lados, redonda, EJE } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const viga = (d, m, n, centro, w, h) => d.piel(m, tira(n, (t) => { const [x, y, z] = centro(t), a = typeof w === 'function' ? w(t) : w, b = typeof h === 'function' ? h(t) : h; return [[x - a, y - b, z], [x + a, y - b, z], [x + a, y + b, z], [x - a, y + b, z]]; }));

// ---------- Suspension ----------
export function krPuenteDel() { // cuna de acero detras del motor
  const d = new Moto(); viga(d, K.chasis, 24, (t) => { const z = -47 + 94 * t; return [103 + 4 * (z / 47) ** 2, 23.4, z]; }, (t) => 6.4 - 1.6 * Math.sin(Math.PI * t), 2.6);
  lados((s) => { d.piel(K.chasis, tira(10, (t) => { const x = 108 + 31 * t, z = s * (43 + 1.6 * t); return [[x, 21, z - 3], [x, 21, z + 3], [x, 25.6, z + 3], [x, 25.6, z - 3]]; })); for (const [x, y] of [[98, 27], [138, 27]]) d.cil(K.chasis, 3, 5, [x, y, s * 46], 'y', 22).cil(K.zinc, 0.9, 1, [x, y + 2.8, s * 46], 'y', 6); d.suave(K.chasis, [8, 3, 5], [106, 26.6, s * 24], 0.5); });
  return d.suave(K.chasis, [6, 4, 8], [109, 24, -4], 0.6);
}
export const krBrazoInf = par(() => { const d = new Moto(); d.placa(K.chasis, contorno([[104, -46], [112, -46], [118, -52], [130, -48], [137, -46], [138, -52], [134, -64], [132.6, -72], [124.6, -72], [121, -65], [112, -56], [104, -52]], 2.6), 20, 22.8, 0.7); return d.cil(K.chasis, 3, 4, [108, 21.4, 48.6], 'y', 24).cil(K.chasis, 2.6, 6, [135, 21.4, 48], 'x', 24); });
export const krManguetaDel = par(() => { const d = new Moto(), x = EJE.del, y = EJE.y, e = (p, z0, z1) => d.extr(K.hierro, contorno(p.map(([a, b]) => [x + a, y + b]), 1.2), z0, z1, 0.3); d.buje(K.hierro, 5.4, 3.9, 69.8, 75.2, [x, y]); e([[-4, 4], [4, 4], [2.2, 15], [-2.2, 15]], 67.6, 70.6); e([[-4, -4], [4, -4], [2.4, -9.4], [-2.4, -9.4]], 68, 71); e([[-4, 3], [-4, -1], [-17, 1], [-17, 4.6]], 67.6, 70.4); for (const k of [-5, 5]) d.cil(K.hierro, 1.4, 3, [x + 8, y + k, 71.6], 'z', 16).caja(K.hierro, [5, 2, 2.4], [x + 5.6, y + k * 0.9, 71.6]); return d; });
export const krMaza = () => { const d = redonda(); d.torno(K.hierro, [[1.6, 0], [2.6, 0], [2.6, 6.4], [6.2, 6.8], [6.2, 8], [3, 8], [3, 9.6], [2.4, 9.6], [2.4, 8.4], [1.6, 8.4], [1.6, 0]], [0, 0, 0], 'z', 44); for (let i = 0; i < 4; i++) d.cil(K.zinc, 0.6, 4, [...polar(5, i * Math.PI / 2 + Math.PI / 4), 9.6], 'z', 12); return d; };
export const krDiscoFreno = (r, g, hr, hh) => { const d = redonda(), ri = hr + 0.4; for (const [a, b] of g > 1.5 ? [[0, -g * 0.34], [-g * 0.66, -g]] : [[0, -g]]) d.torno(K.disco, [[ri, a], [r, a], [r, b], [ri, b], [ri, a]], [0, 0, 0], 'z', 72); if (g > 1.5) for (let i = 0; i < 36; i++) d.caja(K.disco, [r - ri - 0.6, 0.5, g * 0.34], [...polar((r + ri) / 2, i * Math.PI / 18), -g / 2], [0, 0, i * 10]); d.torno(K.hierro, [[ri + 0.1, -0.1], [hr, -0.1], [hr, hh], [3.1, hh], [3.1, hh - 0.6], [hr - 0.7, hh - 0.6], [hr - 0.7, -g + 0.1], [ri + 0.1, -g + 0.1]], [0, 0, 0], 'z', 56); for (let i = 0; i < 4; i++) d.cil(K.negroMate, 0.7, 0.06, [...polar(5, i * Math.PI / 2 + Math.PI / 4), hh + 0.02], 'z', 14); return d; };
export function krEjeTras() { // eje de torsion: dos brazos unidos por una viga en V que se tuerce
  const d = new Moto(), n = 40; d.piel(K.chasis, tira(n, (t) => { const z = -55 + 110 * t, k = 1 - 0.5 * Math.min(1, (55 - Math.abs(z)) / 14), y = 30.5; return [[-101, y + 5.4, z], [-107.6 - 2 * k, y - 3.4, z], [-101, y + 3.4, z], [-94.4 + 2 * k, y - 3.4, z]]; }));
  lados((s) => { d.piel(K.chasis, tira(16, (t) => { const x = -83 - 48 * t, y = 34 - 3.4 * Math.sin(Math.PI * t * 0.8), z = s * (55 + 5 * t), h = 3.4 - 0.6 * Math.sin(Math.PI * t); return [[x, y - h, z - 2.2], [x, y - h, z + 2.2], [x, y + h, z + 2.2], [x, y + h, z - 2.2]]; })); d.buje(K.chasis, 4, 3.2, s * 55 - 3.6, s * 55 + 3.6, [-81, 34]); d.extr(K.chasis, contorno([[-122, 25], [-122, 38], [-135, 38], [-135, 25]], 2), s > 0 ? 62 : -64, s > 0 ? 64 : -62); d.cil(K.chasis, 7, 1, [-122, 22.4, s * 38], 'y', 32).placa(K.chasis, contorno([[-113, -s * 58], [-114, -s * 34], [-124, -s * 31], [-131, -s * 58]], 2), 22, 23.6, 0.2).suave(K.chasis, [6, 9, 2], [-134.5, 28, s * 55], 0.6); });
  return d;
}
export const krBarraTorsion = () => new Moto().tubo(K.chasis, [[-101, 27.6, -50], [-101, 27.6, 0], [-101, 27.6, 50]], 1, 10, 14);

// ---------- Direccion ----------
export function krCremallera() { const d = new Moto(); d.cil(K.fundicionClara, 2.2, 62, [0, 0, 0], 'z', 26).cil(K.aceroPulido, 1.2, 82, [0, 0, 0], 'z', 20).en([0, 2.6, -24], [18, 0, -20], (q) => q.cil(K.fundicionClara, 2.8, 9, [0, 0, 0], 'y', 26).cil(K.aceroPulido, 0.9, 5, [0, 6, 0], 'y', 16)); lados((s) => d.suave(K.fundicionClara, [6, 5, 4], [0, -1, s * 24], 0.8).cil(K.hule, 3, 4, [0, 0, s * 24], 'z', 24)); return d; }
export function krVolante() { // tres radios, con teclas y remate plateado abajo; mira hacia +z
  const d = new Moto(); d.aro(K.interiorOscuro, 17.6, 1.55, [0, 0, 0], 'z', 80);
  for (const s of [-1, 1]) { const f = contorno([[s * 5, 3.4], [s * 16.6, 3.6], [s * 16.8, -2.4], [s * 6.4, -4.6]], 1.4); d.extr(K.interiorOscuro, f, -2.2, 0.4, 0.5).extr(K.plataInt, contorno([[s * 7.6, 2.6], [s * 14.4, 2.6], [s * 14.2, -1.6], [s * 7.8, -3.2]], 1), 0.3, 0.7, 0.15); for (const [x, y] of [[9.2, 1], [12.4, 1], [9.4, -1.3], [12.4, -0.8]]) d.suave(K.negroMate, [2.6, 1.6, 0.5], [s * x, y, 0.8], 0.2); }
  d.extr(K.interiorOscuro, contorno([[-5, -5], [5, -5], [4, -16.8], [-4, -16.8]], 1.2), -2.2, 0.2, 0.5); lados((s) => d.extr(K.plataInt, contorno([[s * 2, -7.4], [s * 4.6, -6.8], [s * 3.9, -16], [s * 2.2, -16]], 0.7), 0.15, 0.7, 0.2));
  return d.suave(K.interiorOscuro, [13, 11, 3.4], [0, -0.6, -1.4], 2.4).cil(K.acero, 2, 3, [0, 0, -4], 'z', 24);
}
export function krColumna() { const d = new Moto(); return d.tubo(K.cuadro, [[0, 0, 0], [-20, 11.6, 0], [-41, 23.8, 0]], 2.1).tubo(K.aceroPulido, [[-39, 22.6, 0], [-48, 27.8, 0]], 1).suave(K.zinc, [10, 5, 13], [-20, 14, 0], 0.8).en([-14, 6, 0], [0, 0, -30], (q) => q.cil(K.aluminio, 4, 9, [0, -1, 6.4], 'z', 32).cil(K.oscuroMetal, 3.6, 7, [0, -1, 13.6], 'z', 32).suave(K.aluminio, [9, 7, 6], [0, -0.6, 1], 1).suave(K.negro, [8, 7, 3], [0, 5, 6], 0.6)); }

// ---------- Ruedas ----------
const RA = 19;                                 // radio del asiento, 15 pulgadas
export function krRin() { // ocho rayos en forma de petalo, anchos hacia afuera
  const d = redonda();
  d.torno(K.rinA, [[RA + 1.3, 7.4], [RA + 1.5, 7.7], [RA + 0.1, 7.7], [RA - 0.7, 7], [RA - 1, 4.4], [RA - 1.5, 0], [RA - 1.3, -6.4], [RA + 1.3, -7.3], [RA + 1.5, -7.6], [RA + 0.1, -7.6], [RA - 0.4, -6.6], [RA, -3], [RA - 0.6, 0], [RA, 4.8], [RA + 0.2, 6.8], [RA + 1.3, 7.4]], [0, 0, 0], 'z', 96);
  for (let i = 0; i < 8; i++) d.en([0, 0, 0], [0, 0, i * 45 + 22.5], (q) => {
    const gira = (x) => rad(-1.2 * (x - 4) * 0.35), an = (x, w0, w1, z, g) => { const a = gira(x); return [[-w0, z - g], [-w0 * 0.95, z - 0.25], [-w0 * 0.2, z + 0.3], [w1 * 0.55, z + 0.1], [w1, z - 0.6], [w1, z - g]].map(([y, h]) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a), h]); };
    q.piel(K.rinA, [an(3.4, 1.5, 1.5, 5.6, 2.4), an(6.4, 1.45, 1.5, 6.2, 2.4), an(9.6, 1.8, 2.1, 6.7, 2.2), an(13, 2.7, 3.2, 6.9, 2), an(15.8, 3.6, 4.1, 6.8, 2), an(18.3, 4.3, 4.7, 6.3, 2)]);
  });
  d.torno(K.rinA, [[3, 2.8], [6.9, 2.8], [6.9, 4.8], [5.9, 6], [3, 6], [3, 2.8]], [0, 0, 0], 'z', 48).torno(K.rinNegro, [[7, 1.6], [RA - 1.6, 1.2], [RA - 1.6, 0.6], [7, 1], [7, 1.6]], [0, 0, 0], 'z', 64);
  for (let i = 0; i < 4; i++) { const p = polar(5, i * Math.PI / 2 + Math.PI / 4); d.torno(K.rinA, [[1.9, 4.8], [1.7, 6.2], [1.3, 6.2], [1.3, 5]], [...p, 0], 'z', 22).cil(K.negroMate, 1.3, 0.1, [...p, 6.02], 'z', 18); }
  return d;
}
export function krTapaRin() { const d = redonda(); d.torno(K.negroPiano, [[0, 7.3], [2.2, 7.2], [2.8, 6.8], [2.9, 5.8], [2.6, 5.8]], [0, 0, 0], 'z', 36); const e = (p) => d.extr(K.cromo, contorno(p.map(([x, y]) => [x * 0.27, y * 0.3]), 0.03), 7.2, 7.45); e([[-6.4, -2.9], [-4.9, -2.9], [-4.9, 2.9], [-6.4, 2.9]]); e([[-4.9, -0.5], [-2.6, 2.9], [-0.9, 2.9], [-3.6, -0.3], [-0.7, -2.9], [-2.7, -2.9], [-4.9, -0.9]]); e([[0, -2.9], [1.5, -2.9], [1.5, 2.9], [0, 2.9]]); e([[2.3, -2.9], [3.9, -2.9], [5, 1.3], [6, -2.9], [7.6, -2.9], [5.8, 2.9], [4.1, 2.9]]); return d; }
function goma(d, R, w, n) { const h = R - RA, p = []; for (const [u, v] of [[-0.42, 0.02], [-0.47, 0.12], [-0.5, 0.42], [-0.495, 0.62], [-0.46, 0.82], [-0.41, 0.93], [-0.3, 0.965], [0, 0.98], [0.3, 0.965], [0.41, 0.93], [0.46, 0.82], [0.495, 0.62], [0.5, 0.42], [0.47, 0.12], [0.42, 0.02]]) p.push([RA + h * v, u * w]); d.tornoSuave(K.hule, p, [0, 0, 0], 'z', 96); const L = Math.PI * 2 * R / n; for (let i = 0; i < n; i++) d.en([0, 0, 0], [0, 0, i * 360 / n], (q) => { lados((s) => { q.caja(K.hule, [0.8, L * 0.8, w * 0.17], [R - 0.65, s * L * 0.16, s * w * 0.34], [s * 5, -s * 9, 0]).caja(K.hule, [0.7, L * 0.96, w * 0.1], [R - 0.12, 0, s * w * 0.18]); }); q.caja(K.hule, [0.7, L * 0.86, w * 0.12], [R - 0.06, 0, 0], [10, 0, 0]); }); return d; }
export function krLlanta() { const d = goma(redonda(), 31, 18.5, 64); lados((s) => d.aro(K.hule, RA + 7.6, 0.16, [0, 0, s * 9.1], 'z', 80)); return d; }
export function krLlantaTemporal() { return goma(redonda(), 28.6, 12.5, 56); }
export function krRinTemporal() { const d = redonda(); d.torno(K.negroBrillante, [[RA + 1.3, 5], [RA + 0.1, 5], [RA - 0.7, 4.2], [RA - 1.4, 0], [RA - 0.7, -4.2], [RA + 0.1, -5], [RA + 1.3, -5], [RA + 0.2, -4.4], [RA, 0], [RA + 0.2, 4.4], [RA + 1.3, 5]], [0, 0, 0], 'z', 80); const s = conHuecos(circulo(RA - 1), hueco(3), ...[0, 1, 2, 3].map((i) => hueco(0.7, ...polar(5, i * Math.PI / 2 + Math.PI / 4))), ...Array.from({ length: 10 }, (_, i) => hueco(1.6, ...polar(13, i * Math.PI / 5)))); d.extr(K.negroBrillante, s, 1.6, 2.1, 0, 60).torno(K.negroBrillante, [[7, 2], [8, 3], [10, 3], [11, 2]], [0, 0, 0], 'z', 56); return d.lamina(impreso('kr-temporal', 512, 128, (c, w, h) => { c.fillStyle = '#e8c21c'; c.fillRect(0, 0, w, h); texto(c, 'USO TEMPORAL · 80 km/h', w / 2, h / 2, 40, '#17181a', { peso: 800, alinear: 'center' }); }), contorno([[-6, 14.4], [6, 14.4], [6, 17.2], [-6, 17.2]], 0.3), (x, y) => [x, y, 2.2], { canto: 0, paso: 60, dentro: [0, 0, -40] }); }

// ---------- Combustible ----------
export function krTanque() { const d = new Moto(), c = (z, y0, y1) => contorno([[-62, y0], [-62, y1 - 3], [-66, y1], [-92, y1], [-96, y1 - 3], [-96, y0 + 3], [-92, y0]], 2.6).getPoints(5).map((p) => [p.x, p.y, z]); d.piel(K.chasis, [c(-52, 27, 36), c(-50, 23, 39), c(-20, 22, 39), c(-14, 23.4, 39), c(14, 22.6, 39), c(19, 23, 39), c(21, 27, 36)]); return d.aro(K.hule, 7, 0.6, [-79, 39.4, -10], 'y', 36); }
export const krCarbon = () => new Moto().suave(K.plastico, [15, 9, 13], [0, 0, 0], 1.4).cil(K.plastico, 0.8, 4, [8.6, 2, 3], 'x', 16).cil(K.plastico, 0.8, 4, [8.6, 2, -3], 'x', 16).suave(K.plastico, [3, 1, 15], [0, 4.6, 0], 0.3);
export function krPuntal() { // amortiguador delantero; las orejas de abajo abrazan la mangueta
  const d = new Moto(); d.cil(K.cuadro, 2.4, 30, [0, 15, 0], 'y', 30).cil(K.cromo, 1.1, 16, [0, 37, 0], 'y', 22).cil(K.zinc, 0.7, 3, [0, 46, 0], 'y', 14).tornoSuave(K.cuadro, [[2.3, 22], [5.6, 22.4], [7.2, 23.4], [7.6, 24.6]], [0, 0, 0], 'y', 36);
  for (const x of [-2.6, 2.6]) d.suave(K.cuadro, [0.7, 12, 6], [x, 1, 4], 0.2); d.suave(K.cuadro, [5.6, 12, 0.6], [0, 1, 1.9], 0.2);
  for (const y of [-2.4, 3.6]) d.cil(K.zinc, 0.7, 8, [0, y, 5.4], 'x', 14).cil(K.zinc, 1.2, 0.9, [3.5, y, 5.4], 'x', 6);
  return d.suave(K.cuadro, [1, 4, 3], [-3, 12, 0], 0.2);
}
export function krMordazaTras() { // el freno de mano mueve el mismo piston con una palanca
  const d = new Moto(); return d.cil(K.hierro, 1.2, 2, [0, 0, -1], 'z', 22).suave(K.zinc, [1.4, 6.6, 0.6], [0, 2.4, -2.2], 0.3).cil(K.zinc, 0.7, 1.4, [0, 5, -2.4], 'z', 14).aro(K.acero, 1.7, 0.16, [0, 0, -0.6], 'z', 24).aro(K.acero, 1.7, 0.16, [0, 0, -1.1], 'z', 24);
}
export function krRadiador(alto, ancho) { const d = new Moto(), h = alto / 2; d.caja(K.negroMate, [1.8, alto, ancho], [0, 0, 0]); for (let i = 0; i < alto / 0.9 - 1; i++) d.caja(K.aluminio, [2, 0.22, ancho], [0, -h + 0.6 + i * 0.9, 0]); for (const y of [-h - 1.8, h + 1.8]) d.suave(K.plastico, [4.4, 4, ancho + 3], [0, y, 0], 1.1); return d.cil(K.plastico, 1.8, 6, [-4, h + 1.4, -20], 'x', 22).cil(K.plastico, 1.8, 6, [-4, -h - 1.4, 26], 'x', 22).cil(K.plastico, 2, 2.4, [0, h + 4.4, 20], 'y', 22).cil(K.zinc, 0.7, 2, [-2.6, -h - 2, 30], 'x', 12); }
export function krMarcoVentilador(r, alto, ancho) { const d = new Moto(); d.en([0, 0, 0], [0, 90, 0], (q) => q.extr(K.plastico, conHuecos(contorno([[-ancho / 2, -alto / 2], [ancho / 2, -alto / 2], [ancho / 2, alto / 2], [-ancho / 2, alto / 2]], 3), hueco(r)), 0, 1.6, 0.2, 40)); d.torno(K.plastico, [[r, 0], [r, -5], [r + 0.4, -5], [r + 0.4, 0]], [0, 0, 0], 'x', 60); for (let i = 0; i < 4; i++) d.caja(K.plastico, [1, r * 2, 1.2], [0.4, 0, 0], [i * 45 + 22, 0, 0]); return d.buje(K.plastico, 5, 4.2, -5.4, 1, [0, 0], 'x'); }
export function krAspas(r) { const d = new Moto(); for (let i = 0; i < 7; i++) d.en([0, 0, 0], [i * 360 / 7, 0, 0], (q) => q.piel(K.plastico, tira(6, (t) => { const y = 3.4 + (r - 4) * t, w = 2 + 1.3 * t, a = 0.62 - 0.3 * t, dx = Math.sin(a) * w, dz = Math.cos(a) * w, k = 1.6 * t; return [[-dx, y, -dz + k], [dx, y, dz + k], [dx + 0.3, y, dz + k], [-dx + 0.3, y, -dz + k]]; }))); return d.torno(K.plastico, [[0, -1.8], [3.4, -1.6], [4, -1], [4, 2.4]], [0, 0, 0], 'x', 36).aro(K.plastico, r - 0.4, 0.3, [0, 0, 0], 'x', 60); }
