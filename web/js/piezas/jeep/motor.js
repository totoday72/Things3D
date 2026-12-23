// Motor Pentastar V6 de 3.6 litros, longitudinal. Origen en el centro del cigueñal: z hacia el
// frente y x hacia la izquierda del vehiculo. Bancada derecha (jDer): cilindros 1, 3 y 5.
// Izquierda (jIzq): 2, 4 y 6. La distribucion es por cadenas, al frente.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { lazo, cinta } from './../santafe/motor.js';
import { J, Moto, DECK, LEVA, lados, redonda } from './medidas.js';

export const PASO = 10.6, CORRE = 1.15, R = 4.8, C = 4.15, L = 15.65;
const CENTROS = [PASO, 0, -PASO];
const zc = (izq) => CENTROS.map((z) => z + (izq ? -CORRE : CORRE));
const GIRO = (izq) => (izq ? -30 : 30);
const adm = (izq) => (izq ? -1 : 1);           // lado de la admision: el centro de la V
const COLOR = J.fundicionClara;
const girado = (g) => new THREE.Matrix4().makeRotationZ(rad(g));
const enMotor = (izq, x, y) => { const a = rad(GIRO(izq)); return [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]; };
const interior = (forma) => new THREE.Path(forma.getPoints(8).reverse());
const marcoDe = (pts, k, r, c = [0, 0]) => { const s = contorno(pts, r); s.holes.push(interior(contorno(pts.map(([x, y]) => [c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k]), r))); return s; };

