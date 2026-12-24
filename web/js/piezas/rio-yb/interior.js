// Interior del Rio hatchback 2017: tablero con pantalla flotante, tapizados y zona de carga. Los asientos,
// el volante, la consola y los pedales se comparten con el sedan (rio/interior.js).
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, rad } from './../moto/forma.js';
import { Y, Moto, par, lados, ancho, cola, qX, techo, techoW, FIN_TECHO, cintura, parabrisas, parabrisasW, suave } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const suaviza = (pts, n = 24) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());
const vuelta = (pts, r) => new THREE.Path(contorno(pts, r).getPoints(8).reverse());
const AFUERA = [0, 60, 300], FONDO_T = [90, 82, 0];

// ---------- Tablero ----------
const visera = (z) => suave((19 - Math.abs(z + 36)) / 7), centro = (z) => suave((16 - Math.abs(z)) / 3);
const cara = (z, y) => 52.4 + 0.0022 * z * z + 0.12 * (y - 80);      // frente del bloque central
export function kyTablero() {                  // ancho y horizontal, con una franja negra brillante al medio
  const d = new Moto(), W = 69.6, corte = (z) => { const k = visera(z), c = centro(z), b = 9 * suave((Math.abs(z) - 50) / 20), g = suave((z - 17) / 5) * suave((62 - z) / 6), f = (y) => cara(Math.min(15, Math.abs(z)), y) + 0.8, m = (a, y) => [a + (f(y) - a) * c, y];
    return [[95 - b * 1.7, 97.6], [84 - b * 0.6, 98.6], [70, 97 + 4 * k], [60 + b * 0.2, 94.6 + 7 * k], m(56 + b * 0.2, 92.4 + 7.4 * k), m(55.4 + 2 * k, 90.4 + 7 * k), m(56.4 + 9 * k, 87.6 + 3 * k), m(56.6 + 8 * k, 81 - k), m(55.6 + 2 * k, 77), m(55 - 1.2 * g, 72), m(58 - 1.8 * g, 63), m(64, 57), [74 - 10 * c, 54 - 4 * c], [88, 56], [95 - b * 1.7, 74]].map(([x, y]) => [x, y, z]); };
  d.piel(Y.interiorOscuro, tira(90, (t) => corte(-W + 2 * W * t)));
  const franja = (z) => { const p = corte(z)[6], q = corte(z)[7]; return [[p[0] - 0.7, p[1] - 0.2, z], [q[0] - 0.7, q[1] + 1.4, z]]; }, fr = tira(30, (t) => franja(17.4 + 43 * t));
  d.entre(Y.negroPiano, fr.map((p) => p[0]), fr.map((p) => p[1]), 0, FONDO_T).tubo(Y.plataInt, fr.map((p) => [p[1][0] - 0.1, p[1][1] - 0.2, p[1][2]]), 0.24, 60, 6);
  return Object.assign(d, { cajas: [[74, 78, 0, 40, 40, 139]] });
}
export function kyPantalla() {                 // pantalla de 7 pulgadas que sobresale del tablero
  const m = impreso('ky-pantalla', 896, 512, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#0c1a2c'); g.addColorStop(1, '#04070c'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,.07)'; c.fillRect(0, 0, w, 60); texto(c, '10:24', w - 80, 31, 34, '#fff', { alinear: 'center' }); texto(c, 'THINGS3D', 116, 31, 28, '#cfe0f0', { alinear: 'center' });
    c.fillStyle = '#13324f'; c.fillRect(30, 90, 400, 390); c.strokeStyle = '#6fa8d8'; c.lineWidth = 10; c.beginPath(); c.moveTo(60, 440); c.bezierCurveTo(180, 330, 120, 240, 260, 220); c.bezierCurveTo(340, 206, 330, 130, 400, 110); c.stroke(); c.fillStyle = '#ff5a3c'; c.beginPath(); c.arc(260, 220, 16, 0, 7); c.fill();
    ['Radio 98.5', 'Teléfono', 'CarPlay', 'Ajustes'].forEach((t, i) => { const y = 90 + i * 100; c.fillStyle = i ? '#1a2531' : '#8c1a22'; c.beginPath(); c.roundRect(460, y, 406, 88, 14); c.fill(); texto(c, t, 490, y + 45, 36, '#fff', {}); });
  }, { roughness: 0.18, emissive: '#ffffff', emissiveIntensity: 0.04, side: THREE.DoubleSide });
  const d = new Moto(); d.suave(Y.negroPiano, [1.8, 12.4, 23], [0, 0, 0], 0.8).suave(Y.negro, [7, 8, 16], [4, -1, 0], 0.8);
  d.lamina(m, rect(16.4, 9.4, 0.2, 0, 0.2), (z, y) => [-0.96, y, z], { canto: 0, paso: 60, dentro: [40, 0, 0] });
  lados((s) => { for (let i = 0; i < 4; i++) d.suave(Y.negroMate, [0.3, 1.7, 1.7], [-0.95, 3.4 - i * 2.2, s * 9.8], 0.2); }); return d;
}
const boca = [[-15, 82.6], [15, 82.6], [15.6, 88.4], [-15.6, 88.4]];
export function kyMarcoRejillas() { const s = contorno(boca, 1.4), h = (a, b) => vuelta([[a, 83.5], [b, 83.5], [b, 87.6], [a, 87.6]], 0.7); s.holes.push(h(-14.4, -0.9), h(0.9, 14.4)); return new Moto().lamina(Y.plataInt, s, (z, y) => [cara(z, y) - 0.5, y, z], { canto: 1.4, paso: 3, dentro: FONDO_T }); }
export function kyBotones() {                  // fila de teclas bajo las rejillas, con las luces de emergencia al centro
  const d = new Moto(); d.lamina(Y.negroPiano, contorno([[-14.6, 78.4], [14.6, 78.4], [15, 81.8], [-15, 81.8]], 0.8), (z, y) => [cara(z, y) - 0.4, y, z], { canto: 1.2, paso: 3, dentro: FONDO_T });
  for (let i = -3; i <= 3; i++) if (i) d.suave(Y.negroMate, [0.6, 1.9, 3.2], [cara(i * 4, 80) - 0.5, 80.1, i * 4], 0.3).caja(Y.blanco, [0.05, 0.2, 1], [cara(i * 4, 80) - 0.82, 80.1, i * 4]); return d;
}
export function kyClima() {                    // panel con tres perillas
  const d = new Moto(); d.lamina(Y.interiorOscuro, contorno([[-13, 67], [13, 67], [14.6, 77.6], [-14.6, 77.6]], 2), (z, y) => [cara(z, y) - 0.6, y, z], { canto: 2, paso: 3, dentro: FONDO_T });
  for (const z of [-9.2, 0, 9.2]) d.en([cara(z, 72.6) - 0.8, 72.8, z], [0, 0, 0], (q) => q.cil(Y.negroMate, 2.9, 0.6, [0, 0, 0], 'x', 40).cil(Y.negroPiano, 2.3, 2.2, [-1.1, 0, 0], 'x', 40).cil(Y.plataInt, 2.4, 0.5, [-0.7, 0, 0], 'x', 40).caja(Y.blanco, [0.1, 1, 0.24], [-2.22, 1.3, 0]));
  for (let i = 0; i < 4; i++) d.suave(Y.negroMate, [0.7, 1.2, 3.4], [cara(5, 68) - 0.9, 68.4, -6.6 + i * 4.4], 0.3); return d;
}
export function kyInstrumentos() {             // dos relojes y una pantalla al centro
  const m = impreso('ky-instrumentos', 1024, 420, (c, w, h) => {
    c.fillStyle = '#090b0e'; c.fillRect(0, 0, w, h);
    const reloj = (x, n, max, rot, valor) => {
      const y = 216, r = 186; c.strokeStyle = '#cfd5da'; c.lineWidth = 6; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); const g = c.createRadialGradient(x, y, r * 0.2, x, y, r); g.addColorStop(0, '#1a1e24'); g.addColorStop(1, '#060709'); c.fillStyle = g; c.fill();
      for (let i = 0; i <= n * 2; i++) { const a = rad(135 + 270 * i / (n * 2)), q = i % 2 ? 0.89 : 0.83; c.strokeStyle = '#f2f4f5'; c.lineWidth = i % 2 ? 2 : 5; c.beginPath(); c.moveTo(x + Math.cos(a) * r * q, y + Math.sin(a) * r * q); c.lineTo(x + Math.cos(a) * r * 0.95, y + Math.sin(a) * r * 0.95); c.stroke(); if (!(i % 2)) texto(c, String(Math.round(max * i / (n * 2))), x + Math.cos(a) * r * 0.67, y + Math.sin(a) * r * 0.67, 30, '#f2f4f5', { alinear: 'center' }); }
      texto(c, rot, x, y + r * 0.46, 22, '#c9d3dc', { alinear: 'center' }); const a = rad(135 + 270 * valor); c.strokeStyle = '#ff3b1f'; c.lineWidth = 8; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * r * 0.82, y + Math.sin(a) * r * 0.82); c.stroke(); c.fillStyle = '#2a2e33'; c.beginPath(); c.arc(x, y, r * 0.14, 0, 7); c.fill();
    };
    reloj(200, 8, 8, 'x1000 rpm', 0); reloj(824, 12, 240, 'km/h', 0);
    c.fillStyle = '#0d1c2b'; c.beginPath(); c.roundRect(406, 96, 212, 250, 14); c.fill(); texto(c, '24 °C', 512, 136, 34, '#dff0ff', { alinear: 'center' }); texto(c, '5.0 L/100 km', 512, 200, 28, '#dff0ff', { alinear: 'center' }); texto(c, '000017 km', 512, 300, 32, '#dff0ff', { alinear: 'center' });
    for (const [x, t, u] of [[412, 'E', 'F'], [522, 'C', 'H']]) { texto(c, t, x + 4, 376, 24, '#f2f4f5', { alinear: 'center' }); texto(c, u, x + 88, 376, 24, '#f2f4f5', { alinear: 'center' }); for (let i = 0; i < 5; i++) { c.fillStyle = i < 3 ? '#e9f4ff' : '#33424f'; c.fillRect(x + 18 + i * 12, 368, 9, 14); } }
  }, { roughness: 0.35, emissive: '#ffffff', emissiveIntensity: 0, side: THREE.DoubleSide });
  const d = new Moto(); d.suave(Y.plastico, [6, 13.6, 33], [3.6, 0, 0], 1.6).lamina(m, rect(32, 13, 3), (z, y) => [0.5, y, z], { canto: 0, paso: 60, dentro: [40, 0, 0] });
  for (const z of [-9.75, 9.75]) d.aro(Y.plataInt, 5.9, 0.24, [0.2, -0.2, z], 'x', 48); return d;
}

