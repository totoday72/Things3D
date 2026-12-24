// Carroceria del Kia Rio sedan 2017: monocasco, paneles, puertas, vidrios, luces, defensas y cajuela.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, hueco, conHuecos, rect } from './../moto/forma.js';
import { K, Moto, par, lados, curva, suave, costado, ancho, cintura, frente, nariz, NARIZ_V, cola, colaV, COLA_V, qDe, qX, cofre, cofreY, bordeCofre, guarda, guardaV, aleta, aletaV, bordeY, bordeZ, cajuela, techo, techoW, parabrisas, parabrisasW, ALTO_PB, luneta, lunetaW, ALTO_LU, EJE, RASGO, LARGO, NACE, NACE_T, TRAMOS, pisoY, asentar } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const arco = (cx, r, a0, a1, n = 14) => tira(n, (t) => { const a = (a0 + (a1 - a0) * t) * Math.PI / 180; return [cx + Math.cos(a) * r, EJE.y + Math.sin(a) * r]; });
const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(10).reverse());
const simetrico = (pts) => [...pts, ...[...pts].reverse().map(([z, y]) => [-z, y])];
const DEL = [120, 55, 0], TRAS = [-130, 65, 0], CEN = [0, 60, 0];   // puntos interiores: hacia donde mira cada lamina
const fino = (c, n = 60) => new THREE.CatmullRomCurve3(c.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());

