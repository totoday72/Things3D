// Caja manual de 6 velocidades y embrague del Rio, en el marco kMotor: el eje de entrada es el del cigueñal
// y la caja crece hacia -z. El eje de salida y el diferencial van detras y mas abajo.
import * as THREE from 'three';
import { contorno, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { K, Moto, lados, redonda } from './medidas.js';

const COLOR = K.fundicionClara;
const SAL = [-7.2, -2.6], DIFK = [-18, -10];
const CAMPANA = [[14.8, 6], [9, 13.6], [-4, 14.8], [-12, 10.4], [-24, 1.8], [-30, -5], [-30, -15], [-23, -22], [-13, -22], [-5, -14.8], [6, -14], [13.6, -8]];
const CAJA = [[9, 5], [4.6, 9.8], [-6, 10.2], [-14, 5.6], [-24, 1.4], [-29.6, -5], [-29.4, -15], [-23, -21.6], [-13.6, -21.4], [-7, -12], [4, -10.6], [9.4, -7]];
const chico = (pts, k, [cx, cy]) => pts.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k]);
const agujero = (pts, r) => new THREE.Path(contorno(pts, r).getPoints(6).reverse());

// ---------- Carcasas ----------
export function krCampana() {
  const d = new Moto(), a = contorno(CAMPANA, 5); a.holes.push(agujero(chico(CAMPANA, 0.93, [-7, -4]), 5)); d.extr(COLOR, a, -30.4, -19.5, 0.2);
  const b = contorno(CAMPANA, 5); b.holes.push(hueco(4.4), hueco(3.4, ...SAL), hueco(4.6, ...DIFK)); d.extr(COLOR, b, -31.4, -30.4, 0.2);
  d.buje(COLOR, 5.8, 4.6, -30.4, -25.4, DIFK).buje(COLOR, 5, 4.4, -30.6, -28.8);
  for (const p of chico(CAMPANA, 0.985, [-7, -4])) d.cil(COLOR, 1.2, 3, [...p, -21], 'z', 14).cil(K.negroMate, 0.5, 0.1, [...p, -19.46], 'z', 10);
  for (let i = 0; i < 7; i++) d.en([0, 0, 0], [0, 0, i * 28 - 50], (q) => q.caja(COLOR, [0.7, 0.6, 9], [14.6, 0, -25]));
  return Object.assign(d, { cajas: [[-7, -4, -30, 40, 34, 2]] });
}
const TAPA = CAJA.filter(([x, y]) => x > -15 && y > -12).concat([[-15, -9]]).sort(([a, b], [c, e]) => Math.atan2(b + 1, a + 4) - Math.atan2(e + 1, c + 4));
export function krCajaMt() { // ancha donde va el diferencial y mas angosta sobre los engranes
  const d = new Moto(), dentro = (p, q) => agujero(chico(p, 0.93, q), 4.2), C1 = [-8, -4], C2 = [-4, -1];
  const a = contorno(CAJA, 4.4); a.holes.push(dentro(CAJA, C1)); d.extr(COLOR, a, -44.4, -31.6, 0.3);
  const b = contorno(CAJA, 4.4); b.holes.push(dentro(TAPA, C2), hueco(4.6, ...DIFK)); d.extr(COLOR, b, -45.4, -44.4, 0.2);
  const c = contorno(TAPA, 4); c.holes.push(dentro(TAPA, C2)); d.extr(COLOR, c, -51.8, -45.2, 0.2);
  const f = contorno(TAPA, 4); f.holes.push(hueco(3.8), hueco(3.8, ...SAL), hueco(1.2, -3, 7), hueco(1.2, -8.4, 6)); d.extr(COLOR, f, -53, -51.8, 0.2);
  for (const p of CAJA) d.cil(COLOR, 0.95, 1.8, [...p, -32.4], 'z', 14).perno([...p, -33.3], '-z', 0.42);
  d.buje(COLOR, 5.6, 4.6, -46.4, -45.2, DIFK); for (const y of [-2, 2]) d.caja(COLOR, [0.7, 0.7, 18], [9.2, y, -42]); for (const x of [-10, -4, 2]) d.caja(COLOR, [0.7, 0.7, 18], [x, 10 - Math.max(0, -6 - x) * 0.5, -42]);
  for (let i = 0; i < 6; i++) d.en([...DIFK, -45.4], [0, 0, i * 45 + 90], (q) => q.caja(COLOR, [4, 0.5, 0.9], [7.8, 0, -0.3]));
  return Object.assign(d, { cajas: [[-9, -4, -38, 32, 26, 13], [-4, -1, -48, 22, 18, 9]] });
}
export function krTapaMt() { const d = new Moto(), t = chico(TAPA, 0.98, [-4, -1]); d.extr(COLOR, contorno(t, 4), -57.6, -53.1, 0.9); for (const [x, y, r] of [[0, 0, 4], [...SAL, 4]]) d.torno(COLOR, [[r, -57.4], [r - 0.6, -58.2], [0, -58.2]], [x, y, 0], 'z', 32); for (const p of chico(TAPA, 0.96, [-4, -1])) d.cil(COLOR, 0.95, 4, [...p, -55.2], 'z', 14).perno([...p, -57.3], '-z', 0.42); return d; }
export function krRetenedor() { const s = contorno([[-12, -6.4], [4.4, -6], [5, 4.6], [-4, 5.4], [-12.4, 2.4]], 2.4); s.holes.push(hueco(2.4), hueco(2.4, ...SAL)); const d = new Moto().extr(K.zinc, s, -53.5, -53.05, 0.05); for (const p of [[3.4, -4.6], [-10.8, -4.6], [-4, 4]]) d.perno([...p, -53.5], '-z', 0.36); return d; }
export function krSoporteCaja() { const d = new Moto(); d.extr(K.cuadro, conHuecos(contorno([[-12, 9.4], [6, 9.4], [3, 15], [-9, 15]], 1.4), hueco(1, -6, 12.6), hueco(1, 0, 12.6)), -50, -48.8, 0.1); return d.suave(K.cuadro, [15, 1, 9], [-3, 10.6, -45.6], 0.3).perno([-8.6, 11.1, -45], '+y', 0.6).perno([2.6, 11.1, -45], '+y', 0.6); }

