// Chasis de semidoble cuna, subchasis atornillado, basculante, Pro-Link, radiadores, admision y
// escape de la Africa Twin. Coordenadas de la moto completa, salvo que se indique.
import * as THREE from 'three';
import { contorno, rect, circulo, hueco, conHuecos, polar, anillo, rad } from './../moto/forma.js';
import { impreso, texto } from './../taller.js';
import { entre } from './../hness/chasis.js';
import { Moto, T, TRAS, PIVOTE, AMORT, CIG, EJES, deAt } from './medidas.js';
import { lados, orden, lado } from './../apache/medidas.js';

const tubo = (d, pts, r, m = T.marco) => d.tubo(m, pts, r, pts.length * 9, 18);
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const placaZ = (d, m, pts, s, z0, z1, huecos = [], r = 1.4, bisel = 0.12) => d.extr(m, conHuecos(contorno(pts, r), ...huecos), ...orden(s * z0, s * z1), bisel);

// ---------- Chasis ----------
export function atChasis() {
  const d = new Moto(), m = T.marco, a = deAt(0, 101.2), b = deAt(0, 115.4), c = deAt(-2, 108);
  d.tubo(m, [a, b], 3.1, 2, 32).tubo(m, [a, deAt(0, 103.4)], 3.4, 2, 32).tubo(m, [deAt(0, 113.2), b], 3.4, 2, 32);
  tubo(d, [[c[0], c[1] - 3, 0], [33.4, 85, 0], [32.6, 72, 0], [32.4, 63, 0]], 2.4);                  // tubo de enfrente
  lados((s) => {
    tubo(d, [[33.6, 97, s * 2.4], [26, 95, s * 7], [14, 90, s * 11.6], [0, 82.4, s * 13.4], [-12, 74, s * 13.8], [-19, 64, s * 14]], 2.1);  // vigas de arriba
    tubo(d, [[32.4, 65, s * 1], [32, 58, s * 5], [30.4, 46, s * 8.6], [27, 33, s * 11.6], [22, 26, s * 13], [10, 23.8, s * 13.4], [-12, 24, s * 13.6], [-20, 27, s * 14.4], [-23, 33, s * 14.8]], 1.45);  // cuna
    tubo(d, [[32.8, 78, s * 1.4], [24, 82, s * 7], [13, 88, s * 11.4]], 1.1);
    placaZ(d, m, [[-13.6, 73], [-20, 74.6], [-24.4, 66], [-26, 52], [-28.6, 44], [-27, 33], [-20, 27], [-17.4, 33], [-17.8, 46], [-14.6, 60]], s, 14.4, 16.2, [hueco(1.1, ...PIVOTE), hueco(2.3, -20.6, 60)], 2.4, 0.4);
    placaZ(d, m, [[-17, 79.6], [-22.4, 79], [-23, 71.6], [-17, 71]], s, 2.6, 3.4, [hueco(0.55, ...AMORT.arriba)]);
    d.cil(m, 0.9, 2.4, [-21.4, 72, s * 15], 'z', 16).cil(m, 0.9, 2.4, [-26, 51, s * 15.4], 'z', 16);
    placaZ(d, m, [[34, 62], [27.6, 60.4], [27.4, 53], [32.4, 52]], s, 5.4, 6.2, [hueco(0.6, 29, 56)]);
    placaZ(d, m, [[24.6, 33.6], [20, 33.4], [19.4, 27], [25.4, 28]], s, 11.4, 12.2, [hueco(0.6, 21.6, 31)]);
  });
  for (const [x, y, w, r] of [[-20.4, 77.6, 28, 1.5], [-21, 29.4, 29, 1.4], [-15, 72.4, 27, 1.3], [24, 27.4, 25, 1.2]]) d.cil(m, r, w, [x, y, 0], 'z', 18);
  d.extr(m, contorno([[36, 98], [28, 96], [31.6, 80], [34.6, 82]], 1.6), -0.6, 0.6, 0.1);
  d.cajas = [[8, 87, 12, 48, 10, 5], [8, 87, -12, 48, 10, 5], [-21, 52, 15, 8, 46, 4], [-21, 52, -15, 8, 46, 4], [2, 24, 13.4, 42, 4, 4], [2, 24, -13.4, 42, 4, 4], [32.6, 72, 0, 5, 40, 6]];
  return d;
}
export function atSubchasis() { // aluminio atornillado, para cambiarlo si se dobla
  const d = new Moto(), m = T.subcuadro;
  lados((s) => {
    tubo(d, [[-21.4, 72, s * 13], [-34, 74.4, s * 11.6], [-52, 80, s * 10.4], [-72, 86.4, s * 9], [-90, 91.6, s * 7]], 1.35, m);
    tubo(d, [[-26, 51, s * 13.2], [-38, 58, s * 12.6], [-54, 69, s * 11.4], [-74, 84, s * 9]], 1.25, m);
    tubo(d, [[-40, 76, s * 11.2], [-47, 64.6, s * 12]], 0.9, m);
    placaZ(d, m, [[-18.6, 74], [-19, 70], [-25, 69.6], [-26, 74.6]], s, 13.2, 14.2, [hueco(0.55, -21.4, 72)]);
    placaZ(d, m, [[-23.6, 53.4], [-24, 48.8], [-30, 50.6], [-29.4, 55]], s, 13.2, 14.2, [hueco(0.55, -26, 51)]);
    placaZ(d, m, [[-48, 66], [-55, 70.6], [-60, 66], [-56, 61]], s, 12.4, 13.2, [hueco(0.55, -55.4, 65.6)]);
  });
  for (const [x, y, w] of [[-34, 74.4, 23], [-56, 81.4, 20], [-74, 87, 18], [-90, 91.6, 14]]) d.cil(m, 1, w, [x, y, 0], 'z', 16);
  d.cajas = [[-56, 82, 10, 72, 5, 4], [-56, 82, -10, 72, 5, 4], [-50, 67, 0, 40, 5, 24]];
  return d;
}
const G = { // placas del motor: contorno, z y pernos
  fr: [[[33, 60], [24, 58], [22.6, 51.4], [28, 50], [33, 53]], 6.4, 7.2, [[29, 56], [25, 53.6]]],
  bajo: [[[25.6, 34], [18.6, 37], [17.4, 31], [21, 26.8], [26, 28.6]], 12.4, 13.2, [[21.6, 31], [20, 34.6]]],
  culata: [[[17, 91.4], [9, 89.6], [11, 77], [15, 75.6], [18, 82]], 11.8, 12.6, [[13, 88], [13.4, 78]]],
  atras: [[[-14.6, 62], [-19.4, 60], [-18, 50], [-12, 47], [-11, 52]], 13.2, 14, [[-17, 58], [-13, 50]]],
};
export function atPlacaMotor(cual, s) { const [pts, z0, z1, pernos] = G[cual], d = new Moto(); placaZ(d, T.tapaNegra, pts, s, z0, z1, [], 1.4); for (const p of pernos) d.perno([...p, s * z1], lado(s), 0.5); return d; }
export function atCruceta() { return new Moto().suave(T.cuadro, [2, 3, 15], [0, 0, 0], 0.4).perno([1, 0, 6], '+x', 0.42).perno([1, 0, -6], '+x', 0.42); }

