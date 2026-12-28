// Motor LS1: V8 a 90 grados de 5.7 litros. Origen en el centro del cigueñal; +z es el frente del auto,
// +y arriba y +x la izquierda del conductor. Bancada izquierda (vIzq): 1, 3, 5 y 7; derecha (vDer): 2, 4, 6 y 8.
// En los marcos de bancada, a = -1 (izquierda) o 1 (derecha) apunta al centro de la V.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { lazo, cinta } from './../santafe/motor.js';
import { C, Moto, DECK, lados, redonda } from './medidas.js';

const TAU = Math.PI * 2, A = C.fundicionClara, R = 4.95;
export const PASO_V = 11.18, CORRE_V = 1.2;    // distancia entre cilindros y corrimiento de cada bancada
const FILAS = [1.5, 0.5, -0.5, -1.5].map((k) => k * PASO_V), APOYOS = [2, 1, 0, -1, -2].map((k) => k * PASO_V);
const zc = (a) => FILAS.map((z) => z - a * CORRE_V);
const vuelta = (pts, r) => new THREE.Path(contorno(pts, r).getPoints(8).reverse());
const encoge = (pts, k, [cx, cy] = [0, 0]) => pts.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k]);
const girar = ([x, y], g) => [x * Math.cos(g) - y * Math.sin(g), x * Math.sin(g) + y * Math.cos(g)];
const enBanco = (a, p) => girar(p, rad(a < 0 ? -45 : 45));      // del marco de la bancada al del motor
const LARGO = 47, H0 = DECK + 0.14;
const PERNOS = [-1, 1].flatMap((s) => APOYOS.map((z) => [s * 5.9, z]));
const LEVAS = [0, 12.48];                      // centro del arbol de levas

// ---------- Bloque y tren alternativo ----------
export function cvBloque() {                   // de faldon profundo, con camisas de hierro
  const d = new Moto(), i = (p) => enBanco(-1, p), e = (p) => enBanco(1, p);
  const perfil = [e([-7, DECK]), e([7.2, DECK]), e([7.6, 13]), [0, 19.4], i([-7.6, 13]), i([-7.2, DECK]), i([7, DECK]), i([7, 9]), [12.4, -1], [12.4, -8], [-12.4, -8], [-12.4, -1], e([-7, 9])];
  APOYOS.forEach((z, k) => { const s = conHuecos(contorno(perfil, 1), hueco(3.5), hueco(2.8, ...LEVAS)), g = k === 0 || k === 4 ? 1.6 : 1.1; d.extr(A, s, z - g, z + g, 0.2); });
  for (const a of [-1, 1]) d.unir((() => {
    const q = new Moto(); q.placa(A, conHuecos(rect(14.4, LARGO, 1.2), ...zc(a).map((z) => hueco(R + 0.25, 0, -z)), ...PERNOS.map(([x, z]) => hueco(0.6, x, -z)), ...FILAS.map((z) => hueco(0.8, a * 5.9, -z))), DECK - 2.4, DECK, 0.1, 30);
    for (const s of [-1, 1]) q.caja(A, [0.9, 12, LARGO - 1], [s * 6.8, DECK - 8, 0]); for (const z of zc(a)) q.en([0, 0, z], [0, 0, 0], (c) => c.buje(C.hierro, R + 0.24, R, 9.6, DECK, [0, 0], 'y').buje(A, R + 0.8, R + 0.24, 9.6, DECK - 2, [0, 0], 'y')); for (const z of APOYOS) q.caja(A, [0.9, 10, 1], [-a * 7.4, DECK - 8, z]); return q;
  })(), new THREE.Matrix4().makeRotationZ(rad(a < 0 ? -45 : 45)));
  lados((s) => { d.caja(A, [1, 9.6, LARGO], [s * 12.2, -3.8, 0]); for (const z of APOYOS) d.caja(A, [1, 9, 1], [s * 12.9, -3.6, z]); d.suave(A, [2, 6, 8], [s * 13, 0, 3], 0.6); });
  for (let k = 0; k < 8; k++) { const t = k * TAU / 8 + 0.4, p = polar(18.4, t); if (p[1] > -10) d.cil(A, 1.3, 2, [p[0] * 0.98, p[1] * 0.92, -LARGO / 2 + 0.4], 'z', 16); }
  return Object.assign(d, { cajas: [[0, 8, 0, 24, 26, LARGO]] });
}
export const cvTapaBancada = () => { const s = new THREE.Shape(); s.moveTo(-8.6, 0); s.lineTo(-3.4, 0); s.absarc(0, 0, 3.4, Math.PI, 0, false); s.lineTo(8.6, 0); s.lineTo(8.6, -4); s.lineTo(6, -6.4); s.lineTo(-6, -6.4); s.lineTo(-8.6, -4); s.closePath(); const d = new Moto().extr(C.hierro, s, -1.2, 1.2, 0.15, 24); lados((k) => d.perno([k * 4.8, -6.3, 0], '-y', 0.75).perno([k * 7.4, -5, 0], '-y', 0.65).perno([k * 12.8, -2, 0], k > 0 ? '+x' : '-x', 0.55)); return d; };
const CARRERA = 4.6, MUNON = [45, 315, 135, 225];
export function cvCiguenal() {                 // de plano cruzado, con la rueda dentada del sensor atras
  const d = new Moto(); APOYOS.forEach((z, i) => d.cil(C.aceroPulido, 3.25, i === 0 || i === 4 ? 3.2 : 2.5, [0, 0, z], 'z', 40));
  FILAS.forEach((z, k) => { const a = rad(MUNON[k]); d.cil(C.aceroPulido, 2.67, 4.9, [...polar(CARRERA, a), z], 'z', 36); for (const s of [-1, 1]) { const g = Math.abs(z) < 7 ? 6.4 : 7.6, f = contorno([polar(5.4, a + 2.2), polar(g, a + 2.6), polar(g + 0.3, a + Math.PI), polar(g, a - 2.6), polar(5.4, a - 2.2), polar(7.2, a - 0.44), polar(7.2, a + 0.44)], 1.8); d.extr(C.hierro, f, z + s * 3.4 - 0.85, z + s * 3.4 + 0.85, 0.16, 18); } });
  d.engrane(C.oscuroMetal, 24, 8.6, -21, -20.2, [0, 0], 3, { alto: 0.7, recto: false });
  d.cil(C.aceroPulido, 2.4, 12, [0, 0, 29], 'z', 32).cil(C.aceroPulido, 4.6, 1.6, [0, 0, -24.8], 'z', 40).caja(C.aceroPulido, [0.5, 0.5, 7], [0, 2.5, 29]); for (let i = 0; i < 6; i++) d.cil(C.negroMate, 0.55, 0.1, [...polar(3.4, i * TAU / 6), -25.64], 'z', 12); return d;
}
const L = 15.5;
export function cvBiela() { const d = new Moto(); d.extr(C.oscuroMetal, contorno([[-1.9, -L + 2.6], [1.9, -L + 2.6], [1.1, -0.9], [-1.1, -0.9]], 0.3), -0.3, 0.3); lados((s) => d.extr(C.oscuroMetal, contorno([[s * 1.9, -L + 2.6], [s * 1.3, -L + 2.6], [s * 0.7, -0.9], [s * 1.1, -0.9]], 0.1), -0.8, 0.8)); d.buje(C.oscuroMetal, 1.9, 1.2, -1.15, 1.15); const s = new THREE.Shape(); s.absarc(0, -L, 3.55, 0, Math.PI, false); s.absarc(0, -L, 2.86, Math.PI, 0, true); d.extr(C.oscuroMetal, s, -1.15, 1.15, 0.1, 28); lados((k) => d.caja(C.oscuroMetal, [1.3, 1.7, 2], [k * 3.4, -L + 0.85, 0])); return d; }
export function cvTapaBiela() { const d = new Moto(), s = new THREE.Shape(); s.absarc(0, -L, 3.55, Math.PI, TAU, false); s.absarc(0, -L, 2.86, TAU, Math.PI, true); d.extr(C.oscuroMetal, s, -1.15, 1.15, 0.1, 28); lados((k) => d.caja(C.oscuroMetal, [1.3, 1.5, 2], [k * 3.4, -L - 0.8, 0]).perno([k * 3.4, -L - 1.55, 0], '-y', 0.5)); return d; }
const HP = 3.4;                                // del pasador a la cabeza del piston
export function cvPiston() { const d = redonda(), r = R - 0.03, y = HP, g = (a, b) => [[r, a], [r - 0.32, a], [r - 0.32, b], [r, b]]; d.torno(C.aluminio, [[4.2, -2], [r, -2], ...g(y - 2.2, y - 1.9), ...g(y - 1.35, y - 1.2), ...g(y - 0.75, y - 0.6), [r - 0.1, y], [0, y]], [0, 0, 0], 'y', 68).torno(C.aluminio, [[4.2, -2], [4.2, 1.7], [0, 1.9]], [0, 0, 0], 'y', 44); lados((s) => d.buje(C.aluminio, 1.9, 1.2, s > 0 ? 1.4 : -4.2, s > 0 ? 4.2 : -1.4)); return d; }
export function cvAnillos() { const d = redonda(), aro = (y, g, m) => { const s = new THREE.Shape(); s.absarc(0, 0, R, rad(3), rad(357), false); s.absarc(0, 0, R - 0.36, rad(357), rad(3), true); d.placa(m, s, y, y + g, 0, 50); }; aro(HP - 0.75, 0.15, C.cromo); aro(HP - 1.35, 0.15, C.oscuroMetal); aro(HP - 2.18, 0.05, C.acero); aro(HP - 2.11, 0.13, C.oscuroMetal); aro(HP - 1.96, 0.05, C.acero); return d; }
export const cvPasador = () => redonda().buje(C.aceroPulido, 1.19, 0.7, -3.2, 3.2);

