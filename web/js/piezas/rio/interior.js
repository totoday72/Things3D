// Interior del Rio: tablero, asientos, tapizados y lo que va en la cabina.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, rad } from './../moto/forma.js';
import { K, Moto, par, lados, ancho, techo, cintura, parabrisas, parabrisasW, luneta, lunetaW, ALTO_LU, pisoY, suave } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const super2 = (a, e) => Math.sign(a) * Math.abs(a) ** e;
const suaviza = (pts, n = 24) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());
const vuelta = (pts, r) => new THREE.Path(contorno(pts, r).getPoints(8).reverse());
const AFUERA = [0, 60, 300];

// ---------- Asientos ----------
const ROMBOS = impreso('kr-rombos', 512, 512, (c, w, h) => { c.fillStyle = '#33363c'; c.fillRect(0, 0, w, h); c.strokeStyle = '#474b53'; c.lineWidth = 3; for (let i = -10; i <= 20; i++) { c.beginPath(); c.moveTo(i * 52, 0); c.lineTo(i * 52 + h * 0.62, h); c.moveTo(i * 52, 0); c.lineTo(i * 52 - h * 0.62, h); c.stroke(); } for (let i = 0; i < 5000; i++) { c.fillStyle = i % 2 ? 'rgba(255,255,255,.04)' : 'rgba(0,0,0,.1)'; c.fillRect(i * 97 % w, i * 61 % h, 2, 2); } }, { roughness: 0.96 });
// Cojin a lo largo de +x. La cara de arriba es la que toca la persona y lleva un centro acolchado en rombos.
function cojin(d, L, W, H, { bol = 0, punta = 1.4, estrecho = 0, z0 = 0, centro = true } = {}) {
  const N = 44, medio = (t) => { const u = 2 * t - 1, k = Math.max(0.02, 1 - Math.abs(u) ** (4 / punta)) ** 0.5; return [W / 2 * (1 - estrecho * t) * (0.86 + 0.14 * k), k]; };
  const alza = (q, k) => k * (bol * suave((q - 0.5) / 0.3) * (1 - 0.7 * suave((q - 0.86) / 0.14)) + 0.5 * (1 - q) - 0.35 * Math.exp(-(((q - 0.56) / 0.035) ** 2)));
  d.piel(K.tela, tira(26, (t) => { const [w, k] = medio(t); return Array.from({ length: N }, (_, i) => { const a = i / N * Math.PI * 2, z = super2(Math.cos(a), 0.5) * w, s = Math.sin(a); return [L * t, super2(s, 0.5) * H / 2 * k + (s > 0 ? alza(Math.abs(z) / w, k) : 0), z0 + z]; }); }));
  const arriba = (x, z, h = 0.12) => { const t = x / L, [w, k] = medio(t), q = Math.min(0.99, Math.abs(z - z0) / w); return [x, (1 - q ** 4) ** 0.25 * H / 2 * k + alza(q, k) + h, z]; };
  if (centro) { const b = W * 0.27; d.lamina(ROMBOS, contorno([[L * 0.12, z0 - b], [L * 0.12, z0 + b], [L * 0.5, z0 + b * 1.04], [L * 0.72, z0 + b * 0.8], [L * 0.8, z0], [L * 0.72, z0 - b * 0.8], [L * 0.5, z0 - b * 1.04]], 6), arriba, { canto: 0, paso: 3, dentro: [L / 2, -80, z0] }); }
  lados((s) => d.tubo(K.interiorOscuro, tira(14, (t) => arriba(L * (0.06 + 0.86 * t), z0 + s * W * 0.34 * (1 - estrecho * t), 0.06)), 0.14, 30, 5));
  return d;
}
export const krCojin = (L, W, H, bol = 0, estrecho = 0, divisiones = 1) => { const d = new Moto(); for (let i = 0; i < divisiones; i++) cojin(d, L, W / divisiones, H, { bol, estrecho, z0: W * ((i + 0.5) / divisiones - 0.5), centro: divisiones === 1 || i !== 1 }); return d; };
export const krCabecera = (W) => { const d = new Moto(); cojin(d, 15, W, 9, { centro: false, punta: 1.6 }); lados((s) => d.cil(K.cromo, 0.6, 14, [-5, 0, s * W * 0.24], 'x', 14)); return d; };

