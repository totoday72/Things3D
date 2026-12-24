// Motor de la Africa Twin: 1084 cc, dos cilindros en linea, Unicam de 8 valvulas, enfriado por
// agua, con cigueñal a 270 grados. Caja DCT de seis velocidades con doble clutch.
// Origen en el centro del cigueñal. Izquierda (z negativo): arranque, volante, piñon de salida y
// cambio electrico. Derecha: distribucion, primaria, los dos clutches y bomba de agua.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, encoger, polar, correa, rad, anillo } from './../moto/forma.js';
import { tapaLateral, pernosTapa, valvula, selloValvula, asientoResorte, resorteValvula, platillo, cuna } from './../moto/motor.js';
import { Moto, T, EJES, CZ, INCLINACION } from './medidas.js';
import { lados, orden } from './../apache/medidas.js';

const { primario: PRIM, secundario: SEC, balD: BALD, balT: BALT, tambor: TAMBOR } = EJES;
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const rz = (w, h, r, cx = 0, cz = 0) => rect(w, h, r, cx, -cz);
const huecoRz = (w, h, r, cx = 0, cz = 0) => new THREE.Path(rz(w, h, r, cx, cz).getPoints(8).reverse());
const sector = (r, ri, a, b) => { const s = new THREE.Shape(); s.absarc(0, 0, r, a, b, false); s.absarc(0, 0, ri, b, a, true); s.closePath(); return s; };
const cambiar = (d, k, kz = k, dz = 0) => { const q = new Moto().unir(d, new THREE.Matrix4().makeScale(k, k, kz).setPosition(0, 0, dz)); q.redonda = d.redonda; return q; };
const enCil = (d, f) => d.en([0, 0, 0], [0, 0, -INCLINACION], f);

// ---------- Carter ----------
const TAPA_D = [[11, 6], [17, -0.4], [16.6, -8], [10, -13.6], [-6, -15], [-20, -13], [-26, -6], [-25.6, 6.4], [-19, 12.6], [-9.5, 12.6], [-5, 8], [3, 7.6]];
const TAPA_I = [[8, 6], [10.4, 0], [8.6, -7], [1, -9.4], [-7, -7.4], [-9.6, -1], [-13, 5], [-14.4, 10], [-11.4, 13], [-6.6, 11.6], [-1, 9]];
const ABAJO = [[14, 0], [17, -2.6], [16.8, -8], [12, -12.4], [4, -14.4], [-16, -14.6], [-26, -12.4], [-27.6, -6], [-26, -1.2]];
const MURO = [[-25, -1.2], [14, 0], [15, 3], [11, 8.4], [-7.4, 8.4], [-8, 6.4], [-17, 6.6], [-23.4, 4.4]];
const Z_IZQ = -8.8, Z_DER = 14.2;
// Pared delgada que sigue una linea abierta, con espesor hacia adentro.
const banda = (d, m, pts, z0, z1, e = 0.7) => {
  const n = pts.length, dentro = pts.map((p, i) => {
    const a = pts[Math.max(0, i - 1)], b = pts[Math.min(n - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]);
    return [p[0] + (b[1] - a[1]) / l * e * -1, p[1] + (b[0] - a[0]) / l * e];
  });
  return d.extr(m, contorno([...pts, ...dentro.reverse()], 0.5), z0, z1);
};
const huecosPared = (s) => [hueco(2.9, 0, 0), hueco(s > 0 ? 3.8 : 1.9, ...PRIM), hueco(s > 0 ? 1.9 : 3.8, ...SEC)];
export function atCarterSup() { // mitad de arriba, con los dos cilindros en una sola pieza
  const d = new Moto(), m = T.bloque;
  banda(d, m, [[7.6, 9], [11, 8.4], [15, 3], [14, 0]], -11.4, Z_DER, -0.7);
  banda(d, m, [[-26, -1.2], [-23.4, 4.4], [-17, 6.6], [-8, 6.6], [-7.4, 9]], Z_IZQ, Z_DER, -0.7);
  for (const [z, s, ancho] of [[-11.4, -1, 1], [-0.55, 0, 1.1], [10, 1, 1]]) {
    const pts = s < 0 ? [[-8.6, -0.4], [14, 0], [15, 3], [11, 8.4], [-7.4, 8.4], [-8, 6.4]] : s ? MURO : [[-6, 0], [6, 0], [7, 8], [-7, 8]];
    const h = contorno(pts, 0.6);
    h.holes.push(...(s < 0 ? [hueco(2.9)] : s ? huecosPared(1) : [hueco(2.6)]));
    d.extr(m, h, z, z + ancho);
  }
  { const h = contorno([[-25, -1.2], [-8, -0.4], [-8, 6.4], [-17, 6.6], [-23.4, 4.4]], 0.6); h.holes.push(hueco(1.9, ...PRIM), hueco(3.8, ...SEC)); d.extr(m, h, Z_IZQ, Z_IZQ + 1.2); }
  // Cara donde apoya la tapa derecha
  { const h = contorno([[11, 6], [16.4, 0.2], [-25.8, -1], [-25.6, 6.4], [-19, 12.6], [-9.5, 12.6], [-5, 8], [3, 7.6]], 1.2); h.holes.push(hueco(4.6), hueco(5, -13.6, 5.8)); d.extr(m, h, 13.2, Z_DER); }
  enCil(d, (q) => {
    const tunel = huecoRz(7.6, 2, 0.8, 0, 12.6);
    q.placa(m, conHuecos(rz(15.4, 26, 1.8, 0, 1.2), ...CZ.map((z) => hueco(4.62, 0, -z)), tunel), 7, 20.4, 0.1);
    for (const z of CZ) q.buje(T.fundicion, 4.95, 4.6, 5.2, 20.42, [0, 0], 'y').partes.get(T.fundicion).slice(-4).forEach((g) => g.translate(0, 0, z));
    for (let i = 0; i < 4; i++) q.suave(m, [15.9, 0.5, 26.4], [0, 9 + i * 3, 1.2], 0.2);
    lados((s) => q.suave(m, [1.2, 11, 1.4], [s * 7.8, 13.4, 0], 0.3));
    q.torno(m, [[1.5, 0], [2.1, 0], [2.1, 1.6], [1.5, 1.6]], [7.6, 16, -5.3], 'x', 28);    // entrada de agua
  });
  for (const [x, y] of [[13.6, 5.6], [-24.4, 3.6]]) d.extr(m, conHuecos(circulo(1.6, x, y), hueco(0.55, x, y)), Z_IZQ + 1, 9.6);
  return d;
}
export function atCarterInf() { // mitad de abajo; cierra los ejes y guarda el aceite
  const d = new Moto(), m = T.bloque;
  banda(d, m, ABAJO.slice(0, 5), -11.4, Z_DER, 0.7);
  banda(d, m, ABAJO.slice(5), Z_IZQ, Z_DER, 0.7);
  { const h = contorno([[-8.6, -0.5], [14, -0.1], [17, -2.6], [16.8, -8], [12, -12.4], [4, -14.4], [-8.6, -14.5]], 0.8); h.holes.push(hueco(2.9), hueco(1.6, ...BALD)); d.extr(m, h, -11.4, -10.4); }
  { const h = contorno([[-26, -1.3], [-8, -0.6], [-8, -14.4], [-16, -14.6], [-26, -12.4], [-27.6, -6]], 0.8); h.holes.push(hueco(3.8, ...SEC), hueco(1.2, ...TAMBOR)); d.extr(m, h, Z_IZQ, Z_IZQ + 1.1); }
  { const h = contorno([...ABAJO], 0.8); h.holes.push(hueco(2.9), hueco(1.9, ...SEC), hueco(1.6, ...BALD), hueco(1.8, ...BALT), hueco(2.35, ...TAMBOR)); d.extr(m, h, 10, 11.1); }
  { const f = conHuecos(contorno([[-25.8, -1.3], [16.4, -0.1], [16.6, -8], [10, -13.6], [-6, -15], [-20, -13], [-26, -6]], 1.2), hueco(3, -12, -7.4)); f.holes.push(hueco(4.4, 0, -4.9), hueco(2.4, ...BALD), hueco(2.1, -19.4, -9.4)); d.extr(m, f, 13.2, Z_DER); }
  d.placa(m, conHuecos(rz(24, 21, 2, -5, 0), huecoRz(20.6, 17.6, 1.6, -5, 0)), -14.9, -14.1);
  for (let i = 0; i < 5; i++) d.caja(m, [0.5, 1.2, 19], [-20 + i * 1.6, -14.2 + i * 0.1, 1.8]);
  for (const [x, y] of [[14.6, -9.8], [-25.4, -10.4]]) d.extr(m, conHuecos(circulo(1.7, x, y), hueco(0.55, x, y)), Z_IZQ + 1, 9.6);
  for (const [x, y] of [[12.6, -1.2], [-9.6, -1.6], [-25, -3]]) lados((s) => d.perno([x, y, s * 7], '-y', 0.45));
  return d;
}

