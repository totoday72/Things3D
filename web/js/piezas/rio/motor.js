// Motor Gamma 1.6 GDI (G4FD): cuatro cilindros en linea de 77 x 85.44 mm, 16 valvulas, dos arboles de
// levas con variador y cadena. Va atravesado. Marco kCil: origen en el centro del cigueñal, y a lo largo
// de los cilindros, z a lo largo del cigueñal. Cadena y correa en +z, caja en -z, admision hacia +x (el frente).
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { lazo, cinta } from './../santafe/motor.js';
import { K, Moto, DECK, lados, redonda } from './medidas.js';

const PASO = 8.4, R = 3.85, C = 4.272, L = 13.6;       // distancia entre cilindros, radio, media carrera y biela
const CIL = [12.6, 4.2, -4.2, -12.6];                  // el cilindro 1 va del lado de la cadena
const APOYOS = [16.8, 8.4, 0, -8.4, -16.8];
const COLOR = K.fundicionClara;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const camino = (forma, q = 6) => new THREE.Path(forma.getPoints(q).reverse());

// Las opciones de estas funciones (radio, media carrera, leva...) son para el motor 1.4 del Rio hatchback.
// ---------- Bloque y cigueñal ----------
export function krBloque(r = R, corto = false) { // corto: termina en el centro del cigueñal y sigue en un bastidor
  const d = new Moto(), p = corto ? [[-7.4, DECK], [7.4, DECK], [7.4, 7], [9, 1.6], [9, 0], ...tira(16, (t) => polar(2.62, Math.PI * t)), [-9, 0], [-9, 1.6], [-7.4, 7]] : [[-7.4, DECK], [7.4, DECK], [7.4, 7], [9, 1], [9.4, -6], [-9.4, -6], [-9, 1], [-7.4, 7]];
  for (const z of APOYOS) { const s = contorno(p, corto ? 0.1 : 1); if (!corto) s.holes.push(hueco(2.62)); const w = Math.abs(z) > 16 ? 1.3 : 0.85; d.extr(COLOR, s, z - w, z + w, 0.15); }
  const cara = conHuecos(rect(14.8, 37.4, 1.2), ...CIL.map((z) => hueco(r + 0.3, 0, -z)), ...[-1, 1].flatMap((s) => APOYOS.map((z) => hueco(0.55, s * 6, -z))), ...[-1, 1].flatMap((s) => CIL.map((z) => hueco(0.7, s * 5.2, -z))));
  d.placa(COLOR, cara, DECK - 2.4, DECK, 0.1, 30);
  for (const z of CIL) d.en([0, 0, z], [0, 0, 0], (c) => c.buje(K.hierro, r + 0.32, r, 6.6, DECK, [0, 0], 'y').buje(COLOR, r + 0.9, r + 0.3, 6.6, DECK - 2.2, [0, 0], 'y'));
  lados((s) => {
    d.caja(COLOR, [0.9, 12, 37], [s * 7, DECK - 7.6, 0]).caja(COLOR, [0.9, corto ? 7.4 : 8.4, 37], [s * (corto ? 8.05 : 8.6), corto ? 3.6 : 2.6, 0], [0, 0, s * (corto ? 13 : -14)]); if (!corto) d.caja(COLOR, [0.9, 6, 37], [s * 9, -3, 0]);
    for (let i = 0; i < 6; i++) d.caja(COLOR, [0.8, 10, 0.7], [s * 7.7, DECK - 8, -15.6 + i * 6.2]);
    for (const y of [3, 9]) d.caja(COLOR, [0.8, 0.7, 36], [s * (y > 5 ? 7.6 : 8.8), y, 0]);
    for (const y of corto ? [12] : [-4, 12]) d.cil(COLOR, 1.3, 2.4, [s * 9.4, y, -18], 'z', 16).cil(K.negroMate, 0.55, 0.1, [s * 9.4, y, -19.25], 'z', 12);
  });
  d.cil(COLOR, 3.6, 3, [9, 1, -9], 'x', 28);           // asiento del filtro de aceite
  return Object.assign(d, { cajas: [corto ? [0, 10, 0, 15, 20, 37] : [0, 7, 0, 15, 26, 37]] });
}
export function krTapaApoyo() { const s = new THREE.Shape(), d = new Moto(); s.moveTo(-5.4, 0); s.lineTo(-2.65, 0); s.absarc(0, 0, 2.65, Math.PI, 0, false); s.lineTo(5.4, 0); s.lineTo(5.4, -3.6); s.lineTo(3.4, -4.7); s.lineTo(-3.4, -4.7); s.lineTo(-5.4, -3.6); s.closePath(); d.extr(K.hierro, s, -0.85, 0.85, 0.12, 24); lados((k) => d.perno([k * 4, -4.1, 0], '-y', 0.65)); return d; }
const MUNON = [90, 270, 270, 90].map((a) => a - 40);    // cilindros 1 y 4 juntos, 2 y 3 a media vuelta
export function krCiguenal(c = C) {
  const d = new Moto();
  for (const z of APOYOS) d.cil(K.aceroPulido, 2.4, Math.abs(z) > 16 ? 3 : 1.9, [0, 0, z], 'z', 36);
  CIL.forEach((z, i) => {
    const a = rad(MUNON[i]); d.cil(K.aceroPulido, 2.1, 2.1, [...polar(c, a), z], 'z', 32);
    lados((k) => { const s = contorno([polar(5.6, a + 2.3), polar(6.2, a + 2.75), polar(6.4, a + Math.PI), polar(6.2, a - 2.75), polar(5.6, a - 2.3), polar(6.4, a - 0.4), polar(6.4, a + 0.4)], 1.6); d.extr(K.hierro, s, z + k * 1.95 - 0.78, z + k * 1.95 + 0.78, 0.14, 16); });
  });
  d.cil(K.aceroPulido, 1.5, 7.4, [0, 0, 21.8], 'z', 28).cil(K.aceroPulido, 1.3, 3, [0, 0, 26.6], 'z', 24).caja(K.aceroPulido, [0.4, 0.5, 7], [0, 1.5, 22]);
  d.cil(K.aceroPulido, 4, 1.3, [0, 0, -18.7], 'z', 36);
  for (let i = 0; i < 6; i++) d.cil(K.negroMate, 0.45, 0.1, [...polar(2.9, i * Math.PI / 3), -19.36], 'z', 12);
  return d;
}
export function krRuedaSensor() { const d = redonda(); d.engrane(K.oscuroMetal, 58, 5.3, -17.98, -17.76, [0, 0], 2.7, { alto: 0.36 }); for (let i = 0; i < 4; i++) d.perno([...polar(3.5, i * Math.PI / 2 + 0.6), -17.98], '-z', 0.28); return d; }
export function krBiela() { // pie en el origen y cabeza a L hacia abajo
  const d = new Moto();
  d.extr(K.hierro, contorno([[-1.4, -L + 2], [1.4, -L + 2], [0.85, -0.9], [-0.85, -0.9]], 0.3), -0.22, 0.22);
  lados((s) => d.extr(K.hierro, contorno([[s * 1.4, -L + 2], [s * 0.95, -L + 2], [s * 0.5, -0.9], [s * 0.85, -0.9]], 0.1), -0.55, 0.55));
  d.buje(K.hierro, 1.45, 0.92, -0.95, 0.95).buje(K.laton, 0.93, 0.88, -0.95, 0.95);
  const s = new THREE.Shape(); s.absarc(0, -L, 2.8, 0, Math.PI, false); s.absarc(0, -L, 2.3, Math.PI, 0, true); s.closePath();
  d.extr(K.hierro, s, -0.95, 0.95, 0.1, 28); lados((k) => d.caja(K.hierro, [1, 1.4, 1.6], [k * 2.75, -L + 0.7, 0])); return d;
}
export function krTapaBiela() { const d = new Moto(), s = new THREE.Shape(); s.absarc(0, -L, 2.8, Math.PI, Math.PI * 2, false); s.absarc(0, -L, 2.3, Math.PI * 2, Math.PI, true); s.closePath(); d.extr(K.hierro, s, -0.95, 0.95, 0.1, 28); lados((k) => d.caja(K.hierro, [1, 1.2, 1.6], [k * 2.75, -L - 0.65, 0]).perno([k * 2.75, -L - 1.25, 0], '-y', 0.42)); return d; }
const H = 2.73;                                // altura de la corona sobre el pasador
export function krPiston(radio = R, plano = false) { // plano: sin la cavidad de la inyeccion directa, con dos rebajes
  const d = redonda(), r = radio - 0.02;
  d.torno(K.aluminio, [[3.2, -2.1], [r, -2.1], [r, H - 1.7], [r - 0.28, H - 1.7], [r - 0.28, H - 1.45], [r, H - 1.45], [r, H - 1.1], [r - 0.28, H - 1.1], [r - 0.28, H - 0.95], [r, H - 0.95], [r, H - 0.58], [r - 0.28, H - 0.58], [r - 0.28, H - 0.43], [r, H - 0.43], [r - 0.08, H], ...(plano ? [[0, H]] : [[2.5, H], [2, H - 0.35], [0, H - 0.4]])], [0, 0, 0], 'y', 64);
  if (plano) for (const x of [-1.7, 1.7]) for (const z of [-1.7, 1.7]) d.cil(K.oscuroMetal, 1.15, 0.02, [x, H + 0.01, z], 'y', 28);
  d.torno(K.aluminio, [[3.2, -2.1], [3.2, 1.4], [0, 1.6]], [0, 0, 0], 'y', 40);
  lados((s) => d.buje(K.aluminio, 1.45, 0.9, s > 0 ? 1.2 : -3.3, s > 0 ? 3.3 : -1.2)); return d;
}
export function krAnillos(r = R) { const d = redonda(), aro = (y, g, m) => { const s = new THREE.Shape(); s.absarc(0, 0, r, rad(3), rad(357), false); s.absarc(0, 0, r - 0.28, rad(357), rad(3), true); s.closePath(); d.placa(m, s, y, y + g, 0, 48); }; aro(H - 0.57, 0.12, K.cromo); aro(H - 1.09, 0.12, K.oscuroMetal); aro(H - 1.69, 0.05, K.acero); aro(H - 1.62, 0.1, K.oscuroMetal); aro(H - 1.5, 0.05, K.acero); return d; }
export const krSeguroPasador = () => { const s = new THREE.Shape(); s.absarc(0, 0, 0.92, rad(20), rad(340), false); s.absarc(0, 0, 0.78, rad(340), rad(20), true); s.closePath(); return new Moto().extr(K.acero, s, -0.06, 0.06, 0, 30); };
export function krJuntaMultiple(xs, w, h, cual) { // junta de admision (4 ovalos) o de escape (4 ventanas)
  const f = rect(h, 34, 0.8); f.holes.push(...CIL.map((z) => camino(rect(xs, w, xs * 0.45, 0, -z)))); const m = cual ? K.acero : K.junta;
  const d = new Moto(); for (const z of [-16.4, 16.4, 0]) f.holes.push(hueco(0.4, h * 0.32, -z)); return d.en([0, 0, 0], [0, 0, 90], (q) => q.placa(m, f, -0.07, 0.07));
}

