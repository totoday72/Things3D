// Carroceria del Kia Rio hatchback 2017 (YB): costados, techo, frente, puertas, luces y defensas.
// El porton esta en porton.js. Lo que no cambio de forma se toma del sedan (rio/carroceria.js).
import * as THREE from 'three';
import { impreso } from './../taller.js';
import { contorno, hueco, conHuecos, rect } from './../moto/forma.js';
import { Y, Moto, par, lados, suave, costado, ancho, cintura, frente, nariz, NARIZ_V, TOPE_N, cola, COLA, FONDO, qDe, qX, cofre, cofreY, bordeCofre, guarda, guardaV, techo, techoW, FIN_TECHO, parabrisas, parabrisasW, tira, huecoDe, encoge, ATRAS, zC, xC, bordePorton, filo, EJE, RASGO, LARGO, NACE, TRAMOS, pisoY, asentar } from './medidas.js';

const DEL = [120, 55, 0], CEN = [0, 60, 0];
const arco = (cx, r, a0, a1, n = 14) => tira(n, (t) => { const a = (a0 + (a1 - a0) * t) * Math.PI / 180; return [cx + Math.cos(a) * r, EJE.y + Math.sin(a) * r]; });
const fino = (c, n = 60) => new THREE.CatmullRomCurve3(c.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());
// Parte los lados largos de un contorno, para que siga la curva de la superficie.
const denso = (pts, paso = 4) => pts.flatMap((p, i) => { if (i === pts.length - 1) return [p]; const q = pts[(i + 1) % pts.length], n = Math.max(1, Math.ceil(Math.hypot(q[0] - p[0], q[1] - p[1]) / paso)); return Array.from({ length: n }, (_, k) => [p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n]); });

// ---------- Monocasco ----------
export function kyPisoTras() {
  const [x0, x1, y0, y1] = TRAMOS.tras, d = new Moto(), w = 53;
  d.piel(Y.imprimado, tira(56, (i) => tira(60, (j) => { const x = x0 + (x1 - x0) * i, z = -w + 2 * w * j; return [x, pisoY('tras', x, z), z]; })), { tapas: false, cerrada: false });
  lados((s) => d.caja(Y.imprimado, [x0 - x1, 6, 6], [(x0 + x1) / 2, (y0 + y1) / 2 - 3.4, s * 47]));
  d.caja(Y.imprimado, [6, 5, 94], [-100, 41, 0]).caja(Y.imprimado, [3, 19, 142], [-58, 33.5, 0]);
  return Object.assign(d, { cajas: [[(x0 + x1) / 2, y0, 0, x0 - x1, 3, w * 2]] });
}
// Linea superior de las puertas y del costado, bajo la moldura del techo.
const LINEA = [[109.5, 90.6], [97, 98.6], [86, 105.4], [60, 119.8], [37, 129.8], [14.6, 136.2], [-20, 139.6], [-50, 139.8], [-80, 138.4], [-104, 136.4], [-128, 133.6], [-147, 130.4], [-155, 128.8]];
export const kyLateral = par(() => {           // marco de puertas: pilares A y B, y larguero del techo hasta el porton
  const d = new Moto(), a = LINEA.slice(0, -1).map(([x, y]) => { const p = costado(x, y); p[2] -= 0.4; return p; });
  const b = [parabrisas(parabrisasW(0) + 0.6, 0), ...[12, 24, 48, 70, 88].map((v) => parabrisas(parabrisasW(v) + 0.6, v)), ...[4, -30, -62, -90, -120, FIN_TECHO].map((x) => techo(x, techoW(x) + 0.6))];
  const A = fino(a, 76), B = fino(b, 76);
  // Esquina trasera: une el fin del larguero con el canto del costado, bajo el aleron.
  const alto = tira(20, (t) => { const x = FIN_TECHO + 1 - 16.4 * t, p = techo(x, techoW(FIN_TECHO) * (1 - 0.06 * t) + 0.5); return [p[0], p[1] + 0.4 * t, p[2]]; });
  const fin = filo(129.8)[0], bajo = tira(20, (t) => { const k = Math.min(1, t / 0.5), y = 130.6 - 1.6 * k + 1.2 * Math.max(0, 2 * t - 1), q = xC(-145.6 - 9.4 * k, y)[0]; return cola(t < 0.5 ? q : q + (fin - q) * (2 * t - 1), y); });
  d.entre(Y.pintura, bajo, alto, 0.6, [-140, 110, 0]);
  d.entre(Y.pintura, A, B, 0.9).entre(Y.pintura, A.map(([x, y, z]) => [x, y - 2.4, z - 4.4]), A, 0);
  const pil = (x, z0, w, dz) => (y) => { const z = z0(y); return [[x + w, y, z], [x - w, y, z], [x - w, y, z - dz], [x + w, y, z - dz]]; };
  d.piel(Y.pintura, tira(18, (t) => pil(-20.6, (y) => ancho(-20, y) - 4.4, 5.6, 5)(27 + 111 * t))).piel(Y.pintura, tira(8, (t) => pil(88, () => 74, 3, 7)(27 + 66 * t)));
  for (const [x, y] of [[-20.6, 80], [-20.6, 54], [88, 78], [88, 48]]) d.suave(Y.galvanizado, [3, 6, 1.2], [x, y, x > 0 ? 74.2 : ancho(-20, y) - 4], 0.3);
  return d;
});
export const kyEstribo = par(() => new Moto().lamina(Y.pintura, contorno([[89, 18.5], [-90, 18.5], [-85.4, 29.4], [77, 29.4], [88.6, 28.6]], 1.6), (x, y) => [x, y, ancho(x, y) - 0.9 + 0.8 * suave((25 - y) / 4)], { canto: 5, dentro: CEN }));
export const kyCostadoInt = par(() => {        // paso de rueda interior y refuerzo del pilar trasero
  const d = new Moto(), r = RASGO + 3, a = tira(26, (t) => { const g = (6 + 168 * t) * Math.PI / 180; return [EJE.tras + Math.cos(g) * r, EJE.y + Math.sin(g) * r, 80]; });
  d.entre(Y.imprimado, a.map(([x, y]) => [x, y, Math.min(80, ancho(x, y) - 3)]), a.map(([x, y]) => [x, y, 53]), 0).extr(Y.imprimado, contorno([[EJE.tras + r, 42], ...arco(EJE.tras, r, 14, 166, 16), [EJE.tras - r, 42]], 2), 52.6, 53.4);
  d.torno(Y.imprimado, [[8, 0], [7, 10], [3, 13]], [EJE.tras - 6, 66, 58], 'y', 28);
  const s = contorno([[-112, 72], [-120, 104], [-108, 130], [-146, 126], [-160, 100], [-150, 72]], 3); s.holes.push(huecoDe([[-124, 80], [-130, 98], [-146, 96], [-142, 80]], 3), huecoDe([[-124, 108], [-120, 124], [-142, 121], [-149, 106]], 3));
  return d.lamina(Y.imprimado, s, (x, y) => [x, y, ancho(x, y) - 7], { canto: 0, paso: 8, dentro: CEN });
});
export function kyPanelTras() {                // panel bajo el porton
  const f = (z, y) => [-179 + 5 * (z / 52) ** 2, y, z];
  return new Moto().lamina(Y.imprimado, contorno([[-50, 40], [50, 40], [52, 60], [46, 72], [-46, 72], [-52, 60]], 3), f, { canto: 1.5, paso: 9, dentro: ATRAS }).caja(Y.imprimado, [7, 3, 84], [-176, 71.4, 0]);
}
export const kyTravesanoTecho = (x) => { const f = (dx) => tira(14, (t) => { const p = techo(x + dx, (-1 + 2 * t) * techoW(x) * 0.96); p[1] -= 2.2; return p; }); return new Moto().entre(Y.imprimado, f(-3), f(3), 0); };
export function kyTecho() {
  const d = new Moto(), xs = [10, -10, -40, -70, -100, -128, FIN_TECHO], adelante = tira(8, (t) => { const z = -parabrisasW(100) * (1 - 2 * t); return [parabrisas(z, 100)[0] - 0.7, z]; });
  d.lamina(Y.pintura, contorno([...xs.map((x) => [x, techoW(x)]), ...[...xs].reverse().map((x) => [x, -techoW(x)]), ...adelante], 1.2), techo, { paso: 7, canto: 1.2, dentro: [-40, 90, 0] });
  lados((s) => d.tubo(Y.hule, tira(20, (t) => { const x = 14 + (FIN_TECHO - 14) * t, p = techo(x, techoW(x)); return [p[0], p[1] + 0.05, s * (techoW(x) + 0.3)]; }), 0.42, 50, 6));
  return d;
}
export function kyAbsorbedor(tras) { const f = tras ? cola : frente, s = tras ? 1 : -1, y = tras ? [47, 58] : [43, 54]; return new Moto().lamina(Y.espuma, contorno([[-62, y[0]], [62, y[0]], [62, y[1]], [-62, y[1]]], 3), (q, v) => { const p = f(q, v); return [p[0] + s * 5, v, p[2] * 0.95]; }, { canto: 4, paso: 9, dentro: tras ? ATRAS : DEL }); }

