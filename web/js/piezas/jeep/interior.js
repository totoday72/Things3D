// Interior del Jeep Wrangler Sahara 2016: tablero, volante, asientos, consola, barra antivuelco y tapizados.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, rect, polar } from './../moto/forma.js';
import { J, Moto, par, lados, redonda, curva, suave, ancho, pisoY, techoS, techo } from './medidas.js';

const TAU = Math.PI * 2, N = J.interior, O = J.interiorOscuro;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(8).reverse());

// Lo que mira al conductor se dibuja hacia +z; el ultimo argumento lo inclina hacia adelante.
const inclinada = (f) => (...a) => { const g = a.pop(); return new Moto().en([0, 0, 0], [-g, 0, 0], (q) => q.unir(f(...a), new THREE.Matrix4())); };

export function jpAlfombra(tras) {
  const d = new Moto(), [x0, x1] = tras ? [-60, -174] : [79, -57], w = tras ? 51 : 67, n = tras ? 24 : 40;
  const y = (x, z) => pisoY(x, z) + 1.3 + (tras ? 0 : 5 * suave((Math.abs(z) - 62) / 5));
  d.piel(J.alfombra, tira(n, (t) => tira(60, (u) => { const x = x0 + (x1 - x0) * t, z = -w + 2 * w * u; return [x, y(x, z), z]; })), { tapas: false, cerrada: false });
  if (tras) for (let i = 0; i < 7; i++) d.suave(J.negroMate, [46, 0.6, 1.4], [-150, 70.8, -36 + i * 12], 0.2); return d; }
export const jpTapete = (a, b) => { const d = new Moto(); d.suave(J.hule, [a, 0.8, b], [0, 0, 0], 0.4); for (let i = 0; i < 9; i++) d.caja(J.hule, [a * 0.84, 0.4, 0.8], [0, 0.5, (i - 4) * b * 0.095]); return d; };

// ---------- Tablero ----------
const visera = (z) => 5.6 * suave((19 - Math.abs(z + 36)) / 6);
export const cara = (y) => curva([[78, 55], [84, 50], [92, 46.4], [104, 43.4], [112, 42.6], [118, 44]])(y);
export function jpTablero() { // pieza grande de lado a lado, con visera sobre los instrumentos
  const d = new Moto(), sec = (z) => { const h = visera(z), k = 3 * suave((Math.abs(z) - 56) / 12), c = (x, y) => [x + (x < 58 ? k : 0), y, z];
    return [c(64, 88), c(65, 112), c(62, 116), c(56, 117.4 + h * 0.5), c(48, 117 + h), c(43.6, 115.4 + h), c(42.4, 113.4 + h * 0.9), c(43.2, 111.6 + h * 0.6), c(cara(108) + (h ? 1.5 : 0), 108), c(cara(104), 104), c(cara(98), 98), c(cara(92), 92), c(cara(86), 86), c(cara(80), 80), c(58, 78)]; };
  d.piel(N, tira(110, (t) => sec(-68 + 136 * t)));
  d.tubo(J.costura, tira(50, (t) => { const z = -14 + 78 * t; return [48, 117.3, z]; }), 0.14, 90, 6); return d; }