// ---------- Bloque y cigueñal ----------
export function jpBloque() {
  const d = new Moto(), i = (x, y) => enMotor(true, x, y), k = (x, y) => enMotor(false, x, y);
  const p = [i(-6.4, DECK), i(6.8, DECK), i(6.8, 9), [10.6, -1], [11.8, -6.6], [-11.8, -6.6], [-10.6, -1], k(-6.8, 9), k(-6.8, DECK), k(6.4, DECK)];
  for (const [a, b] of [[15.6, 19], [4.2, 6.4], [-6.4, -4.2], [-19, -15.6]]) { const s = contorno(p, 1.4); s.holes.push(hueco(3.9)); d.extr(COLOR, s, a, b, 0.2); }
  for (const izq of [true, false]) {
    const q = new Moto(), zs = zc(izq);
    q.placa(COLOR, conHuecos(rect(13.8, 38, 1.2), ...zs.map((z) => hueco(R + 0.26, 0, -z)), ...[-1, 1].flatMap((s) => [-16.6, -5.9, 5, 15.8].map((z) => hueco(0.6, s * 5.9, z)))), DECK - 2.6, DECK, 0.1, 30);
    lados((s) => q.caja(COLOR, [0.9, 11, 37.8], [s * 6.4, DECK - 7.4, 0]));
    for (const z of zs) q.en([0, 0, z], [0, 0, 0], (c) => c.buje(J.hierro, R + 0.27, R, 8.6, DECK, [0, 0], 'y').buje(COLOR, R + 0.9, R + 0.27, 8.6, DECK - 2.4, [0, 0], 'y'));
    for (const z of [-12, -4, 4, 12]) q.caja(COLOR, [0.9, 9, 0.9], [-adm(izq) * 7.1, DECK - 7, z]);
    d.unir(q, girado(GIRO(izq)));
  }
  lados((s) => d.caja(COLOR, [1, 8.2, 37.8], [s * 11, -3.2, 0], [0, 0, s * 8]).suave(COLOR, [3.4, 4.6, 7], [s * 12, 3.4, 1], 0.6));
  for (let n = 0; n < 7; n++) d.caja(COLOR, [22, 0.5, 0.6], [0, -4, -16 + n * 5.4]);
  d.caja(COLOR, [7.4, 1, 37], [0, 13.6, 0]);
  for (const [x, y] of [[-15, 5], [15, 5], [-13.6, -5.4], [13.6, -5.4], [-9, 15], [9, 15]]) d.cil(COLOR, 1.4, 2.6, [x, y, -18.2], 'z', 16).cil(J.negroMate, 0.6, 0.1, [x, y, -19.52], 'z', 12);
  return Object.assign(d, { cajas: [[0, 6, 0, 21, 21, 38]] });
}
const MUNON = [120, 180, 0, 60, 240, 300];     // angulo de cada muñon con el cilindro 1 arriba
export function jpCiguenal() {
  const d = new Moto();
  for (const z of [17.2, 5.3, -5.3, -17.2]) d.cil(J.aceroPulido, 3.6, Math.abs(z) > 10 ? 3.4 : 2.4, [0, 0, z], 'z', 40);
  CENTROS.forEach((z0, n) => [0, 1].forEach((j) => {
    const a = rad(MUNON[n * 2 + j]), p = polar(C, a);
    d.cil(J.aceroPulido, 2.95, 2.1, [...p, z0 + (j ? -CORRE : CORRE)], 'z', 32);
    const s = contorno([polar(6, a + 2.3), polar(6.6, a + 2.8), polar(6.8, a + Math.PI), polar(6.6, a - 2.8), polar(6, a - 2.3), polar(7.2, a - 0.44), polar(7.2, a + 0.44)], 1.8), zb = z0 + (j ? -1 : 1) * 3;
    d.extr(J.hierro, s, zb - 0.7, zb + 0.7, 0.14, 16);
  }));
  for (const z of CENTROS) d.cil(J.hierro, 3.5, 0.3, [0, 0, z], 'z', 28);
  d.cil(J.aceroPulido, 2, 9, [0, 0, 23.4], 'z', 28).caja(J.aceroPulido, [0.5, 0.6, 5], [0, 2, 23]).cil(J.aceroPulido, 4.4, 1.8, [0, 0, -19.6], 'z', 40);
  for (let i = 0; i < 8; i++) d.cil(J.negroMate, 0.5, 0.1, [...polar(3.4, i * Math.PI / 4), -20.52], 'z', 12);
  return d;
}
export function jpTapaApoyo() { // con cuatro pernos hacia arriba y dos laterales
  const s = new THREE.Shape(); s.moveTo(-7.6, 0); s.lineTo(-3.9, 0); s.absarc(0, 0, 3.9, Math.PI, 0, false); s.lineTo(7.6, 0); s.lineTo(7.6, -4.6); s.lineTo(4.6, -6); s.lineTo(-4.6, -6); s.lineTo(-7.6, -4.6); s.closePath();
  const d = new Moto().extr(J.hierro, s, -1.2, 1.2, 0.15, 24); lados((k) => d.perno([k * 4.8, -5.8, 0], '-y', 0.62).perno([k * 6.8, -4.8, 0], '-y', 0.5)); return d;
}
export const jpSensorDisco = () => { const d = redonda(), s = conHuecos(circulo(6.6), hueco(4.5)); d.extr(J.acero, s, 0, 0.3, 0, 60); for (let i = 0; i < 58; i++) d.caja(J.acero, [0.5, 0.36, 0.3], [...polar(6.8, i * Math.PI / 30), 0.15], [0, 0, i * 6]); return d; };
export function jpBiela() {
  const d = new Moto();
  d.extr(J.hierro, contorno([[-1.7, -L + 2.9], [1.7, -L + 2.9], [0.9, -1], [-0.9, -1]], 0.3), -0.25, 0.25);
  lados((s) => d.extr(J.hierro, contorno([[s * 1.7, -L + 2.9], [s * 1.2, -L + 2.9], [s * 0.55, -1], [s * 0.9, -1]], 0.1), -0.62, 0.62));
  d.buje(J.hierro, 1.6, 1.12, -1, 1).buje(J.laton, 1.13, 1.05, -1, 1);
  const s = new THREE.Shape(); s.absarc(0, -L, 3.7, 0, Math.PI, false); s.absarc(0, -L, 3.12, Math.PI, 0, true); s.closePath();
  d.extr(J.hierro, s, -1, 1, 0.1, 28); lados((k) => d.caja(J.hierro, [1.2, 1.8, 1.8], [k * 3.7, -L + 0.9, 0])); return d;
}
export function jpTapaBiela() { const d = new Moto(), s = new THREE.Shape(); s.absarc(0, -L, 3.7, Math.PI, Math.PI * 2, false); s.absarc(0, -L, 3.12, Math.PI * 2, Math.PI, true); s.closePath(); d.extr(J.hierro, s, -1, 1, 0.1, 28); lados((k) => d.caja(J.hierro, [1.2, 1.5, 1.8], [k * 3.7, -L - 0.8, 0]).perno([k * 3.7, -L - 1.55, 0], '-y', 0.5)); return d; }
const HP = 2.9;                                // del pasador a la corona del piston
export function jpPiston() {
  const d = redonda(), r = R - 0.03, g = (y, a) => [[r, y], [r - 0.32, y], [r - 0.32, y + a], [r, y + a]];
  d.torno(J.aluminio, [[4, -2], [r, -2], ...g(HP - 1.85, 0.3), ...g(HP - 1.2, 0.16), ...g(HP - 0.66, 0.16), [r - 0.1, HP], [3.4, HP], [2.9, HP - 0.2], [0, HP - 0.2]], [0, 0, 0], 'y', 64);
  d.torno(J.aluminio, [[4, -2], [4, 1.4], [0, 1.6]], [0, 0, 0], 'y', 40);
  lados((s) => d.buje(J.aluminio, 1.7, 1.06, s > 0 ? 1.3 : -3.9, s > 0 ? 3.9 : -1.3).suave(J.aluminio, [4.4, 0.2, 1.4], [0, HP - 0.05, s * 3.7], 0.08));
  return d;
}
export function jpAnillos() { const d = redonda(), aro = (y, g, m) => { const s = new THREE.Shape(); s.absarc(0, 0, R, rad(3), rad(357), false); s.absarc(0, 0, R - 0.34, rad(357), rad(3), true); s.closePath(); d.placa(m, s, y, y + g, 0, 48); }; aro(HP - 0.65, 0.13, J.cromo); aro(HP - 1.19, 0.13, J.oscuroMetal); aro(HP - 1.84, 0.05, J.acero); aro(HP - 1.77, 0.13, J.oscuroMetal); aro(HP - 1.62, 0.05, J.acero); return d; }
export const jpJet = () => new Moto().suave(J.zinc, [2.2, 0.5, 1.2], [0, 0, 0], 0.2).tubo(J.laton, [[0.6, 0.1, 0], [1.6, 0.6, 0], [2, 1.8, 0]], 0.18, 14, 8).perno([-0.5, 0.2, 0], '+y', 0.32);