// ---------- Cigueñal, bielas, pistones y balanceadores ----------
const R = 4.075, L = 13.6;
export const PASADORES = [R + L, Math.sqrt(L * L - R * R)];   // altura del pasador de cada piston
export function atCiguenal() { // codos a 270 grados
  const d = new Moto(), m = T.hierro;
  enCil(d, (q) => CZ.forEach((z, i) => q.en([0, 0, z], [0, 0, i ? -90 : 0], (e) => {
    const alma = () => { const s = new THREE.Shape(); s.absarc(0, 0, 5.4, rad(196), rad(-16), false); s.absarc(0, R, 2.5, rad(10), rad(170), false); s.closePath(); return conHuecos(s, hueco(0.55, -3, -2.6), hueco(0.55, 3, -2.6)); };
    lados((s) => e.extr(m, alma(), ...orden(s * 1.55, s * 2.95), 0.18, 28));
    e.cil(T.aceroPulido, 2.1, 3.2, [0, R, 0], 'z', 32);
  })));
  d.cil(T.aceroPulido, 2.25, 4.8, [0, 0, 0], 'z', 36).cil(T.aceroPulido, 2.25, 3.4, [0, 0, 9.9], 'z', 36).cil(T.aceroPulido, 2.25, 3.4, [0, 0, -9.9], 'z', 36);
  d.engrane(m, 56, 5.6, -9.4, -8.3, [0, 0], 2.2, { alto: 0.34 });                          // mueve el balanceador delantero
  d.cil(T.aceroPulido, 1.75, 5.6, [0, 0, 14.3], 'z', 30).cil(T.aceroPulido, 0.6, 1, [0, 0, 17.4], 'z', 18);
  return d.cil(T.aceroPulido, 2, 1.6, [0, 0, -12.3], 'z', 30).geo(T.aceroPulido, new THREE.CylinderGeometry(1.8, 1.35, 4.4, 30), [0, 0, -15.2], [90, 0, 0]);
}
export function atBiela(i) { // en el marco del cilindro
  const z = CZ[i], g = i ? Math.atan2(R, PASADORES[1]) : 0, d = new Moto();
  return d.en([i ? R : 0, i ? 0 : R, z], [0, 0, THREE.MathUtils.radToDeg(g)], (q) => {
    const viga = (a, b) => contorno([[-a, 2.2], [a, 2.2], [b, L - 1.2], [-b, L - 1.2]], 0.3);
    q.extr(T.hierro, viga(1.5, 0.95), -0.3, 0.3);
    lados((s) => q.extr(T.hierro, contorno([[s * 1.5, 2.2], [s * 1, 2.2], [s * 0.6, L - 1.2], [s * 0.95, L - 1.2]], 0.1), -0.8, 0.8));
    q.buje(T.hierro, 3, 2.3, -1.15, 1.15).buje(T.hierro, 1.75, 1.12, -1.1, 1.1, [0, L]);
    lados((s) => q.suave(T.hierro, [1.5, 4.4, 2], [s * 3, 0, 0], 0.3));
  });
}
export function atPernoBiela() { return new Moto().cil(T.aceroPulido, 0.42, 4.6, [0, 0, 0], 'y', 16).cil(T.aceroPulido, 0.68, 0.6, [0, -2.5, 0], 'y', 12); }
export function atMetal(r, ancho, mitad) { // medio casquillo liso
  const d = new Moto(), s = sector(r + 0.16, r, mitad > 0 ? 0.03 : Math.PI + 0.03, mitad > 0 ? Math.PI - 0.03 : Math.PI * 2 - 0.03);
  return d.extr(T.laton, s, -ancho / 2, ancho / 2, 0, 40);
}
export function atPiston() {
  const d = redonda(), r = 4.57;
  d.torno(T.aluminio, [[4, -2.2], [r, -2.2], [r, 0.9], [4.2, 0.9], [4.2, 1.2], [r, 1.2], [r, 1.5], [4.2, 1.5], [4.2, 1.62], [r, 1.62], [r, 1.95], [4.2, 1.95], [4.2, 2.07], [r, 2.07], [r, 2.6], [4.45, 2.7], [0, 2.7]], [0, 0, 0], 'y', 72);
  d.torno(T.aluminio, [[4, -2.2], [4, 1.9], [0, 2.1]], [0, 0, 0], 'y', 52);
  lados((s) => { d.buje(T.aluminio, 1.7, 1.11, ...orden(s * 1.4, s * 3.9)); for (const z of [-1.75, 1.75]) d.cil(T.fundicion, 1.45, 0.05, [s * 1.9, 2.71, z], 'y', 30); });
  return d;
}
export function atAnillos() { const d = redonda(); for (const [y, h, m] of [[1.95, 0.12, T.cromo], [1.5, 0.12, T.oscuroMetal], [0.9, 0.3, T.acero]]) d.placa(m, sector(4.61, 4.24, rad(2), rad(358)), y, y + h, 0, 52); return d; }
export function atPasador() { return new Moto().buje(T.aceroPulido, 1.1, 0.68, -2.9, 2.9); }
export function atBalanceador(cual) { // eje con masa descentrada
  const d = new Moto(), l = cual === 'del' ? 21 : 20;
  d.cil(T.aceroPulido, 0.9, l, [0, 0, cual === 'del' ? 0.4 : 5.4], 'z', 26);
  const s = new THREE.Shape(); s.absarc(0, 0, 3.3, rad(-8), rad(188), false); s.closePath();
  return d.extr(T.hierro, s, cual === 'del' ? 2 : -3, cual === 'del' ? 8 : 9.4, 0.15, 26);
}
export function atPesoBal() { const s = new THREE.Shape(); s.absarc(0, 0, 3.3, rad(-8), rad(188), false); s.closePath(); return new Moto().extr(T.hierro, s, -7.6, -3, 0.15, 26).buje(T.hierro, 1.6, 0.92, -7.6, -3); }
export function atEngrane(n, r, z0, z1, ri, aligerado = 0, alto) {
  const d = redonda();
  d.engrane(T.hierro, n, r, z0, z1, [0, 0], ri, { aligerado, alto: alto ?? Math.min(0.5, r / n * 4) });
  return d.buje(T.aceroPulido, Math.min(ri + 0.5, r * 0.85), ri, z0 - 0.08, z1 + 0.08);
}