// ---------- Basculante y suspension Pro-Link ----------
const { x: RX, y: RY } = TRAS, [PX, PY] = PIVOTE;
export function atBasculante() { // aluminio fundido en una pieza
  const d = new Moto(), m = T.fundicionClara;
  d.buje(m, 2.5, 1.8, -13.6, 13.6, PIVOTE);
  lados((s) => {
    const zi = s < 0 ? 11.6 : 9.6, zf = s < 0 ? 14 : 12;
    const brazo = contorno([[PX + 2.4, PY + 2.4], [PX - 12, PY + 2.2], [-60, 39.6], [RX + 8, RY + 4], [RX - 6, RY + 3], [RX - 6, RY - 2.8], [RX + 8, RY - 3], [-60, 32], [PX - 12, PY - 4.6], [PX + 2.4, PY - 2.4]], 1.4);
    brazo.holes.push(new THREE.Path(rect(6.4, 2.6, 1.2, RX - 0.6, RY).getPoints(8).reverse()));
    for (const [a, b] of [[-40, -50], [-53, -63]]) brazo.holes.push(new THREE.Path(contorno([[a, 40.4 + (a + 40) * 0.13], [b, 38.8 + (b + 50) * 0.13], [b, 35 + (b + 50) * 0.1], [a, 36.4 + (a + 40) * 0.13]].reverse(), 0.9).getPoints(6)));
    d.extr(m, brazo, ...orden(s * zi, s * zf), 0.4);
  });
  d.suave(m, [8, 5.4, 24], [PX - 11, PY - 1.8, 0], 1.4);
  lados((s) => placaZ(d, m, [[PX - 8, 39], [PX - 15, 38.4], [PX - 12.4, 32.6], [PX - 9.4, 32.6]], s, 3, 4, [hueco(0.6, PX - 11, 34)]));
  d.cajas = [[-54, 37, 11, 60, 7, 3], [-54, 37, -12.6, 60, 7, 3], [PX - 6, PY - 1, 0, 16, 6, 24]];
  return d;
}
export function atAmortiguador(parte) { // y de la oreja de abajo a la de arriba
  const D = Math.hypot(AMORT.arriba[0] - AMORT.abajo[0], AMORT.arriba[1] - AMORT.abajo[1]), d = new Moto();
  if (parte === 'cuerpo') {
    d.buje(T.tapaNegra, 1.9, 1.1, -1.7, 1.7, [0, D]).suave(T.tapaNegra, [5, 5.4, 5], [0, D - 4, 0], 0.9).cil(T.tapaNegra, 2.4, 9, [0, D - 11, 0], 'y', 34).cil(T.cromo, 0.8, 16, [0, 11, 0], 'y', 20).cil(T.hule, 1.5, 2.2, [0, 7, 0], 'y', 24);
    lados((s) => placaZ(d, T.tapaNegra, [[-1.7, -1.6], [1.7, -1.6], [2, 4], [-2, 4]], s, 1.4, 2.2, [hueco(0.55)], 0.8));
    return d.cil(T.tapaNegra, 3.6, 1.2, [0, 4.4, 0], 'y', 36).cil(T.tapaNegra, 2.1, 9, [5, D - 5, 0], 'y', 30).cil(T.zinc, 0.7, 0.3, [5, D - 0.4, 0], 'y', 6).suave(T.tapaNegra, [5, 2, 2.6], [2.8, D - 3, 0], 0.5);  // deposito de gas
  }
  if (parte === 'precarga') return redonda().cil(T.negro, 3.8, 3.4, [0, D - 9, 0], 'y', 36).cil(T.negro, 1.3, 2.4, [-3.6, D - 8.6, 1.6], 'y', 22);
  return d.resorte(T.rojoHonda, 3, 5, D - 10.8, 7.5, 0.6);
}
export function atPalancaLink() { // brazo de la suspension, en forma de triangulo
  const d = new Moto(), [x, y] = AMORT.abajo;
  lados((s) => placaZ(d, T.fundicionClara, [[x + 2, y + 2], [x - 2.6, y + 1.8], [PX - 13, 32.4], [-30, 26.4], [-27, 26.8], [-28.4, 32]], s, 1.6, 2.8, [hueco(0.6, x, y), hueco(0.6, PX - 11, 34), hueco(0.6, -28.8, 28.2)], 1.4, 0.2));
  return d.cil(T.fundicionClara, 1.5, 6.4, [-34.5, 34, 0], 'z', 28).cil(T.fundicionClara, 1.4, 6.4, [-28.8, 28.2, 0], 'z', 28);
}
export function atTiranteLink() { const d = new Moto(); lados((s) => placaZ(d, T.fundicionClara, [[-30.4, 29.6], [-27.4, 26.6], [-20, 28], [-20, 31], [-27, 30]], s, 3.3, 4.2, [hueco(0.55, -28.8, 28.2), hueco(0.55, -21, 29.4)], 1.2, 0.15)); return d; }
const PINON = [CIG[0] + EJES.secundario[0], CIG[1] + EJES.secundario[1]];
export function atCadena(maestro = false) { // 124 eslabones 525, corona de 42 y piñon de 16
  const d = new Moto(), pts = [], a = [RX, RY], ra = 10.62, b = PINON, rb = 4.07;
  const D = Math.hypot(b[0] - a[0], b[1] - a[1]), base = Math.atan2(b[1] - a[1], b[0] - a[0]), h = Math.acos((ra - rb) / D);
  const arco = (c, r, de, hasta) => { for (let i = 0; i <= 10; i++) pts.push(polar(r, de + (hasta - de) * i / 10, ...c)); };
  const recta = (p, q) => { for (let i = 1; i < 12; i++) pts.push([p[0] + (q[0] - p[0]) * i / 12, p[1] + (q[1] - p[1]) * i / 12]); };
  if (maestro) { const p = polar(rb, base - h, ...b), q = polar(ra, base - h, ...a), g = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, -11.35]; return d.en(g, [0, 0, THREE.MathUtils.radToDeg(Math.atan2(p[1] - q[1], p[0] - q[0]))], (e) => e.suave(T.laton, [2.4, 1.3, 0.12], [0, 0, 0], 0.05).cil(T.acero, 0.36, 1.7, [0.8, 0, 0.8], 'z', 12).cil(T.acero, 0.36, 1.7, [-0.8, 0, 0.8], 'z', 12)); }
  arco(a, ra, base + h, base + Math.PI * 2 - h); recta(pts.at(-1), polar(rb, base - h, ...b)); arco(b, rb, base - h, base + h); recta(pts.at(-1), pts[0]);
  return d.cadena(T.zinc, pts, 124, -10.55, 1.3, 1.35, 0.5);
}
export function atPatinCadena(que) {
  const d = new Moto();
  if (que === 'patin') return d.extr(T.hule, contorno([[PX + 4, PY + 3.6], [PX - 16, PY + 2.8], [PX - 16, PY + 2], [PX + 2.6, PY + 2.5], [PX + 3, PY - 2.4], [PX - 14, PY - 5.2], [PX - 14, PY - 6], [PX + 4, PY - 3.4]], 0.5), -13.9, -9.4);
  if (que === 'cubre') { const arco = (r, a, b) => Array.from({ length: 11 }, (_, i) => polar(r, rad(a + (b - a) * i / 10), RX, RY)); d.extr(T.plastico, contorno([[-44, 47.4], ...arco(13.8, 70, 132), ...arco(12.9, 132, 70), [-44, 46.4]], 0.4), -13.2, -9.2).extr(T.plastico, contorno([[-44, 47.4], ...arco(13.8, 70, 132), ...arco(11, 132, 70), [-44, 43]], 0.7), -13.6, -13.2); return d.perno([-50, 45.2, -13.6], '-z', 0.36); }
  return d.extr(T.plastico, contorno([[RX + 16, RY - 5], [RX + 8, RY - 8.4], [RX + 9, RY - 13], [RX + 16, RY - 10]], 1.2), -12, -9, 0.3); // caja guia
}
export function atAjusteCadena(s, que) { const d = new Moto(), z = s < 0 ? -12.8 : 10.8; return que === 'perno' ? d.cil(T.zinc, 0.4, 5, [RX - 5.4, RY, z], 'x', 14).cil(T.zinc, 0.7, 0.5, [RX - 8, RY, z], 'x', 6) : d.cil(T.zinc, 0.75, 0.6, [RX - 6.4, RY, z], 'x', 6); }

