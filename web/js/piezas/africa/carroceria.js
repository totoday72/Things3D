// Carroceria de la Africa Twin Adventure Sports: tanque, carenado, luces de enfrente, pantalla,
// asientos, cola y parrilla. Los puntos con f() se midieron sobre una vista lateral de la moto.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { tinta } from './../pintura.js';
import { contorno, rect, polar, anillo, rad } from './../moto/forma.js';
import { Moto, T, DEL, TRAS, f } from './medidas.js';
import { lados, orden, lado, rotulo, superficie } from './../apache/medidas.js';

const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const rojo = () => tinta('atRojo', '#c22431'), azul = () => tinta('atAzul', '#1f4b9c'), letra = () => tinta('atLetra', '#f4f5f6'), sombra = () => tinta('atSombra', '#15171a');
const F = (filas) => filas.map((r) => r.map((p) => f(...p)));
// Calcomania en coordenadas de la vista lateral. zona: [x0, y0, x1, y1].
function calca(clave, filas, s, zona, pintar, opciones) {
  const [a, b] = [f(zona[0], zona[1]), f(zona[2], zona[3])], z = [a[0], a[1], b[0], b[1]], k = (p) => f(...p).slice(0, 2);
  return new Moto().calcomania(rotulo(`at-${clave}`, s, z, (r) => pintar({
    poli: (c, pts) => r.poli(c, pts.map(k)), linea: (c, w, pts) => r.linea(c, w, pts.map(k)),
    letra: (t, p, h, c, o = {}) => r.letra(t, k(p), h, c, { ...o, ancho: o.ancho }) }), 18), filas, s, z, opciones);
}

// ---------- Tanque: 24.8 litros ----------
const TANQUE = [[-10.6, 92, 13, 4, 6], [-8, 95, 20, 6, 12], [-2, 98, 29, 8.4, 16], [6, 99, 38, 10, 18], [14, 99.4, 42, 9.6, 18], [22, 99, 40, 7.6, 14], [29, 98.6, 30, 5, 9], [32, 98, 20, 3, 6]];
const cortes = superficie([TANQUE, TANQUE]);
const SECC = Array.from({ length: 37 }, (_, i) => cortes(i / 36, 0));
export function atTanque() {
  const d = new Moto(), tunel = (x) => 88.6 + Math.max(0, x) * 0.24;
  d.piel(T.cuerpo, SECC.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3, 72).map(([, v, z], i) => [x, Math.abs(i - 54) <= 7 ? Math.max(v, Math.min(tunel(x), y + a * 0.5)) : v, z])));
  d.suave(T.cuadro, [4, 0.5, 8], [-11, 87.6, 0], 0.15);
  d.cajas = [[10, 97, 13, 36, 18, 12], [10, 97, -13, 36, 18, 12], [8, 104, 0, 32, 8, 20]];
  return d;
}
const alto = (x, z, k = 0) => { const i = Math.max(1, SECC.findIndex((t) => t[0] >= x)), a = SECC[i - 1], b = SECC[i], q = (x - a[0]) / (b[0] - a[0]), [, y, w, h] = a.map((v, j) => v + (b[j] - v) * q); return y + h * Math.max(0, 1 - Math.min(1, Math.abs(z) / (w / 2)) ** 3) ** (1 / 3) + k; };
const lomo = (xs, ancho, k, z0 = 0) => xs.map((x, i) => Array.from({ length: 13 }, (_, j) => { const z = z0 + (j / 6 - 1) * ancho[i]; return [x, alto(x, z, k), z]; }));
export function atCalcaTanque(s) { // franja que sube del asiento al centro
  const d = new Moto(), xs = [-7.6, -5, -2, 1, 4, 7];
  const tira = (mat, a, b, k) => d.piel(mat, xs.map((x, i) => Array.from({ length: 9 }, (_, j) => { const z = s * (a[i] + (b[i] - a[i]) * (s > 0 ? j : 8 - j) / 8); return [x, alto(x, z, k), z]; })), { tapas: false, cerrada: false });
  return tira(T.franjaA, [4, 5.4, 6.8, 8, 9.4, 11], [8, 10, 12, 13.6, 15, 16], 0.4);
}
export function atCubiertaTanque() { // panel negro del centro, alrededor de la tapa
  const d = new Moto();
  d.piel(T.plastico, lomo([-1, 4, 10, 16, 22, 28], [4, 5.6, 6.6, 7.4, 7.6, 6.6], 0.45), { tapas: false, cerrada: false });
  return d.piel(T.plastico, [...lomo([28, 31], [6.6, 6], 0.45), ...[[35, 101, 5.4]].map(([x, y, w]) => Array.from({ length: 13 }, (_, j) => [x, y, (j / 6 - 1) * w]))], { tapas: false, cerrada: false });
}
export function atTapaTanque() {
  const d = redonda();
  d.cil(T.tapaNegra, 4.4, 0.9, [0, 0.45, 0], 'y', 48).cil(T.zinc, 2.6, 2, [0, -1, 0], 'y', 28).cil(T.negro, 3.2, 0.25, [0, 1, 0], 'y', 40);
  for (let i = 0; i < 5; i++) { const [x, z] = polar(3.8, i * 1.257 + 0.3); d.allen([x, 0.7, z], '+y', 0.24); }
  return d.suave(T.tapaNegra, [4, 0.5, 1.8], [-0.4, 1.2, 0], 0.2).cil(T.acero, 0.5, 0.2, [0.8, 1.5, 0], 'y', 18);
}
export function atRespiradero() { const d = redonda(); return d.buje(T.hule, 3.3, 2.7, 0, 0.3, [0, 0], 'y'); }

