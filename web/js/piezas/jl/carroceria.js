// Carroceria del Jeep Wrangler Rubicon 2026: lo que cambia respecto al JK de dos puertas de jeep/carroceria.js.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { tinta } from './../pintura.js';
import { contorno, circulo, hueco, conHuecos, rect, polar } from './../moto/forma.js';
import { J, Moto, par, lados, redonda, curva, suave, LARGO, EJE, CINTURA, ancho, costado, esquina, qAtras, atrasX, techo, techoS, parabrisas, parabrisasW, ALTO_PB,
  cofre, cofreS, cofreW, parrilla, pisoY, casco, cascoV, CASCO, CANTO } from './medidas.js';

const TAU = Math.PI * 2, C = J.pintura, I = J.imprimado, T = J.textura, N = J.techoNegro;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(10).reverse());
const fina = (pts, n = 60) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());
const disco = (r, [z, y], n = 36) => tira(n, (t) => [z + Math.cos(t * TAU) * r, y + Math.sin(t * TAU) * r]).slice(0, -1);
const letrero = (clave, w, h, pintar) => { const m = impreso(clave, 512, Math.round(512 * h / w), pintar, { transparent: true, repintable: true }); m.side = THREE.DoubleSide; m.depthWrite = false; return m; };

// ---------- Tina ----------
export function jlPiso() { // piso delantero, hasta los pies de la segunda fila
  const d = new Moto(), alto = (x, z) => pisoY(x, z) + (Math.sin(z * 0.6) > 0.5 && Math.abs(z) > 24 && x < 60 && x > -108 ? 0.6 : 0);
  d.piel(I, tira(52, (t) => tira(70, (u) => { const x = 81 - 197.5 * t, z = -70 + 140 * u; return [x, alto(x, z), z]; })), { tapas: false, cerrada: false });
  for (const x of [48, 8, -40, -76]) d.suave(I, [8, 3.4, 130], [x, 57.6, 0], 0.6);
  return Object.assign(d, { cajas: [[-18, 60, 0, 197, 3, 140]] });
}
export function jlCubretablero() { // chapa bajo el parabrisas con la rejilla negra
  const d = new Moto(), z = (t) => -72.4 + 144.8 * t, base = (t) => { const p = parabrisas(z(t) * 0.97, 0); return [p[0] + 1.4, 117.6 - 0.8 * Math.abs(2 * t - 1) ** 3, z(t)]; };
  const borde = (t) => [82.6, 117.6 - 3.8 * Math.abs(2 * t - 1) ** 4, z(t) * 0.995];
  d.entre(C, tira(30, base), tira(30, borde), 0.3).entre(I, tira(30, borde), tira(30, (t) => [82.6, 112, z(t) * 0.99]), 0);
  d.piel(T, tira(24, (t) => { const q = -62 + 124 * t, x = parabrisas(q, 0)[0]; return [[x + 2.6, 117.2, q], [81.4, 116.8, q], [81, 118.2, q], [x + 3, 118.8, q]]; }));
  for (let i = 0; i < 36; i++) d.caja(J.negroMate, [9, 0.3, 0.9], [73.6, 118.6, -52.5 + i * 3]); return d;
}
export const jlZocalo = par(() => { // estribo de la tina, bajo las dos puertas
  const d = new Moto(); d.lamina(C, contorno([[52, 49], [52, 56.4], [-114.6, 56.4], [-114.6, 49]], 1), (x, y) => [x, y, ancho(x, y) - 0.4], { canto: 8, paso: 8 }); return d.suave(I, [164, 8, 6], [-31, 54, 69], 1); });
export const jlPilarCentral = par(() => { // poste entre las dos puertas, hasta la cintura
  const d = new Moto(); d.piel(C, tira(14, (t) => { const y = 56 + 61.6 * t, z = ancho(-48, y) - 0.6; return [[-46.8, y, z], [-49.8, y, z], [-51, y, z - 9], [-45.6, y, z - 9]]; }));
  return d.suave(I, [12, 60, 5], [-48.3, 87, 66], 1.4).suave(I, [18, 5, 9], [-48.3, 58.6, 66], 1); });
// Hueco de la rueda trasera, mas alto que en la Sahara: [x, y] del borde.
const PASO_T = [[-68, 57], [-71.4, 66], [-86, 93], [-92, 96.8], [-98, 97.6], [-146, 97.6], [-153, 95.6], [-169, 80], [-173, 64]].map(([x, y]) => [x - LARGO, y]);
export const jlCostado = par((izq) => { // panel trasero, con la esquina
  const d = new Moto(), z = 62, f = contorno([[124, 117.6], [123.6, 84], [120, 69], [115.4, 57], ...PASO_T.map(([x, y]) => [-x, y]), [qAtras(z, 64), 64], [qAtras(z, 90), 90], [qAtras(z, 117.6), 117.6]], 1);
  if (izq) f.holes.push(huecoDe([[209.6, 97.4], [226.4, 97.4], [226.4, 112.6], [209.6, 112.6]], 4));
  d.lamina(C, f, esquina, { paso: 4.5, canto: 2, dentro: [-150, 85, 0] });
  const arriba = tira(30, (t) => esquina(124 + (qAtras(z, 117) - 124) * t, 117.6)); d.entre(C, arriba, arriba.map(([a, b, c]) => [Math.max(a, -230.5), b, Math.min(c, 70)]), 0);
  d.piel(I, tira(10, (t) => { const y = 58 + 59 * t, x = -124.4 + 8.4 * suave((84 - y) / 28), w = ancho(x, y); return [[x, y, w - 1], [x, y, w - 10], [x - 6, y, w - 10], [x - 8, y, w - 2]]; })); return d;
});
export const jlTapaGasolina = () => { // puerta negra con bisagra; mira hacia -z (lado izquierdo)
  const d = new Moto(); return d.suave(T, [17.4, 15.8, 1.6], [0, 0, 0.4], 3.4).suave(J.negroMate, [13.6, 12, 1], [0, 0, 1], 2.6).suave(T, [4, 2, 0.8], [-6.6, 0, 1.6], 0.3).geo(letrero('jl-fuel', 8, 3, (c, w, h) => texto(c, 'FUEL', w / 2, h / 2, 130, '#8d9194', { peso: 800, alinear: 'center' })), new THREE.PlaneGeometry(6, 2.2), [0.6, -3, 1.56]); };