// ---------- Culata Unicam (marco del cilindro) ----------
const LEVA = [-4.7, 31.3], EJE_BAL = [0.4, 31.5], TZ = 12.6;
const PERNOS_CUL = CZ.flatMap((z) => [[-6, z + 3.9], [6, z + 3.9]]).concat([[-6, -9.4], [6, -9.4]]);
const TUNEL = () => huecoRz(7.4, 1.9, 0.8, -1.4, TZ);
export function atCulata() {
  const d = new Moto(), m = T.fundicion, W = 26, C = 1.2;
  const camaras = CZ.flatMap((z) => [hueco(1.7, -2.4, -(z - 1.75)), hueco(1.7, -2.4, -(z + 1.75)), hueco(1.4, 2.4, -(z - 1.75)), hueco(1.4, 2.4, -(z + 1.75))]);
  d.placa(m, conHuecos(rz(15.4, W, 1.8, 0, C), TUNEL(), ...camaras, ...PERNOS_CUL.map(([x, z]) => hueco(0.6, x, -z))), 20.6, 22.4);
  d.placa(m, conHuecos(rz(15.4, W, 1.8, 0, C), huecoRz(13.4, 23.8, 1.3, 0, C)), 22.4, 30.8);
  for (const z of CZ) {
    d.torno(m, [[2.1, 0], [2.8, 0], [2.8, 2], [2.1, 2], [2.1, 0]], [-9.4, 25.2, z], 'x', 32);        // admision, atras
    d.torno(m, [[1.9, 0], [2.6, 0], [2.6, 1.8], [1.9, 1.8], [1.9, 0]], [7.6, 24, z], 'x', 32);        // escape, adelante
    lados((s) => d.cil(T.zinc, 0.4, 2.4, [9.8, 24 + s * 0.8, z + s * 3], 'x', 12).cil(m, 0.8, 1.2, [8, 24 + s * 0.8, z + s * 3], 'x', 14));
    d.buje(m, 1.35, 0.85, 22, 30.4, [0, 0], 'y').partes.get(m).slice(-4).forEach((g) => g.translate(0, 0, z));   // pozo de la bujia central
    for (const z2 of [z - 3.7, z + 3.7]) d.suave(m, [3, 2.6, 1.1], [LEVA[0], 29.6, z2], 0.25);
  }
  for (let i = 0; i < 3; i++) d.suave(m, [15.8, 0.35, W + 0.4], [0, 23.4 + i * 2, C], 0.15);
  d.torno(m, [[1.7, 0], [2.6, 0], [2.6, 1.4], [1.7, 1.4]], [7.7, 27, -10], 'x', 28);
  d.suave(m, [3.4, 10.2, 3.4], [LEVA[0] - 3.5, 25.7, TZ + 0.1], 0.5);                                  // tunel de la cadenilla
  return d;
}
export function atTapaCulata() {
  const d = new Moto(), m = T.tapaNegra, C = 1.2;
  d.placa(m, conHuecos(rz(15.8, 26.4, 2, 0, C), huecoRz(13.6, 24, 1.4, 0, C)), 31, 31.8, 0.1);
  d.piel(m, [[31.8, 15.2, 25.8, 6, 0], [33.4, 14.8, 25.4, 6, 0], [34.8, 13.4, 24, 5.4, -0.4], [35.5, 10.6, 21, 5, -0.9], [35.7, 6, 14, 4, -1]].map(([y, w, h, e, dx]) => anillo(0, 0, h, w / 2, w / 2, e, 56).map(([, v, u]) => [v + dx, y, u + C])).reverse());
  d.extr(m, contorno([[LEVA[0] - 5.1, 31.05], [LEVA[0] - 5, 33.2], [LEVA[0] - 3.4, 35.7], [LEVA[0], 36.7], [LEVA[0] + 3.4, 35.7], [LEVA[0] + 5, 33], [LEVA[0] + 5, 31.05]], 1.6), TZ - 1.4, TZ + 1.6, 0.3);   // bulto de la corona de distribucion
  for (const z of CZ) d.buje(m, 1.9, 1.2, 35, 36.1, [0, 0], 'y').partes.get(m).slice(-4).forEach((g) => g.translate(0, 0, z));
  d.lamina(impreso('africa-unicam', 512, 110, (c, w, h) => texto(c, 'HONDA  UNICAM', w / 2, h / 2, 60, '#b9bcbf', { alinear: 'center', peso: 800 }), { transparent: true, metalness: 0.6, roughness: 0.4 }), 12, 2.4, [-3.2, 35.75, 1.2], '+y', 90);
  return d;
}
const JUNTAS = {
  culata: () => conHuecos(rz(15.2, 25.8, 1.8, 0, 1.2), ...CZ.map((z) => hueco(4.7, 0, -z)), TUNEL(), ...PERNOS_CUL.map(([x, z]) => hueco(0.6, x, -z))),
  tapa: () => conHuecos(rz(15.8, 26.4, 2, 0, 1.2), huecoRz(14.6, 25.2, 1.5, 0, 1.2)),
};
export function atJunta(cual, y) { return new Moto().placa(cual === 'culata' ? T.acero : T.hule, JUNTAS[cual](), y, y + 0.12); }
const KV = 1.36, aEscala = (d) => cambiar(d, KV);
export const atValvula = (r) => aEscala(valvula(r / KV));
export const atSelloValvula = () => aEscala(selloValvula());
export const atAsientoResorte = () => aEscala(asientoResorte());
export const atResorteValvula = () => aEscala(resorteValvula());
export const atPlatillo = () => aEscala(platillo());
export const atCuna = (s) => aEscala(cuna(s));
export function atBuzo() { const d = redonda(); return d.torno(T.oscuroMetal, [[1.6, 6.6], [1.75, 6.6], [1.75, 8.7], [0, 8.7]], [0, 0, 0], 'y', 36).torno(T.aceroPulido, [[1.55, 6.6], [1.55, 8.4], [0, 8.4]], [0, 0, 0], 'y', 30); }
export function atPastillaValvula() { const d = redonda(); return d.cil(T.aceroPulido, 0.62, 0.25, [0, 7.95, 0], 'y', 24); }
export function atGuiaValvula() { const d = redonda(); return d.buje(T.laton, 0.75, 0.36, 1.4, 4.2, [0, 0], 'y'); }
export function atArbolLevas() { // un solo arbol: empuja la admision y, con balancines, el escape
  const d = new Moto();
  const lobulo = (a, r, alza) => { const s = new THREE.Shape(); s.absarc(0, 0, r, a + rad(105), a + rad(255), false); const [x, y] = polar(alza, a); s.absarc(x, y, r * 0.78, a - rad(72), a + rad(72), false); s.closePath(); return s; };
  d.cil(T.hierro, 0.95, 23.4, [0, 0, 1.6], 'z', 28);
  CZ.forEach((z, i) => {
    const g = i ? -90 : 0;
    for (const q of [-1.75, 1.75]) d.extr(T.aceroPulido, lobulo(rad(-140 + g), 1.5, 0.9), z + q - 0.55, z + q + 0.55, 0.05).extr(T.aceroPulido, lobulo(rad(35 + g), 1.4, 0.85), z + q * 0.32 - 0.4, z + q * 0.32 + 0.4, 0.05);
    for (const q of [-3.7, 3.7]) d.cil(T.aceroPulido, 1.25, 1, [0, 0, z + q], 'z', 28);
  });
  return d.cil(T.hierro, 1.7, 0.6, [0, 0, 12.1], 'z', 26);
}
export function atPuenteLevas() { // sostiene el arbol y el eje de balancines
  const d = new Moto(), m = T.aluminio;
  for (const z of CZ.flatMap((q) => [q - 3.7, q + 3.7])) {
    d.extr(m, conHuecos(contorno([[-6.8, 31.2], [-6.6, 33], [-4.7, 33.8], [-1, 33.4], [1.8, 33], [2, 30.4], [-2.6, 30.4], [-3.2, 31.2]], 0.7), hueco(0.72, ...EJE_BAL)), z - 0.45, z + 0.45, 0.08);
    d.perno([-6, 33, z], '+y', 0.42).perno([1.4, 33.1, z], '+y', 0.42);
  }
  return d.suave(m, [1.2, 0.8, 16.8], [-2.6, 33.2, 0], 0.25);
}
export function atBalancin(lado) { // uno por valvula de escape
  const d = new Moto(), [x, y] = EJE_BAL;
  d.buje(T.hierro, 1.1, 0.68, -0.55, 0.55, [x, y]);
  d.extr(T.hierro, contorno([[0.8, 32.4], [3.2, 31.8], [5.3, 30.6], [5, 29.6], [3.8, 29.9], [1, 30.6]], 0.4), -0.4, 0.4, 0.1);
  d.extr(T.hierro, contorno([[0.2, 32.5], [-1.8, 32.7], [-2.8, 32.2], [-2.4, 31.4], [-0.4, 30.7]], 0.4), ...orden(lado * 0.1, lado * 0.9), 0.08);
  return d.cil(T.cromo, 0.72, 0.6, [-2.45, 32.05, lado * 0.5], 'z', 24);
}
export function atEjeBalancin() { return new Moto().cil(T.aceroPulido, 0.66, 20, [...EJE_BAL, 0], 'z', 24); }
export function atAjuste() { return new Moto().en([4.95, 30, 0], [0, 0, -16], (d) => d.cil(T.aceroPulido, 0.3, 2.3, [0, 0.4, 0], 'y', 14).cil(T.zinc, 0.56, 0.42, [0, 1.1, 0], 'y', 6)); }
export function atTuercaAjuste() { const d = redonda(); return d.buje(T.zinc, 0.56, 0.31, 0, 0.4, [0, 0], 'y'); }
export function atEngraneLevas() { const d = redonda(); return d.engrane(T.hierro, 38, 4.05, TZ - 0.3, TZ + 0.3, [0, 0], 0.7, { aligerado: 5, alto: 0.32 }).aro(T.negroMate, 2.8, 0.05, [0, 0, TZ + 0.32], 'z'); }
export function atCadenilla() { return new Moto().cadena(T.acero, correa([0, 0], 2.02, LEVA, 4.05), 130, TZ, 0.5, 0.5, 0.18); }
export function atGuiaCadena(cual) { // fija adelante, tensora atras
  const d = new Moto(), s = cual === 'fija' ? 1 : -1;
  const l = (o) => (s > 0 ? [[2.7, 4], [2.2, 10], [1.4, 17], [0.4, 24], [-0.4, 28.6]] : [[-2.5, 3], [-3.6, 9], [-5.3, 16], [-7.2, 22], [-8.6, 27.4]]).map(([x, y]) => [x + s * o, y]);
  d.extr(T.plastico, contorno([...l(0), ...l(0.45).reverse()], 0.4), TZ - 0.45, TZ + 0.45).extr(T.acero, contorno([...l(0.45), ...l(0.62).reverse()], 0.4), TZ - 0.35, TZ + 0.35);
  return d.buje(T.acero, 0.7, 0.4, TZ - 0.55, TZ + 0.55, l(0.3)[0]);
}
export function atPlacaGuia() { return new Moto().extr(T.acero, conHuecos(contorno([[-2.6, 34], [-6.8, 34], [-6.8, 34.5], [-2.6, 34.5]], 0.2), hueco(0.05, -4, 34.25)), TZ - 1.4, TZ + 1.2).perno([-3.4, 34.5, TZ - 0.8], '+y', 0.34).perno([-6, 34.5, TZ - 0.8], '+y', 0.34); }
export function atTensor() {
  const d = new Moto();
  d.suave(T.fundicionClara, [0.8, 5.2, 2.6], [-8.2, 17, TZ - 0.2], 0.25).cil(T.fundicionClara, 1.05, 3, [-9.9, 17, TZ - 0.2], 'x', 24).cil(T.zinc, 0.7, 0.5, [-11.6, 17, TZ - 0.2], 'x', 6).cil(T.aceroPulido, 0.42, 1.8, [-7, 17, TZ - 0.2], 'x', 16);
  lados((s) => d.perno([-8.6, 17 + s * 2, TZ - 0.2], '-x', 0.36));
  return d;
}
export function atJuntaTensor() { return new Moto().geo(T.junta, new THREE.ExtrudeGeometry(conHuecos(rect(2.6, 5.2, 0.4), hueco(0.7)), { depth: 0.09, bevelEnabled: false }), [-7.8, 17, TZ - 0.2], [0, 90, 0]); }
export function atPernoCulata() { return new Moto().cil(T.aceroPulido, 0.5, 11, [0, -5.5, 0], 'y', 16).cil(T.zinc, 0.95, 0.22, [0, 0.1, 0], 'y', 24).cil(T.zinc, 0.8, 0.9, [0, 0.65, 0], 'y', 12); }
export function atBujia() { const d = redonda(); return d.cil(T.porcelana, 0.32, 2.4, [0, 4.4, 0], 'y', 18).cil(T.zinc, 0.78, 0.9, [0, 2.8, 0], 'y', 6).cil(T.zinc, 0.5, 2.4, [0, 1.2, 0], 'y', 18).cil(T.zinc, 0.28, 0.6, [0, 5.9, 0], 'y', 14).cil(T.oscuroMetal, 0.1, 0.4, [0, -0.2, 0], 'y', 10).caja(T.zinc, [0.6, 0.1, 0.2], [0.12, -0.42, 0]); }
export function atValvulaLamina() { return new Moto().suave(T.aluminio, [4.4, 0.7, 3], [0, 0, 0], 0.2).caja(T.acero, [3.4, 0.1, 2], [0, -0.4, 0]); }
export function atTapaLamina() { return new Moto().suave(T.tapaNegra, [5.4, 1.4, 14], [0, 0.6, 0], 0.5).cil(T.tapaNegra, 0.7, 1.8, [0, 1.9, 0], 'y', 20).perno([1.8, 1.3, 5.8], '+y', 0.36).perno([1.8, 1.3, -5.8], '+y', 0.36); }
export function atTermostato() { const d = redonda(); return d.torno(T.laton, [[0, 0], [1.4, 0.2], [2.3, 0.2], [2.3, 0.45], [1.4, 0.45], [1, 1.2], [0, 1.4]], [0, 0, 0], 'x', 32).resorte(T.acero, 1, -0.9, -0.9, 1, 0.01).cil(T.cobre, 0.7, 1.8, [-1, 0, 0], 'x', 22); }
export function atTapaTermostato() { const d = new Moto(); d.torno(T.bloque, [[0, 2.6], [1.6, 2.4], [2.6, 1.4], [2.6, 0], [1.8, 0]].reverse(), [0, 0, 0], 'x', 32).tubo(T.bloque, [[1.4, 0.4, 0], [3, 1.8, -0.4], [4.2, 3.4, -1]], 1.4, 18, 22); lados((s) => d.suave(T.bloque, [0.8, 1.6, 1.6], [0.4, 0, s * 2.9], 0.3).perno([0.8, 0, s * 3], '+x', 0.38)); return d; }