// ---------- Lubricacion ----------
const PISO = [[-12.6, -19], [12.6, -19], [12.6, 21], [-12.6, 21]];
export const jpBandejaAire = () => { const d = new Moto(); d.piel(J.acero, Array.from({ length: 13 }, (_, i) => { const x = -10 + i * 20 / 12, y = -8.2 - 1.6 * Math.cos(x / 10 * Math.PI / 2); return [[x, y, -17.4], [x, y, 14]]; }), { tapas: false, cerrada: false }); for (const z of [-13, -6, 1, 8]) for (const x of [-4, 4]) d.caja(J.negroMate, [4, 0.06, 1], [x, -9.42, z]); return d; };
export function jpCarterAlto() { const d = new Moto(); d.placa(COLOR, marcoDe(PISO, 0.88, 1.6, [0, 1]), -8.4, -6.8, 0.1).placa(COLOR, marcoDe(PISO.map(([x, y]) => [x * 0.93, 1 + (y - 1) * 0.96]), 0.93, 1.6, [0, 1]), -13.4, -8.4, 0.1).placa(COLOR, marcoDe(PISO, 0.86, 1.6, [0, 1]), -14.6, -13.4, 0.1); for (let i = 0; i < 6; i++) lados((s) => d.caja(COLOR, [0.9, 5.4, 0.8], [s * 12.1, -11, -15 + i * 6.4])); return d; }
export function jpCarterBajo() { const d = new Moto(), c = (y, w, a, b) => contorno([[-w, a], [w, a], [w, b], [-w, b]], 2.6).getPoints(6).map((p) => [p.x, y, p.y]); d.piel(J.chasis, [c(-14.7, 12.4, -19, 21), c(-15, 12.4, -19, 21), c(-15.1, 10.8, -17.4, 19.4), c(-17.6, 10, -16, 17), c(-18.4, 9, -15, 8), c(-18.8, 8, -14, 6)]); for (let i = 0; i < 6; i++) lados((s) => d.perno([s * 11.8, -14.9, -15.6 + i * 6.7], '-y', 0.4)); return d; }
export function jpBombaAceite() { const d = new Moto(); return d.suave(COLOR, [11, 6, 7], [0, -11, 11.6], 1).torno(COLOR, [[0, 15], [4.4, 15], [4.4, 15.8], [2, 16.4], [0, 16.4]], [0, -11, 0], 'z', 36).cil(J.aceroPulido, 0.8, 3.4, [0, -11, 17.6], 'z', 20).suave(J.negro, [3, 2, 3.4], [5.6, -12, 10], 0.4).perno([-4.4, -8.6, 15.2], '+z', 0.45).perno([4.4, -8.6, 15.2], '+z', 0.45).perno([-4.4, -13.2, 15.2], '+z', 0.45); }
export const jpColador = () => new Moto().tubo(J.plastico, [[-2, -13, 9], [-3, -15.4, 5], [-1, -16.4, -2]], 1.3, 24, 16).suave(J.plastico, [8, 1.8, 9], [0, -16.6, -5], 0.7).suave(J.acero, [6, 0.2, 7], [0, -17.55, -5], 0.08);
export const jpCadenaBomba = () => new Moto().cadena(J.acero, lazo([[0, 0, 2.3, 1], [0, -11, 2.7, 1]].reverse()), 48, 18.6, 0.6, 0.62, 0.2);
export function jpFiltroCaja() { // adaptador del filtro con el enfriador de aceite, en el valle de la V
  const d = new Moto(); d.suave(J.plastico, [9.4, 5, 24], [0, 17.4, -2], 1.2).buje(J.plastico, 4.2, 3.7, 18, 25.4, [0, 0], 'y');
  return new Moto().unir(d, new THREE.Matrix4()).suave(J.aluminio, [8, 3.4, 9.6], [0, 21.2, -9], 0.4);
}
export const jpEnfriador = () => { const d = new Moto(); for (let i = 0; i < 7; i++) d.suave(J.aluminio, [8, 0.42, 9.8], [0, i * 0.56, 0], 0.2); return d.caja(J.aluminio, [6.6, 4, 8.4], [0, 1.6, 0]); };
export const jpElementoFiltro = () => { const d = redonda(); for (let i = 0; i < 40; i++) { const [x, z] = polar(2.7, i * Math.PI / 20); d.caja(J.beige, [1.2, 6, 0.12], [x, 0, z], [0, -i * 9, 0]); } lados((s) => d.unir(new Moto().buje(J.naranja, 3.4, 1.7, s * 3 - 0.2, s * 3 + 0.2, [0, 0], 'y'), new THREE.Matrix4())); return d; };
export const jpTapaFiltro = () => { const d = redonda(); d.torno(J.plastico, [[0, 2.6], [3, 2.6], [4.4, 1.6], [4.4, 0], [3.6, 0]].reverse(), [0, 0, 0], 'y', 40).cil(J.plastico, 1.5, 1.4, [0, 3.2, 0], 'y', 6); for (let i = 0; i < 18; i++) d.caja(J.plastico, [0.5, 1.4, 0.5], [polar(4.4, i * Math.PI / 9)[0], 0.8, polar(4.4, i * Math.PI / 9)[1]]); return d; };