// ---------- Frente ----------
const RANURAS = [-3, -2, -1, 0, 1, 2, 3].map((i) => i * 8.6);
export const FARO = [41, 90.6];
const Y0 = 75.4, Y1 = 101.6;
const ranura = (z, g = 0) => { // las ranuras de los extremos quedan mordidas por los faros
  const s = Math.sign(z) || 1, afuera = (y) => { const h = Math.abs(z) + 3 + g; if (Math.abs(z) < 25) return h; return Math.min(h, FARO[0] - Math.sqrt(Math.max(0, (12.4 - g) ** 2 - (y - FARO[1]) ** 2))); };
  const lado = tira(10, (t) => { const y = Y0 - g + (Y1 - Y0 + 2 * g) * t; return [s * afuera(y), y]; }), dentro = s * (Math.abs(z) - 3 - g);
  return [...lado, [dentro, Y1 + g], [dentro, Y0 - g]]; };
export function jlParrilla() { // siete ranuras y dos faros en una sola pieza pintada
  const d = new Moto(), alto = (z) => 109.4 - 3 * (z / 56) ** 2;
  const f = contorno([[-54, 66], [54, 66], [57, 76], [58.4, 96], [54.6, 104], ...[44, 30, 15, 0, -15, -30, -44].map((z) => [z, alto(z)]), [-54.6, 104], [-58.4, 96], [-57, 76]], 3);
  for (const z of RANURAS) f.holes.push(huecoDe(ranura(z), 1.6));
  lados((s) => f.holes.push(huecoDe(disco(10.6, [s * FARO[0], FARO[1]]), 0.1)));
  d.lamina(C, f, parrilla, { paso: 3.2, canto: 3.4, dentro: [100, 85, 0] });
  lados((s) => d.entre(C, tira(12, (t) => parrilla(s * 58, 68 + 34 * t)), tira(12, (t) => [164, 68 + 34 * t, s * 60.2]), 0.3)); return d; }
export function jlInsertoParrilla() { // panal negro detras de las ranuras
  const d = new Moto(); for (const z of RANURAS) { const g = (q, y) => { const p = parrilla(q, y); p[0] -= 2.8; return p; };
    d.lamina(J.negroMate, contorno(ranura(z, 0.4), 1.6), g, { canto: 0, paso: 5 });
    for (let i = 0; i < 9; i++) for (const k of i % 2 ? [-1.4, 1.4] : [0]) { const y = 77.4 + i * 2.85, p = g(z + k, y); if (Math.abs(z) > 25 && Math.abs(z + k) > 26.5) continue; d.geo(J.negroBrillante, new THREE.TorusGeometry(1.3, 0.24, 4, 6), [p[0] + 0.4, y, z + k], [0, 90, 0]); } } return d; }
export function jlBiselParrilla() { // marcos grises de las siete ranuras
  const d = new Moto(); for (const z of RANURAS) { const f = contorno(ranura(z, 0.05), 1.7); f.holes.push(huecoDe(ranura(z, -0.75), 1.2)); d.lamina(J.grisNeutro, f, parrilla, { canto: 2, paso: 4, alza: 0.25, dentro: [100, 85, 0] }); } return d; }
export function jlCofre() {
  const x0 = 83.4, x1 = 177, f = contorno([...tira(8, (t) => { const x = x0 + (x1 - 1 - x0) * t; return [x, cofreS(x, 104)]; }), [x1, cofreW(x1) - 6], [x1 + 0.6, 0], [x1, -cofreW(x1) + 6], ...tira(8, (t) => { const x = x1 - 1 - (x1 - 1 - x0) * t; return [x, -cofreS(x, 104)]; })], 1.2);
  lados((s) => f.holes.push(huecoDe(s > 0 ? SALIDA_AIRE(0.3) : SALIDA_AIRE(0.3).map(([x, z]) => [x, -z]).reverse(), 1.4)));
  const d = new Moto().lamina(C, f, cofre, { paso: 2.2, canto: 1.2, dentro: [130, 80, 0] });
  for (const z of [-40, 40]) d.piel(I, tira(10, (t) => { const x = 90 + 74 * t, y = cofre(x, z)[1] - 2.2; return [[x, y, z - 3], [x, y, z + 3], [x, y + 1.2, z + 4], [x, y + 1.2, z - 4]]; }));
  return d.suave(I, [5, 1.4, 110], [88, 112, 0], 0.4).suave(I, [4, 1.4, 78], [164, 106.6, 0], 0.4); }