// ---------- Primaria y doble clutch (centro del eje primario) ----------
export function atEngranePrimario() { // 82 dientes, comun a los dos clutches
  const d = redonda();
  d.engrane(T.hierro, 82, 8.93, 14.7, 15.7, [0, 0], 2.2, { alto: 0.36 }).buje(T.aceroPulido, 2.9, 2.2, 14.5, 16);
  for (let i = 0; i < 6; i++) { const a = i / 3 * Math.PI + 0.3; d.cil(T.oscuroMetal, 0.95, 1.2, [...polar(5.4, a), 15.2], 'z', 18); }
  return d;
}
// Cada clutch, con su cara interior en z = 0. Son iguales y se pueden intercambiar.
export function atClutch(parte) {
  const d = redonda();
  if (parte === 'canasta') {
    d.torno(T.fundicion, [[1.9, 0], [7.4, 0], [7.4, 0.35], [1.9, 0.35], [1.9, 0]], [0, 0, 0], 'z', 60);
    for (let i = 0; i < 16; i++) { const a = i / 8 * Math.PI; d.extr(T.fundicion, sector(7.4, 6.9, a, a + 0.28), 0.35, 3.4); }
    return d.buje(T.fundicion, 7.45, 6.9, 3.1, 3.4);
  }
  if (parte === 'maza') return d.engrane(T.aluminio, 34, 5, 0.7, 3.2, [0, 0], 1.95, { alto: 0.44 }).buje(T.aceroPulido, 2.4, 1.9, 0.5, 3.4);
  if (parte === 'piston') {
    d.torno(T.aluminio, [[2, 0.4], [6.6, 0.4], [6.6, 0.75], [5, 0.9], [2, 0.9]], [0, 0, 0], 'z', 52).aro(T.hule, 6.62, 0.09, [0, 0, 0.58], 'z', 52);
    for (let i = 0; i < 12; i++) d.en([...polar(3.6, i / 6 * Math.PI), 0.9], [90, 0, 0], (q) => q.resorte(T.oscuroMetal, 0.36, 0, 0.9, 4, 0.07));
    return d;
  }
  for (let k = 0; k < 5; k++) { // discos
    const z = 1 + k * 0.42;
    d.buje(T.aluminio, 6.7, 5.5, z + 0.05, z + 0.15);
    for (let i = 0; i < 26; i++) { const a = i / 13 * Math.PI; d.extr(T.corcho, sector(6.65, 5.6, a, a + 0.2), z, z + 0.2, 0, 3); }
    for (let i = 0; i < 16; i++) { const a = i / 8 * Math.PI + 0.33; d.caja(T.aluminio, [0.5, 0.6, 0.16], [...polar(6.9, a), z + 0.1], [0, 0, THREE.MathUtils.radToDeg(a)]); }
    d.buje(T.acero, 6.6, 5.3, z + 0.23, z + 0.37);
  }
  return d;
}
export function atGuiaClutch(cual) { const d = redonda(); return cual === 1 ? d.engrane(T.aceroPulido, 30, 1.8, 14.4, 19.6, [0, 0], 1.3, { alto: 0.16 }) : d.torno(T.aceroPulido, [[1.3, 19.6], [1.85, 19.6], [1.85, 23], [1.3, 23], [1.3, 19.6]], [0, 0, 0], 'z', 36); }
export function atTuboAceite(cual) { // dos tubos, uno dentro del otro, que alimentan los clutches
  const d = redonda(), [r, l] = cual === 'a' ? [0.32, 11] : [0.55, 7.4];
  return d.buje(T.aceroPulido, r, r - 0.09, 0, l).buje(T.aceroPulido, r + 0.35, r - 0.09, l - 0.4, l);
}
export function atGuiaTubos() { const d = redonda(); d.torno(T.aluminio, [[0.6, 0], [1.7, 0], [1.7, 0.6], [0.9, 0.6], [0.9, 1.2], [0.6, 1.2]], [0, 0, 0], 'z', 32); return d.allen([1.3, 0, 0.6], '+z', 0.24).allen([-1.3, 0, 0.6], '+z', 0.24); }
export function atPinonPrimario() { const d = redonda(); return d.engrane(T.hierro, 44, 4.79, 14.7, 15.7, [0, 0], 1.76, { alto: 0.36, aligerado: 5 }).buje(T.aceroPulido, 2.4, 1.76, 14.3, 16); }
const rotulo = (clave, w, h, t, tam) => impreso(`africa-${clave}`, 384, Math.round(384 * h / w), (c, a, b) => texto(c, t, a / 2, b / 2 + 3, b * tam, '#d9cfc3', { alinear: 'center', peso: 800 }), { transparent: true, metalness: 0.5, roughness: 0.4 });
export function atTapaDerecha() {
  const m = T.tapaMotor, negro = T.tapaNegra, d = tapaLateral(TAPA_D, 1, 14.3, 18.6, negro);
  pernosTapa(d, TAPA_D, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 16.2, 1, negro);
  d.extr(m, contorno([[-15.6, -6], [-6.6, -6.4], [-4.6, -10], [-6.4, -14.4], [-12, -13.4], [-15, -10]], 1.6), 18.4, 20.4, 0.5);   // paso de aceite, debajo de los clutches
  d.torno(m, [[9.3, 17], [9.2, 21.6], [8.8, 23.2], [8.2, 23.9], [7, 24.1], [7, 23.8], [0, 23.8]], [...PRIM, 0], 'z', 80);   // bulto de los dos clutches
  for (let i = 0; i < 9; i++) d.en([...PRIM, 0], [0, 0, i * 11 - 6], (q) => q.suave(m, [0.35, 1.6, 7], [0, 8.9, 20.6], 0.1));  // aletas
  d.tubo(m, [[-8.6, 9, 17.6], [-4.6, 11.6, 17], [-1.4, 13, 16]], 0.9, 20, 16);
  for (let i = 0; i < 3; i++) d.suave(m, [6, 0.4, 0.5], [-10.4, -9.8 - i * 1.2, 20.6], 0.2, [0, 0, -14]);
  return d;
}
export function atTapaClutch() { const d = redonda(); d.torno(T.tapaMotor, [[0, 23.85], [6.9, 23.85], [6.9, 24.8], [6.6, 25.2], [0, 25.2]], [0, 0, 0], 'z', 72); for (let i = 0; i < 3; i++) { const p = polar(5.4, rad(70 + i * 120)); d.buje(T.tapaMotor, 1.1, 0.6, 25.1, 25.5, p).allen([...p, 25.1], '+z', 0.5); } return d; }
export function atPanelDerecho() { return new Moto().extr(T.tapaNegra, contorno([[-3, 8], [4.6, 8], [8, 5.4], [8, 2.2], [4, 1.6], [-2.6, 1.6], [-4.4, 4]], 0.8), 18.7, 20.6, 0.4).perno([-2, 7, 20.6], '+z', 0.3).perno([5.6, 6.2, 20.6], '+z', 0.3); }
export function atPlacaDCT() { return new Moto().suave(T.zinc, [8, 1.7, 0.2], [1.6, 4.4, 20.7], 0.08).lamina(impreso('africa-dct', 512, 108, (c, w, h) => { c.fillStyle = '#17181a'; c.fillRect(0, 0, w, h); texto(c, 'DUAL CLUTCH', w / 2, 34, 46, '#e6e8ea', { alinear: 'center', peso: 'italic 800' }); texto(c, 'TRANSMISSION', w / 2, 80, 38, '#e6e8ea', { alinear: 'center', peso: 'italic 700' }); }), 7.7, 1.6, [1.6, 4.4, 20.81], '+z'); }
export function atTapaFiltroClutch() { const d = redonda(), m = T.tapaMotor; d.torno(m, [[2.7, 18.5], [2.7, 20], [2.3, 20.5], [0, 20.5]], [0, 0, 0], 'z', 40).suave(m, [3.6, 0.6, 0.5], [0, 0, 20.6], 0.2, [0, 0, 40]); for (const a of [40, 220]) d.cil(m, 0.7, 1.4, [...polar(2.9, rad(a)), 19.2], 'z', 16).allen([...polar(2.9, rad(a)), 19.9], '+z', 0.34); return d; }
export function atFiltroClutch() { const d = redonda(); d.buje(T.beige, 1.9, 0.7, 0, 2.2); for (let i = 0; i < 26; i++) d.caja(T.blanco, [0.16, 0.12, 2.1], [...polar(1.92, i / 13 * Math.PI), 1.1], [0, 0, i * 360 / 26]); return d.buje(T.acero, 2, 0.7, -0.12, 0).buje(T.acero, 2, 0.7, 2.2, 2.32); }

