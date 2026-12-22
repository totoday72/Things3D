// Cuadro, suspension trasera, apoyos y carroceria. Coordenadas de la moto completa.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { tinta } from './../pintura.js';
import { Moto, P, contorno, rect, circulo, hueco, conHuecos, encoger, polar, anillo, aMoto, rad, EJE_TRASERO } from './forma.js';

export const PIVOTE = [-17.2, 31.5];
export const AMORT = { arriba: [-49, 63], abajo: [-57.5, 32.6], z: 12.2 };

const doble = (f) => { for (const s of [-1, 1]) f(s); };

export function cuadro() {
  const d = new Moto();
  const m = P.cuadro;
  // Tubo de direccion
  const a = aMoto('dir', [0, 66]), b = aMoto('dir', [0, 83.5]);
  d.tubo(m, [a, b], 2.5, 2, 28);
  for (const p of [[a, aMoto('dir', [0, 68])], [aMoto('dir', [0, 81.5]), b]]) d.tubo(m, p, 2.85, 2, 28);
  // Espina dorsal y tubo delantero
  d.tubo(m, [[37.6, 71.5, 0], [22, 67, 0], [12, 64.2, 0], [3, 62, 0]], 2.05, 40, 18).cil(m, 1.7, 9, [3, 61.9, 0], 'z', 18);
  d.tubo(m, [[40.6, 64.5, 0], [35, 56, 0], [27.5, 44, 0], [20.4, 34.5, 0]], 1.75, 30, 18);
  d.tubo(m, [[33.5, 54, 0], [26, 60, 0], [18, 66, 0]], 1.1, 12, 12);
  d.extr(m, contorno([[41.5, 63], [35.5, 73], [26, 68.6], [33, 55]], 2), -0.35, 0.35);
  // Placas donde se atornillan motor, basculante y reposapies
  doble((s) => {
    // La espina se abre en dos para dejar pasar la admision
    d.tubo(m, [[3, 61.9, s * 3.6], [-3, 60.4, s * 5.4], [-9, 56.6, s * 6.6], [-14.5, 49, s * 7], [-17, 38, s * 6.8], [-17.4, 26, s * 6.8]], 1.45, 50, 14);
    d.extr(m, conHuecos(contorno([[-12.4, 40], [-14.6, 44], [-19.5, 42], [-20.4, 24], [-16, 21.4], [-11.6, 24.4], [-12.2, 30]], 1.6), hueco(1, ...PIVOTE)), s > 0 ? 6.6 : -7.1, s > 0 ? 7.1 : -6.6, 0.1);
    d.cil(m, 1.3, 9.6, [-17.2, 23.6, s * 2], 'z', 16);
    d.extr(m, conHuecos(contorno([[18.6, 30], [23, 36], [20.6, 39.5], [15.4, 37.2], [15.4, 31]], 1), hueco(0.5, 17, 36)), s * 2 - 0.2, s * 2 + 0.2);
    // Rieles del asiento y tirantes
    d.tubo(m, [[0, 60.8, s * 1.6], [-7, 62.4, s * 7], [-20, 63.6, s * 9.4], [-50, 66, s * 9.8], [-74, 69.4, s * 9.4], [-86, 71, s * 7.4]], 1.25, 50, 14);
    d.tubo(m, [[-16.6, 42, s * 7], [-22, 46, s * 8.8], [-36, 56, s * 9.8], [-50, 65.4, s * 9.8]], 1.1, 30, 12);
    d.cil(m, 0.75, 3.4, [AMORT.arriba[0], AMORT.arriba[1], s * 11.2], 'z', 16).cil(m, 1.7, 0.4, [AMORT.arriba[0], AMORT.arriba[1], s * 10], 'z', 20);
    d.caja(m, [5, 5, 0.4], [AMORT.arriba[0], 64, s * 9.6]);
  });
  d.cil(m, 1.1, 19, [-34, 64.7, 0], 'z', 14).cil(m, 1.1, 19, [-62, 67.4, 0], 'z', 14).tubo(m, [[-86, 71, -7.4], [-88.4, 71.2, 0], [-86, 71, 7.4]], 1.25, 14, 14);
  d.cil(m, 1, 14, [-17.2, 42, 0], 'z', 14);
  // Soportes de tanque, bobina y bocina
  d.cil(m, 0.7, 9, [28, 69, 0], 'z', 12).suave(m, [4, 0.4, 3], [18, 62.8, 0], 0.1).suave(m, [0.4, 4, 2.4], [42, 58, 0], 0.1);
  // Apoyo del caballete lateral, a la izquierda
  d.extr(m, conHuecos(contorno([[-13, 25], [-8.4, 24], [-7, 20], [-10.4, 19], [-14, 21]], 0.8), hueco(0.5, -9.2, 21)), -8.4, -7.9).tubo(m, [[-13, 24, -7], [-13, 23, -8]], 0.8, 4, 10);
  d.cajas = [[8, 64, 0, 60, 6, 4], [-50, 66, 0, 72, 4, 20], [-17, 36, 0, 5, 26, 14], [38, 68, 0, 7, 16, 5], [30, 48, 0, 8, 22, 3]];
  return d;
}

export function soporteMotor(i) {
  const d = new Moto();
  if (i === 1) { // delantero
    doble((s) => d.extr(P.cuadro, conHuecos(contorno([[12.6, 39.6], [18.4, 38.4], [18.6, 34.2], [12.2, 36.2]], 0.9), hueco(0.5, 13.6, 37.9), hueco(0.5, 17, 36)), s * 3 - 0.2, s * 3 + 0.2).perno([13.6, 37.9, s * 3.2], s > 0 ? '+z' : '-z', 0.5).perno([17, 36, s * 3.2], s > 0 ? '+z' : '-z', 0.5));
  } else {       // inferior
    doble((s) => d.extr(P.cuadro, conHuecos(contorno([[11.6, 30], [14.6, 29], [20.4, 33.6], [18.4, 35], [14, 32]], 0.7), hueco(0.5, 13, 28.8 + 1.2)), s * 3.6 - 0.2, s * 3.6 + 0.2).perno([13, 30.2, s * 3.8], s > 0 ? '+z' : '-z', 0.5));
  }
  return d;
}

