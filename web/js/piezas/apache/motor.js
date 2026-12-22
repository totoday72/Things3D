// Motor de la Apache RTR 200 4V: 197.75 cc, un cilindro inclinado, SOHC de 4 valvulas, aire y
// aceite, con carburador. Origen en el centro del cigueñal. Izquierda (z negativo): cadenilla,
// arranque y volante. Derecha: balanceador, bomba de aceite, clutch y filtro.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, encoger, polar, correa, rad, anillo } from './../moto/forma.js';
import { tapaLateral, pernosTapa, valvula, selloValvula, asientoResorte, resorteValvula, platillo, cuna } from './../moto/motor.js';
import { Moto, A, EJES, INCLINACION, lados, orden } from './medidas.js';

const { primario: PRIM, secundario: SEC, balanceador: BAL, tambor: TAMBOR, barraP: BARRA_P, barraS: BARRA_S, cambio: CAMBIO, bomba: BOMBA, filtro: FILTRO } = EJES;
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const rz = (w, h, r, cx = 0, cz = 0) => rect(w, h, r, cx, -cz);
const huecoRz = (w, h, r, cx = 0, cz = 0) => new THREE.Path(rz(w, h, r, cx, cz).getPoints(8).reverse());
const sector = (r, ri, a, b) => { const s = new THREE.Shape(); s.absarc(0, 0, r, a, b, false); s.absarc(0, 0, ri, b, a, true); s.closePath(); return s; };

// ---------- Carcasas ----------
const CARTER = [[6.45, 5.6], [9.4, 3.4], [10.9, -0.6], [10.9, -5.2], [8.6, -9.4], [3, -10.8], [-8, -10.9], [-17, -10.4], [-20.6, -7.4],
  [-21, -2], [-19, 2.6], [-15.2, 6], [-9.5, 6.6], [-5.6, 6.2], [-3.06, 7.98]];
const TAPA_D = [[9.6, 2.6], [10.9, -2], [10.6, -7.4], [7.4, -10.4], [-4, -10.7], [-14, -9.4], [-19.4, -4.6], [-20, 2], [-17.6, 8], [-12, 11],
  [-6.4, 9.8], [-2, 6.4], [4, 5.2]];
const TAPA_I = [[9, 2.8], [9.6, -2.2], [7.6, -7.4], [2, -9.6], [-5.6, -9.4], [-7.8, -5.2], [-8.2, 0.4], [-11.4, 5.6], [-11.6, 10.6], [-8.4, 12.8],
  [-4.6, 11.2], [2, 8.4], [6.4, 6.2]];
const PERNOS = [[8.4, 3], [9.9, -0.6], [9.8, -5], [7.8, -8.6], [2.6, -9.9], [-7.6, -10], [-16.4, -9.5], [-19.6, -7], [-20, -2], [-17.9, 2.4], [-14.4, 5.2]];
const ALOJAMIENTOS = { cig: [[0, 0], 3.6, 3.6], prim: [PRIM, 1.6, 2.1], sec: [SEC, 2.35, 1.6], bal: [BAL, 2.1, 2.1], tam: [TAMBOR, 0.9, 1.9] };
export function aCarcasa(l) {
  const d = new Moto(), m = A.motorNegro, dentro = encoger(CARTER, 0.6);
  const a = CARTER[0], b = CARTER.at(-1), ia = dentro[0], ib = dentro.at(-1);
  const mez = (p, q, k) => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k], z = (u, v) => orden(l * u, l * v);
  d.extr(m, contorno([mez(a, b, 0.1), ...CARTER, mez(b, a, 0.1), mez(ib, ia, 0.06), ...[...dentro].reverse(), mez(ia, ib, 0.06)], 0.9, true), ...z(0.02, 4.2));
  const huecos = Object.values(ALOJAMIENTOS).map(([c, i, r]) => hueco(l < 0 ? i : r, ...c));
  huecos.push(hueco(0.72, ...CAMBIO));
  const pared = contorno(CARTER, 1); pared.holes.push(...huecos);
  d.extr(m, pared, ...z(4.2, 4.9));
  const cara = contorno(l < 0 ? TAPA_I : TAPA_D, 1.6);
  cara.holes.push(...(l > 0 ? huecos : [huecos[0]]));
  if (l < 0) cara.holes.push(hueco(1.6, ...EJES.marcha));
  d.extr(m, cara, ...z(4.8, 5.3));
  for (const [c, i, r] of Object.values(ALOJAMIENTOS)) { const q = l < 0 ? i : r; d.buje(A.fundicionClara, q + 0.4, q, ...z(c[0] || c[1] ? 3.8 : 3.1, 5.2), c); }
  for (const p of PERNOS) { d.cil(m, 0.75, 5, [...p, l * 2.6], 'z', 16); if (l < 0) d.perno([...p, -5.2], '-z', 0.4); }
  // Orejas que se atornillan al chasis
  for (const [x, y] of [[12, -7.6], [12.4, 1.2], [-22.6, 1.4], [-22, -9]]) {
    d.extr(m, conHuecos(circulo(1.3, x, y), hueco(0.48, x, y)), ...z(0.3, 3)).caja(m, [2.6, 1.9, 2.7], [x - Math.sign(x) * 1.7, y, l * 1.65]);
  }
  return d;
}
export function aTapaColador() { const d = redonda(); d.cil(A.zinc, 3.3, 0.5, [0, 0, 0], 'y', 40).cil(A.zinc, 2.6, 0.3, [0, -0.35, 0], 'y', 36); for (let i = 0; i < 3; i++) { const [x, z] = polar(2.9, i * 2.094); d.perno([x, -0.25, z], '-y', 0.34); } return d; }
export function aColador() { const d = redonda(); return d.buje(A.acero, 2.4, 2.2, 0, 1.4, [0, 0], 'y').cil(A.laton, 2.2, 0.1, [0, 0.9, 0], 'y', 32).aro(A.hule, 2.4, 0.12, [0, 0, 0]); }
export function aSensorVelocidad() { return new Moto().cil(A.negro, 0.8, 2.2, [0, 0, 0], 'y', 20).suave(A.negro, [3.4, 0.6, 1.6], [0.8, 1, 0], 0.2).perno([2, 1.3, 0], '+y', 0.32).suave(A.negro, [1.2, 1.4, 1.2], [-0.4, 1.8, 0], 0.2); }
export function aSwicheNeutro() { return new Moto().cil(A.negro, 1, 0.8, [0, 0, 0], 'z', 24).cil(A.laton, 0.3, 0.6, [0, 0, 0.6], 'z', 12).suave(A.negro, [2.8, 1, 0.4], [0, 0, -0.1], 0.2).cil(A.zinc, 0.25, 0.5, [0, 0, -0.6], 'z', 10); }