// ---------- Mando hidraulico de los clutches ----------
const HID = [[-3.4, -4.4], [3.4, -4.4], [3.4, 4.4], [-3.4, 4.4]];
const placaHid = (m, z0, z1, k = 0) => { const s = contorno(encoger(HID, k), 0.7); s.holes.push(hueco(0.35, -2.4, 0), hueco(0.35, 2.4, 0), hueco(0.5, 0, 2), hueco(0.5, 0, -2)); return new Moto().extr(m, s, z0, z1, 0.05); };
export function atHidraulico(parte) { // centro del conjunto, z = 0 sobre la tapa derecha
  if (parte === 'junta') return placaHid(T.junta, 0, 0.1);
  if (parte === 'separador') return placaHid(T.acero, 0, 0.18, 0.05);
  if (parte === 'cuerpo') { const d = placaHid(T.tapaMotor, 0, 2.4, 0.05); for (const y of [2.4, -2.4]) d.cil(T.tapaMotor, 1.2, 6.4, [0, y, 1.6], 'x', 26); return d; }
  if (parte === 'tapa') { const d = new Moto(); d.extr(T.tapaMotor, contorno(HID, 0.7), 0, 2, 0.3); for (const [x, y] of [[-2.6, -3.6], [2.6, -3.6], [-2.6, 3.6], [2.6, 3.6]]) d.perno([x, y, 2], '+z', 0.32); return d.suave(T.tapaMotor, [5.6, 0.5, 0.5], [0, 0, 2], 0.2); }
  if (parte === 'tope') { const d = new Moto(); return d.suave(T.zinc, [0.2, 6.6, 1.4], [0, 0, 0], 0.05).perno([0.1, 0, 0], '+x', 0.26); }
  const d = redonda(); // solenoide lineal
  return d.cil(T.acero, 1, 2.6, [1.6, 0, 0], 'x', 26).cil(T.aluminio, 0.6, 2.6, [-1, 0, 0], 'x', 22).suave(T.negro, [1.4, 1, 1.1], [2, 1.2, 0], 0.2);
}
export function atMallaValvula() { const d = redonda(); return d.cil(T.laton, 0.48, 0.5, [0, 0, 0], 'z', 18).buje(T.negro, 0.56, 0.46, -0.28, 0.28); }
export function atSensorPresion() { return new Moto().cil(T.zinc, 0.85, 0.7, [0, 0, 0], 'z', 6).cil(T.negro, 0.75, 1.8, [0, 0, 1.2], 'z', 22).cil(T.zinc, 0.45, 0.8, [0, 0, -0.7], 'z', 16); }
export function atTapaSensores() { return new Moto().suave(T.tapaNegra, [6.4, 2.6, 0.6], [0, 0, 0], 0.25).perno([-2.6, 0, 0.3], '+z', 0.28).perno([2.6, 0, 0.3], '+z', 0.28); }
export function atTuboAlta(l) { const d = redonda(); return d.buje(T.aceroPulido, 0.45, 0.3, 0, l).buje(T.hule, 0.52, 0.42, 0.3, 0.55).buje(T.hule, 0.52, 0.42, l - 0.55, l - 0.3); }

export function atTapaTrasera() { const p = [[-15, -8], [-16, -13.6], [-25.4, -12], [-28.4, -6], [-26.6, 1]], d = new Moto(); d.extr(T.tapaNegra, contorno(p, 1.4), 11.4, 13, 0.3); for (const q of [[-17, -12.6], [-26, -5.6], [-24.4, -10.6]]) d.perno([...q, 13], '+z', 0.36); return d; }
export function atJuntaDerecha() { return new Moto().extr(T.junta, conHuecos(contorno(TAPA_D, 1.6), new THREE.Path(contorno(encoger(TAPA_D, 0.8), 1.4).getPoints(10).reverse())), 14.21, 14.29); }
export function atBombaAgua() { // va sobre el balanceador delantero
  const d = new Moto(), m = T.tapaMotor;
  d.tornoSuave(m, [[3.6, 0], [3.6, 1.6], [2.8, 2.6], [1.6, 2.9], [0, 3]], [0, 0, 0], 'z', 48).tubo(m, [[1, 2.4, 1.2], [3, 4, 1.2], [5.4, 4.6, 0.6]], 1.25, 20, 22).tubo(m, [[0, 0, 2.4], [0.6, -1.6, 3.6], [2.2, -3.4, 3.8]], 1.35, 20, 22);
  for (let i = 0; i < 4; i++) d.perno([...polar(3.4, rad(20 + i * 90)), 1], '+z', 0.34);
  d.cil(T.aceroPulido, 0.5, 2.4, [0, 0, -1.2], 'z', 18);
  for (let i = 0; i < 6; i++) d.caja(T.negro, [2, 0.25, 0.8], [...polar(1.4, i / 3 * Math.PI), -0.4], [0, 0, i * 60 + 20]);
  return d;
}
export function atJuntaBomba() { const d = redonda(); return d.buje(T.junta, 3.6, 3.1, 0, 0.1); }

