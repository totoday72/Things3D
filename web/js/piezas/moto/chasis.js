// Cuadro, suspension trasera, apoyos y carroceria. Coordenadas de la moto completa.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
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
  return d.resorte(P.cromo, 2.55, 5.2, L - 3.2, 10.5, 0.42);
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
export function protectorPie(s) {
  const d = new Moto();
  d.extr(P.cuadro, conHuecos(contorno([[-20, 40], [-23, 42], [-37.6, 34.6], [-37.6, 31.6], [-33, 31.6], [-20, 35]], 1.2), hueco(1.4, -27.6, 36.2)), s * 11.8 - 0.3, s * 11.8 + 0.3, 0.1);
  d.tubo(P.cuadro, [[-35.4, 33, s * 12], [-35.4, 33, s * 21]], 0.95, 4, 14);
  return d.unir(huleReposapies(s, -35.4, 33, 17.6, 7), new THREE.Matrix4());
}
export function refuerzoPie(s) { return new Moto().extr(P.zinc, conHuecos(contorno([[-19.4, 41.4], [-21.4, 42.4], [-23.6, 38], [-21.4, 36.4]], 0.7), hueco(0.45, -20.8, 40.6), hueco(0.45, -22.2, 38)), s * 11 - 0.25, s * 11 + 0.25).perno([-20.8, 40.6, s * 12.2], s > 0 ? '+z' : '-z', 0.45).perno([-22.2, 38, s * 12.2], s > 0 ? '+z' : '-z', 0.45); }

// ---------- Tanque, asiento y carroceria ----------
// Seccion del tanque: ancho, techo y fondo en cada x.
const TANQUE = [[-9.6, 69.4, 5, 2.4, 1.6], [-8, 69.6, 11.5, 4.6, 3.6], [-3, 70.6, 16.2, 7, 5.6], [4, 72, 20.6, 9.6, 8], [12, 73, 24.4, 11.4, 9.6],
  [20, 73.6, 26, 12.2, 10], [27, 74, 25, 11.8, 9.2], [32, 74.4, 21, 10.2, 7.4], [35.4, 74.6, 14.6, 7.2, 5], [36.8, 74.6, 7, 3.6, 2.6]];
export function tanque() {
  const d = new Moto();
  d.piel(P.pinturaRoja, TANQUE.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 2.7, 48)));
  // Tunel para la espina del cuadro y pestaña de union
  d.suave(P.cuadro, [34, 6, 6], [14, 64.6, 0], 1);
  d.piel(P.pinturaRoja, TANQUE.slice(1, -1).map(([x, y, w]) => anillo(x, y - 1.6, w + 1.1, 0.25, 0.25, 6, 48)));
  d.cil(P.cuadro, 3.4, 0.8, [15.5, 85.4, 0], 'y', 32);
  d.extr(P.cuadro, conHuecos(rect(5, 3, 0.6, -10.6, 67.6), hueco(0.6, -10.6, 67.6)), -1.8, 1.8);
  d.cil(P.zinc, 0.8, 2, [4, 62.4, -5.6], 'y', 14);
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
export function cubiertaSuperior() { // plastico entre el tanque y la direccion
  const d = new Moto();
  const cap = [[25, 86.6, 6, 0.5], [29, 85.8, 11, 0.8], [33, 84.2, 13.6, 1], [37, 81.8, 12.4, 1], [39.4, 79.4, 9.4, 0.8]];
  d.piel(P.plastico, cap.map(([x, y, w, h]) => anillo(x, y, w, h, h, 3, 32)));
  return d.cil(P.zinc, 0.45, 0.3, [30, 86.8, 3], 'y', 12).cil(P.zinc, 0.45, 0.3, [30, 86.8, -3], 'y', 12);
}
const COSTADO = [[38.6, 77.4], [37, 80.8], [29, 81.6], [19, 79], [8, 74.4], [6, 71.6], [14, 67.6], [22.4, 60.6], [28.6, 58.2], [33, 61.6], [36.4, 69]];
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
  const d = new Moto();
  panel(d, P.pinturaRoja, COSTADO, s, 13.6, 15.2);
  d.extr(P.plastico, contorno([[21, 61.8], [28.4, 58.8], [32.6, 62], [35.8, 69], [31, 67.6], [27, 63.4]], 1.4), s > 0 ? 14.3 : -15, s > 0 ? 15 : -14.3, 0.3);
  for (let i = 0; i < 3; i++) d.caja(P.negroMate, [5 - i, 0.35, 0.3], [30 + i * 0.9, 62.6 + i * 1.8, s * 15.05], [0, 0, 28]);
  return d;
}
const grafico = (clave, w, h, pintar) => impreso(`moto-g-${clave}`, w, h, pintar, { transparent: true, metalness: 0.1, roughness: 0.35, alphaTest: 0.02, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });
export function graficoTanque(s) {
  const d = new Moto();
  const m = grafico('franja', 1024, 320, (c, w, h) => {
    const franja = (pts, color) => { c.fillStyle = color; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x * w, y * h) : c.moveTo(x * w, y * h))); c.closePath(); c.fill(); };
    franja([[0, 0.72], [0.52, 0.5], [1, 0.1], [0.94, 0.42], [0.5, 0.74], [0.08, 0.86]], '#17191c');
    franja([[0.05, 0.9], [0.5, 0.78], [0.93, 0.47], [0.9, 0.58], [0.5, 0.86], [0.1, 0.94]], '#d8dbde');
  });
  const g = new THREE.PlaneGeometry(24, 7.5, 16, 6), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); p.setZ(i, 15.5 - ((x + 1) / 20) ** 2 * 3.2 - ((y) / 9) ** 2 * 1.2); }
  if (s < 0) { const u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setX(i, 1 - u.getX(i)); }
  g.computeVertexNormals();
  return d.geo(m, g, [22.5, 72, 0], [0, s > 0 ? 0 : 180, 0]);
}
export function emblema(s) {
  const d = new Moto();
  const m = grafico('yamaha', 1024, 220, (c, w, h) => { texto(c, 'YAMAHA', w / 2, h / 2, 190, '#f3f4f5', { alinear: 'center', peso: 900 }); });
  const g = new THREE.PlaneGeometry(13, 2.8, 12, 1), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) p.setZ(i, 0.35 - (p.getX(i) / 13) ** 2 * 1.6);
  g.computeVertexNormals();
  return d.geo(m, g, [26.5, 77.2, s * 14.75], [s > 0 ? -8 : 8, s > 0 ? 0 : 180, 0]);
}