// ---------- Cigueñal, piston y balanceador ----------
const CODO = 2.89, PASADOR = CODO + 10.7;
export const ALTO_PISTON = PASADOR;
export function aCiguenal() {
  const d = new Moto(), g = rad(-INCLINACION), m = new Moto();   // el codo sigue la linea del cilindro
  const alma = () => { const s = new THREE.Shape(); s.absarc(0, 0, 5, rad(200), rad(-20), false); s.absarc(0, CODO, 1.9, rad(12), rad(168), false); s.closePath(); return conHuecos(s, hueco(0.4, -2.8, -2.2), hueco(0.4, 2.8, -2.2)); };
  m.extr(A.hierro, alma(), 0.95, 2.8, 0.15, 28).extr(A.hierro, alma(), -2.8, -0.95, 0.15, 28).cil(A.aceroPulido, 1.55, 5.4, [0, CODO, 0], 'z', 28);
  const viga = (w0, w1) => contorno([[-w0, CODO + 1.5], [w0, CODO + 1.5], [w1, PASADOR - 0.9], [-w1, PASADOR - 0.9]], 0.3);
  m.extr(A.hierro, viga(1.25, 0.8), -0.25, 0.25);
  lados((s) => m.extr(A.hierro, contorno([[s * 1.25, CODO + 1.5], [s * 0.85, CODO + 1.5], [s * 0.5, PASADOR - 0.9], [s * 0.8, PASADOR - 0.9]], 0.1), -0.55, 0.55));
  m.buje(A.hierro, 2.3, 1.6, -0.8, 0.8, [0, CODO]).buje(A.hierro, 1.2, 0.76, -0.85, 0.85, [0, PASADOR]);
  d.unir(m, new THREE.Matrix4().makeRotationZ(g));
  d.cil(A.aceroPulido, 1.75, 2.4, [0, 0, 4], 'z', 32).cil(A.aceroPulido, 1.1, 4.4, [0, 0, 7.4], 'z', 24).cil(A.aceroPulido, 0.8, 1.6, [0, 0, 10.2], 'z', 20);
  return d.cil(A.aceroPulido, 1.75, 2.4, [0, 0, -4], 'z', 32).cil(A.aceroPulido, 1.3, 3, [0, 0, -6.7], 'z', 24).geo(A.aceroPulido, new THREE.CylinderGeometry(1.2, 0.85, 3.6, 28), [0, 0, -10], [90, 0, 0]).cil(A.aceroPulido, 0.6, 1.4, [0, 0, -12.4], 'z', 18);
}
export function aPiston() {
  const d = redonda(), r = 3.27;
  d.torno(A.aluminio, [[2.8, -1.9], [r, -1.9], [r, 1.1], [3, 1.1], [3, 1.4], [r, 1.4], [r, 1.65], [3, 1.65], [3, 1.77], [r, 1.77], [r, 2.05], [3, 2.05], [3, 2.17], [r, 2.17], [r, 2.7], [3.15, 2.8], [0, 2.8]], [0, 0, 0], 'y', 64);
  d.torno(A.aluminio, [[2.8, -1.9], [2.8, 2], [0, 2.2]], [0, 0, 0], 'y', 48);
  lados((s) => { d.buje(A.aluminio, 1.2, 0.76, ...orden(s * 1.15, s * 3.1)); for (const z of [-1.45, 1.45]) d.cil(A.fundicion, 1.1, 0.05, [s * 1.5, 2.81, z], 'y', 28); }); // cuatro rebajes de valvula
  return d;
}
export function aAnillos() {
  const d = redonda();
  for (const [y, h, m] of [[2.05, 0.12, A.cromo], [1.65, 0.12, A.oscuroMetal], [1.1, 0.28, A.acero]]) d.placa(m, sector(3.32, 3.02, rad(2), rad(358)), y, y + h, 0, 48);
  return d;
}
export function aPasador() { return new Moto().buje(A.aceroPulido, 0.75, 0.44, -2.55, 2.55); }
// Rueda dentada con cubo, eje z.
export function aEngrane(n, r, z0, z1, ri, aligerado = 0) {
  const d = redonda();
  d.engrane(A.hierro, n, r, z0, z1, [0, 0], ri, { aligerado, alto: Math.min(0.5, r / n * 4) });
  return d.buje(A.aceroPulido, Math.min(ri + 0.5, r * 0.85), ri, z0 - 0.08, z1 + 0.08);
}
export function aBalanceador() { // eje con masa descentrada
  const d = new Moto();
  d.cil(A.aceroPulido, 1, 9.4, [0, 0, 0], 'z', 24).cil(A.aceroPulido, 0.75, 2.8, [0, 0, 6], 'z', 20);
  return d.extr(A.hierro, (() => { const s = new THREE.Shape(); s.absarc(0, 0, 2.05, rad(-10), rad(190), false); s.closePath(); return s; })(), -3, 3, 0.1, 24);
}
export function aEngraneBal() { // corona montada sobre resortes que quitan el ruido
  const d = redonda();
  d.engrane(A.hierro, 42, 3.71, 5.6, 6.4, [0, 0], 2.7, { alto: 0.32 });
  d.extr(A.acero, conHuecos(circulo(2.6), hueco(0.76), ...[0, 1, 2, 3].map((i) => hueco(0.5, ...polar(1.7, i * Math.PI / 2)))), 5.65, 6.35);
  return d;
}
export function aResorteBal() { return new Moto().en([0, 0, 0], [0, 0, 90], (d) => d.resorte(A.oscuroMetal, 0.32, -0.45, 0.45, 5, 0.07)); }