// ---------- Monocasco ----------
export function krPiso(tramo) {
  const [x0, x1, y0, y1] = TRAMOS[tramo], d = new Moto(), w = tramo === 'tras' ? 53 : 71, n = tramo === 'tras' ? 60 : 26, m = 60;
  const alto = (x, z) => pisoY(tramo, x, z) + (tramo === 'tras' ? 0 : 0.7 * (Math.sin(z * 0.66) > 0.55 && Math.abs(z) > 17 && Math.abs(z) < 60 ? 1 : 0));
  d.piel(K.imprimado, tira(n, (i) => tira(m, (j) => { const x = x0 + (x1 - x0) * i, z = -w + 2 * w * j; return [x, alto(x, z), z]; })), { tapas: false, cerrada: false });
  lados((s) => {
    d.caja(K.imprimado, [Math.abs(x1 - x0), 6, 6], [(x0 + x1) / 2, (y0 + y1) / 2 - 3.4, s * (tramo === 'tras' ? 47 : 42)]);
    if (tramo === 'cen') d.caja(K.imprimado, [7, 5, 46], [-34, 27, s * 40]).caja(K.imprimado, [7, 5, 46], [0, 27, s * 40]);
  });
  if (tramo === 'tras') d.caja(K.imprimado, [6, 5, 94], [-100, 41, 0]).caja(K.imprimado, [3, 19, 142], [-58, 33.5, 0]);
  return Object.assign(d, { cajas: [[(x0 + x1) / 2, y0, 0, Math.abs(x1 - x0), 3, w * 2]] });
}
export function krTablero() {                  // pared cortafuego
  const d = new Moto(), s = conHuecos(contorno([[-70, 28], [70, 28], [73, 66], [69, 96], [-69, 96], [-73, 66]], 6), hueco(4, -36, 60), hueco(6, 20, 64), hueco(3, -20, 40), hueco(3, 46, 72), hueco(3, -52, 62));
  d.lamina(K.imprimado, s, (z, y) => [98 - 6 * suave((46 - y) / 18), y, z], { dentro: CEN });
  for (const y of [50, 76]) d.caja(K.imprimado, [1.4, 2, 122], [98.6, y, 0]);
  return d.suave(K.aislante, [1.4, 24, 84], [99.4, 63, 6], 0.6);
}
export function krCubretablero() {             // artesa bajo el parabrisas
  const d = new Moto(), w = 68, f = (x, y) => tira(24, (t) => { const z = -w + 2 * w * t; return [x - 14 * (z / w) ** 2, y, z]; });
  return d.entre(K.imprimado, tira(24, (t) => { const p = parabrisas(-w + 2 * w * t, 0); return [p[0] - 1, p[1] - 2, p[2]]; }), f(108, 95), 0.6).entre(K.imprimado, f(108, 95), f(117, 95), 0).entre(K.imprimado, f(117, 95), f(119, 99), 0);
}
export const krFaldon = par(() => {            // costado del motor: larguero, torre y paso de rueda
  const d = new Moto(), T = [EJE.del - 4, 56];
  d.caja(K.imprimado, [102, 10, 7], [147, 46, 49]).tubo(K.imprimado, [[98, 88, 66], [125, 88, 66], [160, 82, 62], [188, 74, 54]], 2.6, 30, 10);
  const paso = (x) => { const u = (x - EJE.del) / 38; return Math.abs(u) < 1 ? 36 * Math.sqrt(1 - u * u) : 0; };
  d.entre(K.imprimado, tira(30, (t) => { const x = 98 + 86 * t; return [x, 87 - Math.max(0, x - 130) * 0.2, 65 - Math.max(0, x - 150) * 0.2]; }), tira(30, (t) => { const x = 98 + 86 * t; return [x, 48 + paso(x) * 0.5, 52]; }), 0);
  d.torno(K.imprimado, [[12, 0], [11, 14], [9, 18], [3.6, 18]], [T[0], 70, T[1]], 'y', 32);
  for (let i = 0; i < 3; i++) { const a = i * 2.094 + 0.5; d.cil(K.imprimado, 1.1, 0.4, [T[0] + Math.cos(a) * 6.4, 88.2, T[1] + Math.sin(a) * 6.4], 'y', 14); }
  return d;
});
export function krSoporteRadiador() {          // frente plastico que une los largueros
  const d = new Moto(); d.suave(K.plastico, [7, 5, 92], [191, 76.4, 0], 1).suave(K.plastico, [6, 6, 96], [190, 25, 0], 1);
  lados((s) => { d.suave(K.plastico, [5, 50, 6], [191, 51, s * 40], 0.8).suave(K.plastico, [16, 4, 14], [182, 77, s * 50], 0.8).caja(K.chasis, [3, 14, 12], [193, 46, s * 49]); });
  return d.suave(K.plastico, [3, 48, 3.6], [193, 51, 0], 0.6);
}
// Linea superior de las puertas, sobre el costado.
const LINEA = [[109.5, 90.6], [97, 98.6], [86, 105.4], [60, 119.8], [37, 129.8], [14.6, 136.2], [-20, 139.7], [-50, 139.9], [-80, 138.5], [-101, 135]];
export const krLateral = par(() => {           // marco de puertas: pilares A y B y larguero del techo
  const d = new Moto(), a = LINEA.map(([x, y]) => { const p = costado(x, y); p[2] -= 0.4; return p; });
  const b = [parabrisas(parabrisasW(0) + 0.6, 0), ...[12, 24, 48, 70, 88].map((v) => parabrisas(parabrisasW(v) + 0.6, v)), ...[4, -30, -62, -90].map((x) => techo(x, techoW(x) + 0.6))];
  const A = fino(a), B = fino(b);
  d.entre(K.pintura, A, B, 0.9).entre(K.pintura, A.map(([x, y, z]) => [x, y - 2.4, z - 4.4]), A, 0);
  const pil = (x, z0, w, dz) => (y) => { const z = z0(y); return [[x + w, y, z], [x - w, y, z], [x - w, y, z - dz], [x + w, y, z - dz]]; };
  d.piel(K.pintura, tira(18, (t) => pil(-20.6, (y) => ancho(-20, y) - 4.4, 5.6, 5)(27 + 111 * t)));
  d.piel(K.pintura, tira(8, (t) => pil(88, () => 74, 3, 7)(27 + 66 * t)));
  for (const [x, y] of [[-20.6, 80], [-20.6, 54], [88, 78], [88, 48]]) d.suave(K.galvanizado, [3, 6, 1.2], [x, y, x > 0 ? 74.2 : ancho(-20, y) - 4], 0.3);
  return d;
});
export const krEstribo = par(() => new Moto().lamina(K.pintura, contorno([[89, 20.5], [-89, 20.5], [-84.6, 29.4], [77, 29.4], [88.6, 28.6]], 1.6), (x, y) => [x, y, ancho(x, y) - 1.1], { canto: 5, dentro: CEN }));
export const krRefuerzoEstribo = par(() => new Moto().caja(K.imprimado, [172, 9, 6], [0, 25.5, 71.5]).caja(K.galvanizado, [150, 5, 3], [0, 25.5, 75.4]));
export const krCostadoInt = par(() => {        // paso de rueda interior y pilar trasero
  const d = new Moto(), r = RASGO + 3, a = tira(26, (t) => { const g = (6 + 168 * t) * Math.PI / 180; return [EJE.tras + Math.cos(g) * r, EJE.y + Math.sin(g) * r, 80]; });
  d.entre(K.imprimado, a, a.map(([x, y]) => [x, y, 53]), 0).extr(K.imprimado, contorno([[EJE.tras + r, 42], ...arco(EJE.tras, r, 14, 166, 16), [EJE.tras - r, 42]], 2), 52.6, 53.4);
  d.torno(K.imprimado, [[8, 0], [7, 10], [3, 13]], [EJE.tras - 6, 66, 58], 'y', 28);
  return d.lamina(K.imprimado, contorno([[-101, 72], [-101, 128], [-140, 118], [-158, 104], [-150, 74]], 3), (x, y) => [x, y, ancho(x, y) - 7], { canto: 0, paso: 9, dentro: CEN });
});
export function krBandeja() {                  // lamina detras del respaldo, bajo la luneta
  const d = new Moto(); d.lamina(K.imprimado, conHuecos(contorno([[-124, -60], [-124, 60], [-152, 58], [-160, 40], [-162, 0], [-160, -40], [-152, -58]], 3), hueco(7.6, -140, 36), hueco(7.6, -140, -36)), (x, z) => [x, 108.4, z], { canto: 1.4, paso: 14, dentro: [-130, 60, 0] });
  return d.caja(K.imprimado, [2, 6, 116], [-116, 105, 0]).entre(K.imprimado, tira(12, (t) => { const z = -57 + 114 * t; const p = luneta(z, 64); return [p[0] + 1, p[1] - 2, z]; }), tira(12, (t) => [-160 + 8 * (2 * t - 1) ** 2, 108.4, -57 + 114 * t]), 0);
}
export function krPanelTras() {                // panel bajo la tapa de la cajuela
  const d = new Moto(); return d.lamina(K.imprimado, contorno(simetrico([[50, 40], [52, 60], [45, 70.5]]), 3), (z, y) => [-209 + 6 * (z / 52) ** 2, y, z], { canto: 1.5, paso: 9, dentro: TRAS }).caja(K.imprimado, [7, 3, 84], [-206, 70, 0]);
}
export const krTravesanoTecho = (x) => new Moto().entre(K.imprimado, tira(14, (t) => { const p = techo(x - 3, (-1 + 2 * t) * techoW(x) * 0.96); p[1] -= 2.2; return p; }), tira(14, (t) => { const p = techo(x + 3, (-1 + 2 * t) * techoW(x) * 0.96); p[1] -= 2.2; return p; }), 0);
export function krTecho() {
  const d = new Moto(), borde = (x) => techoW(x), xs = [10, -10, -40, -70, -96];
  const atras = tira(8, (t) => { const z = lunetaW(0) * (1 - 2 * t); return [luneta(z, 0)[0] + 0.7, z]; }), adelante = tira(8, (t) => { const z = -parabrisasW(100) * (1 - 2 * t); return [parabrisas(z, 100)[0] - 0.7, z]; });
  d.lamina(K.pintura, contorno([...xs.map((x) => [x, borde(x)]), ...atras, ...[...xs].reverse().map((x) => [x, -borde(x)]), ...adelante], 1.5), techo, { paso: 7, canto: 1.2, dentro: [-40, 90, 0] });
  lados((s) => d.tubo(K.hule, tira(20, (t) => { const x = 14 - 112 * t, p = techo(x, techoW(x)); return [p[0], p[1] + 0.05, s * (techoW(x) + 0.3)]; }), 0.42, 50, 6));
  return d;
}
export function krViga(tras) { // travesaño curvo de la defensa
  const d = new Moto(), s = tras ? -1 : 1, x0 = tras ? -215 : 199, y0 = tras ? 46 : 43;
  d.piel(K.chasis, tira(14, (t) => { const z = -54 + 108 * t, x = x0 - s * 11 * (Math.abs(z) / 54) ** 2.2; return [[x, y0, z], [x, y0 + 11, z], [x - s * 4.4, y0 + 11, z], [x - s * 4.4, y0, z]]; }));
  lados((k) => d.caja(K.chasis, [8, 8, 9], [x0 - s * 16, y0 + 5, k * 47])); return d;
}
export function krAbsorbedor(tras) { const f = tras ? cola : frente, s = tras ? 1 : -1, y = tras ? [47, 58] : [43, 54]; return new Moto().lamina(K.espuma, contorno([[-62, y[0]], [62, y[0]], [62, y[1]], [-62, y[1]]], 3), (q, v) => { const p = f(q, v); return [p[0] + s * 4.4, v, p[2] * 0.96]; }, { canto: 4, paso: 9, dentro: tras ? TRAS : DEL }); }

// ---------- Faro: contorno comun a guardabarros, defensa, cofre y faro ----------
const vF = (pts) => pts.map(([q, y]) => [q, NARIZ_V(y)]);
const zF = (z, y) => [qDe(frente, z, y), y];
const xF = (x, y) => [qX(frente, x, y), y];
const enBorde = (x, k = 0.8) => { const z = bordeCofre(x) + k, y = cofreY(x, z) - 0.4; return [qDe(frente, z, Math.min(y, 92.6)), y]; };
const FARO = vF([zF(39.6, 64.6), zF(43.4, 72.6), zF(47.4, 80.4), enBorde(183), enBorde(174), enBorde(163), enBorde(153), [LARGO - 0.4, 92.2], [LARGO - 1.4, 88], xF(152, 81.6), xF(161, 74.2), xF(169, 68.4), zF(66, 63.8), zF(57, 62.6), zF(49.5, 62.8), zF(45, 64.2)]);
const JUNTA = { faro: [169, 68], arco: 47 };   // union del guardabarros con la defensa
const arcoDel = (r, a0, a1, n) => arco(EJE.del, r, a0, a1, n);

