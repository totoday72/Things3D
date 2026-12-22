// Chasis, suspension trasera, apoyos, tanque, sillines, tapas, filtro de aire, canister, radiador
// de aceite y escape de la Apache RTR 200 4V. Coordenadas de la moto completa, salvo que se indique.
import * as THREE from 'three';
import { contorno, rect, circulo, hueco, conHuecos, polar, anillo, rad } from './../moto/forma.js';
import { tinta } from './../pintura.js';
import { entre } from './../hness/chasis.js';
import { Moto, A, TRAS, PIVOTE, AMORT, deDir, lados, orden, lado, superficie, rotulo } from './medidas.js';

const tubo = (d, pts, r, m = A.cuadro) => d.tubo(m, pts, r, pts.length * 9, 16);
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
// Colores de las calcomanias, segun la version.
const acento = () => tinta('acento', '#d2121b'), sombra = () => tinta('sombra', '#17181a'), gris = () => tinta('gris', '#4a4d52'), clara = () => tinta('clara', '#e8eaec');
const realce = () => tinta('realce', acento()); // lo que va sobre cubiertas siempre negras

// ---------- Chasis ----------
export function aChasis() { // doble cuna partida
  const d = new Moto(), m = A.cuadro, a = deDir(0, 82.6), b = deDir(0, 97);
  d.tubo(m, [a, b], 2.75, 2, 30).tubo(m, [a, deDir(0, 85)], 3.1, 2, 30).tubo(m, [deDir(0, 94.6), b], 3.1, 2, 30);
  tubo(d, [[38.4, 80.4, 0], [30, 79.4, 0], [12, 77.4, 0], [-4, 75, 0], [-12, 73.4, 0]], 1.95);
  d.extr(m, conHuecos(contorno([[39, 81], [26, 79.4], [24, 77.4], [37.4, 65], [42, 73]], 2), hueco(1.5, 34, 75.4)), -0.4, 0.4, 0.1);
  d.cil(m, 1.4, 11.6, [-11.6, 73.4, 0], 'z', 18);
  lados((s) => {
    // Tubos que bajan del frente y pasan por debajo del motor
    tubo(d, [[41, 76, s * 1.8], [37, 63, s * 3.6], [31.5, 46, s * 4.6], [27.6, 31, s * 5.2], [23, 22.8, s * 7], [12, 20.6, s * 8.6], [-12, 20.6, s * 10.4], [-19, 22, s * 12.2], [-21, 25, s * 12.7]], 1.4);
    // Tubos de atras del motor y placas del brazo oscilante
    tubo(d, [[-11.4, 73.4, s * 4.8], [-15.6, 68, s * 8.6], [-18.6, 58, s * 11.8], [-19.6, 49, s * 12.7]], 1.4);
    d.extr(m, conHuecos(contorno([[-17.4, 19.8], [-20.6, 20], [-26.6, 29], [-27, 39], [-23, 53], [-17.4, 54], [-17.8, 44], [-18, 30]], 1.6), hueco(1.1, ...PIVOTE), hueco(0.5, -21, 47), hueco(1.2, -20.4, 27)), ...orden(s * 13.1, s * 13.7), 0.1);
    // Subchasis
    tubo(d, [[-12, 73.4, s * 5], [-19, 71.6, s * 9], [-32, 72.6, s * 9.8], [-52, 79.4, s * 9], [-74, 87, s * 6.6], [-80, 88.8, s * 3.4], [-81, 89, 0]], 1.2);
    tubo(d, [[-20.4, 51, s * 12.6], [-29, 58.6, s * 11.2], [-42, 69.6, s * 9.8], [-53, 78.8, s * 9]], 1.05);
    d.extr(m, conHuecos(contorno([[-37, 65.6], [-33, 62.4], [-39.4, 56.6], [-43.6, 57.6]], 1), hueco(0.5, -40, 59)), ...orden(s * 12, s * 12.6));
    d.cil(m, 0.7, 2.4, [-36, 64, s * 11.2], 'z', 14);
  });
  for (const [x, y, w] of [[-21.4, 52, 24], [-28.6, 72.2, 19], [-52, 79.4, 18], [-14, 20.6, 20], [24, 23.4, 13]]) d.cil(m, 1, w, [x, y, 0], 'z', 14);
  // Orejas: amortiguador, tanque, bobina y gato central
  lados((s) => d.extr(m, conHuecos(contorno([[-26.6, 73], [-31, 73], [-31.4, 66.6], [-29, 65.6], [-26.8, 66.8]], 1), hueco(0.55, ...AMORT.arriba)), ...orden(s * 1.9, s * 2.5)));
  lados((s) => d.extr(m, conHuecos(contorno([[-10, 21.4], [-17, 21.6], [-16.6, 16], [-11.6, 16]], 0.8), hueco(0.7, -14, 17.6)), ...orden(s * 8.4, s * 9)).cil(m, 0.8, 3.4, [22, 80.4, s * 3], 'z', 14));
  d.extr(m, conHuecos(contorno([[-2, 21.4], [3, 21.4], [2.6, 15.6], [-1.4, 15.6]], 0.8), hueco(0.55, 0.6, 17)), -11.4, -10.8);
  d.cajas = [[14, 78, 0, 50, 5, 5], [-46, 78, 0, 70, 5, 20], [-20, 46, 0, 5, 54, 26], [34, 50, 0, 10, 50, 12], [2, 20.6, 0, 42, 4, 21]];
  return d;
}
export function aSoporteMotor(s, cual) { // placas que unen el motor con el chasis
  const d = new Moto();
  if (cual === 'frente') return d.extr(A.cuadro, conHuecos(contorno([[30.4, 40.6], [17, 41], [14.6, 38.6], [14.4, 30], [16.4, 27.8], [27.4, 29], [28.4, 32]], 1.6), hueco(0.5, 16, 29.9), hueco(0.5, 16.4, 38.7), hueco(2.2, 22, 34.6)), ...orden(s * 3.2, s * 3.7), 0.08).perno([28, 37, s * 3.7], lado(s), 0.5).perno([25.8, 30.6, s * 3.7], lado(s), 0.5);
  return d.extr(A.cuadro, conHuecos(contorno([[-1, 78], [9, 79], [9, 66], [6, 63.6], [3.6, 65]], 1.4), hueco(0.5, 2, 76.6), hueco(0.5, 6.4, 65.6), hueco(1.2, 5, 72)), ...orden(s * 2.1, s * 2.6), 0.08).perno([2, 76.6, s * 2.6], lado(s), 0.5).perno([6.4, 65.6, s * 2.6], lado(s), 0.5);
}
export function aGuiaCadenaChasis() { return new Moto().extr(A.hule, contorno([[-26.4, 29.6], [-34, 28.6], [-34, 27.4], [-26, 27.8]], 0.5), -9.6, -7).perno([-28, 28.6, -9.6], '-z', 0.36); }