// ---------- Reposapies, pedales y pata ----------
const PIE = [-24, 33.6], PIE2 = [-47, 47];
export function atSoportePie(s) { // aluminio, con cubierta para el talon
  const d = new Moto();
  placaZ(d, T.fundicionClara, [[-19, 48.6], [-26, 52], [-30.4, 44], [-28, 34], [-24.6, 29.6], [-19.4, 30], [-17.6, 38]], s, 16.6, 17.8, [hueco(1.6, ...PIVOTE)], 2, 0.3);
  for (const y of [1.6, -1.6]) d.suave(T.fundicionClara, [3.4, 0.8, 3], [PIE[0], PIE[1] + y, s * 18.8], 0.25);
  return d.allen([-24.8, 49.4, s * 17.8], lado(s), 0.6).allen([-21, 31, s * 17.8], lado(s), 0.55);
}
export function atTaloneraPie(s) { return new Moto().extr(T.grisP, contorno([[-20, 47.6], [-26, 50.6], [-31.6, 45], [-30.4, 38], [-26.6, 40], [-20, 39]], 1.6), ...orden(s * 18, s * 18.6), 0.2).allen([-22.6, 45, s * 18.6], lado(s), 0.4); }
export function atEstribo(s, atras) { // dentado, para no resbalar con la bota mojada
  const [x, y] = atras ? PIE2 : PIE, d = new Moto(), z = atras ? 16.6 : 19, l = atras ? 8.4 : 9.6, w = atras ? 2.6 : 4.4;
  d.suave(T.fundicionClara, [2.4, 2.2, 2.4], [x, y, s * z], 0.4);
  lados((q) => { d.suave(T.fundicionClara, [0.5, 1.5, l], [x + q * w / 2, y, s * (z + l / 2 + 0.8)], 0.15); for (let i = 0; i < 7; i++) d.caja(T.fundicionClara, [0.45, 0.5, 0.6], [x + q * w / 2, y + 0.95, s * (z + 1.8 + i * l / 7.6)]); });
  for (let i = 0; i < 3; i++) d.suave(T.fundicionClara, [w, 1.2, 0.6], [x, y - 0.1, s * (z + 1.8 + i * l / 2.6)], 0.15);
  return d;
}
export function atHuleEstribo(s, atras) { const [x, y] = atras ? PIE2 : PIE, d = new Moto(), z = atras ? 16.6 : 19, l = atras ? 7.4 : 8; d.suave(T.hule, [atras ? 2 : 3.6, 1, l], [x, y + 0.5, s * (z + l / 2 + 1.6)], 0.3); for (let i = 0; i < 6; i++) d.suave(T.hule, [atras ? 1.9 : 3.4, 0.4, 0.5], [x, y + 1.05, s * (z + 2.4 + i * l / 6.6)], 0.1); return d; }
export function atSoporteAcomp(s) { const d = new Moto(); d.extr(T.subcuadro, conHuecos(contorno([[-52, 68], [-58, 67.6], [-52, 56], [-49, 45], [-45, 45], [-47.4, 56]], 1.4), hueco(0.5, -55.4, 65.6)), ...orden(s * 13.4, s * 14.4), 0.2); for (const y of [1.6, -1.6]) d.suave(T.subcuadro, [3, 0.8, 2.6], [PIE2[0], PIE2[1] + y, s * 15.4], 0.2); return d.allen([-55.4, 65.6, s * 14.4], lado(s), 0.55); }
export function atPedalFreno(que) {
  const d = new Moto();
  if (que === 'pedal') { d.buje(T.fundicionClara, 1.5, 0.75, 17.9, 20.4, [-22, 30]); tubo(d, [[-21.6, 29.6, 19.4], [-14, 26.4, 21.6], [-7, 26, 22.6], [-3, 27.6, 22.8]], 0.8, T.fundicionClara); return d.suave(T.fundicionClara, [3.6, 0.9, 3.8], [-1.6, 28.4, 22.8], 0.3); }
  if (que === 'brazo') return d.extr(T.zinc, conHuecos(contorno([[-23.4, 29.4], [-20.8, 30.4], [-26.6, 36.4], [-28.2, 35]], 0.6), hueco(0.7, -22, 30), hueco(0.3, -27, 35)), 20.5, 21);
  return d.tubo(T.zinc, [[-27, 35, 20.9], [-28.2, 37.6, 19.4], [-28.6, 39.4, 18.6]], 0.32, 12, 10);   // varilla
}
export function atPedalCambio(que) { // en la DCT es un accesorio de fabrica: aqui solo queda su tapon
  return new Moto().cil(T.hule, 1, 0.8, [0, 0, 0], 'z', 24).cil(T.hule, 0.7, 1.2, [0, 0, que === 'largo' ? 1 : 0.8], 'z', 20);
}
export function atPataLateral() {
  const d = new Moto();
  placaZ(d, T.cuadro, [[-5, 27], [0.6, 27], [0, 20.6], [-4.4, 20.6]], -1, 14.4, 15.2, [hueco(0.6, -2.4, 23.4)], 1);
  tubo(d, [[-2.6, 21.4, -15.8], [-12, 20.4, -17.2], [-26, 21, -19], [-32, 21.6, -19.6]], 1.25, T.cuadro);
  return d.en([-34, 21.8, -20], [0, 0, -84], (q) => q.suave(T.cuadro, [6, 0.8, 5], [0, 0, 0], 0.3));
}