const ASIENTO = [[-84, 80.6, 9, 1.4, 1.6], [-82, 81, 16, 2.4, 3], [-74, 80.2, 21, 3.4, 4.6], [-62, 78.8, 24.4, 3.8, 5.6], [-50, 77.2, 26, 3.8, 6], [-42, 75.2, 26.4, 3.7, 6],
  [-32, 73.6, 26, 3.8, 6], [-20, 73.4, 23.4, 3.8, 6], [-10, 74.2, 18, 3.6, 5.4], [-3, 75.6, 13, 3, 4], [0, 76.4, 8, 1.8, 2.4]];
export function asiento() {
  const d = new Moto();
  d.piel(P.vinilo, ASIENTO.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3.4, 48)));
  d.piel(P.plastico, ASIENTO.map(([x, y, w, , b]) => anillo(x, y - b * 0.86, w + 0.5, 0.5, b * 0.3, 4, 48)));
  for (const x of [-26, -34, -58, -66]) { // costuras
    const i = ASIENTO.findIndex((a) => a[0] > x), [x0, y0, w0, a0] = ASIENTO[i - 1], [x1, y1, w1, a1] = ASIENTO[i], k = (x - x0) / (x1 - x0), mix = (a, b) => a + (b - a) * k;
    d.tubo(P.negroMate, anillo(x, mix(y0, y1), mix(w0, w1) + 0.08, mix(a0, a1) + 0.05, 2, 3.4, 40).slice(1, 20), 0.12, 60, 6);
  }
  d.lamina(impreso('moto-asiento', 512, 128, (c, w, h) => { c.fillStyle = '#17181a'; c.fillRect(0, 0, w, h); texto(c, 'YAMAHA', w / 2, h / 2, 84, '#8d9296', { alinear: 'center', peso: 800 }); }), 12, 3, [-84.2, 80.4, 0], '-x');
  return d;
}
export function almohadilla() { return new Moto().suave(P.hule, [3.4, 1.3, 2.4], [0, 0, 0], 0.35).cil(P.hule, 0.6, 0.8, [0, 0.9, 0], 'y', 14); }
export function agarradera() {
  const d = new Moto();
  d.tubo(P.cromo, [[-56, 72.6, -12.4], [-66, 74.6, -13.6], [-82, 78.8, -13], [-92, 81.4, -9.4], [-94.6, 82, 0], [-92, 81.4, 9.4], [-82, 78.8, 13], [-66, 74.6, 13.6], [-56, 72.6, 12.4]], 1, 100, 16);
  doble((s) => d.extr(P.cromo, contorno([[-58, 73.6], [-54, 73.6], [-53, 67], [-57, 67]], 0.6), s * 11.2 - 0.25, s * 11.2 + 0.25).tubo(P.cromo, [[-76, 77.4, s * 13.4], [-76.4, 73, s * 11.4], [-76, 70, s * 10.4]], 0.7, 12, 12).perno([-55.4, 68.4, s * 11.5], s > 0 ? '+z' : '-z', 0.5));
  d.cajas = [[-76, 77, 0, 38, 4, 26]];
  return d;
}
const LATERAL = [[-8.4, 62], [-10, 47.6], [-16, 44], [-26, 46.4], [-42, 57], [-49, 64.8], [-46, 67.4], [-26, 66.6], [-12, 65.6]];
export function tapaPanel(s) {
  const d = new Moto();
  panel(d, P.plata, LATERAL, s, 12, 13.4);
  if (s < 0) d.cil(P.cromo, 0.95, 0.6, [-39, 61, -12.8], 'z', 22).caja(P.negroMate, [0.9, 0.2, 0.1], [-39, 61, -13.15]);
  for (const [x, y] of [[-14, 47.4], [-13, 62]]) d.cil(P.zinc, 0.5, 0.4, [x, y, s * 12.5], 'z', 14);
  return d;
}
export function graficoPanel(s) {
  const d = new Moto();
  const m = grafico('crux', 768, 260, (c, w, h) => { texto(c, 'Crux', w / 2 - 60, h / 2, 190, '#a80f1a', { alinear: 'center', peso: 'italic 900' }); texto(c, '110', w - 60, h / 2 + 46, 84, '#22252a', { alinear: 'right', peso: 'italic 800' }); });
  return d.lamina(m, 15, 5.1, [-25, 57, s * 13.72], s > 0 ? '+z' : '-z');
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
export function escape() {
  const d = new Moto();
  const boca = aMoto('cil', [6.9, 16.3]);
  d.tubo(P.cromo, [boca, [19.6, 45.4, 0.4], [22.6, 41, 2.2], [23, 35, 4.8], [20, 27.6, 7.4], [12, 20.6, 9.4], [2, 17.8, 10.6], [-14, 18.6, 12.6], [-30, 22, 14.6]], 1.55, 120, 20);
  d.en(boca, [0, 0, -20], (q) => q.cil(P.zinc, 2.5, 0.7, [0.2, 0, 0], 'x', 24).suave(P.zinc, [0.7, 1.8, 5.6], [0.2, 0, 0], 0.3));
  // Silenciador sobre un eje inclinado hacia arriba y atras
  d.en([-28, 21.5, 14.6], [0, 0, 180 - 11], (q) => {
    q.tornoSuave(P.escape, [[1.6, -2], [2.2, 1], [4.2, 7], [4.9, 11], [5, 16], [5, 50], [4.8, 53], [4.1, 55]], [0, 0, 0], 'x', 44);
    q.torno(P.escape, [[0, 55], [4.1, 55]].reverse(), [0, 0, 0], 'x', 40);
    q.buje(P.negroMate, 1.3, 1, 0, 1).torno(P.escape, [[1.1, 57], [1.4, 57], [1.4, 54.9]].reverse(), [0, 1, 0], 'x', 24);
    q.cil(P.negroMate, 1.1, 0.1, [56.5, 1, 0], 'x', 20).aro(P.escape, 5, 0.18, [15, 0, 0], 'x').aro(P.escape, 5, 0.18, [50, 0, 0], 'x');
  });
  d.extr(P.cuadro, conHuecos(contorno([[-34, 32], [-39, 32], [-46, 25], [-34, 24]], 1), hueco(0.5, -36, 30.4)), 12.4, 12.8).perno([-36, 30.4, 12.8], '+z', 0.55);
  d.cajas = [[-54, 26.6, 14.6, 56, 14, 10], [4, 20, 8, 40, 6, 8]];
  return d;
}
export function protectorEscape() {
  const d = new Moto();
  return d.en([-28, 21.5, 14.6], [0, 0, 180 - 11], (q) => {
    // Media caña cromada con ranuras; en este marco +y mira hacia abajo
    const s = (r) => Array.from({ length: 21 }, (_, i) => polar(r, rad(-150 + 120 * i / 20)));
    const anillos = [18, 19, 44, 46].map((x, i) => [...s(i === 0 || i === 3 ? 5.35 : 5.6)].map(([z, y]) => [x, y, z]));
    q.piel(P.cromoDoble, anillos, { tapas: false, cerrada: false });
    for (let i = 0; i < 6; i++) for (const a of [-105, -75]) { const [z, y] = polar(5.62, rad(a)); q.caja(P.negroMate, [2.6, 0.06, 0.7], [23 + i * 3.6, y, z], [rad(a), 0, 0]); }
    for (const x of [20, 44]) q.allen([x, -5.62, 0], '-y', 0.36);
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
  // Cola con porta placa y loderas
  d.piel(P.plastico, [[-66, 65.2, 15.4, 1.6], [-76, 65.6, 16, 2], [-86, 65, 15.6, 2], [-93, 61.4, 14.6, 1.4], [-98.6, 53, 14, 1], [-102.4, 45, 13.4, 0.8]].reverse().map(([x, y, w, h]) => anillo(x, y, w, h, h, 4, 32)));
  d.en([-101.4, 53, 0], [0, 0, -26], (q) => q.suave(P.plastico, [0.7, 13, 20], [-0.6, 0, 0], 0.3).lamina(placa(), 19, 11.6, [-1, 0, 0], '-x'));
  return d;
}
const placa = () => impreso('moto-placa', 512, 312, (c, w, h) => {
  c.fillStyle = '#eef0ee'; c.fillRect(0, 0, w, h); c.strokeStyle = '#1c4f9c'; c.lineWidth = 10; c.strokeRect(12, 12, w - 24, h - 24);
  texto(c, 'THINGS 3D', w / 2, 66, 44, '#1c4f9c', { alinear: 'center' }); texto(c, 'CRUX', w / 2, 186, 150, '#15181b', { alinear: 'center', peso: 800 });
});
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
