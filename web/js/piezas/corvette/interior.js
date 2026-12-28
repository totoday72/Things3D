// Interior del Corvette 1998: tablero de dos cabinas, instrumentos, asientos, consola y tapizados.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, rad } from './../moto/forma.js';
import { C, Moto, par, lados, suave, ancho, techo, bordeY, parabrisas, parabrisasW } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const super2 = (a, e) => Math.sign(a) * Math.abs(a) ** e;
const vuelta = (pts, r) => new THREE.Path(contorno(pts, r).getPoints(8).reverse());
const AFUERA = [0, 60, 300], O = C.interiorOscuro;

// ---------- Asientos ----------
// Cojin a lo largo de +x, con pliegues atravesados y costados altos.
function cojin(d, L, W, H, { bol = 0, punta = 1.4, estrecho = 0, pliegues = 5 } = {}) {
  const N = 44, medio = (t) => { const u = 2 * t - 1, k = Math.max(0.02, 1 - Math.abs(u) ** (4 / punta)) ** 0.5; return [W / 2 * (1 - estrecho * t) * (0.86 + 0.14 * k), k]; };
  const alza = (q, k, t) => k * (bol * suave((q - 0.5) / 0.3) * (1 - 0.7 * suave((q - 0.88) / 0.12)) - 0.45 * Math.exp(-(((q - 0.55) / 0.03) ** 2)) + (q < 0.52 && pliegues ? 0.35 * Math.abs(Math.sin(t * Math.PI * pliegues)) ** 0.5 : 0.3 * (1 - q)));
  return d.piel(C.piel, tira(46, (t) => { const [w, k] = medio(t); return Array.from({ length: N }, (_, i) => { const a = i / N * TAU, z = super2(Math.cos(a), 0.5) * w, s = Math.sin(a); return [L * t, super2(s, 0.5) * H / 2 * k + (s > 0 ? alza(Math.abs(z) / w, k, t) : 0), z]; }); }));
}
const TAU = Math.PI * 2;
export const cvCojin = (L, W, H, bol = 0, estrecho = 0, pliegues = 5) => cojin(new Moto(), L, W, H, { bol, estrecho, pliegues });
export const cvRespaldo = (L, W, H) => { const d = cojin(new Moto(), L, W, H, { bol: 4.4, estrecho: 0.34, pliegues: 6 }); return d.suave(O, [7, 2, 14], [L * 0.9, H * 0.34, 0], 0.8); };

