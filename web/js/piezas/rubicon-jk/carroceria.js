// Carroceria de la Rubicon de cuatro puertas y los accesorios que se ven en las fotos.
import * as THREE from 'three';
import { impreso } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, rect, polar } from './../moto/forma.js';
import { Moto, par, lados, redonda, suave, ancho, costado, parrilla, atrasX, cofreW, CASCO, CANTO, cascoV, parabrisas, parabrisasW } from './../jeep/medidas.js';
import { aleta, huecoDe, letras, PASO_D, PASO_T, PLANTA } from './../jeep/carroceria.js';
import { R, LARGO, PORTON, esquinaL, qAtrasL, cascoL, techoL, curva } from './medidas.js';

const TAU = Math.PI * 2, C = R.pintura, I = R.imprimado, T = R.textura;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const disco = (r, [x, y], n = 36) => tira(n, (t) => [x + Math.cos(t * TAU) * r, y + Math.sin(t * TAU) * r]).slice(0, -1);

// ---------- Tina ----------
export const rkZocalo = par(() => { // estribo de la tina, bajo las dos puertas
  const d = new Moto(); d.lamina(C, contorno([[52, 49], [52, 56.4], [-108, 56.4], [-114, 49]], 1), (x, y) => [x, y, ancho(x, y) - 0.4], { canto: 8, paso: 8 }); return d.suave(I, [158, 8, 6], [-27, 54, 69], 1); });
export const rkPilar = par(() => { // pilar entre las dos puertas; arriba de la cintura es un poste angosto con hule
  const d = new Moto(); d.lamina(I, contorno([[-35, 56], [-46, 56], [-46, 117.6], [-35, 117.6]], 1), (x, y) => [x, y, ancho(x, y) - 4], { canto: 6, paso: 8, dentro: [-40, 90, 0] });
  return d.lamina(C, contorno([[-37.6, 56.6], [-42.4, 56.6], [-42.4, 117.6], [-37.6, 117.6]], 0.3), (x, y) => [x, y, ancho(x, y) - 1.6], { canto: 2, paso: 8, dentro: [-40, 90, 0] })
    .lamina(R.negroMate, contorno([[-37, 117.6], [-43.4, 117.6], [-43.4, 170], [-37, 170]], 0.3), (x, y) => [x, y, ancho(x, y) - 1.8], { canto: 2.4, paso: 8, dentro: [-40, 140, 0] }); });
const PASO = [[-120.3, 57], [-124.3, 66], [-142.3, 92.4], [-148.3, 94.6], [-198.3, 94.6], [-205.3, 92.6], [-220.3, 78], [-224.3, 63]];
export const rkCostado = par((izq) => { // panel trasero, detras de la segunda puerta
  const d = new Moto(), z = PORTON, q = (y) => qAtrasL(z, y), f = contorno([[118.4, 117.6], [118.6, 88], [115.2, 72], [108.6, 57], ...PASO.map(([x, y]) => [-x, y]), [q(63), 63], [q(90), 90], [q(117.6), 117.6]], 1);
  if (izq) f.holes.push(huecoDe(disco(7.6, [160 + LARGO, 106], 24), 0.1));
  d.lamina(C, f, esquinaL, { paso: 4.5, canto: 2, dentro: [-160, 85, 0] });
  const borde = (t) => esquinaL(118.4 + (qAtrasL(z, 117) - 118.4) * t, 117.6);
  d.entre(C, tira(30, borde), tira(30, (t) => { const p = borde(t); return [Math.max(p[0], -172 - LARGO), 117.6, Math.min(p[2], 70)]; }), 0);
  return d.piel(I, tira(10, (t) => { const y = 74 + 43 * t, w = ancho(-119, y); return [[-119, y, w - 1], [-119, y, w - 9], [-125, y, w - 9], [-127, y, w - 2]]; })); });