// ---------- Lubricacion ----------
export function atCarterAceite() {
  const d = new Moto(), m = T.tapaNegra;
  d.placa(m, conHuecos(rz(24, 21, 2, -5, 0), huecoRz(20.6, 17.6, 1.6, -5, 0)), -15.8, -15.1, 0.1);
  d.piel(m, [[-15.7, 22, 19, 5], [-17.6, 20.6, 17.6, 5], [-18.6, 17, 14, 4]].map(([y, w, h, e]) => anillo(0, 0, h, w / 2, w / 2, e, 48).map(([, v, u]) => [v - 5, y, u])));
  for (let i = 0; i < 5; i++) d.caja(m, [15, 0.5, 0.4], [-5, -18.7, -5 + i * 2.5]);
  for (const [x, z] of [[-16, -9.6], [-10, -9.6], [-3, -9.6], [4, -9.6], [-16, 9.6], [-10, 9.6], [-3, 9.6], [4, 9.6], [-16.2, 0], [6.2, 0]]) d.perno([x, -15.8, z], '-y', 0.38);
  return d;
}
export function atJuntaCarter() { return new Moto().placa(T.junta, conHuecos(rz(24, 21, 2, -5, 0), huecoRz(20.6, 17.6, 1.6, -5, 0)), -15.05, -14.95); }
export function atBombaAceite() {
  const d = new Moto();
  d.extr(T.aluminio, contorno([[-3.4, -2], [3.4, -2], [3.6, 1], [0, 3.2], [-3.6, 1]], 1.2), 0, 5.6, 0.2).cil(T.aceroPulido, 0.5, 8.4, [0, 0, 4], 'z', 18).cil(T.aluminio, 1.1, 2.4, [-1.6, -2.4, 2.6], 'y', 20);
  for (const p of [[-2.7, -1.2], [2.7, -1.2], [0, 2.4]]) d.perno([...p, 5.6], '+z', 0.36);
  return d;
}
export function atColador() { return new Moto().suave(T.negro, [6.4, 1.2, 5], [0, 0, 0], 0.5).suave(T.acero, [5.4, 0.2, 4], [0, -0.62, 0], 0.05).cil(T.negro, 1, 1.8, [1, 1.2, 0], 'y', 22); }
export function atFiltro() { // cartucho enroscado; mira hacia +x
  const d = redonda();
  d.torno(T.negroMate, [[0, 0], [3.3, 0], [3.3, 6], [2.8, 7], [0, 7.2]], [0, 0, 0], 'x', 40);
  for (let i = 0; i < 20; i++) d.caja(T.negroMate, [1.4, 0.35, 0.35], [6, ...polar(3.05, i / 10 * Math.PI)], [i * 18, 0, 0]);
  return d.aro(T.hule, 2.9, 0.2, [-0.05, 0, 0], 'x').lamina(impreso('africa-filtro', 256, 128, (c, w, h) => { c.fillStyle = '#e8e9ea'; c.fillRect(0, 0, w, h); texto(c, 'HONDA', w / 2, 44, 50, '#b3121b', { alinear: 'center', peso: 800 }); texto(c, 'OIL FILTER', w / 2, 94, 30, '#222', { alinear: 'center' }); }), 3.4, 1.7, [3, 3.33, 0], '+y');
}
export function atSurtidor() { return new Moto().cil(T.laton, 0.5, 0.9, [0, 0, 0], 'y', 18).cil(T.laton, 0.24, 1.2, [0, 1, 0], 'y', 14); }
export function atOrificio() { const d = redonda(); return d.buje(T.laton, 0.5, 0.16, 0, 0.7, [0, 0], 'y'); }
export function atVarillaAceite() { const d = new Moto(); return d.cil(T.negro, 1.5, 0.8, [0, 0, 0], 'y', 28).caja(T.negro, [2.4, 0.7, 0.5], [0, 0.7, 0]).cil(T.aceroPulido, 0.18, 9, [0, -4.8, 0], 'y', 10).suave(T.negro, [0.8, 1.6, 0.2], [0, -9, 0], 0.1); }