// ---------- Radiadores: uno a cada lado, frente al motor ----------
const RADI = [24, 78, 13.6], GR = [0, 0, 16];
const enRad = (s, dibujar) => new Moto().en([RADI[0], RADI[1], s * RADI[2]], GR, dibujar);   // el aire entra por +x
export function atRadiador(s) {
  return enRad(s, (d) => {
    for (let i = 0; i < 34; i++) d.caja(T.panal, [2, 0.12, 9.6], [0, -12.4 + i * 0.75, 0]);
    for (let i = 0; i < 7; i++) d.suave(T.aluminio, [2.2, 25.4, 0.4], [0, 0, -4.5 + i * 1.5], 0.1);
    for (const y of [-14, 14]) d.suave(T.aluminio, [3, 3.4, 11], [0, y, 0], 0.7);
    d.cil(T.aluminio, 1.3, 2.4, [-2.2, s > 0 ? 14 : -14, -s * 3], 'x', 22).cil(T.aluminio, 1.1, 2.2, [-2.2, s > 0 ? -14 : 14, -s * 3], 'x', 22);
    if (s > 0) d.cil(T.aluminio, 1.7, 1.6, [0, 16.2, 2], 'y', 26);
    lados((q) => d.suave(T.aluminio, [1, 2.2, 1.2], [-0.4, q * 8, s * 5.8], 0.2));
  });
}
export function atTapaRadiador() { return enRad(1, (d) => { d.cil(T.zinc, 2.2, 0.7, [0, 17.3, 2], 'y', 30).cil(T.zinc, 1, 0.3, [0, 17.8, 2], 'y', 24); lados((q) => d.suave(T.zinc, [1.2, 0.3, 1.4], [0, 17.2, 2 + q * 2.2], 0.1)); }); }
export function atRejaRadiador(s) { return enRad(s, (d) => { for (let i = 0; i < 17; i++) for (let k = 0; k < 6; k++) d.en([1.7, -12 + i * 1.5, -4.1 + k * 1.6 + (i % 2) * 0.8], [0, 90, 0], (q) => q.extr(T.zinc, conHuecos(circulo(0.85), hueco(0.66)), -0.06, 0.06, 0, 6)); d.suave(T.plastico, [0.8, 27, 0.6], [1.6, 0, s * 5.4], 0.2).suave(T.plastico, [0.8, 27, 0.6], [1.6, 0, -s * 5.4], 0.2); }); }
export function atVentilador(s, que) {
  return enRad(s, (d) => {
    if (que === 'aro') { d.en([-3.2, 1, 0], [0, 90, 0], (q) => q.extr(T.plastico, conHuecos(rect(10.4, 18, 1), hueco(4.7)), -0.8, 0.8, 0.1)); for (const a of [0, 120, 240]) d.en([-4.2, 1, 0], [a, 0, 0], (q) => q.caja(T.plastico, [0.4, 4.6, 0.6], [0, 2.4, 0])); }
    else if (que === 'motor') d.cil(T.negro, 1.7, 2.4, [-5.2, 1, 0], 'x', 28).cil(T.aceroPulido, 0.3, 1.6, [-3.6, 1, 0], 'x', 12);
    else { d.cil(T.negro, 1.5, 1, [-3.2, 1, 0], 'x', 26); for (let i = 0; i < 7; i++) d.en([-3.2, 1, 0], [i * 360 / 7, 0, 0], (q) => q.suave(T.negro, [0.35, 3.2, 2], [0, 2.8, 0], 0.12, [0, 34, 0])); }
  });
}
export function atDesviador(s) { return enRad(s, (d) => d.suave(T.plastico, [5, 28, 0.5], [2.6, 0, s * 6.4], 0.2).suave(T.plastico, [0.5, 6, 6], [4.8, -11, s * 3.4], 0.2)); }
export function atDeposito(que) { // tanque de reserva del refrigerante
  const d = new Moto();
  if (que === 'tapa') return d.cil(T.negro, 1.5, 1, [0, 0, 0], 'y', 26).cil(T.negro, 0.35, 1, [1.4, 0, 0], 'x', 12);
  if (que === 'soporte') return d.suave(T.zinc, [5, 6, 0.3], [0, 0, 0], 0.1).perno([-1.6, 2, 0.15], '+z', 0.3).perno([1.6, -2, 0.15], '+z', 0.3);
  return d.suave(T.blanco, [6, 7.6, 4.4], [0, 0, 0], 1).cil(T.blanco, 1.3, 1.4, [-1, 4.4, 0], 'y', 24).cil(T.blanco, 0.4, 1.4, [2, -4.2, 0], 'y', 12);
}