// ---------- Techo rigido ----------
const VENTANA = [[125, cascoV(127)], [123, cascoV(160)], [126, cascoV(163)], [207, cascoV(161.4)], [211, cascoV(158)], [215, cascoV(127)]];
const crecer = (pts, k) => { const c = pts.reduce((a, p) => [a[0] + p[0] / pts.length, a[1] + p[1] / pts.length], [0, 0]); return pts.map(([x, y]) => [x + Math.sign(x - c[0]) * k, y + Math.sign(y - c[1]) * k]); };
export function rkTechoRigido() { // cubre de los asientos delanteros al porton; pasa sobre las puertas traseras
  const media = () => { const d = new Moto(), Q = (z) => qAtrasL(z, 172), f = contorno([[39, CASCO - 0.4], [39, CASCO + CANTO], [Q(-1.4), CASCO + CANTO], [Q(-1.4), CASCO + 2], [Q(48), CASCO - 1], [Q(51), CASCO - 5], [qAtrasL(PORTON - 4.4, 140), 22], [qAtrasL(PORTON - 3, 119), -0.7], [119, -0.7], [118.4, CASCO - 0.4]], 0.4);
    f.holes.push(huecoDe(VENTANA, 5)); d.lamina(T, f, cascoL, { paso: 4, canto: 2.4, dentro: [-140, 130, 0] });
    const g = tira(56, (t) => cascoL(39 + (Q(0) - 39) * t, CASCO + CANTO));
    d.piel(T, g.map((p) => tira(8, (u) => { const z = p[2] * (1 - u), x = p[0], b = techoL(Math.max(x, -172 - LARGO), z)[1], k = Math.min(1, u * 3); return [x, p[1] * (1 - k) + b * k, z]; }).reverse()), { tapas: false, cerrada: false });
    d.tubo(T, tira(20, (t) => { const p = cascoL(39 + 78 * t, CASCO + 1); return [p[0], p[1], p[2] + 0.5]; }), 0.8, 60, 8); return d; };   // canal sobre la puerta trasera
  return media().unir(media().espejo(), new THREE.Matrix4()); }
export const rkVentana = par(() => { const a = contorno(crecer(VENTANA, 1.8), 6.4); a.holes.push(huecoDe(crecer(VENTANA, 0.4), 5.4));
  return new Moto().lamina(R.vidrioOsc, contorno(crecer(VENTANA, 1.4), 6), cascoL, { paso: 8, canto: 0.4, alza: 0.3, dentro: [-140, 130, 0] }).lamina(R.hule, a, cascoL, { paso: 6, canto: 0.6, alza: 0.4, dentro: [-140, 130, 0] }); });
export const rkBisagraLuneta = () => { // hoja en forma de escudo, a la vista
  const d = new Moto(); return d.suave(T, [6, 1, 11], [2.4, 1.6, 0], 0.4).en([-3.4, -3.4, 0], [0, -90, -8], (q) => q.extr(R.negroBrillante, contorno([[-3.4, 4], [3.4, 4], [3.4, -2], [1.6, -5.4], [-1.6, -5.4], [-3.4, -2]], 0.6), 0, 0.9, 0.2)).cil(R.negroBrillante, 0.9, 8, [-3, 1, 0], 'z', 20).perno([-4.4, -1.4, 1.6], '-x', 0.45).perno([-4.4, -1.4, -1.6], '-x', 0.45); };

// ---------- Puertas ----------
const PUERTA = [[-41.4, 57.6], [-41.4, 117.6], [-41.8, 168], [-44, 170.6], [-112.6, 170.6], [-116, 167.6], [-117.6, 117.6], [-117.8, 88], [-114.4, 72], [-107.6, 57.6]];
const VIDRIO = [[-46.4, 121.4], [-46.4, 163.4], [-48.4, 165.4], [-109, 165.4], [-111, 163.4], [-112.4, 121.4]];
const zP = (x, y, m = 0) => [x, y, ancho(x, y) + 0.3 - m], DP = [-80, 100, 0];
export const rkPuertaTras = par(() => {
  const f = contorno(PUERTA, 2.2); f.holes.push(huecoDe(VIDRIO, 2.4)); const d = new Moto().lamina(C, f, (x, y) => zP(x, y), { paso: 4, canto: 3.4, dentro: DP });
  const g = contorno([[-42.4, 58.6], [-42.4, 117], [-116.6, 117], [-116.8, 88], [-113.6, 73], [-107, 58.6]], 2); g.holes.push(huecoDe([[-52, 68], [-52, 104], [-84, 104], [-84, 68]], 5), huecoDe([[-92, 82], [-92, 104], [-108, 104], [-108, 88]], 4));
  return d.lamina(I, g, (x, y) => zP(x, y, 7), { paso: 9, canto: 0.6, dentro: DP }).entre(I, tira(8, (t) => zP(-108 + 66 * t, 57.8, 0.4)), tira(8, (t) => zP(-108 + 66 * t, 57.8, 7)), 0); });
