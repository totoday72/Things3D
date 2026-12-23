// Carroceria del Jeep Wrangler Sahara 2016: tina, frente, puertas, techo rigido, vidrios y defensas.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, rect, polar } from './../moto/forma.js';
import { J, Moto, par, lados, redonda, curva, suave, EJE, CINTURA, ancho, costado, esquina, qAtras, atrasX, dobla, techo, techoS, parabrisas, parabrisasW, ALTO_PB,
  cofre, cofreS, cofreW, parrilla, pisoY, casco, cascoV, CASCO, CANTO } from './medidas.js';

const TAU = Math.PI * 2, C = J.pintura, I = J.imprimado;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const mezcla = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
export const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(10).reverse());
const fina = (pts, n = 60) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());
const franja = (d, m, pts, g, h) => d.piel(m, pts.map(([x, y, z]) => [[x, y - h / 2, z - g], [x, y - h / 2, z], [x, y + h / 2, z], [x, y + h / 2, z - g]])); // moldura sobre el costado

// ---------- Tina ----------
const CASA = { x0: -74, x1: -168, y: 92, z: 53 };   // paso de rueda trasero
export function jpPiso(tras) {
  const d = new Moto(), [x0, x1] = tras ? [-58, -180] : [81, -58], w = tras ? 54 : 70, n = tras ? 20 : 34;
  const alto = (x, z) => pisoY(x, z) + (Math.sin(z * 0.6) > 0.5 && Math.abs(z) > 24 && x < 60 ? 0.6 : 0);
  d.piel(I, tira(n, (t) => tira(70, (u) => { const x = x0 + (x1 - x0) * t, z = -w + 2 * w * u; return [x, alto(x, z), z]; })), { tapas: false, cerrada: false });
  if (tras) { d.caja(I, [3, 10, 108], [-59, 64.6, 0]); for (const x of [-92, -150]) d.suave(I, [8, 3, 104], [x, 67, 0], 0.6); lados((s) => d.caja(I, [16, 1.6, 14], [-64, 60, s * 61])); }
  else for (const x of [48, 8, -40]) d.suave(I, [8, 3.4, 130], [x, 57.6, 0], 0.6);
  return Object.assign(d, { cajas: [[(x0 + x1) / 2, tras ? 68 : 60, 0, Math.abs(x1 - x0), 3, w * 2]] });
}
export function jpCortafuego() { // pared entre el motor y la cabina
  const d = new Moto(), s = conHuecos(contorno([[-70, 71], [70, 71], [71, 114], [-71, 114]], 3), hueco(3.6, -42, 95), hueco(2, -56, 84), hueco(2.6, -36.4, 97), hueco(4, 26, 98), hueco(4, 40, 86));
  d.en([80, 0, 0], [0, -90, 0], (q) => q.extr(I, s, -0.5, 0.5, 0.2)); for (const y of [80, 108]) d.suave(I, [1.4, 2.4, 128], [81, y, 0], 0.5);
  return d.suave(J.aislante, [1.6, 26, 60], [81.6, 94, 6], 0.6);
}
export function jpCubretablero() { // chapa bajo el parabrisas con la rejilla negra
  const d = new Moto(), z = (t) => -72.4 + 144.8 * t, base = (t) => { const p = parabrisas(z(t) * 0.97, 0); return [p[0] + 1.6, 117.4 - 0.8 * Math.abs(2 * t - 1) ** 3, z(t)]; };
  d.entre(C, tira(30, base), tira(30, (t) => [82.6, 117.2 - 3.4 * Math.abs(2 * t - 1) ** 4, z(t) * 0.995]), 0.3).entre(I, tira(30, (t) => [82.6, 117.2 - 3.4 * Math.abs(2 * t - 1) ** 4, z(t) * 0.995]), tira(30, (t) => [82.6, 112, z(t) * 0.99]), 0);
  d.piel(J.textura, tira(16, (t) => { const q = -58 + 116 * t, x = parabrisas(q, 0)[0]; return [[x + 3, 117.2, q], [81, 116.8, q], [80.6, 118, q], [x + 3.4, 118.4, q]]; }));
  for (let i = 0; i < 34; i++) d.caja(J.negroMate, [8, 0.3, 0.9], [73.4, 118.3, -50 + i * 3]); return d;
}
export const jpCostadoCabina = par(() => { // pilar delantero bajo, al frente de la puerta
  const d = new Moto(); d.lamina(C, contorno([[52, 49], [66, 49], [66, 114], [64, 117.6], [52, 117.6]], 1.2), costado, { canto: 3, paso: 5, dentro: [40, 80, 0] });
  d.lamina(C, contorno([[66.4, 100], [82.4, 100], [82.4, 113.2], [66.4, 117]], 0.6), costado, { canto: 2, paso: 5, dentro: [40, 80, 0] });
  d.piel(I, tira(12, (t) => { const y = 50 + 66 * t, z = ancho(52, y); return [[52, y, z - 1], [52, y, z - 9], [58, y, z - 9], [66, y, z - 1]]; })); return d;
});
export const jpZocalo = par(() => { // estribo de la tina
  const d = new Moto(); d.lamina(C, contorno([[52, 49], [52, 56.4], [-46, 56.4], [-46, 49]], 1), (x, y) => [x, y, ancho(x, y) - 0.4], { canto: 8, paso: 8 }); return d.suave(I, [98, 8, 6], [3, 54, 69], 1); });