// ---------- Faro: contorno comun a guardabarros, defensa, cofre y faro ----------
const vF = (pts) => pts.map(([q, y]) => [q, NARIZ_V(y)]);
const zF = (z, y) => [qDe(frente, z, y), y];
const xF = (x, y) => [qX(frente, x, y), y];
const enBorde = (x, k = 0.8) => { const z = bordeCofre(x) + k, y = Math.min(cofreY(x, z) - 0.4, TOPE_N); return [qDe(frente, z, y), y]; };
const FARO = vF([zF(42.6, 69.4), zF(43.6, 74), zF(46.4, 80.6), enBorde(188), enBorde(181), enBorde(173), enBorde(165), xF(159.5, 89.2), xF(163, 84.6), xF(168.6, 78.6), xF(175, 73.2), zF(67, 69), zF(59, 67), zF(50, 66.8)]);
const JUNTA = { faro: [172, 74.8], arco: 48 }; // union del guardabarros con la defensa
const arcoDel = (r, a0, a1, n) => arco(EJE.del, r, a0, a1, n);
export const kyGuardabarros = par(() => {
  const d = new Moto(), v = (x) => guardaV(x) - 0.3, op = { paso: 3, canto: 1.5, dentro: DEL };
  const forma = contorno([[88.6, 19], [89.4, 28], [79, 29.5], [84.2, 43], [88.4, 57], [91, 70], [92.4, 88], [92.8, 90], [109.6, 89.6], [104, 96], [101, v(101)], [112, v(112)], [128, v(128)], [NACE, v(NACE)], [NACE, 62.9], ...arcoDel(RASGO, 62, 191, 18)], 0.7);
  d.lamina(Y.pintura, forma, guarda, op);
  const arriba = vF([enBorde(150), enBorde(156), enBorde(161)]).map(([q, y]) => [q, y - 0.1]);
  const punta = contorno([[LARGO, 62.9], [LARGO, guardaV(NACE) - 0.3], ...arriba, ...FARO.slice(6, 10).map(([q, y]) => [q + 0.6, y - 0.4]), vF([xF(...JUNTA.faro)])[0], ...arcoDel(RASGO, JUNTA.arco, 63, 4).map(([x, y]) => xF(x, y))], 0.3);
  return d.lamina(Y.pintura, punta, nariz, op);
});
const labioCofre = (z) => 81.7 - 1.5 * (z / 46) ** 2;   // canto delantero del cofre, sobre el emblema
const frenteCofre = tira(20, (t) => { const z = 46 - 92 * t, y = labioCofre(z); return [frente(qDe(frente, z || 0.001, y), y)[0], z]; });
export function kyCofre() {
  const xs = [106, 120, 136, 152, 166, 180], atras = tira(10, (t) => { const z = -62 + 124 * t; return [121 - 16 * (z / 66) ** 2, z]; });
  const forma = contorno([...xs.map((x) => [x, bordeCofre(x)]), ...frenteCofre.map(([x, z]) => [x - 0.1, z]), ...[...xs].reverse().map((x) => [x, -bordeCofre(x)]), ...atras], 1);
  const d = new Moto(); d.lamina(Y.pintura, forma, cofre, { paso: 5, canto: 1.3, dentro: [150, 40, 0] });
  d.lamina(Y.imprimado, conHuecos(contorno([[118, -52], [150, -48], [184, -38], [188, 0], [184, 38], [150, 48], [118, 52], [122, 0]], 4), huecoDe([[128, 6], [128, 42], [152, 38], [176, 30], [178, 6]], 4), huecoDe([[128, -42], [128, -6], [178, -6], [176, -30], [152, -38]], 4)), (x, z) => [x, cofreY(x, z) - 2.6, z], { paso: 8, canto: 0, dentro: [150, 40, 0] });
  return Object.assign(d, { cajas: [[152, 96, 0, 90, 4, 120]] });
}
export function kyAislanteCofre() { return new Moto().lamina(Y.aislante, contorno([[124, -47], [150, -43], [180, -34], [184, 0], [180, 34], [150, 43], [124, 47], [127, 0]], 5), (x, z) => [x, cofreY(x, z) - 3.6, z], { canto: 0.8, paso: 11, dentro: [150, 40, 0] }); }