// ---------- Distribucion: un solo arbol en el centro de la V ----------
const FUEGO = { 1: 0, 8: 90, 7: 180, 2: 270, 6: 360, 5: 450, 4: 540, 3: 630 };       // orden 1-8-7-2-6-5-4-3
export const signoV = (i) => (i % 2 ? 1 : -1); // las valvulas vecinas quedan en espejo
export function cvArbolLevas() {               // 16 levas: admision y escape de cada cilindro
  const d = new Moto(); d.cil(C.hierro, 1.7, 50, [0, 0, 0.6], 'z', 28); for (const z of APOYOS) d.cil(C.aceroPulido, 2.76, 2.1, [0, 0, z], 'z', 36);
  for (const a of [-1, 1]) zc(a).forEach((z, i) => { const n = i * 2 + (a < 0 ? 1 : 2), b = a < 0 ? 45 : 135; for (const esc of [0, 1]) { const g = rad(b + (FUEGO[n] + (esc ? 245 : 470)) / 2), s = new THREE.Shape(); s.absarc(0, 0, 1.75, g + rad(80), g - rad(80) + TAU, false); s.absarc(...polar(1.2, g), 1.3, g - rad(60), g + rad(60), false); s.closePath(); const zz = z + signoV(i) * (esc ? -2.35 : 2.35); d.extr(C.aceroPulido, s, zz - 0.55, zz + 0.55, 0.06, 18); } });
  return d.cil(C.oscuroMetal, 2.2, 0.8, [0, 0, -23], 'z', 28);
}
export const cvPlacaLevas = () => { const d = new Moto().extr(C.acero, conHuecos(contorno([[-5, -3], [5, -3], [5, 3], [-5, 3]], 1.6), hueco(2.2)), 24.5, 24.9, 0.08); for (const p of [[-4, -2], [4, -2], [-4, 2], [4, 2]]) d.perno([...p, 24.9], '+z', 0.4); return d; };
export const cvEngraneTiempo = (n, r, ri) => { const d = redonda(); d.engrane(C.oscuroMetal, n, r, 25.2, 26.3, [0, 0], ri, { alto: 0.5, recto: false, aligerado: r > 4 ? 6 : 0 }).buje(C.oscuroMetal, ri + 0.9, ri, 24.9, 26.5); if (r > 4) for (let i = 0; i < 3; i++) d.perno([...polar(1.6, i * TAU / 3), 26.3], '+z', 0.45); return d; };
export const cvCadena = () => new Moto().cadena(C.acero, lazo([[...LEVAS, 5.05, 1], [0, 0, 2.75, 1]].reverse()), 48, 25.75, 1, 0.72, 0.28);
export const cvAmortCadena = () => { const d = new Moto(); return d.tubo(C.nailon, [[4.9, 10, 25.7], [4.1, 6.6, 25.7], [3.4, 3, 25.7]], 0.5, 20, 8).caja(C.acero, [3, 1.4, 0.4], [5.6, 6.4, 25], [0, 0, 70]); };
export const cvTaque = () => { const d = redonda(); return d.cil(C.aceroPulido, 1.07, 4.4, [0, 3.4, 0], 'y', 28).torno(C.oscuroMetal, [[1.09, 4], [1.0, 4.1], [1.0, 4.6], [1.09, 4.7]], [0, 0, 0], 'y', 28).cil(C.acero, 0.95, 0.9, [0, 0.95, 0], 'z', 28).cil(C.aceroPulido, 0.3, 1.8, [0, 0.95, 0], 'z', 12).cil(C.negroMate, 0.5, 0.1, [0, 5.62, 0], 'y', 16); };
export const cvGuiaTaques = () => { const d = new Moto(); return d.placa(C.nailon, conHuecos(rect(4, 21, 0.6), ...[-7.94, -3.24, 3.24, 7.94].map((z) => hueco(1.12, 0, z))), 0, 2, 0.1, 18); };
export const cvVarilla = () => redonda().cil(C.acero, 0.4, 18.6, [0, 9.4, 0], 'y', 16).geo(C.aceroPulido, new THREE.SphereGeometry(0.42, 14, 10), [0, 0.1, 0]).geo(C.aceroPulido, new THREE.SphereGeometry(0.42, 14, 10), [0, 18.7, 0]);
export function cvBalancin(a) {                // origen en el centro del rodamiento de agujas; +a hacia la varilla
  const d = new Moto(); d.piel(C.oscuroMetal, [[2.0, 0.5, -0.2, 0.5], [1, 0.9, 0, 0.9], [0, 1.15, 0.1, 1.15], [-1.4, 0.75, 0.2, 0.7], [-2.7, 0.5, 0.05, 0.45]].map(([x, h, y, w]) => [[a * x, y - h, -w], [a * x, y - h, w], [a * x, y + h * 0.7, w], [a * x, y + h * 0.7, -w]])); return d.buje(C.aceroPulido, 0.95, 0.5, -1.25, 1.25).cil(C.acero, 0.5, 2.6, [0, 0, 0], 'z', 18).cil(C.aceroPulido, 0.45, 0.8, [-a * 2.6, -0.4, 0], 'z', 16).cil(C.zinc, 0.62, 0.6, [0, 1.15, 0], 'y', 6).cil(C.zinc, 0.4, 4.4, [0, -0.8, 0], 'y', 12); }