// ---------- Suspension trasera ----------
export function basculante() {
  const d = new Moto(), [rx, ry] = EJE_TRASERO, [px, py] = PIVOTE;
  d.buje(P.cuadro, 1.9, 1.35, -6.3, 6.3, PIVOTE);
  doble((s) => {
    d.tubo(P.cuadro, [[px, py, s * 5], [px - 5, py - 0.4, s * 7.4], [px - 12, py - 0.8, s * 9.6], [rx + 6, ry + 0.2, s * 10.4]], 1.55, 40, 16);
    const z = s * 10.4;
    d.extr(P.cuadro, conHuecos(contorno([[rx + 7, ry + 1.7], [rx + 7, ry - 1.7], [rx - 4.6, ry - 1.8], [rx - 4.6, ry + 1.8]], 0.7), new THREE.Path(rect(5.4, 1.5, 0.7, rx, ry).getPoints(8).reverse())), z - 0.35, z + 0.35, 0.05);
    d.extr(P.cuadro, contorno([[rx + 9.6, ry + 1], [rx + 1.4, ry + 1.2], [rx + 2.6, ry + 4.8], [rx + 5.6, ry + 4.8]], 0.8), z - 0.3, z + 0.3).cil(P.zinc, 0.7, 4.4, [AMORT.abajo[0], AMORT.abajo[1], s * 12], 'z', 16);
  });
  d.cil(P.cuadro, 1.3, 15.6, [px - 8.6, py - 0.5, 0], 'z', 14);
  d.extr(P.cuadro, conHuecos(contorno([[px - 18, py - 1], [px - 24, py - 1.2], [px - 22, py - 5], [px - 19.6, py - 5]], 0.8), hueco(0.45, px - 21, py - 4)), 7.2, 7.7).caja(P.cuadro, [3, 1.2, 3], [px - 21, py - 1.4, 8.6]);
  d.cajas = [[-38, 30.4, 10, 46, 4, 3], [-38, 30.4, -10, 46, 4, 3], [px, py, 0, 4, 4, 12]];
  return d;
}
export function bujeBasculante() { const d = new Moto(); return d.torno(P.hule, [[0.85, 0], [2, 0], [2, 0.4], [1.33, 0.4], [1.33, 3], [0.85, 3], [0.85, 0]], [0, 0, 0], 'z', 28); }
export function ejePivote() { return new Moto().cil(P.zinc, 0.8, 16.4, [0, 0, 0], 'z', 20).cil(P.zinc, 1.35, 0.9, [0, 0, 8.4], 'z', 6).cil(P.zinc, 1.35, 1, [0, 0, -8.1], 'z', 6); }
export function amortiguador() {
  const d = new Moto(); // y de la oreja inferior a la superior
  const L = Math.hypot(AMORT.arriba[0] - AMORT.abajo[0], AMORT.arriba[1] - AMORT.abajo[1]);
  for (const y of [0, L]) d.buje(P.cuadro, 1.6, 1.05, -1.2, 1.2, [0, y]).buje(P.hule, 1.05, 0.75, -1.3, 1.3, [0, y]);
  d.cil(P.cuadro, 1.9, 9, [0, 6, 0], 'y', 28).cil(P.aceroPulido, 0.62, 12, [0, 16, 0], 'y', 18);
  d.torno(P.cuadro, [[0, 4.6], [3.1, 4.6], [3.1, 5.2], [1.9, 5.6]], [0, 0, 0], 'y', 32).torno(P.cuadro, [[0, L - 3.2], [3, L - 3.2], [3, L - 2.6], [1.7, L - 1.2], [0, L - 1.2]], [0, 0, 0], 'y', 32);
  d.cil(P.hule, 1.2, 2.4, [0, L - 4.6, 0], 'y', 16);
  return d.resorte(P.oscuroMetal, 2.55, 5.2, L - 3.2, 10.5, 0.42);
}
export const largoAmort = Math.hypot(AMORT.arriba[0] - AMORT.abajo[0], AMORT.arriba[1] - AMORT.abajo[1]);

// ---------- Cubrecadena ----------
export function cubrecadena(cual) {
  const d = new Moto(), [rx, ry] = EJE_TRASERO;
  if (cual === 1) { // tramo superior
    const arco = (r, a, b) => Array.from({ length: 13 }, (_, i) => polar(r, rad(a + (b - a) * i / 12), rx, ry));
    const arriba = [[-15, 39.6], ...arco(11, 80, 190)], abajo = [...arco(9.9, 190, 80), [-15, 38.5]];
    d.extr(P.plastico, contorno([...arriba, ...abajo], 0.4), -8.6, -4.9);
    d.extr(P.plastico, contorno([[-15, 39.6], ...arco(11, 80, 190), ...arco(6.4, 190, 80), [-15, 35.4]], 0.6), -8.8, -8.5);
    d.perno([-20, 38, -8.8], '-z', 0.4).perno([rx - 4, ry + 8.8, -8.8], '-z', 0.4);
  } else {
    d.extr(P.plastico, contorno([[-22, 27.6], [-52, 23], [-60, 18.6], [-60, 17.6], [-51, 21.6], [-22, 26.4]], 0.5), -8.6, -4.9);
    d.extr(P.plastico, contorno([[-22, 30], [-50, 26.4], [-60, 21.6], [-60, 17.6], [-51, 21.6], [-22, 26.4]], 0.8), -8.8, -8.5).perno([-26, 28, -8.8], '-z', 0.4).perno([-48, 24.6, -8.8], '-z', 0.4);
  }
  return d;
}