// ---------- Defensa delantera ----------
const espejoQ = (pts) => [...pts, ...pts.slice(1, -1).reverse().map(([q, y]) => [-q, y])];
const hundir = (p, k, c = 110) => { const x = p[0] - c, r = Math.hypot(x, p[2]) || 1; return [p[0] - x / r * k, p[1], p[2] - p[2] / r * k]; };
const NAR = { arriba: [[42.6, 75.4], [30, 75.8], [15, 75.6], [9, 74.6], [0, 74.4]], abajo: [[0, 68.4], [12, 68.2], [17, 66.2], [32, 66.6], [41.8, 69.4]] };   // parrilla: baja a los lados y sube al centro
const bocaP = (k) => { const f = ([z, y], i) => zF(Math.max(0, z - k * 1.1) || 0.001, y + (i ? -k : k)); return espejoQ([...NAR.arriba.map((p) => f(p, 1)).reverse(), ...NAR.abajo.map((p) => f(p, 0)).reverse()]); };
const TOMA = [[0, 56.8], zF(38, 56.6), zF(49, 54), zF(54, 47), zF(55.4, 38), zF(52, 30), zF(46, 27.4), [0, 26.6]];
const BOLSA = [zF(67.4, 53), [72.6, 53.4], [77.6, 52], [78.8, 44], [77, 36], [72, 32.4], zF(67, 33), zF(65.6, 41)];    // hueco vertical del antiniebla
const defensaD = (q, v) => { // labio inferior salido y pliegue junto a las tomas
  const p = nariz(q, v), y = p[1]; return hundir(p, -0.8 * suave((25 - y) / 4) + 0.7 * suave((63 - y) / 4) * suave((y - 30) / 5) * suave((Math.abs(q) - 56) / 4) * suave((72 - Math.abs(q)) / 6));
};
export function kyDefensaDel() {
  const rueda = arcoDel(RASGO, JUNTA.arco - 1.4, -18, 14).map(([x, y]) => xF(x, y));
  const lado = [...[[40, labioCofre(40)], [20, labioCofre(20)]].map(([z, y]) => zF(z, y - 0.4)).reverse(), zF(45.6, labioCofre(45.6) - 0.5), zF(43, 74.2), zF(41.9, 69.2), ...[zF(49.8, 66), zF(59, 66.2), zF(67.2, 68.2), xF(174.6, 72.6)], xF(171.6, 74), ...rueda, [84, 19.4], [60, 18], [0, 17.4]];
  const s = contorno([[0, labioCofre(0) - 0.4], ...lado, ...lado.slice(0, -1).reverse().map(([q, y]) => [-q, y])].map(([q, y]) => [q, NARIZ_V(y)]), 0.6);
  s.holes.push(huecoDe(espejoQ(TOMA), 1.8), huecoDe(bocaP(0), 0.8), huecoDe(BOLSA, 1.6), huecoDe(BOLSA.map(([q, y]) => [-q, y]).reverse(), 1.6));
  const d = new Moto().lamina(Y.pintura, s, defensaD, { paso: 3.4, canto: 2, dentro: DEL });
  return Object.assign(d, { cajas: [[192, 42, 0, 40, 44, 150]] });
}
export function kyLabioDel() {                 // faldon negro bajo la defensa
  const w = 86, f = (y, k) => tira(44, (t) => { const q = -w + 2 * w * t; return hundir(frente(q, y), k); });
  return new Moto().entre(Y.plastico, f(18.4, -0.9), f(14.6, -0.4), 0, DEL).entre(Y.plastico, f(14.6, -0.4), f(14.8, 7), 0, [120, 200, 0]);
}
const MALLA = impreso('ky-malla', 1024, 256, (c, w, h) => { // panal ancho en relieve
  c.fillStyle = '#060708'; c.fillRect(0, 0, w, h); c.strokeStyle = '#3a3e42'; c.lineWidth = 6;
  for (let j = -1; j < 6; j++) for (let i = -1; i < 26; i++) { const x = i * 42 + (j % 2) * 21, y = j * 52; c.beginPath(); c.moveTo(x, y + 26); c.lineTo(x + 21, y); c.lineTo(x + 42, y + 26); c.lineTo(x + 21, y + 52); c.closePath(); c.stroke(); }
}, { metalness: 0.3, roughness: 0.4, side: THREE.DoubleSide });
export function kyMallaParrilla() { return new Moto().lamina(MALLA, contorno(bocaP(-0.6), 0.8), (q, y) => hundir(frente(q, y), 2.2), { canto: 0, paso: 5, dentro: DEL }); }
export function kyParrilla() {                 // marco negro brillante, angosto, con la "nariz de tigre"
  const s = contorno(bocaP(0.05), 0.8); s.holes.push(huecoDe(bocaP(0.85), 0.6));
  const n = contorno(bocaP(0.8), 0.6); n.holes.push(huecoDe(bocaP(1.3), 0.5));
  return new Moto().lamina(Y.negroPiano, s, frente, { paso: 3, canto: 2.4, alza: 0.3, dentro: DEL }).lamina(Y.cromoDoble, n, (q, y) => hundir(frente(q, y), 0.5), { paso: 4, canto: 1, dentro: DEL });
}
export function kyTomaInferior() {             // panel negro para la placa y rejilla baja
  const d = new Moto(), op = { paso: 5, dentro: DEL }, w = (y) => qDe(frente, y > 48 ? 51 : 53.4, y);
  d.lamina(Y.negroMate, contorno(espejoQ([[0, 58], zF(39, 57.8), zF(50.6, 55), zF(56, 47), zF(57, 38), zF(53.4, 29), zF(46.6, 26), [0, 25.2]]), 1), (q, y) => hundir(frente(q, y), 5), { ...op, canto: 0 });
  d.lamina(Y.plastico, contorno(espejoQ([[0, 56.6], zF(38, 56.4), zF(48.8, 53.8), zF(52.4, 47.4), zF(49, 43.4), [0, 43]]), 1), (q, y) => hundir(frente(q, y), 0.8), { ...op, canto: 3 });
  for (const y of [29.6, 33, 36.4, 39.8]) { const a0 = w(y) - (y < 31 ? 4 : 0); d.piel(Y.plastico, tira(40, (t) => { const q = -a0 + 2 * a0 * t, a = hundir(frente(q, y), 1.2), b = hundir(frente(q, y), 4.8); return [[a[0], y - 0.45, a[2]], [a[0], y + 0.45, a[2]], [b[0], y + 0.8, b[2]], [b[0], y, b[2]]]; })); }
  for (let i = -8; i <= 8; i++) { const z = i * 6, p = frente(qDe(frente, z || 0.001, 35), 35); d.caja(Y.plastico, [2, 14.6, 0.6], [p[0] - 3.2, 35.2, z], [0, i * -2, 0]); }
  return d;
}
const NIEBLA = [72.8, 47.4];
export const kyBiselNiebla = par(() => {       // pieza negra vertical, con el antiniebla arriba y barras abajo
  const s = contorno(BOLSA, 1.6), d = new Moto(); s.holes.push(huecoDe(tira(20, (t) => [NIEBLA[0] + Math.cos(t * 6.283) * 4.2, NIEBLA[1] + Math.sin(t * 6.283) * 4.3]).slice(0, -1), 0.5));
  d.lamina(Y.plastico, s, (q, y) => hundir(frente(q, y), 2.2), { paso: 2.4, canto: 1.4, dentro: DEL });
  for (const y of [34.6, 37.2, 39.8]) d.tubo(Y.negroMate, tira(6, (t) => hundir(frente(67.4 + 9.4 * t, y), 1.7)), 0.5, 14, 6);
  return d;
});
export const kyAntiniebla = par(() => new Moto().en(...asentar(frente, ...NIEBLA, 2.4, 0.55), (e) => e.torno(Y.plastico, [[3.9, -1], [3.7, -5], [2, -7]], [0, 0, 0], 'x', 36).torno(Y.reflector, [[0.8, -5], [2.6, -4], [3.5, -1.4]], [0, 0, 0], 'x', 32).torno(Y.negroPiano, [[4.1, -1], [4, 0.6], [3.5, 0.8], [3.3, -0.6]], [0, 0, 0], 'x', 40).tornoSuave(Y.lente, [[0, 0.3], [2.2, 0.1], [3.4, -0.6]], [0, 0, 0], 'x', 32).cil(Y.luzCabina, 0.8, 1.6, [-3.6, 0, 0], 'x', 14).cil(Y.plastico, 1.7, 3, [-8, 0, 0], 'x', 18)));
export function kyPortaPlaca() { const x = frente(0, 50)[0]; const d = new Moto().lamina(Y.negroMate, rect(52, 11.4, 0.8, 0, 49.8), (z, y) => [x + 0.7 - 0.0011 * z * z, y, z], { paso: 6, canto: 1.2, dentro: DEL }); for (const z of [-20, 20]) d.cil(Y.oscuroMetal, 0.5, 0.4, [x + 0.3, 49.8, z], 'x', 12); return d; }