// ---------- Brazo oscilante, amortiguador y cadena ----------
export function aBrazo() {
  const d = new Moto(), [px, py] = PIVOTE, { x, y } = TRAS;
  d.buje(A.cuadro, 1.9, 1.35, -12.6, 12.6, PIVOTE);
  lados((s) => {
    const f = contorno([[px + 1.4, py + 1.8], [px - 6, py + 2.4], [x + 10, y + 2.9], [x - 5, y + 2.4], [x - 5, y - 2.2], [x + 10, y - 2.6], [px - 6, py - 3.2], [px + 1.4, py - 1.8]], 1);
    f.holes.push(new THREE.Path(rect(5.4, 1.7, 0.8, x - 0.4, y).getPoints(8).reverse()));
    d.extr(A.cuadro, f, ...orden(s * 10, s * 12.6), 0.35);
  });
  tubo(d, [[px - 7.4, py - 0.2, -10.6], [px - 7.4, py - 0.2, 10.6]], 1.7);
  lados((s) => d.extr(A.cuadro, conHuecos(contorno([[-28, 36], [-34.6, 36.4], [-33.4, 40.8], [-30, 41]], 1), hueco(0.55, ...AMORT.abajo)), ...orden(s * 1.9, s * 2.5)));
  d.extr(A.cuadro, contorno([[-28, 35], [-34, 35.6], [-34, 37], [-28, 37]], 0.4), -7, 7);
  d.cajas = [[-46, 33.4, 11.3, 46, 6, 3], [-46, 33.4, -11.3, 46, 6, 3], [px, py, 0, 4, 4, 25]];
  return d;
}
export function aDeslizador() { // caucho que protege el brazo de la cadena
  const [px, py] = PIVOTE;
  return new Moto().extr(A.hule, contorno([[px + 3, py + 2.8], [px - 15, py + 3.2], [px - 15, py + 2.4], [px + 2, py + 2], [px + 2.2, py - 2.2], [px - 12, py - 3.3], [px - 12, py - 4.1], [px + 3, py - 3]], 0.4), -9.9, -7);
}
export function aCubrecadena() {
  const d = new Moto(), { x, y } = TRAS, arco = (r, a, b) => Array.from({ length: 11 }, (_, i) => polar(r, rad(a + (b - a) * i / 10), x, y));
  d.extr(A.plastico, contorno([[-32, 43.4], ...arco(12.4, 76, 140), ...arco(11.5, 140, 76), [-32, 42.4]], 0.4), -10, -7);
  d.extr(A.plastico, contorno([[-32, 43.4], ...arco(12.4, 76, 140), ...arco(8.4, 140, 76), [-32, 39]], 0.7), -10.3, -9.9);
  return d.perno([-38, 40.8, -10.3], '-z', 0.4).perno([x + 2.6, y + 10, -10.3], '-z', 0.4);
}
export function aAmortiguador(parte) { // y de la oreja de abajo a la de arriba
  const L = Math.hypot(AMORT.arriba[0] - AMORT.abajo[0], AMORT.arriba[1] - AMORT.abajo[1]), d = new Moto();
  if (parte === 'buje') return redonda().buje(A.hule, 1.2, 0.75, -1.6, 1.6).buje(A.acero, 0.75, 0.5, -1.8, 1.8);
  for (const y of [0, L]) d.buje(A.tapaNegra, 1.75, 1.2, -1.5, 1.5, [0, y]);
  d.cil(A.tapaNegra, 2.3, 7, [0, L - 5, 0], 'y', 32).cil(A.cromo, 0.7, 14, [0, 9, 0], 'y', 18).cil(A.tapaNegra, 1.6, 2, [0, 2.4, 0], 'y', 24);
  d.torno(A.zinc, [[2.3, L - 9], [3.6, L - 8.8], [3.6, L - 7.6], [2.4, L - 7]], [0, 0, 0], 'y', 36).torno(A.tapaNegra, [[0, 2.6], [3.5, 2.8], [3.5, 3.6], [0, 4]], [0, 0, 0], 'y', 36);
  for (let i = 0; i < 6; i++) d.caja(A.tapaNegra, [0.9, 0.9, 0.3], [Math.cos(i * 1.047) * 3.6, L - 8.2, Math.sin(i * 1.047) * 3.6], [0, -i * 60, 0]);
  d.cil(A.laton, 1.3, 6.6, [-3.4, L - 6, 0], 'y', 26).cil(A.tapaNegra, 1.35, 0.7, [-3.4, L - 2.5, 0], 'y', 26).cil(A.tapaNegra, 1.35, 0.7, [-3.4, L - 9.4, 0], 'y', 26);   // deposito de gas
  return d.resorte(A.rojoP, 2.85, 3.6, L - 8.9, 7.5, 0.52);
}
export function aCadena() { // corona de 43, piñon de 13 y 116 eslabones
  const d = new Moto(), pts = [], a = [TRAS.x, TRAS.y], ra = 8.7, b = [-11.56, 34.9], rb = 2.65;
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]), base = Math.atan2(b[1] - a[1], b[0] - a[0]), f = Math.acos((ra - rb) / L);
  const arco = (c, r, de, h) => { for (let i = 0; i <= 10; i++) pts.push(polar(r, de + (h - de) * i / 10, ...c)); };
  const recta = (p, q) => { for (let i = 1; i < 12; i++) pts.push([p[0] + (q[0] - p[0]) * i / 12, p[1] + (q[1] - p[1]) * i / 12]); };
  arco(a, ra, base + f, base + Math.PI * 2 - f); recta(pts.at(-1), polar(rb, base - f, ...b)); arco(b, rb, base - f, base + f); recta(pts.at(-1), pts[0]);
  return d.cadena(A.acero, pts, 116, -8.25, 1.15, 1.15, 0.4);
}