// ---------- Costados ----------
const MEDIA = F([ // panel grande que baja del tanque al asiento
  [[-13.4, 103.6, 12.4], [-6, 106.6, 16.4], [2, 107.6, 19.6], [9, 107.6, 21.4], [15, 104, 22]],
  [[-18, 97, 15], [-8, 98.6, 19.4], [2, 99, 22.4], [10, 98.6, 23.8], [16, 96, 23.8]],
  [[-24, 90, 16.4], [-12, 90, 20], [0, 90, 23], [11, 89.6, 24], [19.4, 88, 23.6]],
  [[-30, 82.8, 16.6], [-17, 82, 19.2], [-4, 82, 21.6], [9, 81.4, 22.6], [17.6, 82.6, 22.6]],
  [[-34, 78.8, 16.4], [-20, 76, 17.8], [-7, 79, 19.2], [6, 76.4, 20.6], [15, 77.6, 21.4]],
  [[-32.4, 77.6, 15.8], [-22, 73.8, 17], [-10, 79, 18.4], [4, 76, 19.6], [11, 74.8, 20.4]]]);
export function atPanelMedio(s) { const d = new Moto().manto(T.cuerpo, MEDIA, s, { nu: 44, nv: 28 }); d.cajas = [[2, 86, s * 20, 40, 22, 6]]; return d; }
export function atCalcaMedio(s) {
  return calca('medio', MEDIA, s, [-35, 72, 20, 110], (r) => {
    r.poli(azul(), [[-9, 101.4], [1.6, 101.4], [4, 99], [7, 99], [7, 105], [12.4, 105.6], [11.6, 98.4], [14, 95], [12.4, 93], [17, 88], [10, 91.6], [2, 95.4], [0, 97.6], [-4, 98.6]]);
    r.poli(rojo(), [[2, 89.4], [10, 88], [13, 89.4], [18.8, 85.6], [16, 78.6], [12, 80], [10, 83.6], [5.6, 86]]);
    r.poli(rojo(), [[-10, 105.4], [-2, 104], [8, 107.4], [13, 107.4], [6, 106], [-1, 102.8]]);
    r.poli(rojo(), [[5, 91.4], [8, 91.4], [11, 89.6], [6, 89.8]]);
  }, { nu: 60, nv: 40 });
}
const LATERAL = F([ // panel de «Africa Twin», delante del radiador
  [[16.4, 110.4, 20], [23, 112.6, 21.6], [31, 113.8, 21.8], [38, 113.6, 20.6]],
  [[23, 108, 23], [30, 108, 24.6], [38, 109, 25], [44, 109, 23.4]],
  [[27.6, 104, 24], [34, 104, 26.2], [42, 104, 26.6], [48.6, 103, 24.4]],
  [[30, 95, 24.4], [36, 95, 26.6], [43, 94, 26.8], [50.4, 94, 23.8]],
  [[30.8, 85, 23.6], [36, 84.6, 25.4], [41, 84.4, 25.4], [46.8, 84.6, 22.6]],
  [[29.4, 73, 21], [33.6, 72.4, 22.6], [37.6, 72.4, 22.6], [41.4, 73, 20.6]],
  [[34, 60.6, 17.6], [34.8, 60, 17.9], [35.6, 60.2, 17.8], [36.4, 61.4, 17.2]]]);
export function atPanelLateral(s) { const d = new Moto().manto(T.cuerpo, LATERAL, s, { nu: 34, nv: 34 }); d.cajas = [[36, 92, s * 23, 26, 26, 6], [36, 66, s * 20, 10, 18, 5]]; return d; }
export function atCalcaLateral(s) { // «Africa Twin»
  return calca('lateral', LATERAL, s, [16, 58, 54, 116], (r) => {
    r.poli(rojo(), [[17, 111], [26, 113.4], [30, 108.8], [38, 106], [44, 101.6], [51, 95.6], [47, 90.6], [41, 94], [30.4, 99.6], [28.6, 104], [24, 108.4]]);
    r.poli(azul(), [[32, 89.6], [38, 88.2], [44, 83.4], [47.4, 84.4], [42, 74], [38.6, 72], [36.4, 77.4], [33.4, 76.4], [32.4, 80], [31, 81]]);
    r.poli(rojo(), [[31.4, 96.4], [36, 95.4], [31.8, 92.6]]);
    r.poli(rojo(), [[33.6, 108.8], [38, 111], [40, 111], [38.4, 108.4]]);
    r.poli(azul(), [[29.6, 75.6], [33.4, 74], [36, 76], [38, 71], [34.4, 61.4], [31.4, 68], [33.4, 67], [30, 72.6]]);
    const o = { fuente: '"Arial Black", Impact, Arial, sans-serif', giro: -13 };
    for (const [c, k] of [[sombra(), 0.45], [letra(), 0]]) { r.letra('Africa', [38.8 + k, 99.4 - k], 8, c, { ...o, ancho: 18 }); r.letra('Twin', [39.8 + k, 91.4 - k], 8, c, { ...o, ancho: 13 }); }
  }, { nu: 60, nv: 60 });
}
const COLUMNA = F([ // panel negro con el ala de Honda; deja salir el aire del radiador
  [[14, 104, 22.6], [18, 106.6, 24], [24, 106.6, 24.4], [27, 104, 24.2]],
  [[15, 98, 24.4], [19, 98, 25.4], [24, 98, 25.4], [28.6, 98, 24.8]],
  [[17.4, 91, 24.8], [20, 90.4, 25.6], [23.6, 90, 25.6], [27, 90.4, 25]],
  [[18.6, 84, 24.4], [19.8, 83.6, 24.9], [21.6, 83.2, 24.9], [23.4, 83.2, 24.4]],
  [[16.4, 77, 23], [17.6, 76, 23.4], [18.8, 75, 23.4], [20, 74.4, 22.8]]]);