// ---------- Tablero ----------
const frenteX = (z) => 76 - 25 * (z / 73) ** 2;                      // orilla junto al parabrisas
const visera = (z) => suave((20 - Math.abs(z + 36)) / 7), centro = (z) => suave((14 - Math.abs(z - 2)) / 3), pasajero = (z) => suave((z - 18) / 5) * suave((62 - z) / 6);
const CARA = (y) => 44.5 + 0.16 * (y - 66);                    // cara del bloque central, inclinada
export function cvTablero() {
  const d = new Moto(), W = 66;
  return Object.assign(d.piel(C.interior, tira(96, (t) => {
    const z = -W + 2 * W * t, k = visera(z), c = centro(z), p = pasajero(z), X = frenteX(z), m = (a, y) => [a + (CARA(y) + 0.8 - a) * c, y];
    return [[X, 84.6], [X - 6, 86.4], [62 - 4 * p, 86 + 2.4 * k], [54, 85.6 + 4.4 * k], m(47.6 - 2.6 * k, 84.4 + 5 * k), m(45.6 - 1.6 * k, 82.4 + 5 * k), m(47.4 + 8 * k + 2 * p, 78.6 + 3 * k), m(48 + 8 * k + 2.4 * p, 71), m(46.6 + 3 * k, 67), m(46 - 1.6 * p, 63), m(49, 55), m(56, 49), [66 - 8 * c, 46], [X, 50], [X, 68]].map(([x, y]) => [Math.min(x, X), y, z]);
  })), { cajas: [[58, 68, 0, 30, 36, 132]] });
}
const RELOJ = (c, x, y, r, tam, marcas, rot, valor, rojo) => { // aguja y numeros sobre fondo negro
  const n = marcas.length - 1; c.strokeStyle = '#5a6066'; c.lineWidth = 5; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); c.fillStyle = '#0a0b0d'; c.fill();
  for (let i = 0; i <= n * 4; i++) { const a = rad(135 + 270 * i / (n * 4)), g = i % 4 === 0; c.strokeStyle = rojo && i / (n * 4) >= rojo ? '#ff3a22' : '#f4f5f4'; c.lineWidth = g ? 4 : 2; c.beginPath(); c.moveTo(x + Math.cos(a) * r * (g ? 0.82 : 0.88), y + Math.sin(a) * r * (g ? 0.82 : 0.88)); c.lineTo(x + Math.cos(a) * r * 0.95, y + Math.sin(a) * r * 0.95); c.stroke(); if (g) texto(c, marcas[i / 4], x + Math.cos(a) * r * 0.64, y + Math.sin(a) * r * 0.64, tam, '#f4f5f4', { alinear: 'center' }); }
  texto(c, rot, x, y + r * 0.46, tam * 0.7, '#c9ced2', { alinear: 'center' }); const a = rad(135 + 270 * valor); c.strokeStyle = '#ff4a1c'; c.lineWidth = 6; c.beginPath(); c.moveTo(x - Math.cos(a) * r * 0.14, y - Math.sin(a) * r * 0.14); c.lineTo(x + Math.cos(a) * r * 0.8, y + Math.sin(a) * r * 0.8); c.stroke(); c.fillStyle = '#1d2023'; c.beginPath(); c.arc(x, y, r * 0.15, 0, 7); c.fill();
};
export function cvInstrumentos() {             // tacometro y velocimetro al centro, cuatro relojes a los lados
  const m = impreso('cv-instrumentos', 1200, 460, (c, w, h) => { c.fillStyle = '#08090a'; c.fillRect(0, 0, w, h); RELOJ(c, 420, 210, 178, 34, ['0', '1', '2', '3', '4', '5', '6', '7', '8'], 'x1000 RPM', 0, 0.75); RELOJ(c, 785, 210, 178, 27, ['0', '20', '40', '60', '80', '100', '120', '140', '160', '180', '200'], 'MPH', 0);
    RELOJ(c, 126, 126, 92, 22, ['0', '40', '80'], 'ACEITE', 0.5); RELOJ(c, 126, 334, 92, 22, ['100', '210', '260'], 'TEMP', 0.4); RELOJ(c, 1076, 126, 92, 22, ['E', '1/2', 'F'], 'GASOLINA', 0.7); RELOJ(c, 1076, 334, 92, 22, ['8', '13', '18'], 'VOLTIOS', 0.55); c.fillStyle = '#0d2b22'; c.fillRect(430, 402, 350, 48); texto(c, 'THINGS3D  000050 MI', 605, 427, 30, '#7cf0b8', { alinear: 'center' }); }, { roughness: 0.4, side: THREE.DoubleSide });
  const d = new Moto(); d.suave(C.plastico, [6, 13, 34], [3.4, 0, 0], 1.6).lamina(m, rect(33, 12.4, 2.4), (z, y) => [0.35, y, z], { canto: 0, paso: 60, dentro: [40, 0, 0] }); for (const [z, y, r] of [[-5, 0.5, 4.9], [5, 0.5, 4.9], [-13.05, 2.8, 2.5], [-13.05, -2.8, 2.5], [13.05, 2.8, 2.5], [13.05, -2.8, 2.5]]) d.aro(C.negroPiano, r, 0.18, [0.1, y, z], 'x', 44); return d;
}
export const cvMicaInstrumentos = () => new Moto().lamina(C.lente, rect(34, 13, 2.6), (z, y) => [-2 + 0.0016 * z * z, y, z], { canto: 1.2, paso: 5, dentro: [40, 0, 0] });
export function cvMarcoInstrumentos() { const s = rect(39, 16.4, 4); s.holes.push(new THREE.Path(rect(32.6, 11.8, 2.6).getPoints(8).reverse())); return new Moto().lamina(O, s, (z, y) => [-3 - 0.002 * z * z, y, z], { canto: 3, paso: 4, dentro: [40, 0, 0] }); }
export function cvBloqueCentral() {            // marco del radio, el clima y las rejillas
  const s = contorno([[-10.4, 52], [14.4, 52], [15.4, 68], [14.8, 87.4], [-10.8, 87.4], [-11.4, 68]], 2.4); for (const [a, b] of [[80.6, 86], [73, 79.4], [63.6, 71.6]]) s.holes.push(vuelta([[-8.6, a], [12.6, a], [12.6, b], [-8.6, b]], 0.8));
  return new Moto().lamina(O, s, (z, y) => [CARA(y) - 0.4, y, z], { canto: 1.8, paso: 3, dentro: [90, 70, 0] });
}
export function cvRadio() {                    // Bose con casete y mandos de disco
  const m = impreso('cv-radio', 768, 232, (c, w, h) => { c.fillStyle = '#121416'; c.fillRect(0, 0, w, h); c.fillStyle = '#06231c'; c.fillRect(200, 22, 368, 70); texto(c, 'FM 98.7', 300, 58, 44, '#74efb4', { alinear: 'center' }); texto(c, '10:24', 500, 58, 40, '#74efb4', { alinear: 'center' }); c.fillStyle = '#000'; c.fillRect(200, 108, 368, 34); for (let i = 0; i < 6; i++) { c.fillStyle = '#2b2f33'; c.fillRect(200 + i * 62, 158, 56, 50); texto(c, String(i + 1), 228 + i * 62, 184, 28, '#eef0f1', { alinear: 'center' }); } texto(c, 'BOSE', 96, 206, 26, '#cfd4d8', { alinear: 'center', peso: 800 }); for (let j = 0; j < 3; j++) { c.fillStyle = '#2b2f33'; c.fillRect(590, 24 + j * 62, 150, 48); texto(c, ['AM/FM', 'TAPE', 'SEEK'][j], 665, 49 + j * 62, 24, '#eef0f1', { alinear: 'center' }); } }, { roughness: 0.5, side: THREE.DoubleSide });
  const d = new Moto().suave(C.negro, [16, 6.2, 20.6], [CARA(76) + 8.4, 76.2, 2], 0.5).lamina(m, rect(20.6, 6, 0.3, 2, 76.2), (z, y) => [CARA(y) + 0.3, y, z], { canto: 0, paso: 60, dentro: [90, 76, 0] }); return d.cil(C.negroMate, 1.4, 1.6, [CARA(77) - 0.4, 77, -5.6], 'x', 30);
}
export function cvControlClima() {             // automatico, con temperatura para cada lado
  const m = impreso('cv-clima', 768, 288, (c, w, h) => { c.fillStyle = '#121416'; c.fillRect(0, 0, w, h); c.fillStyle = '#06231c'; c.fillRect(220, 24, 330, 78); texto(c, '72   AUTO   72', 385, 64, 40, '#74efb4', { alinear: 'center' }); ['AUTO', 'OFF', 'A/C', 'DEF', 'MODE', 'REC'].forEach((t, i) => { const x = 220 + (i % 3) * 112, y = 126 + Math.floor(i / 3) * 72; c.fillStyle = '#2b2f33'; c.fillRect(x, y, 104, 60); texto(c, t, x + 52, y + 31, 26, '#eef0f1', { alinear: 'center' }); }); }, { roughness: 0.5, side: THREE.DoubleSide });
  const d = new Moto().suave(C.negro, [12, 7.6, 20.6], [CARA(67) + 6.4, 67.6, 2], 0.5).lamina(m, rect(20.6, 7.4, 0.3, 2, 67.6), (z, y) => [CARA(y) + 0.3, y, z], { canto: 0, paso: 60, dentro: [90, 67, 0] }); for (const z of [-5.4, 9.4]) d.cil(C.negroMate, 2.2, 1.8, [CARA(67.6) - 0.5, 67.6, z], 'x', 36).caja(C.blanco, [0.1, 1.2, 0.24], [CARA(67.6) - 1.45, 68.8, z]); return d;
}
export const cvRejilla = (w, h) => { const d = new Moto(); d.piel(O, [[0, 1], [0.8, 1.03], [0.8, 0.88], [-3, 0.86]].map(([x, k]) => rect(w * k, h * k, 0.9).getPoints(5).map((p) => [-x, p.y, p.x])), { tapas: false }).caja(C.negroMate, [0.4, h * 0.86, w * 0.86], [3, 0, 0]); for (let i = 0; i < 4; i++) d.caja(O, [2.2, 0.26, w * 0.86], [0.4, h * (-0.3 + i * 0.2), 0], [0, 0, 12]); for (let i = 0; i < 3; i++) d.caja(O, [1.4, h * 0.8, 0.2], [2.2, 0, w * (-0.22 + i * 0.22)]); return d.suave(C.plastico, [0.8, 1, 1], [-0.6, 0, 0], 0.3); };
export function cvGuantera() { const d = new Moto(); return d.suave(C.interior, [2.4, 11, 34], [0, 0, 0], 1.1).suave(O, [12, 9, 31], [7, 0, 0], 1).suave(C.negroMate, [1, 2, 7], [-1.1, 3.4, 0], 0.4).cil(C.acero, 0.7, 0.8, [-1.5, 3.4, 6], 'x', 16); }
export const cvAgarradera = () => new Moto().tubo(C.piel, [[50, 71, 25], [45.6, 71.6, 27], [43.4, 72, 36], [43.6, 72, 46], [46, 71.6, 55], [50, 71, 57]], 1.7, 60, 14);
export const cvPanelRodillas = () => new Moto().lamina(O, contorno([[-61, 50], [-15, 50], [-14, 66], [-61, 68]], 3), (z, y) => [Math.min(45.4 - (y - 50) * 0.02, frenteX(z) - 2), y, z], { canto: 1.6, paso: 7, dentro: [90, 60, -40] });