// Contorno del hueco de la rueda trasera y su aleta: [x, y] del borde superior.
export const PASO_T = [[-68, 57], [-72, 66], [-90, 92.4], [-96, 94.6], [-146, 94.6], [-153, 92.6], [-168, 78], [-172, 63]];
export const jpCostado = par((izq) => { // panel trasero, con la esquina
  const d = new Moto(), z = 62, f = contorno([[47.6, 117.6], [47.8, 78], [44.8, 65.4], [39.4, 57], ...PASO_T.map(([x, y]) => [-x, y]), [qAtras(z, 63), 63], [qAtras(z, 90), 90], [qAtras(z, 117.6), 117.6]], 1);
  if (izq) f.holes.push(huecoDe(tira(23, (t) => { const [a, b] = polar(7.6, t * TAU); return [160 + a, 106 + b]; }).slice(0, -1), 0.1));
  d.lamina(C, f, esquina, { paso: 4.5, canto: 2, dentro: [-110, 85, 0] });
  d.entre(C, tira(30, (t) => { const p = esquina(47.6 + (qAtras(z, 117) - 47.6) * t, 117.6); return p; }), tira(30, (t) => { const p = esquina(47.6 + (qAtras(z, 117) - 47.6) * t, 117.6); return [Math.max(p[0], -172), 117.6, Math.min(p[2], 70)]; }), 0); // borde plano donde asienta el techo
  d.piel(I, tira(10, (t) => { const y = 58 + 59 * t, w = ancho(-48, y); return [[-48, y, w - 1], [-48, y, w - 10], [-56, y, w - 10], [-58, y, w - 2]]; })); return d;
});
export const jpCostadoInt = par(() => { // paso de rueda y cara interior
  const d = new Moto(), { x0, x1, y, z } = CASA, p = [[x0 + 4, 61], [x0 - 14, y - 8], [x0 - 22, y], [x1 + 26, y], [x1 + 10, y - 8], [x1 - 2, 66]];
  d.entre(I, p.map(([a, b]) => [a, b, 76]), p.map(([a, b]) => [a, b, z]), 0).extr(I, contorno([...p, [x1 - 2, 60], [x0 + 4, 60]], 3), z - 0.4, z + 0.4, 0.1);
  d.lamina(I, contorno([[-50, 92], [-50, 116.6], [-176, 116.6], [-176, 92]], 2), (a, b) => [a, b, 70], { canto: 0.6, paso: 12 });
  return d.lamina(I, contorno([[-168, 66], [-178, 66], [-178, 94], [-168, 94]], 1), (a, b) => [a, b, 66], { canto: 0.6 });
});
export function jpUmbralTras() { const d = new Moto(); d.suave(C, [7, 5, 122], [-177, 61.6, 0], 0.8).suave(J.textura, [6, 0.6, 112], [-176, 64.4, 0], 0.2); lados((s) => d.suave(C, [6, 52, 3], [-176, 90, s * 62.6], 0.6)); return d; }
export const jpFaldon = par(() => { // lamina interior del compartimiento del motor
  const d = new Moto(), z = (x) => Math.min(cofreW(x) - 7, 61), t0 = 83, t1 = 170;
  d.lamina(I, contorno([[t0, 72], [t0, 100], [t1, 98], [t1, 72], [160, 66], [146, 80], [100, 80], [92, 70]], 2), (x, y) => [x, y, z(x)], { canto: 0.8, paso: 7 });
  d.entre(I, tira(20, (t) => { const x = t0 + (t1 - t0) * t; return [x, 100.4 - 2 * t, z(x)]; }), tira(20, (t) => { const x = t0 + (t1 - t0) * t; return [x, 100 - 2 * t, cofreW(x) + 0.6]; }), 0);
  return d.suave(I, [30, 1, 18], [108, 80, z(108) - 8.6], 0.3); });
export function jpSoporteRadiador() { const d = new Moto(); d.suave(I, [5, 3.4, 108], [167, 102.6, 0], 0.8).suave(I, [5, 5, 112], [173, 64, 0], 0.8); lados((s) => { d.suave(I, [4, 44, 6], [166, 85, s * 57], 0.8).suave(I, [10, 3, 10], [168, 63, s * 42], 0.6); }); return d; }

// ---------- Frente ----------
const RANURAS = [-3, -2, -1, 0, 1, 2, 3].map((i) => i * 8.6), FARO = [44.4, 92], VUELTA = [51.4, 75.6];
const ranura = (z, g = 0) => [[z - 2.8 - g, 77.6 - g], [z + 2.8 + g, 77.6 - g], [z + 2.8 + g, 103 + g - 0.16 * Math.abs(z) * 0.4], [z - 2.8 - g, 103 + g - 0.16 * Math.abs(z) * 0.4]];
const discoY = (r, [z, y], n = 36) => tira(n, (t) => [z + Math.cos(t * TAU) * r, y + Math.sin(t * TAU) * r]).slice(0, -1);
export function jpParrilla() { // siete ranuras, faros redondos y direccionales en una sola pieza
  const d = new Moto(), alto = (z) => 107.4 - 2.8 * (z / 56) ** 2;
  const f = contorno([[-57, 62], [57, 62], [59.4, 74], [59.6, 96], [55, 103.4], ...[44, 30, 15, 0, -15, -30, -44].map((z) => [z, alto(z)]), [-55, 103.4], [-59.6, 96], [-59.4, 74]], 3);
  for (const z of RANURAS) f.holes.push(huecoDe(ranura(z), 2.6));
  lados((s) => f.holes.push(huecoDe(discoY(10.4, [s * FARO[0], FARO[1]]), 0.1), huecoDe(discoY(5, [s * VUELTA[0], VUELTA[1]], 28), 0.1)));
  d.lamina(C, f, parrilla, { paso: 3.4, canto: 3.4, dentro: [100, 85, 0] });
  lados((s) => d.entre(C, tira(12, (t) => { const y = 63 + 37 * t; return parrilla(s * 59.5, y); }), tira(12, (t) => { const y = 63 + 37 * t; return [166, y, s * 60.6]; }), 0.3));
  return d; }