export const cvPedestal = (a) => { const d = new Moto(), y = H0 + 10.3; d.suave(A, [2, 1.6, 44], [a * 4.5, y, 0], 0.3); for (const z of zc(a)) for (const k of [-2.35, 2.35]) d.suave(A, [2.2, 0.6, 2.2], [a * 4.5, y + 0.9, z + k], 0.2); return d; };

// ---------- Culatas ----------
const vx = (a) => -a * 1.0;                     // donde nace cada valvula, en la camara
export const cvJuntaCulata = (a) => { const d = new Moto().placa(C.acero, conHuecos(rect(14.2, LARGO - 0.4, 1), ...zc(a).map((z) => hueco(R + 0.12, 0, -z)), ...PERNOS.map(([x, z]) => hueco(0.62, x, -z)), ...FILAS.map((z) => hueco(0.7, a * 5.9, -z))), DECK, DECK + 0.12, 0, 34); for (const z of zc(a)) d.en([0, 0, z], [0, 0, 0], (q) => q.buje(C.oscuroMetal, R + 0.5, R + 0.12, DECK, DECK + 0.15, [0, 0], 'y')); return d; };
export function cvCulata(a) {
  const d = new Moto(), zs = zc(a), v = zs.flatMap((z, i) => [hueco(2.54, vx(a), -(z + signoV(i) * 2.5)), hueco(1.97, vx(a), -(z - signoV(i) * 2.5))]);
  d.placa(A, conHuecos(rect(15, LARGO, 1.2), ...v, ...PERNOS.map(([x, z]) => hueco(0.62, x, -z)), ...zs.map((z, i) => hueco(0.7, -a * 3.6, -(z + signoV(i) * 1)))), H0, H0 + 1.4, 0.1, 22);
  const s = rect(15, LARGO, 1.4, a * 0.5); s.holes.push(new THREE.Path(rect(13.2, LARGO - 1.8, 1.2, a * 0.5).getPoints(6).reverse())); d.placa(A, s, H0 + 1.4, H0 + 9, 0.1);
  d.placa(A, conHuecos(rect(13.4, LARGO - 1.6, 1, a * 0.5), ...zs.flatMap((z) => [-2.5, 2.5].map((k) => hueco(1.7, a * 0.7, -(z + k)))), ...zs.flatMap((z) => [-2.35, 2.35].map((k) => hueco(0.8, a * 6.4, -(z + k))))), H0 + 5.2, H0 + 6, 0.05, 14);
  zs.forEach((z, i) => { const k = signoV(i);  // conductos de admision (altos y angostos) y de escape
    d.en([a * 8.2, H0 + 5.6, z + k * 2.6], [0, 0, a * 12], (c) => c.suave(A, [2, 7, 4.8], [0, 0, 0], 0.5).suave(C.negroMate, [0.1, 5.6, 2.8], [a * 1.02, 0, 0], 0.04));
    d.en([-a * 7.6, H0 + 3.4, z - k * 2.4], [0, 0, 0], (c) => c.suave(A, [2, 5, 6.4], [0, 0, 0], 0.5).suave(C.negroMate, [0.1, 3, 3.4], [-a * 1.02, 0, 0], 0.04));
    d.en([-a * 7.6, H0 + 2.6, z + k * 2.7], [0, 0, a * 38], (c) => c.cil(A, 1.4, 1.8, [0, 0, 0], 'x', 20).cil(C.negroMate, 0.95, 0.1, [-a * 0.92, 0, 0], 'x', 18)); });
  return Object.assign(d, { cajas: [[0, H0 + 4, 0, 14, 8, LARGO]] });
}
export const cvPernoCulata = (l) => new Moto().cil(C.oscuroMetal, 0.52, l, [0, 1.4 - l / 2, 0], 'y', 16).cil(C.zinc, 1.1, 0.25, [0, 1.5, 0], 'y', 20).cil(C.oscuroMetal, 0.88, 0.9, [0, 2.05, 0], 'y', 12);
export const cvValvula = (r) => { const d = redonda(); return d.tornoSuave(r > 2.2 ? C.aceroPulido : C.hierro, [[0, -0.6], [r * 0.93, -0.6], [r, -0.5], [r, -0.3], [r * 0.7, 0], [r * 0.32, 0.6], [0.4, 1.6], [0.4, 11.4]], [0, 0, 0], 'y', 36).cil(C.aceroPulido, 0.33, 0.2, [0, 11.5, 0], 'y', 14).cil(C.aceroPulido, 0.4, 0.3, [0, 11.75, 0], 'y', 14); };
export const cvSelloValvula = () => redonda().torno(C.verde, [[0.42, 5.6], [0.8, 5.6], [0.7, 6.5], [0.42, 6.7]], [0, 0, 0], 'y', 24).torno(C.acero, [[0.8, 5.3], [1.75, 5.3], [1.75, 5.5], [0.8, 5.5], [0.8, 5.3]], [0, 0, 0], 'y', 28);
export const cvResorteValvula = () => new Moto().resorte(C.oscuroMetal, 1.4, 5.5, 10.6, 6, 0.21);
export const cvPlatillo = () => redonda().torno(C.acero, [[0.55, 10.5], [1.1, 10.5], [1.1, 10.7], [1.72, 10.7], [1.72, 10.95], [0.75, 11.1], [0.55, 10.5]], [0, 0, 0], 'y', 32);
export const cvSeguros = () => { const d = new Moto(); for (const g of [0, 180]) { const f = new THREE.Shape(); f.absarc(0, 0, 0.6, rad(6), rad(174), false); f.absarc(0, 0, 0.36, rad(174), rad(6), true); d.en([0, 0, 0], [0, g, 0], (q) => q.placa(C.aceroPulido, f, 10.5, 11.2)); } return d; };
const TAPA = (a) => [a * 1, H0 + 9];
export const cvJuntaTapa = (a) => { const s = rect(15, 45, 1.6, TAPA(a)[0]); s.holes.push(new THREE.Path(rect(13.8, 43.8, 1.3, TAPA(a)[0]).getPoints(8).reverse())); return new Moto().placa(C.hule, s, H0 + 9, H0 + 9.22); };
export function cvTapaBalancines(a) {          // de aluminio, con los perimetros ya simetricos y los soportes de las bobinas
  const d = new Moto(), [x0, y0] = TAPA(a), y = y0 + 0.24, c = (h, w, l, r, x = 0) => rect(w, l, r).getPoints(8).map((p) => [x0 + x + p.x, y + h, -p.y]);
  d.piel(C.aluminio, [c(0, 15.4, 45.4, 1.6), c(1, 15.4, 45.4, 1.6), c(1.01, 13.8, 44, 1.8), c(5.4, 13, 43, 2.2), c(6.6, 11, 41, 2.6)]); for (const z of [-21, -10.5, 0, 10.5, 21]) lados((s) => d.perno([x0 + s * 7.2, y + 1, z], '+y', 0.42)); for (const z of [-16, 16]) d.suave(C.aluminio, [3, 0.6, 9], [x0, y + 6.8, z], 0.2);
  return a > 0 ? d.torno(C.negroMate, [[2.6, 0], [2.6, 3.4], [3.1, 3.6], [3.1, 5], [2.6, 5.2], [0, 5.2]], [x0 + 1, y + 6, 17.4], 'y', 32) : d.cil(C.negroMate, 0.9, 2, [x0 + 2, y + 7.2, -18], 'y', 18);
}
export const cvSoporteBobinas = (a) => { const d = new Moto(), [x0, y0] = TAPA(a), y = y0 + 7.4; d.suave(C.zinc, [4.6, 0.4, 40], [x0 - a * 2.6, y, 0], 0.15); for (const z of [-18, 18]) d.perno([x0 - a * 1.4, y + 0.2, z], '+y', 0.45); return d; };
export const cvBobina = (a) => { const d = new Moto(), [x0, y0] = TAPA(a), y = y0 + 9.6; return d.suave(C.negro, [6.6, 3.8, 6], [x0 - a * 2.6, y, 0], 0.7).suave(C.oscuroMetal, [2.6, 4.2, 6.6], [x0 - a * 2.2, y, 0], 0.3).cil(C.negro, 1.1, 3, [x0 - a * 6.6, y - 0.6, 1.4], 'x', 20).suave(C.gris, [2, 1.6, 3], [x0 + a * 1.4, y - 0.4, -0.8], 0.3); };
export const cvCableBujia = (a, z) => { const [x0, y0] = TAPA(a); return new Moto().tubo(C.negro, [[x0 - a * 7.4, y0 + 9, 1.4], [x0 - a * 11, y0 + 7, 1.2], [-a * 13, H0 + 7, z * 0.6], [-a * 11.4, H0 - 0.6, z]], 0.42, 40, 10).cil(C.negro, 1.2, 3, [x0 - a * 8, y0 + 9, 1.4], 'x', 18).en([-a * 11, H0 - 0.1, z], [0, 0, a * 38], (q) => q.cil(C.hule, 1.25, 4.6, [0, 0, 0], 'x', 20)); };
export const cvBujia = (a) => new Moto().en([-a * 6.4, H0 + 3.5, 0], [0, 0, a * 52], (q) => q.cil(C.acero, 0.7, 2, [0, -1.4, 0], 'y', 18).cil(C.zinc, 0.95, 0.9, [0, 0, 0], 'y', 6).tornoSuave(C.porcelana, [[0.6, 0.4], [0.56, 2.6], [0.4, 3.8], [0.4, 4]], [0, 0, 0], 'y', 18).cil(C.niquel, 0.3, 0.8, [0, 4.3, 0], 'y', 12).tubo(C.niquel, [[0.5, -2.3, 0], [0.5, -2.9, 0], [0, -3, 0]], 0.13, 10, 6));