// ---------- Faros ----------
export const kyFaro = par(() => {              // proyector al centro, marco claro afuera y direccional adentro
  const d = new Moto(), op = { paso: 4, dentro: DEL }, borde = contorno(FARO, 1).getPoints(5), at = (q, v, k0) => { const p = nariz(q, v), k = k0 * (1 - 0.65 * suave((q - 78) / 30)); return [p[0] - k, p[1] - 0.1 * k, p[2] * (1 - 0.006 * k)]; };
  d.lamina(Y.plastico, contorno(FARO, 1), (q, v) => at(q, v, 13), { ...op, canto: 0 }).piel(Y.negroMate, [borde.map((p) => at(p.x, p.y, 0.8)), borde.map((p) => at(p.x, p.y, 13))], { tapas: false });
  d.lamina(Y.fondoOscuro, contorno(encoge(FARO, 0.97, [72, 79]), 1), (q, v) => at(q, v, 7), { ...op, canto: 0 });
  const ov = (r, h, x) => Array.from({ length: 36 }, (_, i) => { const a = i / 36 * Math.PI * 2, f = (v) => Math.sign(v) * Math.abs(v) ** 0.8; return [x, f(Math.sin(a)) * h, f(Math.cos(a)) * r]; });
  d.en(...asentar(frente, qDe(frente, 62, 75), 75, 4.6, 0.8), (c) => c.piel(Y.reflector, [ov(1.6, 1.2, -5), ov(4.4, 3, -4), ov(6.8, 4.9, -2), ov(8, 6, 0.6)], { tapas: false }).tubo(Y.cromoDoble, [...ov(8, 6, 0.7), ov(8, 6, 0.7)[0]], 0.35, 72, 6).torno(Y.cromoDoble, [[3.5, -1], [3.7, 0.9], [3.2, 1.3], [3, 0.2]], [0, 0, 0], 'x', 40).tornoSuave(Y.lente, [[0, 2.2], [1.6, 1.8], [2.7, 0.9], [3.1, 0]], [0, 0, 0], 'x', 32));
  // Luz diurna en U: sigue el borde de afuera y vuelve por abajo
  d.lamina(Y.blancoLente, contorno(vF([enBorde(178, 1.6), enBorde(166.4, 1.6), xF(162.2, 88.2), xF(166, 83), xF(172, 77.6), xF(177, 73.8), xF(178, 75), xF(170, 82), xF(167, 87)]), 0.5), (q, v) => at(q, v, 2.2), { ...op, paso: 2.6, canto: 1.6 });
  d.lamina(Y.reflector, contorno(vF([zF(44.4, 70.4), zF(45.4, 74.6), zF(48.4, 79.4), zF(52.4, 79.6), zF(50.6, 73), zF(50.8, 68.4)]), 0.5), (q, v) => at(q, v, 3.2), { ...op, canto: 2 });   // direccional
  return d.lamina(Y.negroPiano, contorno(vF([zF(51, 67.4), zF(59, 67.6), zF(66.4, 69.6), zF(66, 71), zF(58, 69.2), zF(51, 69)]), 0.4), (q, v) => at(q, v, 1.6), { ...op, canto: 1 });
});
export const kyMicaFaro = par(() => new Moto().lamina(Y.mica, contorno(FARO, 1), nariz, { paso: 4, canto: 1.4, dentro: DEL, alza: 0.3 }));
export const kyRepetidor = par(() => { const [x, y] = [101, 87], z = ancho(x, y); return new Moto().suave(Y.cromoDoble, [6.4, 2.3, 0.6], [x, y, z + 0.1], 0.9).suave(Y.ambarLente, [4.8, 1.4, 0.7], [x, y, z + 0.3], 0.6).suave(Y.plastico, [3, 1.6, 3], [x, y, z - 1.6], 0.4); });