// ---------- Lubricacion ----------
const FRENTE = [[-9.4, -7], [9.4, -7], [9.6, 1], [15, 5], [15.4, 14], [8.4, 18], [8.8, DECK], [9.4, DECK + 9], [7.6, DECK + 13.4], [-7.6, DECK + 13.4], [-9.4, DECK + 9], [-8.6, DECK], [-8, 8], [-9.6, 1]];
export function krTapaDistribucion() { // tapa de aluminio de la cadena, con la bomba de aceite integrada
  const d = new Moto(), dentro = FRENTE.map(([x, y]) => [x * 0.92, y < 0 ? y + 0.7 : y > 30 ? y - 0.7 : y]), borde = contorno(FRENTE, 2.2); borde.holes.push(camino(contorno(dentro, 1.8), 6));
  d.extr(COLOR, borde, 19, 23.6, 0.1); const t = contorno(FRENTE, 2.2); t.holes.push(hueco(2.1)); d.extr(COLOR, t, 23.4, 24.2, 0.25);
  d.buje(COLOR, 4.6, 2.1, 24, 24.8); for (const x of [-4, 4]) d.torno(COLOR, [[4.2, 24.1], [4, 24.9], [0, 24.9]], [x, DECK + 8.7, 0], 'z', 36);
  for (const y of [8, 12.6, 17]) d.caja(COLOR, [13, 0.6, 0.5], [-0.4, y, 24.4]);
  for (const p of [[-8.8, -6], [8.8, -6], [-8.6, 0.4], [-7.4, 8], [-7.8, 16], [-8.6, 28], [8.6, 28], [7.8, 19], [14.2, 13], [14, 6], [-6.8, 33.2], [6.8, 33.2], [0, 33.4]]) d.cil(COLOR, 0.85, 4.8, [...p, 21.6], 'z', 14).perno([...p, 24.1], '+z', 0.42);
  return d;
}
export function krRotor(ext) { const d = redonda(), s = new THREE.Shape(), n = ext ? 9 : 8, r = ext ? 3.4 : 3.1; for (let i = 0; i <= 120; i++) { const a = i / 120 * Math.PI * 2, q = polar(r + 0.28 * Math.cos(a * n), a); if (i) s.lineTo(...q); else s.moveTo(...q); } if (!ext) { s.holes.push(hueco(1.6)); return d.extr(K.hierro, s, 22.3, 23.2, 0, 24); } const c = circulo(3.95); c.holes.push(new THREE.Path(s.getPoints().reverse())); return d.extr(K.hierro, c, 22.3, 23.2, 0, 40); }
export function krCarterAlto() { const d = new Moto(), m = (w, z0, z1, r) => contorno([[-w, z0], [w, z0], [w, z1], [-w, z1]], r), a = m(10, -23.6, 19, 1.4), b = m(9.6, -19.2, 19, 1.4); a.holes.push(camino(m(8.6, -17.8, 17.8, 1.2))); b.holes.push(camino(m(8.8, -18, 17.8, 1.2))); d.placa(COLOR, a, -7.2, -6.1, 0.1).placa(COLOR, b, -10.6, -7.2, 0.1); for (const z of [-15, -9, -3, 3, 9, 15]) lados((s) => d.caja(COLOR, [0.6, 3.4, 0.6], [s * 9.8, -8.8, z])); return d; }
export function krCarterBajo() { const d = new Moto(), c = (y, w, a, b, r = 2) => contorno([[-w, -b], [w, -b], [w, -a], [-w, -a]], r).getPoints(6).map((p) => [p.x, y, -p.y]); d.piel(K.chasis, [c(-10.7, 9.8, -19, 18.8), c(-11, 9.8, -19, 18.8), c(-11.1, 8.4, -17.4, 17.2), c(-14, 7.8, -16.4, 15), c(-17.4, 7, -15, 8), c(-18, 6.2, -14, 7)]); for (const z of [-15, -7.5, 0, 7.5, 15]) lados((s) => d.perno([s * 9.2, -11, z], '-y', 0.36)); return d; }
export function krColador() { return new Moto().suave(K.plastico, [6.6, 1.3, 7], [0, -16.6, -6], 0.5).suave(K.acero, [5.4, 0.3, 5.6], [0, -17.3, -6], 0.1).tubo(K.acero, [[0, -16, -4], [0.6, -12, 4], [2, -8.6, 14], [2.6, -5.4, 18.6]], 0.85, 30, 14).suave(K.acero, [3.8, 3, 0.5], [2.6, -5.2, 18.7], 0.2); }
export function krFiltroAceite() { const d = redonda(); d.torno(K.negroBrillante, [[0, 7.4], [2.8, 7.4], [3.6, 6.6], [3.6, 0.6], [3.3, 0], [0, 0]].reverse(), [0, 0, 0], 'x', 40); for (let i = 0; i < 12; i++) d.caja(K.negroBrillante, [1.6, 0.3, 0.6], [6.2, ...polar(3.4, i * Math.PI / 6)], [i * 30, 0, 0]); return d.aro(K.hule, 2.9, 0.28, [0, 0, 0], 'x', 32); }
export const krVarillaAceite = () => new Moto().tubo(K.acero, [[9.8, -5, 6], [12.6, 6, 9], [13.4, 18, 10], [12, 30, 10]], 0.42, 40, 10).suave(K.amarillo, [1.4, 2, 1.4], [11.9, 31, 10], 0.4).aro(K.amarillo, 1, 0.26, [11.8, 32.6, 10], 'z', 24);