// ---------- Admision: dos filtros y dos tomas, una a cada lado del tanque ----------
export function atCajaAire(que, s = 1) {
  const d = new Moto();
  if (que === 'caja') { d.suave(T.plastico, [15, 9, 13], [-4, 84, 0], 2); lados((q) => d.suave(T.plastico, [11, 7, 5.6], [5, 86, q * 7], 1.2)); for (const z of [-5.3, 5.3]) d.cil(T.plastico, 2.7, 3, [-2.4, 79, z], 'y', 30); return d.cil(T.plastico, 0.8, 2, [-10, 80, 4], 'y', 16); }
  if (que === 'toma') return d.tubo(T.plastico, [[9, 87, s * 8.4], [16, 88.6, s * 9.4], [23, 90, s * 9]], 2.6, 24, 24).suave(T.plastico, [2.4, 6, 6], [23.6, 90, s * 9], 0.8);
  if (que === 'tapa') { d.extr(T.plastico, contorno([[-0.6, 81.8], [10.6, 82.6], [11, 90], [0, 90.4]], 1.4), ...orden(s * 10, s * 11), 0.3); for (const [x, y] of [[0.6, 83], [9.6, 83.8], [9.8, 89], [0.8, 89.4]]) d.allen([x, y, s * 11], lado(s), 0.28); return d; }
  if (que === 'sello') return d.tubo(T.espuma, contorno([[-0.2, 82.2], [10.2, 83], [10.6, 89.6], [0.4, 90]], 1.2).getSpacedPoints(50).map((p) => [p.x, p.y, s * 9.9]), 0.16, 100, 6);
  d.suave(T.negro, [9.6, 6.4, 0.8], [5, 86, s * 9.3], 0.3); for (let i = 0; i < 18; i++) d.caja(T.beige, [0.14, 5.6, 2], [0.8 + i * 0.5, 86, s * 8], [0, i % 2 ? 10 : -10, 0]); return d;
}
export function atConector() { return redonda().torno(T.hule, [[2.55, 0], [3.1, 0], [3.1, 0.8], [2.8, 1], [3.1, 1.6], [2.8, 2], [3, 3.6], [2.55, 3.6], [2.55, 0]].reverse(), [0, 0, 0], 'y', 34); }