export function atColumna(s) { const d = new Moto().manto(T.plastico, COLUMNA, s, { nu: 18, nv: 26, grueso: 0.7 }); for (const [x, y, z] of [[17.4, 102.4, 25], [26.4, 95.8, 25.6], [18, 78, 23.8]]) { const p = f(x, y, z); d.allen([p[0], p[1], s * p[2]], lado(s), 0.42); } return d; }
export function atAla(s) { // emblema redondo del ala
  const p = f(21.4, 99.6, 25.9), d = new Moto();
  return d.cil(T.cromo, 3.15, 0.3, [p[0], p[1], s * p[2]], 'z', 44).lamina(impreso('africa-ala', 256, 256, (c, w) => {
    c.fillStyle = '#c3141c'; c.beginPath(); c.arc(w / 2, w / 2, w / 2, 0, 7); c.fill();
    c.strokeStyle = '#f2f3f4'; c.lineWidth = 11; c.lineCap = 'round';
    for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(188 - i * 9, 96 + i * 15); c.quadraticCurveTo(120 - i * 2, 100 + i * 13, 62 + i * 16, 62 + i * 19); c.stroke(); }
    texto(c, 'HONDA', w / 2, 206, 40, '#f2f3f4', { alinear: 'center', peso: 800 });
  }, { transparent: true, alphaTest: 0.05, metalness: 0.2, roughness: 0.3 }), 5.8, 5.8, [p[0], p[1], s * (p[2] + 0.17)], lado(s));
}
const BAJO = F([ // cubierta negra debajo del panel medio, hasta la punta
  [[9.6, 75.4, 19.6], [14, 77.4, 21], [17.6, 75.6, 22.4], [20, 73.6, 22.4]],
  [[13.4, 70.6, 19], [18, 70, 20.8], [23, 69, 21.4], [28, 68.6, 21]],
  [[18.4, 65, 18], [23, 63.4, 19.4], [27.6, 62.4, 19.6], [31.6, 62, 18.8]],
  [[22.6, 60.4, 16.8], [27, 57.6, 17.6], [31, 56.2, 17.6], [35.4, 58.2, 17]]]);
export function atPanelBajo(s) { return new Moto().manto(T.plastico, BAJO, s, { nu: 20, nv: 20 }); }
export function atRejillaLateral(s) { const d = new Moto(); for (const [a, b] of [[[47.6, 90, 23.8], [43.4, 79.6, 21.9]], [[42.4, 77, 21.3], [36.8, 63.6, 17.6]]]) { const p = f(...a), q = f(...b); d.tubo(T.negroMate, [[p[0], p[1], s * p[2]], [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, s * ((p[2] + q[2]) / 2 + 0.3)], [q[0], q[1], s * q[2]]], 0.55, 12, 8); } return d; }
export function atPanelInterior(s) { return new Moto().manto(T.plastico, F([[[30, 110, 17], [38, 110, 17], [45, 108, 15.6]], [[32, 96, 18], [40, 95, 18.6], [47.4, 93, 17]], [[32, 78, 17], [37, 77, 17.4], [42, 76, 16.4]]]), s, { nu: 16, nv: 18 }); }

// ---------- Frente ----------
const NARIZ = F([
  [[46.4, 137, 9.6], [48, 135.4, 10.6], [50, 133.4, 11], [51.6, 131.4, 10.8]],
  [[49, 129, 12], [52.4, 127.4, 13], [55.4, 125.4, 12.8], [57.6, 123.6, 11.6]],
  [[52.6, 121, 15], [56, 119.6, 15.4], [59.4, 117.6, 14.4], [62.4, 116, 12]],
  [[38.4, 113.6, 20.7], [47, 114, 20], [56, 112, 17.8], [61.4, 112, 14.2]],
  [[45, 108.6, 23.2], [51, 107.6, 20.6], [57.4, 106, 17.6], [61.6, 105, 14.4]],
  [[49, 102.6, 24.2], [54, 101.6, 19.6], [59, 100, 15.6], [62.6, 98.6, 11.6]],
  [[50.6, 94, 23.4], [54.6, 95.2, 18.6], [59.6, 95.6, 13], [64, 96.4, 8]]]);