export function jpInsertoParrilla() { const d = new Moto(); for (const z of RANURAS) { // marco y malla detras de cada ranura
    const f = contorno(ranura(z, 0.3), 2.8); f.holes.push(huecoDe(ranura(z, -0.7), 2)); const g = (q, y) => { const p = parrilla(q, y); p[0] -= 3; return p; };
    d.lamina(J.negroBrillante, f, g, { canto: 0.8, paso: 4 }); for (let i = 0; i < 9; i++) { const p = g(z, 79.4 + i * 2.7); d.caja(J.negroMate, [0.5, 0.45, 5.4], [p[0] - 0.8, p[1], z]); } for (const k of [-1.4, 0, 1.4]) d.caja(J.negroMate, [0.5, 24.4, 0.4], [parrilla(z, 90)[0] - 4, 90.4, z + k]); } return d; }
const letrero = (clave, t, w, h, tam, color = '#e4e7e9') => impreso(clave, 256, Math.round(256 * h / w), (c, W, H) => { texto(c, t, 128, 128 * h / w, tam, color, { peso: 900, alinear: 'center' }); }, { transparent: true });
export const letras = (clave, t, tam, color, w, h) => { const m = letrero(clave, t, w, h, tam, color); m.side = THREE.DoubleSide; return m; };
export function jpEmblema(t, w, h, giro = [0, 0, 0], fondo) { // letras en relieve
  const d = new Moto(); return d.en([0, 0, 0], giro, (q) => { if (fondo) q.extr(J.negroBrillante, rect(w * 1.04, h * 1.1, Math.min(w, h) * 0.2), -0.05, 0.12, 0.05); q.geo(letras(`jeep-${t}`, t, t.length < 5 ? 88 : 200 / t.length * 1.36, '#e6e9eb', w, h), new THREE.PlaneGeometry(w, h), [0, 0, fondo ? 0.14 : 0.06]); }); }
export function jpInsignia4x4() { const d = redonda(); d.cil(J.plata, 2.5, 0.3, [0, 0, 0.15], 'z', 40).cil(J.negroBrillante, 2.2, 0.1, [0, 0, 0.32], 'z', 40).geo(letras('jeep-tr', 'TRAIL', 62, '#e6e9eb', 3.4, 1.4), new THREE.PlaneGeometry(3.4, 1.4), [0, 0.5, 0.39]).geo(letras('jeep-tr2', 'RATED', 62, '#e6e9eb', 3.4, 1.4), new THREE.PlaneGeometry(3.4, 1.4), [0, -0.6, 0.39]); return d; }
export function jpCofre() {
  const x0 = 83.4, x1 = 177, f = contorno([...tira(8, (t) => { const x = x0 + (x1 - 1 - x0) * t; return [x, cofreS(x)]; }), [x1, cofreW(x1) - 6], [x1 + 0.6, 0], [x1, -cofreW(x1) + 6], ...tira(8, (t) => { const x = x1 - 1 - (x1 - 1 - x0) * t; return [x, -cofreS(x)]; })], 1.2);
  const d = new Moto().lamina(C, f, cofre, { paso: 3.6, canto: 1.2, dentro: [130, 80, 0] });
  // Refuerzo por dentro
  for (const z of [-34, 34]) d.piel(I, tira(10, (t) => { const x = 90 + 78 * t, y = cofre(x, z)[1] - 2.2; return [[x, y, z - 3], [x, y, z + 3], [x, y + 1.4, z + 4], [x, y + 1.4, z - 4]]; })); return d.suave(I, [5, 1.4, 110], [88, 112, 0], 0.4).suave(I, [4, 1.4, 90], [168, 108.6, 0], 0.4); }
export function jpSilenciadorCofre() { const d = new Moto(); return d.piel(J.aislante, tira(12, (t) => { const x = 94 + 66 * t; return tira(14, (u) => { const z = -28 + 56 * u; return [x, cofre(x, z)[1] - 2.6 - 0.4 * Math.sin(t * 25) * Math.sin(u * 20), z]; }); }), { tapas: false, cerrada: false }); }
export const jpBroche = par(() => { // seguro exterior de hule y metal del cofre
  const d = new Moto(), x = 152, z = cofreW(x) + 0.6; d.suave(J.negroBrillante, [5.4, 5, 1.4], [x, 107, z + 0.7], 0.5).suave(J.hule, [2.6, 6.6, 1.5], [x, 102.6, z + 1.6], 0.6).cil(J.acero, 0.5, 4.6, [x, 107.4, z + 1.5], 'x', 14); return d.suave(J.negroBrillante, [4.6, 1.4, 2.2], [x, 99.8, z + 1.8], 0.4); });