// ---------- Puertas ----------
const PD = [[78, 30], [83.5, 43.4], [87.7, 57], [90.2, 70], [91.6, 88], [91.8, 101], [86, 104.6], [60, 119], [37, 129], [14.6, 135.4], [-19.8, 138.8], [-19.9, 102], [-19.9, 30]];
const PT = [[-21.5, 30], [-21.5, 102], [-21.4, 138.8], [-50, 139], [-74, 137.2], [-92, 132.6], [-105, 125.4], [-115, 116.6], [-120.4, 108.2], [-119.8, 103], [-116, 90], [-108, 74], [-98.6, 61], [-91.4, 47.8], [-86.6, 34.6], [-85.6, 30]];
const VD = [[73.4, cintura(73) + 1], [73.4, 107.8], [60, 115.2], [37, 125.2], [14.6, 131.6], [-15.6, 134.8], [-16.2, cintura(-16) + 1]];
const VT = [[-26.4, cintura(-27) + 1], [-26.4, 135], [-50, 135.2], [-72, 133.4], [-88, 129.4], [-94.6, 126.4], [-96, cintura(-96) + 1]];
const FD = [[77.4, cintura(77) + 1], [77.4, 105.4], [83.6, 101.8], [90, 97.6], [90, cintura(90) + 1]];
const FT = [[-99, cintura(-99) + 1], [-98, 124.4], [-104.6, 120], [-111.6, 113.8], [-115.8, cintura(-116) + 1]];
const recorta = (pts, f, arriba) => {          // parte del contorno que queda sobre (o bajo) la linea y = f(x)
  const sal = [], n = pts.length, s = arriba ? 1 : -1, g = ([x, y]) => s * (y - f(x));
  for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n], ga = g(a), gb = g(b); if (ga >= 0) sal.push(a); if (ga * gb < 0) { const t = ga / (ga - gb); sal.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } }
  return sal;
};
const BAJOV = (x) => cintura(x) - 0.9;
export const kyPanelPuerta = par((cual) => {
  const d = new Moto(), op = { paso: 4, dentro: CEN }, borde = cual ? PT : PD;
  d.lamina(Y.pintura, contorno(recorta(borde, BAJOV, false), 1), costado, { ...op, canto: 2.6 });
  const m = contorno(recorta(borde, BAJOV, true), 0.8); m.holes.push(huecoDe(cual ? VT : VD, 2), huecoDe(cual ? FT : FD, 1));
  d.lamina(Y.negroPiano, m, costado, { ...op, canto: 2.4, alza: -0.1 });
  const inf = cual ? [[-25, 34], [-25, 99.4], [-113, 103], [-109, 87], [-100, 73], [-91, 58], [-87, 34]] : [[77, 34], [84, 60], [87, 91], [-16, 98.6], [-16, 34]];
  d.lamina(Y.imprimado, conHuecos(contorno(inf, 3), hueco(8, cual ? -46 : 52, 49), hueco(6, cual ? -72 : 6, 70), hueco(6, cual ? -46 : 32, 76)), (x, y) => [x, y, ancho(x, y) - 7], { canto: 0, paso: 12, dentro: CEN });
  return Object.assign(d, { cajas: [[cual ? -65 : 34, 68, 78, cual ? 86 : 104, 74, 6]] });
});
export const kyEmpaquePuerta = par((cual) => { const c = contorno(cual ? PT : PD, 3).getPoints(5).map((p) => { const q = costado(p.x, p.y); q[2] -= 4; return q; }); return new Moto().tubo(Y.hule, [...c, c[0]], 0.75, 170, 6); });
export const kyVidrioPuerta = par((cual) => new Moto().lamina(Y.vidrioA, contorno(cual ? VT : VD, 2), costado, { paso: 7, canto: 0.5, alza: -1, dentro: CEN }));
export const kyVidrioFijo = par((cual) => new Moto().lamina(Y.vidrioA, contorno(cual ? FT : FD, 1), costado, { paso: 6, canto: 0.5, alza: -0.6, dentro: CEN }));
export const kyVarillaVidrio = par((cual) => { const [a, b] = cual ? [-22.6, -118.4] : [90, -19], c = (dy, dz) => tira(16, (t) => { const x = a + (b - a) * t, p = costado(x, cintura(x) + dy); p[2] += dz; return p; }); return new Moto().tubo(Y.hule, c(0.3, 0.1), 0.55, 40, 6).tubo(Y.cromo, c(-0.7, 0.2), 0.42, 40, 8); });
export const kyVela = par(() => new Moto().lamina(Y.negroPiano, contorno([[92.4, 90.8], [92.6, 100.4], [98, 97.4], [109, 90.2]], 0.8), costado, { paso: 2, canto: 0.8, alza: 0.4, dentro: CEN }));
export const kyManija = par((cual) => {        // manija de estribo del color de la carroceria, sobre el pliegue
  const x = cual ? -100 : -4, y = cual ? 94.6 : 92, z = ancho(x, y), d = new Moto(), ov = (a, b) => new THREE.Shape(tira(35, (t) => new THREE.Vector2(x + 1.6 + Math.cos(t * 6.11) * a, y + Math.sin(t * 6.11) * b)));
  d.lamina(Y.oscuroMetal, ov(5.6, 3), (u, v) => [u, v, ancho(u, v) - 0.4 * suave((5 - Math.hypot(u - x - 1.6, (v - y) * 1.8)) / 4)], { paso: 2, canto: 0, alza: 0.14, dentro: CEN });
  d.piel(Y.pintura, tira(18, (t) => { const u = -10.4 + 20.8 * t, k = Math.sin(Math.PI * t) ** 0.45; return Array.from({ length: 12 }, (_, i) => { const a = i / 12 * Math.PI * 2; return [x + u, y + Math.sin(a) * (0.7 + 0.9 * k), z + 0.4 + 2.5 * k + Math.cos(a) * (0.35 + 0.45 * k)]; }); }));
  return cual ? d : d.cil(Y.cromo, 0.6, 0.2, [x - 8.6, y, z + 1.9], 'z', 16);
});
export const kyEspejo = par(() => {            // carcasa negra, montada en la puerta
  const d = new Moto(), c = [71, 101], an = (z, w, h, dx = 0, dy = 0) => Array.from({ length: 28 }, (_, i) => { const a = i / 28 * Math.PI * 2, f = (v) => Math.sign(v) * Math.abs(v) ** 0.74; return [c[0] + dx + f(Math.cos(a)) * w, c[1] + dy + f(Math.sin(a)) * h, z]; });
  d.piel(Y.negroPiano, [an(86, 3, 3.6, 0, 0.6), an(88, 5.4, 6), an(94, 6.8, 7), an(101, 6.8, 6.8), an(106.4, 5.6, 5.4), an(109, 3.6, 3.4, -0.6), an(110, 1.4, 1.4, -1)]);
  d.piel(Y.negroMate, [an(86.6, 4.2, 1.4, 0.4, -5), an(94, 7, 2, 0.2, -5.6), an(102, 6.6, 1.8, 0.2, -5.4), an(107, 3.6, 1, 0, -4.4)]);
  return d.piel(Y.negroMate, [[76, 91.6, 81, 5.4], [75, 91.4, 86, 5], [73.4, 93.6, 91, 4.4], [72, 95.4, 94, 4]].map(([x, y, z, w]) => Array.from({ length: 16 }, (_, i) => { const a = i / 16 * Math.PI * 2; return [x + Math.cos(a) * w, y + Math.sin(a) * 2.6, z + Math.sin(a) * 1.4]; })));
});