// ---------- Tablero ----------
const domo = (z) => suave((21 - Math.abs(z + 36)) / 8), centro = (z) => suave((15.4 - Math.abs(z)) / 3);
const cara = (z, y) => 51.4 + 0.0024 * z * z + 0.1 * (y - 80);      // frente del bloque central
export function krTableroMandos() {
  const d = new Moto(), W = 69.6;
  return Object.assign(d.piel(K.interiorOscuro, tira(90, (t) => {
    const z = -W + 2 * W * t, k = domo(z), c = centro(z), b = 9 * suave((Math.abs(z) - 50) / 20), g = suave((z - 17) / 5) * suave((62 - z) / 6);
    const f = (y) => cara(Math.min(15, Math.abs(z)), y) + 0.8, m = (a, y) => [a + (f(y) - a) * c, y];
    return [[95 - b * 1.7, 97.6], [84 - b * 0.6, 99.2 + 0.6 * k], [70, 99 + 2.8 * k], [60 + 1.6 * c, 97.6 + 5 * k], m(56 + b * 0.2, 95 + 5.6 * k), m(56 + 3 * k, 92.6 + 5 * k), m(57.4 + 9 * k, 89 + 2 * k), m(56.8 + 8 * k, 82 - k), m(55.6 + 2 * k, 77), m(55 - 1.2 * g, 72), m(58 - 1.8 * g, 63), m(64, 57), [74 - 10 * c, 54 - 4 * c], [88, 56], [95 - b * 1.7, 74]].map(([x, y]) => [x, y, z]);
  })), { cajas: [[74, 78, 0, 40, 40, 139]] });
}
export function krMarcoRejillas() { // marco plateado de las dos rejillas centrales, con el boton de emergencia en medio
  const s = contorno([[-14.6, 87], [14.6, 87], [15.4, 94.8], [-15.4, 94.8]], 1.6), h = (a, b) => vuelta([[a, 88], [b, 88], [b, 93.8], [a, 93.8]], 0.8); s.holes.push(h(-13.8, -2.6), h(2.6, 13.8)); return new Moto().lamina(K.plataInt, s, (z, y) => [cara(z, y) - 0.5, y, z], { canto: 1.4, paso: 3, dentro: [90, 90, 0] });
}
export function krPanelRadio() { // panel negro brillante que rodea la pantalla
  const s = contorno([[-14, 74.6], [14, 74.6], [14.6, 86.4], [-14.6, 86.4]], 1.8); s.holes.push(vuelta([[-10.6, 75.8], [10.6, 75.8], [10.6, 85.6], [-10.6, 85.6]], 0.6)); return new Moto().lamina(K.negroPiano, s, (z, y) => [cara(z, y) - 0.3, y, z], { canto: 1.4, paso: 3, dentro: [90, 80, 0] });
}
export function krRadio() { // pantalla de 7 pulgadas con teclas a los lados
  const m = impreso('kr-pantalla', 768, 460, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#10233c'); g.addColorStop(1, '#050a12'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(0, 0, w, 58); texto(c, '10:24', w - 70, 30, 32, '#fff', { alinear: 'center' }); texto(c, 'THINGS3D', 100, 30, 26, '#cfe0f0', { alinear: 'center' });
    ['Radio', 'Media', 'Teléfono', 'Cámara', 'Ajustes', 'CarPlay'].forEach((t, i) => { const x = 40 + (i % 3) * 236, y = 90 + Math.floor(i / 3) * 176; c.fillStyle = ['#c0392b', '#2471a3', '#1e8449', '#7d6608', '#566573', '#117a65'][i]; c.beginPath(); c.roundRect(x, y, 212, 150, 18); c.fill(); texto(c, t, x + 106, y + 80, 34, '#fff', { alinear: 'center' }); });
  }, { roughness: 0.2, emissive: '#ffffff', emissiveIntensity: 0.04, side: THREE.DoubleSide });
  const d = new Moto(); d.suave(K.negro, [16, 9.4, 20.6], [60.4, 80.6, 0], 0.5);
  d.lamina(m, rect(15.4, 8.6, 0.2, 0, 80.7), (z, y) => [cara(z, y) + 0.4, y, z], { canto: 0, paso: 60, dentro: [90, 80, 0] });
  lados((s) => { for (let i = 0; i < 4; i++) d.suave(K.negroMate, [0.8, 1.7, 1.8], [cara(9.2, 80) + 0.5, 77.6 + i * 2.1, s * 9.2], 0.2); }); return d;
}
export function krControlClima() { // panel plateado redondeado con tres perillas y cuatro botones
  const s = contorno([[-12.6, 64.4], [12.6, 64.4], [15.2, 68.4], [14.4, 73.6], [-14.4, 73.6], [-15.2, 68.4]], 2.8), d = new Moto(); d.lamina(K.plataInt, s, (z, y) => [cara(z, y) - 0.9, y, z], { canto: 2.6, paso: 3, dentro: [90, 70, 0] });
  d.lamina(K.interiorOscuro, contorno([[-11.8, 65.2], [11.8, 65.2], [13.6, 68.6], [13, 72.8], [-13, 72.8], [-13.6, 68.6]], 2.4), (z, y) => [cara(z, y) - 1.05, y, z], { canto: 0.3, paso: 3, dentro: [90, 70, 0] });
  for (const z of [-8.8, 0, 8.8]) d.en([cara(z, 70) - 1.2, 70, z], [0, 0, 0], (q) => q.cil(K.negroMate, 2.3, 1.8, [-0.8, 0, 0], 'x', 36).cil(K.plataInt, 2.4, 0.5, [-0.3, 0, 0], 'x', 36).caja(K.negroMate, [1, 4.2, 0.9], [-1.7, 0, 0]).caja(K.blanco, [0.1, 1, 0.24], [-2.22, 1.4, 0]));
  for (let i = 0; i < 4; i++) d.suave(K.negroMate, [0.8, 1.3, 3.4], [cara(5, 66) - 1.2, 66.2, -6.6 + i * 4.4], 0.3); return d;
}
export function krPortaObjetos() { const d = new Moto(), s = contorno([[-12, 50], [12, 50], [13, 63.6], [-13, 63.6]], 2); s.holes.push(vuelta([[-10.4, 52], [10.4, 52], [11, 62], [-11, 62]], 1.4)); d.lamina(K.interiorOscuro, s, (z, y) => [cara(z, y) + 0.6, y, z], { canto: 2, paso: 4, dentro: [90, 60, 0] }).suave(K.negroMate, [1, 10, 21], [59, 57, 0], 0.4).suave(K.interiorOscuro, [9, 1, 21], [55, 52, 0], 0.4); for (const [z, r] of [[-6, 1.4], [6, 1.4]]) d.cil(K.cromo, r, 1, [58, 59.4, z], 'x', 24).cil(K.negro, r * 0.8, 1.2, [57.9, 59.4, z], 'x', 20); return d.suave(K.acero, [0.6, 0.9, 1.8], [58, 59.4, 0], 0.2); }
export const krRejilla = (w, h) => { const d = new Moto(); d.piel(K.interiorOscuro, [[0, 1], [0.9, 1.03], [0.9, 0.88], [-3, 0.86]].map(([x, k]) => rect(w * k, h * k, 0.9).getPoints(5).map((p) => [-x, p.y, p.x])), { tapas: false }).caja(K.negroMate, [0.4, h * 0.86, w * 0.86], [3, 0, 0]); for (let i = 0; i < 4; i++) d.caja(K.interiorOscuro, [2.2, 0.26, w * 0.86], [0.4, h * (-0.3 + i * 0.2), 0], [0, 0, 12]); return d.suave(K.plataInt, [0.8, 1, 1], [-0.6, h * 0.1, 0], 0.3); };
export function krRejillaLado() { const d = new Moto(); d.piel(K.plataInt, [[0, 1], [1, 1.04], [1, 0.88], [0, 0.86]].map(([x, k]) => rect(7 * k, 12 * k, 2.6).getPoints(6).map((p) => [-x, p.y, p.x])), { tapas: false }).caja(K.negroMate, [0.4, 10.4, 6], [2.4, 0, 0]); for (let i = 0; i < 6; i++) d.caja(K.interiorOscuro, [2, 0.3, 6], [0.6, -4 + i * 1.6, 0], [0, 0, 14]); return d.piel(K.interiorOscuro, [[0.2, 0.86], [-2.6, 0.84]].map(([x, k]) => rect(7 * k, 12 * k, 2.2).getPoints(6).map((p) => [-x, p.y, p.x])), { tapas: false }); }
export function krInstrumentos() { // tres relojes redondos: revoluciones, velocidad y pantalla con gasolina
  const m = impreso('kr-instrumentos', 1024, 420, (c, w, h) => {
    c.fillStyle = '#0a0c0f'; c.fillRect(0, 0, w, h);
    const reloj = (x, y, r, n, max, rot, valor, tam) => {
      c.strokeStyle = '#d5dadf'; c.lineWidth = 7; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); const g = c.createRadialGradient(x, y, r * 0.2, x, y, r); g.addColorStop(0, '#1b1f25'); g.addColorStop(1, '#07080a'); c.fillStyle = g; c.fill();
      for (let i = 0; i <= n * 2; i++) { const a = rad(135 + 270 * i / (n * 2)), q = i % 2 ? 0.88 : 0.82; c.strokeStyle = '#f2f4f5'; c.lineWidth = i % 2 ? 2 : 5; c.beginPath(); c.moveTo(x + Math.cos(a) * r * q, y + Math.sin(a) * r * q); c.lineTo(x + Math.cos(a) * r * 0.94, y + Math.sin(a) * r * 0.94); c.stroke(); if (!(i % 2)) texto(c, String(Math.round(max * i / (n * 2))), x + Math.cos(a) * r * 0.65, y + Math.sin(a) * r * 0.65, tam, '#f2f4f5', { alinear: 'center' }); }
      texto(c, rot, x, y + r * 0.5, tam * 0.72, '#c9d3dc', { alinear: 'center' }); const a = rad(135 + 270 * valor); c.strokeStyle = '#ff3b1f'; c.lineWidth = 8; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * r * 0.82, y + Math.sin(a) * r * 0.82); c.stroke(); c.fillStyle = '#2a2e33'; c.beginPath(); c.arc(x, y, r * 0.15, 0, 7); c.fill();
    };
    reloj(180, 220, 138, 8, 8, 'x1000 rpm', 0, 30); reloj(512, 210, 192, 12, 240, 'km/h', 0, 32);
    c.strokeStyle = '#d5dadf'; c.lineWidth = 7; c.beginPath(); c.arc(844, 220, 138, 0, 7); c.stroke(); c.fillStyle = '#0d1c2b'; c.fill(); texto(c, '000017 km', 844, 190, 36, '#dff0ff', { alinear: 'center' }); texto(c, '24 °C', 844, 240, 32, '#dff0ff', { alinear: 'center' });
    for (const [y, t, u] of [[130, 'C', 'H'], [300, 'E', 'F']]) { texto(c, t, 770, y, 30, '#f2f4f5', { alinear: 'center' }); texto(c, u, 918, y, 30, '#f2f4f5', { alinear: 'center' }); for (let i = 0; i < 6; i++) { c.fillStyle = i < 4 ? '#e9f4ff' : '#33424f'; c.fillRect(794 + i * 17, y - 8, 12, 16); } }
  }, { roughness: 0.35, emissive: '#ffffff', emissiveIntensity: 0, side: THREE.DoubleSide });
  const d = new Moto(); d.suave(K.plastico, [6, 14, 35], [3.6, 0, 0], 1.6).lamina(m, rect(34, 13, 3), (z, y) => [0.5, y, z], { canto: 0, paso: 60, dentro: [40, 0, 0] });
  for (const [z, r] of [[-11, 4.7], [0, 6.5], [11, 4.7]]) d.aro(K.plataInt, r, 0.22, [0.2, z ? -0.3 : 0, z], 'x', 48); return d;
}
export const krMicaInstrumentos = () => new Moto().lamina(K.vidrio ?? K.lente, rect(35, 13.6, 3), (z, y) => [-2.4 + 0.0016 * z * z, y, z], { canto: 1.4, paso: 5, dentro: [40, 0, 0] });
export const krPanelRodillas = () => new Moto().lamina(K.interiorOscuro, contorno([[-62, 57], [-17, 57], [-17, 72], [-62, 74]], 3), (z, y) => [58.6 - (y - 57) * 0.26, y, z], { canto: 1.6, paso: 8, dentro: [90, 65, -40] });
export function krGuantera() { const d = new Moto(); return d.suave(K.interiorOscuro, [2.6, 14, 42], [0, 0, 0], 1.2).suave(K.interiorOscuro, [14, 10, 38], [8, 0, 0], 1).suave(K.negroMate, [1.2, 2, 11], [-1.2, 4.2, 0], 0.5); }
export function krTapaVolante() { const d = new Moto(); d.suave(K.interiorOscuro, [12.6, 10.6, 3], [0, 0, 0], 2.4).suave(K.galvanizado, [9, 7, 2.4], [0, 0, -2], 0.8); d.lamina(impreso('kr-emblema-vol', 256, 128, (c, w, h) => { c.fillStyle = '#26282c'; c.fillRect(0, 0, w, h); c.strokeStyle = '#e3e7ea'; c.lineWidth = 9; c.beginPath(); c.ellipse(w / 2, h / 2, 112, 54, 0, 0, 7); c.stroke(); texto(c, 'KIΛ', w / 2, h / 2 + 4, 66, '#e3e7ea', { peso: 800, alinear: 'center' }); }, { roughness: 0.3 }), (() => { const s = new THREE.Shape(); s.absellipse(0, 0.8, 3.2, 1.7, 0, Math.PI * 2); return s; })(), (x, y) => [x, y, 1.62], { canto: 0, paso: 60, dentro: [0, 0, -40] }); return d; }

