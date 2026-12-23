// Motor V6 de 2.7 litros (familia Delta, G6BA), transversal. Origen en el centro del cigueñal,
// eje z. Correa de distribucion en +z (lado derecho) y caja automatica en -z.
// Bancada delantera (marco sDel): cilindros 2, 4 y 6. Trasera (sTras): 1, 3 y 5.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { F, Moto, DECK, lados, redonda, MARCOS_SANTAFE, MOTOR } from './medidas.js';

export const PASO = 9.7, CORRE = 1.05, R = 4.335;   // distancia entre cilindros, corrimiento de cada bancada y radio
const CENTROS = [PASO, 0, -PASO];
const zc = (del) => CENTROS.map((z) => z + (del ? -CORRE : CORRE));
const GIRO = (del) => rad(del ? -30 : 30);
const girar = ([x, y], a) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)];
const aBloque = (del) => (p) => girar(p, GIRO(del));
const COLOR = F.fundicionClara;

// ---------- Bloque ----------
const PERFIL_BLOQUE = () => {
  const d = aBloque(true), t = aBloque(false);
  return [d([-6, DECK]), d([6.6, DECK]), d([6.6, 8]), [10.2, -1], [11.6, -7], [-11.6, -7], [-10.2, -1], t([-6.6, 8]), t([-6.6, DECK]), t([6, DECK])];
};
export function sfBloque() {
  const d = new Moto(), p = PERFIL_BLOQUE();
  // Paredes transversales, una por cada apoyo del cigueñal, y costados
  for (const [a, b] of [[14.2, 17.4], [3.9, 5.8], [-5.8, -3.9], [-17.4, -14.2]]) {
    const s = contorno(p, 1.4); s.holes.push(hueco(3.5));
    d.extr(COLOR, s, a, b, 0.2);
  }
  for (const del of [true, false]) {
    const m = new THREE.Matrix4().makeRotationZ(GIRO(del)), q = new Moto(), zs = zc(del);
    // Bancada: cara superior con los tres cilindros y sus camisas de hierro
    const cara = conHuecos(rect(13.2, 34.8, 1.2), ...zs.map((z) => hueco(R + 0.3, 0, -z)), ...[-1, 1].flatMap((s) => [-15.4, -5.6, 4.4, 14.4].map((z) => hueco(0.55, s * 5.4, z))));
    q.placa(COLOR, cara, DECK - 3, DECK, 0.1, 30);
    for (const s of [-1, 1]) q.caja(COLOR, [0.9, 11, 34.6], [s * 6.1, DECK - 7.6, 0]);
    for (const z of zs) q.en([0, 0, z], [0, 0, 0], (c) => c.buje(F.hierro, R + 0.32, R, 9, DECK, [0, 0], 'y').buje(COLOR, R + 1, R + 0.3, 9, DECK - 2.6, [0, 0], 'y'));
    for (const z of [-11, 0, 11]) for (const s of [del ? 1 : -1]) q.caja(COLOR, [0.8, 9, 0.8], [s * 6.8, DECK - 7, z]);
    d.unir(q, m);
  }
  lados((s) => { d.caja(COLOR, [1, 8.4, 34.6], [s * 10.8, -3.4, 0], [0, 0, s * 9]); });
  for (let i = 0; i < 6; i++) d.caja(COLOR, [22, 0.5, 0.6], [0, -4, -14 + i * 5.6]);
  d.caja(COLOR, [7, 1, 34], [0, 13, 0]);       // fondo del valle entre bancadas
  for (const [x, y] of [[-14, 4], [14, 4], [-13, -6], [13, -6], [-8, 14], [8, 14]]) d.cil(COLOR, 1.3, 2.4, [x, y, -16.4], 'z', 16).cil(F.negroMate, 0.55, 0.1, [x, y, -17.65], 'z', 12);
  return Object.assign(d, { cajas: [[0, 6, 0, 20, 20, 34]] });
}
export const sfTapaApoyo = () => { const s = new THREE.Shape(); s.moveTo(-6, 0); s.lineTo(-3.4, 0); s.absarc(0, 0, 3.4, Math.PI, 0, false); s.lineTo(6, 0); s.lineTo(6, -4.4); s.lineTo(4, -5.6); s.lineTo(-4, -5.6); s.lineTo(-6, -4.4); s.closePath(); const d = new Moto(); d.extr(F.hierro, s, -1.15, 1.15, 0.15, 24); lados((k) => d.perno([k * 4.7, -4.9, 0], '-y', 0.75)); return d; };
export const sfCasquete = (r, largo, abajo, brida = 0) => { // medio cojinete
  const s = new THREE.Shape(), a = abajo ? Math.PI : 0; s.absarc(0, 0, r, a, a + Math.PI, false); s.absarc(0, 0, r - 0.2, a + Math.PI, a, true); s.closePath();
  const d = new Moto().extr(F.aluminio, s, -largo / 2, largo / 2, 0, 28);
  if (brida) { const b = new THREE.Shape(); b.absarc(0, 0, r + 0.7, a, a + Math.PI, false); b.absarc(0, 0, r - 0.1, a + Math.PI, a, true); b.closePath(); lados((k) => d.extr(F.laton, b, k * largo / 2 - 0.12, k * largo / 2 + 0.12, 0, 28)); }
  return d;
};
// Angulo de cada muñon con el cilindro 1 en su punto alto. Encendido 1-2-3-4-5-6.
const MUNON = [120, 180, 0, 60, 240, 300];
export function sfCiguenal() {
  const d = new Moto(), C = 3.75;
  for (const z of [15.6, 4.85, -4.85, -15.6]) d.cil(F.aceroPulido, 3.1, z > 10 || z < -10 ? 3.4 : 2.6, [0, 0, z], 'z', 36);
  CENTROS.forEach((zc0, k) => [0, 1].forEach((j) => {
    const a = rad(MUNON[k * 2 + j]), z = zc0 + (j ? -CORRE : CORRE), p = polar(C, a);
    d.cil(F.aceroPulido, 2.4, 2, [...p, z], 'z', 32);
    const s = contorno([polar(5.4, a + 2.4), polar(5.8, a + 2.8), polar(6, a + Math.PI), polar(5.8, a - 2.8), polar(5.4, a - 2.4), polar(6.4, a - 0.42), polar(6.4, a + 0.42)], 1.6);
    const zb = zc0 + (j ? -1 : 1) * 2.75; d.extr(F.hierro, s, zb - 0.65, zb + 0.65, 0.14, 16);
  }));
  CENTROS.forEach((z) => d.cil(F.hierro, 3, 0.4, [0, 0, z], 'z', 24));
  d.cil(F.aceroPulido, 2.1, 7, [0, 0, 20.6], 'z', 28).cil(F.aceroPulido, 1.5, 4, [0, 0, 26], 'z', 24).caja(F.aceroPulido, [0.5, 0.6, 5], [0, 2.1, 21]);
  d.cil(F.aceroPulido, 4.6, 1.4, [0, 0, -18], 'z', 36);
  for (let i = 0; i < 8; i++) d.cil(F.negroMate, 0.5, 0.1, [...polar(3.4, i * Math.PI / 4), -18.72], 'z', 12);
  return d;
}
// Biela con el pie en el origen y la cabeza a L cm hacia abajo.
const L = 14.6;
export function sfBiela() {
  const d = new Moto();
  d.extr(F.hierro, contorno([[-1.6, -L + 2.4], [1.6, -L + 2.4], [0.95, -0.9], [-0.95, -0.9]], 0.3), -0.25, 0.25);
  lados((s) => d.extr(F.hierro, contorno([[s * 1.6, -L + 2.4], [s * 1.1, -L + 2.4], [s * 0.6, -0.9], [s * 0.95, -0.9]], 0.1), -0.6, 0.6));
  d.buje(F.hierro, 1.6, 1.06, -1, 1).buje(F.laton, 1.08, 1, -1, 1);
  const s = new THREE.Shape(); s.absarc(0, -L, 3.15, 0, Math.PI, false); s.absarc(0, -L, 2.62, Math.PI, 0, true); s.closePath();
  d.extr(F.hierro, s, -0.95, 0.95, 0.1, 28); lados((k) => d.caja(F.hierro, [1.2, 1.6, 1.7], [k * 3.1, -L + 0.8, 0]));
  return d;
}
export function sfTapaBiela() { const d = new Moto(), s = new THREE.Shape(); s.absarc(0, -L, 3.15, Math.PI, Math.PI * 2, false); s.absarc(0, -L, 2.62, Math.PI * 2, Math.PI, true); s.closePath(); d.extr(F.hierro, s, -0.95, 0.95, 0.1, 28); lados((k) => d.caja(F.hierro, [1.2, 1.4, 1.7], [k * 3.1, -L - 0.75, 0]).perno([k * 3.1, -L - 1.45, 0], '-y', 0.5)); return d; }
export function sfPiston() { // centro del pasador en el origen
  const d = redonda(), r = R - 0.03, h = 2.95;
  d.torno(F.aluminio, [[3.6, -2.2], [r, -2.2], [r, h - 1.9], [r - 0.3, h - 1.9], [r - 0.3, h - 1.6], [r, h - 1.6], [r, h - 1.25], [r - 0.3, h - 1.25], [r - 0.3, h - 1.08], [r, h - 1.08], [r, h - 0.7], [r - 0.3, h - 0.7], [r - 0.3, h - 0.53], [r, h - 0.53], [r - 0.1, h], [3.1, h], [2.6, h - 0.25], [0, h - 0.25]], [0, 0, 0], 'y', 64);
  d.torno(F.aluminio, [[3.6, -2.2], [3.6, 1.6], [0, 1.8]], [0, 0, 0], 'y', 40);
  lados((s) => d.buje(F.aluminio, 1.6, 1, s > 0 ? 1.3 : -3.7, s > 0 ? 3.7 : -1.3));
  return d;
}
export function sfAnillos() { // dos de compresion y el juego de aceite
  const d = redonda(), h = 2.95, aro = (y, g, m) => { const s = new THREE.Shape(); s.absarc(0, 0, R, rad(3), rad(357), false); s.absarc(0, 0, R - 0.32, rad(357), rad(3), true); s.closePath(); d.placa(m, s, y, y + g, 0, 48); };
  aro(h - 0.69, 0.14, F.cromo); aro(h - 1.24, 0.14, F.oscuroMetal); aro(h - 1.88, 0.05, F.acero); aro(h - 1.8, 0.12, F.oscuroMetal); aro(h - 1.66, 0.05, F.acero);
  return d;
}
// ---------- Lubricacion ----------
const FRENTE = [[-11.6, -7], [11.6, -7], [11.4, -1], [7.6, 5.2], [0, 7.4], [-7.6, 5.2], [-11.4, -1]];
export function sfBombaAceite() { const d = new Moto(), s = conHuecos(contorno(FRENTE, 2), hueco(2.7)); d.extr(COLOR, s, 17.5, 19.2, 0.2, 24).buje(COLOR, 5.4, 4.4, 19.2, 20.2).buje(COLOR, 3.4, 2.6, 19.2, 21); for (const p of [[-10, -5.6], [10, -5.6], [-9.6, 0], [9.6, 0], [-5, 5], [5, 5]]) d.perno([...p, 19.2], '+z', 0.55); return d.suave(COLOR, [5, 6, 3.4], [12.2, -3.6, 18.6], 0.8).cil(COLOR, 3.4, 2.2, [15.4, -3.6, 18.4], 'x', 28); }
export function sfRotor(ext) { // rotores trocoidales de la bomba
  const d = redonda(), s = new THREE.Shape(), n = ext ? 9 : 8, r = ext ? 3.75 : 3.45;
  for (let i = 0; i <= 120; i++) { const a = i / 120 * Math.PI * 2, q = polar(r + 0.3 * Math.cos(a * n), a); if (i) s.lineTo(...q); else s.moveTo(...q); }
  if (!ext) { s.holes.push(hueco(2.2)); return d.extr(F.hierro, s, 17.9, 18.9, 0, 24); }
  const c = circulo(4.35); c.holes.push(new THREE.Path(s.getPoints().reverse())); return d.extr(F.hierro, c, 17.9, 18.9, 0, 40);
}
export function sfCarterAlto() { const d = new Moto(), a = contorno([[-12.4, -17.4], [12.4, -17.4], [12.4, 19], [-12.4, 19]], 1.6), h = new THREE.Path(contorno([[-10.6, -15.8], [10.6, -15.8], [10.6, 17.4], [-10.6, 17.4]], 1.6).getPoints(6).reverse()); a.holes.push(h);
  d.placa(COLOR, a, -8.6, -7.1, 0.1); const b = contorno([[-11.4, -16.4], [11.4, -16.4], [11.4, 18], [-11.4, 18]], 1.6); b.holes.push(new THREE.Path(h.getPoints(6))); return d.placa(COLOR, b, -12, -8.6, 0.1); }