export function jpRejillaAire(r) { const d = redonda(); d.torno(O, [[r + 1, -0.4], [r + 0.9, 0.7], [r, 0.9], [r - 0.3, 0], [r - 0.3, -3]], [0, 0, 0], 'z', 44).cil(J.negroMate, r - 0.3, 0.2, [0, 0, -2.6], 'z', 36); for (let i = -2; i <= 2; i++) { const w = 2 * Math.sqrt(Math.max(0, (r - 0.4) ** 2 - (i * r * 0.36) ** 2)); d.caja(J.negroMate, [w, 0.3, 1.8], [0, i * r * 0.36, -0.6], [24, 0, 0]); } return d.suave(J.plata, [1.2, 1.6, 0.6], [0, 0, 0.5], 0.3); }
export const jpInstrumentos = inclinada(() => { // dos relojes redondos y pantalla central; miran hacia +z
  const d = new Moto(); d.suave(O, [33, 14, 5], [0, 0, -2.8], 2.4);
  const reloj = (clave, max, paso, rotulo) => impreso(`jeep-${clave}`, 256, 256, (c, w) => { c.fillStyle = '#0c0d0e'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill(); c.translate(128, 128);
    for (let i = 0; i <= max; i += paso) { const a = (0.75 + 1.5 * i / max) * Math.PI; c.strokeStyle = '#f2f4f5'; c.lineWidth = 4; c.beginPath(); c.moveTo(Math.cos(a) * 112, Math.sin(a) * 112); c.lineTo(Math.cos(a) * 98, Math.sin(a) * 98); c.stroke(); texto(c, String(i), Math.cos(a) * 80, Math.sin(a) * 80 + 7, 20, '#f2f4f5', { alinear: 'center' }); }
    texto(c, rotulo, 0, 62, 17, '#cfd3d6', { alinear: 'center' }); c.strokeStyle = '#e8412c'; c.lineWidth = 5; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(0.75 * Math.PI) * 88, Math.sin(0.75 * Math.PI) * 88); c.stroke(); c.fillStyle = '#26282b'; c.beginPath(); c.arc(0, 0, 13, 0, 7); c.fill(); });
  for (const [x, m] of [[-9.4, reloj('rpm', 8, 1, 'RPM x1000')], [9.4, reloj('kmh', 220, 20, 'km/h')]]) d.geo(m, new THREE.CircleGeometry(5.8, 44), [x, 0, -0.2]).aro(J.plata, 6, 0.28, [x, 0, 0], 'z', 48);
  return d.geo(impreso('jeep-evic', 128, 160, (c) => { c.fillStyle = '#0a1518'; c.fillRect(0, 0, 128, 160); texto(c, '4WD', 64, 50, 30, '#8fe0c8', { alinear: 'center' }); texto(c, '72 °F', 64, 92, 24, '#d8f2ea', { alinear: 'center' }); texto(c, '12345', 64, 132, 24, '#d8f2ea', { alinear: 'center' }); }), new THREE.PlaneGeometry(5, 6.2), [0, 0, -0.1]); });
export function jpMarcoCentral() { // marco de radio, clima e interruptores; mira hacia +z
  const d = new Moto(), f = contorno([[-13, -21], [13, -21], [15, 4], [15, 12], [-15, 12], [-15, 4]], 2.4); f.holes.push(huecoDe([[-10, -1.6], [10, -1.6], [10, 9.4], [-10, 9.4]], 0.8), huecoDe([[-11, -12], [11, -12], [11, -4], [-11, -4]], 1), huecoDe([[-10, -19], [10, -19], [10, -14.4], [-10, -14.4]], 0.8));
  d.extr(O, f, -10, 1, 0.5); lados((s) => d.piel(J.plata, tira(8, (t) => { const y = -19 + 30 * t, x = s * (12.3 + 2 * suave((y + 18) / 20)); return [[x - 0.35, y, 1], [x + 0.35, y, 1], [x + 0.35, y, 1.3], [x - 0.35, y, 1.3]]; }))); return d; }
export function jpRadio() { const d = new Moto(); d.suave(J.negro, [19.6, 10.8, 14], [0, 0, -7], 0.4).geo(impreso('jeep-radio', 256, 150, (c, w, h) => { c.fillStyle = '#0a1a2a'; c.fillRect(0, 0, w, h); texto(c, '98.5 FM', 128, 68, 42, '#dff0ff', { alinear: 'center' }); texto(c, 'uconnect', 128, 108, 24, '#8fb8d8', { alinear: 'center' }); c.fillStyle = '#17324a'; for (let i = 0; i < 5; i++) c.fillRect(12 + i * 47, 122, 40, 20); }), new THREE.PlaneGeometry(13.4, 8), [0, 0.5, 0.16]);
  lados((s) => { d.cil(J.negroMate, 1.2, 1.2, [s * 8.3, -3, 0.5], 'z', 26).cil(J.plata, 1.22, 0.2, [s * 8.3, -3, 1.05], 'z', 26); for (let i = 0; i < 3; i++) d.suave(J.negroMate, [2, 1.2, 0.5], [s * 8.3, 3.8 - i * 1.8, 0.2], 0.2); }); return d; }