// ---------- Reposapies, pedales y gatos ----------
const PIE = [-19.6, 33.4], PIE2 = [-44, 48.6];
export function aSoportePie(s) { // aluminio a la vista
  const d = new Moto();
  d.extr(A.pulido, conHuecos(contorno([[-20, 49], [-23, 49], [-26.4, 40], [-23.4, 31.6], [-17.6, 31], [-16.4, 35.4], [-19.4, 40]], 1.4), hueco(1.5, ...PIVOTE), hueco(0.5, -21, 47)), ...orden(s * 13.8, s * 14.6), 0.2);
  d.allen([-21, 47, s * 14.6], lado(s), 0.6).allen([-20.2, 32.6, s * 14.6], lado(s), 0.55);
  for (const y of [1.6, -1.6]) d.suave(A.pulido, [3, 0.7, 2.4], [PIE[0], PIE[1] + y, s * 15.4], 0.2);
  return d;
}
export function aBarraPie(s, atras) {
  const [x, y] = atras ? PIE2 : PIE, d = new Moto(), z = atras ? 15.6 : 16.2;
  d.suave(A.pulido, [2.2, 2.3, 2.2], [x, y, s * z], 0.4).suave(A.pulido, [2.6, 1.5, 9], [x, y, s * (z + 5.2)], 0.4);
  if (!atras) d.cil(A.zinc, 0.4, 1.8, [x, y - 1.5, s * 24], 'y', 12);
  return d;
}
export function aCauchoPie(s) { const [x, y] = PIE, d = new Moto(); d.suave(A.hule, [3.4, 0.9, 7.6], [x, y + 1.1, s * 21.6], 0.35); for (let i = 0; i < 6; i++) d.suave(A.hule, [3.2, 0.4, 0.5], [x, y + 1.6, s * (18.6 + i * 1.2)], 0.12); return d; }
export function aProtectorPie(s) { return new Moto().extr(A.negro, contorno([[-23.6, 46], [-26.6, 40], [-24.4, 33], [-21, 38]], 1), ...orden(s * 14.7, s * 15.1), 0.1); }
export function aCubiertaPie(s) { return new Moto().extr(A.plastico, contorno([[-18, 48], [-20, 50.6], [-26, 50], [-28.6, 41], [-26.8, 40], [-23.6, 48.6]], 0.8), ...orden(s * 14.7, s * 15.3), 0.15); }
export function aCubiertaBomba() { return new Moto().suave(A.plastico, [4.4, 7.4, 0.5], [-26.6, 43.6, 17.2], 0.2).suave(A.plastico, [0.5, 7.4, 2.4], [-28.6, 43.6, 16.2], 0.2); }
export function aSoporteAcomp(s) {
  const d = new Moto();
  d.extr(A.pulido, conHuecos(contorno([[-37.6, 61], [-41.4, 60.6], [-46.4, 50.6], [-46, 46.6], [-42, 46.4], [-38, 55]], 1.2), hueco(0.5, -40, 59)), ...orden(s * 12.7, s * 13.5), 0.2);
  d.allen([-40, 59, s * 13.5], lado(s), 0.55);
  for (const y of [1.5, -1.5]) d.suave(A.pulido, [2.8, 0.7, 2.4], [PIE2[0], PIE2[1] + y, s * 14.6], 0.2);
  return d;
}
export function aPedalPie() { // pedal del freno trasero
  const d = new Moto();
  d.buje(A.zinc, 1.5, 0.7, 14.8, 17, [-19.6, 29.4]);
  tubo(d, [[-19, 28.8, 16.4], [-12, 26.8, 19], [-4, 26.6, 20.4], [2, 28.4, 20.8]], 0.65, A.zinc);
  return d.suave(A.zinc, [4.2, 0.8, 3.6], [3.4, 28.9, 20.8], 0.25, [0, 0, 12]).extr(A.zinc, conHuecos(contorno([[-20.4, 28.6], [-18.6, 30], [-24, 34.4], [-25.4, 33.4]], 0.5), hueco(0.35, -24.2, 33.6)), 15.2, 15.7);
}
export function aCauchoPedal() { const d = new Moto(); return d.en([3.4, 28.9, 20.8], [0, 0, 12], (q) => { q.suave(A.hule, [4, 0.5, 3.4], [0, 0.6, 0], 0.2); for (let i = 0; i < 4; i++) q.caja(A.hule, [0.35, 0.3, 3.2], [-1.4 + i * 0.95, 0.9, 0]); }); }
export function aPedalCambio() { // junto al reposapies izquierdo
  const d = new Moto();
  d.buje(A.zinc, 1.3, 0.6, -17.2, -15, [-19.6, 29.4]);
  tubo(d, [[-19, 29.2, -16.4], [-12, 28.4, -18.4], [-5, 29.4, -19.6]], 0.6, A.zinc);
  return d.cil(A.acero, 0.45, 4, [-4.6, 29.6, -20.6], 'z', 14).extr(A.zinc, conHuecos(contorno([[-20.6, 28.8], [-18.6, 28.8], [-18.4, 33], [-20.4, 33]], 0.4), hueco(0.3, -19.4, 32)), -15.6, -15.1);
}
export function aLevaCambio() { const d = new Moto(); return d.buje(A.zinc, 1.05, 0.62, -15, -13.4, [-1.4, 28.3]).extr(A.zinc, conHuecos(contorno([[-2.2, 28.6], [-0.4, 28.8], [-0.2, 32.6], [-1.8, 32.6]], 0.4), hueco(0.3, -1, 31.8)), -14.8, -14.2).perno([-1.4, 27.1, -14.2], '-y', 0.3); }
export function aVarilla() { const d = new Moto(); return d.tubo(A.zinc, [[-1, 31.8, -15.3], [-10, 32, -16], [-19.4, 32, -16]], 0.35, 20, 12).cil(A.negro, 0.75, 1, [-1, 31.8, -15.2], 'z', 18).cil(A.negro, 0.75, 1, [-19.4, 32, -16], 'z', 18); }
export function aGatoCentral() {
  const d = new Moto();
  lados((s) => { d.buje(A.cuadro, 1.3, 0.75, ...orden(s * 5.6, s * 8.2), [-14, 17.6]); tubo(d, [[-14, 17.4, s * 7.2], [-18, 14.8, s * 8.6], [-34, 12.2, s * 12.4], [-39, 12, s * 14]], 1.15); d.suave(A.cuadro, [0.8, 5, 3.6], [-40, 12, s * 14.6], 0.3); });
  tubo(d, [[-22, 14, -9.4], [-22, 14, 9.4]], 0.95);
  return tubo(d, [[-30, 12.8, -11.4], [-32, 14, -15], [-33, 15, -18.6]], 0.7);
}
export function aGatoLateral() {
  const d = new Moto();
  d.extr(A.cuadro, conHuecos(contorno([[-1.4, 18.6], [2.4, 18.6], [1.6, 13.8], [-2, 13.8]], 0.8), hueco(0.55, 0.6, 17)), -12.2, -11.6);
  tubo(d, [[-0.4, 14.8, -12], [-8, 13.6, -13.6], [-20, 13.6, -15.4], [-26, 14, -16.2]], 1.05);
  d.en([-27.4, 14, -16.6], [0, 0, -82], (q) => q.suave(A.cuadro, [5.2, 0.7, 4], [0, 0, 0], 0.3));
  return tubo(d, [[-17, 13.7, -15], [-17.6, 14, -18.4]], 0.5);
}