// ---------- Costado trasero ----------
const FAROL = [filo(87.6), filo(94), filo(101.4), zC(64, 102.6), xC(-172, 103), xC(-160, 102.4), xC(-153.6, 100.8), xC(-157, 96.2), xC(-164.6, 90), xC(-172, 86.6), zC(66, 86)];
const SEAM = [zC(48.4, 74.6), filo(80, 0.5), filo(86.8, 0.5), zC(66, 85.2), xC(-172, 85.8), xC(-168, 80.6), xC(-163, 71.4), xC(-159.4, 62.6), xC(-157.4, 55)];   // junta del costado con la defensa
export const kyCostado = par(() => {           // guardafango y pilar trasero, hasta el techo
  const arriba = [[-76, 138], [-90, 137], [-104, 135.8], [-118, 134.4], [-132, 132.6], [-146, 130]], lado = arco(EJE.tras, RASGO, -12, 141, 22);
  const atras = [filo(130, 0.4), filo(125, 0.4), filo(115, 0.4), filo(107, 0.4), filo(102, 0.4)], farol = [zC(64, 103.2), xC(-172, 103.6), xC(-159.8, 103), xC(-152.6, 101), xC(-156.2, 95.8), xC(-164, 89.4), xC(-171.4, 86.2)];
  const puerta = [[-86.6, 19], [-86.8, 29.4], [-88, 34.2], [-92.8, 47.2], [-100, 60.2], [-109.4, 73.2], [-117.4, 89.4], [-121.2, 102.8], [-121.8, 108.4], [-116.2, 117.4], [-106, 126.4], [-92.6, 133.6]];
  const pts = [...denso([...puerta, ...arriba]).map(([x, y]) => xC(x, y)), ...atras, ...farol, xC(-167.4, 80.2), xC(-162.4, 71), xC(-158.8, 62.2), ...lado.map(([x, y]) => xC(x, y)).reverse(), xC(-92, 19)];
  return new Moto().lamina(Y.pintura, contorno(pts, 0.3), cola, { paso: 2.8, canto: 1.6, dentro: ATRAS });
});
const mica = (d, pts, centro) => { const op = { paso: 2.4, dentro: ATRAS }; return d.lamina(Y.plastico, contorno(pts, 0.8), cola, { ...op, canto: 6, alza: -1.4 }).lamina(Y.humo, contorno(encoge(pts, 0.985, centro), 0.8), cola, { ...op, canto: 1, alza: -0.6 }).lamina(Y.rojoFarol, contorno(encoge(pts, 0.985, centro), 0.8), (q, y) => cola(q, y), { ...op, canto: 1.4, alza: 0.35 }); };
const linea = (d, m, pts, r = 0.32) => d.tubo(m, denso(pts, 2).map(([q, y]) => cola(q, y)).map(([x, y, z]) => [x - 0.35, y, z + (z > 60 ? 0.3 : 0)]), r, 50, 6);
export const kyFarolTras = par(() => {         // farol que rodea la esquina, con la luz en forma de flecha
  const d = mica(new Moto(), FAROL, [94, 95]);
  linea(d, Y.blancoLente, [filo(90, 1), zC(64, 89), xC(-170, 89.6), xC(-161, 95.6), xC(-158.6, 99.2), xC(-168, 100)]);
  return d.lamina(Y.ambarLente, contorno([filo(97, 1.4), filo(100, 1.4), zC(66, 100.8), zC(66, 97.4)], 0.5), cola, { paso: 2.4, canto: 0.5, alza: 0.5, dentro: ATRAS });
});
const FAROL_P = [filo(101.2, -0.5), filo(94, -0.5), filo(87.8, -0.5), zC(43, 88.6), zC(36.4, 90.6), zC(33.6, 94), zC(35.6, 98.4), zC(40.6, 100.6)];
export const kyFarolPorton = par(() => {
  const d = mica(new Moto(), FAROL_P, [44, 95]);
  linea(d, Y.blancoLente, [filo(90.2, -1.4), zC(43, 90.4), zC(37, 94), zC(41.6, 98), filo(98.6, -1.4)]);
  return d.lamina(Y.blancoLente, contorno([zC(42.4, 92.6), zC(41.2, 94.4), zC(43.6, 96.4), filo(96.4, -2), filo(92.4, -2)], 0.5), cola, { paso: 2.4, canto: 0.5, alza: 0.5, dentro: ATRAS });
});