// ---------- Culatas ----------
const H0 = DECK + 0.14, TOPE = H0 + 7.6;
const PERNOS = [-1, 1].flatMap((s) => [-16.6, -5.9, 5, 15.8].map((z) => [s * 5.9, z]));
export const jpJuntaCulata = (izq) => { const zs = zc(izq), d = new Moto().placa(J.acero, conHuecos(rect(13.8, 38, 1), ...zs.map((z) => hueco(R + 0.1, 0, -z)), ...PERNOS.map(([x, z]) => hueco(0.66, x, z))), DECK, DECK + 0.12, 0, 32); for (const z of zs) d.unir(new Moto().buje(J.oscuroMetal, R + 0.45, R + 0.1, DECK, DECK + 0.16, [0, 0], 'y'), new THREE.Matrix4().makeTranslation(0, 0, z)); return d; };
export function jpCulata(izq) { // el multiple de escape va fundido en la misma pieza
  const d = new Moto(), a = adm(izq), zs = zc(izq), W = 18.6;
  const valv = zs.flatMap((z) => [-1, 1].flatMap((k) => [hueco(1.9, a * 2.1, -(z + k * 2)), hueco(1.55, -a * 2.1, -(z + k * 2))]));
  d.placa(COLOR, conHuecos(rect(W, 38, 1.2), ...valv, ...zs.map((z) => hueco(0.75, 0, -z)), ...PERNOS.map(([x, z]) => hueco(0.66, x, z))), H0, H0 + 1.4, 0.1, 18);
  const marco = rect(W, 38, 1.2); marco.holes.push(interior(rect(W - 1.8, 36.2, 1))); d.placa(COLOR, marco, H0 + 1.4, TOPE, 0.1);
  zs.forEach((z) => d.en([0, 0, z], [0, 0, 0], (c) => { c.buje(COLOR, 1.75, 1.3, H0 + 1.2, TOPE + 1, [0, 0], 'y'); c.en([a * 9.5, H0 + 4.6, 0], [0, 0, a * 28], (q) => q.suave(COLOR, [3, 5, 8], [0, 0, 0], 0.5).suave(J.negroMate, [0.1, 3.2, 6.2], [a * 1.52, 0, 0], 0.02)); }));
  // Colector fundido y su unica salida, hacia abajo
  d.suave(COLOR, [4, 5, 31], [-a * 10, H0 + 3.4, 0], 1.6).torno(COLOR, [[2.6, 0], [4.4, 0], [4.4, 1.2], [3.6, 2], [3.6, 6]], [-a * 11.6, H0 - 1.6, -5], 'y', 32).cil(J.negroMate, 2.7, 0.1, [-a * 11.6, H0 - 1.66, -5], 'y', 24);
  for (const x of [-LEVA[0], LEVA[0]]) for (const z of [-17, -5.6, 4.8, 16.2]) d.extr(COLOR, contorno([[x - 2.2, H0 + 4.4], [x + 2.2, H0 + 4.4], [x + 2.2, LEVA[1]], [x + 1.45, LEVA[1]], [x, LEVA[1] - 1.45], [x - 1.45, LEVA[1]], [x - 2.2, LEVA[1]]], 0.3), z - 0.8, z + 0.8);
  return Object.assign(d, { cajas: [[0, H0 + 3, 0, 16, 6, 37]] });
}
export const jpPernoCulata = () => new Moto().cil(J.oscuroMetal, 0.55, 12.6, [0, 0, 0], 'y', 16).buje(J.zinc, 1.1, 0.6, 6.2, 6.5, [0, 0], 'y').cil(J.oscuroMetal, 0.9, 0.9, [0, 6.95, 0], 'y', 12);
// Ajustador y balancin, en el marco de cada valvula. s: lado de afuera de la bancada.
const AJ = 2.7;
export const jpAjustador = (s) => { const d = new Moto(); return d.cil(J.aceroPulido, 0.62, 3.4, [s * AJ, 3.7, 0], 'y', 22).geo(J.aceroPulido, new THREE.SphereGeometry(0.46, 14, 10), [s * AJ, 5.5, 0]).aro(J.oscuroMetal, 0.62, 0.05, [s * AJ, 4.2, 0], 'y', 24); };
export const jpBalancin = (s) => { const d = new Moto(); lados((k) => d.extr(J.hierro, contorno([[s * -0.6, 5.7], [s * 3.4, 5.8], [s * 3.3, 6.5], [s * 2, 6.9], [s * 0.4, 6.8], [s * -0.7, 6.3]], 0.25), k * 0.62 - 0.12, k * 0.62 + 0.12)); return d.cil(J.aceroPulido, 0.85, 0.95, [s * 1.3, 6.45, 0], 'z', 28).cil(J.acero, 0.4, 1.6, [s * 1.3, 6.45, 0], 'z', 16).caja(J.hierro, [1, 0.3, 1.3], [0, 5.9, 0]).geo(J.hierro, new THREE.SphereGeometry(0.62, 14, 8, 0, 6.29, 0, 1.6), [s * AJ, 5.75, 0]); };
export function jpArbolLevas(izq, escape) {
  const d = new Moto(), x = LEVA[0] * adm(izq) * (escape ? -1 : 1), base = izq ? 60 : 0;
  d.cil(J.hierro, 1.1, 38, [0, 0, 0.4], 'z', 28);
  for (const z of [-17, -5.6, 4.8, 16.2]) d.cil(J.aceroPulido, 1.4, 1.8, [0, 0, z], 'z', 28);
  zc(izq).forEach((z, i) => [-1, 1].forEach((k) => {
    const a = rad(-90 + base + i * 120 + (escape ? 105 : 0)), s = new THREE.Shape();
    s.absarc(0, 0, 1.6, a + rad(85), a - rad(85) + Math.PI * 2, false); s.absarc(...polar(1.1, a), 0.95, a - rad(62), a + rad(62), false); s.closePath();
    d.extr(J.aceroPulido, s, z + k * 2 - 0.55, z + k * 2 + 0.55, 0.06, 18);
  }));
  return new Moto().unir(d, new THREE.Matrix4().makeTranslation(x, LEVA[1], 0));
}
export function jpPuentesLevas() { const d = new Moto(); for (const x of [-LEVA[0], LEVA[0]]) for (const z of [-17, -5.6, 4.8, 16.2]) { const s = new THREE.Shape(), y = LEVA[1]; s.moveTo(x - 2.5, y); s.lineTo(x - 1.45, y); s.absarc(x, y, 1.45, Math.PI, 0, true); s.lineTo(x + 2.5, y); s.lineTo(x + 2.5, y + 1.1); s.lineTo(x + 1.2, y + 2.1); s.lineTo(x - 1.2, y + 2.1); s.lineTo(x - 2.5, y + 1.1); s.closePath(); d.extr(COLOR, s, z - 0.8, z + 0.8, 0.08); lados((k) => d.perno([x + k * 2, y + 1.1, z], '+y', 0.36)); } return d; }
const contTapa = (k = 1) => rect(18.8 * k, 38.2 - (1 - k) * 18.8, 1.8);
export const jpJuntaTapa = (izq) => { const s = contTapa(); s.holes.push(interior(rect(17.4, 36.8, 1.4))); const d = new Moto().placa(J.hule, s, TOPE, TOPE + 0.3); for (const z of zc(izq)) d.aro(J.hule, 2, 0.22, [0, TOPE + 1.1, z], 'y', 28); return d; };
export function jpTapaCulata(izq) { // tapa plastica negra con los pozos de las bobinas
  const d = new Moto(), c = (y, w, l, r) => rect(w, l, r).getPoints(8).map((p) => [p.x, y, -p.y]), y = TOPE + 0.3;
  d.piel(J.plastico, [c(y, 19, 38.4, 1.8), c(y + 1, 19, 38.4, 1.8), c(y + 1.01, 17.8, 37.2, 2), c(y + 4.6, 17.2, 36.6, 2.6), c(y + 5.8, 14.6, 34, 3)]);
  for (const x of [-LEVA[0], LEVA[0]]) d.piel(J.plastico, [-17, -16, 16, 17].map((z, i) => Array.from({ length: 16 }, (_, j) => { const a = j / 15 * Math.PI, r = i % 3 ? 2.9 : 1.6; return [x + Math.cos(a) * r, y + 4 + Math.sin(a) * r * 0.9, z]; })), { cerrada: false });
  for (const z of zc(izq)) d.buje(J.plastico, 2.3, 1.6, 0, 0.01).torno(J.plastico, [[2.8, 0], [2.4, 1.2], [1.6, 1.2]], [0, y + 5.4, z], 'y', 28).cil(J.negroMate, 1.55, 0.1, [0, y + 6.55, z], 'y', 20);
  for (const z of [-16, -5.4, 5.4, 16]) lados((s) => d.perno([s * 8.9, y + 1, z], '+y', 0.42));
  return d;
}
export const jpTuboBujia = () => new Moto().buje(J.acero, 1.42, 1.28, -4, 4.4, [0, 0], 'y').aro(J.hule, 1.45, 0.14, [0, 3.8, 0]);
export const jpBobina = () => new Moto().cil(J.negroMate, 1.05, 11, [0, -5.4, 0], 'y', 20).suave(J.negro, [3.4, 3, 5.6], [0, 1.4, -0.6], 0.6).suave(J.negro, [2.4, 1.6, 2.4], [0, 1.6, -4], 0.3).perno([0, 1.4, 2.6], '+y', 0.42);