export function atFrenteLateral(s) { const d = new Moto().manto(T.cuerpo, NARIZ, s, { nu: 34, nv: 40 }); d.cajas = [[54, 104, s * 16, 20, 24, 10]]; return d; }
export function atCalcaFrente(s) {
  return calca('frente', NARIZ, s, [44, 94, 68, 138], (r) => {
    r.poli(rojo(), [[47.4, 134.6], [50, 133], [56.6, 122.6], [54.4, 122], [50, 129]]);
    r.poli(azul(), [[53, 128.6], [58, 123], [63, 115], [60, 116], [57.6, 119.6], [55.4, 119.4], [56.6, 122.6]]);
    r.poli(azul(), [[55, 121], [54.4, 118.4], [57, 117]]);
  }, { nu: 50, nv: 60 });
}
export function atTomaAire(s) { // hueco negro que da aire al filtro de ese lado
  const c = f(48.4, 107.6, 22.6), d = new Moto();
  return d.en([c[0], c[1], s * c[2]], [0, s * 30, 0], (q) => { const p = [[-2.6, 2.6], [-0.4, 3.6], [2.4, 1], [2.4, -2], [0.4, -3.6], [-1, -3], [-2.8, 0.6]]; const h = contorno(p, 0.8); h.holes.push(new THREE.Path(contorno(p.map(([x, y]) => [x * 0.7, y * 0.7]), 0.6).getPoints(6).reverse())); q.extr(T.negro, h, ...orden(-s * 1.4, s * 0.5), 0.12).extr(T.negroMate, contorno(p, 0.8), ...orden(-s * 1.4, s * 0.2)); });
}
const arcoX = (pts, m = 14) => pts.map(([x, y, w, c = 3]) => { const p = f(x, y); return Array.from({ length: m + 1 }, (_, i) => { const t = i / m * 2 - 1; return [p[0] - Math.abs(t) ** 2.2 * c, p[1], t * w]; }); });
export function atFrenteCentral() { // punta entre los dos faros
  return new Moto().piel(T.negro, arcoX([[62.8, 116.4, 11.6, 2.4], [64, 114.6, 11.4, 2.4], [66.6, 111.4, 9.4, 2.4], [68.4, 109.4, 2.6, 0.6], [69, 108.6, 2.2, 0.6], [68.9, 105, 2, 0.6], [68.4, 103, 3, 0.8]]).reverse(), { tapas: false, cerrada: false }).piel(T.cuerpo, arcoX([[68.4, 103.2, 3.4, 0.8], [68, 101, 6.6, 1.6], [66.6, 97.6, 9, 2.8]]).reverse(), { tapas: false, cerrada: false });
}
export function atFrenteBajo() { return new Moto().piel(T.plastico, arcoX([[66, 97.6, 9, 3], [62, 95.6, 13, 3], [56, 94, 17.6, 2]]).reverse(), { tapas: false, cerrada: false }); }
const OPTICA = new THREE.MeshStandardMaterial({ color: '#e9eef1', metalness: 0.5, roughness: 0.2, emissive: '#c5d0d8', emissiveIntensity: 0.45, side: THREE.DoubleSide, flatShading: true });
const enFaro = (d, s, dibujar) => { const p = f(65.2, 108); return d.en([p[0], p[1], s * 6.2], [0, 0, -24], (q) => q.en([0, 0, 0], [0, 90 - s * 26, 0], dibujar)); };
const OJO = [[-4.8, 5.4], [-1, 3.8], [4.2, 0.6], [5.2, -2.6], [3.4, -5], [-1.4, -4.6], [-4.6, -1.4]];
export function atFaro(que) { // dos ojos LED con luz de dia; de frente, x = hacia el centro
  const d = new Moto();
  if (que === 'caja') { lados((s) => enFaro(d, s, (q) => q.extr(T.negro, contorno(OJO.map(([x, y]) => [x * 1.06 * s, y * 1.06]), 1), -7, -0.8, 0.8))); const p = f(56, 107); return d.suave(T.negro, [9, 11, 17], [p[0], p[1], 0], 1.6).suave(T.negro, [2, 3, 5], [p[0] - 5, p[1], 0], 0.4); }
  lados((s) => enFaro(d, s, (q) => {
    const o = (k) => contorno(OJO.map(([x, y]) => [x * k * s, y * k]), 0.8);
    q.extr(T.negroMate, o(0.98), -1, -0.8).suave(OPTICA, [6, 2.4, 1], [-s * 0.4, 0.4, -0.5], 0.3, [0, 0, -s * 28]).suave(OPTICA, [4.6, 2, 1], [s * 0.6, -2.8, -0.5], 0.3);
    q.tubo(T.luzBlanca, [[-s * 4.2, 4.6, -0.3], [-s * 0.8, 3.1, -0.3], [s * 4, 0, -0.3]], 0.36, 20, 8);     // luz de dia
    q.extr(T.mica, o(1), -0.1, 0.25, 0.1);
  }));
  return d;
}
export function atLuzCurva(s) { const p = f(64, 99.4), d = new Moto(); return d.en([p[0], p[1], s * 6.6], [0, 90 - s * 24, 0], (q) => { q.suave(T.negro, [6.4, 3.4, 3], [0, 0, -1], 0.6); for (let i = 0; i < 3; i++) q.suave(OPTICA, [1.6, 2.2, 0.5], [-1.9 + i * 1.9, 0, 0.5], 0.3); q.suave(T.mica, [6, 3, 0.4], [0, 0, 0.8], 0.4); }); }
export function atSoporteFrente() { // estructura que sostiene faro, pantalla y parabrisas
  const d = new Moto(), m = T.cuadro;
  lados((s) => { d.tubo(m, [[37.6, 97, s * 3], [44, 99, s * 7], [51, 101.6, s * 8.6], [55, 99, s * 8]], 0.7, 30, 12).tubo(m, [[37, 101, s * 3], [42, 108, s * 7.4], [45.6, 118, s * 8], [46.6, 126, s * 7.6]], 0.7, 30, 12).tubo(m, [[42, 108, s * 7.4], [50, 105, s * 8.6]], 0.5, 8, 10); });
  d.cil(m, 0.6, 15, [46.6, 126, 0], 'z', 14).cil(m, 0.6, 17, [51, 101.6, 0], 'z', 14);
  d.cajas = [[44, 112, 0, 14, 28, 18]];
  return d;
}
const VIDRIO = [[41, 157.6, 9.4, 3], [44.6, 151.6, 12, 4], [49.6, 143.6, 13, 4.4], [54, 136.6, 12.6, 4.4], [57, 131.4, 10.4, 4]];
export function atParabrisas() { const d = new Moto(), a = arcoX(VIDRIO, 24), b = a.map((r) => r.map(([x, y, z]) => [x - 0.35, y - 0.2, z])); d.piel(T.cristal, [...a].reverse(), { tapas: false, cerrada: false }).piel(T.cristal, b, { tapas: false, cerrada: false }); const borde = [...a[0], ...a.map((r) => r.at(-1)).slice(1), ...[...a.at(-1)].reverse().slice(1), ...a.map((r) => r[0]).reverse().slice(1, -1)]; d.tubo(T.mica, borde, 0.16, 120, 6); d.cajas = [[49, 136, 0, 14, 24, 24]]; return d; }
export function atMarcoParabrisas() { // riel central negro, con cinco alturas
  const d = new Moto();
  d.piel(T.negro, arcoX([[46, 139, 8.4, 1.6], [51.4, 132.6, 10.4, 2], [57.4, 123.4, 11.2, 2.2], [63.8, 114.8, 11.6, 2.4]]).map((r) => r.map(([x, y, z]) => [x + 0.2, y, z])).reverse(), { tapas: false, cerrada: false });
  lados((s) => { const p = f(50, 134), q = f(57, 124); d.tubo(T.negro, [[p[0], p[1], s * 5], [q[0], q[1], s * 5.4]], 0.7, 10, 10); });
  return d.lamina(impreso('africa-honda', 320, 80, (c, w, h) => texto(c, 'HONDA', w / 2, h / 2, 62, '#e4e6e8', { alinear: 'center', peso: 800 }), { transparent: true }), 6, 1.5, [...f(61.6, 119.6).slice(0, 2).map((v) => v + 0.6), 0], '+x');
}
export function atSoporteParabrisas(s) { const a = f(41, 139), b = f(47, 126), d = new Moto(); return d.tubo(T.plastico, [[a[0], a[1], s * 8.4], [(a[0] + b[0]) / 2 + 0.6, (a[1] + b[1]) / 2, s * 9.6], [b[0], b[1], s * 9]], 1.1, 16, 12).suave(T.plastico, [6, 1.6, 2.4], [a[0] + 1.4, a[1] + 1.6, s * 8.4], 0.5, [0, 0, -18]).allen([a[0] + 3, a[1], s * 9.9], lado(s), 0.5); }
export function atPernoVidrio(i) { const [x, y, z] = [[50.4, 141, 11], [50.4, 141, -11], [55.6, 133.4, 10], [55.6, 133.4, -10]][i], p = f(x, y, z), d = redonda(); return d.en([p[0] - 2.6, p[1], p[2]], [0, z > 0 ? 62 : 118, 0], (q) => q.cil(T.hule, 1, 0.5, [0, 0, 0], 'z', 24).cil(T.zinc, 0.7, 0.5, [0, 0, 0.4], 'z', 22)); }