// ---------- Defensa trasera ----------
const NEGRO_T = [[0, 60], zC(41, 59.8), zC(45.6, 58), zC(50, 51.4), zC(62, 48.6), xC(-172, 47), xC(-164, 45.4), xC(-160.4, 42), xC(-161.6, 24), xC(-172, 21), zC(60, 19.6), [0, 19.4]];
export function kyDefensaTras() {
  const rueda = arco(EJE.tras, RASGO, 140, 163, 8).map(([x, y]) => xC(x, y));
  const lado = [...SEAM.slice(0, 8), ...rueda, ...NEGRO_T.slice(1, 8).reverse().map(([q, y]) => [q, y + 0.4])];
  const s = contorno([[0, 74.4], ...lado, [0, 60.4], ...[...lado].reverse().map(([q, y]) => [-q, y])], 0.7), f = (q, y) => { const p = cola(q, y), k = 1.1 * suave((69 - y) / 3) * suave((y - 60) / 5); return [p[0] - k, y, p[2]]; };
  const d = new Moto().lamina(Y.pintura, s, f, { paso: 3.4, canto: 2, dentro: ATRAS });
  d.entre(Y.pintura, tira(16, (t) => cola(qDe(cola, 48 - 96 * t || 0.001, 74.4), 74.4)), tira(16, (t) => [-180 + 5 * (2 * t - 1) ** 2, 74.2, 48 - 96 * t]), 0, [-150, 0, 0]);
  for (const q of [-78, -30, 30, 78]) d.en(...asentar(cola, q, 65, 0.6, 1), (e) => e.cil(Y.pintura, 1.1, 0.5, [0, 0, 0], 'x', 20).aro(Y.negroMate, 1.12, 0.07, [-0.2, 0, 0], 'x', 24)); // sensores de reversa
  return Object.assign(d, { cajas: [[-178, 48, 0, 36, 50, 150]] });
}
export function kyDifusor() {                  // parte baja negra, que sube al centro para la placa
  const d = new Moto().lamina(Y.plastico, contorno(espejoQ(NEGRO_T), 1), (q, y) => { const p = cola(q, y), k = 1.6 * suave((57 - y) / 2) * suave((y - 43) / 3) * suave((45 - Math.abs(q)) / 3); return [p[0] + 0.4 + k, y, p[2]]; }, { paso: 3.2, canto: 1.6, dentro: ATRAS });
  for (const y of [25.4, 29]) d.tubo(Y.plastico, tira(20, (t) => { const p = cola(-62 + 124 * t, y); return [p[0] - 0.2, y, p[2]]; }), 0.7, 40, 6);
  return d;
}
const PLACA = () => impreso('ky-placa', 1024, 224, (c, w, h) => { c.fillStyle = '#eef0ec'; c.fillRect(0, 0, w, h); c.strokeStyle = '#23395d'; c.lineWidth = 9; c.strokeRect(9, 9, w - 18, h - 18); c.fillStyle = '#23395d'; c.font = '800 128px Arial, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('THINGS3D', w / 2, h * 0.54); }, { side: THREE.DoubleSide });
export function kyPlaca() { const x = cola(0, 50)[0]; return new Moto().lamina(PLACA(), rect(50, 11, 0.8, 0, 50.4), (z, y) => [x + 0.6 + 0.0012 * z * z, y, z], { canto: 0.3, paso: 8, dentro: ATRAS }); }
export const kyReflector = par(() => new Moto().lamina(Y.rojoLente, contorno([zC(52, 46.4), zC(65, 45), zC(66, 42.6), zC(53, 43.4)], 0.6), cola, { paso: 2.4, canto: 0.8, alza: 0.3, dentro: ATRAS }));
export const kyTapaGasolina = par(() => { const [cx, cy] = [-137, 92], p = (t, r) => [cx + Math.cos(t * 6.283) * r, cy + Math.sin(t * 6.283) * r], s = new THREE.Shape(tira(35, (t) => new THREE.Vector2(...p(t * 0.972, 7.8)))); return new Moto().lamina(Y.pintura, s, costado, { paso: 3, canto: 1, alza: 0.18, dentro: ATRAS }).tubo(Y.negroMate, tira(36, (t) => costado(...p(t, 7.95))), 0.12, 70, 5); });
export const kySalpicadera = par((tras) => {   // forro plastico del paso de rueda
  const c = tras ? EJE.tras : EJE.del, r = RASGO + 0.9, a = tira(30, (t) => { const g = (tras ? 2 + 164 * t : -10 + 194 * t) * Math.PI / 180, x = c + Math.cos(g) * r, y = EJE.y + Math.sin(g) * r; const z = x > NACE ? frente(qX(frente, x, y), y)[2] : x < COLA(y) + FONDO ? cola(qX(cola, x, y), y)[2] : ancho(x, y); return [x, y, z - 1.2]; });
  return new Moto().entre(Y.plastico, a, a.map(([x, y]) => [x, y, tras ? 56 : 58]), 0);
});
export function kyAntena() { const d = new Moto(), p = techo(-134, 0); return d.torno(Y.negroMate, [[3, 0], [2.6, 1.4], [1, 2.4]], [p[0], p[1], 0], 'y', 28).tubo(Y.negroMate, [[p[0], p[1] + 2, 0], [p[0] - 7, p[1] + 10, 0], [p[0] - 14, p[1] + 19, 0]], 0.35, 16, 8); }

// ---------- Bombillos, colocados detras de su lampara ----------
export const kyFoco = par((atras, z, y, hondo, tipo) => {
  const f = atras ? cola : frente, p = f(qDe(f, z, y), y);
  return new Moto().en([p[0] + (atras ? hondo : -hondo), y, p[2] - hondo * (atras ? 0.1 : 0.3)], [0, atras ? 180 : 0, 0], (e) => e.cil(Y.plastico, 1.6, 2.4, [-2, 0, 0], 'x', 20).cil(Y.zinc, 0.9, 1.6, [0, 0, 0], 'x', 18).tornoSuave(tipo === 'ambar' ? Y.ambarLente : Y.lente, [[0.8, 0.6], [1, 1.6], [0.95, 3], [0.6, 3.6], [0, 3.8]], [0, 0, 0], 'x', 20).cil(Y.luzCabina, 0.15, 1.2, [2.1, 0, 0], 'z', 8));
});
export const kySensorReversa = (q) => { const y = 65, p = cola(q, y); return new Moto().cil(Y.negro, 1.2, 4, [p[0] + 2.2, y, p[2]], 'x', 22).suave(Y.negro, [2, 2, 3], [p[0] + 5.4, y, p[2]], 0.4); };