const PUERTA_D = [[50.6, 57.6], [50.6, 117.6], [47.4, 122], [19.6, 166.4], [16, 170.4], [-34, 170.6], [-37.4, 167.6], [-38.4, 117.6], [-38.4, 57.6]];
const VIDRIO_D = [[43.6, 121.4], [16.6, 163.6], [14.4, 165.4], [-31, 165.4], [-33, 163.4], [-33.6, 121.4]];
export const rkPuertaDel = par(() => { // borde trasero recto hasta el estribo
  const DD = [6, 100, 0], f = contorno(PUERTA_D, 2.6); f.holes.push(huecoDe(VIDRIO_D, 2.4)); const d = new Moto().lamina(C, f, (x, y) => zP(x, y), { paso: 4, canto: 3.4, dentro: DD });
  const g = contorno([[49.4, 58.6], [49.4, 117], [-37, 117], [-37, 58.6]], 2); g.holes.push(huecoDe([[34, 68], [34, 104], [-4, 104], [-4, 68]], 5), huecoDe([[-10, 72], [-10, 100], [-29, 100], [-29, 72]], 4));
  return d.lamina(I, g, (x, y) => zP(x, y, 7), { paso: 9, canto: 0.6, dentro: DD }).entre(I, tira(8, (t) => zP(-37 + 86 * t, 57.8, 0.4)), tira(8, (t) => zP(-37 + 86 * t, 57.8, 7)), 0); });
export const rkCubreBisagra = par(() => { // bloque negro que tapa las dos hojas de la bisagra
  const d = new Moto(), z = ancho(51, 90) + 2.6; d.suave(T, [17, 8, 2.6], [52.9, 0, z], 0.9).suave(R.negroBrillante, [12, 4.4, 0.5], [52.9, 0, z + 1.3], 0.2);
  for (let i = 0; i < 5; i++) d.suave(T, [1.1, 2.6, 0.4], [49.5 + i * 1.7, 0, z + 1.6], 0.15); return d; });
const DIVISOR = -97;                               // separa el vidrio que baja del fijo
export const rkVidrioTras = par((fijo) => new Moto().lamina(R.vidrioOsc, contorno(fijo ? [[DIVISOR - 0.6, 119], [DIVISOR - 0.6, 166.2], [-109, 166.2], [-111.8, 163.6], [-113, 119]] : [[-45.8, 119], [-45.8, 164], [-48, 166.2], [DIVISOR + 0.6, 166.2], [DIVISOR + 0.6, 119]], 1), (x, y) => zP(x, y, 2.2), { paso: 9, canto: 0.4, dentro: DP }));
export const rkBurleteTras = par((donde) => { // 0: contorno; 1: exterior del vidrio; 2: canal; 3: divisor
  const d = new Moto();
  if (donde === 1) return d.piel(R.hule, tira(10, (t) => { const [x, y, z] = zP(-113 + 67.6 * t, 119.4, -0.7); return [[x, y - 1.1, z - 1], [x, y - 1.1, z], [x, y + 1.1, z], [x, y + 1.1, z - 1]]; }));
  if (donde === 3) return d.piel(R.negroMate, tira(8, (t) => { const [x, y, z] = zP(DIVISOR, 119 + 47 * t, 1.6); return [[x - 1.3, y, z - 1.4], [x - 1.3, y, z], [x + 1.3, y, z], [x + 1.3, y, z - 1.4]]; }));
  const c = contorno(donde ? VIDRIO : PUERTA.map(([x, y]) => [x + (x > -80 ? -1.6 : 1.6), y + (y < 60 ? 1.6 : y > 160 ? -1.6 : 0)]), 2).getPoints(6).map((p) => new THREE.Vector3(...zP(p.x, p.y, donde ? 2.4 : 4.4)));
  return d.geo(R.hule, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(c.slice(0, -1), true, 'centripetal'), 160, donde ? 0.7 : 0.85, 7, true)); });
export const rkForroTras = par(() => { const d = new Moto(), g = (x, y) => [x, y, ancho(x, y) - 7.4];
  d.lamina(R.interior, contorno([[-44, 60], [-44, 116.6], [-115, 116.6], [-115, 89], [-111, 74], [-104, 60]], 4), g, { paso: 7, canto: -1.6, dentro: [-80, 90, 200] }); const z = ancho(-80, 94) - 7.4;
  d.suave(R.interiorOscuro, [44, 5, 6.4], [-76, 93, z - 3], 2).suave(R.tela, [28, 1.6, 6], [-80, 95.6, z - 3], 0.7).suave(R.negroMate, [34, 12, 1], [-70, 72, z + 0.2], 1); for (let i = 0; i < 7; i++) d.caja(R.negro, [0.3, 10, 0.3], [-84 + i * 4.6, 72, z - 0.5]); return d; });