// ---------- Escape ----------
const ESC = [[15.3, 54.7, 0], [20, 54.6, 1], [24, 51, 3], [26.6, 43, 6], [25, 33, 9.4], [18, 25.4, 11.4], [5, 22.8, 13.2], [-9, 23.2, 15.6], [-22, 26.6, 17]];
const SIL = [[-20.6, 26.2, 17], [-66, 48, 20.6]];
export function aTuboEscape() {
  const d = new Moto();
  d.tubo(A.bronce, ESC, 1.95, 150, 26);
  d.en([17, 54.7, 0.3], [0, 90, 0], (q) => q.extr(A.hierro, conHuecos(contorno([[-4, -1.6], [0, -2.6], [4, -1.6], [4, 1.6], [0, 2.6], [-4, 1.6]], 1), hueco(1.9)), -0.35, 0.35, 0.1));
  d.cajas = [[24, 42, 5, 6, 30, 9], [0, 23.4, 14.4, 40, 5, 6]];
  return d;
}
const ovalo = (y, w, h, e = 2.7) => anillo(0, 0, w, h / 2, h / 2, e, 40).map(([, a, b]) => [-a, y, b]);  // corte del mofle: h en el plano vertical
export function aSilenciador() {
  const d = new Moto();
  entre(d, ...SIL, (q, L) => {
    q.cil(A.bronce, 2.2, 4, [0, 2, 0], 'y', 30);
    q.piel(A.mofle, [ovalo(3.4, 4.6, 4.6, 2), ovalo(6, 5.4, 5.8, 2.2), ovalo(12, 7.4, 9), ovalo(18, 8.8, 11.6), ovalo(26, 9.4, 12.8), ovalo(L - 4, 9.8, 13.4)]);
    q.piel(A.negroP, [ovalo(L - 4, 10, 13.6), ovalo(L - 2.4, 10, 13.4), ovalo(L - 0.4, 8.8, 11.6)]);
    for (const x of [2.7, -2.7]) q.buje(A.cromoDoble, 1.75, 1.45, L - 2, L + 1.4, [x, 0], 'y').cil(A.negroMate, 1.45, 0.2, [x, L - 0.4, 0], 'y', 24); // doble salida
    q.suave(A.cuadro, [2, 7, 0.8], [6.4, 27, -3.6], 0.2);
  });
  d.cajas = [[-45, 38, 19, 40, 22, 11]];
  return d;
}
export function aCubiertaSil() { // protector lateral con el rotulo
  const d = new Moto();
  return entre(d, ...SIL, (q, L) => {
    const f = (y, w, h, k = 1) => Array.from({ length: 21 }, (_, i) => { const t = rad(-74 + 148 * i / 20); return [-Math.sign(Math.sin(t)) * Math.abs(Math.sin(t)) ** 0.8 * h / 2 * k, y, Math.cos(t) ** 0.8 * w / 2]; });
    q.piel(A.negroP, [f(9, 6.8, 6.4), f(10, 7.6, 7.4), f(18, 9.8, 11.4), f(26, 10.5, 12.6), f(L - 8, 10.9, 12.8), f(L - 7, 10.2, 12)].map((r) => r.slice().reverse()), { tapas: false, cerrada: false });
    for (const y of [13, L - 10]) q.allen([0, y, y < 20 ? 4.1 : 5.4], '+z', 0.36);
    for (let i = 0; i < 4; i++) q.caja(A.negroMate, [6, 0.5, 0.1], [0, 20 + i * 1.5, 5.12], [0, 0, 24]);
  });
}

// ---------- Tanque ----------
// Secciones: x, centro, ancho, alto hacia arriba y hacia abajo.
const TANQUE = [[-16, 81.5, 7, 1.5, 2], [-14.6, 82, 13, 3.4, 4], [-9, 83, 18, 7, 6], [-2, 84, 22.4, 10.8, 8], [6, 85.4, 27, 13, 10], [14, 86.4, 30, 13, 11], [21, 87, 30, 11.6, 11], [26, 87, 26, 9, 10], [30, 86.6, 18, 5.4, 7.5], [31.6, 86.6, 8, 2, 3]];
const EXP = 2.7;
const perfilX = superficie([TANQUE, TANQUE]);
const SECC = Array.from({ length: 41 }, (_, i) => perfilX(i / 40, 0));
const corte = (x) => { const i = Math.max(1, SECC.findIndex((t) => t[0] >= x)), a = SECC[i - 1], b = SECC[i], k = (x - a[0]) / (b[0] - a[0]); return a.map((v, j) => v + (b[j] - v) * k); };
const pisoTanque = (x, y) => { const [, c, w, a, b] = corte(x), h = Math.min(1, Math.abs(y - c) / (y > c ? a : b)); return w / 2 * (1 - h ** EXP) ** (1 / EXP); };
export function aTanque() {
  const d = new Moto(), tunel = (x) => 78.6 + Math.max(0, x + 4) * 0.115;
  d.piel(A.cuerpo, SECC.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, EXP, 72).map(([, v, z], i) => [x, Math.abs(i - 54) <= 5 ? Math.max(v, Math.min(tunel(x), y + a * 0.5)) : v, z])));
  d.caja(A.cuadro, [4.6, 0.5, 6], [-16.6, 80, 0]);
  d.cajas = [[8, 86, 10, 42, 18, 9], [8, 86, -10, 42, 18, 9], [6, 92, 0, 36, 9, 14]];
  return d;
}
// Cubierta del centro: sigue la parte alta del tanque, con un hueco para la tapa.
const lomo = (x0, x1, ancho, alza, n = 20) => Array.from({ length: n + 1 }, (_, i) => {
  const x = x0 + (x1 - x0) * i / n, [, c, w, a] = corte(x), k = ancho(i / n);
  return Array.from({ length: 13 }, (_, j) => { const z = (j / 12 - 0.5) * 2 * k, h = c + a * Math.max(0, 1 - Math.min(1, Math.abs(z) / (w / 2)) ** EXP) ** (1 / EXP); return [x, h + (j === 0 || j === 12 ? 0.05 : alza), z]; });
});
export function aCubiertaTanque() { return new Moto().piel(A.grisP, lomo(-13.4, 3.6, (t) => 2.6 + 3.2 * t, 0.35), { tapas: false, cerrada: false }); }
export function aCubiertaCentral() {
  const d = new Moto();
  d.piel(A.grisP, [...lomo(14, 29.4, (t) => 5.8 - 0.6 * t, 0.35), ...[[33, 91.4, 5], [36, 90.2, 4.6]].map(([x, y, k]) => Array.from({ length: 13 }, (_, j) => [x, y - Math.abs(j / 6 - 1) ** 3 * 0.8, (j / 12 - 0.5) * 2 * k]))], { tapas: false, cerrada: false });
  for (const z of [-2.2, 0, 2.2]) d.caja(A.negroMate, [6, 0.2, 0.5], [25.4, 97, z], [0, 0, -22]);
  return d;
}
export function aTapaTanque() {
  const d = redonda();
  d.cil(A.pulido, 4.2, 0.9, [0, 0.45, 0], 'y', 48).torno(A.tapaNegra, [[4.2, 0.4], [4.9, 0.3], [4.9, 0], [4.2, 0]], [0, 0, 0], 'y', 48).cil(A.negro, 3, 0.2, [0, 1, 0], 'y', 40);
  for (let i = 0; i < 6; i++) { const [x, z] = polar(4.5, i * 1.047 + 0.3); d.allen([x, 0.3, z], '+y', 0.22); }
  return d.suave(A.pulido, [3.6, 0.4, 1.6], [-0.4, 1.2, 0], 0.2).cil(A.acero, 0.5, 0.2, [0.6, 1.5, 0], 'y', 18).cil(A.zinc, 2.4, 2, [0, -1, 0], 'y', 28);
}
export function aSoporteTapa() { const d = redonda(); return d.buje(A.zinc, 3.6, 2.5, -0.3, 0.1, [0, 0], 'y').buje(A.zinc, 2.7, 2.5, -1.6, 0, [0, 0], 'y'); }
export function aGrifo() { // llave de paso de gasolina
  const d = new Moto();
  d.suave(A.aluminio, [2.4, 3.4, 2], [0, 0, 0], 0.4).cil(A.aluminio, 1.2, 0.8, [0, 2, 0], 'y', 22).cil(A.beige, 0.5, 5, [0, 4.6, 0], 'y', 14).cil(A.aluminio, 0.4, 1.6, [0, -2.2, 0], 'y', 12);
  return d.cil(A.negro, 1, 0.8, [0, 0, -1.4], 'z', 22).suave(A.negro, [0.8, 2.8, 0.6], [0, -0.9, -2], 0.2);
}
export function aLogoCaballo(s) { // caballo plateado de TVS
  const d = new Moto(), C = [2.6, 93.4], W = 6.4, zona = [C[0] - W / 2, C[1] - W * 0.34, C[0] + W / 2, C[1] + W * 0.34];
  const m = rotulo('caballo', s, zona, (r) => {
    const p = [[-2.9, -0.5], [-2.2, -0.1], [-1.5, 0.7], [-0.4, 0.9], [0.6, 0.9], [1.2, 1.5], [1.7, 1.8], [2.1, 1.7], [2.8, 1.2], [2.6, 0.9], [2, 1], [1.7, 0.5], [2.1, -0.1], [2.9, 0], [2.7, -0.4], [1.8, -0.5], [1.2, -0.1], [0.5, -0.4], [-0.3, -0.3], [-1, -0.4], [-1.3, -1.1], [-2.2, -1.5], [-2.3, -1.2], [-1.7, -0.9], [-1.6, -0.2], [-2.2, -0.7]];
    r.poli(clara(), p.map(([x, y]) => [C[0] + x, C[1] + y]));
  }, 60);
  return pegar(d, m, zona, s);
}
function pegar(d, m, [x0, y0, x1, y1], s, fuera = 0.1) { // lamina pegada a la curva del tanque
  const g = new THREE.PlaneGeometry(x1 - x0, y1 - y0, 30, 16), p = g.attributes.position, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); p.setZ(i, pisoTanque(cx + s * x, cy + y) + fuera); }
  g.computeVertexNormals();
  return d.geo(m, g, [cx, cy, 0], [0, s > 0 ? 0 : 180, 0]);
}
export function aCalcaRTR(s) {
  const z = [-7, 80.6, 14.6, 92];
  return pegar(new Moto(), rotulo('rtr', s, z, (r) => r.letra('RTR', [3.8, 86.4], 8.6, acento(), { fuente: '"Arial Black", Arial, sans-serif', hueca: 0.34, ancho: 17, giro: -5 }), 40), z, s);
}