// ---------- Culata ----------
const H0 = DECK + 0.1, LX = 4, LY = DECK + 8.7;          // cara de la culata y centro de los arboles de levas
const TAPAS = [...CIL, 17.4];                          // apoyos de los arboles de levas
export function krJuntaCulata(r = R) { const s = conHuecos(rect(14.8, 37.2, 1), ...CIL.map((z) => hueco(r + 0.1, 0, -z)), ...[-1, 1].flatMap((k) => APOYOS.map((z) => hueco(0.6, k * 6, -z)))); const d = new Moto().placa(K.acero, s, DECK, DECK + 0.08, 0, 32); for (const z of CIL) d.en([0, 0, z], [0, 0, 0], (q) => q.buje(K.oscuroMetal, r + 0.45, r + 0.1, DECK, DECK + 0.11, [0, 0], 'y')); return d; }
export function krCulata(lx = LX, directa = true) {
  const d = new Moto(), v = CIL.flatMap((z) => [-1, 1].flatMap((k) => [hueco(1.56, 1.7, -(z + k * 1.8)), hueco(1.3, -1.7, -(z + k * 1.8))]));
  d.placa(COLOR, conHuecos(rect(15, 37.6, 1.2), ...v, ...[-1, 1].flatMap((k) => APOYOS.map((z) => hueco(0.62, k * 6, -z))), ...CIL.map((z) => hueco(0.7, 0, -z))), H0, H0 + 1.4, 0.1, 18);
  const m = rect(15, 37.6, 1.2); m.holes.push(camino(rect(13.6, 36, 1))); d.placa(COLOR, m, H0 + 1.4, H0 + 9, 0.1);
  for (const z of CIL) {
    d.en([0, 0, z], [0, 0, 0], (c) => c.buje(COLOR, 1.55, 1.2, H0 + 1.2, H0 + 11.4, [0, 0], 'y'));
    d.en([7.4, H0 + 5.6, z], [0, 0, 0], (c) => c.suave(COLOR, [2, 4, 6.8], [0, 0, 0], 0.4).suave(K.negroMate, [0.1, 2.8, 5], [1.01, 0, 0], 0.02));
    if (directa) d.en([7.2, H0 + 2.2, z], [0, 0, 28], (c) => c.cil(COLOR, 1.15, 2, [0.4, 0, 0], 'x', 18));    // asiento del inyector directo
    d.en([-7.6, H0 + 3.4, z], [0, 0, 0], (c) => c.suave(COLOR, [2, 4, 6.4], [0, 0, 0], 0.4).suave(K.negroMate, [0.1, 2.6, 4.2], [-1.01, 0, 0], 0.02));
  }
  for (const x of [-lx, lx]) for (const z of TAPAS) { const s = contorno([[x - 1.9, H0 + 5.6], [x + 1.9, H0 + 5.6], [x + 1.9, LY], [x + 1.2, LY], [x, LY - 1.2], [x - 1.2, LY], [x - 1.9, LY]], 0.3); d.extr(COLOR, s, z - 0.7, z + 0.7); }
  return Object.assign(d, { cajas: [[0, H0 + 3, 0, 14, 6, 37]] });
}
export function krPernoCulata() { return new Moto().cil(K.oscuroMetal, 0.48, 10.5, [0, 0, 0], 'y', 16).cil(K.oscuroMetal, 0.8, 0.9, [0, 5.7, 0], 'y', 12).cil(K.negroMate, 0.4, 0.06, [0, 6.17, 0], 'y', 6); }
export function krArbolLevas(esc, lx = LX, bomba = !esc) {
  const d = new Moto(), base = esc ? 215 : 100;
  d.cil(K.hierro, 1.05, 36, [0, 0, 0], 'z', 28); for (const z of TAPAS) d.cil(K.aceroPulido, 1.2, 1.7, [0, 0, z], 'z', 28);
  CIL.forEach((z, i) => lados((k) => { const a = rad(base + [0, 90, 270, 180][i]), s = new THREE.Shape(); s.absarc(0, 0, 1.45, a + rad(85), a - rad(85) + Math.PI * 2, false); s.absarc(...polar(1, a), 0.9, a - rad(62), a + rad(62), false); s.closePath(); d.extr(K.aceroPulido, s, z + k * 1.8 - 0.55, z + k * 1.8 + 0.55, 0.06, 18); }));
  if (bomba) { const s = new THREE.Shape(); for (let i = 0; i <= 80; i++) { const a = i / 80 * Math.PI * 2, q = polar(1.6 + 0.35 * Math.cos(a * 4), a); if (i) s.lineTo(...q); else s.moveTo(...q); } d.extr(K.aceroPulido, s, -17.6, -16.2, 0.06, 20); } // leva de la bomba de alta presion
  d.engrane(K.oscuroMetal, 4, 1.6, esc ? -17.4 : -18.4, esc ? -16.9 : -17.9, [0, 0], 0.4, { alto: 0.8 }).cil(K.aceroPulido, 1.15, 2.6, [0, 0, 19.2], 'z', 24);
  return new Moto().unir(d, new THREE.Matrix4().makeTranslation(esc ? -lx : lx, LY, 0));
}
export function krPuenteLevas(doble, lx = LX) { // tapa de apoyo: una por arbol, y una doble al frente
  const d = new Moto(), uno = (x) => { const s = new THREE.Shape(); s.moveTo(x - 2.2, 0); s.lineTo(x - 1.24, 0); s.absarc(x, 0, 1.24, Math.PI, 0, true); s.lineTo(x + 2.2, 0); s.lineTo(x + 2.2, 0.9); s.lineTo(x + 1.1, 1.8); s.lineTo(x - 1.1, 1.8); s.lineTo(x - 2.2, 0.9); s.closePath(); d.extr(COLOR, s, -0.7, 0.7, 0.08); lados((k) => d.perno([x + k * 1.75, 0.9, 0], '+y', 0.32)); };
  if (!doble) { uno(0); return d; } uno(-lx); uno(lx); return d.caja(COLOR, [4, 0.8, 1.3], [0, 0.4, 0]);
}
export function krTapaValvulas() {
  const d = new Moto(), y = H0 + 9.1, c = (h, w, l, r) => rect(w, l, r).getPoints(8).map((p) => [p.x, y + h, -p.y - 0.4]);
  d.piel(K.tapaV, [c(0, 15.4, 38, 1.4), c(0.8, 15.4, 38, 1.4), c(0.81, 14.4, 37, 1.6), c(2.8, 13.8, 36.4, 2), c(3.6, 12, 34.6, 2.4)]);
  for (const z of CIL) d.torno(K.tapaV, [[2.2, 0], [2, 0.8], [1.3, 0.8]], [0, y + 3.4, z], 'y', 32).cil(K.negroMate, 1.25, 0.1, [0, y + 4.1, z], 'y', 24);
  for (const z of [-17, -8.4, 0, 8.4, 16.4]) lados((s) => d.perno([s * 7.3, y + 0.8, z], '+y', 0.36));
  for (const x of [-4, 4]) d.suave(K.tapaV, [0.6, 0.4, 28], [x, y + 3.7, 0], 0.15); return d;
}
export function krJuntaTapa() { const s = rect(15.2, 37.8, 1.4); s.holes.push(camino(rect(14.2, 36.8, 1.1), 8)); const d = new Moto().placa(K.hule, s, H0 + 8.9, H0 + 9.12); for (const z of CIL) d.aro(K.hule, 1.7, 0.18, [0, H0 + 11.4, z], 'y', 28); return d; }
export const krBobina = () => new Moto().cil(K.negroMate, 1, 8.4, [0, -3.4, 0], 'y', 20).suave(K.negro, [6.6, 1.9, 3], [1, 1.8, 0], 0.6).suave(K.negro, [2.6, 1.6, 2], [4.4, 1.6, 0], 0.3).perno([-1.9, 2.8, 0], '+y', 0.36);