export const jpReceptor = par(() => { const d = new Moto(), z = cofreW(152) + 1.4; return d.suave(J.negroBrillante, [6, 0.8, 5], [152, 98.6, z + 1.8], 0.3).suave(J.negroBrillante, [4, 2.4, 1], [152, 99.4, z + 1.4], 0.3).perno([150, 99, z + 3.4], '+y', 0.4).perno([154, 99, z + 3.4], '+y', 0.4); });
export const jpGuardabarros = par(() => { // chapa exterior junto al cofre y detras de la rueda
  const d = new Moto(), borde = (x0, x1, f) => tira(30, (t) => { const x = x0 + (x1 - x0) * t; return f(x); }), yt = (x) => 99.4 - 0.8 * suave((x - 140) / 14);
  d.entre(C, borde(83, 176, (x) => [x, 103.6, cofreW(x) + 0.7]), borde(83, 176, (x) => [x, x < 152 ? yt(x) : 84, cofreW(x) + 0.7]), 0);
  d.entre(C, borde(83, 152, (x) => [x, yt(x), cofreW(x) + 0.7]), borde(83, 152, (x) => [x, yt(x) - 0.6, Math.max(ancho(x, 98), 75)]), 0);
  return d.lamina(C, contorno([[66.4, 50], [66.4, 99.6], [98, 99], [95, 97], [73, 66], [70, 50]], 1), costado, { canto: 2, paso: 4, dentro: [90, 80, 0] }); });
// Aleta: techo sobre la rueda con labio. camino: [x, y] del borde; z0: donde nace en la carroceria.
// alto: cuanto baja el labio en cada punto del recorrido, de 0 a 1.
export const aleta = (camino, z0, m, d, ini = 93.4, alto = () => 5.8) => { const p = fina(camino.map(([x, y]) => [x, y, 0]), 70), c = [camino[0][0] > 0 ? EJE.del : EJE.tras, 58];
  return d.piel(m, p.map(([x, y], i) => { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]); let nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l; if (nx * (x - c[0]) + ny * (y - c[1]) < 0) { nx = -nx; ny = -ny; }
    const z = z0(x, y), W = ini - 2.4 * suave(Math.abs(i / p.length - 0.5) * 6 - 2), cae = alto(i / p.length), s = [[z, 0.4], [z + (W - z) * 0.5, 0.5], [W - 2.4, 0], [W - 0.7, -0.8], [W, -2.4], [W, -cae], [W - 1.4, -cae - 0.2], [W - 1.7, -2.6], [W - 3, -1.6], [z, -1.2]];
    return s.map(([w, h]) => [x + nx * h, y + ny * h, w]); })); };
export const PASO_D = [[174, 79], [172.4, 83], [165.6, 92], [160, 96.6], [151, 99.6], [104, 100.4], [97, 98.6], [92, 93.6], [73, 66], [70, 58]];
export const jpAletaDel = par(() => aleta(PASO_D, (x, y) => (x > 98 ? cofreW(x) + 1 : ancho(x, y) - 0.4), C, new Moto()));
export const jpAletaTras = par(() => aleta(PASO_T.map(([x, y], i) => [x + (i < 4 ? 1 : -1) * 0.6, y + 0.8]), (x, y) => ancho(x, y) - 0.4, C, new Moto()));
export const jpGuardapolvo = par((tras) => { // plastico negro sobre la llanta
  const d = new Moto(), c = tras ? PASO_T.map(([x, y]) => [x, y - 1.6]) : PASO_D.map(([x, y]) => [x - (x > 121 ? 1.6 : -1.6), y - 1.8]), a = fina(c.map(([x, y]) => [x, y, 90]), 40);
  d.entre(J.textura, a, a.map(([x, y]) => [x, y, tras ? 74 : 62]), 0); if (!tras) d.entre(J.textura, a.map(([x, y]) => [x, y, 62]), a.map(([x, y]) => [x + (EJE.del - x) * 0.14, Math.max(66, y - 14), 61.4]), 0); return d; });

// ---------- Parabrisas y techo ----------
const MARCO = (g) => { const w = (v) => parabrisasW(v) + 2.6 - g; return [[-w(g), g], [w(g), g], [w(ALTO_PB - g), ALTO_PB - g], [-w(ALTO_PB - g), ALTO_PB - g]]; };
export function jpMarcoParabrisas() { const f = contorno(MARCO(0), 3); f.holes.push(huecoDe(MARCO(5.4), 5)); const d = new Moto().lamina(C, f, parabrisas, { paso: 5, canto: 3.6, dentro: [0, 140, 0] });
  lados((s) => d.suave(J.negroBrillante, [2.4, 1.4, 3.6], [parabrisas(s * 30, 2)[0] + 1.4, parabrisas(0, 2)[1], s * 30], 0.4)); return d; }