// ---------- Cubiertas del tanque ----------
export const COSTADO = [
  [[8, 97.4, 9.6], [16, 98.6, 10], [25, 97, 10], [33, 93.6, 9.4], [38.6, 90.6, 8.8]],
  [[12, 92, 15.4], [19, 92.6, 16.8], [27, 91.6, 17], [34, 89, 16], [40, 86.2, 13.6]],
  [[16.6, 84.4, 16.9], [23, 84, 18.4], [30, 83, 18.7], [36, 81, 17.4], [41, 79.2, 14.6]],
  [[21.6, 75.6, 16.4], [26.6, 75, 17.6], [32, 74, 17.9], [37, 72.6, 16.9], [40.6, 71.6, 14.8]],
  [[26.6, 67.4, 15], [29.6, 66.8, 15.8], [33.4, 66, 15.9], [36.8, 65.4, 15.2], [39.2, 64.8, 14]],
  [[30.6, 60.8, 13.4], [32.2, 60, 13.7], [34.2, 59.4, 13.7], [35.8, 59, 13.4], [37.2, 58.6, 12.8]]];
export function aCubiertaCostado(s) {
  const d = new Moto().manto(A.cuerpo, COSTADO, s);
  d.cajas = [[27, 84, s * 14, 26, 22, 9], [34, 66, s * 14, 10, 14, 4]];
  return d;
}
export function aCalcaCostado(s) { // franjas rojas y grises
  const z = [6, 57, 43, 100];
  return new Moto().calcomania(rotulo('costado', s, z, (r) => {
    r.poli(acento(), [[10, 99], [16.6, 99], [26, 84.5], [33, 72], [38.6, 57], [30, 57], [28.4, 66], [22, 77], [16, 88]]);
    r.poli(sombra(), [[14.4, 99], [15.6, 99], [24.4, 85.6], [31, 74], [30.4, 73.6], [23, 86]]);
    r.poli(gris(), [[18, 99], [27, 98], [33, 88], [37, 74], [38.6, 62], [33.6, 73.4], [27, 85.6]]);
    r.letra('4V', [35.6, 86], 3, clara(), { giro: -14 });
  }), COSTADO, s, z);
}
const enc = (filas, dz, k = 0) => filas.map((f) => f.map(([x, y, z], i) => [x + (i === 0 ? k : i === f.length - 1 ? -k : 0), y, z + dz]));
export function aCubiertaInterna(s) { return new Moto().manto(A.plastico, enc(COSTADO.slice(1), -2.2, 1.6), s, { nu: 24, nv: 16 }); }
export function aRejillaInterna(s) {
  const d = new Moto();
  for (let i = 0; i < 6; i++) d.suave(A.negro, [0.4, 0.5, 5.4], [40.2 - i * 0.35, 79 - i * 2.4, s * 11.4], 0.1);
  return d.suave(A.negro, [0.5, 14, 0.5], [39.4, 73, s * 8.8], 0.15, [0, 0, 8]).suave(A.negro, [0.5, 14, 0.5], [39.4, 73, s * 14], 0.15, [0, 0, 8]);
}

// ---------- Tapas laterales y cola ----------
const TAPA_LAT = [
  [[-34, 77.6, 10.8], [-24, 78, 12.2], [-14, 77.4, 13], [-5, 75.4, 13.2], [1.6, 73, 12.8]],
  [[-31.6, 72.6, 13], [-23, 72.4, 14.4], [-14, 71.4, 15], [-5, 69.4, 14.8], [1, 67.4, 14]],
  [[-27, 65.6, 13.8], [-21, 65.2, 14.8], [-14, 64.4, 15.2], [-7, 62.6, 14.8], [-2, 61, 14]],
  [[-20.4, 57.4, 13.6], [-17, 57, 14], [-13.5, 56, 14.1], [-10, 55, 13.7], [-7, 54, 13]]];