// ---------- Consola ----------
const consY = (x) => 50.4 + 5 * suave((x - 26) / 18) + 4.6 * suave((-12 - x) / 8);
export function cvConsola() { const d = new Moto(); return d.piel(C.interior, tira(40, (t) => { const x = 47 - 110 * t, y = consY(x), w = 14.6 + 1.4 * suave((x - 30) / 14); return [[x, 18, -w - 1.4], [x, y - 5, -w], [x, y - 1, -w + 1], [x, y, -w + 3.4], [x, y, w - 3.4], [x, y - 1, w - 1], [x, y - 5, w], [x, 18, w + 1.4]]; }), { tapas: true }); }
export function cvPlacaConsola() { const d = new Moto(), s = contorno([[-8, -8.6], [34, -8.6], [34, 8.6], [-8, 8.6]], 3); return d.lamina(C.negroPiano, s, (x, z) => [x, consY(x) + 0.4, z], { canto: 0.6, paso: 4, dentro: [10, 0, 0] }).suave(C.negroMate, [7, 0.5, 5], [28, consY(28) + 0.8, -3], 0.2).suave(C.plastico, [6, 1.2, 6], [28.4, consY(28) + 0.9, 4.4], 0.4); }
export function cvFundaPalanca() { const d = new Moto(); return d.piel(C.piel, tira(14, (t) => { const r = 6.4 * (1 - t) ** 0.7 + 1, y = 9.6 * t + 0.35 * Math.sin(t * 20); return Array.from({ length: 28 }, (_, i) => { const a = i / 28 * TAU; return [super2(Math.cos(a), 0.7) * r * 1.1 - 1.4 * t, y, super2(Math.sin(a), 0.7) * r]; }); })).piel(C.plastico, [[0, 1.03], [0.8, 1], [0.8, 0.88], [0, 0.88]].map(([y, k]) => rect(16 * k, 14.4 * k, 3).getPoints(5).map((p) => [p.x, y, p.y])), { tapas: false }); }
export function cvPomo() { const d = new Moto(); d.tornoSuave(C.piel, [[0.9, -2.6], [1.7, -1.6], [2.5, 0.6], [2.5, 2], [1.8, 3], [0, 3.3]], [0, 0, 0], 'y', 36).torno(C.cromo, [[0.9, -3], [1.5, -2.8], [1.6, -1.8], [1, -1.6]], [0, 0, 0], 'y', 28); return d.lamina(impreso('cv-pomo', 256, 256, (c, w, h) => { c.fillStyle = '#0b0c0e'; c.fillRect(0, 0, w, h); c.strokeStyle = '#e8ebee'; c.lineWidth = 7; c.beginPath(); c.moveTo(60, 128); c.lineTo(212, 128); [60, 110, 160, 212].forEach((x, i) => { c.moveTo(x, i === 3 ? 128 : 78); c.lineTo(x, 178); }); c.stroke(); [['1', 60, 54], ['2', 60, 204], ['3', 110, 54], ['4', 110, 204], ['5', 160, 54], ['6', 160, 204], ['R', 212, 204]].forEach(([t, x, y]) => texto(c, t, x, y, 38, '#e8ebee', { alinear: 'center' })); }, { roughness: 0.3, side: THREE.DoubleSide }), (() => { const s = new THREE.Shape(); s.absarc(0, 0, 1.6, 0, TAU); return s; })(), (z, x) => [x, 3.36 - 0.06 * (z * z + x * x), z], { canto: 0, paso: 60, dentro: [0, -20, 0] }); }
export const cvApoyabrazos = () => { const d = new Moto(); cojin(d, 30, 19, 6, { punta: 1, pliegues: 0 }); return d.suave(O, [28, 5, 17], [15, -3.6, 0], 0.8); };