export function jpParabrisas() { const f = contorno(MARCO(4.4), 5.4), b = contorno(MARCO(4.4), 5.4); b.holes.push(huecoDe(MARCO(7), 4)); return new Moto().lamina(J.vidrioA, f, parabrisas, { paso: 9, canto: 0.4, alza: -0.3, dentro: [0, 140, 0] }).lamina(J.negroBrillante, b, parabrisas, { paso: 6, canto: 0, alza: -0.25, dentro: [0, 140, 0] }); }
export const jpBisagraParabrisas = par(() => { const d = new Moto(), z = ancho(60, 116); return d.suave(C, [5, 9, 1.2], [61, 114, z + 0.5], 0.4).suave(C, [4.4, 9, 1.2], [57.6, 123.4, ancho(57, 122) + 0.1], 0.4, [0, 0, 33]).cil(C, 1.2, 3.6, [60, 118.4, z - 0.4], 'z', 22).perno([61, 112, z + 1.1], '+z', 0.5).perno([57, 125, ancho(57, 124) + 0.6], '+z', 0.45); });
const TECHO_X = [26.6, -38.6];
const panelT = (x0, x1, s0, fin) => contorno([[x1, s0], [x0, s0], [x0, 40], [x0 - 1.6, fin(x0) - 4], [x0 - 4, fin(x0)], [x1, fin(x1)]], 1);
export const jpPanelLibre = par((izq) => { // uno de los dos paneles desmontables
  const fin = (x) => techoS(x, 171.6); const d = new Moto().lamina(C, panelT(TECHO_X[0], TECHO_X[1], 0.3, fin), techo, { paso: 4, canto: 2.2, dentro: [-10, 120, 0] });
  d.lamina(J.aislante, panelT(24, -36, 2, (x) => fin(x) - 9), techo, { paso: 9, canto: 0.4, alza: -2.4, dentro: [-10, 120, 0] }); return d; });
const VENTANA = [[53, cascoV(124)], [51, cascoV(163)], [54, cascoV(165.4)], [160, cascoV(163)], [165, cascoV(159)], [168, cascoV(124)]];
export function jpTechoRigido() { // casco trasero: techo, costados y marco de la luneta
  const media = () => { const d = new Moto(), qc = (z) => qAtras(z, 172), f = contorno([[39, -0.7], [39, CASCO], [39, CASCO + CANTO], [qc(0) + 0, CASCO + CANTO], [qc(0) + 0, CASCO + 2], [qc(55), CASCO - 1], [qc(58.4), CASCO - 5], [qAtras(60, 140), 22], [qAtras(60, 119), -0.7]], 0.4);
    f.holes.push(huecoDe(VENTANA, 5)); d.lamina(C, f, casco, { paso: 4, canto: 2, dentro: [-110, 130, 0] });
    const g = tira(40, (t) => casco(39 + (qc(0) - 39) * t, CASCO + CANTO)), x0 = g[0][0];
    d.piel(C, g.map((p) => tira(8, (u) => { const z = p[2] * (1 - u), x = p[0]; const b = techo(Math.max(x, -172), z)[1]; return [x, p[1] * (1 - Math.min(1, u * 3)) + b * Math.min(1, u * 3), z]; })), { tapas: false, cerrada: false }); return d; };
  const a = media(), b = media().espejo(), m = new THREE.Matrix4(); return a.unir(b, m); }
export const jpVentana = par(() => new Moto().lamina(J.vidrioOsc, contorno(VENTANA.map(([q, v]) => [q + (q < 100 ? -1.4 : 1.4), v + (v < 20 ? -1.4 : 1.4)]), 6), casco, { paso: 8, canto: 0.4, alza: 0.3, dentro: [-110, 130, 0] }).lamina(J.hule, (() => { const f = contorno(VENTANA.map(([q, v]) => [q + (q < 100 ? -1.8 : 1.8), v + (v < 20 ? -1.8 : 1.8)]), 6.4); f.holes.push(huecoDe(VENTANA.map(([q, v]) => [q + (q < 100 ? -0.6 : 0.6), v + (v < 20 ? -0.6 : 0.6)]), 5.4)); return f; })(), casco, { paso: 6, canto: 0.6, alza: 0.4, dentro: [-110, 130, 0] }));
const LUNETA = [[-59.4, 119], [59.4, 119], [57.4, 164], [53, 169.6], [-53, 169.6], [-57.4, 164]];
export function jpLuneta() { const d = new Moto().lamina(J.vidrioOsc, contorno(LUNETA, 3), (z, y) => [atrasX(y) - 0.9, y, z], { paso: 8, canto: 0.5, dentro: [-110, 140, 0] }); const b = contorno(LUNETA, 3); b.holes.push(huecoDe(LUNETA.map(([z, y]) => [z * 0.93, 144.6 + (y - 144.6) * 0.88]), 3)); d.lamina(J.negroBrillante, b, (z, y) => [atrasX(y) - 0.86, y, z], { paso: 8, canto: 0, dentro: [-110, 140, 0] });
  for (let i = 0; i < 12; i++) d.caja(J.oscuroMetal, [0.08, 0.14, 100], [atrasX(125 + i * 3.4) - 0.6, 125 + i * 3.4, 0]); return d; }