export function jpControlClima() { const d = new Moto(); d.suave(J.negro, [21.6, 7.8, 8], [0, 0, -4], 0.4); for (const x of [-7, 0, 7]) { d.cil(J.negroMate, 2.7, 1.6, [x, 0, 0.8], 'z', 34).cil(J.plata, 2.74, 0.24, [x, 0, 0.5], 'z', 34).caja(J.blanco, [0.24, 1.8, 0.1], [x, 1.4, 1.62]); for (let i = 0; i < 9; i++) { const [a, b] = polar(3.3, Math.PI * (-0.2 + i * 0.175)); d.caja(J.blanco, [0.2, 0.5, 0.05], [x + a, b, 0.05], [0, 0, i * 31]); } } return d; }
export function jpBotonera() { const d = new Moto(); d.suave(J.negro, [19.6, 4.4, 5], [0, 0, -2.5], 0.3); for (let i = 0; i < 6; i++) d.suave(J.negroMate, [2.8, 3.4, 0.9], [-7.9 + i * 3.16, 0, 0.3], 0.3).caja(i === 2 ? J.rojo : J.blanco, [1, 0.5, 0.06], [-7.9 + i * 3.16, 0.5, 0.78]); return d; }
export const jpGuantera = inclinada(() => { const d = new Moto(); return d.suave(N, [39, 17, 2.4], [0, 0, 0], 1.2).suave(O, [8, 2.8, 0.8], [0, 5.4, 1.3], 0.6).suave(O, [36, 15, 15], [0, 0, -8.4], 1).cil(J.plata, 0.7, 0.3, [2.6, 5.4, 1.8], 'z', 18); });
export const jpVolante = inclinada(() => { // tres brazos; mira hacia +z
  const d = new Moto(); d.aro(O, 18.4, 1.55, [0, 0, 0], 'z', 84); lados((s) => { d.piel(O, [[s * 6, 1.6], [s * 11, 1.6], [s * 17.4, 2.4]].map(([x, h]) => [[x, -h - 1, -2], [x, h - 1, -2], [x, h - 1, 0.6], [x, -h - 1, 0.6]])).piel(J.plata, [[s * 7.4, 0.7], [s * 11, 0.8], [s * 15.8, 1]].map(([x, h]) => [[x, -h - 1, 0.6], [x, h - 1, 0.6], [x, h - 1, 0.95], [x, -h - 1, 0.95]])); for (let i = 0; i < 3; i++) d.suave(J.negroMate, [1.7, 1.3, 0.5], [s * (8.4 + i * 2.1), 1.4, 0.7], 0.3); });
  d.piel(O, [[-5, 3.4], [-11, 2.6], [-17.4, 3.4]].map(([y, h]) => [[-h, y, -2], [h, y, -2], [h, y, 0.6], [-h, y, 0.6]])).suave(J.plata, [2.4, 8, 0.5], [0, -12, 0.8], 0.4); return d.cil(J.negroMate, 4.4, 4, [0, 0, -3], 'z', 34); });
export const jpBolsaVolante = inclinada(() => { const d = new Moto(); d.extr(N, contorno([[-7, -6], [7, -6], [8, 0], [6.4, 6], [-6.4, 6], [-8, 0]], 3), 0, 3, 1.2); return d.geo(impreso('jeep-volante', 200, 90, (c) => texto(c, 'Jeep', 100, 66, 66, '#e2e5e7', { peso: 900, alinear: 'center' }), { transparent: true }), new THREE.PlaneGeometry(7, 3.1), [0, 0, 3.05]); });

// ---------- Consola ----------
export function jpConsola() { const d = new Moto(), w = 11.4, alto = curva([[-40, 91], [-26, 91], [-12, 85], [0, 81.4], [30, 80.6], [44, 84], [52, 88]]);
  d.piel(O, tira(34, (t) => { const x = -40 + 90 * t, y = alto(x), y0 = Math.min(y - 4, pisoY(x, w) + 4), k = w - 1.6 * suave((x - 34) / 14); return [[x, y0, -k], [x, y - 1.4, -k], [x, y, -k + 1.4], [x, y, k - 1.4], [x, y - 1.4, k], [x, y0, k]]; }));
  for (const [x, z] of [[14, 4.8], [23, 4.8]]) d.torno(J.negroMate, [[4.2, 0.9], [3.7, 1.1], [3.5, 0.3], [3.4, -0.2]], [x, 81, z], 'y', 34).cil(J.negroMate, 3.5, 0.2, [x, 81, z], 'y', 30); return d; }
export const jpBota = (r) => { const d = redonda(), p = []; for (let i = 0; i <= 10; i++) { const t = i / 10; p.push([r * (1 - t * 0.74) + (i % 2 ? 0.35 : 0), t * 12]); } return d.tornoSuave(J.tela, p, [0, 0, 0], 'y', 28).torno(J.plata, [[r + 0.9, -0.3], [r + 0.8, 0.5], [r - 0.3, 0.6]], [0, 0, 0], 'y', 36); };