// ---------- Distribucion por cadenas ----------
const fase = (izq, esc) => enMotor(izq, LEVA[0] * adm(izq) * (esc ? -1 : 1), LEVA[1]);
export const INTERMEDIO = [0, 14];
const Z1 = 20, Z2 = { true: 21.3, false: 22.6 };   // planos de las cadenas
export const jpPinonCiguenal = () => redonda().engrane(J.hierro, 21, 2.6, 19.6, 20.4, [0, 0], 1.98, { alto: 0.4, recto: false }).buje(J.hierro, 2.5, 1.98, 19.2, 19.6).engrane(J.hierro, 18, 2.2, 18.3, 18.9, [0, 0], 1.98, { alto: 0.4, recto: false });
export function jpEngraneIntermedio() { const d = redonda(); d.engrane(J.hierro, 32, 3.9, 19.6, 20.4, [0, 0], 1.3, { alto: 0.4, recto: false }).buje(J.hierro, 2, 1.3, 19.4, 23.4); for (const k of [true, false]) d.engrane(J.hierro, 30, 3.7, Z2[k] - 0.4, Z2[k] + 0.4, [0, 0], 1.3, { alto: 0.4, recto: false }); return d; }
export function jpVariador(esc) { // engrane con el variador de fase adentro
  const d = redonda(); d.engrane(J.hierro, 42, 5.2, -0.4, 0.4, [0, 0], 1.3, { alto: 0.4, recto: false }).torno(J.oscuroMetal, [[0, 3.4], [2, 3.4], [2, 2.8], [4.6, 2.6], [4.8, 2.2], [4.8, -1], [1.3, -1]].reverse(), [0, 0, 0], 'z', 48);
  for (let i = 0; i < 5; i++) d.allen([...polar(3.7, i * 1.2566), 2.7], '+z', 0.36);
  return d.cil(esc ? J.zinc : J.laton, 1.2, 0.6, [0, 0, 3.6], 'z', 6);
}
export const jpCadenaPrimaria = () => new Moto().cadena(J.acero, lazo([[0, 0, 2.75, 1], [...INTERMEDIO, 4.05, 1]]), 66, Z1, 0.8, 0.66, 0.2);
export function jpCadenaSecundaria(izq) { const e = fase(izq, true), a = fase(izq, false), r = 5.35, i = [...INTERMEDIO, 3.85, 1]; return new Moto().cadena(J.acero, lazo(izq ? [i, [...e, r, 1], [...a, r, 1]] : [i, [...a, r, 1], [...e, r, 1]]), 118, Z2[izq], 0.8, 0.66, 0.2); }
const patin = (d, m, a, b, comba, z, g = 0.9) => { const n = 14, dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy), nx = -dy / l, ny = dx / l; return d.piel(m, Array.from({ length: n + 1 }, (_, i) => { const t = i / n, k = comba * 4 * t * (1 - t), x = a[0] + dx * t + nx * k, y = a[1] + dy * t + ny * k; return [[x - nx * g / 2, y - ny * g / 2, z - 0.5], [x + nx * g / 2, y + ny * g / 2, z - 0.5], [x + nx * g / 2, y + ny * g / 2, z + 0.5], [x - nx * g / 2, y - ny * g / 2, z + 0.5]]; })); };
export function jpGuia(cual) { // 0 primaria, 1 secundaria izquierda, 2 secundaria derecha
  const d = new Moto(); if (!cual) return patin(d, J.plastico, [4.2, 2.6], [5.3, 11.6], -0.3, Z1).perno([4.6, 3.6, Z1 + 0.5], '+z', 0.4).perno([5.2, 10.6, Z1 + 0.5], '+z', 0.4);
  const izq = cual === 1, a = fase(izq, true), s = izq ? 1 : -1; return patin(d, J.plastico, [s * 4.6, 12.4], [a[0] + s * -1.4, a[1] - 6.6], -s * 0.5, Z2[izq]).perno([s * 7, 14, Z2[izq] + 0.5], '+z', 0.4);
}
export function jpBrazoTensor(cual) { // 0 primario, 1 izquierdo, 2 derecho
  const d = new Moto(); if (!cual) return patin(d, J.blanco, [-4.2, 2.6], [-5.3, 11.6], 0.3, Z1);
  const izq = cual === 1, a = fase(izq, false), s = izq ? 1 : -1; return patin(d, J.blanco, [s * 0.6, 19], [a[0] - s * 5.2, a[1] - 2.4], s * 0.3, Z2[izq]).perno([s * 0.6, 19, Z2[izq] + 0.5], '+z', 0.45);
}
export const jpTensorCadena = () => new Moto().suave(J.aluminio, [5, 2.6, 1.6], [0, 0, 0], 0.4).cil(J.aceroPulido, 0.6, 2, [3.2, 0, 0], 'x', 18).perno([-1.4, 0, 0.8], '+z', 0.4).perno([1.4, 0, 0.8], '+z', 0.4);
const CARATULA = () => [[-12.4, -14.6], [12.4, -14.6], [12.6, -4], [14.6, 6], enMotor(true, 9.4, DECK + 2), enMotor(true, 9.6, TOPE), enMotor(true, -8.6, TOPE), [0, 25], enMotor(false, 8.6, TOPE), enMotor(false, -9.6, TOPE), enMotor(false, -9.4, DECK + 2), [-14.6, 6], [-12.6, -4]];
export function jpTapaDistribucion() {
  const d = new Moto(), p = CARATULA(), s = contorno(p, 2); s.holes.push(hueco(3));
  const m = contorno(p, 2); m.holes.push(interior(contorno(p.map(([x, y]) => [x * 0.94, 5 + (y - 5) * 0.955]), 2)));
  d.extr(COLOR, s, 26.4, 27.2, 0.2, 20).extr(COLOR, m, 19.2, 26.5, 0.1);
  for (const izq of [true, false]) { const [x, y] = fase(izq, false), [u, v] = fase(izq, true); for (const [a, b] of [[x, y], [u, v]]) d.torno(COLOR, [[6.5, 19.4], [6.5, 26.8], [5.4, 27.8], [0, 27.8]], [a, b, 0], 'z', 44).cil(COLOR, 6.5, 0.4, [a, b, 27], 'z', 44); }
  for (const q of p.filter((_, i) => i !== 7)) d.perno([q[0] * 0.95, q[1] * 0.95, 27.2], '+z', 0.45);
  for (const [a, b] of [[-8, -10], [8, -10], [-8, 10], [8, 10]]) d.caja(COLOR, [0.7, 9, 0.6], [a, b, 27.3], [0, 0, a * b > 0 ? -20 : 20]);
  return d.buje(COLOR, 4, 3, 27, 28.2);
}