// ---------- Cadena ----------
const VAR = 3.75;                              // radio de los piñones de los variadores (36 dientes)
export const krPinonCiguenal = () => redonda().engrane(K.hierro, 18, 1.95, 20.7, 21.4, [0, 0], 1.5, { alto: 0.4 }).buje(K.hierro, 2.3, 1.5, 19.6, 20.6);
export function krVariador(esc, lx = LX, r = VAR) { // piñon con el variador de fase hidraulico
  const d = redonda(), x = esc ? -lx : lx; return new Moto().unir(d.engrane(K.hierro, 36, r, 20.7, 21.4, [0, 0], 1.2, { alto: 0.4 }).torno(K.oscuroMetal, [[1, 21.4], [3.3, 21.4], [3.3, 23], [1, 23]], [0, 0, 0], 'z', 40).perno([0, 0, 23], '+z', 0.9).torno(K.acero, [[1.6, 23.02], [2.9, 23.02], [2.9, 23.1], [1.6, 23.1]], [0, 0, 0], 'z', 32), new THREE.Matrix4().makeTranslation(x, LY, 0));
}
const RUTA = (lx, r) => lazo([[0, 0, 1.95, 1], [lx, LY, r, 1], [-lx, LY, r, 1]]);
export const krCadena = (lx = LX, r = VAR) => new Moto().cadena(K.acero, RUTA(lx, r), 110, 21.05, 0.6, 0.62, 0.22);
export const krGuiaCadena = (tensor) => { const s = tensor ? -1 : 1, d = new Moto(), p = tira(20, (t) => { const y = 3 + 23 * t; return [s * (2.6 + 5.6 * t - (tensor ? 1 : 0.55) * Math.sin(Math.PI * t) + 0.25), y]; }); return cinta(d, K.beige, [...p, ...[...p].reverse().map(([x, y]) => [x + s * 0.5, y])], 20.4, 21.7, 0.05).piel(K.aluminio, p.map(([x, y]) => [[x + s * 0.5, y, 20.6], [x + s * 1.3, y, 20.6], [x + s * 1.3, y, 21.5], [x + s * 0.5, y, 21.5]])).perno([s * (tensor ? 9.2 : 9.1), 25.6, 21.5], '+z', 0.5); };
export const krTensorCadena = () => new Moto().suave(COLOR, [2.4, 4.2, 1.9], [-6.9, 6.8, 20.6], 0.4).cil(K.aceroPulido, 0.55, 1.6, [-5.3, 7, 21], 'x', 18).perno([-6.9, 8.2, 21.5], '+z', 0.4).perno([-6.9, 5.4, 21.5], '+z', 0.4);
export const krValvulaAceite = () => new Moto().cil(K.aceroPulido, 0.7, 4, [0, -2, 0], 'y', 20).aro(K.negroMate, 0.72, 0.1, [0, -1, 0], 'y', 20).aro(K.negroMate, 0.72, 0.1, [0, -2.6, 0], 'y', 20).cil(K.negro, 1.4, 2.6, [0, 1.4, 0], 'y', 24).suave(K.negro, [2.6, 1.4, 1.6], [1.6, 2, 0], 0.3).caja(K.zinc, [0.3, 0.3, 3], [0, 0.1, 1.4]);