// ---------- Caballetes, pedal y reposapies ----------
export function caballeteCentral() {
  const d = new Moto();
  doble((s) => {
    d.tubo(P.cuadro, [[-16.6, 22.4, s * 7.8], [-19.6, 14, s * 9.4], [-23, 3.6, s * 12.4], [-24, 1, s * 14.4]], 1.25, 24, 14);
    d.suave(P.cuadro, [6, 0.8, 4], [-24.4, 0.5, s * 15.4], 0.3).buje(P.cuadro, 1.6, 0.9, s * 7.8 - 1.2, s * 7.8 + 1.2, [-16.6, 22.4]);
  });
  d.cil(P.cuadro, 1.1, 19, [-19.8, 13.4, 0], 'z', 14);
  return d.tubo(P.cuadro, [[-23, 4, -12.6], [-30, 5.4, -14.4], [-34, 6.6, -17]], 0.8, 14, 12).cil(P.hule, 1.1, 2, [-34, 6.7, -17.4], 'z', 14);
}
export function ejeCaballete() { return new Moto().cil(P.zinc, 0.85, 19, [-16.6, 22.4, 0], 'z', 18).cil(P.zinc, 0.16, 2.6, [-16.6, 22.4, 9], 'y', 8); }
export function resorteTension(l, r = 0.75) {
  const d = new Moto();
  d.resorte(P.oscuroMetal, r, 1.6, l - 1.6, (l - 3) / 0.42, 0.17);
  for (const y of [0.8, l - 0.8]) d.aro(P.oscuroMetal, 0.7, 0.16, [0, y, 0], 'z', 18);
  return d;
}
export function caballeteLateral() {
  const d = new Moto();
  d.extr(P.cuadro, conHuecos(contorno([[-11, 22.4], [-7.6, 22], [-7.4, 18.6], [-10.4, 18]], 0.7), hueco(0.5, -9.2, 21)), -9.3, -8.6).perno([-9.2, 21, -9.3], '-z', 0.6);
  // Recogido hacia atras
  d.tubo(P.cuadro, [[-9.4, 19.4, -9], [-15, 17.6, -11.4], [-27, 16.2, -13], [-33, 15.4, -14.2]], 1.05, 26, 14);
  d.en([-34, 15.4, -14.6], [0, 0, -78], (q) => q.suave(P.cuadro, [5, 0.6, 4], [0, 0, 0], 0.25));
  return d.tubo(P.cuadro, [[-27, 16.2, -13], [-27.6, 16, -16.4]], 0.55, 6, 10);
}
export function pedalFreno() {
  const d = new Moto();
  d.buje(P.cuadro, 1.5, 0.95, 9.8, 12.6, [-16.6, 22.4]);
  d.tubo(P.cuadro, [[-16, 21.6, 11.4], [-8, 18.6, 13], [2, 19.2, 14.2], [10, 23.4, 14.8], [14, 24.8, 14.8]], 0.75, 40, 12);
  d.suave(P.cuadro, [5, 0.8, 4.2], [15.2, 25.2, 15.6], 0.25, [0, 0, 12]);
  for (let i = 0; i < 4; i++) d.caja(P.cuadro, [0.35, 0.4, 3.8], [13.6 + i * 1.1, 25.35 + i * 0.23, 15.6], [0, 0, 12]);
  return d.extr(P.cuadro, conHuecos(contorno([[-17.6, 22.6], [-15.6, 22.6], [-15.4, 28.6], [-17, 28.6]], 0.6), hueco(0.4, -16.2, 27.6)), 10.6, 11.1);
}
export function resorteTorsion(r = 1.7) { return new Moto().en([0, 0, 0], [90, 0, 0], (d) => d.resorte(P.oscuroMetal, r, 0, 1.4, 4, 0.16)).cil(P.oscuroMetal, 0.16, 3.4, [r, 1.6, 0.2], 'y', 8); }
export function varillaFreno() {
  const d = new Moto();
  const p = [[-16.2, 27.6, 10.4], [-30, 24.6, 11.6], [-50, 20, 11.8], [-60, 18.6, 9.2], [-65.6, 18.8, 7.6]];
  d.tubo(P.zinc, p, 0.36, 50, 10);
  for (let i = 0; i < 9; i++) d.aro(P.zinc, 0.36, 0.05, [-62.8 - i * 0.3, 18.72, 8.4 - i * 0.09], 'x', 12);
  return d.cil(P.zinc, 0.5, 1.8, [-16.2, 27.6, 10.9], 'z', 14);
}
export function resorteVarilla() { return new Moto().en([0, 0, 0], [0, 0, 90], (d) => d.resorte(P.oscuroMetal, 0.6, 0, 3.4, 7, 0.1)); }
export function perilla() { return new Moto().cil(P.zinc, 0.55, 1.8, [0, 0, 0], 'z', 14).cil(P.zinc, 0.75, 1.3, [-1.2, 0, 0], 'x', 6); }