const SALIDA_AIRE = (g = 0) => [[101 - g, 15 - g], [124 + g, 13.4 - g], [121 + g, 22 + g], [101 - g, 24 + g]];
export const jlSalidaCofre = par(() => { // rejilla negra del domo
  const d = new Moto().lamina(T, contorno(SALIDA_AIRE(), 1.4), cofre, { paso: 4, canto: 1.4, alza: -0.7, dentro: [130, 80, 0] });
  for (let i = 0; i < 6; i++) d.piel(J.negroBrillante, tira(4, (t) => { const x = 103.6 + i * 3.3, z = 15.4 + 6.8 * t, y = cofre(x, z)[1]; return [[x - 1.1, y - 0.6, z], [x + 1.1, y + 0.1, z], [x + 1.1, y + 0.4, z], [x - 1.1, y - 0.3, z]]; })); return d; });
export const jlCalcaCofre = (s) => { // RUBICON a lo largo del cofre; se lee desde cada costado
  const m = letrero(`jl-rubicon`, 50, 8, (c, w, h) => { c.lineJoin = 'round'; c.font = '900 68px Arial, sans-serif'; c.textAlign = 'center'; c.lineWidth = 9; c.strokeStyle = tinta('jlFilo', '#c3141b'); c.strokeText('RUBICON', w / 2, h / 2 + 3); texto(c, 'RUBICON', w / 2, h / 2 + 3, 68, tinta('jlCalca', '#1a1b1d'), { peso: 900, alinear: 'center' }); });
  const d = new Moto(); return d.piel(m, tira(10, (v) => tira(30, (u) => { const x = 104 + 46 * u, w = cofreW(x) - 5, p = cofre(s > 0 ? x : 254 - x, s * (w - 2.2 - 7.4 * v)); return [p[0], p[1] + 0.12, p[2]]; })), { tapas: false, cerrada: false }); };
export function jlSilenciadorCofre() { const d = new Moto(); return d.piel(J.aislante, tira(12, (t) => { const x = 92 + 72 * t; return tira(14, (u) => { const z = -34 + 68 * u; return [x, cofre(x, z)[1] - 3 - 0.4 * Math.sin(t * 25) * Math.sin(u * 20), z]; }); }), { tapas: false, cerrada: false }); }
const PASO_D = [[175.6, 86], [174, 90], [168.4, 97.4], [162, 101], [152, 102.8], [106, 103], [98, 101], [91.6, 95.4], [74, 68], [70.6, 58]];
export const jlGuardabarros = par(() => { // chapa junto al cofre y detras de la rueda
  const d = new Moto(), borde = (f, x1 = 174) => tira(30, (t) => f(83 + (x1 - 83) * t));
  d.entre(C, borde((x) => [x, 104.4, cofreW(x) + 0.7]), borde((x) => [x, x < 154 ? 101 : 86, cofreW(x) + 0.7]), 0);
  d.entre(C, borde((x) => [x, 101.8, cofreW(x) + 0.7], 154), borde((x) => [x, 101.2, Math.max(ancho(x, 98), 75)], 154), 0);
  return d.lamina(C, contorno([[66.4, 50], [66.4, 101.6], [98, 101], [94, 97], [73.6, 67], [70.6, 50]], 1), costado, { canto: 2, paso: 4, dentro: [90, 80, 0] }); });
export const jlSalidaGuarda = par(() => { // salida de aire negra detras de la rueda delantera
  const d = new Moto().lamina(T, contorno([[68.4, 88], [68.4, 98.4], [84, 98.4], [80.4, 88]], 1.6), costado, { canto: 1, paso: 4, alza: 0.7, dentro: [70, 80, 0] });
  for (let i = 0; i < 4; i++) d.suave(J.negroBrillante, [10.4 + i * 0.8, 0.7, 0.9], [75 + i * 0.4, 89.8 + i * 2.2, ancho(75, 92) + 1], 0.2); return d; });
// Aleta: techo plano sobre la rueda, con labio. borde: donde termina hacia afuera.
const seccion = (p, i, c) => { const [x, y] = p[i], a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]); let nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l; if (nx * (x - c[0]) + ny * (y - c[1]) < 0) { nx = -nx; ny = -ny; } return [x, y, nx, ny]; };
const aleta = (camino, z0, m, d, W = 95.4) => { const p = fina(camino.map(([x, y]) => [x, y, 0]), 80), c = [camino[0][0] > 0 ? EJE.del : EJE.tras, 58];
  return d.piel(m, p.map((_, i) => { const [x, y, nx, ny] = seccion(p, i, c), z = z0(x, y), w = W - 2 * suave(Math.abs(i / p.length - 0.5) * 6 - 2);
    return [[z, 0.4], [z + (w - z) * 0.5, 0.6], [w - 3, 0.5], [w - 0.8, -0.2], [w, -1.8], [w, -6.4], [w - 1.2, -6.8], [w - 1.8, -2.4], [w - 3.4, -1.2], [z, -1.2]].map(([q, h]) => [x + nx * h, y + ny * h, q]); })); };