// ---------- Lubricacion y tapas ----------
export function cvBombaAceite() { const d = new Moto(); d.extr(A, conHuecos(contorno([[-6, -5.6], [6, -5.6], [6.4, 2], [3, 5.6], [-3, 5.6], [-6.4, 2]], 2.2), hueco(2.6)), 26.6, 28.2, 0.2, 24).buje(A, 5.4, 4.3, 28.2, 28.5); for (const p of [[-5, -4.4], [5, -4.4], [-4.6, 3], [4.6, 3]]) d.perno([...p, 28.2], '+z', 0.45); return d.suave(A, [4, 3, 3], [-6.4, -4.4, 27], 0.6); }
export function cvTapaBombaAceite() { const d = new Moto().extr(C.acero, conHuecos(contorno([[-5.2, -5], [5.2, -5], [5.4, 2], [2.6, 5], [-2.6, 5], [-5.4, 2]], 2), hueco(2.6)), 28.5, 28.8, 0.05, 24); for (let i = 0; i < 7; i++) d.perno([...polar(4.6, i * TAU / 7 + 0.3), 28.8], '+z', 0.32); return d; }
export function cvRotor(ext) { const d = redonda(), s = new THREE.Shape(), n = ext ? 9 : 8, r = ext ? 3.55 : 3.25; for (let i = 0; i <= 120; i++) { const g = i / 120 * TAU, q = polar(r + 0.28 * Math.cos(g * n), g); if (i) s.lineTo(...q); else s.moveTo(...q); } if (!ext) { s.holes.push(hueco(2.45)); return d.extr(C.hierro, s, 27.3, 28.4, 0, 24); } const c = circulo(4.25); c.holes.push(new THREE.Path(s.getPoints().reverse())); return d.extr(C.hierro, c, 27.3, 28.4, 0, 40); }
export function cvSalpicadero() { const d = new Moto(); d.piel(C.galvanizado, [-22, 22].map((z) => Array.from({ length: 15 }, (_, i) => { const g = Math.PI + Math.PI * (i + 0.6) / 15.2; return [Math.cos(g) * 9.4, -1 + Math.sin(g) * 7.8, z]; })), { tapas: false, cerrada: false }); for (let k = 0; k < 7; k++) d.caja(C.negroMate, [7, 0.1, 2.4], [0, -8.95, -18 + k * 6]); return d; }
export function cvColador() { return new Moto().suave(C.acero, [9, 1.6, 7], [0, -16.6, -13], 0.6).suave(C.oscuroMetal, [7.4, 0.3, 5.6], [0, -17.5, -13], 0.1).tubo(C.acero, [[-2, -15.8, -10], [-5, -12.4, 0], [-7, -10, 14], [-7, -6, 25]], 0.95, 40, 14).suave(C.acero, [4, 3, 0.6], [-7, -5.6, 25.4], 0.2); }
export function cvCarter() {                   // "alas de murcielago": dos bolsas laterales atras
  const d = new Moto(), c = (y, w, z0, z1, r = 1.8) => contorno([[-w, -z1], [w, -z1], [w, -z0], [-w, -z0]], r).getPoints(6).map((p) => [p.x, y, -p.y]);
  d.piel(A, [c(-8.1, 13.4, -24, 24), c(-9.4, 13.4, -24, 24), c(-9.5, 12.4, -23, 23), c(-13, 11.6, -22.4, 21), c(-15.4, 10, -21.6, 10), c(-19.4, 9.4, -21, -2)], { tapas: true });
  lados((s) => { const q = (x, k) => contorno([[-12, -18.6 + k], [6, -18.6 + k], [8, -11 - k], [-12, -10 - k]], 1.6).getPoints(5).map((p) => [s * x, p.y, p.x]); d.piel(A, [q(8, 0), q(17, 0.4), q(19.6, 1.4)]); for (const z of [-8, -2, 4]) d.caja(A, [11, 0.5, 0.6], [s * 13, -18.8, z]); });
  for (const z of [-22, -13, -4, 5, 14, 22]) lados((s) => d.perno([s * 12.9, -9.4, z], '-y', 0.42)); d.cil(A, 3.8, 3, [15.4, -10, -17], 'y', 30).suave(A, [8, 3, 6], [11, -10, -17], 0.6); return d.perno([4, -19.4, -14], '-y', 1).cil(C.negro, 1.1, 3, [18.6, -14, -4], 'x', 18);
}
export const cvJuntaCarter = () => { const s = rect(26.4, 47.6, 1.6); s.holes.push(new THREE.Path(rect(24, 45, 1.2).getPoints(6).reverse())); return new Moto().placa(C.oscuroMetal, s, -8.1, -7.95).placa(C.hule, (() => { const q = rect(25.4, 46.6, 1.4); q.holes.push(new THREE.Path(rect(24.8, 46, 1.3).getPoints(6).reverse())); return q; })(), -8.15, -7.9); };
export function cvFiltro() { const d = redonda(); d.torno(C.azul, [[0, 0], [3.4, 0], [3.8, 0.6], [3.8, 7.6], [3, 8.8], [0, 8.8]], [0, 0, 0], 'y', 44).aro(C.hule, 3.1, 0.3, [0, 0, 0], 'y', 36); for (let i = 0; i < 14; i++) d.caja(C.azul, [0.6, 1.8, 0.4], [Math.cos(i * TAU / 14) * 3.5, 7.7, Math.sin(i * TAU / 14) * 3.5], [0, -i * 360 / 14, 0]); return d.lamina(impreso('cv-filtro', 256, 96, (c, w, h) => { c.fillStyle = '#1f5fae'; c.fillRect(0, 0, w, h); texto(c, 'ACEITE', w / 2, h / 2, 46, '#fff', { peso: 800, alinear: 'center' }); }), contorno([[-1, 2], [1, 2], [1, 6], [-1, 6]], 0.1), (t, y) => [Math.sin(t) * 3.84, y, Math.cos(t) * 3.84], { canto: 0, paso: 0.4, dentro: [0, 4, 0] }); }
export function cvTapaDelantera() { const d = new Moto(), p = [[-9.4, -8], [9.4, -8], [9.4, 6], [7.8, 16], [3.6, 19.4], [-3.6, 19.4], [-7.8, 16], [-9.4, 6]], s = contorno(p, 2.4); s.holes.push(hueco(3.4)); d.extr(A, s, 30, 30.8, 0.2, 30); const b = contorno(p, 2.4); b.holes.push(vuelta(encoge(p, 0.92, [0, 5]), 2.2)); d.extr(A, b, 24.1, 30.2, 0.1); for (const q of encoge(p, 0.96, [0, 5])) d.cil(A, 0.9, 6, [...q, 27.2], 'z', 14).perno([...q, 30.4], '+z', 0.45); return d.torno(C.hule, [[2.45, 30], [3.4, 30], [3.4, 31.2], [2.7, 31.2], [2.45, 30]], [0, 0, 0], 'z', 40); }
export function cvTapaTrasera() { const p = [[-9.6, -8], [9.6, -8], [9.6, 5], [6, 16.6], [-6, 16.6], [-9.6, 5]], d = new Moto().extr(A, conHuecos(contorno(p, 2.4), hueco(4.7)), -25, -24, 0.2, 36); for (const q of encoge(p, 0.9, [0, 4])) d.perno([...q, -25], '-z', 0.42); return d.torno(C.hule, [[4.62, -24.2], [5.6, -24.2], [5.6, -25.3], [4.9, -25.3], [4.62, -24.2]], [0, 0, 0], 'z', 44); }
export function cvTapaValle() { const d = new Moto(), s = conHuecos(contorno([[-6, -22], [6, -22], [6, 22], [-6, 22]], 1.4), hueco(1.5, 0, -7), hueco(1.5, 0, 7)); d.placa(A, s, 19.6, 20.4, 0.15); for (const z of [-20, -10, 0, 10, 20]) lados((k) => d.perno([k * 5.2, 20.4, z], '+y', 0.36)); for (const z of [-3.5, 3.5]) d.caja(A, [10, 0.6, 0.6], [0, 20.5, z * 4]); return d; }
export const cvSensorGolpeteo = () => redonda().cil(C.oscuroMetal, 1.3, 2.4, [0, 1.2, 0], 'y', 6).cil(C.negro, 1, 2, [0, 3.2, 0], 'y', 20).cil(C.laton, 0.6, 2.4, [0, -1, 0], 'y', 14);
export const cvSensorTubo = (l = 4) => new Moto().cil(C.aluminio, 0.9, l, [0, 0, 0], 'z', 20).suave(C.negro, [2.4, 2.2, 3], [0, 0.2, l / 2 + 1.4], 0.4).suave(C.negro, [3.4, 1.2, 0.6], [0.8, 0, l / 2], 0.2);