// ---------- Escape ----------
const TAPON = (z) => [CIG[0] + 13.3, CIG[1] + 22.4, z];
export function atCodos() { // dos tubos que se juntan debajo del motor
  const d = new Moto();
  for (const z of [-5.3, 5.3]) {
    const [x, y] = TAPON(z), s = Math.sign(z);
    d.tubo(T.inox, [[x - 1.4, y + 0.3, z], [x + 4, y - 1.6, z], [x + 6.4, y - 8, z * 1.1], [31.6, 50, s * 5.6], [31.4, 39, s * 5.4], [28.4, 30.4, s * 5], [20, 26, 6 + s * 2.6], [8, 25.2, 10 + s * 1.4]], 1.95, 130, 24);
    d.en([x, y, z], [0, 90, 0], (q) => q.extr(T.hierro, conHuecos(contorno([[-4, -1.6], [0, -2.7], [4, -1.6], [4, 1.6], [0, 2.7], [-4, 1.6]], 1), hueco(1.9)), -0.4, 0.4, 0.1));
  }
  d.piel(T.inox, [[10, 25, 8.4, 2.2], [4, 24.8, 9, 2.6], [-8, 24.8, 9.4, 2.6], [-14, 23.4, 6, 2.6], [-20, 25.4, 5, 2.5]].map(([x, y, w, h], i) => anillo(x, y, w, h, h, 2.4, 36, 10 + i * 1.6)));  // catalizador
  d.cil(T.zinc, 1, 1, [31.5, 45, 7.6], 'z', 6).cil(T.zinc, 1, 1, [31.5, 45, -7.6], 'z', 6);
  d.cajas = [[34, 46, 9, 5, 34, 5], [34, 46, -9, 5, 34, 5], [4, 23.4, 11, 50, 5, 9]];
  return d;
}
const MOF = [[-38, 34, 19.6], [-91, 59, 21.4]];
export function atTuboMedio() { return new Moto().tubo(T.inoxAzul, [[-19, 25.2, 16.2], [-26, 27, 18.4], [-32, 30.4, 19.4], [-39, 34.4, 19.6]], 2.3, 50, 26); }
const ovalo = (y, w, h, e = 2.6) => anillo(0, 0, w, h / 2, h / 2, e, 44).map(([, a, b]) => [-a, y, b]);
export function atMofle() {
  const d = new Moto();
  entre(d, ...MOF, (q, D) => {
    q.piel(T.inox, [ovalo(0, 5, 5, 2), ovalo(3, 6.4, 7.4, 2.2), ovalo(9, 9.8, 12.4), ovalo(16, 11.4, 14.4), ovalo(D - 6, 12, 15)]);
    q.suave(T.inox, [2.4, 4, 0.6], [6.8, D * 0.62, -2], 0.2).buje(T.inox, 1.6, 1.2, D - 7, D + 0.8, [1.6, 0], 'y');
  });
  d.cajas = [[-64, 46, 20.6, 50, 26, 12]];
  return d;
}
export function atTapaMofle() { const d = new Moto(); return entre(d, ...MOF, (q, D) => { q.piel(T.mofle, [ovalo(D - 7, 12.3, 15.3), ovalo(D - 2.6, 12.2, 15), ovalo(D - 0.4, 10.8, 13.4), ovalo(D, 9.4, 12)]).cil(T.negroMate, 1.7, 0.5, [1.6, D + 0.1, 0], 'y', 28).buje(T.cromoDoble, 2.1, 1.7, D - 0.2, D + 0.6, [1.6, 0], 'y'); lados((s) => q.allen([-4, D + 0.05, s * 3], '+y', 0.36)); }); }
const media = (q, m, tramos) => q.piel(m, tramos.map(([y, w, h, a0 = -80, a1 = 80]) => Array.from({ length: 21 }, (_, i) => { const t = rad(a0 + (a1 - a0) * i / 20); return [-Math.sign(Math.sin(t)) * Math.abs(Math.sin(t)) ** 0.8 * h / 2, y, Math.sign(Math.cos(t)) * Math.abs(Math.cos(t)) ** 0.8 * w / 2]; }).reverse()), { tapas: false, cerrada: false });
export function atCubreMofle(que) { // protectores contra el calor
  const d = new Moto();
  if (que === 'mofle') return entre(d, ...MOF, (q) => { media(q, T.mofle, [[-5, 7, 7.6], [2, 8.6, 10], [9, 11.4, 14], [16, 12.6, 15.6], [20, 12.8, 15.8, -80, 10]]); q.allen([0, 6, 5.2], '+z', 0.36).allen([2.6, 15, 6], '+z', 0.36); });
  if (que === 'medio') return d.piel(T.mofle, [[-17, 26, 15.6, 7], [-25, 27.4, 18, 8], [-33, 31.6, 19.4, 9], [-40, 35.4, 19.8, 9.4]].map(([x, y, z, w]) => Array.from({ length: 19 }, (_, i) => { const t = rad(-95 + 190 * i / 18); return [x, y + Math.sin(t) * w / 2, z + Math.cos(t) * w / 2]; })), { tapas: false, cerrada: false });
  if (que === 'catalizador') return d.piel(T.aluPlaca, [[8, 23.2, 14.6, 5], [-2, 22.8, 16, 6], [-14, 23.2, 18, 6]].map(([x, y, z, w]) => Array.from({ length: 13 }, (_, i) => { const t = rad(-80 + 160 * i / 12); return [x, y + Math.sin(t) * w / 2, z - 2 + Math.cos(t) * 2.4]; })), { tapas: false, cerrada: false });
  return d.suave(T.mofle, [6, 5, 0.5], [0, 0, 0], 0.2).allen([1.6, 1.4, 0.25], '+z', 0.3).allen([-1.6, -1.4, 0.25], '+z', 0.3);
}
export function atChispas(k) { const d = redonda(); return d.buje(T.acero, 1.5 - k * 0.3, 1.36 - k * 0.3, 0, 7 - k * 1.4, [0, 0], 'y').aro(T.acero, 1.5 - k * 0.3, 0.16, [0, 0, 0], 'y'); }
export function atBandaMofle() { const d = new Moto(); return entre(d, ...MOF, (q) => q.buje(T.zinc, 2.95, 2.65, -1.6, 0.6, [0, 0], 'y').suave(T.zinc, [1.4, 2, 1.4], [3.4, -0.4, 0], 0.2).perno([3.4, -0.4, 0.7], '+z', 0.38)); }
export function atValvulaEscape(que) { // cambia el sonido segun las vueltas
  const d = new Moto();
  if (que === 'polea') return redonda().buje(T.zinc, 2, 0.4, 0, 0.5).buje(T.zinc, 1.7, 0.4, 0.5, 0.8);
  if (que === 'tapa') return d.suave(T.negro, [6, 6, 0.6], [0, 0, 0], 0.4).allen([2.2, 2.2, 0.3], '+z', 0.3).allen([-2.2, -2.2, 0.3], '+z', 0.3);
  return d.suave(T.negro, [6, 6.4, 3.6], [0, 0, 0], 0.7).cil(T.negro, 2, 1, [0, 0, 2.2], 'z', 26).suave(T.negro, [2.4, 1.6, 1.4], [0, -3.6, 0], 0.2);
}