const nace = (x, y) => (x > 98 ? cofreW(x) + 1 : ancho(x, y) - 0.4);
export const jlAletaDel = par(() => aleta(PASO_D, nace, T, new Moto()));
export const jlAletaTras = par(() => aleta(PASO_T.map(([x, y], i) => [x + (i < 4 ? 1 : -1) * 0.6, y + 0.8]), (x, y) => ancho(x, y) - 0.4, T, new Moto()));
export const jlGuardapolvo = par((tras) => { // plastico negro sobre la llanta
  const d = new Moto(), c = tras ? PASO_T.map(([x, y]) => [x, y - 1.6]) : PASO_D.map(([x, y]) => [x - (x > 121 ? 1.6 : -1.6), y - 1.8]), a = fina(c.map(([x, y]) => [x, y, 90]), 40);
  d.entre(T, a, a.map(([x, y]) => [x, y, tras ? 74 : 62]), 0); if (!tras) d.entre(T, a.map(([x, y]) => [x, y, 62]), a.map(([x, y], i) => { const k = Math.min(1, i / 10); return [x + (EJE.del - x) * 0.14 * k, Math.max(68, y - 14 * k), 61.4]; }), 0); return d; });
export const jlLuzAleta = par((parte) => { // luz diurna y direccional al frente de la aleta. 0: base; 1: guia de luz blanca; 2: direccional ambar
  const d = new Moto(), p = fina(PASO_D.map(([x, y]) => [x, y, 0]), 80), c = [EJE.del, 58], banda = (m, t0, t1, z0, z1, h0, h1) => d.piel(m, tira(8, (t) => { const [x, y, nx, ny] = seccion(p, Math.round((t0 + (t1 - t0) * t) * 80), c); return [[z0, h0], [z1, h0], [z1 - 0.3, h1], [z0 + 0.3, h1]].map(([z, h]) => [x + nx * h, y + ny * h, z]); }));
  if (!parte) return banda(J.negroBrillante, 0.03, 0.17, 73, 93, -0.8, 0.9); if (parte === 1) { banda(J.ledBlanco, 0.04, 0.065, 74, 92, 0.6, 1.5); banda(J.ledBlanco, 0.14, 0.165, 74, 92, 0.6, 1.5); return d; } return banda(J.ledAmbar, 0.072, 0.133, 74.4, 91.6, 0.5, 1.3); });
export const jlLateral = par(() => { const d = new Moto(), [x, y] = [163.4, 97.4]; return d.suave(J.ambarLente, [8.6, 2.4, 0.9], [x, y, 93.4], 0.5, [0, 0, -32]).suave(J.negroBrillante, [9.4, 3.2, 0.6], [x, y, 93], 0.5, [0, 0, -32]); });

// ---------- Parabrisas y techo ----------
const MARCO = (g) => { const w = (v) => parabrisasW(v) + 2.6 - g; return [[-w(g), g], [w(g), g], [w(ALTO_PB - g), ALTO_PB - g], [-w(ALTO_PB - g), ALTO_PB - g]]; };
export function jlMarcoParabrisas() { const f = contorno(MARCO(0), 3); f.holes.push(huecoDe(MARCO(5), 5)); const d = new Moto().lamina(C, f, parabrisas, { paso: 5, canto: 3.6, dentro: [0, 140, 0] });
  lados((s) => d.suave(J.negroBrillante, [2.4, 1.4, 3.6], [parabrisas(s * 30, 2)[0] + 1.4, parabrisas(0, 2)[1], s * 30], 0.4)); return d; }
export function jlParabrisas() { // con el sensor de lluvia y camara arriba, al centro
  const f = contorno(MARCO(4), 5.4), b = contorno(MARCO(4), 5.4), o = { dentro: [0, 140, 0] }; b.holes.push(huecoDe(MARCO(6.8), 4));
  return new Moto().lamina(J.vidrioA, f, parabrisas, { paso: 9, canto: 0.4, alza: -0.3, ...o }).lamina(J.negroBrillante, b, parabrisas, { paso: 6, canto: 0, alza: -0.25, ...o }).lamina(J.negroBrillante, contorno([[-9, 52], [9, 52], [12, 64], [-12, 64]], 3), parabrisas, { paso: 6, canto: 0, alza: -0.24, ...o }); }
export function jlAntena() { // hilos dentro del vidrio
  const d = new Moto(), en = (z, v) => { const p = parabrisas(z, v); return [p[0] - 0.5, p[1] - 0.3, p[2]]; };
  for (const v of [57.6, 59.6, 61.6]) d.tubo(J.cobre, tira(12, (t) => en(20 + 38 * t, v)), 0.09, 40, 5); return d.tubo(J.cobre, [en(20, 57.6), en(20, 61.6)], 0.09, 6, 5).suave(J.negro, [1.2, 3, 5], en(57, 63), 0.4); }
export const jlBisagraParabrisas = par(() => { const d = new Moto(), z = ancho(60, 116); return d.suave(C, [5, 9, 1.2], [61, 113.4, z + 0.5], 0.4).suave(C, [4.4, 9, 1.2], [57, 123, ancho(57, 122) + 0.1], 0.4, [0, 0, 36]).cil(C, 1.2, 3.6, [60, 118, z - 0.4], 'z', 22).perno([61, 111.4, z + 1.1], '+z', 0.5).perno([56.2, 124.4, ancho(57, 124) + 0.6], '+z', 0.45); });
const TX = [23.4, -38.6];
const panelT = (x0, x1, s0, fin) => contorno([[x1, s0], [x0, s0], [x0, 40], [x0 - 1.6, fin(x0) - 4], [x0 - 4, fin(x0)], [x1, fin(x1)]], 1);
export const jlPanelLibre = par(() => { const fin = (x) => techoS(x, 171.6); const d = new Moto().lamina(N, panelT(TX[0], TX[1], 0.3, fin), techo, { paso: 4, canto: 2.2, dentro: [-10, 120, 0] });
  return d.lamina(J.aislante, panelT(TX[0] - 3, -36, 2, (x) => fin(x) - 9), techo, { paso: 9, canto: 0.4, alza: -2.4, dentro: [-10, 120, 0] }); });