export function aTapaLateral(s) { const d = new Moto().manto(A.negroP, TAPA_LAT, s); d.cajas = [[-16, 70, s * 13, 34, 14, 4]]; return d; }
export function aCalcaApache(s) {
  const z = [-33, 60, 3, 78];
  return new Moto().calcomania(rotulo('apache', s, z, (r) => {
    r.letra('Apache', [-16, 69], 6.2, '#eceef0', { fuente: '"Brush Script MT", "Segoe Script", cursive', peso: 'italic 700', ancho: 19, giro: -12 });
    r.linea(realce(), 0.4, [[-26.6, 64.6], [-14, 62.4], [-5, 59.4]]);
  }), TAPA_LAT, s, z);
}
export function aRejillaTapa(s) { // malla de ventilacion, arriba de la tapa lateral
  const d = new Moto(), f = superficie(TAPA_LAT);
  d.manto(A.negroMate, [[0.12, 0.34, 0.6, 0.84].map((u) => { const p = f(u, 0.05); return [p[0], p[1], p[2] + 0.25]; }), [0.2, 0.36, 0.56, 0.74].map((u) => { const p = f(u, 0.24); return [p[0], p[1], p[2] + 0.25]; })], s, { nu: 16, nv: 6, grueso: 0.2 });
  for (let i = 0; i < 9; i++) { const a = f(0.17 + i * 0.075, 0.07), b = f(0.23 + i * 0.062, 0.22); d.tubo(A.gris, [[a[0], a[1], s * (a[2] + 0.35)], [b[0], b[1], s * (b[2] + 0.35)]], 0.14, 4, 6); }
  return d;
}
export function aTapaInferior(s) {
  return new Moto().manto(A.negroMateP, [
    [[-27, 64.6, 13.4], [-23, 62, 14.1], [-20.6, 58, 14.4]],
    [[-29, 60, 13.8], [-25, 57, 14.7], [-21.4, 54.6, 14.9]],
    [[-28, 54.6, 14], [-25, 53, 14.8], [-22, 51.6, 15]]], s, { nu: 14, nv: 12 });
}
const COLA = [
  [[-85, 95.2, 3.6], [-73, 92.6, 8.6], [-58, 87.6, 11.4], [-44, 82.8, 12.4], [-31, 79.4, 11.6]],
  [[-86.6, 92.8, 4.6], [-73, 88.6, 10.6], [-58, 83.4, 13.2], [-44, 78.6, 13.8], [-29, 75.4, 12.8]],
  [[-85, 90.4, 4.2], [-72, 85.4, 9.8], [-58, 79.6, 12.4], [-45, 74.4, 13.2], [-30, 71.4, 13]],
  [[-81, 89, 2.6], [-70, 83, 7.4], [-58, 77, 10.4], [-46, 71.4, 12], [-33, 67.6, 12.4]]];
export function aCola(s) { const d = new Moto().manto(A.cola, COLA, s); d.cajas = [[-58, 82, s * 11, 54, 12, 5]]; return d; }
export function aCalcaCola(s, parte) {
  const z = [-88, 66, -28, 97];
  return new Moto().calcomania(rotulo(`cola-${parte}`, s, z, (r) => {
    if (parte === 'inf') r.poli(acento(), [[-76, 87.4], [-58, 80.4], [-44, 75], [-31, 71.8], [-31, 67], [-46, 71.6], [-58, 77.4]]);
    else { r.letra('RTR', [-74, 90.6], 2.6, clara(), { giro: -18 }); r.letra('200', [-66.4, 88], 2.6, acento(), { giro: -18 }); r.linea(acento(), 0.35, [[-58, 87], [-44, 82], [-34, 79]]); }
  }), COLA, s, z);
}
export function aColaCentral() { // une los dos costados detras del sillin
  return new Moto().piel(A.cola, [[-87.6, 93.4, 6, 1.2, 1.6], [-86, 94, 8, 1.8, 2.4], [-80, 94, 13, 1.8, 2.4], [-73.6, 92.6, 16, 1.4, 2]].map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3.4, 40)));
}
export function aRejillaCola(s) { const d = new Moto(); for (let i = 0; i < 5; i++) d.suave(A.negroMate, [4.6, 0.5, 0.5], [-63 + i * 3.1, 80.7 - i * 1.15, s * (12.4 + i * 0.16)], 0.15, [0, 0, -20]); return d; }
export function aAgarradera() {
  const d = new Moto();
  const m = [[-54, 86.6, 11.8], [-60, 90, 12.6], [-69, 93.6, 11.6], [-78, 96.6, 8.8], [-83, 97.8, 4.6]];
  tubo(d, [...m, [-84, 98, 0], ...[...m].reverse().map(([x, y, z]) => [x, y, -z])], 1.05, A.tapaNegra);
  lados((s) => d.suave(A.tapaNegra, [5, 2.6, 1.2], [-54.6, 86.2, s * 11.6], 0.4).allen([-54.6, 87.4, s * 11.6], '+y', 0.4));
  d.cajas = [[-70, 94, 0, 32, 5, 27]];
  return d;
}
export function aFondoCola() { return new Moto().piel(A.plastico, [[-84, 88.6, 7, 0.4, 0.8], [-72, 83.4, 14, 0.4, 0.8], [-58, 77.6, 19, 0.4, 0.8], [-48, 73.4, 20, 0.4, 0.8]].map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 4, 32))); }
export function aGuantera() { return new Moto().suave(A.plastico, [13, 0.4, 13], [-61, 83.4, 0], 0.2, [0, 0, -20]).suave(A.plastico, [0.4, 4, 13], [-55, 83.4, 0], 0.2, [0, 0, -20]).suave(A.plastico, [0.4, 4, 13], [-67.4, 87.6, 0], 0.2, [0, 0, -20]); }