export const krGuardabarros = par(() => {
  const d = new Moto(), v = (x) => guardaV(x) - 0.3, op = { paso: 3, canto: 1.5, dentro: DEL };
  const forma = contorno([[88.6, 21], [89.4, 28], [79, 29.5], [84.2, 43], [88.4, 57], [91, 70], [92.4, 88], [92.8, 90], [109.6, 89.6], [104, 96], [101, v(101)], [112, v(112)], [128, v(128)], [NACE, v(NACE)], [NACE, 62.9], ...arcoDel(RASGO, 62, 191, 18)], 0.7);
  d.lamina(K.pintura, forma, guarda, op);
  const punta = contorno([[LARGO, 62.9], [LARGO, NARIZ_V(88)], ...FARO.slice(9, 12).map(([q, y]) => [q + 0.7, y - 0.4]), xF(...JUNTA.faro), ...arcoDel(RASGO, JUNTA.arco, 63, 4).map(([x, y]) => xF(x, y))], 0.4);
  return d.lamina(K.pintura, punta, nariz, op);
});
const frenteCofre = tira(20, (t) => { const z = 47 - 94 * t, y = 82.4 - 1.8 * (z / 47) ** 2; return [frente(qDe(frente, z || 0.001, y), y)[0], z]; });
export function krCofre() {
  const xs = [106, 120, 136, 152, 166, 178], atras = tira(10, (t) => { const z = -62 + 124 * t; return [121 - 16 * (z / 66) ** 2, z]; });
  const forma = contorno([...xs.map((x) => [x, bordeCofre(x)]), ...frenteCofre.map(([x, z]) => [x - 0.5, z]), ...[...xs].reverse().map((x) => [x, -bordeCofre(x)]), ...atras], 1);
  const d = new Moto(); d.lamina(K.pintura, forma, cofre, { paso: 5, canto: 1.3, dentro: [150, 40, 0] });
  d.lamina(K.imprimado, conHuecos(contorno([[118, -52], [150, -48], [182, -38], [186, 0], [182, 38], [150, 48], [118, 52], [122, 0]], 4), huecoDe([[128, 6], [128, 42], [152, 38], [174, 30], [176, 6]], 4), huecoDe([[128, -42], [128, -6], [176, -6], [174, -30], [152, -38]], 4)), (x, z) => [x, cofreY(x, z) - 2.6, z], { paso: 8, canto: 0, dentro: [150, 40, 0] });
  return Object.assign(d, { cajas: [[150, 96, 0, 88, 4, 120]] });
}
export function krAislanteCofre() { return new Moto().lamina(K.aislante, contorno([[124, -47], [150, -43], [178, -34], [182, 0], [178, 34], [150, 43], [124, 47], [127, 0]], 5), (x, z) => [x, cofreY(x, z) - 3.6, z], { canto: 0.8, paso: 11, dentro: [150, 40, 0] }); }

// ---------- Defensa delantera ----------
const TOMA = [[0, 40.2], zF(46, 40.4), zF(55, 42.4), [79, 51.6], [84.6, 51.2], [83.6, 38], [77, 28.6], zF(44, 24.6), [0, 24]];
const espejoQ = (pts) => [...pts, ...pts.slice(1, -1).reverse().map(([q, y]) => [-q, y])];
const LINEA_P = { arriba: [[42.2, 74.2], [30, 74.4], [15.5, 73.8], [10.4, 72.3], [0, 72]], abajo: [[0, 63.6], [9.6, 63.4], [14, 62], [30, 62.2], [38.2, 64.2]] };
const bocaP = (k) => { const m = 68.4, f = ([z, y]) => zF(Math.max(0, z - k * 1.1) || 0.001, y + (y > m ? -k : k)); return espejoQ([...LINEA_P.arriba.map(f).reverse(), ...LINEA_P.abajo.map(f).reverse()]); };
const hundir = (p, k, c = 110) => { const x = p[0] - c, r = Math.hypot(x, p[2]) || 1; return [p[0] - x / r * k, p[1], p[2] - p[2] / r * k]; };
const defensaD = (q, v) => { // labio inferior salido y pliegue sobre la toma
  const p = nariz(q, v), y = p[1]; return hundir(p, -0.9 * suave((25 - y) / 4) + 0.8 * suave((58 - y) / 5) * suave((y - 44) / 5) * suave((44 - Math.abs(q)) / 10));
};
export function krDefensaDel() {
  const rueda = arcoDel(RASGO, JUNTA.arco - 1.4, -21, 14).map(([x, y]) => [qX(frente, x, y), y]);
  const lado = [...[[40, 80.2], [20, 81.8]].map(([z, y]) => zF(z, y)).reverse(), zF(46.4, 79.6), zF(43, 72.8), ...FARO.slice(0, 1).map(([q, y]) => [q - 0.8, y - 0.4]), ...FARO.slice(12).reverse().map(([q, y]) => [q, y - 0.7]), xF(169.4, 67.2), ...rueda, [84, 17], [60, 15.4], [0, 14.8]];
  const s = contorno([[0, 82], ...lado, ...lado.slice(0, -1).reverse().map(([q, y]) => [-q, y])].map(([q, y]) => [q, NARIZ_V(y)]), 0.6);
  s.holes.push(huecoDe(espejoQ(TOMA), 1.6), huecoDe(bocaP(0), 0.8));
  const d = new Moto().lamina(K.pintura, s, defensaD, { paso: 3.4, canto: 2, dentro: DEL });
  return Object.assign(d, { cajas: [[190, 40, 0, 40, 44, 150]] });
}
const MALLA = impreso('kr-malla', 1024, 256, (c, w, h) => { // panal alargado
  c.fillStyle = '#060708'; c.fillRect(0, 0, w, h); c.strokeStyle = '#3c4146'; c.lineWidth = 7;
  const a = 30, b = 25; for (let j = 0; j * b * 1.5 < h + b * 2; j++) for (let x = (j % 2) * a; x < w + a * 2; x += a * 2) { const y = j * b * 1.3; c.beginPath(); [[-a, -b * 0.34], [-a * 0.5, -b * 0.86], [a * 0.5, -b * 0.86], [a, -b * 0.34], [a, b * 0.34], [a * 0.5, b * 0.6]].forEach(([p, q], i) => (i ? c.lineTo(x + p, y + q) : c.moveTo(x + p, y + q))); c.stroke(); }
}, { metalness: 0.3, roughness: 0.4, side: THREE.DoubleSide });
export function krMallaParrilla() { return new Moto().lamina(MALLA, contorno(bocaP(-0.8), 0.8), (q, y) => hundir(frente(q, y), 2.2), { canto: 0, paso: 5, dentro: DEL }); }
export function krParrilla() {                 // marco cromado con la "nariz de tigre"
  const s = contorno(bocaP(0.05), 0.8); s.holes.push(huecoDe(bocaP(1.15), 0.7));
  const n = contorno(bocaP(1.05), 0.7); n.holes.push(huecoDe(bocaP(1.8), 0.6));
  return new Moto().lamina(K.cromoDoble, s, frente, { paso: 3, canto: 2.4, alza: 0.35, dentro: DEL }).lamina(K.negroPiano, n, (q, y) => hundir(frente(q, y), 0.7), { paso: 4, canto: 1.4, dentro: DEL });
}
export function krTomaInferior() {             // rejilla baja de cuatro barras, con fondo
  const d = new Moto(), op = { canto: 0, paso: 6, dentro: DEL };
  const ext = espejoQ([[0, 41.6], zF(47, 41.8), zF(62, 45), zF(64, 36), zF(60, 25.6), [0, 22.8]]);
  d.lamina(K.negroMate, contorno(ext, 1), (q, y) => hundir(frente(q, y), 5), op);
  for (const y of [27.4, 31, 34.6, 38.2]) { const w = qDe(frente, y > 36 ? 60 : 57, y); d.piel(K.plastico, tira(40, (t) => { const q = -w + 2 * w * t, a = hundir(frente(q, y), 0.9), b = hundir(frente(q, y), 4.6); return [[a[0], y - 0.5, a[2]], [a[0], y + 0.5, a[2]], [b[0], y + 0.9, b[2]], [b[0], y + 0.1, b[2]]]; })); }
  for (const z of [-40, -24, -8, 8, 24, 40]) { const p = frente(qDe(frente, z, 32), 32); d.caja(K.plastico, [2, 14, 0.7], [p[0] - 3.4, 32.4, z]); }
  return d;
}
const NIEBLA = [...zF(55.5, 35.4)];
export const krBiselNiebla = par(() => {       // panel negro de la esquina, con el hueco del antiniebla
  const s = contorno([zF(47, 41.4), zF(55, 43.2), [79, 52.4], [85.4, 52], [84.4, 37.8], [77.4, 27.8], zF(48, 25)], 1.2);
  s.holes.push(huecoDe(tira(20, (t) => [NIEBLA[0] + Math.cos(t * 6.283) * 5.1, NIEBLA[1] + Math.sin(t * 6.283) * 5.3]).slice(0, -1), 0.5));
  return new Moto().lamina(K.plastico, s, (q, y) => hundir(frente(q, y), 2.4 - 1.2 * suave((q - 66) / 4) * suave((82 - q) / 3) * suave((y - 32) / 4) * suave((48 - y) / 3)), { paso: 2.6, canto: 1.6, dentro: DEL });
});
export const krCromoNiebla = par(() => new Moto().lamina(K.cromoDoble, contorno([zF(48, 41), zF(53.4, 43.4), [79, 54.4], [85.6, 54], [85.4, 51.6], [79, 51.8], zF(56, 42.4)], 0.6), frente, { paso: 2.4, canto: 1.6, alza: 0.7, dentro: DEL }));
export const krAntiniebla = par(() => new Moto().en(...asentar(frente, ...NIEBLA, 2.6, 0.55), (e) => e.torno(K.plastico, [[4.6, -1], [4.4, -5], [2, -7]], [0, 0, 0], 'x', 36).torno(K.reflector, [[0.8, -5], [3, -4], [4, -1.4]], [0, 0, 0], 'x', 32).torno(K.cromoDoble, [[5.3, -1], [5, 2.6], [4.4, 3.2], [3.9, 2.4], [3.7, -0.6]], [0, 0, 0], 'x', 44).tornoSuave(K.lente, [[0, 0.2], [2.4, 0], [3.8, -0.6]], [0, 0, 0], 'x', 32).cil(K.luzCabina, 0.8, 1.6, [-3.6, 0, 0], 'x', 14).cil(K.plastico, 1.7, 3, [-8, 0, 0], 'x', 18)));
export function krPortaPlaca() { const f = (z, y) => { const p = frente(qDe(frente, z || 0.001, 50), 50); return [p[0] + 1.6 - 0.12 * (y - 50) - 0 * z, y, z]; }, d = new Moto().lamina(K.negroMate, rect(31, 14.6, 1, 0, 50.4), f, { paso: 5, canto: 2.6, dentro: DEL }); for (const [z, y] of [[-9, 55.6], [9, 55.6], [-13, 45], [13, 45]]) { const p = f(z, y); d.cil(K.oscuroMetal, 0.5, 0.4, [p[0] + 0.1, y, z], 'x', 12); } return d; }