export function sfCarterBajo() { const d = new Moto(), c = (y, w, l, z = 0) => contorno([[-w, -l + z], [w, -l + z], [w, l + z], [-w, l + z]], 2.4).getPoints(6).map((p) => [p.x, y, -p.y]); d.piel(F.chasis, [c(-12.1, 12.2, 17.4), c(-12.4, 12.2, 17.4), c(-12.5, 10.6, 15.8), c(-16, 9.8, 13.6), c(-16.6, 9, 12.6)]); for (const z of [-15, -7.5, 0, 7.5, 15]) lados((s) => d.perno([s * 11.6, -12.4, z], '-y', 0.4)); return d; }
export function sfColador() { return new Moto().suave(F.plastico, [8, 1.4, 8], [0, -15.2, 2], 0.5).suave(F.acero, [6.4, 0.3, 6.4], [0, -15.95, 2], 0.1).tubo(F.acero, [[2, -14.6, 4], [3, -11, 9], [5, -8, 14], [6, -5, 17.4]], 1, 30, 14).suave(F.acero, [4.4, 3.4, 0.6], [6, -5, 17.2], 0.2); }
export function sfFiltroAceite() { const d = redonda(); d.torno(F.pintura, [[0, 7.6], [3, 7.6], [3.9, 6.6], [3.9, 0.6], [3.5, 0], [0, 0]].reverse(), [0, 0, 0], 'x', 40); for (let i = 0; i < 12; i++) d.caja(F.pintura, [1.8, 0.3, 0.6], [6.4, ...polar(3.7, i * Math.PI / 6)], [i * 30, 0, 0]); return d.aro(F.hule, 3.1, 0.3, [0, 0, 0], 'x', 32); }