// ---------- Sillines ----------
const SILLIN = {
  del: [[-49.4, 85.2, 9, 2, 3], [-47.4, 84.6, 16.4, 4.2, 4.6], [-43, 82.6, 20, 4.6, 4.4], [-37, 80.6, 22.6, 3.2, 3.8], [-29, 79.8, 23.6, 2.6, 3.6], [-22, 80.4, 21, 2.8, 3.4], [-15.6, 82, 14, 2.6, 2.6], [-12.6, 82.6, 8, 1, 1.4]],
  tras: [[-74, 92.8, 8, 1.4, 1.4], [-71, 92.2, 15, 2.8, 2], [-63, 90.4, 19.6, 3.6, 2.4], [-55, 88.6, 20.6, 3.5, 2.4], [-48.6, 87.8, 17.6, 2.8, 2], [-45.6, 87.6, 10, 1.3, 1.2]],
};
const seccionesSillin = (cual) => { const f = superficie([SILLIN[cual], SILLIN[cual]]); return Array.from({ length: 25 }, (_, i) => f(i / 24, 0)); };
export function aSillin(cual) {
  const d = new Moto(), S = seccionesSillin(cual);
  d.piel(A.vinilo, S.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3, 48)));
  lados((s) => d.tubo(A.negroMate, S.slice(1, -1).map(([x, y, w, a]) => [x, y + a * 0.7, s * w * 0.452]), 0.13, 90, 6));
  d.cajas = cual === 'del' ? [[-30, 80, 0, 34, 6, 21]] : [[-59, 90.6, 0, 28, 6, 18]];
  return d;
}
export function aBaseSillin(cual) { return new Moto().piel(A.plastico, seccionesSillin(cual).slice(1, -1).map(([x, y, w, , b]) => anillo(x, y - b * 0.95, w * 0.94, 0.4, 0.7, 4, 40))); }
export function aSeguroSillin() { return new Moto().suave(A.zinc, [3, 0.4, 4.4], [0, 0, 0], 0.15).caja(A.zinc, [0.3, 1.8, 3], [1.2, -1, 0]).cil(A.zinc, 0.3, 3.4, [-0.6, -1.4, 0], 'z', 12); }

// ---------- Filtro de aire, canister y radiador ----------
export function aCajaAire() {
  const d = new Moto();
  d.extr(A.plastico, contorno([[-13.4, 69.6], [-12.8, 58], [-15, 53], [-25, 53.4], [-26.4, 58], [-25.4, 70.4]], 1.4), -8, 6.6, 0.5).torno(A.plastico, [[1.9, 0], [2.4, 0], [2.4, 2.4], [1.9, 2.4]], [-14, 61.6, 0], 'x', 30);
  for (let i = 0; i < 3; i++) d.caja(A.plastico, [0.5, 12, 0.4], [-16 - i * 3.2, 61.6, -8.1]);
  return d;
}
export function aTapaAire() {
  const d = new Moto().extr(A.plastico, contorno([[-13.6, 69.2], [-13, 58.4], [-15.2, 53.4], [-24.8, 53.8], [-26, 58.4], [-25.2, 70]], 1.4), 6.8, 9, 0.7);
  for (const [x, y] of [[-14.6, 67.8], [-14.6, 57], [-24.4, 55.6], [-24, 68.4]]) d.allen([x, y, 8.8], '+z', 0.32);
  return d;
}
export function aElementoAire() {
  const d = new Moto();
  d.suave(A.negro, [9.4, 13, 0.8], [0, 0, 0], 0.3).suave(A.negro, [8.4, 12, 0.8], [0, 0, -2.4], 0.3);
  for (let i = 0; i < 18; i++) d.caja(A.beige, [0.15, 11, 2.2], [-3.9 + i * 0.46, 0, -1.2], [0, i % 2 ? 10 : -10, 0]);
  return d;
}
export function aSelloAire(k) { const f = contorno([[-14.4 - k, 68.6 - k], [-13.8 - k, 58.6], [-15.6 - k, 54 + k], [-24.4 + k, 54.4 + k], [-25.4 + k, 58.6], [-24.6 + k, 69.4 - k]], 1.2).getSpacedPoints(60).map((p) => [p.x, p.y, 0]); return new Moto().tubo(A.espuma, f, 0.16, 120, 6); }
export function aBotaAire() { return new Moto().torno(A.hule, [[1.95, 0], [2.6, 0], [2.6, 0.7], [2.3, 0.9], [2.6, 1.3], [2.3, 1.6], [2.4, 2.4], [1.95, 2.4], [1.95, 0]].reverse(), [0, 0, 0], 'x', 32); }
export function aResonador() { return new Moto().suave(A.plastico, [6, 5, 7], [0, 0, 0], 1).cil(A.plastico, 0.9, 1.6, [2.4, -2.8, 0], 'y', 18); }
export function aTuboEntrada() { return new Moto().tubo(A.plastico, [[0, 0, 0], [-1, 2.6, 0], [-3.4, 4.6, 0]], 1.8, 20, 20).cil(A.negroMate, 1.5, 0.3, [-3.6, 4.7, 0], 'x', 20); }
export function aValvulaAire() { return new Moto().cil(A.negro, 2.2, 1.4, [0, 0, 0], 'y', 30).cil(A.zinc, 2.4, 0.4, [0, 0.6, 0], 'y', 30).cil(A.negro, 1.4, 1.4, [0, 1.3, 0], 'y', 24).cil(A.negro, 0.55, 2.4, [2.6, -0.2, 0], 'x', 14).cil(A.negro, 0.55, 2.4, [-2.6, -0.2, 0], 'x', 14).cil(A.negro, 0.35, 1.2, [0, 2.5, 0], 'y', 12); }
export function aConectorAire() { return new Moto().extr(A.zinc, conHuecos(rect(3.4, 1.8, 0.6), hueco(0.4)), 0, 0.3).tubo(A.zinc, [[0, 0, 0.2], [0, 0, 1.4], [0.6, 0.8, 2.4]], 0.5, 16, 14).perno([1.2, 0, 0.3], '+z', 0.26).perno([-1.2, 0, 0.3], '+z', 0.26); }
export function aRadiador() { // enfria el aceite; mira hacia +x
  const d = new Moto(), n = 14;
  for (let i = 0; i < n; i++) d.caja(A.oscuroMetal, [1.6, 0.18, 14.6], [0, -5.6 + i * 0.86, 0]);
  for (let i = 0; i < 6; i++) d.suave(A.aluminio, [1.8, 0.62, 15], [0, -5.2 + i * 2.1, 0], 0.15);
  lados((s) => { d.suave(A.aluminio, [2.4, 13, 1.5], [0, 0, s * 8], 0.4).cil(A.aluminio, 0.75, 1.6, [-1.6, s * 4, s * 8], 'x', 18); });
  for (const s of [-1, 1]) d.suave(A.aluminio, [0.5, 2.4, 1.8], [0, 7, s * 5.4], 0.15);
  return d;
}
export function aProtectorRadiador() { const d = new Moto(); for (let i = 0; i < 9; i++) d.caja(A.negroMate, [0.25, 13.4, 0.25], [1.7, 0, -6.4 + i * 1.6]); for (let i = 0; i < 6; i++) d.caja(A.negroMate, [0.25, 0.25, 15.6], [1.7, -6 + i * 2.4, 0]); return d.suave(A.negroMate, [0.8, 0.6, 17.4], [1.4, 6.7, 0], 0.15).suave(A.negroMate, [0.8, 0.6, 17.4], [1.4, -6.7, 0], 0.15); }
export function aCanister() { const d = new Moto(); d.cil(A.negro, 2.5, 11, [0, 0, 0], 'x', 32).cil(A.negro, 2.7, 0.6, [4.8, 0, 0], 'x', 32).cil(A.negro, 2.7, 0.6, [-4.8, 0, 0], 'x', 32); for (const [y, z] of [[1, 0.8], [-0.4, -1.2]]) d.cil(A.negro, 0.38, 1.6, [6.2, y, z], 'x', 12); return d.cil(A.negro, 0.38, 1.4, [-6, -0.6, 0], 'x', 12); }
export function aCubiertaCanister() { const f = (x) => Array.from({ length: 21 }, (_, i) => [x, ...polar(3.1, rad(-20 + 220 * i / 20))]); return new Moto().piel(A.plastico, [f(-5.4), f(5.4)], { tapas: false, cerrada: false }); }