// ---------- Emblema: ovalo con las letras KIA ----------
export function krEmblema(r) {
  const d = new Moto(), h = r * 0.56, ov = (a, b) => { const s = new THREE.Shape(); s.absellipse(0, 0, a, b, 0, Math.PI * 2); return s; };
  return d.en([0, 0, 0], [0, 90, 0], (q) => {
    const s = ov(r, h); s.holes.push(new THREE.Path(ov(r * 0.9, h * 0.86).getPoints(36).reverse()));
    q.extr(K.cromo, s, 0, 0.6, 0.15, 36).extr(K.negroPiano, ov(r * 0.92, h * 0.88), 0, 0.2, 0, 36);
    const k = r * 0.1, e = (pts) => q.extr(K.cromo, contorno(pts.map(([x, y]) => [x * k, y * k]), 0.05), 0.15, 0.55, 0.06);
    e([[-6.4, -2.9], [-4.9, -2.9], [-4.9, 2.9], [-6.4, 2.9]]); e([[-4.9, -0.5], [-2.6, 2.9], [-0.9, 2.9], [-3.6, -0.3], [-0.7, -2.9], [-2.7, -2.9], [-4.9, -0.9]]);
    e([[0, -2.9], [1.5, -2.9], [1.5, 2.9], [0, 2.9]]); e([[2.3, -2.9], [3.9, -2.9], [5, 1.3], [6, -2.9], [7.6, -2.9], [5.8, 2.9], [4.1, 2.9]]);
  });
}

// ---------- Faros ----------
const encoge = (pts, k, [cx, cy]) => pts.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k]);
export const krFaro = par(() => {
  const d = new Moto(), op = { paso: 4, dentro: DEL }, borde = contorno(FARO, 1).getPoints(5), at = (q, v, k0) => { const p = nariz(q, v), k = k0 * (1 - 0.65 * suave((q - 78) / 30)); return [p[0] - k, p[1] - 0.1 * k, p[2] * (1 - 0.006 * k)]; };
  d.lamina(K.plastico, contorno(FARO, 1), (q, v) => at(q, v, 13), { ...op, canto: 0 }).piel(K.fondoFaro, [borde.map((p) => at(p.x, p.y, 0.8)), borde.map((p) => at(p.x, p.y, 13))], { tapas: false });
  d.lamina(K.fondoFaro, contorno(encoge(FARO, 0.97, [72, 76]), 1), (q, v) => at(q, v, 6.6), { ...op, canto: 0 });
  const cuenco = (z, y, r, h, hondo, mira) => d.en(...asentar(frente, z, y, hondo, mira), (c) => {
    c.piel(K.reflector, [[0.14, -5], [0.5, -4.2], [0.82, -2.2], [1, 0.6]].map(([g, x]) => Array.from({ length: 36 }, (_, i) => { const a = i / 36 * Math.PI * 2, f = (v) => Math.sign(v) * Math.abs(v) ** 0.8; return [x, f(Math.sin(a)) * h * g, f(Math.cos(a)) * r * g]; })), { tapas: false });
    c.tubo(K.cromoDoble, Array.from({ length: 37 }, (_, i) => { const a = i / 36 * Math.PI * 2, f = (v) => Math.sign(v) * Math.abs(v) ** 0.8; return [0.7, f(Math.sin(a)) * h, f(Math.cos(a)) * r]; }), 0.4, 72, 6);
  });
  cuenco(qDe(frente, 59, 74), 74, 9.6, 6.8, 5.2, 0.8);
  // Marco claro que sube por fuera hasta la punta trasera
  d.lamina(K.reflector, contorno(vF([xF(168, 72.6), xF(160, 78), xF(153, 83.6), [LARGO - 4, 89.4], enBorde(154, 2), xF(158, 87.6), xF(166, 81)]), 0.8), (q, v) => at(q, v, 2.6), { ...op, canto: 2 });
  // Direccional en la punta de adentro
  d.lamina(K.reflector, contorno(vF([zF(41, 65.6), zF(44.2, 72), zF(48.4, 78.6), zF(50, 71), zF(49, 65.2)]), 0.5), (q, v) => at(q, v, 3.4), { ...op, canto: 2 });
  return d.lamina(K.negroPiano, contorno(vF([zF(49.6, 63.4), zF(57, 63.2), zF(66, 64.4), xF(169, 69), xF(170, 71), zF(66, 66.6), zF(50, 65.6)]), 0.4), (q, v) => at(q, v, 1.6), { ...op, canto: 1 });
});
export const krMicaFaro = par(() => new Moto().lamina(K.lente, contorno(FARO, 1), nariz, { paso: 4, canto: 1.4, dentro: DEL, alza: 0.3 }));