// ---------- Accesorios al frente ----------
export const ZB = 27.6;                        // plano trasero de la correa
export const ACC = { alternador: [20.4, 4, 3], bombaAgua: [2, 16.6, 5.8], bombaDir: [-18, 12.6, 5.8], aire: [-19.6, -3.6, 5.6], tensor: [-10, -10.6, 3.2], loca: [14.4, 15.4, 3.2] };
export function jpCorreaAccesorios() { const v = (k, s = 1, r = 0) => [ACC[k][0], ACC[k][1], ACC[k][2] + r, s]; return cinta(new Moto(), J.hule, lazo([[0, 0, 7.6, 1], v('alternador'), v('loca', -1, 0.45), v('bombaAgua'), v('bombaDir'), v('aire'), v('tensor', -1, 0.45)]), ZB + 0.1, ZB + 3.1, 0.42); }
export function jpBombaAgua() { const d = new Moto(); d.torno(COLOR, [[0, 27.2], [6.4, 27.2], [6.4, 27.7], [3.2, 28], [3, 28.6], [0, 28.6]], [0, 0, 0], 'z', 40).cil(J.aceroPulido, 1.3, 1.4, [0, 0, 28.6], 'z', 24).cil(J.plastico, 4.6, 0.4, [0, 0, 26], 'z', 30); for (let i = 0; i < 7; i++) d.caja(J.plastico, [3, 0.4, 1.4], [...polar(2.8, i * 0.897), 25.2], [0, 0, i * 51.4 + 24]).perno([...polar(5.7, i * 0.897), 27.7], '+z', 0.36); return d.suave(COLOR, [5, 5.6, 1.6], [6, 3.6, 26.4], 1); }
export const jpTubo = (pts, r, m = 'aluminio') => new Moto().tubo(J[m], pts, r, pts.length * 12, 18);