// ---------- Consola ----------
export function krConsola() {
  const d = new Moto(), alto = (x) => 46.6 + 5 * suave((x - 34) / 18) - 0.6 * suave((-8 - x) / 10); d.piel(K.interior, tira(34, (t) => { const x = 56 - 108 * t, y = alto(x), w = 10.6 + 1.6 * suave((x - 34) / 14); return [[x, 34, -w], [x, y - 2, -w + 0.6], [x, y, -w + 2.4], [x, y, w - 2.4], [x, y - 2, w - 0.6], [x, 34, w]]; }));
  d.suave(K.plataInt, [26, 0.8, 15], [27, 47.2, 0], 0.4); lados((s) => d.torno(K.negroMate, [[0, -5], [3.6, -5], [3.9, 0.3], [4.3, 0.6]], [s > 0 ? 7 : -2, 47, 3.6], 'y', 32)); return d.suave(K.negroMate, [20, 0.6, 5], [2, 47, -5.4], 0.3);
}
export function krPalancaCambios() { // bota de cuero sintetico y pomo con el patron de seis marchas
  const d = new Moto(); d.piel(K.negroMate, tira(12, (t) => { const r = 5.6 * (1 - t) ** 0.7 + 1.2, y = 9 * t + 0.35 * Math.sin(t * 18); return Array.from({ length: 24 }, (_, i) => { const a = i / 24 * Math.PI * 2; return [super2(Math.cos(a), 0.7) * r * 1.15 + 0.4 * t, y, super2(Math.sin(a), 0.7) * r]; }); }));
  d.piel(K.cromo, [[0, 1.02], [1, 1], [1, 0.9], [0, 0.9]].map(([y, k]) => rect(14.6 * k, 13 * k, 3).getPoints(5).map((p) => [p.x, y, p.y])), { tapas: false }).tubo(K.cromo, [[0.4, 7, 0], [1, 12, 0]], 1).tornoSuave(K.negroPiano, [[1.1, 11], [1.7, 13], [2.4, 16], [2.5, 18], [1.9, 19.4], [0, 19.8]], [1, 0, 0], 'y', 32).torno(K.cromo, [[1.8, 12.4], [2, 12.4], [2.3, 14.2], [2, 14.2]], [1, 0, 0], 'y', 32);
  return d.lamina(impreso('kr-pomo', 256, 256, (c, w, h) => { c.fillStyle = '#0b0c0e'; c.fillRect(0, 0, w, h); c.strokeStyle = '#e8ebee'; c.lineWidth = 7; const X = [48, 96, 144, 192]; c.beginPath(); c.moveTo(48, 128); c.lineTo(192, 128); X.forEach((x, i) => { c.moveTo(x, i ? 78 : 78); c.lineTo(x, i ? 178 : 128); }); c.stroke(); [['R', 48, 54], ['1', 96, 54], ['2', 96, 206], ['3', 144, 54], ['4', 144, 206], ['5', 192, 54], ['6', 192, 206]].forEach(([t, x, y]) => texto(c, t, x, y, 40, '#e8ebee', { alinear: 'center' })); }, { roughness: 0.3 }), (() => { const s = new THREE.Shape(); s.absarc(0, 1, 1.7, 0, Math.PI * 2); return s; })(), (z, x) => [x, 19.85 - 0.06 * (z * z + (x - 1) ** 2), z], { canto: 0, paso: 60, dentro: [0, -20, 0] });
}
export const krApoyabrazos = () => { const d = new Moto(); return cojin(d, 26, 12, 7, { centro: false, punta: 1 }).suave(K.interiorOscuro, [24, 6, 9], [13, -4, 0], 0.8); };