export function reposapies() { // una sola barra que cruza bajo el motor
  const d = new Moto();
  d.tubo(P.cuadro, [[-7, 21.8, -21], [-7, 21.8, -11], [-7, 20.4, -8], [-7, 20.4, 8], [-7, 21.8, 11], [-7, 21.8, 21]], 1.05, 60, 14);
  doble((s) => d.extr(P.cuadro, conHuecos(contorno([[-10, 20], [-4, 20], [-4, 26], [-10, 26]], 0.8), hueco(0.5, -8.4, 24.4), hueco(0.5, -5.6, 24.4)), s * 6.4 - 0.3, s * 6.4 + 0.3).perno([-8.4, 24.4, s * 6.7], s > 0 ? '+z' : '-z', 0.5).perno([-5.6, 24.4, s * 6.7], s > 0 ? '+z' : '-z', 0.5));
  d.cajas = [[-7, 21.4, 0, 2.4, 3, 42]];
  return d;
}
export function huleReposapies(s, x = -7, y = 21.8, z = 16.6, l = 9.4) {
  const d = new Moto();
  d.suave(P.hule, [3.9, 2.7, l], [x, y, s * z], 0.6);
  for (let i = 0; i < 8; i++) d.suave(P.hule, [4.1, 0.5, 0.5], [x, y + 1.35, s * z - l / 2 + 0.8 + i * (l - 1.6) / 7], 0.1);
  return d.cil(P.hule, 2.1, 0.8, [x, y, s * (z + l / 2)], 'z', 20);
}
// Soporte lateral con el reposapies plegable del acompañante.
// Armazon de tubo: apoya el pie del acompañante y lo aleja de la rueda y del amortiguador.
export function protectorPie(s) {
  const d = new Moto(), m = P.cuadro;
  d.tubo(m, [[-59.4, 63.4, s * 11.6], [-63, 54, s * 14.6], [-69, 39.4, s * 17.4], [-71, 35.6, s * 18], [-68, 34.8, s * 19.6], [-52, 34.8, s * 20.4], [-36, 34.9, s * 19.6], [-31.6, 36.4, s * 18], [-31, 41, s * 15.4], [-34, 50, s * 12.6], [-37, 55.4, s * 11]], 0.8, 110, 14);
  for (const [z, x] of [[17.4, -69], [14.9, -46]]) d.tubo(m, [[x, 34.8, s * z], [-33, 34.9, s * z]], 0.55, 4, 12);
  d.cil(m, 0.55, 6, [-46, 34.8, s * 17.4], 'z', 12).cil(m, 0.55, 5.4, [-34, 34.9, s * 16.8], 'z', 12);
  d.tubo(m, [[-34, 34.9, s * 15], [-28, 36.4, s * 13], [-22, 39.4, s * 11.8]], 0.7, 14, 12);
  d.extr(m, conHuecos(contorno([[-19.6, 41.8], [-21.6, 42.6], [-24.6, 38.6], [-22.4, 36.6]], 0.7), hueco(0.42, -20.8, 40.6), hueco(0.42, -22.2, 38)), s * 11.8 - 0.3, s * 11.8 + 0.3, 0.1);
  d.extr(m, contorno([[-61, 65.4], [-57.6, 65.4], [-57.6, 62], [-61, 62]], 0.8), s * 10.9 - 0.3, s * 10.9 + 0.3);
  return d.perno([-59.4, 63.8, s * 11.4], s > 0 ? '+z' : '-z', 0.5);
}
export function refuerzoPie(s) { return new Moto().extr(P.zinc, conHuecos(contorno([[-19.4, 41.4], [-21.4, 42.4], [-23.6, 38], [-21.4, 36.4]], 0.7), hueco(0.45, -20.8, 40.6), hueco(0.45, -22.2, 38)), s * 11 - 0.25, s * 11 + 0.25).perno([-20.8, 40.6, s * 12.2], s > 0 ? '+z' : '-z', 0.45).perno([-22.2, 38, s * 12.2], s > 0 ? '+z' : '-z', 0.45); }

// ---------- Tanque, asiento y carroceria ----------
// Seccion del tanque: ancho, techo y fondo en cada x.
const TANQUE = [[-21.5, 68, 6, 1.6, 1.6], [-19, 69, 12, 3.4, 3], [-14, 71.4, 16.4, 6, 4.6], [-7, 73.6, 19.4, 10.4, 6], [2, 74.6, 22, 12.4, 9.6], [10, 74.6, 23, 12.7, 10.2],
  [18, 74.4, 22.4, 11.6, 9.6], [25, 74, 19, 9.4, 7.6], [29, 73.8, 13.6, 6.6, 5.4], [31, 73.6, 6, 3.4, 2.6]];