// ---------- Puertas ----------
const PUERTA = [[50.6, 57.6], [50.6, 117.6], [47.4, 122], [20.6, 166.4], [17, 170.4], [-42, 170.6], [-45.4, 167.6], [-46.4, 117.6], [-46.6, 78], [-43.6, 66], [-38, 57.6]];
const VIDRIO = [[43.6, 121.4], [18, 163.6], [15.6, 165.4], [-39, 165.4], [-41, 163.4], [-41.6, 121.4]];
const zP = (x, y, m = 0) => [x, y, ancho(x, y) + 0.3 - m];
export const jpPuerta = par(() => {
  const f = contorno(PUERTA, 2.2); f.holes.push(huecoDe(VIDRIO, 2.4)); const d = new Moto().lamina(C, f, (x, y) => zP(x, y), { paso: 4, canto: 3.4, dentro: [0, 100, 0] });
  // Pliegues estampados
  d.lamina(C, contorno([[46, 63], [46, 112], [-41, 112], [-41, 76], [-36, 63]], 4), (x, y) => zP(x, y), { paso: 6, canto: 0.7, alza: 0.5, dentro: [0, 100, 0] });
  const g = contorno(PUERTA.filter(([, y]) => y < 121).map(([x, y]) => [x * 0.985, y]), 2); g.holes.push(huecoDe([[34, 68], [34, 104], [-10, 104], [-10, 68]], 5), huecoDe([[-16, 76], [-16, 100], [-36, 100], [-36, 76]], 4));
  return d.lamina(I, g, (x, y) => zP(x, y, 7), { paso: 9, canto: 0.6, dentro: [0, 100, 0] }).entre(I, tira(8, (t) => zP(-46 + 96 * t, 57.8, 0.4)), tira(8, (t) => zP(-46 + 96 * t, 57.8, 7)), 0); });
export const jpVidrioPuerta = par(() => new Moto().lamina(J.vidrioA, contorno([[44.6, 119], ...VIDRIO.slice(1, -1).map(([x, y]) => [x + (x > 0 ? 0.6 : -0.6), y + 0.8]), [-42.4, 119]], 1), (x, y) => zP(x, y, 2.2), { paso: 9, canto: 0.4, dentro: [0, 100, 0] }));
export const jpBurletePuerta = par((donde) => { // 0: contorno; 1: exterior del vidrio; 2: canal del vidrio
  const d = new Moto(); if (donde === 1) { franja(d, J.hule, tira(10, (t) => { const p = zP(-42 + 87 * t, 119.4); p[2] += 0.7; return p; }), 1, 2.2); return d; }
  const c = contorno(donde ? VIDRIO.slice(0, -1).concat([[-41.6, 121.4]]) : PUERTA.map(([x, y]) => [x + (x > 0 ? -1.6 : 1.6), y + (y < 60 ? 1.6 : y > 160 ? -1.6 : 0)]), 2).getPoints(6).map((p) => zP(p.x, p.y, donde ? 2.4 : 4.4)); const k = new THREE.CatmullRomCurve3(c.slice(0, -1).map((p) => new THREE.Vector3(...p)), true, 'centripetal'); return d.geo(J.hule, new THREE.TubeGeometry(k, 160, donde ? 0.7 : 0.85, 7, true)); });
export const jpBisagraPuerta = par((mitad) => { const d = new Moto(), z = ancho(51, 0 + 90) + 0.6, X = 53; // 0: en la tina; 1: en la puerta
  if (!mitad) return d.suave(C, [8.6, 5.6, 1], [57.6, 0, z - 0.2], 0.4).cil(C, 1.25, 2.6, [X, -2, z + 0.8], 'y', 22).perno([56.4, 0, z + 0.3], '+z', 0.55).perno([60, 0, z + 0.2], '+z', 0.55);
  return d.suave(C, [9, 5.6, 1], [48, 0, z + 0.4], 0.4).cil(C, 1.25, 2.8, [X, 1, z + 0.8], 'y', 22).cil(J.acero, 0.5, 7, [X, 0, z + 0.8], 'y', 14).perno([49.4, 0, z + 0.9], '+z', 0.55).perno([45.6, 0, z + 0.9], '+z', 0.55); });
export const jpManija = par(() => { const d = new Moto(), z = ancho(-34, 108); return d.suave(J.textura, [15, 5.4, 1.4], [-34, 108.4, z + 1], 1.3).suave(J.negroMate, [8, 3.2, 0.5], [-32, 108, z + 1.7], 0.8).suave(J.textura, [8.6, 1.8, 1.4], [-32.4, 109.4, z + 2.2], 0.6).cil(J.negroBrillante, 1.6, 1.4, [-39.4, 108.4, z + 1.5], 'z', 26); });
export const jpEspejo = par((parte) => { const d = new Moto(); if (parte === 1) return d.suave(J.espejoVidrio, [0.3, 17, 14], [40.4, 131, 91.4], 0.1, [0, 5, 0]);
  return d.suave(J.textura, [8, 20.4, 17.4], [44.6, 131, 91.4], 2.6, [0, 5, 0]).piel(J.textura, [[[45, 116.4, 77.4], [38, 116.4, 77.6], [38, 121, 77], [45, 121, 76.8]], [[46, 120, 83], [40.4, 120, 83], [40.4, 124, 83], [46, 124, 83]], [[46.4, 124, 88], [42, 124, 88], [42, 128, 88], [46.4, 128, 88]]]); });

// ---------- Porton ----------
const PORTON = [[-60.6, 64.4], [60.6, 64.4], [60.6, 117.4], [-60.6, 117.4]];
const zA = (z, y, m = 0) => [atrasX(y) - 0.7 + m, y, z];
export function jpPorton() { const d = new Moto().lamina(C, contorno(PORTON, 2.4), (z, y) => zA(z, y), { paso: 7, canto: 3.6, dentro: [-110, 90, 0] });
  d.lamina(C, contorno([[-54, 70], [54, 70], [54, 111], [-54, 111]], 4), (z, y) => zA(z, y), { paso: 9, canto: 0.8, alza: 0.6, dentro: [-110, 90, 0] });
  const g = contorno([[-59, 66], [59, 66], [59, 116], [-59, 116]], 2); g.holes.push(huecoDe([[-44, 76], [44, 76], [44, 104], [-44, 104]], 4)); return d.lamina(I, g, (z, y) => zA(z, y, 7), { paso: 9, canto: 0.6, dentro: [-260, 90, 0] }); }