export const rkManija = par((x) => { const d = new Moto(), z = ancho(x, 108); return d.torno(T, [[4.6, 0], [4.4, 0.5], [3, 0.2], [0, -0.2]], [x - 2, 108, z + 0.4], 'z', 32).suave(R.negroBrillante, [16, 3, 1.8], [x + 1, 108.6, z + 2.6], 0.8).suave(R.negroBrillante, [3, 3.6, 3], [x - 5.6, 108.6, z + 1.2], 0.6).cil(R.negroBrillante, 1.7, 2.6, [x + 7.6, 108.6, z + 1.8], 'z', 24).cil(R.acero, 0.7, 0.2, [x + 7.6, 108.6, z + 3.2], 'z', 16); });
export const rkMoldura = par(() => { const d = new Moto(); return d.piel(T, tira(20, (t) => { const x = -32 + 74 * t, p = zP(x, 82), k = Math.min(1, Math.min(t, 1 - t) * 20) * 0.6 + 0.4; return [[x, 80, p[2] - 0.4], [x, 80.4, p[2] + 1.3 * k], [x, 83.6, p[2] + 1.3 * k], [x, 84, p[2] - 0.4]]; })); });

// ---------- Parrilla de aspecto agresivo ----------
const BOCA = [[-44, 66.6], [44, 66.6], [28, 91], [-28, 91]], FARO = [44.4, 92], VUELTA = [51.4, 75.6], DF = [100, 85, 0];
const alto = (z) => 107.4 - 2.8 * (z / 56) ** 2, topeBoca = (z) => Math.min(91, 66.6 + (44 - Math.abs(z)) * 24.4 / 16);
export function rkParrilla() {
  const d = new Moto(), arriba = [44, 30, 15, 0, -15, -30, -44].map((z) => [z, alto(z)]);
  const f = contorno([[-57, 62], [57, 62], [59.4, 74], [59.6, 96], [55, 103.4], ...arriba, [-55, 103.4], [-59.6, 96], [-59.4, 74]], 3);
  f.holes.push(huecoDe(BOCA, 2)); lados((s) => f.holes.push(huecoDe(disco(10.4, [s * FARO[0], FARO[1]]), 0.1), huecoDe(disco(5, [s * VUELTA[0], VUELTA[1]], 28), 0.1)));
  d.lamina(T, f, parrilla, { paso: 3.4, canto: 3.4, dentro: DF });
  lados((s) => d.entre(T, tira(12, (t) => parrilla(s * 59.5, 63 + 37 * t)), tira(12, (t) => [166, 63 + 37 * t, s * 60.6]), 0.3));
  // Marco de la boca, ceja sobre los faros y parpados que bajan hacia el centro
  const m = contorno([[-49, 64], [49, 64], [30.4, 93], [-30.4, 93]], 2.4); m.holes.push(huecoDe(BOCA, 2)); d.lamina(T, m, parrilla, { paso: 5, canto: 2.4, alza: 2, dentro: DF });
  d.lamina(T, contorno([[-56, 104.2], [-43, 103.4], [-34, 100.8], [-27, 97.8], [27, 97.8], [34, 100.8], [43, 103.4], [56, 104.2], [44, 105.2], [30, 106.2], [15, 106.8], [0, 107], [-15, 106.8], [-30, 106.2], [-44, 105.2]], 0.6), (z, y) => { const p = parrilla(z, y); p[0] += 4 * suave((106.8 - y) / 6); return p; }, { paso: 3, canto: 5, alza: 0.4, dentro: DF });
  const q = new Moto().lamina(T, contorno([[55, 103.4], [30, 98.4], [28.4, 95.6], [29.4, 91.6], [32.6, 93.6], [36, 100.2], [43.6, 103]], 0.5), (z, y) => { const p = parrilla(z, y); p[0] += 2.6 * suave((48 - Math.abs(z)) / 16); return p; }, { paso: 3, canto: 3, alza: 0.5, dentro: DF });
  d.unir(q, new THREE.Matrix4()).unir(q.espejo(), new THREE.Matrix4());
  return d; }
export function rkLamas() { // doce laminas verticales con quiebre
  const d = new Moto(); for (let i = 0; i < 12; i++) { const z = -38.5 + i * 7, y1 = topeBoca(Math.abs(z) + 1) + 0.6, y0 = 66;
    d.piel(T, tira(8, (t) => { const y = y0 + (y1 - y0) * t, x = parrilla(z, y)[0] + (t < 0.72 ? -1.6 + 3.6 * t / 0.72 : 2 - 5 * (t - 0.72) / 0.28); return [[x - 5, y, z - 1.3], [x, y, z - 1.3], [x, y, z + 0.9], [x - 5, y, z + 0.9]]; })); }
  return d.suave(T, [3, 1.6, 84], [174, 66, 0], 0.4); }