export function tanque() {
  const d = new Moto();
  d.piel(P.negroBrillante, TANQUE.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 2.7, 48)));
  // Tunel para la espina del cuadro y pestaña de union
  d.suave(P.cuadro, [28, 6, 6], [10, 64.8, 0], 1);
  d.piel(P.negroBrillante, TANQUE.slice(1, -1).map(([x, y, w]) => anillo(x, y - 3, w + 0.5, 0.25, 0.25, 6, 48)));
  d.cil(P.cuadro, 3.4, 0.8, [10.6, 87.2, 0], 'y', 32);
  d.extr(P.cuadro, conHuecos(rect(5, 3, 0.6, -10.6, 67.6), hueco(0.6, -10.6, 67.6)), -1.8, 1.8);
  d.cil(P.zinc, 0.8, 6, [4, 64.4, -5.6], 'y', 14);
  return d;
}
export function tapaTanque() {
  const d = new Moto(); d.redonda = true;
  d.tornoSuave(P.cromo, [[0, 0], [3.6, 0], [3.8, 0.3], [3.8, 0.9], [3.4, 1.4], [0, 1.6]], [0, 0, 0], 'y', 44);
  return d.suave(P.negro, [2.6, 0.5, 1.6], [0.2, 1.65, 0], 0.2).cil(P.cromo, 0.6, 0.3, [0.4, 1.95, 0], 'y', 20).caja(P.negroMate, [0.7, 0.05, 0.14], [0.4, 2.12, 0]).cil(P.zinc, 2.3, 1.6, [0, -0.8, 0], 'y', 28);
}
export function grifo() {
  const d = new Moto();
  d.suave(P.aluminio, [3, 2.6, 2.4], [0, -1.6, 0], 0.4).cil(P.zinc, 1.1, 0.8, [0, 0, 0], 'y', 6).cil(P.aluminio, 1, 1.4, [0, -3.4, 0], 'y', 20);
  d.cil(P.negro, 1.1, 0.9, [0, -1.6, -1.6], 'z', 22).suave(P.negro, [0.9, 3.4, 0.6], [0, -2.8, -2], 0.2);
  return d.cil(P.cobre, 0.35, 2, [-2, -2.2, 0], 'x', 12).cil(malla2(), 0.5, 4, [0, 2.4, 0], 'y', 14);
}
const malla2 = () => impreso('moto-malla2', 64, 128, (c) => { c.fillStyle = '#c9b98a'; c.fillRect(0, 0, 64, 128); c.fillStyle = '#6b5f3c'; for (let i = 0; i < 64; i += 6) for (let j = 0; j < 128; j += 6) c.fillRect(i + 1, j + 1, 3, 3); }, { metalness: 0.5, roughness: 0.5 });
export function soporteTanque() { return new Moto().suave(P.cuadro, [4.6, 0.4, 5], [-11.4, 65.8, 0], 0.15).caja(P.cuadro, [0.4, 4, 5], [-13.4, 63.9, 0]).perno([-10.8, 66, 0], '+y', 0.55); }
export function taponGoma(r, l) { const d = new Moto(); d.redonda = true; return d.torno(P.hule, [[0.5, 0], [r, 0], [r, l * 0.35], [r * 0.72, l * 0.42], [r * 0.72, l * 0.58], [r, l * 0.65], [r, l], [0.5, l], [0.5, 0]], [0, 0, 0], 'z', 24); }
export function cubiertaSuperior() { // plastico negro entre la tapa del tanque y la direccion
  const d = new Moto();
  const cap = [[14.8, 86.9, 6, 0.4, 0.4], [16.4, 86.6, 11, 0.7, 1], [20, 85.6, 15, 1, 2], [24.6, 82.6, 18.6, 1.6, 5], [28.4, 79.4, 19, 2, 8.4], [31, 77.6, 16, 1.6, 8], [32.4, 76.8, 11, 0.9, 5]];
  d.piel(P.plastico, cap.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3, 40)));
  return d.cil(P.zinc, 0.45, 0.3, [21, 86.4, 4], 'y', 12).cil(P.zinc, 0.45, 0.3, [21, 86.4, -4], 'y', 12);
}
// Cubierta pintada del tanque: orilla de abajo, orilla de arriba y ancho en cada x.
const interpolar = (tabla, x) => {
  const i = Math.max(1, tabla.findIndex(([v]) => v >= x)), [x0, y0] = tabla[i - 1], [x1, y1] = tabla[i];
  return y0 + (y1 - y0) * THREE.MathUtils.clamp((x - x0) / (x1 - x0), 0, 1);
};
const ABAJO = [[-22.8, 66.4], [-6, 64], [8, 64], [20.2, 62], [26, 65.6], [29.7, 71]];
const ARRIBA = [[-22.8, 67.8], [-19.6, 73.4], [-15.5, 79], [-11.6, 82.6], [-7.3, 84.8], [-2, 86], [3.9, 86.5], [14, 86], [21.1, 83.6], [27, 78.8], [29.7, 74.6]];
const ANCHO = [[-22.8, 8.6], [-15, 11], [-7, 12.9], [4, 14.2], [14, 14.6], [22, 13.9], [27, 12.2], [29.7, 10.4]];
const curvaAncho = new THREE.SplineCurve(ANCHO.map((p) => new THREE.Vector2(...p))).getPoints(120).map((p) => [p.x, p.y]);
const ancho = (x) => interpolar(curvaAncho, x);
const PLIEGUE = [[62, 6], [65, 6.6], [73.5, 20.6], [80, 13.4], [87, 3.6]];      // x del doblez, segun la altura
export function costadoZ(x, y) {
  const t = Math.abs(y - 75) / (y > 75 ? 12.4 : 17);
  const hundido = THREE.MathUtils.smoothstep(x - interpolar(PLIEGUE, y), -1.6, 1.6) * Math.min(1, (87 - y) / 6);
  return ancho(x) * (1 - t ** 2.6) ** (1 / 2.6) - hundido * 1.1;
}
// Lamina que sigue el costado del tanque. dz la separa; uv la ubica en el dibujo impreso.
function laminaTanque(s, nx, ny, x0, x1, abajo, arriba, dz, uv) {
  const g = new THREE.PlaneGeometry(1, 1, nx, ny), p = g.attributes.position, u = g.attributes.uv;
  for (let i = 0; i < p.count; i++) {
    const kx = s > 0 ? u.getX(i) : 1 - u.getX(i), x = x0 + (x1 - x0) * kx;
    const y = abajo(x) + (arriba(x) - abajo(x)) * u.getY(i);
    p.setXYZ(i, x, y, s * (costadoZ(x, y) + dz));
    if (uv) u.setXY(i, ...uv(x, y));
  }
  g.computeVertexNormals();
  return g;
}
// Lamina abombada con el contorno dado. Sigue el costado del tanque.
export function panel(d, material, pts, s, zBorde, zCentro, grueso = 0.5) {
  const n = 80, cx = pts.reduce((a, p) => a + p[0], 0) / pts.length, cy = pts.reduce((a, p) => a + p[1], 0) / pts.length;
  const borde = contorno(pts, 2.4).getSpacedPoints(n).slice(0, n);
  const anillos = [[1, -grueso - 1.6], [1, -0.5], [0.985, -0.12], [0.95, 0.1]].concat([0.8, 0.6, 0.4, 0.2, 0.04].map((k) => [k, null]));
  const curvas = anillos.map(([k, dz]) => borde.map((p) => {
    const z = dz === null ? zBorde + (zCentro - zBorde) * (1 - k * k) : zBorde + dz;
    return [cx + (p.x - cx) * k, cy + (p.y - cy) * k, s * z];
  }));
  d.piel(material, curvas, { tapas: true });
  return { cx, cy };
}
export function costadoTanque(s) {
  const d = new Moto(), abajo = (x) => interpolar(ABAJO, x), arriba = (x) => interpolar(ARRIBA, x);
  d.geo(P.pintura, laminaTanque(s, 96, 44, -22.8, 29.7, abajo, arriba, 0));
  const orilla = [];                    // borde doblado hacia adentro
  for (let i = 0; i <= 48; i++) { const x = -22.8 + 52.5 * i / 48; orilla.push([x, abajo(x)]); }
  for (let i = 48; i >= 0; i--) { const x = -22.8 + 52.5 * i / 48; orilla.push([x, arriba(x)]); }
  const borde = (dz) => orilla.map(([x, y]) => [x, y, s * (costadoZ(x, y) - dz)]);
  return d.piel(P.pintura, [borde(0), borde(0.9)], { tapas: false });
}
const grafico = (clave, w, h, pintar) => impreso(`moto-g-${clave}`, w, h, pintar, { repintable: true, transparent: true, metalness: 0.1, roughness: 0.35, alphaTest: 0.02, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });
const GX = 1, GY = 61, GW = 29, GH = 26;     // zona del costado que ocupa la calcomania, en cm
export function graficoTanque(s) {
  const E = 40;
  const m = grafico(`crux-tanque${s}`, GW * E, GH * E, (c, w) => {
    const X = (x) => (s > 0 ? (x - GX) * E : w - (x - GX) * E), Y = (y) => (GY + GH - y) * E;
    const zona = (color, pts) => { c.fillStyle = color; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(X(x), Y(y)) : c.moveTo(X(x), Y(y)))); c.closePath(); c.fill(); };
    const rotulo = (t, x, y, alto, color) => { c.save(); c.translate(X(x), Y(y)); c.rotate(s * 0.19); c.transform(1, 0, -0.12, 1, 0, 0); texto(c, t, 0, 0, alto * E, color, { alinear: 'center', peso: 'italic 900' }); c.restore(); };
    const lima = tinta('franja', '#c9d23c'), clara = tinta('clara', '#dfe9ee');
    if (tinta('filos', false)) { // version negra: dos filos amarillos, sin bloque inferior
      zona(lima, [[22.6, 82.4], [25.4, 79.4], [29.6, 73.4], [21.4, 75], [26.2, 75.4]]);
      zona(lima, [[13.4, 70.6], [18, 67.8], [24.6, 66.4], [20.6, 63.4], [9, 64.6], [16.4, 66.2]]);
      rotulo('CRUX', 22.8, 72, 3, lima);
      rotulo('REV', 25.4, 69.2, 1.5, '#dfe3e6');
      return;
    }
    // Franjas de arriba
    zona(tinta('sombra', '#0b2c44'), [[5, 86.4], [13, 85.6], [22, 82], [27.6, 76.4], [22, 80.4], [14, 83.6]]);
    zona(lima, [[6, 85.8], [14, 84.6], [23, 80.6], [14, 83.9]]);
    zona(clara, [[8, 84.6], [15, 83.4], [23.6, 79.6], [16, 82.2]]);
    zona(clara, [[17.6, 75.2], [23.4, 74.8], [28.6, 72.6], [23.4, 74]]);
    // Bloque inferior
    zona('#14161c', [[19.4, 74], [29.4, 71.6], [26.2, 66.2], [20.4, 62.8], [8.6, 64.6], [14, 69.2]]);
    zona(lima, [[17.8, 71.8], [24.8, 69.8], [24.4, 69.2], [17.2, 71.2]]);
    zona('#aeb4b8', [[16, 70.2], [27.4, 67.6], [25.4, 65.8], [12.8, 68]]);
    zona(lima, [[12, 67.2], [25, 65], [24.4, 64.5], [11.2, 66.6]]);
    zona('#14161c', [[14.4, 69.2], [17, 67.4], [17.4, 69.6]]);
    for (let i = 0; i < 4; i++) { const x = 16.4 + i * 2.5, y = 69.8 - i * 0.55; zona('#2b2440', [[x, y], [x + 1.4, y - 0.3], [x + 0.9, y - 2.4], [x - 0.2, y - 2.1]]); zona('#eef1f2', [[x + 1.6, y - 0.4], [x + 2, y - 0.5], [x + 1.4, y - 2.4], [x + 1, y - 2.3]]); }
    for (let i = 0; i < 9; i++) zona('#8d9398', [[11.6 + i * 1.3, 65.8 - i * 0.22], [12.4 + i * 1.3, 65.66 - i * 0.22], [12 + i * 1.3, 64.7 - i * 0.22], [11.2 + i * 1.3, 64.8 - i * 0.22]]);
    rotulo('CRUX', 23.8, 71.9, 3, '#f5f7f8');
    rotulo('REV', 26.2, 69.2, 1.4, '#f5f7f8');
  });
  const g = laminaTanque(s, 72, 60, GX, GX + GW - 0.6, (x) => interpolar(ABAJO, x) + 0.5, (x) => interpolar(ARRIBA, x) - 0.4, 0.1,
    (x, y) => [s > 0 ? (x - GX) / GW : 1 - (x - GX) / GW, (y - GY) / GH]);
  return new Moto().geo(m, g);
}
export function emblema(s) { // tres diapasones dentro de un aro
  const r = 2.3, cx = 21.8, cy = 77.4;
  const m = grafico('diapasones', 256, 256, (c, w) => {
    const o = w / 2;
    c.fillStyle = '#15181c'; c.beginPath(); c.arc(o, o, 126, 0, 7); c.fill();
    c.strokeStyle = '#eef1f3'; c.lineWidth = 12; c.beginPath(); c.arc(o, o, 112, 0, 7); c.stroke();
    for (let i = 0; i < 3; i++) {
      c.save(); c.translate(o, o); c.rotate(i * Math.PI * 2 / 3); c.lineWidth = 12;
      c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -32); c.stroke();
      c.beginPath(); c.moveTo(-25, -96); c.lineTo(-25, -57); c.arc(0, -57, 25, Math.PI, 0, true); c.lineTo(25, -96); c.stroke();
      c.restore();
    }
  });
  const g = laminaTanque(s, 14, 14, cx - r, cx + r, () => cy - r, () => cy + r, 0.22, (x, y) => [0.5 + s * (x - cx) / (2 * r), 0.5 + (y - cy) / (2 * r)]);
  return new Moto().geo(m, g);
}