export const jpBisagraPorton = (mitad) => { const d = new Moto(), x = atrasX(90) - 1.4; if (!mitad) return d.suave(C, [1.2, 6, 10], [x + 0.4, 0, 69], 0.4).cil(C, 1.3, 2.8, [x - 0.8, -2, 63.6], 'y', 22).perno([x - 0.2, 0, 67], '-x', 0.55).perno([x - 0.2, 0, 71], '-x', 0.55); return d.suave(C, [1.2, 6, 14], [x, 0, 55.6], 0.4).cil(C, 1.3, 3, [x - 0.8, 1.2, 63.6], 'y', 22).cil(J.acero, 0.5, 7.4, [x - 0.8, 0, 63.6], 'y', 14).perno([x - 0.6, 0, 58], '-x', 0.55).perno([x - 0.6, 0, 52], '-x', 0.55); };
export function jpSoporteRepuesto() { const d = new Moto(), x = atrasX(100), h = J.negroBrillante; d.suave(h, [2, 34, 36], [x - 2, 100, 0], 0.8);
  for (const [y, z] of [[86, -14], [86, 14], [114, -14], [114, 14]]) d.perno([x - 3, y, z], '-x', 0.8); lados((s) => d.piel(h, [[[x - 2, 92, s * 10], [x - 2, 116, s * 10], [x - 2, 116, s * 14], [x - 2, 92, s * 14]], [[-212, 102, s * 5], [-212, 114, s * 5], [-212, 114, s * 8], [-212, 102, s * 8]]]));
  d.cil(h, 8.4, 2, [-213, 108, 0], 'x', 36); for (let i = 0; i < 3; i++) { const a = Math.PI / 2 + Math.PI / 5 + [0, 2, 3][i] * TAU / 5; d.cil(J.zinc, 0.65, 7, [-216.6, 108 + Math.sin(a) * 6.35, Math.cos(a) * 6.35], 'x', 14); }
  return d.tubo(h, [[x - 3, 114, 0], [-196, 128, 0], [-199, 146, 0], [-199, 152, 0]], 1.5, 40, 14); }

// ---------- Defensas y estribos ----------
export const PLANTA = curva([[0, 189.4], [44, 188.4], [62, 186], [76, 181], [88, 173]]);
export function jpDefensa(parte) { // 0: cubierta; 1: aplique; 2: refuerzo de acero; 3: faldon
  const d = new Moto(), T = J.textura; if (parte === 2) { d.piel(J.chasis, tira(20, (t) => { const z = -66 + 132 * t, x = PLANTA(Math.abs(z)) - 5; return [[x - 4, 51, z], [x, 51, z], [x, 62, z], [x - 4, 62, z]]; })); lados((s) => d.suave(J.chasis, [4, 14, 10], [183, 57, s * 38], 0.6)); return d; }
  if (parte === 3) return d.piel(T, tira(24, (t) => { const z = -70 + 140 * t, x = PLANTA(Math.abs(z)) - 5; return [[x - 1, 46, z], [x, 46, z], [x - 3, 36 + 3 * (z / 70) ** 4, z], [x - 4, 36 + 3 * (z / 70) ** 4, z]]; }));
  if (parte === 1) return d.piel(J.plata, tira(30, (t) => { const z = -30 + 60 * t, x = PLANTA(Math.abs(z)) + 0.2; return [[x, 47.6, z], [x + 0.7, 48, z], [x + 0.7, 53.6, z], [x, 54, z]]; }));
  const sec = (z) => { const a = Math.abs(z), x = PLANTA(a), k = suave((a - 62) / 26), y1 = 65.4 - 2.4 * k, y0 = 45.4 + 5 * k; return [[x - 11, y1 - 0.4, z], [x - 3, y1, z], [x - 0.8, y1 - 1, z], [x, y1 - 3, z], [x + 0.2, 57, z], [x, y0 + 3, z], [x - 1.2, y0 + 0.8, z], [x - 4, y0, z], [x - 11, y0 + 0.6, z]]; };
  d.piel(T, tira(80, (t) => sec(-88 + 176 * t))); lados((s) => { const x = PLANTA(47); d.torno(T, [[7.4, 0.4], [6.6, 1.2], [5.6, 0.6], [5.4, -1]], [x, 56, s * 47], 'x', 36); }); return d; }