// ---------- Asientos. x: largo del cojin; y: espesor; z: ancho ----------
export function jpCojin(L, W, H, ala, alaFin = ala, paneles = 1, m = 'tela') { // espuma tapizada con soportes laterales y costuras
  const d = new Moto(), T = J[m], w = W / 2, zi = w * (ala ? 0.62 : 0.94), nz = 34;
  const arriba = (u, z) => { const a = Math.abs(z), q = ala + (alaFin - ala) * u; const canto = 1 - Math.max(0, (a - w + 3) / 3) ** 2.4; const punta = 1 - Math.max(0, 1 - Math.min(u, 1 - u) * L / 4.4) ** 2.4;
    return (H + q * suave((a - zi + 3) / 6) - 1.1 * (ala ? Math.exp(-(((a - zi) / 1) ** 2)) : 0)) * (0.55 + 0.45 * Math.max(0, canto)) * (0.62 + 0.38 * Math.max(0, punta)); };
  d.piel(T, tira(38, (t) => { const x = L * t, k = tira(nz, (j) => { const z = -w + W * j; return [x, arriba(t, z), z]; }), r = (1 - Math.max(0, 1 - Math.min(t, 1 - t) * L / 3) ** 2 * 0.04); return [...k.map(([a, b, c]) => [a, b, c * r]), [x, 0, w * 0.93], [x, 0, -w * 0.93]]; }));
  const cos = (z) => d.tubo(J.costura, tira(20, (t) => { const u = 0.04 + 0.92 * t; return [L * u, arriba(u, z) + 0.05, z]; }), 0.13, 40, 5);
  if (ala) lados((s) => cos(s * zi)); for (let i = 1; i < paneles; i++) cos(-w + W * i / paneles);
  for (const u of ala ? [0.3, 0.55, 0.8] : [0.5]) d.tubo(J.costura, tira(16, (t) => { const z = (-1 + 2 * t) * zi * 0.96; return [L * u, arriba(u, z) + 0.04, z]; }), 0.13, 30, 5); return d; }
export const jpCabecera = (w = 25) => { const d = new Moto(); d.suave(J.tela, [16, 9, w], [9, 0, 0], 3.6); d.tubo(J.costura, [[1.4, 3.9, -w * 0.4], [1.4, 4.2, 0], [1.4, 3.9, w * 0.4]], 0.12, 20, 5); lados((s) => d.cil(J.cromo, 0.6, 14, [-5, -0.5, s * 6], 'x', 16)); return d; };
export const jpBarraRollo = (pts, r, extremos = []) => { const d = new Moto(); d.tubo(J.negroMate, pts, r, pts.length * 14, 20); for (const p of extremos) d.suave(J.negroBrillante, [10, 1, 10], p, 0.4); return d; };
export const jpLateralRollo = par(() => { const d = new Moto(); d.tubo(J.negroMate, [[24, 168.6, 55], [6, 172, 55.6], [-20, 173.2, 56], [-46, 173, 56], [-100, 172.4, 56], [-140, 170, 56], [-154, 160, 57], [-160, 140, 60], [-163, 118, 62], [-164, 93, 62]], 3.2, 130, 18); return d.suave(J.negroBrillante, [12, 1, 12], [-162, 92.8, 62], 0.4); });

// ---------- Tapizados ----------
export const jpForroPuerta = par(() => { const d = new Moto(), f = contorno([[47, 60], [47, 116.6], [-43, 116.6], [-43, 78], [-40, 68], [-35, 60]], 4); f.holes.push(huecoDe([[30, 64], [30, 76], [-14, 76], [-14, 64]], 3)); const g = (x, y) => [x, y, ancho(x, y) - 7.4];
  d.lamina(N, f, g, { paso: 7, canto: -1.6, dentro: [0, 90, 200] }); const z = ancho(0, 94) - 7.4;
  d.suave(O, [52, 5, 6.4], [-6, 93, z - 3], 2).suave(J.tela, [30, 1.6, 6], [-16, 95.6, z - 3], 0.7).suave(J.negroMate, [44, 13, 1], [8, 70, z + 0.2], 1); // descansabrazos y bolsa de red
  for (let i = 0; i < 9; i++) d.caja(J.negro, [0.3, 11, 0.3], [-10 + i * 4.6, 70, z - 0.5]); return d; });
export const jpForroTecho = par(() => { const d = new Moto(); return d.piel(J.aislante, tira(20, (t) => { const x = -42 - 122 * t; return tira(10, (u) => { const p = techo(x, 50 * u); return [x, p[1] - 3, p[2]]; }); }), { tapas: false, cerrada: false }); });