// ---------- Tapizados de las puertas ----------
const TROPA = (x, y, k = 0) => [x, y, ancho(x, y) - 7.6 - k];
export const kyForro = par((cual) => {         // panel con hombro oscuro, descansabrazos recto, bolsillo y rejilla de la bocina
  const d = new Moto(), c = cual ? -58 : 32, e = cual ? 0.84 : 1, X = (u) => c + u * e;
  const alto = (x) => cintura(x) + 0.4, s = contorno(cual ? [[-25, 34], [-25, alto(-25)], [-114, alto(-114)], [-112, 92], [-103, 76], [-94, 61], [-88, 48], [-84, 34]] : [[77, 34], [81, 50], [86, 74], [86, alto(86)], [-16, alto(-16)], [-16, 34]], 3);
  const f = (h) => (x, y) => TROPA(x, y, h + 1.4 * suave((y - 60) / 6) * suave((80 - y) / 7)); d.lamina(Y.interior, s, f(0), { paso: 5, canto: 1.4, dentro: AFUERA });
  const [a, b] = cual ? [-28, -110] : [83, -13], h = tira(18, (t) => { const x = a + (b - a) * t; return [x, alto(x) - 1.6]; }), g = tira(18, (t) => { const x = b + (a - b) * t; return [x, alto(x) - 13 - 2.4 * Math.sin(Math.PI * t)]; });
  d.lamina(Y.interiorOscuro, contorno([...h, ...g], 1.6), f(1), { paso: 4, canto: 1.4, dentro: AFUERA });
  const z = (x, y) => ancho(x, y) - 9; d.piel(Y.interiorOscuro, tira(26, (t) => { const x = X(34 - 70 * t), y = 70 - 2.4 * t, k = Math.sin(Math.PI * Math.min(1, 0.06 + 0.94 * t) ** 0.7) ** 0.6, z1 = z(x, 68); return [[x, y - 5, z1 + 1], [x, y - 3.4, z1 - 3.4 * k - 0.8], [x, y, z1 - 5.4 * k - 0.8], [x, y + 0.9, z1 - 3 * k - 0.6], [x, y + 1.1, z1 + 1]]; }));
  d.suave(Y.plataInt, [22 * e, 1.1, 1], [X(16), 82, z(X(16), 82) - 1.9], 0.4, [0, 0, 4]).suave(Y.negroMate, [10, 5, 1.6], [X(25), 87, z(X(25), 87) - 1.2], 1.4).suave(Y.cromo, [8, 1.5, 1.1], [X(25), 87, z(X(25), 87) - 2.4], 0.5, [0, 0, 5]).suave(Y.negroMate, [11, 1, 3.4], [X(-4), 71, z(X(-4), 69) - 3.4], 0.4);
  d.suave(Y.interiorOscuro, [48 * e, 12, 4.6], [X(2), 43.6, z(X(2), 43) - 1.4], 1.8); const p = cual ? [-42, 53] : [66, 52]; d.cil(Y.interiorOscuro, cual ? 6.4 : 8, 1.4, [p[0], p[1], z(...p) - 0.4], 'z', 40);
  for (let i = 0; i < 40; i++) { const r = Math.sqrt((i + 0.5) / 40) * (cual ? 5.6 : 7.2), q = i * 2.4; d.cil(Y.negroMate, 0.34, 0.1, [p[0] + r * Math.cos(q), p[1] + r * Math.sin(q), z(...p) - 1.12], 'z', 8); }
  return d;
});