// ---------- Culatas (marco de la bancada, y = 0 en el cigueñal) ----------
const H0 = DECK + 0.16;                        // sobre la junta
const PERNOS_CULATA = [-1, 1].flatMap((s) => [-15.4, -5.6, 4.4, 14.4].map((z) => [s * 5.4, z]));
const adm = (del) => (del ? -1 : 1);           // lado de la admision: el centro de la V
export function sfJuntaCulata(del) { const s = conHuecos(rect(13, 34.6, 1), ...zc(del).map((z) => hueco(R + 0.12, 0, -z)), ...PERNOS_CULATA.map(([x, z]) => hueco(0.6, x, z))); const d = new Moto().placa(F.acero, s, DECK, DECK + 0.14, 0, 32); for (const z of zc(del)) d.buje(F.oscuroMetal, R + 0.5, R + 0.12, DECK, DECK + 0.18, [0, 0], 'y'), d.partes.get(F.oscuroMetal).at(-1); return d; }
export function sfCulata(del) {
  const d = new Moto(), a = adm(del), zs = zc(del);
  const valvulas = zs.flatMap((z) => [-1, 1].flatMap((k) => [hueco(1.7, a * 1.9, -(z + k * 1.9)), hueco(1.5, -a * 1.9, -(z + k * 1.9))]));
  d.placa(COLOR, conHuecos(rect(13.4, 35, 1.2), ...valvulas, ...PERNOS_CULATA.map(([x, z]) => hueco(0.62, x, z)), ...zs.map((z) => hueco(0.75, 0, -z))), H0, H0 + 1.4, 0.1, 18);
  d.placa(COLOR, conHuecos(rect(13.4, 35, 1.2), new THREE.Path(rect(11.6, 33.2, 1).getPoints(6).reverse())), H0 + 1.4, H0 + 8.2, 0.1);
  for (const z of zs) { // tubos de las bujias, toberas de admision y de escape
    d.en([0, 0, z], [0, 0, 0], (c) => c.buje(COLOR, 1.7, 1.25, H0 + 1.2, H0 + 9.4, [0, 0], 'y'));
    d.en([a * 6.6, H0 + 4.4, z], [0, 0, a * 32], (c) => c.suave(COLOR, [3, 4.6, 7.4], [0, 0, 0], 0.5).suave(F.negroMate, [0.1, 3, 5.6], [a * 1.51, 0, 0], 0.02));
    d.en([-a * 6.8, H0 + 3, z], [0, 0, 0], (c) => c.suave(COLOR, [2.2, 4.4, 7], [0, 0, 0], 0.5).suave(F.negroMate, [0.1, 2.6, 5], [-a * 1.11, 0, 0], 0.02));
  }
  for (const x of [-3.7, 3.7]) for (const z of [-14.8, -5.2, 4.6, 14.6]) { const s = contorno([[x - 2.1, H0 + 5], [x + 2.1, H0 + 5], [x + 2.1, H0 + 7.6], [x + 1.3, H0 + 7.6], [x, H0 + 6.4], [x - 1.3, H0 + 7.6], [x - 2.1, H0 + 7.6]], 0.3); d.extr(COLOR, s, z - 0.8, z + 0.8); }
  return Object.assign(d, { cajas: [[0, H0 + 3, 0, 12, 6, 34]] });
}
export function sfPernoCulata() { return new Moto().cil(F.oscuroMetal, 0.5, 11.5, [0, 0, 0], 'y', 16).buje(F.zinc, 1.1, 0.55, 5.7, 6, [0, 0], 'y').cil(F.oscuroMetal, 0.85, 0.9, [0, 6.4, 0], 'y', 12); }
export function sfValvula(r, l) { const d = new Moto(); d.redonda = true; return d.tornoSuave(r > 1.55 ? F.aceroPulido : F.hierro, [[0, -1.2], [r * 0.92, -1.2], [r, -1.1], [r, -0.95], [r * 0.7, -0.7], [r * 0.36, -0.3], [0.3, 0.4], [0.3, l]], [0, 0, 0], 'y', 32).cil(F.aceroPulido, 0.24, 0.2, [0, l + 0.1, 0], 'y', 14).cil(F.aceroPulido, 0.3, 0.3, [0, l + 0.35, 0], 'y', 14); }
export const sfAsiento = () => redonda().buje(F.acero, 1.25, 0.6, 1.9, 2.05, [0, 0], 'y');
export const sfSello = () => redonda().torno(F.verde, [[0.31, 0], [0.62, 0], [0.55, 0.7], [0.31, 0.8]], [0, 2.05, 0], 'y', 24).aro(F.acero, 0.52, 0.05, [0, 2.6, 0]);
export const sfResorte = () => new Moto().resorte(F.oscuroMetal, 0.98, 2.05, 5.2, 6, 0.15);
export const sfPlatillo = () => redonda().torno(F.acero, [[0.42, 5.1], [0.8, 5.1], [0.8, 5.25], [1.25, 5.25], [1.25, 5.42], [0.55, 5.5], [0.42, 5.1]], [0, 0, 0], 'y', 32);
export const sfCunas = () => { const d = new Moto(); for (const g of [0, 180]) { const f = new THREE.Shape(); f.absarc(0, 0, 0.44, rad(6), rad(174), false); f.absarc(0, 0, 0.25, rad(174), rad(6), true); f.closePath(); d.en([0, 0, 0], [0, g, 0], (q) => q.placa(F.aceroPulido, f, 5.1, 5.55)); } return d; };
export const sfTaque = () => redonda().torno(F.aceroPulido, [[0, 6.35], [1.6, 6.35], [1.64, 6.3], [1.64, 4.2], [1.45, 4.2], [1.45, 6.05], [0, 6.05]].reverse(), [0, 0, 0], 'y', 40).aro(F.oscuroMetal, 1.64, 0.05, [0, 5.2, 0]);
const LEVA_Y = H0 + 9.1;
export function sfArbolLevas(del, escape) { // el de admision lleva la polea de la correa
  const d = new Moto(), x = 3.75 * adm(del) * (escape ? -1 : 1), zs = zc(del), base = del ? 60 : 0;
  d.cil(F.hierro, 1.15, 34, [0, 0, 0], 'z', 28);
  for (const z of [-14.8, -5.2, 4.6, 14.6]) d.cil(F.aceroPulido, 1.36, 1.7, [0, 0, z], 'z', 28);
  zs.forEach((z, i) => [-1, 1].forEach((k) => {
    const a = rad(-90 + base + i * 120 + (escape ? 105 : 0)), s = new THREE.Shape();
    s.absarc(0, 0, 1.5, a + rad(85), a - rad(85) + Math.PI * 2, false); s.absarc(...polar(1.05, a), 0.95, a - rad(62), a + rad(62), false); s.closePath();
    d.extr(F.aceroPulido, s, z + k * 1.9 - 0.6, z + k * 1.9 + 0.6, 0.06, 18);
  }));
  d.engrane(F.hierro, 19, 2.6, -16.9, -16.2, [0, 0], 1, { alto: 0.4, recto: false });
  if (!escape) d.cil(F.aceroPulido, 1.25, 4.6, [0, 0, 18.6], 'z', 24);
  return new Moto().unir(d, new THREE.Matrix4().makeTranslation(x, LEVA_Y, 0));
}
export function sfPuentesLevas(del) { const d = new Moto(); for (const x of [-3.75, 3.75]) for (const z of [-14.8, -5.2, 4.6, 14.6]) { const s = new THREE.Shape(); s.moveTo(x - 2.4, LEVA_Y); s.lineTo(x - 1.4, LEVA_Y); s.absarc(x, LEVA_Y, 1.4, Math.PI, 0, true); s.lineTo(x + 2.4, LEVA_Y); s.lineTo(x + 2.4, LEVA_Y + 1.1); s.lineTo(x + 1.2, LEVA_Y + 2.1); s.lineTo(x - 1.2, LEVA_Y + 2.1); s.lineTo(x - 2.4, LEVA_Y + 1.1); s.closePath(); d.extr(COLOR, s, z - 0.75, z + 0.75, 0.08); lados((k) => d.perno([x + k * 1.95, LEVA_Y + 1.1, z], '+y', 0.36)); } return d; }
export function sfCadenaLevas() { const p = []; const r = 2.65; for (let i = 0; i <= 12; i++) p.push(polar(r, rad(-90 + 180 * i / 12), 3.75, LEVA_Y)); for (let i = 1; i < 5; i++) p.push([3.75 - 7.5 * i / 5, LEVA_Y + r]); for (let i = 0; i <= 12; i++) p.push(polar(r, rad(90 + 180 * i / 12), -3.75, LEVA_Y)); for (let i = 1; i < 5; i++) p.push([-3.75 + 7.5 * i / 5, LEVA_Y - r]); return new Moto().cadena(F.acero, p, 40, -16.55, 0.8, 0.6, 0.22); }
export function sfTensorCadena() { return new Moto().suave(COLOR, [3.4, 1.8, 2], [0, LEVA_Y - 0.6, -16.4], 0.4).suave(F.plastico, [4.6, 0.5, 1.2], [0, LEVA_Y + 1.8, -16.55], 0.2).suave(F.plastico, [4.2, 0.5, 1.2], [0, LEVA_Y - 1.9, -16.55], 0.2).cil(F.aceroPulido, 0.5, 1.6, [0, LEVA_Y + 0.8, -16.5], 'y', 16); }
export function sfTapaCulata(del) { // tapa de punterias
  const d = new Moto(), y = H0 + 8.4, c = (h, w, l, r) => rect(w, l, r).getPoints(8).map((p) => [p.x, y + h, -p.y]);
  d.piel(F.tapaV, [c(0, 14, 35.4, 1.6), c(0.9, 14, 35.4, 1.6), c(0.91, 12.8, 34.2, 1.8), c(4, 12.2, 33.6, 2.2), c(5, 10.6, 32, 2.6)]);
  for (const z of zc(del)) d.torno(F.tapaV, [[2.5, 0], [2.3, 1], [1.5, 1]], [0, y + 4.8, z], 'y', 32).cil(F.negroMate, 1.45, 0.1, [0, y + 5.8, z], 'y', 24);
  for (const z of [-15.4, -5, 5, 15.4]) lados((s) => d.perno([s * 6.5, y + 0.9, z], '+y', 0.42));
  for (const x of [-3.8, 3.8]) d.suave(F.tapaV, [0.7, 0.5, 26], [x, y + 5.1, 0], 0.2);
  return d;
}
export function sfJuntaTapa(del) { const s = rect(13.6, 35, 1.5); s.holes.push(new THREE.Path(rect(12.6, 34, 1.2).getPoints(8).reverse())); const d = new Moto().placa(F.hule, s, H0 + 8.2, H0 + 8.45); for (const z of zc(del)) d.aro(F.hule, 1.9, 0.2, [0, H0 + 9.6, z], 'y', 28); return d; }
export function sfBujia() { return new Moto().cil(F.acero, 0.68, 1.9, [0, 0, 0], 'y', 20).cil(F.zinc, 0.92, 0.9, [0, 1.6, 0], 'y', 6).tornoSuave(F.porcelana, [[0.62, 2], [0.58, 3.4], [0.42, 4.6], [0.4, 5]], [0, 0, 0], 'y', 20).cil(F.niquel, 0.3, 0.8, [0, 5.3, 0], 'y', 14).cil(F.porcelana, 0.25, 0.4, [0, -1.1, 0], 'y', 12).tubo(F.niquel, [[0.55, -0.9, 0], [0.55, -1.5, 0], [0, -1.6, 0]], 0.13, 10, 6); }
export function sfBobina() { return new Moto().cil(F.negroMate, 1.1, 10, [0, -4.4, 0], 'y', 20).suave(F.negro, [6.4, 3.6, 6], [0, 2.4, 0], 0.7).suave(F.oscuroMetal, [2.4, 4.2, 6.6], [0, 2.4, 0], 0.3).cil(F.negro, 1, 3.4, [adm(true) * 3.6, 3, 1.6], 'x', 18).suave(F.negro, [2.6, 1.8, 2.4], [3.8, 2.6, -1.2], 0.3); }