const cv = (q, y) => [q, cascoV(q, y)];
const VENTANA = [cv(129, 124), cv(129.4, 163), cv(132, 166), cv(213, 166), cv(220, 161), cv(226, 124)];
export function jlTechoRigido() { // casco trasero: cubre la segunda fila y la zona de carga
  const media = () => { const d = new Moto(), qc = (z) => qAtras(z, 172), f = contorno([cv(39, 171.6), [39, CASCO], [39, CASCO + CANTO], [qc(0), CASCO + CANTO], [qc(0), CASCO + 2], [qc(55), CASCO - 1], [qc(58.4), CASCO - 5], [qAtras(60, 140), 22], [qAtras(60, 119), -0.7], [124.6, -0.7], cv(124, 166), cv(119, 171.6)], 0.4);
    f.holes.push(huecoDe(VENTANA, 5)); d.lamina(N, f, casco, { paso: 4, canto: 2, dentro: [-140, 130, 0] });
    const g = tira(48, (t) => casco(39 + (qc(0) - 39) * t, CASCO + CANTO));
    d.piel(N, g.map((p) => tira(8, (u) => { const z = p[2] * (1 - u), x = p[0], k = Math.min(1, u * 3), b = techo(Math.max(x, -230.5), z)[1]; return [x, p[1] * (1 - k) + b * k, z]; })), { tapas: false, cerrada: false });
    for (const z of [18, 38]) d.piel(N, tira(24, (t) => { const x = -52 - 164 * t, y = techo(x, z)[1], h = 0.7 * Math.min(1, t * 12, (1 - t) * 12); return [[x, y - 0.4, z - 3.4], [x, y + h, z - 2.4], [x, y + h, z + 2.4], [x, y - 0.4, z + 3.4]]; })); return d; };
  return media().unir(media().espejo(), new THREE.Matrix4()); }
export const jlVentana = par(() => { const m = (g) => VENTANA.map(([q, v]) => [q + (q < 170 ? -g : g), v + (v < 20 ? -g : g)]), f = contorno(m(1.8), 6.4); f.holes.push(huecoDe(m(0.6), 5.4)); return new Moto().lamina(J.vidrioOsc, contorno(m(1.4), 6), casco, { paso: 8, canto: 0.4, alza: 0.3, dentro: [-140, 130, 0] }).lamina(J.hule, f, casco, { paso: 6, canto: 0.6, alza: 0.4, dentro: [-140, 130, 0] }); });
export const jlForroTecho = par(() => { const d = new Moto(); return d.piel(J.aislante, tira(26, (t) => { const x = -42 - 178 * t; return tira(10, (u) => { const p = techo(x, 50 * u); return [x, p[1] - 3, p[2]]; }); }), { tapas: false, cerrada: false }); });

// ---------- Puertas. tras: la de la segunda fila ----------
const PUERTA = [
  [[50.6, 57.6], [50.6, 117.6], [47, 122], [17.6, 166.4], [14, 170.4], [-42, 170.6], [-45.4, 167.6], [-46.4, 117.6], [-46.4, 60], [-44, 57.6]],
  [[-50.2, 57.6], [-50.2, 117.6], [-50.6, 167.6], [-53.4, 170.6], [-116, 170.6], [-121, 166.6], [-123, 117.6], [-122.6, 84], [-119, 69.4], [-114.4, 57.6]]];
const VIDRIO = [
  [[44, 118.4], [16, 163.4], [13.4, 165.4], [-39, 165.4], [-41, 163.4], [-41.8, 118.4]],
  [[-55, 118.4], [-55.2, 163.4], [-57.4, 165.4], [-113.6, 165.4], [-116.2, 163], [-117.8, 118.4]]];
const MEDIO = [0, -86];
const zP = (x, y, m = 0) => [x, y, ancho(x, y) + 0.3 - m];
const encoge = (pts, cx, k, dy = 0) => pts.map(([x, y]) => [cx + (x - cx) * k, y + (y < 100 ? dy : 0)]);
export const jlPuerta = par((tras) => {
  const t = +!!tras, cx = MEDIO[t], o = { dentro: [cx, 100, 0] }, f = contorno(PUERTA[t], 2.2); f.holes.push(huecoDe(VIDRIO[t], 2.4)); const d = new Moto().lamina(C, f, (x, y) => zP(x, y), { paso: 4, canto: 3.4, ...o });
  // Pliegue estampado que sigue el contorno
  d.lamina(C, contorno(t ? [[-54.4, 63], [-54.4, 111], [-118, 111], [-117.8, 86], [-114.4, 72], [-110.6, 63]] : [[46, 63], [46, 111], [-42, 111], [-42, 63]], 4), (x, y) => zP(x, y), { paso: 6, canto: 0.7, alza: 0.5, ...o });
  const g = contorno(encoge(PUERTA[t].filter(([, y]) => y < 121), cx, 0.97, 1), 2); g.holes.push(huecoDe([[cx + 26, 72], [cx + 26, 102], [cx - 18, 102], [cx - 18, 72]], 5));
  const [a, b] = t ? [-50.4, -114] : [50, -46]; return d.lamina(I, g, (x, y) => zP(x, y, 7), { paso: 9, canto: 0.6, ...o }).entre(I, tira(8, (k) => zP(a + (b - a) * k, 57.8, 0.4)), tira(8, (k) => zP(a + (b - a) * k, 57.8, 7)), 0); });