// ---------- Cilindro, culata y valvulas (marco del cilindro) ----------
const TZ = -5.6;                                   // tunel de la cadenilla
const TUNEL = () => huecoRz(7, 1.8, 0.7, 0, TZ);
const ESPARRAGOS = [[-4.3, 4.2], [4.3, 4.2], [-4.3, -4], [4.3, -4]];
const agujeros = () => ESPARRAGOS.map(([x, z]) => hueco(0.55, x, -z));
const aleta = (d, w, h, y, ...huecos) => d.placa(A.motorNegro, conHuecos(rz(w, h, 1.5, 0, -0.9), ...huecos), y, y + 0.32, 0.06, 10);
export function aCilindro() {
  const d = new Moto();
  d.placa(A.motorNegro, conHuecos(rz(11.6, 13.6, 1.2, 0, -0.9), hueco(3.7), TUNEL(), ...agujeros()), 7.1, 8);
  d.placa(A.motorNegro, conHuecos(rz(10.2, 12.8, 1.5, 0, -0.9), hueco(3.7), TUNEL(), ...agujeros()), 8, 16.3);
  for (let i = 0; i < 9; i++) aleta(d, 13.4, 15.4, 8.7 + i * 0.86, hueco(3.7), TUNEL(), ...agujeros());
  return d.buje(A.hierro, 3.7, 3.3, 5.2, 16.3, [0, 0], 'y');
}
export function aCulata() {
  const d = new Moto(), m = A.motorNegro;
  d.placa(m, conHuecos(rz(11.4, 13.6, 1.4, 0, -0.9), TUNEL(), ...agujeros(), hueco(1.25, -1.5, -1.45), hueco(1.25, -1.5, 1.45), hueco(1.05, 1.5, -1.45), hueco(1.05, 1.5, 1.45)), 16.5, 18.6);
  for (let i = 0; i < 4; i++) aleta(d, 13.4, 15.4, 16.7 + i * 0.86, huecoRz(9.6, 11.8, 1, 0, -0.9));
  d.placa(m, conHuecos(rz(11.4, 13.6, 1.4, 0, -0.9), huecoRz(10.2, 12.4, 1.1, 0, -0.9)), 18.6, 23);
  // Admision atras, escape adelante, conducto de aceite que rodea la camara
  d.torno(m, [[1.4, 0], [2, 0], [2, 1.8], [1.4, 1.8], [1.4, 0]], [-7.2, 20, 0], 'x', 28).suave(m, [0.6, 3.2, 6.4], [-7, 20, 0], 0.3);
  d.torno(m, [[1.5, 0], [2.2, 0], [2.2, 2], [1.5, 2], [1.5, 0]], [5.2, 19.4, 0], 'x', 28);
  lados((s) => d.cil(A.zinc, 0.36, 1.8, [7.6, 19.4, s * 2.7], 'x', 12).cil(m, 0.65, 1.2, [6.6, 19.4, s * 2.7], 'x', 14));
  d.en([0, 17.8, 4.2], [62, 0, 0], (q) => q.buje(m, 1.55, 0.72, 0.4, 2.9, [0, 0], 'y'));
  for (const z of [-3.4, 3.4]) d.cil(m, 0.9, 1.4, [5.8, 21.6, z], 'x', 18);
  for (const [x, z] of ESPARRAGOS) d.cil(A.zinc, 0.9, 0.2, [x, 18.7, z], 'y', 20).cil(A.zinc, 0.78, 0.8, [x, 19.2, z], 'y', 6);
  return d;
}
export function aTapaCulata() {
  const d = new Moto(), m = A.tapaNegra;
  d.placa(m, conHuecos(rz(11.8, 14, 1.6, 0, -0.9), huecoRz(10.2, 12.4, 1.1, 0, -0.9)), 23.1, 23.9, 0.1);
  d.piel(m, [[23.9, 11.2, 13.4, 5], [26.2, 10.8, 13, 5], [27.6, 9.4, 11.8, 4.4], [28.3, 7, 9.4, 4], [28.5, 3.4, 5, 3.4]].map(([y, w, h, e]) => anillo(0, 0, h, w / 2, w / 2, e, 44).map(([, v, u]) => [v, y, u - 0.9])).reverse());
  lados((s) => d.suave(m, [0.6, 0.6, 9.6], [s * 1.9, 28.3, -0.9], 0.25));
  for (const [x, z] of [[-4.8, 5.2], [4.8, 5.2], [-5, -0.9], [5, -0.9], [-4.8, -7], [4.8, -7]]) d.cil(m, 0.85, 2, [x, 24.8, z], 'y', 18).perno([x, 25.8, z], '+y', 0.42);
  return d;
}
const JUNTAS = {
  base: () => conHuecos(rz(11.6, 13.6, 1.2, 0, -0.9), hueco(3.75), TUNEL(), ...agujeros()),
  culata: () => conHuecos(rz(11.2, 13.4, 1.4, 0, -0.9), hueco(3.35), TUNEL(), ...agujeros()),
  tapa: () => conHuecos(rz(11.8, 14, 1.6, 0, -0.9), huecoRz(10.7, 12.9, 1.2, 0, -0.9)),
};
export function aJunta(cual, y) { return new Moto().placa(cual === 'culata' ? A.acero : cual === 'tapa' ? A.hule : A.junta, JUNTAS[cual](), y, y + 0.09); }
export function aPin(l = 1.4, r = 0.5) { return new Moto().buje(A.aceroPulido, r, r * 0.65, 0, l, [0, 0], 'y'); }