// ---------- Protector de carter y defensas ----------
const PLACA = [ // cortes de costado a costado, de atras a adelante: x, y de abajo, y de la orilla, media anchura
  [-7, 21.7, 26.6, 15.6], [3, 21.4, 28.2, 19.6], [9, 21.3, 31.6, 22.8], [15.5, 21.8, 38.6, 24.6], [21, 24.6, 47.6, 24.8], [28, 29.4, 47.4, 21.6], [34.6, 36, 45, 14]];
export function atProtectorCarter() { // plancha de aluminio con ventanas
  const d = new Moto();
  const corte = ([x, y, o, w]) => { const m = [[1, o], [1.01, y + (o - y) * 0.55], [0.95, y + (o - y) * 0.2 + 0.6], [0.74, y + 0.4], [0.5, y], [0, y]].map(([k, v]) => [x, v, -w * k]); return new THREE.CatmullRomCurve3([...m, ...m.slice(0, -1).reverse().map(([a, b, c]) => [a, b, -c])].map((p) => new THREE.Vector3(...p)), false, 'centripetal').getSpacedPoints(48).map((p) => p.toArray()); };
  d.piel(T.aluPlaca, PLACA.map(corte), { tapas: false, cerrada: false });
  lados((s) => {
    for (const [x, y, z, g, l] of [[12.4, 28.6, 19.2, 34, 9], [20.6, 36.4, 20.8, 38, 9.4]]) d.suave(T.negroMate, [l, 2, 0.5], [x, y, s * (z + 3.95)], 0.2, [0, 0, g]);
    d.suave(T.aluPlaca, [17, 1.1, 0.8], [17.4, 31.8, s * 24.4], 0.3, [0, 0, 37]).allen([-2.4, 25, s * 16.9], lado(s), 0.5).cil(T.zinc, 1.4, 0.4, [25.4, 44, s * 22.8], 'z', 26).allen([25.4, 44, s * 23], lado(s), 0.7);
  });
  for (let i = 0; i < 3; i++) d.suave(T.negroMate, [4.6, 0.3, 1.8], [2 + i * 5.4, 21.8, 0], 0.12);
  d.cajas = [[6, 22.6, 0, 26, 2, 28], [18, 33, 16.8, 24, 16, 2], [18, 33, -16.8, 24, 16, 2]];
  return d;
}
export function atBarraMotor(s) { const d = new Moto(); tubo(d, [[30, 57, s * 8], [28, 57.4, s * 15], [19, 54.4, s * 24], [6, 45, s * 27.4], [1.6, 40, s * 27], [2.4, 34, s * 24], [5.4, 30, s * 22], [8, 27.6, s * 19.4]], 1.25, T.inox); tubo(d, [[19, 54.2, s * 24.2], [11, 54.6, s * 26], [5.4, 52, s * 27.2], [2, 41, s * 27]], 1.05, T.inox); d.cajas = [[14, 48, s * 23, 24, 12, 8]]; return d; }

// Caballete de taller: sostiene la moto mientras se arma, no es de la moto.
export function atBancoMoto() {
  const d = new Moto();
  d.suave(T.gris, [46, 1.6, 34], [0, 0.8, 0], 0.5);
  lados((s) => d.suave(T.gris, [3, 21, 2.6], [-14, 11.4, s * 13.6], 0.4).suave(T.gris, [3, 21, 2.6], [2, 11.4, s * 13.6], 0.4));
  return d;
}
export function atEtiqueta(clave) { return new Moto().lamina(impreso(`africa-etq-${clave}`, 256, 128, (c, w, h) => { c.fillStyle = '#c9cccf'; c.fillRect(0, 0, w, h); texto(c, clave === 'vin' ? 'HONDA' : 'SHOWA', w / 2, 44, 46, '#17181a', { alinear: 'center', peso: 800 }); texto(c, clave === 'vin' ? 'CRF1100L4D' : 'EERA', w / 2, 94, 30, '#17181a', { alinear: 'center' }); }, { metalness: 0.4 }), 4, 2, [0, 0, 0], '+z'); }