export function rkMalla() { // malla cerrada: detras casi no se ve el radiador
  const d = new Moto(), M = R.negroMate; for (let y = 66.8; y < 91; y += 1.3) d.caja(M, [0.5, 0.8, 2 * (44 - (y - 66.6) * 0.656)], [172.8, y, 0]);
  for (let z = -43; z <= 43; z += 1.8) { const y = topeBoca(z); d.caja(M, [0.5, y - 66.6, 0.9], [172.6, (y + 66.6) / 2, z]); } return d; }
export const rkFaro = (parte) => { // 0: cuerpo con proyectores LED; 1: lente; 2: aro de luz diurna. Mira hacia +x
  const d = redonda(), r = 9.5; if (parte === 1) return d.tornoSuave(R.lente, [[r, 0], [r * 0.86, 1.3], [r * 0.5, 2], [0, 2.2]], [0, 0, 0], 'x', 52);
  if (parte === 2) return d.torno(R.aroLed, [[r - 0.1, 0], [r - 0.5, 0.9], [r - 1.7, 0.9], [r - 1.9, 0]], [0, 0, 0], 'x', 60).torno(R.negroBrillante, [[r + 0.9, -0.6], [r + 0.8, 0.5], [r - 0.1, 0.9], [r - 0.2, 0]], [0, 0, 0], 'x', 56);
  d.torno(R.negro, [[r + 0.2, -0.3], [r, -3.4], [r * 0.7, -7], [0, -7.4]], [0, 0, 0], 'x', 44).cil(R.negroMate, r - 0.4, 0.4, [-2.4, 0, 0], 'x', 44);
  for (const y of [-4.4, 4.4]) for (const z of [-2.5, 2.5]) d.torno(R.oscuroMetal, [[2.2, -0.2], [2, -1.6], [0.9, -2.2]], [0, y, z], 'x', 24).geo(R.reflector, new THREE.SphereGeometry(1.4, 20, 12), [-1.4, y, z]);
  lados((s) => { d.torno(R.oscuroMetal, [[2.4, -0.2], [2.1, -1.8], [1, -2.3]], [0, 0, s * 5.2], 'x', 24).geo(R.reflector, new THREE.SphereGeometry(1.5, 20, 12), [-1.4, 0, s * 5.2]); });
  d.suave(R.cromo, [0.6, 0.5, 14], [-1, 0, 0], 0.2); for (let i = 0; i < 9; i++) d.caja(R.oscuroMetal, [3.4, 0.4, 9], [-8.6, -3.6 + i * 0.9, 0]); return d; };
export const rkLuzAmbar = () => new Moto().suave(R.negro, [1, 2.2, 5], [0, 0, 0], 0.5).suave(R.ambarLed, [1, 1.5, 4], [0.6, 0, 0], 0.5);

// ---------- Aletas y placas ----------
export const rkAletaTras = par(() => aleta(PASO_T.map(([x, y], i) => [x + (i < 4 ? 1 : -1) * 0.6, y + 0.8]), (x, y) => ancho(x, y) - 0.4, T, new Moto(), 95, () => 8.6));
export const rkAletaDel = par(() => aleta(PASO_D, (x, y) => (x > 98 ? cofreW(x) + 1 : ancho(x, y) - 0.4), T, new Moto(), 94.6, (t) => 6.4 + 5 * suave((0.42 - t) / 0.3)));
export const rkPlacaCubierta = par(() => { // lamina con diamantes sobre la esquina del cofre y el parabrisas
  const d = new Moto(), M = R.negroBrillante, w = (x) => ancho(x, 110), sec = (x) => [[118, w(x) - 21], [117.5, w(x) - 12], [116.6, w(x) - 4], [114.4, w(x) - 0.2], [111, w(x) + 0.5], [104, w(x) + 0.5]].map(([y, z]) => [x, y + 0.5, z]);
  d.piel(M, tira(10, (t) => sec(66.6 + 15.8 * t)), { tapas: false, cerrada: false });
  for (let i = 0; i < 5; i++) for (let j = 0; j < 6; j++) { const x = 68.4 + i * 3.1, k = (i + j) % 2 ? 38 : -38; if (j < 3) d.suave(M, [2.4, 0.3, 0.7], [x, 118.5 - j * 0.32, w(x) - 19 + j * 5], 0.12, [0, k, 0]); else d.suave(M, [2.4, 0.7, 0.3], [x, 112.4 - (j - 3) * 3.1, w(x) + 0.6], 0.12, [0, 0, k]); }
  for (const x of [67.8, 81.2]) d.perno([x, 106, w(x) + 0.5], '+z', 0.4, R.negroBrillante); return d; });