// ---------- Caja de 6 velocidades: 1, 3 y 5 en el eje interior; 2, 4 y 6 en el exterior ----------
export function atEjePrimario(cual) { // el engrane de 1.ª es parte del interior y el de 2.ª, del exterior
  const d = new Moto();
  if (cual === 'interior') {
    d.cil(T.aceroPulido, 1.05, 31.6, [0, 0, 7.6], 'z', 28).cil(T.aceroPulido, 1.25, 6, [0, 0, -3.4], 'z', 28).engrane(T.hierro, 16, 2.035, -6.8, -5.6, [0, 0], 0.4, { alto: 0.42 });
    return d.engrane(T.aceroPulido, 22, 1.28, -4.6, -0.3, [0, 0], 0.4, { alto: 0.18 }).engrane(T.aceroPulido, 20, 1.08, 18, 23, [0, 0], 0.4, { alto: 0.16 });
  }
  d.buje(T.aceroPulido, 1.6, 1.12, 0.2, 14.6).buje(T.aceroPulido, 1.3, 1.12, 14.6, 19.4);
  return d.engrane(T.aceroPulido, 26, 1.62, 1, 6, [0, 0], 1.12, { alto: 0.18 }).engrane(T.hierro, 21, 2.625, 6.9, 8.1, [0, 0], 1.12, { alto: 0.42 });
}
export function atEjeSecundario() { return new Moto().cil(T.aceroPulido, 1.4, 17, [0, 0, 0.6], 'z', 30).cil(T.aceroPulido, 1.05, 3, [0, 0, 9.8], 'z', 24).cil(T.aceroPulido, 1.4, 4, [0, 0, -9.6], 'z', 28).engrane(T.aceroPulido, 24, 1.42, -4.8, 6.4, [0, 0], 0.5, { alto: 0.18 }).engrane(T.aceroPulido, 18, 1.28, -11.6, -9.6, [0, 0], 0.4, { alto: 0.22 }); }
export function atEngraneCaja(n, r, z, ri, desliza = 0) { // desliza: lado en que lleva el canal de la horquilla
  const d = redonda();
  d.engrane(T.hierro, n, r, z - 0.55, z + 0.55, [0, 0], ri, { alto: 0.4, aligerado: !desliza && r > 3.5 ? 6 : 0 });
  if (!desliza) { for (let i = 0; i < 3; i++) d.caja(T.negroMate, [0.6, 0.9, 1.13], [...polar(ri + 0.75, i * 2.094 + 0.5), z], [0, 0, i * 120 + 29]); return d; }
  const c = [[ri, 0.55], [2.6, 0.55], [2.6, 0.7], [2.1, 0.7], [2.1, 1.15], [2.6, 1.15], [2.6, 1.3], [ri, 1.3]].map(([a, b]) => [a, z + desliza * b]);
  d.torno(T.aceroPulido, desliza > 0 ? c : c.reverse(), [0, 0, 0], 'z', 40);
  for (let i = 0; i < 3; i++) d.caja(T.aceroPulido, [0.5, 0.75, 0.3], [...polar(ri + 0.7, i * 2.094), z - desliza * 0.68], [0, 0, i * 120]);
  return d;
}
export function atPinonSalida() { const d = redonda(); return d.engrane(T.hierro, 16, 4.07, -10.9, -10.2, [0, 0], 1.32, { alto: 0.85, recto: false }).buje(T.hule, 2.9, 2.4, -11.1, -10.9); }
export function atTambor() {
  const d = redonda(), p = [[0.4, -7.6], [1.05, -7.6], [1.05, -6.6], [2.2, -6.6]];
  for (const z of [-3.8, 0, 3.8]) p.push([2.2, z - 0.36], [1.75, z - 0.36], [1.75, z + 0.36], [2.2, z + 0.36]);
  p.push([2.2, 6.6], [1.25, 6.6], [1.25, 11], [0.4, 11], [0.4, -7.6]);
  return d.torno(T.hierro, p, [0, 0, 0], 'z', 46);
}
// Cambio electrico: un motor mueve el tambor por medio de engranes y un trinquete.
export function atCentroTambor() { const d = redonda(), s = new THREE.Shape(); for (let i = 0; i < 72; i++) { const a = i / 36 * Math.PI, p = polar(1.75 + 0.25 * Math.cos(a * 8), a); if (i) s.lineTo(...p); else s.moveTo(...p); } s.closePath(); s.holes.push(hueco(0.4)); return d.extr(T.acero, s, 11.1, 11.8); }
export function atTopeCambios() { return new Moto().extr(T.acero, conHuecos(contorno([[-1, -1], [1, -1], [0.8, 3.4], [-0.8, 3.4]], 0.7), hueco(0.45)), 11.2, 11.6).cil(T.aceroPulido, 0.65, 0.6, [0, 2.7, 11.5], 'z', 22); }
export function atTrinquete(parte) { // centro del tambor, lado izquierdo
  const d = parte.startsWith('una') ? new Moto() : redonda();
  if (parte === 'cuerpo') return d.cil(T.aceroPulido, 0.5, 3.4, [0, 0, -9.4], 'z', 20).extr(T.hierro, conHuecos(circulo(1.15), hueco(0.3, 0, 0.7), hueco(0.3, 0, -0.7)), -8.6, -7.8, 0.08);
  if (parte === 'placa') return d.extr(T.zinc, conHuecos(contorno([[-1.9, -1.4], [1.9, -1.4], [1.7, 1.6], [-1.7, 1.6]], 0.8), hueco(0.7)), -9, -8.75).perno([1.3, 0.9, -9], '-z', 0.2);
  if (parte === 'eje') return d.cil(T.aceroPulido, 0.24, 1.3, [0, 0, 0], 'y', 14);
  return d.extr(T.aceroPulido, contorno([[-0.3, -0.3], [0.7, -0.4], [1.2, 0.2], [0.7, 0.35], [-0.2, 0.3]], 0.15), 0, 0.6, 0.05);
}
export function atEngraneServo(n1, n2, z) { // engranes de reduccion, con dientes de 1 mm de modulo
  const d = redonda();
  d.engrane(T.acero, n1, n1 * 0.05, z - 0.35, z + 0.1, [0, 0], 0.2, { alto: 0.18, aligerado: 0 });
  if (n2) d.engrane(T.aceroPulido, n2, n2 * 0.05, z - 1.2, z - 0.35, [0, 0], 0.15, { alto: 0.17 });
  return d.cil(T.aceroPulido, 0.2, 2.6, [0, 0, z - 0.4], 'z', 14);
}
export function atServo() { // motor electrico de cambios
  const d = new Moto();
  d.cil(T.oscuroMetal, 1.9, 5, [0, 0, -16], 'z', 34).tornoSuave(T.oscuroMetal, [[0, -19.3], [1.4, -19.2], [1.9, -18.5]], [0, 0, 0], 'z', 34).cil(T.fundicionClara, 2, 0.8, [0, 0, -13.2], 'z', 34);
  return d.cil(T.aceroPulido, 0.2, 3, [0, 0, -11.6], 'z', 12).engrane(T.aceroPulido, 10, 0.5, -10.9, -10.3, [0, 0], 0.1, { alto: 0.16 }).suave(T.negro, [1.6, 1.3, 1.6], [0, 2.1, -14.4], 0.25);
}
const REDUC = [[-22.4, -6.8], [-9.6, -7.4], [-8.8, -12.6], [-13, -13.6], [-22, -12.4], [-23.2, -9.6]];
export function atTapaReductor() { const d = new Moto(); d.extr(T.tapaNegra, contorno(REDUC, 1.2), -13, -12.2, 0.2); const s = contorno(REDUC, 1.2); s.holes.push(new THREE.Path(contorno(encoger(REDUC, 0.45), 1).getPoints(8).reverse())); d.extr(T.tapaNegra, s, -12.4, -9.2); for (const p of [[-21.4, -8], [-10.6, -8.2], [-10, -11.8], [-21.2, -11.6], [-15.6, -12.9], [-16, -7.4]]) d.perno([...p, -13], '-z', 0.3); return d; }
export function atJuntaReductor() { const s = contorno(REDUC, 1.2); s.holes.push(new THREE.Path(contorno(encoger(REDUC, 0.45), 1).getPoints(8).reverse())); return new Moto().extr(T.junta, s, -9.18, -9.08); }
export function atTapaServo() { const d = new Moto(); return d.torno(T.tapaNegra, [[2.5, -13.4], [2.5, -18.6], [2.1, -19.7], [0, -19.8]].reverse(), [0, 0, 0], 'z', 36).perno([2.6, 1, -13.8], '-z', 0.3).perno([-2.6, -1, -13.8], '-z', 0.3); }

// ---------- Arranque y generador (lado izquierdo) ----------
export function atRuedaArranque() { const d = redonda(); return d.engrane(T.hierro, 75, 6, -12.9, -12.1, [0, 0], 2.05, { aligerado: 6, alto: 0.3 }).buje(T.aceroPulido, 2.9, 2.05, -13.6, -12.9); }
export function atClutchArranque(parte) {
  const d = redonda();
  if (parte === 'campana') { d.torno(T.hierro, [[3.9, -13], [4.7, -13], [4.7, -14.2], [2.2, -14.2], [2.2, -13.9], [3.9, -13.9], [3.9, -13]], [0, 0, 0], 'z', 52); for (let i = 0; i < 6; i++) d.cil(T.oscuroMetal, 0.36, 0.1, [...polar(3.2, i / 3 * Math.PI), -14.22], 'z', 14); return d; }
  for (let i = 0; i < 22; i++) d.suave(T.aceroPulido, [0.75, 0.36, 0.8], [...polar(3.4, i / 11 * Math.PI), -13.5], 0.14, [0, 0, i * 360 / 22 + 38]);
  return d.buje(T.oscuroMetal, 3.85, 3.75, -13.9, -13.1).buje(T.oscuroMetal, 3.05, 2.95, -13.9, -13.1);
}
export function atEngraneDoble(n1, r1, n2, r2, z) { const d = redonda(); return d.engrane(T.hierro, n1, r1, z - 0.4, z + 0.3, [0, 0], 0.52, { alto: 0.24, aligerado: r1 > 3 ? 5 : 0 }).engrane(T.aceroPulido, n2, r2, z + 0.3, z + 1.3, [0, 0], 0.52, { alto: 0.24 }); }
export function atVolante() {
  const d = redonda();
  d.torno(T.hierro, [[6.6, -18.2], [6.6, -14.8], [6.3, -14.4], [1.5, -14.4]], [0, 0, 0], 'z', 72).torno(T.hierro, [[1.5, -15], [6.1, -15], [6.1, -18.2], [6.6, -18.2]], [0, 0, 0], 'z', 72).buje(T.hierro, 2.4, 1.45, -16.6, -15);
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; d.extr(T.oscuroMetal, sector(6.1, 5.6, a, a + 0.46), -18, -15.2); }
  return d;
}
export function atPulsor() { const d = redonda(), s = new THREE.Shape(); for (let i = 0; i < 144; i++) { const p = polar(i % 4 < 2 && i > 7 ? 6.95 : 6.5, i / 72 * Math.PI); if (i) s.lineTo(...p); else s.moveTo(...p); } s.closePath(); s.holes.push(hueco(4.9)); return d.extr(T.acero, s, -14.4, -14.2); }
export function atEstator() {
  const d = redonda();
  d.buje(T.oscuroMetal, 3.3, 2.6, -17.8, -15.6);
  for (let i = 0; i < 18; i++) { const a = i / 9 * Math.PI, g = i * 20; d.caja(T.oscuroMetal, [2, 0.5, 1.9], [...polar(4.2, a), -16.7], [0, 0, g]).suave(T.bobinado, [1.6, 1.05, 2.4], [...polar(4.2, a), -16.7], 0.3, [0, 0, g]); }
  for (let i = 0; i < 4; i++) d.allen([...polar(2.95, i * Math.PI / 2 + 0.3), -15.6], '+z', 0.3);
  return d.tubo(T.hule, [[-2.4, 3.4, -18], [-5, 7, -18], [-8.6, 10.4, -16.4], [-11, 12.6, -13]], 0.4);
}
export function atTapaIzquierda() {
  const m = T.tapaMotor, d = tapaLateral(TAPA_I, -1, 11.5, 18.4, m);
  pernosTapa(d, TAPA_I, [0, 1, 2, 3, 4, 6, 7, 8, 9, 10], 15.4, -1, m);
  d.torno(m, [[0, -19.8], [6, -19.8], [6.8, -19.4], [7, -18]], [0, 0, 0], 'z', 72);
  return d.lamina(rotulo('volante', 7.6, 2, 'HONDA', 0.8), 7.6, 2, [0, 2.8, -19.84], '-z');
}
export function atTapaPinon() { const p = [[-14.6, 3.4], [-14.4, -5.6], [-25, -6.4], [-27.6, -3], [-24.6, 4.4], [-18, 5.6]], d = tapaLateral(p, -1, 9.2, 13.6, T.tapaNegra); for (const q of [[-15.6, -4.6], [-24.4, 3], [-16, 2.4]]) d.perno([...q, -12.4], '-z', 0.42); for (let i = 0; i < 4; i++) d.caja(T.negroMate, [6, 0.5, 0.1], [-20.6, 1.4 - i * 1.5, -13.63], [0, 0, 12]); return d; }
export function atMotorArranque() {
  const d = new Moto();
  d.cil(T.cuadro, 2.45, 8, [0, 0, 1], 'z', 36).cil(T.fundicionClara, 2.5, 1.6, [0, 0, -3.8], 'z', 36).tornoSuave(T.fundicionClara, [[2.45, 5], [2.45, 5.5], [2, 6], [0, 6.1]], [0, 0, 0], 'z', 36);
  d.cil(T.fundicionClara, 1.3, 3.4, [0, 0, -6.2], 'z', 28).cil(T.aceroPulido, 0.42, 5, [0, 0, -10], 'z', 16).engrane(T.aceroPulido, 9, 0.62, -12.9, -11.6, [0, 0], 0.15, { alto: 0.2 });
  d.suave(T.fundicionClara, [5.6, 1.2, 0.9], [-1.6, 1.6, -3.8], 0.3);
  return d.cil(T.cobre, 0.26, 1.3, [-1.2, 2.7, 3.4], 'y', 12).cil(T.zinc, 0.45, 0.35, [-1.2, 3.1, 3.4], 'y', 6);
}
export function atPortaEscobillas() { const d = redonda(); d.buje(T.negro, 2.1, 0.7, -0.15, 0.15); for (let i = 0; i < 4; i++) d.suave(T.laton, [0.9, 0.9, 0.9], [...polar(1.4, i * Math.PI / 2 + 0.78), 0.55], 0.1, [0, 0, 45 + i * 90]); return d; }
export function atEscobillas(k) { const d = new Moto(); for (const a of [0, Math.PI]) d.suave(T.negroMate, [0.7, 0.65, 0.65], [...polar(1.35, a + k), 0], 0.05, [0, 0, k * 57.3]).tubo(T.cobre, [[...polar(1.6, a + k), 0.1], [...polar(2, a + k + 0.4), 0.4], [...polar(1.9, a + k + 0.8), 0.7]], 0.09); return d; }