// ---------- Pantalla tactil de 6.5 pulgadas ----------
const enPantalla = (dibujar) => { const p = f(43.4, 128); return new Moto().en([p[0], p[1], 0], [0, 0, 62], dibujar); };   // +y mira al conductor
const tablero = () => impreso('africa-tft', 1280, 760, (c, w, h) => {
  const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0b1b2d'); g.addColorStop(1, '#0a0c10'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 40; i++) { c.fillStyle = i > 31 ? '#d13030' : i < 9 ? '#39b6ff' : '#26384a'; c.fillRect(60 + i * 29, 130 - i * 1.6, 20, 40 + i * 1.6); }
  texto(c, '0', w / 2, 370, 250, '#f4f6f8', { alinear: 'center', peso: 700 }); texto(c, 'km/h', w / 2 + 190, 440, 46, '#aab6c0', { alinear: 'center' });
  texto(c, 'N', 200, 350, 190, '#4fd07a', { alinear: 'center', peso: 800 }); texto(c, 'D', 200, 500, 60, '#f4f6f8', { alinear: 'center' });
  ['TOUR', 'P 1', 'EB 2', 'T 4', 'W 2', 'S HARD'].forEach((t, i) => { c.fillStyle = '#172636'; c.fillRect(60 + i * 196, 580, 180, 76); texto(c, t, 150 + i * 196, 618, 40, '#dfe7ee', { alinear: 'center' }); });
  texto(c, '12:35', 1110, 300, 74, '#f4f6f8', { alinear: 'center' }); texto(c, '24 °C', 1110, 390, 54, '#aab6c0', { alinear: 'center' }); texto(c, 'ODO 000000 km', w / 2, 706, 42, '#aab6c0', { alinear: 'center' });
}, { emite: 0.55, roughness: 0.25 });
export function atPantalla(que) {
  return enPantalla((q) => {
    if (que === 'tft') return q.suave(T.negro, [12, 2, 18.4], [0, 0, 0], 0.7).geo(tablero(), new THREE.PlaneGeometry(14.4, 8.6), [0, 1.02, 0], [-90, 0, -90]).suave(T.negro, [6, 1.6, 8], [0, -1.6, 0], 0.5);
    if (que === 'lamina') return q.suave(T.mica, [10.4, 0.08, 16.8], [0, 1.1, 0], 0.03);
    if (que === 'info') return q.suave(T.negro, [4, 2, 12], [-8.6, -0.4, 0], 0.6).geo(impreso('africa-info', 640, 128, (c, w, h) => { c.fillStyle = '#c4d2da'; c.fillRect(0, 0, w, h); texto(c, 'N', 90, 64, 96, '#14181b', { alinear: 'center', peso: 800 }); texto(c, '0 km/h', 330, 64, 84, '#14181b', { alinear: 'center', peso: 700 }); }, { emite: 0.25 }), new THREE.PlaneGeometry(9, 1.8), [-8.4, 0.62, 0], [-90, 0, -90]);
    return q.suave(T.cuadro, [14, 0.6, 15], [-1.4, -2.8, 0], 0.2).suave(T.cuadro, [2, 2.4, 4], [2, -3.8, 0], 0.4);
  });
}
export function atVisera() { const a = f(38.6, 141.6), d = new Moto(); return d.piel(T.plastico, [[a[0], a[1], 8.4], [a[0] + 5, a[1] - 0.4, 9.2], [a[0] + 9, a[1] - 3, 9]].map(([x, y, w]) => Array.from({ length: 13 }, (_, j) => [x, y - Math.abs(j / 6 - 1) ** 3 * 1.6, (j / 6 - 1) * w])), { tapas: false, cerrada: false }); }