// ---------- Accesorios y agua ----------
const ACC_K = { bomba: [10.4, 10.8, 4.8], alternador: [21.5, 16.5, 3], aire: [18.5, -4.5, 5.6], tensor: [16.8, 6.6, 3.2] };
export function krBombaAgua() { const d = redonda(); return d.torno(COLOR, [[0, 13], [4.4, 13], [4.8, 14], [4.8, 18], [3, 20], [2.2, 24.4], [0, 24.4]], [0, 0, 0], 'z', 40).cil(K.hierro, 3.4, 0.4, [0, 0, 12.6], 'z', 30).cil(K.aceroPulido, 0.8, 2, [0, 0, 25.2], 'z', 18); }
export function krCorrea() { const v = ([x, y, r], s = 1) => [x, y, r + (s < 0 ? 0.45 : 0), s], A = ACC_K; return cinta(new Moto(), K.hule, lazo([[0, 0, 7.6, 1], v(A.aire), v(A.tensor, -1), v(A.alternador), v(A.bomba)]), 25.4, 28.4, 0.42); }

// ---------- Admision y combustible ----------
const PA = [8.45, H0 + 5.6];                   // cara de la admision
export function krMultipleAdmision() { // plastico: cuatro conductos curvos y una camara al frente
  const d = new Moto(), n = K.plastico; d.suave(n, [1, 5, 34], [PA[0] + 0.6, PA[1], 0], 0.4);
  for (const z of CIL) d.tubo(n, [[PA[0] + 0.4, PA[1], z], [13, PA[1] + 3.6, z], [18.4, PA[1] + 2.6, z * 0.98], [20.8, PA[1] - 4, z * 0.94], [18.6, PA[1] - 10, z * 0.9]], 2.1, 30, 16);
  const an = (z, r) => Array.from({ length: 24 }, (_, i) => { const a = i / 24 * Math.PI * 2; return [15.4 + Math.cos(a) * r, PA[1] - 9 + Math.sin(a) * r * 0.9, z]; });
  d.piel(n, [an(-17.4, 2.8), an(-16.8, 4), an(-15.4, 4.5), an(15, 4.5), an(16.4, 3.8), an(17, 2.6)]);
  for (let i = 0; i < 7; i++) d.aro(n, 4.4, 0.24, [15.4, PA[1] - 9, -13.6 + i * 4.5], 'z', 28);
  return d.tubo(n, [[15.4, PA[1] - 9, -16], [15.2, PA[1] - 6, -19], [14.6, PA[1] - 1, -20.4]], 3, 18, 20).suave(n, [8, 1, 8], [14.6, PA[1] + 0.4, -20.4], 0.7);
}
export function krAcelerador() { const d = new Moto(); d.buje(K.aluminio, 3.6, 2.6, 0, 4.6, [0, 0], 'y').suave(K.aluminio, [7.8, 0.9, 7.8], [0, 0.45, 0], 0.4).cil(K.laton, 2.58, 0.14, [0, 2.6, 0], 'y', 36).cil(K.aceroPulido, 0.36, 8.4, [0, 2.6, 0], 'z', 14).suave(K.negro, [6.4, 4, 3], [0.4, 2.6, -4.8], 0.7).cil(K.negro, 1.7, 5, [-4.6, 2.4, -2], 'z', 24); for (const [x, z] of [[-3.2, -3.2], [3.2, -3.2], [-3.2, 3.2], [3.2, 3.2]]) d.perno([x, 0.9, z], '+y', 0.36); return d; }
export const krInyector = () => new Moto().en([0, 0, 0], [0, 0, -62], (q) => q.cil(K.acero, 0.36, 3, [0, -2.6, 0], 'y', 18).aro(K.blanco, 0.37, 0.08, [0, -2.8, 0], 'y', 18).cil(K.acero, 0.95, 1.6, [0, -0.6, 0], 'y', 20).cil(K.negro, 0.85, 1.8, [0, 1, 0], 'y', 20).cil(K.acero, 0.6, 1.4, [0, 2.4, 0], 'y', 18).aro(K.hule, 0.6, 0.12, [0, 2.8, 0], 'y', 20).suave(K.negro, [2, 1.2, 1.4], [1.2, 1.2, 0], 0.2));
const RI = [11.6, H0 + 4.4 - 2.4];
export function krRielInyectores() { const d = new Moto(); d.cil(K.acero, 1.05, 32, [RI[0] + 1.2, RI[1] + 2.2, 0], 'z', 24); for (const z of CIL) d.en([RI[0] + 0.6, RI[1] + 1.8, z], [0, 0, -62], (q) => q.cil(K.acero, 0.95, 1.6, [0, -0.4, 0], 'y', 20)); for (const z of [-8.4, 0, 8.4]) d.suave(K.acero, [4.4, 1, 1.6], [RI[0] - 1, RI[1] + 2, z], 0.2).perno([RI[0] - 2.4, RI[1] + 2.5, z], '+y', 0.4); return d; }
export const krBombaAlta = () => new Moto().cil(COLOR, 2.5, 2.4, [0, 0, 0], 'y', 32).cil(K.acero, 2.2, 2.6, [0, 2.4, 0], 'y', 32).tornoSuave(K.acero, [[2.2, 3.7], [1.8, 4.3], [0, 4.6]], [0, 0, 0], 'y', 32).cil(K.negro, 1.1, 2.4, [-2.6, 2, 0], 'x', 20).suave(K.negro, [1.6, 1.4, 1.6], [-3.2, 3, 0], 0.3).cil(K.acero, 0.6, 2, [2.6, 1.8, 0.8], 'x', 14).cil(K.acero, 0.5, 2.2, [0.6, 2.4, -2.6], 'z', 14).suave(COLOR, [7.4, 0.9, 2.6], [0, -1.2, 0], 0.4).perno([3, -0.7, 0], '+y', 0.42).perno([-3, -0.7, 0], '+y', 0.42);
export function krTuboAlta() { return new Moto().tubo(K.acero, [[7.4, H0 + 13.8, -15.8], [10.6, H0 + 13, -17.6], [13.8, H0 + 8, -18.4], [13.2, RI[1] + 2.2, -17.4], [12.8, RI[1] + 2.2, -16]], 0.42, 40, 10).cil(K.acero, 0.8, 1.2, [7.4, H0 + 13.8, -15.8], 'x', 6).cil(K.acero, 0.8, 1.2, [12.8, RI[1] + 2.2, -16.4], 'z', 6); }