// ---------- Inyeccion (marco del cilindro) ----------
const TOBERA = [-12.2, 28.4], GT = 42;                       // centro de los cuerpos y su inclinacion
const enCuerpo = (d, f) => d.en([...TOBERA, 0], [0, 0, -GT], f);   // x sigue el paso de aire hacia la culata
export function atAislador() { const d = new Moto(); for (const z of CZ) d.tubo(T.hule, [[-9.2, 25.2, z], [-9.9, 25.7, z], [-10.6, 26.5, z]], 2.75, 12, 30).tubo(T.negroMate, [[-9.1, 25.2, z], [-10.7, 26.6, z]], 2.1, 6, 26); return d.suave(T.hule, [1, 1.4, 6], [-9.8, 25.8, 0], 0.3); }
export function atBandaAislador() { const d = redonda(); return d.buje(T.zinc, 2.95, 2.8, -0.4, 0.4).suave(T.zinc, [1, 1, 1], [0, 3.2, 0], 0.15).perno([0.5, 3.2, 0], '+x', 0.26); }
export function atCuerpos() { // dos gargantas de 46 mm con acelerador electronico
  const d = new Moto(), m = T.fundicionClara;
  return enCuerpo(d, (q) => {
    for (const z of CZ) q.torno(m, [[2.3, -3.6], [2.8, -3.6], [2.8, -2.6], [2.65, -2.4], [2.65, 2.4], [2.8, 2.6], [2.8, 3.4], [2.3, 3.4], [2.3, -3.6]], [0, 0, z], 'x', 40).geo(T.laton, new THREE.CylinderGeometry(2.28, 2.28, 0.1, 36), [0, 0, z], [0, 0, 70]);
    q.cil(T.aceroPulido, 0.36, 19, [0, 0, 0], 'z', 16).suave(m, [2.4, 3, 5.4], [0, 0, 0], 0.4).suave(T.negro, [4.6, 5.6, 2.6], [0, 0.4, 10], 0.6).cil(T.negro, 1.6, 4, [0.4, -4, 0.8], 'z', 26);
    for (const z of [-7, 7]) q.perno([1.6, 2.7, z], '+y', 0.3);
  });
}
export function atInyector() { return new Moto().cil(T.negro, 0.72, 2.6, [0, 1.8, 0], 'y', 20).cil(T.acero, 0.48, 1.4, [0, 0, 0], 'y', 18).cil(T.acero, 0.42, 0.9, [0, 3.5, 0], 'y', 16).suave(T.verde, [2, 1.2, 1.2], [-1.4, 2.4, 0], 0.2); }
export function atTuboGasolina(parte) {
  const d = new Moto();
  if (parte === 't') return d.cil(T.negro, 0.55, 3.4, [0, 0, 0], 'z', 18).cil(T.negro, 0.5, 1.8, [0, 1, 0], 'y', 18);
  return d.cil(T.aluminio, 0.6, 4.4, [0, 0, 0], 'z', 18).cil(T.aluminio, 0.85, 1.3, [0, -0.3, (parte === 'a' ? 1 : -1) * 2], 'y', 20).suave(T.aluminio, [2, 0.5, 1], [0.8, 0, 0], 0.2);
}
export function atSensor(que) { // sensores pequeños con conector
  const d = new Moto();
  if (que === 'map') return d.suave(T.negro, [3.2, 2.6, 1.6], [0, 0, 0], 0.4).cil(T.negro, 0.35, 1.4, [0.8, -1.8, 0], 'y', 14).suave(T.gris, [1.4, 1.2, 1.4], [-1.8, 0, 0], 0.2);
  if (que === 'giro') return d.cil(T.negro, 0.85, 2.2, [0, 0, -0.6], 'z', 22).suave(T.negro, [3.8, 1.8, 0.8], [0.9, 0, 0.5], 0.25).perno([2.1, 0, 0.9], '+z', 0.34).suave(T.negro, [1.3, 1.3, 1.6], [-0.6, 0.6, 1.2], 0.2);
  if (que === 'neutro') return d.cil(T.zinc, 0.85, 0.8, [0, 0, 0], 'z', 6).cil(T.negro, 0.6, 1.2, [0, 0, -0.9], 'z', 18).cil(T.zinc, 0.3, 0.6, [0, 0, 0.7], 'z', 12);
  return d.cil(T.zinc, 1.2, 1, [0, 0, 0], 'z', 6).cil(T.negro, 1.2, 1.6, [0, 0, -1.2], 'z', 24).cil(T.zinc, 0.25, 0.6, [0, 0, -2.2], 'z', 12);
}
export function atSoporteTubo() { return new Moto().suave(T.zinc, [3.4, 0.3, 1.6], [0, 0, 0], 0.1).suave(T.zinc, [0.3, 1.8, 1.4], [1.6, 0.9, 0], 0.1).perno([-1, 0.15, 0], '+y', 0.28); }
export function atBancoMotor() { // el piso queda en y = -24
  const d = new Moto();
  d.suave(T.gris, [46, 1.6, 30], [-5, -23.2, 1], 0.5);
  for (const [x, y] of [[14.6, -9.8], [-25.4, -10.4]]) {
    lados((s) => d.caja(T.gris, [2.4, y + 23, 1], [x, (y - 22.6) / 2 - 0.4, s * 10.4]));
    d.cil(T.zinc, 0.5, 24, [x, y, 0], 'z', 14);
  }
  return d;
}
export function atPin(l, r) { return new Moto().cil(T.aceroPulido, r, l, [0, 0, 0], 'z', 14); }
export function atBoquillaFiltro() { return new Moto().buje(T.zinc, 1, 0.7, -1.4, 1.4).cil(T.zinc, 1.5, 0.3, [0, 0, 0], 'z', 6); }