// ---------- Admision ----------
export function cvMultiple() {                 // de nailon, con ocho conductos cruzados
  const d = new Moto(), M = C.nailon;
  for (const a of [-1, 1]) zc(a).forEach((z, i) => { const zz = z + signoV(i) * 2.6, p = enBanco(a, [a * 9.4, H0 + 5.5]), an = (x, y, g, w, h) => Array.from({ length: 20 }, (_, k) => { const t = k / 20 * TAU, q = (v) => Math.sign(v) * Math.abs(v) ** 0.7, u = q(Math.cos(t)) * h, v = q(Math.sin(t)) * w; return [x + Math.cos(g) * u, y + Math.sin(g) * u, zz + v]; }); const k = p[0] < 0 ? -1 : 1;
    d.piel(M, [an(p[0], p[1], k > 0 ? rad(-33) : rad(213), 2.3, 3.4), an(p[0] - k * 1.4, p[1] + 3.2, k > 0 ? rad(-20) : rad(200), 2.4, 3.1), an(k * 6, p[1] + 7, k > 0 ? rad(-60) : rad(240), 2.6, 2.8), an(k * 1, p[1] + 8.4, k > 0 ? rad(-90) : rad(270), 2.7, 2.7), an(-k * 5.2, p[1] + 6.4, k > 0 ? rad(-130) : rad(310), 2.6, 2.6), an(-k * 6.6, p[1] + 3.4, k > 0 ? rad(-170) : rad(350), 2.5, 2.4)]); });
  const y = enBanco(-1, [-9.4, H0 + 5.5])[1], c = (z, w, h) => contorno([[-w, y - 1], [w, y - 1], [w * 0.94, y + h * 0.7], [w * 0.5, y + h], [-w * 0.5, y + h], [-w * 0.94, y + h * 0.7]], 2.2).getPoints(5).map((p) => [p.x, p.y, z]);
  d.piel(M, [c(-22, 6.4, 6), c(-21, 7.6, 7), c(20, 7.6, 7), c(22.4, 6.6, 6.6)]); d.buje(M, 4.6, 3.8, 22, 27, [0, y + 3]).suave(M, [10.6, 10.6, 1.4], [0, y + 3, 27], 1); lados((k) => d.suave(M, [3.6, 1.2, 44], [k * 9.6, y - 0.6, 0], 0.4)); for (let i = 0; i < 5; i++) lados((k) => d.perno([k * 9.8, y, -20 + i * 10], '+y', 0.42)); return Object.assign(d, { yM: y });
}
export const cvJuntaAdm = (a) => { const d = new Moto(); zc(a).forEach((z, i) => { const s = rect(6.6, 4.6, 1); s.holes.push(new THREE.Path(rect(5.2, 3, 0.9).getPoints(6).reverse())); d.en([a * 9.3, H0 + 5.6, z + signoV(i) * 2.6], [0, 0, a * 12 - a * 90], (q) => q.placa(C.naranja, s, -0.1, 0.1)); }); return d; };
const YB = () => enBanco(-1, [-9.4, H0 + 5.5]);
export const cvInyector = (a) => { const [x, y] = [YB()[0] * -a, YB()[1]], k = Math.sign(x); return new Moto().en([x + k * 2.6, y + 3.6, 0], [0, 0, -k * 30], (q) => q.cil(C.negro, 0.85, 2.8, [0, 0.6, 0], 'y', 20).cil(C.acero, 0.5, 1.6, [0, -1.4, 0], 'y', 16).cil(C.laton, 0.42, 0.5, [0, -2.4, 0], 'y', 14).suave(C.gris, [2, 1.3, 1.5], [k * 1.4, 1, 0], 0.2).aro(C.hule, 0.55, 0.13, [0, 2.1, 0], 'y', 20).aro(C.hule, 0.5, 0.12, [0, -1.9, 0], 'y', 20)); };
export function cvRielInyectores() { const [x0, y0] = YB(), d = new Moto(), x = Math.abs(x0) + 4.2, y = y0 + 6.4; lados((s) => { d.suave(C.aluminio, [2.2, 2.2, 42], [s * x, y, 0], 0.8); for (const z of [-14, 8]) d.suave(C.acero, [3.4, 0.5, 2], [s * (x - 1.8), y - 1.4, z], 0.2); }); return d.tubo(C.acero, [[x, y, 20], [x - 1, y + 1.4, 22], [0, y + 2.6, 21.4], [-x + 1, y + 1.4, 22], [-x, y, 20]], 0.5, 50, 12).cil(C.zinc, 0.8, 2.4, [-x, y + 1.8, -16], 'y', 16).tubo(C.acero, [[x, y, -20.6], [x, y, -23], [x + 1, y - 3, -25]], 0.5, 20, 10); }
export function cvAcelerador() { const d = new Moto(); d.buje(C.aluminio, 4.6, 3.75, 0, 6.4).suave(C.aluminio, [10.6, 10.6, 1], [0, 0, 0.6], 1).cil(C.laton, 3.74, 0.16, [0, 0, 3.4], 'z', 40).cil(C.aceroPulido, 0.45, 12, [0, 0, 3.4], 'x', 14).suave(C.negro, [5.6, 7, 6], [-7.8, 0, 3], 0.9).suave(C.negro, [3, 4.4, 4.4], [6.8, 0, 3.4], 0.6); for (const p of [[-4.4, 4.4], [4.4, 4.4], [4.4, -4.4], [-4.4, -4.4]]) d.perno([...p, 1.1], '+z', 0.42); return d; }