const ASIENTO = [[-86.4, 81.4, 9, 1.2, 1.4], [-85, 81.2, 16, 2.2, 2.8], [-77, 80.4, 21, 3.4, 4.6], [-65, 78.6, 24.4, 4.1, 6], [-55, 76.6, 26, 4.8, 7.4], [-45, 74.8, 26.4, 4.9, 7.4],
  [-35, 73.8, 25.4, 5.2, 6.8], [-27, 74, 22, 5.3, 6], [-20.6, 75.4, 17, 4.5, 4.4], [-16.6, 77.2, 11, 2.8, 2.6], [-14.8, 78.2, 6, 1.4, 1.4]];
export function asiento() {
  const d = new Moto();
  d.piel(P.vinilo, ASIENTO.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3.4, 48)));
  d.piel(P.plastico, ASIENTO.map(([x, y, w, , b]) => anillo(x, y - b * 0.86, w + 0.5, 0.5, b * 0.3, 4, 48)));
  d.lamina(impreso('moto-asiento', 512, 128, (c, w, h) => { c.fillStyle = '#17181a'; c.fillRect(0, 0, w, h); texto(c, 'YAMAHA', w / 2, h / 2, 84, '#8d9296', { alinear: 'center', peso: 800 }); }), 12, 3, [-86.5, 81.2, 0], '-x');
  return d;
}
export function almohadilla() { return new Moto().suave(P.hule, [3.4, 1.3, 2.4], [0, 0, 0], 0.35).cil(P.hule, 0.6, 0.8, [0, 0.9, 0], 'y', 14); }
export function agarradera() { // parrilla de tubo negro detras del asiento
  const d = new Moto(), m = P.cuadro;
  d.tubo(m, [[-54, 66.4, -11.8], [-64, 68.8, -12.8], [-73, 71.6, -13], [-77.6, 76, -13], [-84, 81.6, -12.8], [-100, 81.4, -11], [-107, 81.2, -9], [-108.4, 81.2, 0], [-107, 81.2, 9], [-100, 81.4, 11], [-84, 81.6, 12.8], [-77.6, 76, 13], [-73, 71.6, 13], [-64, 68.8, 12.8], [-54, 66.4, 11.8]], 0.9, 160, 14);
  doble((s) => {
    d.tubo(m, [[-101, 81, s * 10.6], [-94, 75.6, s * 11.4], [-88, 71.4, s * 11.6], [-73, 71, s * 12.2]], 0.75, 30, 12);
    d.tubo(m, [[-107.8, 81.3, s * 4], [-90, 81.5, s * 4.2]], 0.5, 4, 10);
    d.extr(m, contorno([[-58, 68.6], [-52, 67.6], [-51.4, 64], [-57, 64]], 0.6), s * 11 - 0.25, s * 11 + 0.25).perno([-54.4, 65.8, s * 11.3], s > 0 ? '+z' : '-z', 0.5);
  });
  for (const [x, z] of [[-98, 11.1], [-90, 12]]) d.cil(m, 0.6, z * 2, [x, 81.4, 0], 'z', 12);
  d.cajas = [[-82, 77, 0, 52, 8, 26]];
  return d;
}
const LATERAL = [[-5.4, 63.6], [-7, 52], [-11.6, 45], [-17.4, 41.6], [-29.8, 47], [-37, 55], [-46, 59], [-49, 63.6], [-46, 66.8], [-26, 66]];
const CUNA = [[-24, 58.4], [-5.8, 62.2], [-7.6, 52.4], [-12.2, 46]];     // inserto color plata
export function tapaPanel(s) {
  const d = new Moto();
  panel(d, P.plastico, LATERAL, s, 12, 13.2);
  panel(d, P.cuna, CUNA, s, 12.9, 13.9);
  if (s < 0) d.cil(P.cromo, 0.95, 0.6, [-39, 61, -12.8], 'z', 22).caja(P.negroMate, [0.9, 0.2, 0.1], [-39, 61, -13.15]);
  for (const [x, y] of [[-18, 44.6], [-28, 62.6]]) d.cil(P.zinc, 0.5, 0.4, [x, y, s * 12.75], 'z', 14);
  return d;
}
export function graficoPanel(s) {
  const m = grafico('yamaha', 1024, 220, (c, w, h) => { texto(c, 'YAMAHA', w / 2, h / 2, 190, '#e4e7e9', { alinear: 'center', peso: 900 }); });
  return new Moto().geo(m, new THREE.PlaneGeometry(10.6, 2.3), [-37.4, 58.2, s * 13.05], [0, s > 0 ? -4 : 184, s > 0 ? -14 : 14]);
}
export function chapa() { return new Moto().cil(P.cromo, 0.7, 2.4, [0, 0, 0], 'z', 18).cil(P.zinc, 1, 0.4, [0, 0, 0.6], 'z', 6).extr(P.zinc, contorno([[-0.5, -0.5], [0.5, -0.5], [0.5, 3], [-0.5, 3]], 0.4), 1.2, 1.4); }
export function resorteChapa() { return new Moto().extr(P.acero, contorno([[-0.9, -1.6], [0.9, -1.6], [0.9, 1.6], [0.4, 1.6], [0.4, -0.9], [-0.4, -0.9], [-0.4, 1.6], [-0.9, 1.6]], 0.2), 0, 0.12); }
export function cajaBateria() {
  const d = new Moto();
  const v = [13.4, 13.6, 8.4], e = 0.35;
  d.caja(P.plastico, [v[0], e, v[2]], [0, -v[1] / 2, 0]).caja(P.plastico, [v[0], v[1], e], [0, 0, v[2] / 2]).caja(P.plastico, [e, v[1], v[2]], [v[0] / 2, 0, 0]).caja(P.plastico, [e, v[1], v[2]], [-v[0] / 2, 0, 0]);
  d.caja(P.plastico, [v[0], 2.4, e], [0, -v[1] / 2 + 1.2, -v[2] / 2]).caja(P.plastico, [5, 3, 1], [4, v[1] / 2 + 1.4, 2.4]);
  d.cajas = [[0, 0, 4, 13.4, 13.6, 1]];
  return d;
}
export function herramientas() {
  const d = new Moto();
  d.suave(P.negro, [15, 3, 5.4], [0, 0, 0], 1.1).suave(P.rojo, [1.2, 3.15, 5.6], [2.4, 0, 0], 0.4).cil(P.acero, 0.5, 4, [8.4, 0.2, 1], 'x', 6).cil(P.rojo, 0.75, 3, [8.6, 0, -0.9], 'x', 12);
  return d;
}