export const jlVidrioPuerta = par((tras) => { const t = +!!tras, cx = MEDIO[t]; return new Moto().lamina(t ? J.vidrioOsc : J.vidrioA, contorno(VIDRIO[t].map(([x, y]) => [x + (x > cx ? 0.8 : -0.8), y + (y < 120 ? -2 : 0.8)]), 1), (x, y) => zP(x, y, 2.2), { paso: 9, canto: 0.4, dentro: [cx, 100, 0] }); });
export const jlBurletePuerta = par((donde, tras) => { // 0: contorno; 1: exterior del vidrio; 2: canal del vidrio
  const t = +!!tras, cx = MEDIO[t], d = new Moto();
  if (donde === 1) { const [a, b] = [VIDRIO[t].at(-1)[0], VIDRIO[t][0][0]]; return d.piel(J.hule, tira(10, (k) => { const p = zP(a + (b - a) * k, 117.4); return [[p[0], 116.4, p[2] - 0.4], [p[0], 116.4, p[2] + 0.7], [p[0], 118.6, p[2] + 0.6], [p[0], 118.6, p[2] - 0.4]]; })); }
  const c = contorno(donde ? VIDRIO[t] : PUERTA[t].map(([x, y]) => [x + (x > cx ? -1.6 : 1.6), y + (y < 60 ? 1.6 : y > 160 ? -1.6 : 0)]), 2).getPoints(6).map((p) => zP(p.x, p.y, donde ? 2.4 : 4.4)); const k = new THREE.CatmullRomCurve3(c.slice(0, -1).map((p) => new THREE.Vector3(...p)), true, 'centripetal'); return d.geo(J.hule, new THREE.TubeGeometry(k, 160, donde ? 0.7 : 0.85, 7, true)); });
export const jlBisagraTras = par((mitad) => { const d = new Moto(), z = ancho(-48, 90) + 0.6, X = -48.6; // 0: en el poste; 1: en la puerta trasera
  if (!mitad) return d.suave(C, [2.6, 5.6, 1], [-47.6, 0, z - 0.2], 0.4).cil(C, 1.25, 2.6, [X, -2, z + 0.8], 'y', 22).cil(J.acero, 0.4, 0.4, [-47.6, 1.2, z + 0.5], 'z', 12);
  return d.suave(C, [9.4, 5.6, 1], [-54, 0, z + 0.4], 0.4).cil(C, 1.25, 2.8, [X, 1, z + 0.8], 'y', 22).cil(J.acero, 0.5, 7, [X, 0, z + 0.8], 'y', 14).perno([-52.6, 0, z + 0.9], '+z', 0.55).perno([-56.4, 0, z + 0.9], '+z', 0.55); });

// ---------- Porton ----------
export function jlSoporteRepuesto() { // cruz de aluminio con la camara de reversa en el centro; las coordenadas x van desde la cara del porton
  const d = new Moto(), h = J.negroBrillante, x = atrasX(100) - 1, X = -264.4, Y = 110; d.suave(h, [2, 34, 40], [x - 1, 100, 0], 0.8);
  for (const [y, z] of [[86, -16], [86, 16], [114, -16], [114, 16]]) d.perno([x - 2, y, z], '-x', 0.8);
  lados((s) => d.piel(h, [[[x - 1, 90, s * 8], [x - 1, 117, s * 8], [x - 1, 117, s * 16], [x - 1, 90, s * 16]], [[X, Y - 7, s * 4], [X, Y + 7, s * 4], [X, Y + 7, s * 8], [X, Y - 7, s * 8]]])); d.cil(h, 8.4, 2, [X - 1, Y, 0], 'x', 36);
  for (let i = 0; i < 3; i++) { const a = Math.PI / 2 + Math.PI / 5 + [0, 2, 3][i] * TAU / 5; d.cil(J.zinc, 0.65, 7, [X - 4.6, Y + Math.sin(a) * 6.35, Math.cos(a) * 6.35], 'x', 14); }
  return d.tubo(h, [[x - 2, 115, 0], [-249, 134, 0], [-252, 150, 0], [-252, 156, 0]], 1.4, 40, 14); }