// Las formas del tren de valvulas son las de un motor chico, a escala.
const K = 1.2;
const aEscala = (d) => { const q = new Moto().unir(d, new THREE.Matrix4().makeScale(K, K, K)); q.redonda = d.redonda; return q; };
export const aValvula = (r) => aEscala(valvula(r / K));
export const aSelloValvula = () => aEscala(selloValvula());
export const aAsientoResorte = () => aEscala(asientoResorte());
export const aResorteValvula = () => aEscala(resorteValvula());
export const aPlatillo = () => aEscala(platillo());
export const aCunas = () => aEscala(new Moto().unir(cuna(1), new THREE.Matrix4()).unir(cuna(-1), new THREE.Matrix4()));

const LEVA_Y = 23.4, EJE_B = [2.35, 25.6];
export function aArbolLevas() {
  const d = new Moto();
  const lobulo = (a) => { const s = new THREE.Shape(); s.absarc(0, 0, 1.15, a + rad(105), a + rad(255), false); const [x, y] = polar(0.6, a); s.absarc(x, y, 0.9, a - rad(72), a + rad(72), false); s.closePath(); return s; };
  d.cil(A.hierro, 0.75, 8.4, [0, 0, -0.6], 'z', 28).extr(A.aceroPulido, lobulo(rad(-125)), 0.2, 1.4, 0.04).extr(A.aceroPulido, lobulo(rad(-55)), -1.4, -0.2, 0.04);
  d.rodamiento(1.6, 0.75, 2.4, 3.4).rodamiento(1.75, 0.75, -4.2, -3.2);
  return d.cil(A.hierro, 1.2, 0.5, [0, 0, -5], 'z', 24);
}
export function aPlacaLevas() { return new Moto().extr(A.acero, conHuecos(contorno([[-2.4, -1.4], [2.4, -1.4], [2.2, 1], [1, 2], [-1, 2], [-2.2, 1]], 0.7), hueco(0.8)), -4.5, -4.25).allen([-1.8, -0.6, -4.5], '-z', 0.3); }
export function aEngraneLevas() { const d = redonda(); return d.engrane(A.hierro, 34, 2.9, -5.85, -5.3, [0, 0], 0.45, { aligerado: 5, alto: 0.3 }).aro(A.negroMate, 2.1, 0.05, [0, 0, -5.86], 'z'); }
export function aCadenilla() { return new Moto().cadena(A.acero, correa([0, 0], 1.45, [0, LEVA_Y], 2.95), 98, TZ, 0.45, 0.44, 0.17); }
const guia = (s) => (o) => [[0, 0], [0.4, 4], [0.65, 8], [0.5, 12], [0.1, 16.4]].map(([x, y]) => [s * (1.85 + y * 0.062 + x * 0.35 + o), y + 4]);
export function aGuiaCadena(s) {
  const d = new Moto(), l = guia(s);
  d.extr(A.plastico, contorno([...l(0), ...l(0.45).reverse()], 0.4), TZ - 0.4, TZ + 0.4).extr(A.acero, contorno([...l(0.45), ...l(0.6).reverse()], 0.4), TZ - 0.3, TZ + 0.3);
  return d.buje(A.acero, 0.6, 0.3, TZ - 0.5, TZ + 0.5, s < 0 ? l(0.3)[0] : l(0.3)[4]);
}
export function aTensor() {
  const d = new Moto();
  d.suave(A.fundicionClara, [0.7, 4.6, 2.4], [-5.6, 12.6, TZ], 0.25).cil(A.fundicionClara, 0.95, 2.6, [-7.1, 12.6, TZ], 'x', 24).cil(A.zinc, 0.62, 0.45, [-8.5, 12.6, TZ], 'x', 6).cil(A.aceroPulido, 0.4, 2, [-4.4, 12.6, TZ], 'x', 16);
  lados((s) => d.perno([-6, 12.6 + s * 1.75, TZ], '-x', 0.34));
  return d;
}
export function aJuntaTensor() { return new Moto().geo(A.junta, new THREE.ExtrudeGeometry(conHuecos(rect(2.4, 4.6, 0.4), hueco(0.6)), { depth: 0.08, bevelEnabled: false }), [-5.24, 12.6, TZ], [0, 90, 0]); }
// Balancin en horquilla: un rodillo sobre la leva y dos puntas, una para cada valvula.
export function aBalancin(s) {
  const d = new Moto(), [px, py] = EJE_B, z = s < 0 ? 0.8 : -0.8;
  d.buje(A.hierro, 0.95, 0.56, -2.2, 2.2, [s * px, py]);
  lados((q) => {
    d.extr(A.hierro, contorno([[s * 2.2, 26.5], [s * 3.6, 26.1], [s * 4.7, 24.9], [s * 4.3, 23.9], [s * 3.5, 24.4], [s * 2.4, 24.8]], 0.35), q * 1.45 - 0.4, q * 1.45 + 0.4, 0.1);
    d.extr(A.hierro, contorno([[s * 2.3, 26.4], [s * 0.9, 25.9], [s * 0.35, 25.2], [s * 0.9, 24.5], [s * 2.2, 24.9]], 0.4), z + q * 0.52 - 0.12, z + q * 0.52 + 0.12);
  });
  return d.cil(A.cromo, 0.64, 0.8, [s * 0.9, 25.05, z], 'z', 24).cil(A.aceroPulido, 0.25, 1.3, [s * 0.9, 25.05, z], 'z', 14);
}
export function aEjeBalancin(s) { return new Moto().cil(A.aceroPulido, 0.55, 8.6, [s * EJE_B[0], EJE_B[1], -0.4], 'z', 24).cil(A.oscuroMetal, 0.25, 0.1, [s * EJE_B[0], EJE_B[1], 3.92], 'z', 12); }
export function aTornilloBalancin(s, z) { return new Moto().en([s * 4.05, 24.1, z], [0, 0, -s * 20], (d) => d.cil(A.aceroPulido, 0.25, 2.2, [0, 0.5, 0], 'y', 14).cil(A.zinc, 0.48, 0.38, [0, 1.15, 0], 'y', 6)); }