// ---------- Vidrios ----------
export function krParabrisas() { const w = parabrisasW; return new Moto().lamina(K.vidrioA, contorno([...tira(6, (t) => [-w(98 * t + 1), 98 * t + 1]), ...tira(6, (t) => [w(99 - 98 * t), 99 - 98 * t])], 3), parabrisas, { paso: 8, canto: 0.6, dentro: [0, 60, 0] }); }
export function krMolduraParabrisas() { const w = (v) => parabrisasW(v) + 0.5, A = ALTO_PB; return new Moto().tubo(K.hule, [...tira(12, (t) => parabrisas(-w(A * t), A * t)), ...tira(10, (t) => parabrisas(w(A) * (2 * t - 1), A)), ...tira(12, (t) => parabrisas(w(A - A * t), A - A * t))], 0.55, 130, 6); }
export function krToldilla() {                 // rejilla plastica al pie del parabrisas
  const a = tira(28, (t) => { const p = parabrisas(-69 + 138 * t, 0); return [p[0] + 0.4, p[1] + 0.4, p[2]]; }), b = a.map(([, , z]) => { const x = 121 - 15.5 * (z / 66) ** 2; return [x, cofreY(x, z) - 1.4, z]; });
  const d = new Moto().entre(K.plastico, a, b, 0.4).tubo(K.hule, b.map(([x, y, z]) => [x, y + 0.5, z]), 0.55, 60, 6);
  for (let i = 0; i < 26; i++) { const p = a[2 + i], q = b[2 + i]; if (Math.abs(i - 13) > 3) d.tubo(K.negroMate, [p, p.map((v, k) => (v + q[k]) / 2 + (k === 1 ? 0.4 : 0)), q].map(([x, y, z]) => [x, y + 0.25, z]), 0.25, 6, 5); }
  return d;
}
const formaLuneta = (k) => contorno([...tira(5, (t) => { const v = k + (ALTO_LU - 2 * k) * t; return [-lunetaW(v) + k, v]; }), ...tira(5, (t) => { const v = ALTO_LU - k - (ALTO_LU - 2 * k) * t; return [lunetaW(v) - k, v]; })], 4);
export function krLuneta() { const d = new Moto().lamina(K.vidrioOsc, formaLuneta(0.3), luneta, { paso: 7, canto: 0.6, dentro: [-100, 70, 0] }); for (let i = 0; i < 12; i++) { const v = 9 + i * 4.3, w = lunetaW(v) - 5; d.tubo(K.naranja, tira(12, (t) => { const p = luneta(-w + 2 * w * t, v); return [p[0] + 0.3, p[1] - 0.3, p[2]]; }), 0.06, 24, 4); } return d; }
export function krMolduraLuneta() { return new Moto().tubo(K.hule, [...formaLuneta(-0.2).getPoints(6)].map((p) => luneta(p.x, p.y)), 0.5, 160, 6); }