// ---------- Defensas y estribos ----------
const PLANTA = curva([[0, 195.3], [40, 194.6], [58, 192.6], [74, 186.4], [84, 179.6], [90, 174]]);
export function jlDefensa(parte) { // 0: cubierta; 1: biseles grises; 2: refuerzo; 3: placa inferior; 4: rejilla central
  const d = new Moto(); if (parte === 2) { d.piel(J.chasis, tira(20, (t) => { const z = -62 + 124 * t, x = PLANTA(Math.abs(z)) - 5; return [[x - 5, 51, z], [x, 51, z], [x, 62, z], [x - 5, 62, z]]; })); lados((s) => d.suave(J.chasis, [6, 14, 10], [185.6, 57, s * 38], 0.6)); return d; }
  if (parte === 3) return d.piel(J.galvanizado, tira(20, (t) => { const z = -42 + 84 * t, x = PLANTA(Math.abs(z)) - 5; return [[x - 1, 46.6, z], [x, 46.6, z], [x - 14, 37 + 3 * (z / 42) ** 4, z], [x - 15, 37 + 3 * (z / 42) ** 4, z]]; }));
  if (parte === 4) { for (let i = 0; i < 4; i++) d.piel(J.negroBrillante, tira(12, (t) => { const z = -27 + 54 * t, x = PLANTA(Math.abs(z)) - 1.6, y = 51 + i * 2.3; return [[x - 1.4, y, z], [x, y, z], [x, y + 0.8, z], [x - 1.4, y + 0.8, z]]; })); return d.piel(J.negroMate, tira(12, (t) => { const z = -28 + 56 * t, x = PLANTA(Math.abs(z)) - 3; return [[x, 49.6, z], [x + 0.3, 49.6, z], [x + 0.3, 60, z], [x, 60, z]]; })); }
  const cara = (z, y) => [PLANTA(Math.abs(z)) + 0.2, y, z];
  if (parte === 1) { const marco = contorno([[-31, 48.6], [31, 48.6], [33, 55], [31, 61], [-31, 61], [-33, 55]], 2), m = { canto: 1.6, paso: 5, alza: 0.4, dentro: [150, 55, 0] }; marco.holes.push(huecoDe([[-28.6, 50.2], [28.6, 50.2], [30.4, 55], [28.6, 59.4], [-28.6, 59.4], [-30.4, 55]], 1.6)); d.lamina(J.grisNeutro, marco, cara, m);
    lados((s) => { const p = [[42, 48], [60, 48.6], [63.6, 55], [60, 62], [42, 62], [39.6, 55]].map(([z, y]) => [s * z, y]); if (s < 0) p.reverse(); const f = contorno(p, 2.4); f.holes.push(huecoDe(disco(6.6, [s * 51, 55.2]), 0.1)); d.lamina(J.grisNeutro, f, cara, m); }); return d; }
  const sec = (z) => { const a = Math.abs(z), x = PLANTA(a), k = suave((a - 62) / 24), alza = 2.4 * suave((38 - a) / 8), y1 = 66 + alza - 2 * k, y0 = 46.4 + 7 * k; return [[x - 13, y1 - 0.4, z], [x - 4, y1, z], [x - 1.2, y1 - 1, z], [x, y1 - 3.4, z], [x + 0.2, 56, z], [x - 0.2, y0 + 3, z], [x - 1.6, y0 + 0.8, z], [x - 5, y0, z], [x - 13, y0 + 0.6, z]]; };
  d.piel(T, tira(90, (t) => sec(-90 + 180 * t))); return d; }
export const jlGancho = () => { const d = new Moto(), r = J.rojoGancho; return d.tubo(r, [[-6, -1, 0], [-1, 0, 0], [3, 1.2, 0], [5.6, 4.6, 0], [3, 7.4, 0], [-1, 6, 0]], 1.35, 40, 14).suave(r, [10, 1.8, 5], [-6, -1.8, 0], 0.5).perno([-8, -0.9, 0], '+y', 0.7).perno([-4, -0.9, 0], '+y', 0.7); };
export function jlDefensaTras(parte) { // 0: cubierta; 1: refuerzo; 2: biseles grises
  const d = new Moto(), P = curva([[0, -257.4], [60, -257], [76, -254], [88, -245]]); if (parte === 1) { d.suave(J.chasis, [4, 10, 128], [-249.5, 56, 0], 0.8); lados((s) => d.suave(J.chasis, [8, 9, 6], [-246.5, 57, s * 38], 0.6)); return d; }
  if (parte === 2) { lados((s) => { const p = [[62, 50.6], [79, 52.4], [81, 57], [79, 61], [62, 61], [59.6, 56]].map(([z, y]) => [s * z, y]); if (s < 0) p.reverse(); const f = contorno(p, 1.8); f.holes.push(huecoDe(p.map(([z, y]) => [s * 70.4 + (z - s * 70.4) * 0.76, 56 + (y - 56) * 0.66]), 1.4)); const g = (z, y) => [P(Math.abs(z)) - 0.2, y, z], o = { paso: 5, dentro: [-200, 56, 0] }; d.lamina(J.grisNeutro, f, g, { canto: 1.4, alza: 0.4, ...o }).lamina(J.rojoLente, contorno(p.map(([z, y]) => [s * 70.4 + (z - s * 70.4) * 0.72, 56 + (y - 56) * 0.6]), 1.2), g, { canto: 0.4, alza: 0.2, ...o }); }); return d; }
  const sec = (z) => { const a = Math.abs(z), x = P(a), k = suave((a - 66) / 20), y1 = 64.4, y0 = 46.6 + 5 * k; return [[x + 15, y1, z], [x + 3, y1, z], [x + 0.8, y1 - 1, z], [x, y1 - 3, z], [x, y0 + 3, z], [x + 1.2, y0 + 0.8, z], [x + 4, y0, z], [x + 13, y0 + 0.4, z]]; };
  d.piel(T, tira(80, (t) => sec(-88 + 176 * t))); for (let i = 0; i < 5; i++) d.suave(J.negroMate, [1, 0.5, 84], [-254 + i * 2.2, 64.6, 0], 0.15); return d; }