// ---------- Admision, escape y union con la caja ----------
export function jpMultipleBajo() { // seis conductos cortos en el valle, con los asientos de los inyectores
  const d = new Moto();
  for (const izq of [true, false]) for (const z of zc(izq)) {
    const p = enMotor(izq, adm(izq) * 11, H0 + 5.4), s = izq ? 1 : -1;
    d.tubo(J.aluminio, [[p[0] + s * 0.6, p[1] - 0.6, z], [p[0] - s * 0.4, p[1] + 2, z], [s * 5, 36.4, z], [s * 5, 38.4, z]], 2.3, 20, 18);
    d.en([p[0], p[1], z], [0, 0, izq ? 88 : -88], (q) => q.suave(J.aluminio, [6, 0.9, 8], [0, 0, 0], 0.3));
  }
  return d.placa(J.aluminio, rect(17.6, 36, 1.4), 38, 39.2, 0.15);
}
export const jpJuntaAdm = () => { const s = rect(5.6, 7.4, 1.6); s.holes.push(interior(rect(4.4, 6.2, 1.4))); return new Moto().placa(J.naranja, s, 0, 0.3); };
export function jpPlenum() { // camara superior de plastico negro, con la boca del acelerador al frente
  const d = new Moto(), c = (y, w, a, b, r) => contorno([[-w, a], [w, a], [w, b], [-w, b]], r).getPoints(8).map((p) => [p.x, y, p.y]);
  d.placa(J.plastico, rect(17.6, 36, 1.4), 39.5, 40.7, 0.15).piel(J.plastico, [c(40.6, 8, -17, 17, 2), c(41.6, 13, -18, 18, 4), c(44.4, 13.6, -18.6, 18.6, 4), c(46, 11.4, -16.4, 16.4, 4)]);
  for (let i = 0; i < 6; i++) d.tubo(J.plastico, [[-13.2, 41.6, -15 + i * 6], [-8, 45.7, -15 + i * 6], [0, 46.4, -15 + i * 6], [8, 45.7, -15 + i * 6], [13.2, 41.6, -15 + i * 6]], 1.5, 30, 12);
  return d.cil(J.plastico, 4.6, 5, [6, 43, 20.4], 'z', 32).suave(J.plastico, [10, 9, 1.2], [6, 43, 22.6], 1);
}
export const jpInyector = (izq) => { const s = izq ? 1 : -1; return new Moto().en([s * 9.6, 36.6, 0], [0, 0, s * 24], (q) => q.cil(J.negro, 0.85, 2.8, [0, 0.6, 0], 'y', 20).cil(J.acero, 0.5, 1.6, [0, -1.4, 0], 'y', 16).cil(J.laton, 0.42, 0.5, [0, -2.4, 0], 'y', 14).suave(J.negro, [2, 1.3, 1.5], [s * 1.4, 1, 0], 0.2).aro(J.hule, 0.55, 0.13, [0, 2.1, 0], 'y', 20).aro(J.azul, 0.5, 0.12, [0, -1.9, 0], 'y', 20)); };
export function jpRiel() { const d = new Moto(); lados((s) => { d.tubo(J.acero, [[s * 9.2, 39.6, -14.6], [s * 9.2, 39.6, 0], [s * 9.2, 39.6, 14.6]], 0.8, 12, 16); for (const z of [-7, 6]) d.suave(J.acero, [2.4, 0.6, 2], [s * 10, 39, z], 0.2).perno([s * 10.6, 39.3, z], '+y', 0.36); }); return d.tubo(J.acero, [[9.2, 39.6, -14.6], [8, 40, -18.6], [0, 40, -19.6], [-8, 40, -18.6], [-9.2, 39.6, -14.6]], 0.45, 30, 10); }
export function jpTapaMotor() { const d = new Moto(), c = (y, w, a, b, r) => contorno([[-w, a], [w, a], [w * 0.86, b], [-w * 0.86, b]], r).getPoints(8).map((p) => [p.x, y, p.y]); d.piel(J.negro, [c(46.4, 17.4, -18, 17, 4), c(48, 17, -17.6, 16.6, 4), c(48.8, 15.4, -16, 15, 4)]); for (const x of [-11, 11]) d.suave(J.negro, [1.4, 0.6, 26], [x, 48.9, -1], 0.25); return d.lamina(impreso('jp-v6', 512, 150, (g, w, h) => { texto(g, 'PENTASTAR', w / 2, h * 0.32, 62, '#c9cdd0', { peso: 800, alinear: 'center' }); texto(g, '3.6  V6  24V  VVT', w / 2, h * 0.76, 42, '#a5abb0', { peso: 700, alinear: 'center' }); }, { transparent: true, side: THREE.DoubleSide }), rect(19, 5.6, 0.3), (u, v) => [u, 48.9, -v], { canto: 0, paso: 60, dentro: [0, 0, 0] }); }
export function jpVolanteMotor() { // volante de inercia de la caja manual
  const d = redonda(); d.torno(J.hierro, [[2, -20.6], [14.6, -20.6], [14.6, -22.6], [13.4, -23.4], [8, -23.4], [7, -22.4], [2, -22.4], [2, -20.6]], [0, 0, 0], 'z', 72).engrane(J.acero, 126, 15, -21.8, -20.6, [0, 0], 14.5, { alto: 0.36 });
  for (let i = 0; i < 8; i++) d.perno([...polar(3.4, i * Math.PI / 4), -22.4], '-z', 0.6); for (let i = 0; i < 6; i++) d.cil(J.negroMate, 0.45, 0.1, [...polar(12.8, i * Math.PI / 3), -23.42], 'z', 12); return d;
}
export function jpEscudoCulata(izq) { const a = -adm(izq), d = new Moto(), c = (x, y, w) => Array.from({ length: 14 }, (_, i) => [a * x, y, -w + 2 * w * i / 13]); return d.piel(J.galvanizado, [c(9.6, H0 + 7, 15), c(13, H0 + 5.6, 15.6), c(13.6, H0 + 2, 15.6)], { tapas: false, cerrada: false }); }