// ---------- Puertas ----------
const PD = [[78, 30], [83.5, 43.4], [87.7, 57], [90.2, 70], [91.6, 88], [91.8, 101], [86, 104.6], [60, 119], [37, 129], [14.6, 135.4], [-19.8, 138.9], [-19.9, 102], [-19.9, 30]];
const PT = [[-21.5, 30], [-21.5, 102], [-21.4, 138.9], [-50, 139.1], [-80, 137.7], [-100.5, 134.2], [-111, 128], [-117.2, 118.4], [-118.4, 110.6], [-116.6, 98], [-111.7, 84.6], [-103.4, 72], [-95.2, 60], [-88.8, 47], [-84.8, 34], [-84, 30]];
const VD = [[73.4, cintura(73) + 1], [73.4, 107.8], [60, 115.2], [37, 125.2], [14.6, 131.6], [-15.6, 134.8], [-16.2, cintura(-16) + 1]];
const VT = [[-29.6, cintura(-30) + 1], [-29.6, 135], [-56, 135.2], [-82, 133.7], [-99.4, 130.2], [-100.4, cintura(-100) + 1]];
const FD = [[77.4, cintura(77) + 1], [77.4, 105.4], [83.6, 101.8], [90, 97.2], [90, cintura(90) + 1]];
const FT = [[-103.6, cintura(-103) + 1], [-102.8, 128.6], [-109.4, 124.6], [-114, 116.8], [-114.6, cintura(-114) + 1]];
const BORDES = (cual) => (cual ? PT : PD);
const recorta = (pts, f, arriba) => {          // parte del contorno que queda sobre (o bajo) la linea y = f(x)
  const sal = [], n = pts.length, s = arriba ? 1 : -1, g = ([x, y]) => s * (y - f(x));
  for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n], ga = g(a), gb = g(b); if (ga >= 0) sal.push(a); if (ga * gb < 0) { const t = ga / (ga - gb); sal.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } }
  return sal;
};
const BAJOV = (x) => cintura(x) - 0.9;
export const krPanelPuerta = par((cual) => {
  const d = new Moto(), op = { paso: 4, dentro: CEN };
  d.lamina(K.pintura, contorno(recorta(BORDES(cual), BAJOV, false), 1), costado, { ...op, canto: 2.6 });
  const m = contorno(recorta(BORDES(cual), BAJOV, true), 0.8); m.holes.push(huecoDe(cual ? VT : VD, 2), huecoDe(cual ? FT : FD, 1));
  d.lamina(K.negroPiano, m, costado, { ...op, canto: 2.4, alza: -0.1 });
  const inf = cual ? [[-25, 34], [-25, 99.4], [-112, 107.4], [-108, 87], [-98, 73], [-88, 56], [-86, 34]] : [[77, 34], [84, 60], [87, 91], [-16, 98.6], [-16, 34]];
  const c = conHuecos(contorno(inf, 3), hueco(8, cual ? -46 : 52, 49), hueco(6, cual ? -72 : 6, 70), hueco(6, cual ? -46 : 32, 76));
  d.lamina(K.imprimado, c, (x, y) => [x, y, ancho(x, y) - 7], { canto: 0, paso: 12, dentro: CEN });
  return Object.assign(d, { cajas: [[cual ? -65 : 34, 68, 78, cual ? 86 : 104, 74, 6]] });
});
export const krEmpaquePuerta = par((cual) => { const c = contorno(BORDES(cual), 3).getPoints(5).map((p) => { const q = costado(p.x, p.y); q[2] -= 4; return q; }); return new Moto().tubo(K.hule, [...c, c[0]], 0.75, 170, 6); });
export const krVidrioPuerta = par((cual) => new Moto().lamina(K.vidrioA, contorno(cual ? VT : VD, 2), costado, { paso: 7, canto: 0.5, alza: -1, dentro: CEN }));
export const krVidrioFijo = par((cual) => new Moto().lamina(K.vidrioA, contorno(cual ? FT : FD, 1), costado, { paso: 6, canto: 0.5, alza: -0.6, dentro: CEN }));
export const krVarillaVidrio = par((cual) => { const [a, b] = cual ? [-22.6, -115] : [90, -19]; return new Moto().tubo(K.hule, tira(14, (t) => { const x = a + (b - a) * t, p = costado(x, cintura(x) - 0.2); p[2] += 0.15; return p; }), 0.6, 40, 6); });
// Punto (x, y) sobre el costado trasero, que arriba se cierra contra el borde.
const enAleta = (x, y) => { let a = 60, b = aletaV(x); for (let i = 0; i < 24; i++) { const m = (a + b) / 2; if (aleta(x, m)[1] < y) a = m; else b = m; } return aleta(x, a); };
export const krVela = par((atras) => new Moto().lamina(K.negroPiano, contorno(atras ? [[-118.6, 111.8], [-117.2, 118.8], [-110.8, 128.8], [-103.2, 134.4], [-116, 131.4], [-125, 125.4], [-127.6, 119.4], [-125.4, 113.6]] : [[92.4, 90.8], [92.6, 100.4], [98, 97.4], [109, 90.2]], 0.8), atras ? enAleta : costado, { paso: 2, canto: atras ? 2.6 : 0.8, alza: 0.4, dentro: CEN }));
export const krManija = par((cual) => {        // manija de estribo del color de la carroceria
  const x = cual ? -101 : -4, y = cual ? 95.4 : 85.6, z = ancho(x, y), d = new Moto(), ov = (a, b) => new THREE.Shape(tira(35, (t) => new THREE.Vector2(x + 1.6 + Math.cos(t * 6.11) * a, y + Math.sin(t * 6.11) * b)));
  d.lamina(K.oscuroMetal, ov(5.6, 3.1), (u, v) => [u, v, ancho(u, v) - 0.4 * suave((5 - Math.hypot(u - x - 1.6, (v - y) * 1.8)) / 4)], { paso: 2, canto: 0, alza: 0.12, dentro: CEN });
  d.piel(K.pintura, tira(18, (t) => { const u = -10.4 + 20.8 * t, k = Math.sin(Math.PI * t) ** 0.45; return Array.from({ length: 12 }, (_, i) => { const a = i / 12 * Math.PI * 2; return [x + u, y + Math.sin(a) * (0.7 + 0.9 * k), z + 0.4 + 2.5 * k + Math.cos(a) * (0.35 + 0.45 * k)]; }); }));
  return cual ? d : d.cil(K.cromo, 0.6, 0.2, [x - 8.6, y, z + 1.9], 'z', 16);
});
export const krEspejo = par(() => {            // carcasa pintada sobre un brazo negro, con repetidor de luz
  const d = new Moto(), c = [71, 99.6], an = (z, w, h, dx = 0, dy = 0) => Array.from({ length: 28 }, (_, i) => { const a = i / 28 * Math.PI * 2, f = (v) => Math.sign(v) * Math.abs(v) ** 0.76; return [c[0] + dx + f(Math.cos(a)) * w, c[1] + dy + f(Math.sin(a)) * h, z]; });
  d.piel(K.pintura, [an(86, 3, 4, 0, -0.6), an(88, 5, 6.4), an(93, 6.4, 7.6), an(100, 6.4, 7.6), an(105.6, 5.4, 6.4), an(108.4, 3.6, 4.2, -0.6), an(109.4, 1.4, 1.8, -1)]);
  d.piel(K.negroMate, [[75, 88.6, 80, 5], [74.6, 88, 86, 4.4], [73, 90, 90.4, 3.8], [71.6, 93.4, 92.6, 4]].map(([x, y, z, w]) => Array.from({ length: 16 }, (_, i) => { const a = i / 16 * Math.PI * 2; return [x + Math.cos(a) * w, y + Math.sin(a) * 2.6, z + Math.sin(a) * 1.4]; })));
  return d.tubo(K.lente, [[77.4, 98.4, 92], [77.6, 98.2, 100], [75.4, 98, 106.6]], 0.75, 20, 8).tubo(K.ambarLente, [[77, 98.4, 93], [77.1, 98.2, 100], [75, 98, 106]], 0.45, 18, 6);
});
export const krLunaEspejo = par(() => new Moto().en([64.4, 99.6, 97], [0, -90, 0], (e) => e.extr(K.plastico, rect(18.6, 13.4, 4.6), -0.3, 0.4, 0.1).extr(K.espejo, rect(17.2, 12, 4.2), 0.4, 0.55)));