// ---------- Pilares, techo y zona de carga ----------
const zEn = (x, y) => (x < -110 ? Math.abs(cola(qX(cola, x, y), y)[2]) : ancho(x, y));
export const kyForroPilarA = par(() => { const a = suaviza([[90, 99.4], [70, 111], [50, 120.8], [32, 128], [18, 132]].map(([x, y]) => [x, y, ancho(x, y) - 6.4])), b = suaviza([4, 26, 52, 76, 92].map((v) => { const p = parabrisas(parabrisasW(v) - 1, v); return [p[0] - 2.4, p[1] - 2.4, p[2]]; })); return new Moto().entre(Y.techoTela, a, b, -0.8); });
export const kyForroPilarC = par(() => new Moto().lamina(Y.techoTela, contorno([[-101, 131.6], [-110, 132], [-146, 128.6], [-155, 116], [-160, 104], [-159, 100.4], [-123.6, 100.4], [-122.4, 109], [-116, 118.4], [-107, 126.6]], 2), (x, y) => [x, y, zEn(x, y) - 8.4], { canto: 1, paso: 5, dentro: AFUERA }));
export const kyForroCarga = par(() => {        // costado de la zona de carga, con el apoyo de la repisa
  const s = contorno([[-124, 47], [-124, 99.4], [-160, 99.4], [-168, 92], [-171.6, 80], [-172, 60], [-171, 46], [-160, 45.4], [-150, 66], [-134, 72]], 3), f = (x, y) => [x, y, Math.min(51.8 + 9 * suave((y - 74) / 14), zEn(x, y) - 9)];
  const d = new Moto().lamina(Y.interiorOscuro, s, f, { paso: 5, canto: 1, dentro: AFUERA }); d.suave(Y.interiorOscuro, [40, 2, 6], [-144, 96.4, 57], 0.8); for (const x of [-132, -156]) d.suave(Y.negroMate, [4, 2.4, 1.4], [x, 90, f(x, 90)[2] - 0.8], 0.4); return d;
});
export const kyForroUmbral = () => new Moto().suave(Y.interiorOscuro, [4, 26, 94], [-173.4, 59.6, 0], 1.4).suave(Y.negroMate, [8, 1, 76], [-175.4, 73.4, 0], 0.4);
export const kyPisoCarga = () => new Moto().lamina(Y.alfombra, contorno([[-122, -50], [-122, 50], [-171, 49], [-171, -49]], 3), (x, z) => [x, 45, z], { canto: 1.6, paso: 12, dentro: [-150, 0, 0] }).suave(Y.negroMate, [3, 0.5, 9], [-166, 45.2, 0], 0.2);
export function kyForroTecho() { const w = (x) => techoW(x) - 5, xs = [10, -20, -60, -100, -130]; return new Moto().lamina(Y.techoTela, contorno([[21, 47], ...xs.map((x) => [x, w(x)]), [FIN_TECHO + 5, w(FIN_TECHO) - 4], [FIN_TECHO + 4, 0], [FIN_TECHO + 5, -w(FIN_TECHO) + 4], ...[...xs].reverse().map((x) => [x, -w(x)]), [21, -47], [22, 0]], 5), techo, { paso: 7, canto: 1, alza: -4, dentro: [-40, 90, 0] }); }
export const kyBolsaCortina = par(() => new Moto().tubo(Y.negroMate, suaviza([[34, 125.4], [10, 133], [-30, 136], [-70, 135.2], [-104, 131.6], [-130, 129]].map(([x, y]) => [x, y, ancho(x, y) - 6.8])), 1.7, 70, 12).cil(Y.galvanizado, 1.6, 14, [-128, 132.6, 49], 'x', 18));