// ---------- Distribucion, en el marco del motor ----------
const enMotor = (del, x, y) => aBloque(del)([x, y]);
const LEVA = (del) => enMotor(del, 3.75 * adm(del), LEVA_Y);
export const POLEAS = { ciguenal: [0, 0, 2.6], bomba: [0, 12.4, 3.4], tensor: [-7.2, 9, 2.9], loca: [7.6, 8.2, 2.9] };
export function sfPoleaLeva(del) { const d = new Moto(), [x, y] = LEVA(del); d.en([x, y, 0], [0, 0, 0], (q) => { q.engrane(F.hierro, 48, 5.2, 20.2, 22.8, [0, 0], 1.25, { alto: 0.3, aligerado: 5 }).buje(F.hierro, 5.6, 1.3, 20, 20.25).perno([0, 0, 22.8], '+z', 1); }); return d; }
export const lazo = (c) => { // recorrido de la correa: tangentes entre poleas; s = -1 si toca por el lomo
  const n = c.length, pts = [], arcos = [];
  for (let i = 0; i < n; i++) {
    const a = c[i], b = c[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], D = Math.hypot(dx, dy), base = Math.atan2(dy, dx);
    const k = (a[2] * a[3] - b[2] * b[3]) / D, f = Math.acos(Math.max(-1, Math.min(1, k)));
    const g = base - f; arcos.push([g, i]);
  }
  for (let i = 0; i < n; i++) {
    const [x, y, r, s] = c[i]; let de = arcos[(i + n - 1) % n][0], a = arcos[i][0];
    if (s < 0) { de += Math.PI; a += Math.PI; while (a > de) a -= Math.PI * 2; if (de - a > Math.PI * 1.7) a += Math.PI * 2; } else { while (a < de) a += Math.PI * 2; if (a - de > Math.PI * 1.9) a -= Math.PI * 2; }
    const m = Math.max(2, Math.ceil(Math.abs(a - de) * 5)); for (let j = 0; j <= m; j++) pts.push(polar(r, de + (a - de) * j / m, x, y));
  }
  return pts;
};
export const cinta = (d, m, pts, z0, z1, g) => { // banda cerrada con espesor
  const n = pts.length, nor = pts.map((p, i) => { const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[1] - a[1]) / l, -(b[0] - a[0]) / l]; });
  const fila = (k, z) => pts.map((p, i) => [p[0] + nor[i][0] * k, p[1] + nor[i][1] * k, z]);
  return d.piel(m, [fila(0, z0), fila(g, z0), fila(g, z1), fila(0, z1), fila(0, z0)], { tapas: false });
};
export function sfCorreaDistribucion() {
  const t = LEVA(false), f = LEVA(true), { ciguenal: c, bomba: b, tensor: e, loca: l } = POLEAS;
  const d = new Moto(), pts = lazo([[...c, 1], [l[0], l[1], l[2] + 0.2, 1], [f[0], f[1], 5.35, 1], [b[0], b[1], b[2] + 0.35, -1], [t[0], t[1], 5.35, 1], [e[0], e[1], e[2] + 0.2, 1]]);
  cinta(d, F.hule, pts, 20.5, 22.7, 0.5);
  return d;
}
export function sfTapaDistribucion(cual) { // 0 baja, 1 delantera alta, 2 trasera alta
  const d = new Moto();
  if (cual) { const del = cual === 1, m = new THREE.Matrix4().makeRotationZ(GIRO(del)), q = new Moto(), s = contorno([[-7.6, 15], [7.6, 15], [8.4, LEVA_Y], [7, LEVA_Y + 5.6], [-7, LEVA_Y + 5.6], [-8.4, LEVA_Y]], 2.6); q.extr(F.plastico, s, 23.6, 24.4, 0.3).extr(F.plastico, conHuecos(contorno([[-7.6, 15], [7.6, 15], [8.4, LEVA_Y], [7, LEVA_Y + 5.6], [-7, LEVA_Y + 5.6], [-8.4, LEVA_Y]], 2.6), new THREE.Path(contorno([[-6.8, 15.6], [6.8, 15.6], [7.6, LEVA_Y], [6.3, LEVA_Y + 4.8], [-6.3, LEVA_Y + 4.8], [-7.6, LEVA_Y]], 2.2).getPoints(8).reverse())), 19.6, 23.8); q.torno(F.plastico, [[5, 24.4], [4.6, 24.9], [0, 24.9]], [adm(del) * 3.75, LEVA_Y, 0].map((v, i) => (i === 2 ? 0 : v)), 'z', 32); return d.unir(q, m); }
  const s = contorno([[-10.6, -7], [10.6, -7], [11.6, 3], [15, 13], [8.6, 16.6], [-8.6, 16.6], [-15, 13], [-11.6, 3]], 2.4); s.holes.push(hueco(2.6)); d.extr(F.plastico, s, 23.6, 24.4, 0.3); const p = contorno([[-10.6, -7], [10.6, -7], [11.6, 3], [15, 13], [8.6, 16.6], [-8.6, 16.6], [-15, 13], [-11.6, 3]], 2.4); p.holes.push(new THREE.Path(contorno([[-9.8, -6.2], [9.8, -6.2], [10.8, 3.2], [13.8, 12.6], [8.4, 15.8], [-8.4, 15.8], [-13.8, 12.6], [-10.8, 3.2]], 2).getPoints(8).reverse())); d.extr(F.plastico, p, 19.6, 23.8);
  for (const q of [[-9.6, -5], [9.6, -5], [-12.6, 11], [12.6, 11], [0, 15.4]]) d.perno([...q, 24.4], '+z', 0.45); return d;
}
export function sfPoleaLisa(r, ancho = 2.6) { const d = redonda(); return d.torno(F.acero, [[r - 0.4, 0], [r, 0], [r, ancho], [r - 0.4, ancho], [r - 0.4, 0]], [0, 0, 0], 'z', 40).buje(F.acero, r - 0.4, 1.4, ancho * 0.4, ancho * 0.6).rodamiento(1.8, 0.7, ancho * 0.15, ancho * 0.85).perno([0, 0, ancho * 0.85], '+z', 0.8); }
export function sfDamper() { // polea del cigueñal con aro de hule
  const d = redonda(); d.torno(F.oscuroMetal, [[1.6, 25], [3, 25], [3, 26.2], [6.2, 26.2], [6.2, 25.4], [6.6, 25.4], [6.6, 28.4], [1.6, 28.4], [1.6, 25]], [0, 0, 0], 'z', 56).buje(F.hule, 7, 6.6, 25.4, 28.4);
  const p = [[7, 25.2]]; for (let i = 0; i < 6; i++) p.push([7.7, 25.3 + i * 0.52], [7.35, 25.56 + i * 0.52]); p.push([7.7, 28.5], [7, 28.5]); d.torno(F.oscuroMetal, p, [0, 0, 0], 'z', 64);
  for (let i = 0; i < 4; i++) d.cil(F.negroMate, 0.9, 0.1, [...polar(4.4, i * Math.PI / 2 + 0.4), 28.42], 'z', 16); return d.perno([0, 0, 28.4], '+z', 1.4);
}
export function sfPoleaAcanalada(r, z0 = 25.3, nervios = 6) { const d = redonda(), p = [[r - 0.6, z0]]; for (let i = 0; i < nervios; i++) p.push([r, z0 + 0.1 + i * 0.5], [r - 0.32, z0 + 0.35 + i * 0.5]); p.push([r, z0 + nervios * 0.5 + 0.1], [r - 0.6, z0 + nervios * 0.5 + 0.1], [r - 0.6, z0]); d.torno(F.oscuroMetal, p, [0, 0, 0], 'z', 48).buje(F.oscuroMetal, r - 0.6, 0.9, z0 + 1, z0 + 1.6); return d.perno([0, 0, z0 + 1.6], '+z', 0.9); }
// Accesorios movidos por la correa acanalada.
export const ACC = { alternador: [19.6, 12.4, 3], bombaDir: [-17.4, 15.6, 5.8], aire: [15.6, -6.6, 5.6], tensor: [12.4, 5, 3.2], loca: [-9.4, 7, 3.4] };
export function sfCorreaAccesorios() { const A = ACC, v = (k, s = 1, r = 0) => [A[k][0], A[k][1], A[k][2] + r, s]; const d = new Moto(); return cinta(d, F.hule, lazo([[0, 0, 7.6, 1], v('aire'), v('tensor', -1, 0.45), v('alternador'), v('bombaDir'), v('loca', -1, 0.45)]), 25.4, 28.4, 0.42); }
export function sfAlternador() { const d = redonda(), r = 6.4; d.torno(F.fundicionClara, [[2, 12], [r - 0.6, 12], [r, 12.8], [r, 16.6], [2, 16.6]], [0, 0, 0], 'z', 48).buje(F.oscuroMetal, r + 0.1, r - 0.9, 16.6, 18.6).torno(F.fundicionClara, [[2, 18.6], [r, 18.6], [r, 22], [r - 0.8, 23], [1.6, 23]], [0, 0, 0], 'z', 48); for (let i = 0; i < 18; i++) for (const z of [14.6, 20.6]) d.caja(F.negroMate, [0.12, 0.7, 2.4], [...polar(r, i * Math.PI / 9), z], [0, 0, i * 20]); for (let i = 0; i < 12; i++) d.caja(F.negroMate, [2, 0.7, 0.1], [...polar(3.9, i * Math.PI / 6), 23.02], [0, 0, i * 30]); d.cil(F.aceroPulido, 0.85, 4, [0, 0, 25], 'z', 20).cil(F.negro, 4.6, 1, [0, 0, 11.6], 'z', 32).cil(F.laton, 0.4, 1.6, [2.6, 2, 10.6], 'z', 12); lados((s) => d.suave(F.fundicionClara, [3, 3, 3.4], [0, s * 7.4, 20.6], 0.5).cil(F.negroMate, 0.5, 3.5, [0, s * 7.8, 20.6], 'z', 12)); return d; }
export function sfBombaDireccion() { const d = new Moto(); return d.torno(F.fundicionClara, [[0, 15], [4, 15], [4.4, 16], [4.4, 20.6], [3, 22], [1.4, 22], [1.4, 24.4], [0, 24.4]], [0, 0, 0], 'z', 36).cil(F.aceroPulido, 0.9, 3, [0, 0, 25], 'z', 18).suave(F.fundicionClara, [3, 6, 3], [2.6, 3.6, 17.6], 0.8).cil(F.fundicionClara, 1.3, 3, [-1, 5.4, 17.6], 'y', 20).suave(F.fundicionClara, [2.4, 11, 2], [4, -2, 21], 0.5); }
export function sfCompresorAire() { const d = new Moto(); d.torno(F.fundicionClara, [[0, 4], [5, 4], [5.6, 5], [5.6, 20], [5, 21.4], [0, 21.4]], [0, 0, 0], 'z', 44); for (let i = 0; i < 5; i++) d.caja(F.fundicionClara, [0.8, 1, 16], [...polar(5.7, i * Math.PI * 0.4), 12.4], [0, 0, i * 72]); return d.torno(F.oscuroMetal, [[1, 21.4], [5.2, 21.4], [5.2, 25], [1, 25]], [0, 0, 0], 'z', 44).cil(F.acero, 3.4, 0.6, [0, 0, 28.9], 'z', 36).cil(F.aceroPulido, 0.8, 5, [0, 0, 27], 'z', 16).suave(F.fundicionClara, [5, 2.4, 6], [0, 6, 9], 0.6).cil(F.negroMate, 0.9, 0.2, [-1.2, 7.3, 9.4], 'y', 16).cil(F.negroMate, 0.7, 0.2, [1.4, 7.3, 8], 'y', 16); }
export function sfBombaAgua() { const d = redonda(), [x, y] = POLEAS.bomba; return new Moto().unir(d.torno(COLOR, [[0, 17.6], [4.6, 17.6], [4.6, 18.6], [2.4, 18.6], [2.2, 19.8], [0, 19.8]], [0, 0, 0], 'z', 40).torno(F.acero, [[0.8, 20.2], [3.4, 20.2], [3.4, 23], [2.9, 23], [2.9, 20.8], [0.8, 20.8]], [0, 0, 0], 'z', 40).cil(F.aceroPulido, 0.8, 2, [0, 0, 20.4], 'z', 18).cil(F.hierro, 3.3, 0.3, [0, 0, 16.6], 'z', 30), new THREE.Matrix4().makeTranslation(x, y, 0)); }