export const jpGancho = () => { const d = new Moto(); return d.tubo(J.negroBrillante, [[-6, -1, 0], [-1, 0, 0], [3, 1.4, 0], [5, 4.4, 0], [2.4, 6.6, 0], [-1, 5, 0]], 1.1, 40, 14).suave(J.negroBrillante, [10, 1.4, 5], [-6, -1.8, 0], 0.4).perno([-8, -1, 0], '+y', 0.7).perno([-4, -1, 0], '+y', 0.7); };
export function jpDefensaTras(parte) { const d = new Moto(), T = J.textura; if (parte) { d.suave(J.chasis, [4, 10, 128], [-191, 56, 0], 0.8); lados((s) => d.suave(J.chasis, [8, 9, 6], [-188, 57, s * 38], 0.6)); return d; }
  const P = curva([[0, -199], [60, -198.6], [76, -196], [86, -188]]), sec = (z) => { const a = Math.abs(z), x = P(a), k = suave((a - 66) / 20), y1 = 63.6, y0 = 47.4 + 3 * k; return [[x + 14, y1, z], [x + 3, y1, z], [x + 0.8, y1 - 1, z], [x, y1 - 3, z], [x, y0 + 3, z], [x + 1.2, y0 + 0.8, z], [x + 4, y0, z], [x + 12, y0 + 0.4, z]]; };
  d.piel(T, tira(80, (t) => sec(-86 + 172 * t))); for (let i = 0; i < 5; i++) d.suave(J.negroMate, [1, 0.5, 90], [-196 + i * 2.2, 63.8, 0], 0.15); return d; }
export const jpEstribo = par(() => { const d = new Moto(); d.tubo(J.negroBrillante, [[66, 45, 72], [62, 43, 82], [56, 42.4, 86.4], [0, 42, 87], [-52, 42.4, 86.4], [-58, 43, 82], [-62, 45, 72]], 3.3, 90, 20); for (const x of [34, -26]) d.piel(J.textura, tira(8, (t) => { const a = x - 17 + 34 * t; return [[a, 45, 83], [a, 44.4, 90], [a, 45.4, 90], [a, 46, 83.4]]; })); for (const x of [44, 10, -24]) d.tubo(J.negroBrillante, [[x, 47, 46], [x, 43, 66], [x, 42, 84]], 1.5, 20, 12).suave(J.negroBrillante, [8, 8, 1], [x, 48, 46.6], 0.3); return d; });
export const jpBurlete = (pts, r = 0.9, cerrado = false) => { const d = new Moto(), c = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), cerrado, 'centripetal'); return d.geo(J.hule, new THREE.TubeGeometry(c, pts.length * 14, r, 8, cerrado)); };
export const jpPlaca = () => { const d = new Moto(); d.en([0, 0, 0], [0, -90, 0], (q) => q.extr(J.blanco, rect(30.4, 15.2, 1), 0, 0.2, 0.05).geo(letras('jeep-placa', 'THINGS3D', 46, '#1c3a78', 28, 9), new THREE.PlaneGeometry(28, 9), [0, -0.6, 0.24])); return d; };

// ---------- Luces ----------
export const jpFaro = (parte) => { // 0: cuerpo y reflector; 1: lente; 2: aro. Mira hacia +x
  const d = redonda(), R = 9.5; if (parte === 1) return d.tornoSuave(J.lente, [[R, 0], [R * 0.86, 1.4], [R * 0.5, 2.2], [0, 2.5]], [0, 0, 0], 'x', 52); if (parte === 2) return d.torno(J.negroBrillante, [[R + 0.9, -0.6], [R + 0.8, 0.5], [R - 0.2, 0.9], [R - 0.6, 0]], [0, 0, 0], 'x', 56);
  d.tornoSuave(J.reflector, [[R, -0.2], [R * 0.86, -3], [R * 0.56, -6], [2, -7.6]], [0, 0, 0], 'x', 52).torno(J.negro, [[R + 0.2, -0.3], [R, -3.4], [R * 0.6, -6.8], [2.4, -8.4], [0, -8.4]], [0, 0, 0], 'x', 44); for (let i = -2; i <= 2; i++) d.caja(J.cromo, [0.5, 0.3, 11 - Math.abs(i) * 2], [-2.6, i * 2.2, 0]); return d.torno(J.cromo, [[2.4, -3.4], [1.6, -1.8], [0, -1.4]], [0, 0, 0], 'x', 28); };
export const jpLuzTras = par((parte) => { // 0: base; 1: lente rojo; 2: lente blanco
  const d = new Moto(), x = atrasX(97), z = 69.4; if (!parte) return d.suave(J.negroBrillante, [5, 27, 14.4], [x - 2.4, 97, z], 1.2);
  if (parte === 1) { d.suave(J.rojoLente, [2, 17.6, 12.6], [x - 5.4, 101, z], 1).cil(J.rojoLente, 5, 0.8, [x - 6.4, 103, z], 'x', 36); for (let i = 0; i < 6; i++) d.suave(J.rojoLente, [0.4, 0.4, 11], [x - 6.5, 94 + i * 0.7, z], 0.1); return d; }
  return d.suave(J.blancoLente, [2, 6.4, 12.6], [x - 5.4, 88, z], 0.9); });

export function jpPlumilla(z0) { // brazo y hule, acostados sobre el parabrisas
  const d = new Moto(), en = (z, v, k) => { const p = parabrisas(z, v); return [p[0] + k, p[1] + k * 0.65, z]; }, p = parabrisas(z0, 0);
  d.cil(J.negroMate, 1.6, 3, [p[0] + 5, 119.4, z0], 'y', 22).tubo(J.negroMate, [[p[0] + 5, 121, z0], en(z0 + 4, 5, 2.6), en(z0 + 17, 6.6, 1.8)], 0.75, 30, 10);
  return d.tubo(J.hule, tira(8, (t) => en(z0 - 7 + 46 * t, 6.4 + 1.6 * t, 0.9)), 0.62, 40, 8); }