// ---------- Tapizados ----------
const TROPA = (x, y, k = 0) => [x, y, ancho(x, y) - 7.6 - k];
export const krForro = par((cual) => { // tapizado con una franja curva que nace del descansabrazos y rodea la manija
  const d = new Moto(), c = cual ? -56 : 32, e = cual ? 0.86 : 1;
  const s = contorno(cual ? [[-25, 34], [-25, cintura(-25) + 0.6], [-110, cintura(-110) + 0.6], [-108, 90], [-99, 74], [-90, 60], [-84, 47], [-80, 34]] : [[78, 34], [82, 50], [86, 74], [86, cintura(86) + 0.6], [-16, cintura(-16) + 0.6], [-16, 34]], 3);
  const f = (h) => (x, y) => TROPA(x, y, h + 1.2 * suave((y - 62) / 6) * suave((86 - y) / 8)); d.lamina(K.interior, s, f(0), { paso: 5, canto: 1.4, dentro: AFUERA });
  const X = (u) => c + u * e, a = suaviza([[X(38), 72], [X(30), 81], [X(16), 87], [X(-4), 86], [X(-24), 78.4], [X(-40), 70]].map(([x, y]) => [x, y, 0]), 30), b = suaviza([[X(38), 63], [X(29), 74], [X(16), 80.6], [X(-3), 80.6], [X(-22), 74], [X(-40), 64.6]].map(([x, y]) => [x, y, 0]), 30);
  d.lamina(K.interiorOscuro, contorno([...a, ...[...b].reverse()].filter((_, i) => i % 3 === 0).map(([x, y]) => [x, y]), 1.4), f(2.4), { paso: 3, canto: 2.4, dentro: AFUERA });
  const z = (x, y) => ancho(x, y) - 9; d.piel(K.interiorOscuro, tira(24, (t) => { const x = X(30 - 66 * t), y = 68.6 - 3 * t, g = Math.sin(Math.PI * Math.min(1, 0.08 + 0.92 * t) ** 0.8), z1 = z(x, 68); return [[x, y - 4, z1 + 1], [x, y - 3, z1 - 3.4 * g - 1], [x, y, z1 - 5 * g - 1], [x, y + 1, z1 - 3 * g - 0.6], [x, y + 1.2, z1 + 1]]; }));
  d.suave(K.negroMate, [10, 5.6, 1.6], [X(22), 82.6, z(X(22), 82) - 1.2], 1.4).suave(K.plataInt, [8.6, 1.8, 1.2], [X(22.4), 82.6, z(X(22), 82) - 2.4], 0.5, [0, 0, 6]).suave(K.negroMate, [12, 1, 3.6], [X(-6), 69.4, z(X(-6), 68) - 3.4], 0.4);
  d.suave(K.interiorOscuro, [46 * e, 11, 4.4], [X(4), 43, z(X(4), 43) - 1.4], 1.6); const p = cual ? [-42, 53] : [66, 52]; d.cil(K.interiorOscuro, cual ? 6.4 : 8, 1.4, [p[0], p[1], z(...p) - 0.4], 'z', 40); for (let i = 1; i < 6; i++) d.aro(K.negroMate, i * (cual ? 1.1 : 1.4), 0.12, [p[0], p[1], z(...p) - 1.1], 'z', 30);
  return d;
});
export const krForroPilarA = par(() => { const a = suaviza([[90, 100], [70, 111], [50, 120.6], [32, 127.4], [18, 131.6]].map(([x, y]) => [x, y, ancho(x, y) - 6.4])), b = suaviza([4, 26, 52, 76, 92].map((v) => { const p = parabrisas(parabrisasW(v) - 1, v); return [p[0] - 2.4, p[1] - 2.4, p[2]]; })); return new Moto().entre(K.techoTela, a, b, -0.8); });
export const krForroPilarB = par((alto) => new Moto().piel(K.techoTela, tira(12, (t) => { const y = alto ? 86 + 47 * t : 30 + 56 * t, z = ancho(-20, y) - 9.4, w = alto ? 6 : 6 + 4 * (1 - t); return [[-20 - w, y, z + 4], [-20 - w + 1, y, z + 0.6], [-20, y, z - 0.4], [-20 + w - 1, y, z + 0.6], [-20 + w, y, z + 4]]; }), { tapas: false, cerrada: false }));
export const krForroPilarC = par(() => { const a = suaviza([[-104, 133], [-114, 126], [-120, 117], [-124, 109]].map(([x, y]) => [x, y, ancho(x, y) - 6])), b = suaviza([0.04, 0.35, 0.65, 0.9].map((t) => { const v = ALTO_LU * t, p = luneta(lunetaW(v) - 2, v); return [p[0] + 1.6, p[1] - 2.6, p[2]]; })); return new Moto().entre(K.techoTela, a, b, -0.8); });
export const krForroEstribo = par((cual) => { const [x0, x1] = cual ? [-26, -78] : [78, -13]; return new Moto().suave(K.interiorOscuro, [x0 - x1, 2, 8], [(x0 + x1) / 2, 30.6, 70.4], 0.7).suave(K.negroMate, [(x0 - x1) * 0.8, 0.5, 3.6], [(x0 + x1) / 2, 31.7, 70.8], 0.2); });
export const krForroCajuelaLado = par(() => new Moto().lamina(K.alfombra, contorno([[-126, 47], [-126, 68], [-146, 72], [-160, 60], [-168, 45], [-206, 45], [-206, 88], [-160, 98], [-126, 98]], 4), (x, y) => [x, y, Math.min(51.6, ancho(x, y) - 14) + 14 * suave((-164 - x) / 10) * suave((74 - y) / 10) * 0.9], { paso: 6, canto: 0.8, dentro: AFUERA }));
export function krForroUmbral() { return new Moto().suave(K.interiorOscuro, [6, 26, 94], [-207, 60, 0], 1.4).suave(K.negroMate, [7, 1, 60], [-206.6, 73.4, 0], 0.4); }
export function krForroTecho() { const s = contorno([[21, -47], [22, 0], [21, 47], [10, 52], [-98, 50.6], [-107, 44], [-109, 0], [-107, -44], [-98, -50.6], [10, -52]], 5); return new Moto().lamina(K.techoTela, s, techo, { paso: 7, canto: 1, alza: -4, dentro: [-40, 90, 0] }); }
export const krVisera = par(() => new Moto().en([18, 135.4, 28], [0, 0, 8], (q) => q.suave(K.techoTela, [15, 1.8, 36], [-6, -1, 0], 0.8).cil(K.interiorOscuro, 0.6, 38, [1, -0.6, 0], 'z', 12)));
export function krForroRespaldo() { const s = contorno([[-121.6, -57], [-121.6, 57], [-152, 54], [-159, 38], [-161, 0], [-159, -38], [-152, -54]], 3); return new Moto().lamina(K.interiorOscuro, s, (x, z) => [x, 109.4, z], { canto: 2.6, paso: 14, dentro: [-130, 60, 0] }); }
export function krAlfombra(tramo) { const r = { del: [90, 8], cen: [8, -57] }[tramo], w = 69; return new Moto().piel(K.alfombra, tira(20, (i) => tira(56, (j) => { const x = r[0] + (r[1] - r[0]) * i, z = -w + 2 * w * j; return [x, pisoY(tramo, x, z) + 1.6, z]; })), { tapas: false, cerrada: false }); }
export function krPisoCajuela() { const d = new Moto(); return d.suave(K.alfombra, [72, 1.4, 100], [-168, 44.6, 0], 0.6).suave(K.negroMate, [3, 0.6, 9], [-198, 45.4, 0], 0.2); }
export const krAislante = () => new Moto().lamina(K.alfombra, contorno([[-68, 26], [68, 26], [69, 62], [66, 92], [-66, 92], [-69, 62]], 5), (z, y) => [91.4 - 4 * suave((44 - y) / 20), y, z], { canto: 1.6, paso: 12, dentro: [200, 60, 0] });
export function krTapeteDel(w, l) { const d = new Moto(); d.suave(K.hule, [l, 1, w], [0, 0, 0], 0.4); for (let i = 0; i < 6; i++) d.aro(K.hule, 4 + i * 2.6, 0.3, [-l * 0.08, 0.5, 0], 'y', 40); return d; }
export const krBolsaCortina = par(() => new Moto().tubo(K.negroMate, suaviza([[34, 125.4], [10, 132.4], [-30, 135.4], [-70, 134.8], [-98, 130]].map(([x, y]) => [x, y, ancho(x, y) - 6.4])), 1.7, 60, 12).cil(K.galvanizado, 1.6, 14, [-20, 137.4, 50], 'x', 18));