// ---------- Lado derecho: bomba, clutch y tapa ----------
export function aBomba() {
  const d = new Moto();
  d.extr(A.aluminio, contorno([[-2.6, -1.6], [2.6, -1.6], [2.9, 0.8], [0, 2.7], [-2.9, 0.8]], 1), 5.35, 6.5, 0.1).cil(A.aceroPulido, 0.45, 1.4, [0, 0, 7], 'z', 18);
  for (const p of [[-2.1, -0.9], [2.1, -0.9], [0, 2]]) d.perno([...p, 6.5], '+z', 0.32);
  return d;
}
const CL = 8.05;
export function aCampana() {
  const d = redonda();
  d.engrane(A.hierro, 74, CL, 6.7, 7.7, [0, 0], 1.55, { alto: 0.34 }).torno(A.fundicion, [[1.55, 7.7], [6.3, 7.7], [6.3, 8.1], [1.55, 8.1]], [0, 0, 0], 'z', 56);
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; d.extr(A.fundicion, sector(6.35, 5.95, a, a + 0.37), 8.1, 11.9); }
  for (let i = 0; i < 6; i++) d.cil(A.oscuroMetal, 0.8, 1.1, [...polar(4.1, i / 6 * Math.PI * 2 + 0.3), 7.2], 'z', 18);
  return d;
}
export function aMaza() { // corona interna, con las rampas del clutch antirrebote
  const d = redonda();
  d.engrane(A.aluminio, 32, 4.2, 8.6, 11.2, [0, 0], 0.95, { alto: 0.42 }).torno(A.aluminio, [[0.95, 8.4], [5.6, 8.4], [5.6, 8.7], [0.95, 8.7]], [0, 0, 0], 'z', 48);
  for (let i = 0; i < 3; i++) { const a = i * 2.094 + 0.5; d.buje(A.aluminio, 0.7, 0.28, 11.2, 12, polar(2.6, a)).caja(A.aluminio, [1.3, 1.4, 0.5], [...polar(2.7, a + 1), 11.3], [0, 0, THREE.MathUtils.radToDeg(a)]); }
  return d;
}
export function aDiscoFriccion() {
  const d = redonda();
  d.buje(A.aluminio, 5.8, 4.5, 0.07, 0.19);
  for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; d.extr(A.corcho, sector(5.75, 4.6, a, a + 0.215), 0, 0.26, 0, 4); }
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2 + 0.44; d.caja(A.aluminio, [0.6, 0.8, 0.22], [...polar(6.02, a), 0.13], [0, 0, THREE.MathUtils.radToDeg(a)]); }
  return d;
}
export function aSeparador() { const d = redonda(), h = new THREE.Path(); for (let i = 0; i < 64; i++) { const p = polar(i % 2 ? 4.42 : 4.15, -i / 64 * Math.PI * 2); if (i) h.lineTo(...p); else h.moveTo(...p); } h.closePath(); return d.extr(A.acero, conHuecos(circulo(5.65), h), 0, 0.15, 0, 30); }
export function aPlatoPresion() { // porta resortes
  const d = redonda(), s = circulo(5.7); s.holes.push(hueco(1.1)); for (let i = 0; i < 3; i++) s.holes.push(hueco(1.15, ...polar(2.6, i * 2.094 + 0.5)));
  d.extr(A.aluminio, s, 11.45, 11.85, 0.08, 36);
  for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2 + 0.15; d.caja(A.aluminio, [2, 0.26, 0.28], [...polar(4.5, a), 11.95], [0, 0, THREE.MathUtils.radToDeg(a)]); }
  return d;
}
export function aResorteClutch() { return new Moto().en([0, 0, 0], [90, 0, 0], (d) => d.resorte(A.oscuroMetal, 0.85, 0, 1.7, 5, 0.15)).buje(A.zinc, 1.02, 0.28, 1.7, 1.85); }
export function aPortaDiscos() { const d = new Moto(), s = circulo(1.4); for (let i = 0; i < 3; i++) { const a = i * 2.094 + 0.5; d.extr(A.zinc, contorno([[0.4, -0.65], [3.2, -0.65], [3.2, 0.65], [0.4, 0.65]].map(([x, y]) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]), 0.5), 0, 0.2).perno([...polar(2.6, a), 0.2], '+z', 0.32); } return d.extr(A.zinc, conHuecos(s, hueco(0.55)), 0, 0.21); }
export function aLevaClutch() { // eje vertical con el brazo que jala el cable
  const d = new Moto();
  d.cil(A.aceroPulido, 0.6, 8.4, [0, 4.8, 0], 'y', 20).caja(A.aceroPulido, [0.7, 1.2, 0.6], [0, 0.6, 0]);
  return d.placa(A.zinc, conHuecos(contorno([[-0.9, -0.9], [1, -0.9], [0.6, 5], [-0.6, 5]], 0.6), hueco(0.28, 0, 4.2)), 8.9, 9.25);
}
const tvs = (clave, w, h, fondo) => impreso(`apache-tvs-${clave}`, 384, Math.round(384 * h / w), (c, a, b) => { c.fillStyle = fondo; c.fillRect(0, 0, a, b); texto(c, 'TVS', a / 2, b / 2 + 3, b * 0.86, '#e9ebec', { alinear: 'center', peso: 900, fuente: '"Arial Black", Arial, sans-serif' }); }, { metalness: 0.4, roughness: 0.4 });
export function aTapaClutch() {
  const d = tapaLateral(TAPA_D, 1, 5.4, 13, A.tapaNegra);
  pernosTapa(d, TAPA_D, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 10.4, 1, A.tapaNegra);
  // Tapa redonda con el rotulo TVS, como en la foto
  d.torno(A.grisP, [[6.6, 12.7], [6.5, 13.5], [5.9, 13.9], [5.7, 13.6], [0, 13.6]], [...PRIM, 0], 'z', 72);
  for (let i = 0; i < 3; i++) d.allen([...polar(6.1, rad(90 + i * 120), ...PRIM), 13.6], '+z', 0.34);
  d.buje(A.tapaNegra, 2.9, 2.35, 11, 13.4, FILTRO).cil(A.negro, 0.9, 1, [-15.6, -7.4, 12], 'z', 18);
  return d.lamina(tvs('tapa', 5.4, 1.9, '#2e3034'), 5.4, 1.9, [PRIM[0], PRIM[1], 13.64], '+z');
}
export function aTaponAceite() { const d = redonda(); d.cil(A.negro, 1.25, 1, [0, 0, 0.5], 'z', 26).caja(A.negro, [2, 0.45, 0.6], [0, 0, 1.2]); return d.cil(A.plastico, 0.95, 1.4, [0, 0, -0.6], 'z', 22).caja(A.plastico, [0.5, 0.2, 5], [0, -0.3, -3.2]); }
export function aFiltroAceite() { const d = redonda(); for (let i = 0; i < 34; i++) d.caja(A.beige, [0.8, 0.1, 3], [...polar(1.45, i / 34 * Math.PI * 2), 0], [0, 0, i * 360 / 34 + (i % 2 ? 14 : -14)]); lados((s) => d.buje(A.acero, 1.98, 0.6, ...orden(s * 1.5, s * 1.7))); return d.buje(A.acero, 0.95, 0.85, -1.5, 1.5); }
export function aTapaFiltro() { const d = redonda(); for (const a of [35, 215]) d.cil(A.tapaNegra, 0.7, 0.8, [...polar(2.75, rad(a)), 0.4], 'z', 16).perno([...polar(2.75, rad(a)), 0.8], '+z', 0.38); d.extr(A.tapaNegra, circulo(2.5), 0, 1, 0.3, 36); for (let i = -1; i <= 1; i++) d.caja(A.tapaNegra, [0.3, 3, 0.3], [i * 0.8, 0, 1.05]); return d; }
export function aJuntaLado(l) { const p = l < 0 ? TAPA_I : TAPA_D; return new Moto().extr(A.junta, conHuecos(contorno(p, 1.6), new THREE.Path(contorno(encoger(p, 0.7), 1.4).getPoints(10).reverse())), ...orden(l * 5.31, l * 5.39)); }