// ---------- Embrague ----------
export function krDiscoEmbrague() { const d = redonda(); d.buje(K.balata, 10.4, 7, -22.05, -21.7).buje(K.balata, 10.4, 7, -22.65, -22.3).buje(K.acero, 10.2, 3.6, -22.3, -22.05); for (let i = 0; i < 20; i++) for (const z of [-21.69, -22.66]) d.caja(K.negroMate, [3, 0.16, 0.02], [...polar(8.7, i * Math.PI / 10), z], [0, 0, i * 18 + 20]); d.torno(K.oscuroMetal, [[1.4, -21.4], [3.4, -21.7], [5, -21.7], [5, -22.8], [1.4, -23.6], [1.4, -21.4]], [0, 0, 0], 'z', 40).engrane(K.aceroPulido, 20, 1.5, -23.8, -21.2, [0, 0], 1.25, { alto: 0.1 }); for (let i = 0; i < 4; i++) d.en([0, 0, -22.3], [0, 0, i * 90 + 45], (q) => q.en([4.2, 0, 0], [0, 0, 0], (e) => e.resorte(K.azul, 0.6, -1.1, 1.1, 5, 0.17))); return d; }
export function krPlatoPresion() { const d = redonda(); d.torno(K.hierro, [[6.8, -22.7], [10.5, -22.7], [10.5, -23.7], [6.8, -23.7], [6.8, -22.7]], [0, 0, 0], 'z', 56); d.torno(K.cuadro, [[12.4, -21.8], [11, -21.8], [10.9, -24.4], [9.4, -26], [6.6, -26.2], [6.6, -25.9], [9.2, -25.7], [10.6, -24.2]], [0, 0, 0], 'z', 56); for (let i = 0; i < 18; i++) d.en([0, 0, 0], [0, 0, i * 20], (q) => q.piel(K.acero, [[2.8, 0.36, -27], [4.8, 0.62, -26.2], [6.8, 1, -25.4], [8.8, 1.45, -24.9]].map(([r, w, z]) => [[r, -w, z], [r, w, z], [r, w, z + 0.22], [r, -w, z + 0.22]]))); for (let i = 0; i < 6; i++) d.perno([...polar(11.6, i * Math.PI / 3 + 0.3), -21.9], '-z', 0.45); return d; }
export function krCollarin() { const d = redonda(); return d.torno(K.acero, [[1.9, -27.3], [3.3, -27.3], [3.5, -28.3], [3.5, -29.3], [1.9, -29.3], [1.9, -27.3]], [0, 0, 0], 'z', 40).buje(K.plastico, 2.6, 1.9, -30.4, -29.3).caja(K.plastico, [6.6, 1.2, 0.8], [0, 0, -29.7]); }
export function krHorquillaEmb() { const d = new Moto(), s = new THREE.Shape(); s.absarc(0, 0, 4.2, rad(205), rad(-25), true); s.lineTo(...polar(2.9, rad(-25))); s.absarc(0, 0, 2.9, rad(-25), rad(205), false); s.closePath(); d.extr(K.zinc, s, -29.9, -29.5, 0.08, 26); return d.piel(K.zinc, [[3.4, 1.9, -29.7], [9, 1.5, -28.8], [14, 1.1, -28.2], [19.4, 1, -28]].map(([y, w, z]) => [[-w, y, z], [w, y, z], [w, y, z - 0.5], [-w, y, z - 0.5]])).cil(K.oscuroMetal, 0.7, 0.4, [0, 18.4, -28.5], 'z', 16); }