// ---------- Escape ----------
export function cvMultipleEsc(a) {             // tubular de doble pared, en acero inoxidable (marco del motor)
  const d = new Moto(), k = -a; zc(a).forEach((z, i) => { const p = enBanco(a, [-a * 9.2, H0 + 3.4]), zz = z - signoV(i) * 2.4, f = [k * 25, 3, -10]; d.tubo(C.inox, [[p[0], p[1], zz], [p[0] + k * 2.6, p[1] - 2, zz], [f[0], 5.4 - i * 0.6, zz * 0.62 - 3.4], [k * 24.6, -1, -14 - i * 1.2 + 2]], 2, 36, 18); d.en([p[0], p[1], zz], [0, 0, a < 0 ? -45 : 45], (q) => q.suave(C.inox, [0.9, 5, 6.6], [0, 0, 0], 0.4).perno([k * 0.5, 0, 2.8], k > 0 ? '+x' : '-x', 0.42).perno([k * 0.5, 0, -2.8], k > 0 ? '+x' : '-x', 0.42)); });
  return d.tubo(C.inox, [[k * 24.6, 2, -13], [k * 24.6, -4, -16], [k * 24.2, -9, -20], [k * 24, -10, -21.4]], 3.3, 30, 24).cil(C.hierro, 5, 1, [k * 24, -10, -20.8], 'z', 30);
}
export const cvJuntaEsc = (a) => { const d = new Moto(); zc(a).forEach((z, i) => { const s = rect(5, 6.4, 0.8); s.holes.push(new THREE.Path(rect(3, 3.4, 1).getPoints(6).reverse())); d.en([-a * 8.7, H0 + 3.4, z - signoV(i) * 2.4], [0, 0, 90], (q) => q.placa(C.acero, s, -0.08, 0.08)); }); return d; };