// ---------- Caja de 5 velocidades y selector ----------
export const Z_CAJA = { 1: 3, 4: 1.5, 3: 0, 5: -1.5, 2: -3 };
export function aEjePrimario() {
  const d = new Moto();
  d.cil(A.aceroPulido, 1, 8.6, [0, 0, 0.4], 'z', 28).cil(A.aceroPulido, 0.75, 1.6, [0, 0, -4.4], 'z', 22).cil(A.aceroPulido, 1.1, 3, [0, 0, 6], 'z', 28).engrane(A.aceroPulido, 18, 0.9, 8, 11, [0, 0], 0.32, { alto: 0.16 }).cil(A.aceroPulido, 0.78, 1, [0, 0, 11.5], 'z', 20);
  return d.engrane(A.hierro, 12, 1.69, 2.4, 3.6, [0, 0], 0.8, { alto: 0.4 }).engrane(A.aceroPulido, 20, 0.97, -3.6, 2.2, [0, 0], 0.4, { alto: 0.15 });
}
export function aEjeSecundario() { return new Moto().cil(A.aceroPulido, 1.15, 8.6, [0, 0, 0], 'z', 28).cil(A.aceroPulido, 0.8, 1.4, [0, 0, 4.8], 'z', 22).cil(A.aceroPulido, 1.15, 2, [0, 0, -4.8], 'z', 26).engrane(A.aceroPulido, 22, 1.14, -3.6, 2.2, [0, 0], 0.4, { alto: 0.15 }).engrane(A.aceroPulido, 14, 1.02, -8.8, -5.6, [0, 0], 0.4, { alto: 0.18 }); }
export function aEngraneCaja(n, r, v, ri, desliza) {
  const d = redonda(), z = Z_CAJA[v];
  d.engrane(A.hierro, n, r, z - 0.55, z + (desliza ? 0.05 : 0.55), [0, 0], ri, { alto: 0.36, aligerado: !desliza && r > 3.4 ? 6 : 0 });
  if (desliza) {
    d.torno(A.aceroPulido, [[ri, z + 0.05], [2.3, z + 0.05], [2.3, z + 0.14], [1.9, z + 0.14], [1.9, z + 0.42], [2.3, z + 0.42], [2.3, z + 0.55], [ri, z + 0.55]], [0, 0, 0], 'z', 40);
    for (let i = 0; i < 3; i++) d.caja(A.aceroPulido, [0.45, 0.65, 0.28], [...polar(ri + 0.5, i * 2.094), z - 0.64], [0, 0, i * 120]);
  }
  return d;
}
export function aTambor() {
  const d = redonda(), p = [[0.3, -4.1], [0.85, -4.1], [0.85, -3.5], [1.95, -3.5]];
  for (const z of [-2.1, 0, 2]) p.push([1.95, z - 0.33], [1.55, z - 0.33], [1.55, z + 0.33], [1.95, z + 0.33]);
  p.push([1.95, 3.5], [1.1, 3.5], [1.1, 5.2], [0.3, 5.2], [0.3, -4.1]);
  return d.torno(A.hierro, p, [0, 0, 0], 'z', 44);
}
export function aEstrella() {
  const d = redonda(), s = new THREE.Shape();
  for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 2, p = polar(1.85 + 0.26 * Math.cos(a * 6), a); if (i) s.lineTo(...p); else s.moveTo(...p); }
  s.closePath(); s.holes.push(hueco(0.3)); return d.extr(A.acero, s, 5.4, 5.9);
}
export function aEjeCambio() { return new Moto().cil(A.aceroPulido, 0.65, 23, [0, 0, -5.4], 'z', 22).engrane(A.aceroPulido, 20, 0.62, -16.8, -15.4, [0, 0], 0.2, { alto: 0.12 }).extr(A.zinc, contorno([[0.8, -0.9], [0.7, 0.9], [-1.4, 3.9], [-3.2, 3.6], [-3, 2.2], [-0.9, -0.9]], 0.6), 6, 6.3); }