// ---------- Ejes y engranes (posicion: extremo del lado del motor) ----------
const dientes = (d, n, r, l, ri) => { const k = 5; for (let i = 0; i < k; i++) d.en([0, 0, -l * (i + 1) / k], [0, 0, i * 360 / n / k * 1.4], (q) => q.engrane(K.acero, n, r, 0, l / k + 0.01, [0, 0], ri, { alto: 0.36 })); return d; };
export function krEjeEntrada(r1 = 1.66, n2 = 21, r2 = 2.59) { // primera, segunda y reversa van talladas en el eje
  const d = new Moto(); d.cil(K.aceroPulido, 0.9, 1.6, [0, 0, -20.6], 'z', 20).engrane(K.aceroPulido, 20, 1.3, -26, -21.4, [0, 0], 0.5, { alto: 0.14 }).cil(K.aceroPulido, 1.2, 6, [0, 0, -29], 'z', 24).cil(K.aceroPulido, 1.45, 22, [0, 0, -43], 'z', 28).cil(K.aceroPulido, 1.1, 3, [0, 0, -55.2], 'z', 24);
  d.en([0, 0, -34.4], [0, 0, 0], (q) => dientes(q, 13, r1, 1.5, 1.2)).en([0, 0, -36.4], [0, 0, 0], (q) => q.engrane(K.acero, 13, 1.62, -1.2, 0, [0, 0], 1.2, { alto: 0.36 })).en([0, 0, -38.4], [0, 0, 0], (q) => dientes(q, n2, r2, 1.5, 1.2));
  return d.engrane(K.aceroPulido, 30, 1.5, -44, -42.2, [0, 0], 1.2, { alto: 0.12 }).engrane(K.aceroPulido, 30, 1.5, -49.8, -47.8, [0, 0], 1.2, { alto: 0.12 });
}
export function krEjeSalida(n = 17, r = 2.59) { const d = new Moto(); return d.cil(K.aceroPulido, 1.5, 3, [0, 0, -30], 'z', 24).en([0, 0, -31.7], [0, 0, 0], (q) => dientes(q, n, r, 2.3, 1.5)).cil(K.aceroPulido, 1.75, 20, [0, 0, -43.6], 'z', 28).cil(K.aceroPulido, 1.2, 3, [0, 0, -55], 'z', 24).engrane(K.aceroPulido, 32, 1.8, -38, -36.2, [0, 0], 1.5, { alto: 0.12 }); }
// Engrane con su cono y sus dientes de enganche. cono: 1 hacia -z, -1 hacia +z, 0 fijo al eje.
export function krEngrane(n, r, l, ri, cono = 0) {
  const d = redonda(); dientes(d, n, r, l, Math.max(ri, r - 1.7)); if (r - 1.7 > ri) d.buje(K.acero, r - 1.6, ri, -l * 0.75, -l * 0.25).buje(K.acero, ri + 0.6, ri, -l, 0);
  if (cono) { const z = cono > 0 ? -l : 0, s = -cono, h = Math.min(r - 0.6, 3); d.engrane(K.aceroPulido, 36, h, Math.min(z, z + s * 0.35), Math.max(z, z + s * 0.35), [0, 0], ri, { alto: 0.22, recto: false }).torno(K.aceroPulido, [[ri, z + s * 0.35], [h - 0.35, z + s * 0.35], [h - 0.55, z + s * 0.8], [ri, z + s * 0.8]], [0, 0, 0], 'z', 40); }
  return d;
}
export function krCubo() { const d = redonda(), s = circulo(2.75); s.holes.push(hueco(1.5)); d.extr(K.oscuroMetal, s, -0.65, 0.65, 0.05, 36).engrane(K.oscuroMetal, 36, 2.85, -0.65, 0.65, [0, 0], 2.5, { alto: 0.2 }); return d.engrane(K.acero, 30, 1.56, -0.7, 0.7, [0, 0], 1.45, { alto: 0.1 }); }
export function krManguito() { const d = redonda(); d.torno(K.aceroPulido, [[3, -0.85], [3.8, -0.85], [3.8, -0.4], [3.45, -0.4], [3.45, 0.4], [3.8, 0.4], [3.8, 0.85], [3, 0.85], [3, -0.85]], [0, 0, 0], 'z', 52); for (let i = 0; i < 36; i++) d.caja(K.aceroPulido, [0.24, 0.2, 1.7], [...polar(2.95, i * Math.PI / 18), 0], [0, 0, i * 10]); return d; }
export function krAnilloSinc(capas = 1) { const d = redonda(); d.engrane(K.laton, 36, 2.95, -0.12, 0.12, [0, 0], 2.6, { alto: 0.2, recto: false }).torno(K.laton, [[2.45, -0.4], [2.75, -0.4], [2.75, 0.1], [2.6, 0.1], [2.45, -0.4]], [0, 0, 0], 'z', 44); if (capas > 1) d.torno(K.aceroPulido, [[2.3, -0.42], [2.42, -0.42], [2.5, 0.05], [2.38, 0.05], [2.3, -0.42]], [0, 0, 0], 'z', 44).torno(K.laton, [[2.12, -0.42], [2.26, -0.42], [2.34, 0.05], [2.2, 0.05], [2.12, -0.42]], [0, 0, 0], 'z', 44); return d; }
export function krHorquilla(alto, ancho) { // abraza el manguito y sube hasta su barra
  const d = new Moto(), s = new THREE.Shape(); s.absarc(0, 0, 4.8, rad(-12), rad(192), false); s.absarc(0, 0, 3.9, rad(192), rad(-12), true); s.closePath();
  d.extr(K.aluminio, s, -0.32, 0.32, 0.08, 28); lados((k) => d.suave(K.laton, [0.8, 1.4, 0.68], [k * 3.7, -0.5, 0], 0.1)); return d.suave(K.aluminio, [2.2, Math.max(1, alto - 4), 0.7], [ancho, (alto + 4) / 2, 0], 0.2, [0, 0, 0]).buje(K.aluminio, 1.3, 0.62, -1.4, 1.4, [ancho, alto]);
}
export const krBarraCambio = (l) => { const d = new Moto().cil(K.aceroPulido, 0.6, l, [0, 0, 0], 'z', 20); for (const z of [-1, 0, 1]) d.torno(K.oscuroMetal, [[0.61, -0.18], [0.5, 0], [0.61, 0.18]], [0, 0, l * 0.3 + z * 0.9], 'z', 20); return d; };
export function krEjeControl() { const d = new Moto(); return d.cil(K.aceroPulido, 0.75, 13, [0, 0, 0], 'y', 22).suave(K.hierro, [1.6, 2, 3.4], [0, -3.6, -1.4], 0.3).suave(K.hierro, [1.2, 1.4, 2.4], [0, -5, 1], 0.3).torno(COLOR, [[0.8, 1], [3.4, 1], [3.4, 2.2], [1.7, 2.6], [1.5, 4.4], [0.8, 4.4]], [0, 0, 0], 'y', 32).perno([2.5, 2.2, 0], '+y', 0.36).perno([-2.5, 2.2, 0], '+y', 0.36); }
export function krPalancaSelector() { const d = new Moto(); return d.piel(K.zinc, [[0, 1.3], [4, 0.9], [7.4, 1.1]].map(([z, w]) => [[-w, 0, z], [w, 0, z], [w, 0.6, z], [-w, 0.6, z]])).cil(K.zinc, 1.4, 0.8, [0, 0.3, 0], 'y', 22).cil(K.aceroPulido, 0.5, 2, [0, 1.4, 6.8], 'y', 16).suave(K.zinc, [6, 0.6, 1.8], [-3, 2, 0], 0.2).cil(K.aceroPulido, 0.5, 2, [-5.4, 3, 0], 'y', 16).suave(K.hierro, [5, 1.8, 2.4], [3.2, 0.4, 0], 0.6); }
export function krCorona(n = 69, r = 10.5) { const d = redonda(); dientes(d, n, r, 2.2, 8.6); d.extr(K.acero, conHuecos(circulo(8.8), hueco(5.4), ...[0, 1, 2, 3, 4, 5, 6, 7].map((i) => hueco(0.42, ...polar(6.5, i * Math.PI / 4)))), -1.6, -0.6, 0, 44); for (let i = 0; i < 8; i++) d.perno([...polar(6.5, i * Math.PI / 4), -0.6], '+z', 0.45); return d; }
export const krAmortSemieje = () => { const d = redonda(); return d.torno(K.hule, [[1.35, -4], [2, -4], [2.4, -2.6], [3.4, -2.2], [3.4, 2.2], [2.4, 2.6], [2, 4], [1.35, 4]], [0, 0, 0], 'z', 36).aro(K.acero, 2.05, 0.14, [0, 0, -3.6], 'z', 28).aro(K.acero, 2.05, 0.14, [0, 0, 3.6], 'z', 28); };