// ---------- Escape ----------
const PE = [-8.65, H0 + 3.4];
export function krMultipleEscape() { // multiple con el catalizador en una sola pieza
  const d = new Moto(), m = K.hierro; for (const z of CIL) { d.suave(m, [0.9, 4.8, 6.6], [PE[0] - 0.5, PE[1], z], 0.4); d.tubo(m, [[PE[0], PE[1], z], [PE[0] - 3, PE[1] - 0.4, z * 0.94], [PE[0] - 5.4, PE[1] - 3, z * 0.5], [PE[0] - 5.4, PE[1] - 6.4, z * 0.2]], 1.75, 24, 16); for (const k of [-1, 1]) d.perno([PE[0] - 0.95, PE[1] + k * 1.6, z + 2.7 * k], '-x', 0.42); }
  return d.torno(m, [[2.6, -5], [4, -6.6], [5.2, -8.4], [5.2, -21], [4, -23], [2.6, -24.4], [2.6, -26]], [PE[0] - 5.4, PE[1], 0], 'y', 40).torno(m, [[2.6, -26.6], [4.6, -26.6], [4.6, -25.8], [2.6, -25.8]], [PE[0] - 5.4, PE[1], 0], 'y', 32);
}
export function krEscudo() { const d = new Moto(), c = (x, y, w, z0 = 0) => tira(16, (t) => { const a = -1.3 + 2.6 * t; return [PE[0] - 5.4 - Math.cos(a) * x, PE[1] + y, z0 + Math.sin(a) * w]; }); d.piel(K.galvanizado, [c(1.4, 3, 15), c(4.6, 1.8, 15), c(6, -4, 8.6), c(6.2, -9, 6.6), c(6.2, -19, 6.6)], { tapas: false, cerrada: false }); for (const [y, z] of [[1, -9], [1, 9], [-16, 0]]) d.perno([PE[0] - (y > 0 ? 9.4 : 11.8), PE[1] + y, z], '-x', 0.4); return d; }