// ---------- Guardabarros delantero ----------
const { x: DX, y: DY } = DEL;
export function atGuardaDelantero() {
  const filas = [[67.4, 75.6, 5, 0.6], [74, 75.4, 6.6, 1.6], [82, 73.6, 6.6, 1.8], [90, 71.4, 5, 1.4], [96, 68.6, 1.6, 0.3]];
  const d = new Moto().piel(T.guarda, filas.map(([x, y, w, c]) => { const p = f(x, y); return Array.from({ length: 17 }, (_, i) => { const t = i / 8 - 1; return [p[0], p[1] - Math.abs(t) ** 2.4 * c * 1.4, t * w]; }); }), { tapas: false, cerrada: false });
  d.piel(T.guarda, [[60, 71, 6.4, 1], [63.6, 74, 6, 0.8], [67.4, 75.6, 5, 0.6]].map(([x, y, w, c]) => { const p = f(x, y); return Array.from({ length: 17 }, (_, i) => { const t = i / 8 - 1; return [p[0], p[1] - Math.abs(t) ** 2.4 * c * 1.4, t * w]; }); }), { tapas: false, cerrada: false });
  d.cajas = [[78, 69, 0, 34, 5, 13]];
  return d;
}
const COSTADO_G = F([ // costado que baja hasta el eje
  [[60, 70.4, 9.6], [66, 75, 7.6], [74, 74, 7.4], [84, 70.6, 7]],
  [[59.4, 66, 12.2], [65, 68.6, 10.6], [71, 69, 9.4], [76, 68.4, 8.4]],
  [[63, 57, 13], [66.4, 58, 12.8], [69.4, 60, 12.2], [71, 61.6, 11.4]],
  [[68, 47.6, 13.2], [70.4, 48, 13.2], [72.6, 48.4, 13], [74, 48.8, 12.6]],
  [[73.4, 39.8, 13.2], [74.6, 39.6, 13.2], [75.6, 39.4, 13.1], [76.4, 39.6, 12.8]]]);
export function atGuardaCostado(s) { return new Moto().manto(T.guarda, COSTADO_G, s, { nu: 20, nv: 34 }); }
const arcoRueda = (x, y, r, w, a, b, m, d, n = 18) => d.piel(m, Array.from({ length: n + 1 }, (_, i) => { const g = rad(a + (b - a) * i / n); return [-1, -0.7, -0.3, 0.3, 0.7, 1].map((k) => [...polar(r - Math.abs(k) ** 3 * 3, g, x, y), k * w]); }), { tapas: false, cerrada: false });
export function atGuardaInterior() { const d = arcoRueda(DX, DY, 34.8, 7.4, 100, 174, T.plastico, new Moto()); lados((s) => d.extr(T.plastico, contorno([[60, 62], [56, 60], [44, 48], [46, 44], [57, 53], [62, 57]], 1.4), ...orden(s * 7.2, s * 7.8))); d.cajas = [[52, 54, 0, 22, 22, 15]]; return d; }

