// Mecanica del Jeep Wrangler Rubicon 2026: caja automatica 850RE, bastidor largo, eje trasero flotante y ruedas.
import * as THREE from 'three';
import { contorno, circulo, rect, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { lazo, cinta } from './../santafe/motor.js';
import { ACC, ZB } from './../jeep/motor.js';
import { MONTAJES } from './../jeep/chasis.js';
import { J, Moto, par, lados, redonda, curva, EJE, LARGO, RA, RL, ZC } from './medidas.js';

const TAU = Math.PI * 2, COLOR = J.fundicionClara, H = J.chasis;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const vuelta = (n, f) => Array.from({ length: n }, (_, i) => f(i / n * TAU, i));

// ---------- Motor: lo que cambia por la direccion electrohidraulica y la caja automatica ----------
export function jlCorrea() { const v = (k, s = 1, r = 0) => [ACC[k][0], ACC[k][1], ACC[k][2] + r, s]; return cinta(new Moto(), J.hule, lazo([[0, 0, 7.6, 1], v('alternador'), v('loca', -1, 0.45), v('bombaAgua'), v('aire'), v('tensor', -1, 0.45)]), ZB + 0.1, ZB + 3.1, 0.42); }
export function jlPlacaFlexible() { // disco delgado con corona dentada para el arranque
  const d = redonda(), s = conHuecos(circulo(14.6), hueco(2.2), ...vuelta(6, (a) => hueco(2.2, ...polar(9.6, a))), ...vuelta(8, (a) => hueco(0.55, ...polar(3.6, a + 0.2)))); d.extr(J.acero, s, -20.7, -20.3, 0, 30).engrane(J.hierro, 132, 15.6, -21.2, -20, [0, 0], 14.4, { alto: 0.36 });
  for (const a of vuelta(8, (t) => t + 0.2)) d.perno([...polar(3.6, a), -20.7], '-z', 0.5); return d; }

// ---------- Convertidor de par y caja 850RE, en el marco del motor ----------
export function jlConvertidor(parte) { // 0: tapa con embrague de bloqueo; 1: turbina; 2: estator; 3: impulsor
  const d = redonda(), alabes = (n, r0, r1, z0, z1, giro, m) => { for (let i = 0; i < n; i++) d.en([0, 0, 0], [0, 0, i * 360 / n], (q) => q.piel(m, tira(5, (t) => { const r = r0 + (r1 - r0) * t, h = Math.sin(Math.PI * (0.18 + 0.64 * t)), a = giro * t; const [x, y] = polar(r, a); return [[x, y - 0.06, z0], [x, y + 0.06, z0], [x, y + 0.06, z0 + (z1 - z0) * h], [x, y - 0.06, z0 + (z1 - z0) * h]]; }))); };
  if (!parte) { d.torno(J.oscuroMetal, [[1.8, -20.9], [2.2, -20.9], [2.2, -21.8], [9, -22], [13.2, -23], [14, -24.6], [14, -29], [13.6, -29], [13.6, -24.8], [12.8, -23.5], [9, -22.5], [1.8, -22.4]], [0, 0, 0], 'z', 64); for (const [r, z] of [[12.4, -24.2], [12.2, -24.9]]) d.extr(J.balata, conHuecos(circulo(r), hueco(9.4)), z - 0.3, z, 0, 40); for (let i = 0; i < 6; i++) d.en([...polar(6.4, i * TAU / 6), -24.4], [0, 0, i * 60], (q) => q.resorte(J.cuadro, 0.7, -1.6, 1.6, 6, 0.2)); for (let i = 0; i < 4; i++) d.cil(J.zinc, 0.7, 1.2, [...polar(12, i * TAU / 4), -22.6], 'z', 16); return d; }
  if (parte === 1) { d.tornoSuave(J.acero, [[2.4, -26], [5, -25.8], [9, -26], [12.2, -27.2], [13, -29]], [0, 0, 0], 'z', 56).buje(J.hierro, 2.6, 1.6, -28.4, -25.4); alabes(29, 5.4, 12.6, -29, -26.4, 0.5, J.acero); return d; }
  if (parte === 2) { d.buje(COLOR, 3.6, 2.4, -30.6, -28.8).buje(COLOR, 7.2, 6.7, -30.6, -28.8).rodamiento(2.4, 1.7, -30.4, -29); for (let i = 0; i < 17; i++) d.en([0, 0, -29.7], [0, 0, i * 360 / 17], (q) => q.caja(COLOR, [3.2, 0.3, 1.6], [5.2, 0, 0], [38, 0, 0])); return d; }
  d.tornoSuave(J.oscuroMetal, [[13.9, -29], [14, -30.4], [13, -33], [10, -35], [6, -35.6], [3, -35.4]], [0, 0, 0], 'z', 64).buje(J.hierro, 2.6, 2.1, -38.4, -35.2); alabes(31, 5.4, 13, -30.4, -34.4, -0.5, J.acero); return d; }
const RB = 12.6;
const anilloCaja = (r, z, k = 1) => vuelta(56, (a) => { const [x, y] = polar(r, a); return [x * k, Math.max(y, -RB * k), z]; });
export function jlCarcasaCaja() { // una sola pieza de aluminio: campana y cuerpo
  const d = new Moto(), p = [[18.6, -19.6], [18.8, -20.8], [17.4, -21.6], [16.8, -29], [15.4, -36], [14, -40], [13.8, -62], [13.2, -76], [12.6, -86], [11.4, -91], [10.2, -94.4]];
  const campana = (r, z) => vuelta(56, (a) => { const [x, y] = polar(r, a), m = Math.min(1, Math.max(0, (-36 - z) / 5)); return [x, Math.max(y, -RB - (1 - m) * 7), z]; });
  d.piel(COLOR, p.map(([r, z]) => campana(r, z)), { tapas: false }).piel(COLOR, [...p].reverse().map(([r, z]) => campana(r - 0.7, z)), { tapas: false });
  for (let i = 0; i < 11; i++) { const a = i * TAU / 11 + 0.3; d.cil(COLOR, 1.4, 2.2, [...polar(18, a), -20.8], 'z', 16).perno([...polar(18, a), -21.9], '-z', 0.6); }
  for (let i = 0; i < 9; i++) { const a = rad(-20 + i * 27.5); d.en([0, 0, 0], [0, 0, -20 + i * 27.5], (q) => q.piel(COLOR, [[14.4, -38], [14.2, -62], [13.6, -76], [12.8, -88]].map(([r, z]) => [[r - 1, -0.35, z], [r + 0.2, -0.35, z], [r + 0.2, 0.35, z], [r - 1, 0.35, z]]))); }
  for (const z of [-46, -54, -62, -70, -78]) d.piel(COLOR, vuelta(40, (a) => { const [c, s] = [Math.cos(rad(-22) + a * 224 / 360), Math.sin(rad(-22) + a * 224 / 360)], r = 14.1 - Math.max(0, -62 - z) * 0.05; return [[c * r, s * r, z - 0.3], [c * (r + 0.4), s * (r + 0.4), z - 0.3], [c * (r + 0.4), s * (r + 0.4), z + 0.3], [c * r, s * r, z + 0.3]]; }));
  lados((q) => d.piel(COLOR, [-40, -87].map((z) => [[14.6, -RB - 0.4], [13.7, -2], [12.7, -2], [13.4, -RB - 0.4]].map(([x, y]) => [q * x, y, z])))); // faldas que bajan hasta el carter
  for (const z of [-40, -86]) d.caja(COLOR, [28, 9, 1], [0, -RB + 4.2, z]);
  return d.extr(COLOR, conHuecos(circulo(10.6), hueco(5.6)), -94.5, -93.6, 0.2, 40).en([0, -RB, -63], [90, 0, 0], (q) => q.extr(COLOR, (() => { const s = rect(29.4, 47.6, 3); s.holes.push(new THREE.Path(rect(26, 44, 2.4).getPoints(6).reverse())); return s; })(), 0, 0.6, 0.1)); }
export function jlValvulas() { // cuerpo de valvulas con la computadora de la caja
  const d = new Moto(); d.suave(J.aluminio, [22, 2, 38], [0, 0, 0], 0.5); for (let i = 0; i < 9; i++) d.cil(COLOR, 0.9, 21, [0, 1.2, -16 + i * 4], 'x', 16).cil(J.aceroPulido, 0.6, 0.6, [10.8, 1.2, -16 + i * 4], 'x', 14);
  for (let i = 0; i < 6; i++) d.caja(J.oscuroMetal, [20, 0.1, 0.5], [0, -1.05, -15 + i * 6]); return d; }
export function jlModuloCaja() { const d = new Moto(); return d.suave(J.negro, [13, 1.8, 22], [0, 0, 0], 0.6).suave(J.aluminio, [9, 0.5, 14], [0, -1, -1], 0.2).cil(J.negro, 2, 6, [6.4, 1.4, 12.6], 'z', 24).cil(J.negroMate, 1.6, 0.4, [6.4, 1.4, 15.7], 'z', 24); }
export const jlSolenoide = () => { const d = redonda(); return d.cil(J.oscuroMetal, 1.25, 2.4, [0, 0, 0], 'x', 24).cil(J.aceroPulido, 0.8, 2, [2, 0, 0], 'x', 20).aro(J.hule, 0.8, 0.12, [2.4, 0, 0], 'x', 20).suave(J.negro, [1.2, 1, 1.2], [-1.6, 0.6, 0], 0.2); };
export function jlCarterCaja() { // bandeja de acero con trece tornillos
  const d = new Moto(), c = (y, k, b) => contorno([[-14 * k, 23.4 - b], [14 * k, 23.4 - b], [14 * k, -23.4 + b], [-14 * k, -23.4 + b]], 3).getPoints(6).map((p) => [p.x, y, p.y]);
  d.piel(J.cuadro, [c(0, 1.04, -0.6), c(-0.5, 1.04, -0.6), c(-0.6, 0.94, 1.2), c(-4.9, 0.9, 1.8), c(-6.3, 0.84, 3), c(-6.5, 0.6, 9), c(-6.5, 0.02, 23)]); for (const x of [-14, 14]) for (let i = 0; i < 5; i++) d.perno([x, -0.5, -20 + i * 10], '-y', 0.42); for (const z of [-23.2, 23.2]) for (const x of z > 0 ? [-6, 6] : [0]) d.perno([x, -0.5, z], '-y', 0.42);
  for (let i = 0; i < 4; i++) d.suave(J.cuadro, [18, 0.6, 1.4], [0, -6.6, -13 + i * 8], 0.3); return d.cil(J.zinc, 1.2, 1, [7, -6.9, 16], 'y', 6); }
export function jlFiltroCaja() { const d = new Moto(); return d.suave(J.negro, [17, 1.4, 22], [0, 0, 0], 0.7).suave(J.negroMate, [11, 0.5, 14], [0, -0.9, 0], 0.2).cil(J.negro, 1.8, 2.6, [3, 1.6, 8], 'y', 24).aro(J.hule, 1.8, 0.2, [3, 2.6, 8], 'y', 24); }

// ---------- Bastidor largo ----------
const aJK = (x) => (x > 40 ? x : x < -40 - LARGO ? x + LARGO : 40 - (40 - x) * 80 / (80 + LARGO)); // misma curva del larguero, estirada al centro
const LARGUERO = ((f) => (x) => f(aJK(x)))(curva([[-192, 59], [-170, 60], [-145, 61], [-115, 61], [-92, 57], [-70, 50.5], [-40, 49.5], [40, 49.5], [66, 51], [90, 56.5], [115, 60], [150, 58.6], [180, 58]]));
const ALTO = ((f) => (x) => f(aJK(x)))(curva([[-192, 4.6], [-120, 5], [-60, 6.2], [60, 6.2], [110, 5.2], [180, 5]]));
export const APOYOS_JL = [[158, 42], [62, 48], [-12, 48], [-96, 48], [-230.5, 44]];
export function jlChasis() {
  const d = new Moto(), B = -LARGO, caja = (x0, x1, y, h, w) => d.suave(H, [x1 - x0, h, w], [(x0 + x1) / 2, y, 0], 0.8);
  lados((s) => {
    d.piel(H, tira(76, (t) => { const x = -192 + B + (374 - B) * t, y = LARGUERO(x), h = ALTO(x), z = s * 38, w = 3.6; return [[x, y - h, z - w + 0.6], [x, y - h, z + w - 0.6], [x, y - h + 0.6, z + w], [x, y + h - 0.6, z + w], [x, y + h, z + w - 0.6], [x, y + h, z - w + 0.6], [x, y + h - 0.6, z - w], [x, y - h + 0.6, z - w]]; }));
    d.caja(H, [0.8, 13, 12], [182.4, 58, s * 38]);
    for (const [x, y0, z] of [[EJE.del, 73, 49], [EJE.tras, 70, 48]]) {
      d.torno(H, [[7.6, y0], [7.6, y0 + 0.8], [6.6, y0 + 5], [0, y0 + 5]], [x, 0, s * z], 'y', 36);
      const y = LARGUERO(x); d.piel(H, [[[x - 7, y - 3, s * 41], [x + 7, y - 3, s * 41], [x + 7, y + 4, s * 41], [x - 7, y + 4, s * 41]], [[x - 6, y0, s * (z + 4)], [x + 6, y0, s * (z + 4)], [x + 5, y0 + 5, s * (z + 4)], [x - 5, y0 + 5, s * (z + 4)]]]);
    }
    d.suave(H, [5, 22, 5], [103, 72, s * 45], 0.8).suave(H, [7, 1, 12], [104.6, 83, s * 48], 0.3);
    for (const [x, y, z] of [[60, 42, 40], [-62 + B, 42, 40], [74, 53, 30], [-76 + B, 55, 30]]) for (const k of [-3.2, 3.2]) d.caja(H, [8, z > 35 ? 10 : 8, 0.7], [x, y + (z > 35 ? 1.6 : 0), s * (z + k)]);
    for (const x of [74, -76 + B]) d.caja(H, [8, 8, 0.7], [x, LARGUERO(x) + 1, s * 34]).caja(H, [8, 1, 9], [x, LARGUERO(x) + 4, s * 31]);
    for (const [x, z] of APOYOS_JL) d.placa(H, contorno([[x - 6, 40], [x + 6, 40], [x + 4, z + 4], [x - 4, z + 4]].map(([a, b]) => [a, -s * b]), 1.4), LARGUERO(x) + ALTO(x) - 4.4, LARGUERO(x) + ALTO(x) - 3.4, 0.1);
  });
  for (const [a, b, y, h, w] of [[171, 178, 58.6, 8, 72], [144, 151, 54.6, 4.6, 72], [62, 68, 47.6, 3.4, 72], [-64, -58, 47.8, 4, 72], [-68 + B, -62 + B, 55.6, 4.4, 72], [-116 + B, -109 + B, 66, 5, 72], [-192 + B, -186 + B, 59, 9.4, 78]]) caja(a, b, y, h, w);
  d.tubo(H, [[-112 + B, 68, -32], [-112 + B, 74, -30], [-112 + B, 74, 30], [-112 + B, 68, 32]], 2.2, 40, 16);
  d.caja(H, [8, 9, 0.8], [133, 60, -31]).caja(H, [8, 9, 0.8], [133, 60, -36]).caja(H, [8, 9, 0.8], [-127 + B, 57, 31]).caja(H, [8, 9, 0.8], [-127 + B, 57, 36]);
  return d.suave(H, [22, 5, 5], [-261, 52, 0], 0.4).suave(H, [4, 7, 7], [-271, 52, 0], 0.5).suave(H, [6, 5, 62], [-249, 51, 0], 0.5); } // con el enganche de remolque
export function jlCaballetes() { const d = new Moto(); // torres que sostienen el bastidor mientras no tiene ruedas
  for (const x of [152, -216]) lados((s) => { const y = LARGUERO(x) - ALTO(x), p = (h, w) => [[x + w, h, s * 38 + w], [x - w, h, s * 38 + w], [x - w, h, s * 38 - w], [x + w, h, s * 38 - w]]; d.piel(J.amarillo, [p(-1.5, 13), p(30, 4.4)]).cil(J.acero, 1.9, y - 26, [x, (y + 26) / 2, s * 38], 'y', 18).suave(J.acero, [6, 1.6, 9], [x, y - 0.8, s * 38], 0.4); }); return d; }

// ---------- Eje trasero flotante: la carga va en la maza y no en el semieje ----------
export const jlPuntaTras = par(() => { const d = redonda(); d.redonda = false; return d.extr(J.hierro, conHuecos(circulo(6.6), hueco(2.2), ...vuelta(6, (a) => hueco(0.5, ...polar(5.6, a)))), 66.2, 67.6, 0.1, 36).torno(J.aceroPulido, [[2.2, 67.6], [3.9, 67.6], [3.5, 69.4], [3.1, 69.6], [3.1, 78], [2.8, 78.2], [2.8, 82.4], [2.2, 82.4], [2.2, 67.6]], [0, 0, 0], 'z', 40).engrane(J.aceroPulido, 60, 2.86, 82.4, 84, [0, 0], 2.2, { alto: 0.12 }); });
export const jlMazaTras = par(() => { const d = new Moto(); d.torno(J.hierro, [[3.9, 70], [5.2, 70], [5.4, 78], [6, 80], [8.3, 80.6], [8.3, 83], [3.5, 83], [3.5, 88.6], [2.6, 88.6], [2.6, 86], [3.1, 85.4], [3.1, 80], [3.9, 79.6], [3.9, 70]], [0, 0, 0], 'z', 52); for (let i = 0; i < 5; i++) d.cil(J.zinc, 0.7, 5, [...polar(6.35, i * TAU / 5 + Math.PI / 2), 85.4], 'z', 12); return d; });
export const jlSemiejeTras = par(() => { const d = new Moto(); d.cil(J.aceroPulido, 1.75, 78, [0, 0, 49], 'z', 30).engrane(J.aceroPulido, 32, 1.85, 9, 15, [0, 0], 0.8, { alto: 0.18 }).torno(J.hierro, [[1.75, 88], [3.45, 88.6], [3.45, 89.8], [1.4, 89.8], [1.2, 90.4], [0, 90.4]], [0, 0, 0], 'z', 44); for (let i = 0; i < 6; i++) d.perno([...polar(2.6, i * TAU / 6), 89.8], '+z', 0.34); return d; });

// ---------- Ruedas. z = 0 es la cara que apoya en la maza; + hacia afuera ----------
export function jlRin() { // 17 x 7.5 pulgadas: cinco pares de rayos maquinados con cavidades negras
  const d = redonda(), z = (v) => ZC + v, K = J.negroBrillante, M = J.rinPulido;
  d.torno(K, [[RA + 1.7, 9.6], [RA + 0.1, 9.2], [RA - 0.2, 6.6], [RA - 1.5, 4], [RA - 2.2, -2], [RA - 1.4, -7], [RA, -9.4], [RA + 1.7, -9.6], [RA + 1.7, -10.1], [RA - 0.6, -10], [RA - 2, -7], [RA - 2.9, -2], [RA - 2.2, 4.6], [RA - 1, 7.6]].map(([r, v]) => [r, z(v)]), [0, 0, 0], 'z', 96);
  d.torno(M, [[RA - 0.6, z(8.6)], [RA + 0.4, z(9.9)], [RA + 1.6, z(10.1)], [RA + 1.8, z(9.7)]], [0, 0, 0], 'z', 96);
  const rayo = (m, s, k, dz) => (q) => q.piel(m, [[5.4, 1.1, 1.7, 3.6], [9, 1.9, 1.6, 4.6], [14, 3.4, 1.7, 5.6], [18.4, 5, 2, 6], [RA - 1, 6.3, 2.5, 6.2]].map(([x, c, w, v]) => { const y = s * c, h = w * k; return [[x, y - h, m === K ? v - 3.4 : v], [x, y - h, v + dz - 0.2], [x, y - h + 0.25, v + dz], [x, y + h - 0.25, v + dz], [x, y + h, v + dz - 0.2], [x, y + h, m === K ? v - 3.4 : v]]; }));
  for (let i = 0; i < 5; i++) d.en([0, 0, 0], [0, 0, i * 72 + 90], (q) => { lados((s) => { rayo(K, s, 1, 0)(q); rayo(M, s, 0.72, 0.3)(q); }); q.suave(K, [3, 7, 2.6], [RA - 3.4, 0, 4.4], 0.8); });
  for (let i = 0; i < 15; i++) d.cil(J.negroMate, 0.5, 0.5, [...polar(RA - 0.1, i * TAU / 15 + 0.1), z(9.4)], 'z', 6);
  return d.extr(K, conHuecos(circulo(8.6), hueco(3.58), ...vuelta(5, (a) => hueco(1.25, ...polar(6.35, a + Math.PI / 2 + TAU / 10)))), 0, 3.6, 0.5, 40).cil(K, 0.9, 1.6, [...polar(RA - 1.7, 1.2), 7.4], 'z', 12); }
export const jlTapaRin = () => { const d = redonda(); d.torno(J.negroBrillante, [[0, 5.2], [2.9, 5], [3.6, 4.2], [3.6, 0.6], [3.2, 0.6]], [0, 0, 0], 'z', 40).aro(J.rinPulido, 3, 0.12, [0, 0, 4.9], 'z', 40); for (let i = 0; i < 7; i++) d.caja(J.rinPulido, [0.24, 1.5, 0.1], [-1.5 + i * 0.5, 0, 5.22]); return d; };
export function jlLlanta() { // LT285/70 R17 todo terreno: bloques entrelazados y hombros marcados
  const d = redonda(), w = 28.5, h = RL - RA, p = [];
  for (const [u, v] of [[-0.35, 0.02], [-0.41, 0.1], [-0.49, 0.42], [-0.5, 0.58], [-0.48, 0.78], [-0.44, 0.91], [-0.3, 0.945], [0, 0.955], [0.3, 0.945], [0.44, 0.91], [0.48, 0.78], [0.5, 0.58], [0.49, 0.42], [0.41, 0.1], [0.35, 0.02]]) p.push([RA + h * v, u * w + ZC]);
  d.tornoSuave(J.hule, p, [0, 0, 0], 'z', 96); const n = 42, L = TAU * RL / n;
  for (let i = 0; i < n; i++) d.en([0, 0, ZC], [0, 0, i * 360 / n], (q) => {
    lados((s) => { q.caja(J.hule, [1.6, L * (i % 2 ? 0.78 : 0.66), w * 0.19], [RL - 0.95, s * L * 0.1, s * w * 0.37], [s * 4, -s * 10, 0]).caja(J.hule, [1.4, L * 0.52, w * 0.1], [RL - 0.7, -s * L * 0.18, s * w * 0.21], [s * 24, -s * 2, 0]).caja(J.hule, [1.4, L * 0.34, w * 0.17], [RL - 0.7, s * L * 0.24, s * w * 0.18], [-s * 30, 0, 0]);
      q.caja(J.hule, [i % 2 ? 4.8 : 3, L * 0.6, 0.8], [RL - (i % 2 ? 4.4 : 3.6), s * L * 0.1, s * w * 0.482], [0, -s * 9, 0]); });
    q.caja(J.hule, [1.4, L * 0.44, w * 0.16], [RL - 0.65, L * 0.24, w * 0.02], [28, 0, 0]).caja(J.hule, [1.4, L * 0.44, w * 0.16], [RL - 0.65, -L * 0.24, -w * 0.02], [-28, 0, 0]); });
  lados((s) => { for (const k of [0.24, 0.5]) d.aro(J.hule, RA + h * k, 0.2, [0, 0, ZC + s * w * (k < 0.3 ? 0.452 : 0.497)], 'z', 80); }); return d; }