// ---------- Lado izquierdo: arranque, volante y tapas ----------
export function aEngraneDoble() { const d = redonda(); return d.engrane(A.hierro, 58, 4.16, -9.5, -8.9, [0, 0], 0.5, { aligerado: 5, alto: 0.22 }).engrane(A.aceroPulido, 14, 1.1, -8.9, -7.5, [0, 0], 0.5, { alto: 0.28 }); }
export function aVolante() {
  const d = redonda();
  d.torno(A.hierro, [[5.8, -13], [5.8, -9.9], [5.5, -9.6], [1.2, -9.6]], [0, 0, 0], 'z', 72).torno(A.hierro, [[1.2, -10.1], [5.3, -10.1], [5.3, -13], [5.8, -13]], [0, 0, 0], 'z', 72).buje(A.hierro, 2, 1.15, -11.6, -10.1);
  for (let i = 0; i < 6; i++) d.extr(A.oscuroMetal, sector(5.3, 4.85, i * Math.PI / 3, i * Math.PI / 3 + 0.92), -12.8, -10.3);
  return d.caja(A.acero, [0.35, 1.6, 1.2], [5.95, 0, -11.4]);
}
export function aBobinas() {
  const d = redonda();
  d.buje(A.oscuroMetal, 2.8, 2.2, -12.7, -10.7);
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6, g = i * 30; d.caja(A.oscuroMetal, [1.8, 0.55, 1.7], [...polar(3.5, a), -11.7], [0, 0, g]).suave(A.bobinado, [1.25, 1.15, 2.1], [...polar(3.55, a), -11.7], 0.3, [0, 0, g]); }
  for (let i = 0; i < 3; i++) d.allen([...polar(2.5, i * 2.094 + 0.3), -10.7], '+z', 0.28);
  return d.tubo(A.hule, [[-2.4, 2.8, -12.7], [-4.6, 5.6, -12.9], [-6.6, 9.4, -11.6], [-8, 12.4, -8]], 0.34);
}
export function aTapaVolante() {
  const d = tapaLateral(TAPA_I, -1, 5.4, 13.6, A.tapaNegra);
  pernosTapa(d, TAPA_I, [0, 1, 2, 3, 4, 6, 8, 9, 11], 11, -1, A.tapaNegra);
  d.torno(A.grisP, [[0, -14.1], [5, -14.1], [5.2, -13.8], [5.3, -13.3]], [0, 0, 0], 'z', 64);
  return d.lamina(tvs('volante', 4.6, 1.6, '#2e3034'), 4.6, 1.6, [0, 1.6, -14.14], '-z');
}
export function aTapaPinon() {
  const p = [[-8.8, 4], [-8.4, -5.6], [-10, -9], [-17, -9.6], [-21.4, -6.4], [-21.8, -1], [-19.6, 3.2], [-14, 5.4]], d = tapaLateral(p, -1, 5.8, 12, A.tapaNegra);
  for (let i = 0; i < 4; i++) d.caja(A.negroMate, [5.4 - i * 0.6, 0.5, 0.1], [-16.4, 0.6 - i * 1.6, -12.03], [0, 0, 18]);
  return d.perno([-10.6, -7.4, -10.6], '-z', 0.42).perno([-14, 4, -10.6], '-z', 0.42);
}
export function aPinonSalida() { const d = redonda(); d.engrane(A.hierro, 13, 2.65, -8.6, -7.9, [0, 0], 1.05, { alto: 0.75, recto: false }); return d; }
export function aMotorArranque() {
  const d = new Moto();
  d.cil(A.cuadro, 2.3, 6, [0, 0, 0.6], 'z', 36).cil(A.fundicionClara, 2.35, 1.4, [0, 0, -3.1], 'z', 36).tornoSuave(A.fundicionClara, [[2.3, 3.6], [2.3, 4], [1.8, 4.5], [0, 4.6]], [0, 0, 0], 'z', 36);
  d.cil(A.fundicionClara, 1.45, 2.4, [0, 0, -4.8], 'z', 28).cil(A.aceroPulido, 0.42, 3, [0, 0, -7.2], 'z', 16).engrane(A.aceroPulido, 9, 0.6, -9.5, -8.8, [0, 0], 0.15, { alto: 0.22 });
  d.suave(A.fundicionClara, [6.4, 1.3, 0.8], [0, 1, -3.1], 0.3);
  lados((s) => d.perno([s * 2.8, 1, -2.7], '+z', 0.36));
  return d.cil(A.cobre, 0.24, 1.1, [0, 2.6, 2.4], 'y', 12).cil(A.zinc, 0.42, 0.32, [0, 3, 2.4], 'y', 6);
}