// ---------- Snorkel ----------
const ducto = (d, m, nodos, tapas = true) => { // seccion redondeada que sigue los nodos [x, y, z, medio ancho, medio alto]
  const n = nodos.length * 8, e = [0, 1, 2, 3, 4].map((k) => curva(nodos.map((p, i) => [i, p[k]]))), P = tira(n, (t) => e.map((f) => f(t * (nodos.length - 1))));
  return d.piel(m, P.map((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(n, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [-(b[1] - a[1]) / l, (b[0] - a[0]) / l];
    return tira(27, (t) => { const c = Math.cos(t * TAU * 27 / 28), s = Math.sin(t * TAU * 27 / 28), g = (v) => Math.sign(v) * Math.abs(v) ** 0.55, w = g(c) * p[3], h = g(s) * p[4]; return [p[0] + u[0] * h, p[1] + u[1] * h, p[2] + w]; }); }), { tapas }); };
export function rkSnorkel(parte) { // 0: cuerpo sobre el guardabarros; 1: tubo del pilar; 2: cabeza; 3: rejilla
  const d = new Moto();
  if (!parte) { ducto(d, T, [[147, 107, 68.6, 2.6, 3], [143, 107.6, 70, 4.6, 5.6], [132, 109, 72.4, 5.6, 7], [116, 110.4, 75.4, 6, 7.4], [98, 111.6, 79, 6.2, 7.4], [84, 113, 82, 6.2, 7.2], [73, 118, 83.4, 6, 7], [66, 127, 83, 5.6, 6.4]]);
    return d.piel(R.negroMate, tira(16, (t) => { const x = 138 - 42 * t, z = 78 + 7 * t; return [[x, 108, z - 0.6], [x, 108.6, z + 0.3], [x, 110.6, z + 0.3], [x, 111.2, z - 0.6]]; })); }
  if (parte === 1) { ducto(d, T, [[66.6, 126, 83, 5.4, 6.2], [59, 138, 81, 5, 5.6], [47, 156, 78.4, 4.8, 5.2], [37.6, 171, 76.4, 4.8, 5.2], [33, 182, 75.4, 5, 5.4], [32, 190, 75, 5, 5.4]]); return d.torno(R.negroMate, [[5.8, 187], [6.1, 187.4], [6.1, 189.4], [5.8, 189.8]], [32, 0, 75], 'y', 30); }
  if (parte === 2) return d.cil(T, 5.7, 5, [32, 191.6, 75], 'y', 30).piel(T, [[24, 0.02], [24.3, 0.5], [26, 0.82], [30, 0.97], [36, 1], [42.6, 1.06], [43.4, 1.02], [43, 0.88], [38, 0.84]].map(([x, k]) => tira(27, (t) => { const a = t * TAU * 27 / 28, g = (v) => Math.sign(v) * Math.abs(v) ** 0.5; return [x + g(Math.sin(a)) * (x > 40 ? -1.6 : 0), 199.6 + g(Math.sin(a)) * 7 * k, 75 + g(Math.cos(a)) * 7.8 * k]; })), { tapas: false });
  for (let i = -2; i <= 2; i++) d.caja(R.negroMate, [0.8, 0.6, 13], [40.4 - i * 0.6, 199.6 + i * 2.3, 75]); for (let i = -4; i <= 4; i++) d.caja(R.negroMate, [0.8, 12, 0.6], [40, 199.6, 75 + i * 1.5], [0, 0, 14]); return d; }
export const rkSoporteSnorkel = () => { const d = new Moto(); return d.piel(R.negroBrillante, [[[34, 164, 66], [38, 164, 66], [38, 165, 66], [34, 165, 66]], [[38, 166, 72], [42, 166, 72], [42, 167, 72], [38, 167, 72]]]).suave(R.negroBrillante, [8, 6, 0.8], [35, 164, 67.4], 0.3, [0, 0, -57]).perno([33.6, 166, 67.8], '+z', 0.45).perno([36.4, 162, 67.8], '+z', 0.45); };
export const rkSoporteLuz = par(() => { // soporte vacio para faro auxiliar, a lo largo de la esquina del parabrisas
  const d = new Moto(), M = R.negroBrillante, en = (v, a = 0, b = 0) => { const p = parabrisas(parabrisasW(v), v); return [p[0] + a, p[1] + a * 0.55, parabrisasW(v) + 2.8 + b]; };
  d.piel(M, tira(8, (t) => { const v = 34 + 29 * t; return [en(v, -3), en(v, 1), en(v, 1, 0.7), en(v, -3, 0.7)]; })).tubo(M, [en(61, 0.6), en(59, 6, -2), en(53, 7.4, -3), en(46, 3, -1.6), en(45, 0.6)], 0.8, 40, 10);
  for (const v of [37, 48, 60]) d.perno(en(v, -1.4, 0.7), '+z', 0.45, M); return d; });

// ---------- Defensas ----------
const ventana = (a, x0, x1, k = 2) => suave((a - x0) / k) * suave((x1 - a) / k);
export function rkDefensa() { // centro hundido, dos cajones con gancho y puntas hacia atras
  const d = new Moto(), sec = (z) => { const a = Math.abs(z), g = ventana(a, 29, 49), c = suave((30 - a) / 2), x = PLANTA(a) + 1 + 3 * g - 1.4 * c, k = suave((a - 60) / 28), y1 = 65 + 2.6 * g - 1.6 * c - 1.4 * k, y0 = 45 - 0.6 * g + 1.4 * c + 5.4 * k;
    return [[x - 13, y1 - 0.2, z], [x - 5, y1, z], [x - 2, y1 - 1.4, z], [x - 0.4, y1 - 4.4, z], [x, 56, z], [x - 0.3, y0 + 4, z], [x - 1.8, y0 + 1, z], [x - 5, y0, z], [x - 13, y0 + 0.6, z]]; };
  d.piel(T, tira(180, (t) => sec(-90 + 180 * t))); lados((s) => { const x = PLANTA(23) - 0.2; d.torno(T, [[7, -1], [6.8, 1.2], [6, 1.8], [5.4, 1], [5.2, -2]], [x, 55.4, s * 23], 'x', 36); });
  for (let i = 0; i < 9; i++) d.suave(R.negroMate, [7, 0.7, 2], [178.6, 65.2, -24 + i * 6], 0.2); return d; }
export function rkDefensaTras() { // ancha, con un cajon en cada extremo
  const d = new Moto(), P = curva([[0, -199], [60, -198.6], [76, -196], [87, -188]]), sec = (z) => { const a = Math.abs(z), g = ventana(a, 50, 66), e = suave((a - 50) / 2), x = P(a) - 2.4 * g, k = suave((a - 70) / 18), y1 = 63.6 + 1.6 * e, y0 = 46.6 - 2 * g + 3 * k;
    return [[x + 14, y1, z], [x + 4, y1, z], [x + 1.4, y1 - 1.4, z], [x, y1 - 4, z], [x, y0 + 3.4, z], [x + 1.4, y0 + 1, z], [x + 4.4, y0, z], [x + 12, y0 + 0.4, z]]; };
  return d.piel(T, tira(180, (t) => sec(-88 + 176 * t))); }
export const rkEnganche = () => { const d = new Moto(), M = R.negroBrillante; d.suave(M, [6, 6, 76], [6, 3, 0], 0.6);
  const s = rect(7, 7, 0.6); s.holes.push(huecoDe([[-2.6, -2.6], [2.6, -2.6], [2.6, 2.6], [-2.6, 2.6]], 0.4)); d.en([0, 0, 0], [0, -90, 0], (q) => q.extr(M, s, -9, 10, 0.2)); lados((k) => d.suave(M, [10, 1.2, 8], [6, 6.4, k * 34], 0.3).piel(M, [[[-2, -2, k * 5], [6, -2, k * 5], [6, -2, k * 6], [-2, -2, k * 6]], [[-4, -2, k * 11], [2, -2, k * 11], [2, -2, k * 13], [-4, -2, k * 13]]].map((a) => a.map(([x, y, z], i) => [x, y + (i > 1 ? 1 : 0), z])))); return d; };
export const rkPlaca = (atras) => { // placa inventada, con porta placa negro
  const d = new Moto(); return d.en([0, 0, 0], [0, atras ? -90 : 90, 0], (q) => { q.extr(R.negroBrillante, rect(33.4, 18.6, 1.6), -0.8, 0, 0.2).extr(R.gris, rect(30.4, 15.2, 1), 0, 0.3, 0.05); q.extr(R.blanco, rect(29.4, 14.2, 0.8), 0.2, 0.36, 0.02).geo(letras('rubicon-placa', 'THINGS3D', 46, '#22262b', 28, 9), new THREE.PlaneGeometry(28, 9), [0, -0.4, 0.42]); lados((s) => q.cil(R.zinc, 0.6, 0.5, [s * 10, 6, 0.5], 'z', 14)); }); };

// ---------- Estribos, porton y faroles ----------
export const rkEstribo = par(() => { // tubo largo con dos escalones colgantes
  const d = new Moto(), M = T; d.tubo(M, [[68, 47, 74], [64, 46.4, 80], [58, 46.2, 82.4], [0, 46, 82.6], [-70, 46, 82.6], [-108, 46.2, 82.4], [-114, 46.4, 80], [-118, 47, 74]], 2.7, 120, 18);
  for (const x of [22, -76]) { d.tubo(M, [[x + 27, 46, 83], [x + 24, 41, 90], [x + 21, 36.4, 97], [x + 17, 35.6, 98.4], [x, 35.6, 98.6], [x - 17, 35.6, 98.4], [x - 21, 36.4, 97], [x - 24, 41, 90], [x - 27, 46, 83]], 2.1, 90, 16).tubo(M, [[x + 21, 37, 87], [x, 37, 87], [x - 21, 37, 87]], 1.5, 20, 12);
    lados((s) => d.tubo(M, [[x + s * 20, 46, 82.6], [x + s * 21, 41, 84.4], [x + s * 21, 37, 87]], 1.5, 14, 12)); d.suave(R.negroMate, [40, 1, 11], [x, 36.8, 92.6], 0.3); for (let i = 0; i < 12; i++) for (let j = 0; j < 4; j++) d.suave(T, [2.2, 0.5, 0.7], [x - 18 + i * 3.3, 37.5, 88.8 + j * 2.6], 0.15, [0, (i + j) % 2 ? 40 : -40, 0]); }
  for (const x of [44, 10, -24 - LARGO]) d.tubo(M, [[x, 48, 46], [x, 47, 66], [x, 46, 82]], 1.5, 20, 12).suave(M, [8, 8, 1], [x, 48, 46.6], 0.3); return d; });
export const rkBisagraPorton = (mitad) => { const d = new Moto(), x = atrasX(90) - 1.4, M = R.negroBrillante; // la hoja movil llega hasta la llanta de repuesto
  if (!mitad) return d.suave(M, [1.4, 7.8, 4.2], [x + 0.2, 0, 60.4], 0.4).cil(M, 1.4, 3.4, [x - 0.8, -2.2, 58], 'y', 22).perno([x - 0.4, 2.4, 60.8], '-x', 0.5).perno([x - 0.4, -2.4, 60.8], '-x', 0.5);
  return d.suave(M, [2, 7, 34], [x - 0.6, 0, 40], 0.5).suave(T, [0.8, 3.6, 20], [x - 1.6, 0, 38.4], 0.3).cil(M, 1.4, 3.4, [x - 0.8, 1.6, 58], 'y', 22).cil(R.acero, 0.5, 8, [x - 0.8, 0, 58], 'y', 14).perno([x - 1.6, 0, 52.4], '-x', 0.5); };
export const rkProtectorFarol = par(() => { // placa negra con una estrella calada, sobre el farol
  const d = new Moto(), s = rect(16.4, 29.4, 1.6), cy = 5.4, r = 5.5;
  const estrella = Array.from({ length: 10 }, (_, i) => polar(i % 2 ? r * 0.4 : r * 0.86, Math.PI / 2 + i * TAU / 10, 0, cy)); s.holes.push(huecoDe(estrella, 0.05));
  for (let i = 0; i < 5; i++) { const a = Math.PI / 2 + i * TAU / 5 + 0.2, b = a + TAU / 5 - 0.4; s.holes.push(huecoDe([...tira(8, (t) => polar(r * 1.08, a + (b - a) * t, 0, cy)), ...tira(8, (t) => polar(r * 0.86, b + (a - b) * t, 0, cy))], 0.02)); }
  s.holes.push(huecoDe([[-5.6, -11.4], [5.6, -11.4], [5.6, -4.8], [-5.6, -4.8]], 0.8));
  return d.en([atrasX(97) - 7.1 - LARGO, 97, 69.4], [0, -90, 0], (q) => { q.extr(R.negroMate, s, 0, 0.8, 0.12, 6); lados((a) => lados((b) => q.cil(R.acero, 0.6, 0.5, [a * 7, b * 13.4, 0.9], 'z', 14))); }); });
export const rkBandera = () => { const m = impreso('rubicon-bandera', 192, 110, (c) => { c.fillStyle = '#4b4d52'; c.fillRect(0, 0, 192, 110); c.fillStyle = '#17181a'; for (let i = 0; i < 7; i++) c.fillRect(0, i * 17, 192, 9); c.fillRect(0, 0, 80, 60); c.fillStyle = '#6b6e73'; for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) c.fillRect(8 + i * 15, 6 + j * 14, 5, 5); }); return new Moto().en([0, 0, 0], [0, -90, 0], (q) => q.geo(m, new THREE.PlaneGeometry(13, 7.4), [0, 0, 0.1]).extr(R.negroMate, rect(13.4, 7.8, 0.4), -0.1, 0.04)); };