export const jlEstribo = par(() => { // riel de roca: caja de acero atornillada bajo las puertas
  const d = new Moto(), h = J.negroBrillante, x = (t) => 62 - 172 * t; d.piel(h, tira(40, (t) => { const k = suave(Math.min(t, 1 - t) * 22), z = 70 + 8.4 * k; return [[x(t), 41.4, z - 5], [x(t), 41.4, z + 1.6], [x(t), 43, z + 3], [x(t), 48, z + 3], [x(t), 49.6, z + 1.6], [x(t), 49.6, z - 5]]; }));
  for (let i = 0; i < 5; i++) d.suave(h, [7, 1, 26], [50 - i * 37, 49.8, 60], 0.3).perno([50 - i * 37, 49, 51], '-y', 0.6); for (let i = 0; i < 6; i++) d.suave(J.negroMate, [15, 2.4, 0.3], [46 - i * 28, 45.6, 81.4], 0.8); return d; });

// ---------- Luces ----------
export const jlFaro = (parte) => { // faro LED. 0: cuerpo con dos proyectores; 1: lente; 2: aro; 3: anillo de luz diurna. Mira hacia +x
  const d = redonda(), R = 9.3; if (parte === 1) return d.tornoSuave(J.lente, [[R, 0], [R * 0.9, 1.5], [R * 0.5, 2.4], [0, 2.7]], [0, 0, 0], 'x', 52);
  if (parte === 2) return d.torno(J.negroBrillante, [[R + 1.1, -0.8], [R + 1, 0.6], [R - 0.1, 1.1], [R - 0.6, 0]], [0, 0, 0], 'x', 60);
  if (parte === 3) return d.torno(J.ledBlanco, [[R - 0.7, -0.5], [R - 0.7, 0.3], [R - 1.7, 0.4], [R - 1.7, -0.5], [R - 0.7, -0.5]], [0, 0, 0], 'x', 60);
  d.torno(J.negro, [[R + 0.2, -0.3], [R, -4.4], [R * 0.7, -8], [2.4, -9], [0, -9]], [0, 0, 0], 'x', 44).cil(J.negroMate, R - 0.4, 0.4, [-3.4, 0, 0], 'x', 44);
  for (const y of [3.4, -3.4]) d.torno(J.cromo, [[3, -3], [3, -1], [2.7, -0.9], [2.7, -3]], [0, y, 0], 'x', 34).geo(J.lente, new THREE.SphereGeometry(2.6, 26, 16), [-2, y, 0]).cil(J.reflector, 2.3, 0.3, [-2.9, y, 0], 'x', 28);
  for (let i = 0; i < 7; i++) d.caja(J.aluminio, [3, 0.4, 10], [-10, -3 + i, 0]); return lateralesFaro(d); };
const lateralesFaro = (d) => { lados((s) => { d.suave(J.cromo, [0.8, 10, 0.7], [-2.4, 0, s * 5], 0.3); for (let i = 0; i < 4; i++) d.suave(J.reflector, [0.7, 1.4, 1.4], [-2.6, -2.7 + i * 1.8, s * 6.6], 0.2); }); return d; };
export const jlLuzTras = par((parte) => { // farol LED. 0: base; 1: lente rojo con el anillo; 2: lente de reversa
  const d = new Moto(), x = atrasX(97) - 0.2, z = 69.8, F = (k, r) => contorno([[z - 7.2, 85.4], [z + 7.2, 85.4], [z + 7.2, 109], [z - 7.2, 109], [z - 7.2, 102], [z - 4.8, 100], [z - 4.8, 94.4], [z - 7.2, 92.4]].map(([a, b]) => [z + 0.4 + (a - z - 0.4) * k, 91 + (b - 97.2) * k]), r);
  const plano = (m, f, x0, x1, b) => d.en([0, 0, 0], [0, -90, 0], (q) => q.extr(m, f, x0, x1, b));   // el dibujo local z queda hacia -x
  if (!parte) return plano(J.negroBrillante, F(1.05, 2), -x - 1, -x + 5, 0.8);
  if (parte === 1) { const f = F(0.94, 1.8); f.holes.push(new THREE.Path(F(0.66, 1.4).getPoints(8).reverse())); plano(J.ledRojo, f, -x + 5, -x + 6.2, 0.4); return plano(J.rojoLente, contorno([[z - 2.2, 91.4], [z + 4.6, 91.4], [z + 4.6, 98.2], [z - 2.2, 98.2]], 1), -x + 5, -x + 5.8, 0.3); }
  return plano(J.blancoLente, contorno([[z - 2.2, 83.8], [z + 4.6, 83.8], [z + 4.6, 90.4], [z - 2.2, 90.4]], 1), -x + 5, -x + 5.8, 0.3); });
export function jlPlumilla(z0) { // brazo y hule, acostados sobre el parabrisas
  const d = new Moto(), en = (z, v, k) => { const p = parabrisas(z, v); return [p[0] + k, p[1] + k * 0.7, z]; }, p = parabrisas(z0, 0);
  d.cil(J.negroMate, 1.6, 3, [p[0] + 5, 119.6, z0], 'y', 22).tubo(J.negroMate, [[p[0] + 5, 121.2, z0], en(z0 + 4, 5, 2.6), en(z0 + 17, 6.6, 1.8)], 0.75, 30, 10);
  return d.tubo(J.hule, tira(8, (t) => en(z0 - 7 + 46 * t, 6.4 + 1.6 * t, 0.9)), 0.62, 40, 8); }