// ---------- Asientos ----------
const SILLA = {
  del: [[-46.6, 86.8, 14, 1, 3], [-44.6, 86.4, 24, 2.6, 5], [-38, 84.6, 29, 1.6, 6.6], [-30, 84, 28.6, 1, 7], [-23, 85.4, 25, 1.6, 7], [-16.6, 90.4, 19, 2.4, 6], [-11.4, 95, 13, 1.6, 3.4], [-9.8, 95.6, 8, 0.6, 1.4]],
  tras: [[-81, 92.6, 10, 0.8, 2.4], [-78.6, 92.6, 19, 2, 3.8], [-70, 91.2, 24, 2.2, 4.4], [-60, 89.4, 26, 2.2, 4.4], [-51.4, 88, 25, 2, 4], [-47.4, 87.6, 18, 0.8, 2]],
};
const silla = (cual) => { const g = superficie([SILLA[cual], SILLA[cual]]); return Array.from({ length: 29 }, (_, i) => g(i / 28, 0)); };
export function atAsiento(cual, parte) {
  const d = new Moto(), S = silla(cual);
  if (parte === 'base') return d.piel(T.plastico, S.slice(1, -1).map(([x, y, w, , b]) => anillo(x, y - b * 0.96, w * 0.94, 0.4, 0.7, 4, 40)));
  d.piel(T.funda, S.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3.4, 52)));
  const cojin = (k) => S.slice(2, -2).map(([x, y, w, a], i, l) => { const e = Math.min(1, Math.sin(Math.PI * (i + 0.6) / (l.length + 0.2)) * 2.4), m = w * 0.4 * e; return Array.from({ length: 17 }, (_, j) => { const t = j / 8 - 1; return [x, y + a * (1 - Math.min(1, Math.abs(t * m) / (w / 2)) ** 3.4) ** (1 / 3.4) + k * (1 - Math.abs(t) ** 6), t * m]; }); });
  d.piel(T.asiento, cojin(0.5).reverse(), { tapas: false, cerrada: false });
  d.cajas = cual === 'del' ? [[-29, 82, 0, 36, 8, 27]] : [[-64, 89, 0, 32, 6, 24]];
  return d;
}

// ---------- Cola ----------
const COLA = [
  [[-88, 95, 7.4], [-72, 90.4, 11.6], [-56, 84.6, 14], [-40, 79, 15.6], [-28, 75.4, 16]],
  [[-90, 93, 8], [-72, 86.4, 13], [-56, 79.6, 15.4], [-40, 72.4, 16.8], [-19, 69.4, 17]],
  [[-88, 91.6, 7.4], [-72, 82.6, 12.4], [-57, 74.6, 15], [-43, 66.4, 16.4], [-21, 66.6, 17]],
  [[-84, 90.6, 6], [-71, 80, 11.4], [-58, 70.8, 14], [-46, 61.8, 15.6], [-32, 63.6, 16.4]]];
export function atCola(s) { const d = new Moto().manto(T.cuerpo, COLA, s, { nu: 44, nv: 22 }); d.cajas = [[-56, 78, s * 14, 62, 16, 5]]; return d; }
const enCola = (p) => [(p[0] - 3.23) / 0.941, p[1] / 0.941];
export function atCalcaCola(s) { // «Adventure Sports»
  const c = (l) => l.map(enCola), z = [...enCola([-92, 60]), ...enCola([-16, 98])];
  return calca('cola', COLA, s, z, (r) => {
    r.poli(rojo(), c([[-88, 95], [-74, 91.4], [-58, 85.6], [-56, 82], [-64, 82.6], [-72, 87.4], [-80, 89]]));
    r.poli(azul(), c([[-64, 82], [-54, 81], [-46, 78], [-38, 73], [-34, 65], [-38, 66], [-42, 62.6], [-50, 66], [-54, 71], [-60, 74.6]]));
    const o = { giro: -21, fuente: '"Arial Black", Arial, sans-serif' };
    r.letra('ADVENTURE', enCola([-67, 84.6]), 2.7, letra(), { ...o, ancho: 17 }); r.letra('SPORTS', enCola([-60.6, 79.2]), 2.7, letra(), { ...o, ancho: 11.6 });
  });
}
export function atColaBaja(s) { return new Moto().manto(T.plastico, [[[-70, 79.4, 11], [-58, 70.4, 13.6], [-47, 62, 15]], [[-68, 76, 10.4], [-58, 66.4, 13], [-50, 60, 14.4]]], s, { nu: 20, nv: 8 }); }
export function atColaInterior(s) { return new Moto().manto(T.plastico, COLA.slice(0, 3).map((r) => r.slice(1).map(([x, y, z]) => [x, y, z - 2.6])), s, { nu: 20, nv: 10 }); }
export function atColaCentral() { return new Moto().piel(T.plastico, [[-91.4, 93.4, 12, 1.2, 2], [-88, 94, 14.6, 1.8, 3], [-83, 93, 18, 1.6, 3]].map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3.6, 40))); }
export function atTapaCola(s) { return new Moto().suave(T.plastico, [9, 0.5, 4], [-84, 95.8, s * 7], 0.2, [0, 0, -16]); }
export function atParrilla() { // aluminio, con agarraderas para el pasajero
  const d = new Moto(), m = T.tapaNegra, y = (x) => 95.4 - (x + 80) * 0.14;
  lados((s) => { d.tubo(m, [[-50, 88.4, s * 14.6], [-56, y(-56), s * 15.6], [-74, y(-74), s * 14.6], [-92, y(-92), s * 11], [-99, y(-99), s * 5]], 1.25, 50, 16); d.suave(m, [5, 3.4, 1.4], [-51, 87.4, s * 14.4], 0.4).allen([-51, 87.8, s * 15.1], lado(s), 0.5); });
  const s = contorno([[-80, 8.4], [-97, 7.4], [-100.4, 4.6], [-100.4, -4.6], [-97, -7.4], [-80, -8.4]], 1.6);
  for (const [a, b] of [[-84, 0], [-91, 0]]) s.holes.push(new THREE.Path(rect(4, 9, 1.2, a, b).getPoints(6).reverse()));
  d.en([0, y(-80) + 0.12 * -80 - 0.2, 0], [0, 0, -6.84], (q) => q.placa(m, s, 0, 1, 0.3));
  d.cajas = [[-90, 99.4, 0, 22, 3, 22], [-66, 97, 0, 30, 3, 31]];
  return d;
}
export function atGuardaTrasero(que) {
  const d = new Moto();
  if (que === 'a') { d.piel(T.plastico, [[-119, 67, 14, 0.8], [-114, 73, 13, 1.2], [-108, 80, 11, 1.8], [-101, 86.6, 13, 2.2], [-93, 89.6, 15, 1.6]].map(([x, y, w, h]) => anillo(x, y, w, h, h, 3.4, 36))); d.cajas = [[-106, 80, 0, 24, 18, 13]]; return d; }
  if (que === 'b') return d.piel(T.plastico, [[-92, 87.6, 16], [-76, 82, 19], [-58, 73.4, 20], [-44, 66, 20]].map(([x, y, w]) => anillo(x, y, w, 0.5, 0.5, 5, 32)));
  if (que === 'tapa') return d.suave(T.plastico, [9, 5, 0.4], [0, 0, 0], 0.15, [0, 0, -30]);
  if (que === 'brazo') { arcoRueda(TRAS.x, TRAS.y, 35.4, 8.2, 22, 108, T.plastico, d); lados((s) => d.extr(T.plastico, contorno([[-49, 41], [-44, 42], [-49, 56], [-54, 58]], 1), ...orden(s * 8, s * 8.6))); return d; }
  return d.en([-119.6, 62.4, 0], [0, 0, -32], (q) => { q.suave(T.plastico, [0.6, 12, 18], [0, 0, 0], 0.25); lados((s) => q.perno([-0.3, 3.6, s * 6], '-x', 0.36)); });
}
export function atHojaGoma() { return new Moto().piel(T.hule, [[-31, 66, 9], [-36, 58, 9], [-41, 50, 9], [-43.6, 44, 8.6]].map(([x, y, w]) => [-1, -0.6, 0, 0.6, 1].map((k) => [x + Math.abs(k) ** 3 * 1.2, y, k * w])), { tapas: false, cerrada: false }); }