// ---------- Admision y carburador ----------
export function aMultiple() { // marco del cilindro; endereza el paso hacia el carburador
  const d = new Moto();
  d.tubo(A.hule, [[-7.6, 20, 0], [-9.2, 20.2, 0], [-10.8, 20.9, 0], [-12, 21.8, 0]], 1.9, 20, 28).suave(A.fundicionClara, [0.7, 3.4, 6.6], [-7.7, 20, 0], 0.3);
  lados((s) => d.perno([-8, 20, s * 2.6], '-x', 0.36));
  return d;
}
// Carburador de vacio constante. Origen en el eje del paso de aire (x); atras es -x.
export function aCarb(parte) {
  const d = new Moto(), al = A.aluminio;
  switch (parte) {
    case 'cuerpo':
      d.torno(al, [[1.5, -3.6], [2, -3.6], [2, 3.4], [1.5, 3.4], [1.5, -3.6]], [0, 0, 0], 'x', 36).cil(al, 1.7, 3, [0, 2, 0], 'y', 30).torno(al, [[1.6, 3.2], [2.9, 3.3], [2.9, 3.8], [1.5, 3.8]], [0, 0, 0], 'y', 36);
      d.suave(al, [5, 0.6, 4.6], [0, -2.1, 0], 0.2).cil(al, 0.7, 1.6, [0.4, 0, 2.4], 'z', 18).cil(A.laton, 0.32, 1.6, [-1.6, -0.9, -2.8], 'z', 12).cil(A.aceroPulido, 0.3, 6.6, [1.8, 0, 0], 'z', 14);
      return d.extr(A.zinc, conHuecos(circulo(1.6), hueco(0.25)), -3.5, -3.1).cil(A.laton, 1.45, 0.08, [1.8, 0, 0], 'x', 28);
    case 'diafragma': return d.torno(A.hule, [[1.45, 0], [2, 0.35], [2.75, 0.1], [2.85, 0.1], [2.85, 0.28], [2, 0.5], [1.45, 0.15]], [0, 3.8, 0], 'y', 40);
    case 'cortina': return d.torno(A.negro, [[0.2, -2.6], [1.35, -2.6], [1.35, 0.5], [1.2, 0.5], [1.2, -2.4], [0.2, -2.4]], [0, 3.6, 0], 'y', 32);
    case 'aguja': return d.cil(A.laton, 0.13, 3.4, [0, 0.2, 0], 'y', 12, 0.13).cil(A.laton, 0.05, 1.8, [0, -2.4, 0], 'y', 10, 0.12).cil(A.zinc, 0.28, 0.12, [0, 1.7, 0], 'y', 16);
    case 'resorteAguja': return d.resorte(A.acero, 0.24, 0, 0.8, 4, 0.04);
    case 'resorteDiaf': return d.resorte(A.acero, 0.62, 0, 3, 9, 0.06);
    case 'tapa': d.tornoSuave(A.negro, [[2.95, 0], [2.95, 0.6], [2.1, 1.1], [1.4, 2.4], [0.8, 2.9], [0, 3]], [0, 4.1, 0], 'y', 40); lados((s) => d.cil(A.negro, 0.55, 0.7, [s * 2.7, 4.4, 0], 'y', 16).cil(A.zinc, 0.3, 0.3, [s * 2.7, 4.85, 0], 'y', 12)); return d;
    case 'piloto': return d.cil(A.laton, 0.28, 1.3, [0, 0, 0], 'y', 14).cil(A.laton, 0.1, 0.7, [0, 0.9, 0], 'y', 10, 0.02).caja(A.negroMate, [0.5, 0.08, 0.1], [0, -0.65, 0]);
    case 'resorteChico': return d.resorte(A.acero, 0.34, 0, 0.8, 5, 0.05);
    case 'ralenti': return d.cil(A.negro, 0.62, 1.1, [0, 0, 1.8], 'z', 18).cil(A.zinc, 0.2, 2.4, [0, 0, 0], 'z', 12);
    case 'choke': return d.cil(A.laton, 0.42, 2.2, [0, 0, 0], 'z', 18).cil(A.hule, 0.3, 0.3, [0, 0, -1.2], 'z', 14);
    case 'levaChoke': return d.extr(A.zinc, conHuecos(contorno([[-0.6, -0.6], [0.6, -0.6], [0.5, 3.4], [-0.5, 3.4]], 0.4), hueco(0.2)), 0, 0.18).suave(A.negro, [1, 1.4, 0.8], [0, 3.6, 0.1], 0.25).cil(A.zinc, 0.34, 0.25, [0, 0, 0.3], 'z', 12);
    case 'taza': d.suave(al, [4.6, 2.6, 4.2], [0, -3.7, 0], 0.6).cil(al, 0.8, 0.8, [0, -5.2, 0], 'y', 20).cil(A.laton, 0.35, 0.9, [2, -4.8, 1], 'x', 12); for (const x of [-1.9, 1.9]) for (const z of [-1.7, 1.7]) d.cil(A.zinc, 0.3, 0.3, [x, -5.05, z], 'y', 12); return d;
    case 'empaque': return d.placa(A.hule, conHuecos(rect(4.6, 4.2, 0.6), new THREE.Path(rect(4, 3.6, 0.5).getPoints(6).reverse())), -2.5, -2.4);
    case 'flotador': lados((s) => d.suave(A.negro, [2.4, 1.3, 1], [0.2, -3.4, s * 1.3], 0.3)); return d.caja(A.laton, [0.6, 0.12, 3], [-1.2, -2.9, 0]);
    case 'pasadorFlot': return d.cil(A.aceroPulido, 0.12, 3.2, [0, 0, 0], 'z', 10);
    case 'valvulaFlot': return d.cil(A.laton, 0.24, 0.8, [0, 0, 0], 'y', 6).cil(A.hule, 0.22, 0.4, [0, 0.55, 0], 'y', 12, 0.03);
    case 'chicler': return d.cil(A.laton, 0.32, 0.8, [0, 0, 0], 'y', 6).cil(A.negroMate, 0.08, 0.05, [0, -0.41, 0], 'y', 8);
    case 'difusor': d.cil(A.laton, 0.3, 2.2, [0, 0, 0], 'y', 16); for (let i = 0; i < 4; i++) d.cil(A.negroMate, 0.06, 0.04, [0.3, -0.7 + i * 0.4, 0], 'x', 8); return d;
    case 'drenaje': return d.cil(A.laton, 0.38, 0.5, [0, 0, 0], 'y', 6).cil(A.laton, 0.24, 0.7, [0, 0.5, 0], 'y', 12);
    case 'oring': return d.aro(A.hule, 0.34, 0.06, [0, 0, 0], 'y', 20);
    default: throw new Error(parte);
  }
}

export function aBancoMotor() { // el piso queda en y = -22
  const d = new Moto();
  d.suave(A.gris, [42, 1.6, 26], [-5, -21.2, 0], 0.5);
  for (const [x, y] of [[12, -7.6], [-22, -9]]) d.caja(A.gris, [2.4, y + 20.4, 3], [x, (y - 20.4) / 2 - 0.4, 0]).cil(A.zinc, 0.46, 7.6, [x, y, 0], 'z', 14);
  return d;
}