// ---------- Volante, arranque y cubierta ----------
export function krVolanteMotor() { const d = redonda(); d.torno(K.hierro, [[2, -19.5], [12.6, -19.5], [12.6, -21.6], [10.6, -21.6], [10.6, -21.2], [5.4, -21.2], [5.4, -20.4], [2, -20.4], [2, -19.5]], [0, 0, 0], 'z', 64).engrane(K.acero, 127, 13.2, -20.6, -19.6, [0, 0], 12.5, { alto: 0.36 }).torno(K.aceroPulido, [[7, -21.62], [10.5, -21.62]], [0, 0, 0], 'z', 56); for (let i = 0; i < 6; i++) d.perno([...polar(2.9, i * Math.PI / 3), -20.4], '-z', 0.5); for (let i = 0; i < 6; i++) d.cil(K.zinc, 0.4, 1, [...polar(11.6, i * Math.PI / 3 + 0.3), -22], 'z', 10); return d; }
export function krPlacaAdaptadora() { const s = contorno([[-14, -6], [-10, -13], [0, -15], [10, -13], [14.4, -5], [14, 6], [8, 14], [-6, 14.4], [-13, 9]], 3); s.holes.push(hueco(9.6)); const d = new Moto().extr(K.galvanizado, s, -19.42, -19.28, 0, 24); return d.cil(K.acero, 0.6, 1.4, [-10.6, 8.6, -19.3], 'z', 14).cil(K.acero, 0.6, 1.4, [10.6, 8.6, -19.3], 'z', 14); }
export function krCubierta() { // tapa plastica con el letrero GDI
  const d = new Moto(), y0 = H0 + 14.2, c = (h, x0, x1, w) => rect(x1 - x0, w * 2, 3, (x0 + x1) / 2, 0).getPoints(8).map((p) => [p.x, y0 + h - Math.max(0, p.x - 6) * 0.2, -p.y]);
  d.piel(K.plastico, [c(-2.4, -7.6, 16.6, 16.6), c(0, -7.4, 16.4, 16.4), c(2.6, -7, 16, 16), c(3.6, -5.4, 14.4, 14.4)]).suave(K.negroPiano, [6, 0.5, 21], [4.6, y0 + 3.7, 0], 0.2);
  return d.lamina(impreso('kr-gdi', 512, 128, (g, w, h) => { g.clearRect(0, 0, w, h); texto(g, 'KIA   GDI', w / 2, h * 0.52, 84, '#26292c', { peso: 800, alinear: 'center' }); }, { transparent: true, side: THREE.DoubleSide }), rect(18, 4.5, 0.2), (z, x) => [4.6 - x, y0 + 4, -z], { canto: 0, paso: 60, dentro: [0, 0, 0] });
}