// ---------- Escape ----------
const SILENCIADOR = [-24, 22.2, 14.6];
export function escape() {
  const d = new Moto();
  const boca = aMoto('cil', [6.9, 16.3]);
  d.tubo(P.escape, [boca, [19.6, 45.4, 0.4], [22.6, 41, 2.2], [23, 35, 4.8], [20, 27.6, 7.4], [12, 20.6, 9.4], [2, 17.8, 10.6], [-14, 19.6, 12.6], [-26, 22.2, 14.6]], 1.55, 120, 20);
  d.en(boca, [0, 0, -20], (q) => q.cil(P.zinc, 2.5, 0.7, [0.2, 0, 0], 'x', 24).suave(P.zinc, [0.7, 1.8, 5.6], [0.2, 0, 0], 0.3));
  // Silenciador sobre un eje inclinado hacia arriba y atras
  d.en(SILENCIADOR, [0, 0, 180 - 3], (q) => {
    q.tornoSuave(P.escape, [[1.6, -2], [2.2, 1], [4.4, 6], [5, 10], [5.3, 16], [5.6, 50], [5.3, 53.4], [4.1, 55]], [0, 0, 0], 'x', 44);
    q.torno(P.escape, [[0, 55], [4.1, 55]].reverse(), [0, 0, 0], 'x', 40);
    q.buje(P.negroMate, 1.3, 1, 0, 1).torno(P.escape, [[1.1, 57], [1.4, 57], [1.4, 54.9]].reverse(), [0, 1, 0], 'x', 24);
    q.cil(P.negroMate, 1.1, 0.1, [56.5, 1, 0], 'x', 20).aro(P.escape, 5.25, 0.18, [15, 0, 0], 'x').aro(P.escape, 5.6, 0.18, [50, 0, 0], 'x');
  });
  d.extr(P.cuadro, conHuecos(contorno([[-34, 32], [-39, 32], [-46, 25], [-34, 24]], 1), hueco(0.5, -36, 30.4)), 12.4, 12.8).perno([-36, 30.4, 12.8], '+z', 0.55);
  d.cajas = [[-54, 23.6, 14.6, 56, 11, 10], [4, 20, 8, 40, 6, 8]];
  return d;
}
export function protectorEscape() {
  const d = new Moto();
  return d.en(SILENCIADOR, [0, 0, 180 - 3], (q) => {
    // Media caña negra con ranuras inclinadas; en este marco +y mira hacia abajo
    const s = (r) => Array.from({ length: 21 }, (_, i) => polar(r, rad(-150 + 120 * i / 20)));
    const anillos = [18, 19, 44, 46].map((x, i) => [...s(i === 0 || i === 3 ? 5.6 : 5.95)].map(([z, y]) => [x, y, z]));
    q.piel(P.plastico, anillos, { tapas: false, cerrada: false });
    for (let i = 0; i < 6; i++) for (const a of [-35, -65]) { const [z, y] = polar(5.97, rad(a)); q.caja(P.negroMate, [2.6, 0.7, 0.1], [23 + i * 3.6, y, z], [90 - a, 0, 0]); }
    for (const x of [20, 44]) q.allen([x, -5.95, 0], '-y', 0.36);
  });
}
export function juntaEscape() { const d = new Moto(); d.redonda = true; return d.buje(P.cobre, 1.7, 1.25, 0, 0.35); }
export function topeCaballete() { return new Moto().suave(P.hule, [2.6, 1.8, 2.4], [0, 0, 0], 0.5).cil(P.zinc, 0.4, 1.6, [0, 1.4, 0], 'y', 12); }