// ---------- Costado trasero, cajuela y farol ----------
const zC = (z, y) => [qDe(cola, z || 0.001, y), y];
const xC = (x, y) => [qX(cola, x, y), y];
const vC = (pts) => pts.map(([q, y]) => [q, COLA_V(y)]);
const bordeTapa = curva([[66, 44], [71, 46], [78, 48.6], [88, 51.4], [100, 53.8], [108, 55.2], [112.5, 55.6]]);   // medio ancho de la tapa por atras
const filo = (y, k = 0.35) => zC(bordeTapa(y) + k, y);
const FAROL = [filo(87.4), filo(95), filo(102.8), zC(63, 104), xC(-196, 104.8), xC(-184, 104.4), xC(-177.6, 103.2), xC(-179.6, 98.6), xC(-188, 85.2), xC(-191.6, 82.8), zC(70, 84.8), zC(61, 86.6)];
const costuraDef = [[-190, 82], [-181, 76.6], [-170, 70.6], [-157, 64.6]];
export const krCostado = par(() => {           // guardafango trasero
  const d = new Moto(), op = { paso: 2.8, canto: 1.6, dentro: [-110, 60, 0] }, v = (x) => aletaV(x) - 0.3;
  const arriba = [-96, -104, -114, -126, -138, -150, -160, NACE_T].map((x) => [x, v(x)]).reverse();
  d.lamina(K.pintura, contorno([[NACE_T, 70.8], ...arriba, [-102, 135], [-112.2, 128.4], [-118.4, 118.6], [-119.6, 110.6], [-117.8, 97.6], [-112.8, 84], [-104.4, 71.4], [-96.2, 59.4], [-89.8, 46.6], [-85.8, 33.8], [-90, 21], ...arco(EJE.tras, RASGO, -14, 144, 20), [-157.6, 64.8]], 0.6), aleta, op);
  const canto = [-172, -184, -196, -206, -214].map((x) => { const y = bordeY(x) - 0.25; return zC(bordeZ(x) + 0.4, Math.min(y, 111.6)); });
  return d.lamina(K.pintura, contorno(vC([[LARGO, 111.8], ...canto, filo(108), filo(103.6), ...FAROL.slice(3, 9).map(([q, y], i) => (i < 3 ? [q, y + 0.7] : [q + 0.7, y])), xC(-188.6, 81.6), xC(-181, 76.8), [LARGO, 70.8]]), 0.4), colaV, op);
});
const rojos = (d, pts, blancos, claves) => {   // carcasa, mica roja y franja blanca
  const op = { paso: 2.6, dentro: TRAS };
  d.lamina(K.plastico, contorno(vC(pts), 0.8), colaV, { ...op, canto: 7, alza: -1.2 }).lamina(K.rojoLente, contorno(encoge(vC(pts), 0.985, claves), 0.8), colaV, { ...op, canto: 1.4, alza: 0.35 });
  return d.lamina(K.blancoLente, contorno(vC(blancos), 1), colaV, { ...op, canto: 0.6, alza: 0.65 });
};
export const krFarolTras = par(() => {
  const d = rojos(new Moto(), FAROL, [filo(96.4, 1.6), filo(101.6, 1.6), zC(66, 102.6), zC(71.4, 102.6), zC(69.6, 97.4)], [92, 97]);
  for (const y of [98, 99.6, 101.2]) d.tubo(K.reflector, tira(6, (t) => { const p = colaV(...vC([zC(56.4 + 12 * t, y)])[0]); return [p[0] - 0.75, p[1], p[2] + 0.4]; }), 0.12, 12, 4);
  return d;
});
const FAROL_T = [filo(102.8, -0.5), filo(95, -0.5), filo(87.6, -0.5), zC(42, 88.6), zC(35.4, 91), zC(33, 95), zC(33.6, 100.6), zC(36.6, 102.4)];
export const krFarolCajuela = par(() => rojos(new Moto(), FAROL_T, [filo(101.4, -1.8), filo(96.2, -1.8), zC(41, 96.8), zC(39.4, 99.4), zC(40.4, 101.4)], [45, 95]));
const TAPA = simetrico([...[71.4, 74, 80, 88, 96, 104, 110.6].map((y) => [bordeTapa(y), y])].reverse()).map(([z, y]) => zC(z, y));
const labio = tira(20, (t) => { const z = 55.2 - 110.4 * t; const p = cola(qDe(cola, z || 0.001, 110.6), 110.6); return [p[0], z]; });
export function krCajuela() {                  // tapa: cara de arriba, labio y cara trasera
  const d = new Moto(), op = { paso: 4, dentro: TRAS };
  const xs = [-158, -172, -186, -200, -210], bz = (x) => bordeZ(x) - 0.4, cristal = tira(12, (t) => { const z = -56.6 + 113.2 * t; return [luneta(z, ALTO_LU)[0] - 1.4, z]; });
  d.lamina(K.pintura, contorno([...xs.map((x) => [x, bz(x)]), ...labio, ...[...xs].reverse().map((x) => [x, -bz(x)]), ...cristal], 0.5), cajuela, { ...op, canto: 1.2 });
  d.entre(K.pintura, labio.map(([x, z]) => cajuela(x, z)), labio.map(([x, z]) => [x, 110.4, z]), 0.3, TRAS);
  const s = contorno(TAPA, 0.7); d.lamina(K.pintura, s, cola, { ...op, canto: 2 });
  d.lamina(K.imprimado, contorno(simetrico([[47, 104], [43, 78]]), 4), (z, y) => { const p = cola(qDe(cola, z || 0.001, y), y); return [p[0] + 6, y, z]; }, { canto: 0, paso: 12, dentro: TRAS });
  return Object.assign(d, { cajas: [[-190, 112, 0, 60, 4, 108], [-216, 90, 0, 6, 38, 96]] });
}
export function krForroCajuela() { const f = (z, y) => { const p = cola(qDe(cola, z || 0.001, y), y); return [p[0] + 7, y, z]; }; return new Moto().lamina(K.alfombra, contorno(simetrico([[48, 105], [44, 77]]), 4), f, { canto: 0.8, paso: 9, dentro: [-300, 90, 0] }).lamina(K.alfombra, contorno([[-166, -46], [-166, 46], [-204, 48], [-204, -48]], 4), (x, z) => [x, cajuela(x, z)[1] - 3.4, z], { canto: 0.8, paso: 10, dentro: [-185, 200, 0] }); }
export function krDefensaTras() {
  const rueda = arco(EJE.tras, RASGO, 143, 197, 14).map(([x, y]) => xC(x, y));
  const lado = [zC(45.6, 70.8), zC(48.4, 75.4), filo(86.6, 0.6), zC(61, 85.9), zC(70, 84.1), xC(-191.6, 82.1), ...costuraDef.slice(1).map(([x, y]) => xC(x, y - 0.7)), ...rueda, [96, 20], [60, 19.4]];
  const s = contorno([[0, 70.8], ...lado, [0, 19.2], ...[...lado].reverse().map(([q, y]) => [-q, y])], 0.8); s.holes.push(huecoDe(espejoQ(DIF.map(([z, y]) => (z > 80 ? [z - 1.4, y - 0.8] : [zC(z || 0.001, y)[0], y - 0.6]))), 1));
  const f = (q, y) => { const p = cola(q, y), k = 1.3 * suave((66 - y) / 3) * suave((y - 58) / 6); return [p[0] + k, y, p[2]]; };
  const d = new Moto().lamina(K.pintura, s, f, { paso: 3.6, canto: 2, dentro: TRAS });
  d.entre(K.pintura, tira(16, (t) => cola(qDe(cola, 46 - 92 * t || 0.001, 70.8), 70.8)), tira(16, (t) => [-209 + 5 * (2 * t - 1) ** 2, 70.8, 46 - 92 * t]), 0);
  for (const q of [-78, -28, 28, 78]) d.en(...asentar(cola, q, 50, 0, 1), (e) => e.cil(K.pintura, 1.1, 0.5, [0, 0, 0], 'x', 20).aro(K.negroMate, 1.12, 0.07, [-0.2, 0, 0], 'x', 24)); // sensores de reversa
  return Object.assign(d, { cajas: [[-206, 46, 0, 40, 44, 150]] });
}
const DIF = [[0, 53.6], [27, 53.4], [32, 50], [40, 37.6], [48, 32], [92, 26.6], [94, 22.6], [70, 20], [0, 19.8]].map(([z, y]) => [z, y]);
const DIF_Q = espejoQ(DIF.map(([z, y]) => (z > 60 ? [z, y] : zC(z || 0.001, y))));
const PLACA = () => impreso('kr-placa', 512, 256, (c, w, h) => { c.fillStyle = '#eef0ec'; c.fillRect(0, 0, w, h); c.strokeStyle = '#23395d'; c.lineWidth = 9; c.strokeRect(10, 10, w - 20, h - 20); texto(c, 'THINGS3D', w / 2, h * 0.56, 88, '#23395d', { peso: 800, alinear: 'center' }); }, { side: THREE.DoubleSide });
export function krDifusor() { return new Moto().lamina(K.plastico, contorno(DIF_Q, 1), (q, y) => { const p = cola(q, y); return [p[0] + 1.6 * suave((52 - y) / 4) * suave((36 - Math.abs(q)) / 6) - 0.5, y, p[2]]; }, { paso: 3.4, canto: 1.6, dentro: TRAS }); }
export function krPlaca() { const x = cola(0, 44)[0]; return new Moto().lamina(PLACA(), rect(30, 15, 0.8, 0, 43.6), (z, y) => [x - 0.4 - 0.05 * (y - 43), y, z], { canto: 0.3, paso: 40, dentro: TRAS }); }
export const krReflector = par(() => new Moto().lamina(K.rojoLente, contorno([zC(47, 33.6), zC(60, 32), [86, 29.6], [87, 28], zC(60, 29.4), zC(51, 31)], 0.5), cola, { paso: 3, canto: 0.8, alza: 0.5, dentro: TRAS }));
export function krTercerStop() { const p = luneta(0, 60); return new Moto().suave(K.plastico, [8, 3.4, 28], [p[0] + 7, 111.6, 0], 1).suave(K.rojoLente, [1, 2, 24], [p[0] + 2.8, 111.6, 0], 0.4); }
export const krTapaGasolina = par(() => { const [cx, cy] = [-138, 91.4], s = new THREE.Shape(tira(35, (t) => new THREE.Vector2(cx + Math.cos(t * 6.1) * 8, cy + Math.sin(t * 6.1) * 8))); return new Moto().lamina(K.pintura, s, aleta, { paso: 3, canto: 1, alza: 0.18, dentro: [-130, 70, 0] }).tubo(K.negroMate, tira(36, (t) => { const p = aleta(cx + Math.cos(t * 6.283) * 8.15, cy + Math.sin(t * 6.283) * 8.15); return p; }), 0.12, 70, 5); });
export const krLetrero = (clave, dato, w, h, tono = '#dfe3e6') => new Moto().lamina(impreso(`kr-${clave}`, 512, Math.round(512 * h / w), (c, a, b) => { c.lineWidth = b * 0.12; c.strokeStyle = '#2a2d30'; c.font = `900 ${b * 0.8}px Arial, sans-serif`; c.textAlign = 'center'; c.strokeText(dato, a / 2, b * 0.55); texto(c, dato, a / 2, b * 0.55, b * 0.8, tono, { peso: 900, alinear: 'center' }); }, { transparent: true, metalness: 0.3, roughness: 0.3, side: THREE.DoubleSide }), rect(w, h, 0.1), (z, y) => [0, y, z], { canto: 0, paso: 50, dentro: [40, 0, 0] });
export const krSalpicadera = par((tras) => {   // forro plastico del paso de rueda
  const c = tras ? EJE.tras : EJE.del, r = RASGO + 0.9, a = tira(30, (t) => { const g = (tras ? 2 + 178 * t : -10 + 196 * t) * Math.PI / 180, x = c + Math.cos(g) * r, y = EJE.y + Math.sin(g) * r; return [x, y, (x > NACE ? frente(qX(frente, x, y), y)[2] : ancho(x, y)) - 1.2]; });
  return new Moto().entre(K.plastico, a, a.map(([x, y]) => [x, y, tras ? 56 : 58]), 0);
});
export const krFaldilla = par((x) => new Moto().en([x, 15.4, 74.6], [0, 90, 0], (d) => d.extr(K.hule, contorno([[-7.6, 0], [7.6, 0], [7, 13.6], [-7, 13.6]], 2), -0.3, 0.3)));
export function krPlumilla(z0, largo) { // brazo y hule sobre el parabrisas
  const d = new Moto(), e = (z, v, h) => { const p = parabrisas(z, v); return [p[0] + h * 0.45, p[1] + h * 0.9, p[2]]; };
  d.cil(K.plastico, 1.4, 3, e(z0, -4, 0.8), 'y', 20).tubo(K.negroMate, [e(z0, -4, 2.4), e(z0 + 8, 1, 2.8), e(z0 + largo * 0.5, 6.6, 2.2)], 0.6, 24, 8);
  return d.tubo(K.hule, tira(10, (t) => e(z0 + 1 + largo * t, 4.4 + 5 * t, 0.7)), 0.5, 40, 6).tubo(K.negroMate, tira(8, (t) => e(z0 + 5 + (largo - 8) * t, 4.9 + 4.4 * t, 1.5)), 0.32, 30, 6);
}
export const krBisagra = par((x, y, z, vertical) => { const d = new Moto(); return vertical ? d.suave(K.chasis, [5, 5, 1], [x + 1.6, y, z], 0.3).suave(K.chasis, [4, 5, 1], [x - 2.6, y, z + 0.8], 0.3).cil(K.galvanizado, 0.8, 6, [x - 0.6, y, z + 0.8], 'y', 16) : d.suave(K.chasis, [11, 1, 3], [x, y, z], 0.4).suave(K.chasis, [1.6, 5, 3], [x - 5, y - 2.4, z], 0.4).cil(K.galvanizado, 0.7, 4, [x - 5, y, z], 'z', 14); });
export const krBisagraCajuela = par(() => new Moto().tubo(K.chasis, [[-150, 104, 50], [-146, 98, 50], [-152, 92, 50], [-166, 96, 50], [-172, 108, 50], [-184, 110.6, 50]], 1, 50, 10).cil(K.galvanizado, 1.6, 3, [-150, 104, 50], 'z', 18).caja(K.imprimado, [8, 1, 6], [-149, 106.4, 50]));
export function krAntena() { const d = new Moto(), p = techo(-100, 0); return d.torno(K.negroMate, [[3, 0], [2.6, 1.4], [1, 2.4]], [p[0], p[1], 0], 'y', 28).tubo(K.negroMate, [[p[0], p[1] + 2, 0], [p[0] - 7, p[1] + 9, 0], [p[0] - 15, p[1] + 17, 0]], 0.35, 16, 8); }
export function krCaballetes() {               // torres que sostienen el vehiculo mientras no tiene ruedas
  const d = new Moto();
  for (const x of [80, -80]) lados((s) => { const p = (y, w) => [[x + w, y, s * 60 + w], [x - w, y, s * 60 + w], [x - w, y, s * 60 - w], [x + w, y, s * 60 - w]]; d.piel(K.amarillo, [p(0, 10), p(12, 4)]).cil(K.acero, 1.8, 9, [x, 14, s * 60], 'y', 18).suave(K.acero, [9, 1.6, 5], [x, 19, s * 60], 0.4); });
  return d;
}

// ---------- Bombillos, colocados detras de su lampara ----------
export const krFoco = par((atras, z, y, hondo, tipo) => {
  const f = atras ? cola : frente, p = f(qDe(f, z, y), y);
  return new Moto().en([p[0] + (atras ? hondo : -hondo), y, p[2] - hondo * (atras ? 0.1 : 0.3)], [0, atras ? 180 : 0, 0], (e) => e.cil(K.plastico, 1.6, 2.4, [-2, 0, 0], 'x', 20).cil(K.zinc, 0.9, 1.6, [0, 0, 0], 'x', 18).tornoSuave(tipo === 'ambar' ? K.ambarLente : K.lente, [[0.8, 0.6], [1, 1.6], [0.95, 3], [0.6, 3.6], [0, 3.8]], [0, 0, 0], 'x', 20).cil(K.luzCabina, 0.15, 1.2, [2.1, 0, 0], 'z', 8));
});
export const krSensorReversa = (z) => { const y = 66, p = cola(qDe(cola, z, y), y); return new Moto().cil(K.negro, 1.2, 4, [p[0] + 1.8, y, z], 'x', 22).suave(K.negro, [2, 2, 3], [p[0] + 5, y, z], 0.4); };