// ---------- Luces de atras y direccionales ----------
export function atStop() { const d = new Moto(); d.suave(T.negro, [4, 5, 13], [1, 0, 0], 1.2); lados((s) => { for (let i = 0; i < 3; i++) d.suave(T.luzRoja, [0.6, 0.8, 5], [-1.3 + i * 0.1, 1.2 - i * 1.2, s * 3], 0.2, [s * -12, 0, 0]); }); return d.suave(T.micaRoja, [1, 4.4, 12.4], [-1.1, 0, 0], 0.9); }
export function atDireccionalFaro(s) { // va dentro del faro, junto a la luz de dia
  return enFaro(new Moto(), s, (q) => q.suave(T.negro, [6.4, 0.9, 0.6], [-s * 0.6, -4.9, -0.2], 0.2, [0, 0, s * 4]).suave(T.micaAmbar, [6, 0.6, 0.5], [-s * 0.6, -4.9, 0.15], 0.2, [0, 0, s * 4]));
}
export function atDireccional(s, atras) {
  const d = new Moto();
  d.cil(T.hule, 1.1, 1, [0, 0, 0], 'z', 20).cil(T.hule, 0.75, 5, [0, 0, s * 2.6], 'z', 18);
  return d.en([0, 0, s * 7.4], [0, 0, 0], (q) => { const o = (k, x) => Array.from({ length: 28 }, (_, i) => { const t = i / 14 * Math.PI, z = Math.cos(t), y = Math.sin(t); return [x, Math.sign(y) * Math.abs(y) ** 0.8 * 1.5 * k, Math.sign(z) * Math.abs(z) ** 0.7 * 3.6 * k]; }); q.piel(T.negro, [o(0.4, -1.8), o(0.9, -1), o(1, 0.2)]).piel(atras ? T.micaRoja : T.micaAmbar, [o(0.98, 0.2), o(0.8, 0.9), o(0.3, 1.2)]); });
}
export function atReflector(w, h, m = 'micaAmbar') { return new Moto().suave(T.negro, [w + 0.5, h + 0.5, 0.5], [0, 0, 0], 0.2).suave(T[m], [w, h, 0.5], [0, 0, 0.25], 0.2); }
export function atSeguroAsiento(que) { const d = new Moto(); return que === 'gancho' ? d.tubo(T.zinc, [[-1, 0, -2.4], [1, 0, -2.4], [1.4, 0, 0], [1, 0, 2.4], [-1, 0, 2.4]], 0.35, 30, 10) : d.suave(T.zinc, [4, 0.4, 5], [0, 0, 0], 0.15).suave(T.zinc, [2.4, 1.6, 2.6], [0, -0.9, 0], 0.2); }
export function atHerramienta(que) { const d = new Moto(); if (que === 'llave') return d.tubo(T.zinc, [[-4, 0, 0], [3, 0, 0], [3.6, 0.4, 0], [3.8, 2.4, 0]], 0.28, 30, 6); if (que === 'destornillador') return d.cil(T.negro, 0.7, 4.6, [-3, 0, 0], 'x', 12).cil(T.zinc, 0.25, 6, [2.2, 0, 0], 'x', 10); if (que === 'mango') return d.suave(T.zinc, [9, 1.4, 0.4], [0, 0, 0], 0.15); if (que === 'correa') return d.suave(T.hule, [13, 0.3, 1.6], [0, 0, 0], 0.1); return d.suave(T.amarillo, [3.4, 0.8, 1], [0, 0, 0], 0.2); }