// ---------- Guardabarros trasero ----------
const arcoGuarda = (d, mat, [cx, cy], R, a0, a1, w, caida, n = 26) => {
  const seccion = [[-w / 2, -caida], [-w / 2 + 0.05, -caida * 0.45], [-w * 0.42, -0.5], [-w * 0.25, -0.06], [0, 0], [w * 0.25, -0.06], [w * 0.42, -0.5], [w / 2 - 0.05, -caida * 0.45], [w / 2, -caida]];
  const anillos = Array.from({ length: n + 1 }, (_, i) => {
    const a = rad(a0 + (a1 - a0) * i / n), k = Math.min(1, Math.min(i, n - i) / 2.2 + 0.45);
    return seccion.map(([z, h]) => { const [x, y] = polar(R + h * k, a, cx, cy); return [x, y, z * (0.86 + 0.14 * k)]; });
  });
  d.piel(mat, anillos, { tapas: false, cerrada: false });
  d.piel(mat, anillos.map((a) => a.map(([x, y, z]) => { const dx = x - cx, dy = y - cy, l = Math.hypot(dx, dy); return [cx + dx * (l - 0.25) / l, cy + dy * (l - 0.25) / l, z * 0.985]; })).reverse(), { tapas: false, cerrada: false });
};
export function guardabarrosTrasero() {
  const d = new Moto();
  arcoGuarda(d, P.plastico, [EJE_TRASERO[0], EJE_TRASERO[1] + 3], 33.4, 28, 116, 15, 3.4);
  // Cola larga que termina en punta
  d.piel(P.plastico, [[-66, 65.2, 15.4, 1.6], [-76, 65.6, 16, 2], [-86, 65, 15.6, 2], [-92, 61.4, 14.6, 1.6], [-97.6, 53, 13, 1.2], [-102.6, 45.4, 10.4, 0.9], [-106.4, 39.8, 6, 0.5]].reverse().map(([x, y, w, h]) => anillo(x, y, w, h, h, 4, 32)));
  return d;
}
export { arcoGuarda };

// ---------- Bancos del taller: sostienen el modelo mientras se arma, no son de la moto ----------
export function bancoMoto() {
  const d = new Moto();
  d.suave(P.gris, [46, 1.6, 30], [-14, 0.8, 0], 0.5).cil(P.gris, 2.6, 18, [-15, 10, 0], 'y', 24).suave(P.grafito, [8, 1.6, 12], [-15.6, 20.4, 0], 0.4);
  return d.tubo(P.gris, [[-15, 6, 0], [2, 1.6, 0]], 1, 4, 10);
}
export function bancoMotor() { // en el marco del motor; el piso queda en y = -22
  const d = new Moto();
  d.suave(P.gris, [38, 1.6, 22], [-5, -21.2, 0], 0.5);
  for (const [x, y] of [[8, -6], [-17.6, -8.8]]) d.caja(P.gris, [2.4, y + 20.4 + 1, 2.6], [x, (y - 1 - 20.4) / 2 + 0.5, 0]).cil(P.zinc, 0.48, 7.4, [x, y, 0], 'z', 14);
  return d;
}