// ---------- Cubiertas del motor, defensa y guardabarros ----------
const QUILLA = [
  [[-11, 26, 13.4], [2, 25.6, 13.6], [14, 26.4, 13.2], [24, 29.4, 11.4], [31.6, 34.6, 7.4]],
  [[-12, 21.4, 14.2], [2, 20.8, 14.6], [14, 21.4, 14], [24, 24.4, 11.8], [33.4, 30, 6]],
  [[-9, 17.4, 10], [2, 16.6, 10.6], [14, 17, 10.4], [24, 20, 8.6], [32, 26, 4.4]]];
export function aQuilla(s) { // cubierta de abajo del motor
  const filas = QUILLA.map((f) => f.map(([x, y, z], i) => [x, y, z + (s > 0 && i < 4 ? 3.2 : 0)]));  // a la derecha le da la vuelta al escape
  const d = new Moto().manto(A.negroMateP, filas, s);
  d.cajas = [[10, 21, s * 13, 40, 9, 5]];
  return d;
}
export function aCalcaQuilla(s) {
  const z = [-13, 15, 36, 44], filas = QUILLA.map((f) => f.map(([x, y, w], i) => [x, y, w + (s > 0 && i < 4 ? 3.2 : 0)]));
  return new Moto().calcomania(rotulo('quilla', s, z, (r) => { r.poli(realce(), [[-8, 20], [6, 19.2], [18, 21.4], [28, 26.4], [34.4, 32], [32.4, 25], [24, 19], [14, 16.4], [2, 16], [-9, 16.8]]); r.letra('ART', [19.6, 25.4], 2.4, '#e8eaec', { giro: 16 }); }), filas, s, z);
}
export function aQuillaCentral() { return new Moto().piel(A.plastico, [[-9, 17.2, 19], [2, 16.4, 20], [14, 16.8, 20], [25, 20.4, 17], [31, 26, 12]].map(([x, y, w]) => anillo(x, y, w, 0.4, 0.4, 5, 32))); }
export function aDefensa() { // barra que protege el motor si la moto se cae
  const d = new Moto();
  lados((s) => { tubo(d, [[35, 57, s * 5], [34, 56, s * 12], [30, 50, s * 19], [22, 43.4, s * 21.4], [13, 41, s * 18.6], [10, 41, s * 14.8]], 1.15, A.tapaNegra); d.suave(A.tapaNegra, [3.2, 3, 0.8], [35, 57, s * 5], 0.3).perno([35, 57, s * 5.4], lado(s), 0.45); tubo(d, [[10, 41, s * 14.8], [18, 34, s * 7.4], [26, 31, s * 6]], 0.9, A.tapaNegra); });
  d.cajas = [[24, 48, 17, 20, 16, 6], [24, 48, -17, 20, 16, 6]];
  return d;
}
export function aTuboDefensa(s) { const d = new Moto(); return tubo(d, [[27.4, 47.6, s * 20.4], [22, 43.4, s * 21.4], [17.4, 41.8, s * 20.3]], 1.5, A.hule); }
export function aGuardaInterno() { // hoja que protege el amortiguador del lodo
  const d = new Moto(), f = (x, y, w) => [-1, -0.6, 0, 0.6, 1].map((k) => [x + Math.abs(k) ** 3 * 1.4, y, k * w]);
  return d.piel(A.plastico, [f(-36, 70, 7), f(-35.4, 60, 7.4), f(-37.4, 50, 7.4), f(-42, 44, 7)], { tapas: false, cerrada: false });
}
export function aGuardaBrazo() { // guardabarros corto sobre la rueda, sujeto al brazo
  const d = new Moto(), { x, y } = TRAS, f = (g) => [-1, -0.7, -0.3, 0.3, 0.7, 1].map((k) => { const p = polar(33.4 - Math.abs(k) ** 3 * 3.4, rad(g), x, y); return [...p, k * 7.8]; });
  d.piel(A.plastico, Array.from({ length: 13 }, (_, i) => f(12 + i * 5)), { tapas: false, cerrada: false });
  lados((s) => d.extr(A.plastico, contorno([[-38, 36.6], [-34.6, 37.4], [-37.4, 48], [-41, 49]], 0.8), ...orden(s * 7.6, s * 8.2)));
  return d;
}
export function aRotuloChasis() { return new Moto().lamina(rotulo('vin', 1, [0, 0, 6, 3], (r) => { r.poli('#c9cccf', [[0, 0], [6, 0], [6, 3], [0, 3]]); r.letra('TVS', [3, 1.5], 1.8, '#17181a'); }, 60), 4, 2, [0, 0, 0], '+z'); }

// Caballete de taller: sostiene la moto mientras se arma, no es de la moto.
export function aBancoMoto() {
  const d = new Moto();
  d.suave(A.gris, [44, 1.6, 30], [2, 0.8, 0], 0.5).cil(A.gris, 2.6, 15, [2, 9, 0], 'y', 24);
  return d.suave(A.grafito, [10, 1.4, 21], [2, 17.4, 0], 0.4);
}

// ---------- Guardabarros trasero y porta placa ----------
export function aGuardaTrasero() {
  const d = new Moto();
  d.piel(A.plastico, [[-104, 66.4, 5, 0.8], [-101, 70.4, 7, 1.4], [-95.6, 74.4, 8, 1.8], [-88, 79, 9, 2], [-80, 83.2, 11, 1.6], [-70, 83, 12, 0.8]].map(([x, y, w, h]) => anillo(x, y, w, h, h, 3.4, 32)));
  d.cil(A.plastico, 0.95, 16.6, [-91, 73.9, 0], 'z', 16).suave(A.plastico, [4, 5, 5], [-91, 75.4, 0], 0.8);
  d.cajas = [[-92, 75, 0, 28, 12, 10]];
  return d;
}
export function aPortaPlaca() { return new Moto().en([-105.4, 63, 0], [0, 0, -24], (q) => { q.suave(A.plastico, [0.5, 11, 17], [0, 0, 0], 0.2); for (const s of [-1, 1]) q.perno([-0.25, 3.6, s * 6], '-x', 0.36); }); }
export function aReflectivoLateral() { return new Moto().suave(A.micaAmbar, [5, 1.8, 0.5], [0, 0, 0], 0.2); }