// ---------- Admision y escape ----------
export function sfMultipleBajo() { // seis conductos desde el valle hasta cada culata
  const d = new Moto();
  for (const del of [true, false]) for (const z of zc(del)) { const p = enMotor(del, adm(del) * 8.1, H0 + 5.4), s = del ? 1 : -1; d.tubo(F.aluminio, [[p[0], p[1], z], [p[0] - s * 1.4, p[1] + 2.6, z], [s * 5.4, 33.6, z], [s * 5, 36.4, z]], 2.3, 20, 18); d.en([p[0], p[1], z], [0, 0, del ? -30 + 122 : 30 - 122], (q) => q.suave(F.aluminio, [6.6, 0.9, 7.6], [0, 0, 0], 0.3)); }
  return d.placa(F.aluminio, rect(18.6, 33, 1.4), 36, 37.2, 0.15).caja(F.aluminio, [6, 1.4, 31], [0, 34.4, 0]);
}
export function sfJuntaAdmision(del) { const d = new Moto(), p = enMotor(del, adm(del) * 8.3, H0 + 5.1); for (const z of zc(del)) { const s = rect(6.6, 7.4, 0.8); s.holes.push(new THREE.Path(rect(4.4, 5.6, 1).getPoints(6).reverse())); d.en([p[0], p[1], z], [0, 0, del ? 92 : -92], (q) => q.placa(F.junta, s, 0, 0.14)); } return d.en([p[0], p[1], 0], [0, 0, del ? 92 : -92], (q) => q.placa(F.junta, rect(1.4, 24, 0.3, -2.6, 0), 0.01, 0.13)); }
export function sfPlenum() { // camara superior con los conductos largos hacia la bancada trasera
  const d = new Moto();
  d.placa(F.aluminio, rect(18.6, 33, 1.4), 37.4, 38.6, 0.15);
  for (const z of [...zc(true), ...zc(false)]) { const s = zc(true).includes(z) ? 1 : -1; d.tubo(F.aluminio, [[s * 5, 37.6, z], [s * 5.2, 41, z], [s > 0 ? 2 : -7, 44.6, z], [-9, 45, z], [-16, 42.4, z]], 2.15, 26, 16); }
  const an = (z, r) => Array.from({ length: 24 }, (_, i) => { const a = i / 24 * Math.PI * 2; return [-17.6 + Math.cos(a) * r * 1.05, 40.6 + Math.sin(a) * r, z]; });
  d.piel(F.aluminio, [an(-17, 3), an(-16.4, 4.8), an(-15, 5.4), an(15, 5.4), an(17, 4.6), an(18, 3.6)]);
  for (let i = 0; i < 7; i++) d.aro(F.aluminio, 5.45, 0.22, [-17.6, 40.6, -14 + i * 4.7], 'z', 32);
  return d.cil(F.aluminio, 3.8, 5, [-17.6, 40.6, -18.4], 'z', 28).suave(F.aluminio, [8.6, 8.6, 1], [-17.6, 40.6, -20.8], 0.8);
}
export function sfAcelerador() { const d = new Moto(); d.buje(F.aluminio, 4, 3, -5.4, 0).suave(F.aluminio, [8.4, 8.4, 0.9], [0, 0, -0.4], 0.8).buje(F.aluminio, 3.8, 3, -8, -5.4).cil(F.laton, 2.98, 0.14, [0, 0, -3], 'z', 36).cil(F.aceroPulido, 0.4, 10.4, [0, 0, -3], 'y', 14).suave(F.negro, [3, 1.8, 3.6], [0, -5, -3], 0.4); const s = new THREE.Shape(); s.absarc(0, 0, 2.4, rad(-40), rad(200), false); s.lineTo(0, 0); s.closePath(); return d.en([0, 5, -3], [-90, 0, 0], (q) => q.extr(F.zinc, s, 0, 0.5)).resorte(F.oscuroMetal, 0.8, 3.8, 4.9, 4, 0.12); }
export function sfRielInyectores() { const d = new Moto(); lados((s) => { d.tubo(F.aluminio, [[s * 10.6, 36, -14], [s * 10.6, 36, 0], [s * 10.6, 36, 14]], 0.95, 12, 16); for (const z of [-12, 7]) d.suave(F.aluminio, [2.4, 1, 2.4], [s * 10, 35, z], 0.3); }); return d.tubo(F.acero, [[10.6, 36, 14], [10.4, 36.6, 16.6], [0, 35, 18], [-10.4, 36.6, 16.6], [-10.6, 36, 14]], 0.45, 30, 10); }
export function sfInyector(del) { const s = del ? 1 : -1; return new Moto().en([s * 9.4, 33.2, 0], [0, 0, -s * 28], (q) => q.cil(F.negro, 0.85, 2.8, [0, 0.6, 0], 'y', 20).cil(F.acero, 0.5, 1.6, [0, -1.4, 0], 'y', 16).cil(F.laton, 0.42, 0.5, [0, -2.4, 0], 'y', 14).suave(F.verde, [2, 1.3, 1.5], [s * 1.4, 1, 0], 0.2).aro(F.hule, 0.55, 0.13, [0, 2.1, 0], 'y', 20).aro(F.hule, 0.5, 0.12, [0, -1.9, 0], 'y', 20)); }
export function sfMultipleEscape(del) { const d = new Moto(), s = del ? 1 : -1, zs = zc(del), pie = enMotor(del, -adm(del) * 8, H0 + 3); for (const z of zs) { d.tubo(F.hierro, [[pie[0], pie[1], z], [pie[0] + s * 3, pie[1] - 1.6, z], [pie[0] + s * 4.6, pie[1] - 5, z * 0.75], [pie[0] + s * 4.2, pie[1] - 10, z * 0.4 - 3]], 2, 24, 16); d.en([pie[0], pie[1], z], [0, 0, del ? -30 : 30], (q) => q.suave(F.hierro, [1, 5, 7], [0, 0, 0], 0.4).perno([s * 0.5, 0, 2.9], s > 0 ? '+x' : '-x', 0.45).perno([s * 0.5, 0, -2.9], s > 0 ? '+x' : '-x', 0.45)); } return d.tubo(F.hierro, [[pie[0] + s * 4.3, pie[1] - 7, -3], [pie[0] + s * 4, pie[1] - 13, -4], [pie[0] + s * 3, pie[1] - 17, -4]], 2.7, 14, 20).cil(F.hierro, 4.2, 1.1, [pie[0] + s * 3, pie[1] - 17.6, -4], 'y', 28); }
export function sfJuntaEscape(del) { const d = new Moto(), s = del ? 1 : -1, p = enMotor(del, -adm(del) * 7.95, H0 + 3); return d.en([p[0], p[1], 0], [0, 0, del ? -30 : 30], (q) => { const f = rect(4.8, 28, 0.6); f.holes.push(...zc(del).map((z) => new THREE.Path(rect(2.7, 5.2, 0.8, 0, -z).getPoints(6).reverse()))); q.en([s * 0.0, 0, 0], [0, 0, s * 90], (e) => e.placa(F.acero, f, -0.08, 0.08)); }); }
export function sfEscudo(del) { const s = del ? 1 : -1, p = enMotor(del, -adm(del) * 8, H0 + 3), d = new Moto(), c = (x, y, w) => Array.from({ length: 16 }, (_, i) => { const z = -w + 2 * w * i / 15; return [p[0] + s * x, p[1] + y, z - 1]; }); return d.piel(F.galvanizado, [c(1.6, 4, 14), c(6.6, 2.4, 14.6), c(8.4, -4, 13.6), c(8, -10, 11)], { tapas: false, cerrada: false }); }
export function sfTapaMotor() { const d = new Moto(), c = (y, x0, x1, w) => rect(x1 - x0, w * 2, 3, (x0 + x1) / 2, 0).getPoints(8).map((p) => [p.x, y - Math.max(0, p.x - 11) * 0.7, -p.y]); d.piel(F.plastico, [c(44.6, -11.6, 25, 17.6), c(49, -11, 24.4, 17), c(50.2, -9.4, 22.6, 15.2)]); return d.lamina(impreso('sf-v6', 512, 150, (g, w, h) => { texto(g, 'HYUNDAI', w / 2, h * 0.3, 54, '#c9cdd0', { peso: 800, alinear: 'center' }); texto(g, 'V6  DOHC 24V', w / 2, h * 0.74, 44, '#a5abb0', { peso: 700, alinear: 'center' }); }, { transparent: true, side: THREE.DoubleSide }), rect(24, 7, 0.3), (z, x) => [4 - x * 1, 50.35, -z], { canto: 0, paso: 60, dentro: [0, 0, 0] }); }
export function sfTuboAceite() { return new Moto().tubo(F.acero, [[13, -9, 10], [18, -2, 13], [22, 10, 15], [24.6, 24, 16], [26, 33, 16]], 0.45, 40, 10).aro(F.amarillo, 1.1, 0.28, [26, 34.8, 16], 'z', 24); }
export function sfTapaAceite() { const d = redonda(); d.cil(F.negro, 2.2, 1.2, [0, 0, 0], 'y', 32); for (let i = 0; i < 10; i++) d.cil(F.negro, 0.35, 1.2, [polar(2.2, i * Math.PI / 5)[0], 0, polar(2.2, i * Math.PI / 5)[1]], 'y', 10); return d.suave(F.negro, [3.2, 0.8, 0.8], [0, 0.9, 0], 0.2); }
export function sfPlacaFlexible() { const d = redonda(); d.extr(F.acero, conHuecos(circulo(13.4), hueco(2), ...[0, 1, 2, 3, 4, 5].map((i) => hueco(2, ...polar(8.4, i * Math.PI / 3)))), -19.3, -18.9, 0, 48).engrane(F.hierro, 118, 13.9, -19.9, -18.9, [0, 0], 13.3, { alto: 0.4 }); for (let i = 0; i < 8; i++) d.perno([...polar(3.4, i * Math.PI / 4), -19.3], '-z', 0.6); return d; }
export function sfArranque() { const d = new Moto(); return d.cil(F.negro, 3.6, 11, [0, 0, -11], 'z', 32).cil(F.fundicionClara, 3.7, 5, [0, 0, -18.4], 'z', 28).suave(F.fundicionClara, [11, 7, 1.4], [0, 0.6, -17.4], 1).cil(F.negro, 2.3, 7, [0, 5.6, -12], 'z', 24).cil(F.cobre, 0.5, 1.6, [0.9, 6.2, -8], 'z', 12).cil(F.cobre, 0.5, 1.6, [-0.9, 5, -8], 'z', 12).engrane(F.aceroPulido, 9, 1.4, -22, -20.4, [0, 0], 0.5, { alto: 0.5 }).cil(F.oscuroMetal, 3.2, 0.6, [0, 0, -5.4], 'z', 24); }
export function sfBancoMotor() { // soporte de taller: el piso queda en y = -34
  const d = new Moto(); lados((s) => { d.caja(F.rojo, [3.6, 24, 3.6], [s * 15, -22, 0]).caja(F.rojo, [4, 3.6, 50], [s * 15, -32.2, 0]).caja(F.rojo, [6, 1.6, 8], [s * 13.6, -9.6, 0]); lados((k) => d.cil(F.negroMate, 2, 2, [s * 15, -32, k * 24], 'x', 20)); }); return d.caja(F.rojo, [30, 3.6, 3.6], [0, -30.6, 0]);
}