// ---------- Tapizados ----------
const TROPA = (x, y, k = 0) => [x, y, ancho(x, y) - 8.4 - k];
export const cvForro = par(() => {             // puerta: descansabrazos curvo, manija y bolsillo
  const d = new Moto(), op = { dentro: AFUERA }, z = (x, y) => ancho(x, y) - 9.4;
  d.lamina(C.interior, contorno([[55, 28], [55, bordeY(55) - 1.4], [-58, bordeY(-58) - 1.4], [-57, 50], [-52, 28]], 4), (x, y) => TROPA(x, y, 1.6 * suave((y - 60) / 6) * suave((86 - y) / 8)), { ...op, paso: 5, canto: 1.4 });
  d.lamina(C.piel, contorno([[42, 66], [34, 78], [10, 80], [-20, 77], [-42, 72], [-46, 64], [-20, 62], [16, 62]], 5), (x, y) => TROPA(x, y, 3), { ...op, paso: 3, canto: 2 });
  d.piel(O, tira(26, (t) => { const x = 34 - 80 * t, y = 62 - 1.6 * t, g = Math.sin(Math.PI * Math.min(1, 0.06 + 0.94 * t)) ** 0.6, w = z(x, 62); return [[x, y - 5, w + 1], [x, y - 3.4, w - 4 * g - 1], [x, y, w - 5.4 * g - 1], [x, y + 1.2, w - 3 * g - 0.6], [x, y + 1.4, w + 1]]; }));
  d.suave(C.negroMate, [11, 5, 1.6], [32, 76, z(32, 76) - 1.4], 1.4).suave(C.cromo, [8.6, 1.6, 1.2], [32.4, 76, z(32, 76) - 2.6], 0.5).suave(O, [44, 11, 4], [-10, 37, z(-10, 37) - 1.4], 1.6);
  d.cil(O, 8.6, 1.4, [36, 45, z(36, 45) - 0.4], 'z', 44); for (let i = 1; i < 7; i++) d.aro(C.negroMate, i * 1.3, 0.12, [36, 45, z(36, 45) - 1.1], 'z', 32); return d;
});
export const cvForroPilar = par(() => new Moto().entre(C.interior, tira(16, (t) => { const v = 4 + 74 * t, p = parabrisas(parabrisasW(v) - 0.6, v); return [p[0] - 5, p[1] - 5, p[2] - 0.4]; }), tira(16, (t) => { const v = 4 + 74 * t, p = parabrisas(parabrisasW(v) - 5, v); return [p[0] - 2.4, p[1] - 2.8, p[2]]; }), -0.8));
export const cvForroPilarB = par(() => new Moto().lamina(C.interior, contorno([[-64, 56], [-64, 84], [-60, 102], [-52, 112], [-60, 113], [-74, 104], [-86, 90], [-84, 66]], 3), (x, y) => [x, y, Math.min(66, ancho(x, Math.min(y, 80)) - 12) - 0.72 * Math.max(0, y - 84)], { paso: 5, canto: 1.4, dentro: AFUERA }));
export function cvForroArco() { const w = (x) => 46; return new Moto().lamina(C.interior, contorno([[-47, -w()], [-47, w()], [-64, w()], [-64, -w()]], 2), (x, z) => { const p = techo(x, z); return [p[0], p[1] - 5.6, p[2]]; }, { paso: 6, canto: 1.2, dentro: [-50, 300, 0] }); }
export const cvForroEstribo = par(() => new Moto().suave(O, [108, 2, 9], [-1, 27.6, 68], 0.8).suave(C.aluminio, [70, 0.4, 4], [-1, 28.7, 69], 0.1).suave(O, [108, 11, 1.6], [-1, 22, 63.6], 0.6));
const fondo = (x, z) => 17.4 + 26 * suave((x - 62) / 26) + 0 * z;
export const cvAlfombra = par(() => new Moto().piel(C.alfombra, tira(26, (i) => tira(18, (j) => { const x = -58 + 142 * i, z = 16.6 + 45 * j; return [x, fondo(x, z) + 0.12 * Math.sin(x * 2) * Math.sin(z * 2), Math.min(z, 61 - 6 * suave((x - 60) / 28))]; })), { tapas: false, cerrada: false }));
export function cvAlfombraCarga() { return new Moto().lamina(C.alfombra, contorno([[-72, -51], [-72, 51], [-172, 51], [-174, 0], [-172, -51]], 4), (x, z) => [x, 66.4 - 2 * suave((-150 - x) / 30), z], { canto: 1, paso: 8, dentro: [-130, 0, 0] }); }
export const cvTapaCompartimiento = (w) => new Moto().suave(C.alfombra, [29, 1.4, w], [0, 0, 0], 0.5).suave(C.negroMate, [2.4, 0.5, 6], [-11, 0.8, 0], 0.2);
export function cvTapete() { const d = new Moto(); d.suave(C.alfombra, [44, 1, 36], [0, 0, 0], 0.4).suave(C.hule, [16, 0.4, 20], [4, 0.6, 0], 0.15); return d; }
export const cvVisera = par(() => new Moto().en([0, 112.4, 27], [0, 0, 20], (q) => q.suave(C.interior, [13, 1.6, 36], [-3, -1, 0], 0.7).cil(O, 0.6, 38, [3.4, -0.6, 0], 'z', 12)));
export function cvCortinaCarga() { return new Moto().cil(O, 2.4, 100, [-74, 84, 0], 'z', 28).piel(C.negroMate, tira(14, (t) => [[-76 - 90 * t, 85 + 0.6 * t, -49], [-76 - 90 * t, 85 + 0.6 * t - 0.6, 0], [-76 - 90 * t, 85 + 0.6 * t, 49]]), { tapas: false, cerrada: false }).cil(C.plastico, 0.8, 100, [-166, 85.6, 0], 'z', 16); }