// ---------- Accesorios y correas ----------
export function cvDamper() { const d = redonda(); d.torno(C.oscuroMetal, [[2.4, 31.4], [3.4, 31.4], [3.4, 33], [8, 33], [8, 32.4], [8.4, 32.4], [8.4, 38], [7.6, 38], [7.4, 35], [3.4, 35], [3.4, 37], [2.4, 37], [2.4, 31.4]], [0, 0, 0], 'z', 60).buje(C.hule, 8.8, 8.4, 32.4, 38); const p = [[8.8, 32.2]]; for (let i = 0; i < 6; i++) p.push([9.5, 32.3 + i * 0.36], [9.2, 32.5 + i * 0.36]); p.push([9.5, 34.6], [9.2, 34.9], [9.2, 35.5]); for (let i = 0; i < 4; i++) p.push([9.5, 35.7 + i * 0.36], [9.2, 35.9 + i * 0.36]); p.push([9.5, 37.4], [8.8, 38]); return d.torno(C.oscuroMetal, p, [0, 0, 0], 'z', 72); }
export const cvPernoDamper = () => redonda().cil(C.zinc, 1.1, 7, [0, 0, 33], 'z', 20).cil(C.zinc, 2, 0.6, [0, 0, 37.2], 'z', 24).cil(C.zinc, 1.6, 1.4, [0, 0, 38.2], 'z', 6);
export const ACC_V = { agua: [0, 15.4, 5.4], alternador: [18.6, 19, 3.1], direccion: [19.6, 4.6, 6.4], loca: [-10.6, 14.2, 3.6], tensor: [9.6, 9.6, 3.6], aire: [-17, -5.6, 5.8], tensorA: [-14.4, 5, 3] };
export function cvBombaAgua() {                // con las dos salidas a las bancadas y el termostato en la entrada
  const d = new Moto(), [x, y] = ACC_V.agua; lados((s) => { d.tubo(A, [[x, y, 28], [s * 7, y + 1.4, 28.6], [s * 12.4, y + 3, 26], [s * 13.6, y + 3.4, 23.8]], 2.4, 30, 20).suave(A, [7, 8, 1.2], [s * 13.6, y + 3.4, 24.1], 0.8); for (const k of [-3, 3]) d.perno([s * 13.6 + k, y + 3.4 + k, 24.7], '+z', 0.45); });
  d.torno(A, [[0, 24.8], [5.4, 24.8], [6, 26], [6, 29.6], [4, 31], [2.2, 31.6], [2, 33]], [x, y, 0], 'z', 44).cil(C.aceroPulido, 0.9, 4, [x, y, 33], 'z', 20).tubo(A, [[-3, y - 2, 28], [-9, y - 5, 29], [-13, y - 7, 31]], 2.5, 24, 20); return d.tubo(A, [[-3, y + 3, 28], [-6, y + 7, 30], [-10, y + 9, 33]], 2.2, 24, 20);
}
export const cvTermostato = () => { const d = redonda(); return d.torno(A, [[4, 0], [4, 1.4], [2.7, 2], [2.5, 6], [2.2, 6]], [0, 0, 0], 'z', 36).torno(C.laton, [[0, -1.6], [1.2, -1.4], [1.4, 0], [2.4, 0.2], [2.4, 0.5], [0, 0.5]], [0, 0, 0], 'z', 28).perno([3, 3, 1.2], '+z', 0.42).perno([-3, -3, 1.2], '+z', 0.42); };
export const cvPolea = (r, n = 6, liso = false, z0 = 32.2) => { const d = redonda(), p = [[r - 0.6, z0]]; if (liso) p.push([r, z0], [r, z0 + 2.4]); else for (let i = 0; i < n; i++) p.push([r, z0 + 0.1 + i * 0.36], [r - 0.28, z0 + 0.28 + i * 0.36]); p.push([r, z0 + 2.5], [r - 0.6, z0 + 2.5], [r - 0.6, z0]); d.torno(liso ? C.negroBrillante : C.oscuroMetal, p, [0, 0, 0], 'z', 52).buje(C.oscuroMetal, r - 0.5, 0.8, z0 + 0.9, z0 + 1.4); return liso ? d.rodamiento(1.8, 0.7, z0 + 0.4, z0 + 2).perno([0, 0, z0 + 2], '+z', 0.8) : d.perno([0, 0, z0 + 1.4], '+z', 1); };
export const cvTensor = (g) => { const d = new Moto(); return d.torno(A, [[0, 26], [3.4, 26], [3.8, 27], [3.8, 30], [0, 30.6]], [0, 0, 0], 'z', 36).en([0, 0, 30.4], [0, 0, g], (q) => q.extr(A, contorno([[-2, -2], [2, -2], [1.6, 7], [-1.6, 7]], 1.4), 0, 1.4, 0.2)); };
export const cvSoporteAcc = (lado) => { const d = new Moto(); return lado > 0 ? d.extr(A, conHuecos(contorno([[8, 6], [15, 1], [22, 0], [23, 9], [20, 13], [24, 18], [20, 25], [13, 22], [10, 14]], 2), hueco(2.2, 14.4, 7), hueco(1.8, 15, 14)), 25, 26.6, 0.2) : d.extr(A, conHuecos(contorno([[-9, -8], [-20, -11], [-23, -2], [-18, 2], [-10, 1]], 2), hueco(2, -14, -5)), 23.4, 24.8, 0.2); };
const V = (k, s = 1, r = 0) => [ACC_V[k][0], ACC_V[k][1], ACC_V[k][2] + r, s];
export function cvCorrea() { return cinta(new Moto(), C.hule, lazo([[0, 0, 9.5, 1], V('direccion'), V('alternador'), V('tensor', -1, 0.4), V('agua'), V('loca')]), 32.3, 34.5, 0.42); }
export function cvCorreaAire() { return cinta(new Moto(), C.hule, lazo([[-0.01, 0, 9.5, 1], V('tensorA', -1, 0.4), V('aire')]), 35.6, 37.2, 0.42); }

// ---------- Volante de inercia ----------
export function cvVolanteMotor() { const d = redonda(); d.torno(C.hierro, [[3, -25.7], [17, -25.7], [17, -28], [15, -29], [8, -29], [7.6, -27], [3, -27], [3, -25.7]], [0, 0, 0], 'z', 80).engrane(C.acero, 153, 17.9, -27, -25.9, [0, 0], 17, { alto: 0.4 }); for (let i = 0; i < 6; i++) d.perno([...polar(4.6, i * TAU / 6), -27], '-z', 0.75); return d; }
export const cvTubo = (pts, r, m = 'acero') => new Moto().tubo(C[m], pts, r, pts.length * 10, 12);
