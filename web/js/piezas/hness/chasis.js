// Cuadro, suspension trasera, apoyos, tanque, asiento, tapas, filtro de aire, canister y
// escape de la H'ness CB350. Coordenadas de la moto completa, salvo que se indique.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { tinta } from './../pintura.js';
import { contorno, rect, circulo, hueco, conHuecos, polar, anillo, rad } from './../moto/forma.js';
import { panel, arcoGuarda } from './../moto/chasis.js';
import { Moto, H, TRAS, PIVOTE, AMORT, deDir, lados } from './medidas.js';

const orden = (a, b) => [Math.min(a, b), Math.max(a, b)];
const lado = (s) => (s > 0 ? '+z' : '-z');
const tubo = (d, pts, r, m = H.cuadro) => d.tubo(m, pts, r, pts.length * 9, 16);
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
// Dibuja con +y a lo largo de la linea que va de a hasta b.
export function entre(d, a, b, dibujar) {
  const e = new Moto(), v = new THREE.Vector3(...b).sub(new THREE.Vector3(...a));
  dibujar(e, v.length());
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), v.normalize());
  return d.unir(e, new THREE.Matrix4().makeRotationFromQuaternion(q).setPosition(...a));
}

// ---------- Piezas sencillas que se repiten ----------
export function hAnillo(material, r, ri, largo, eje = 'z') { const d = redonda(); return d.buje(H[material], r, ri, 0, largo, [0, 0], eje); }
export function hEje(largo, r, cabeza = 1.4) { // perno pasante
  const d = new Moto();
  d.cil(H.zinc, r, largo, [0, 0, 0], 'z', 22).cil(H.zinc, r * cabeza, 0.8, [0, 0, largo / 2 + 0.4], 'z', 6).cil(H.zinc, r * cabeza * 1.2, 0.2, [0, 0, largo / 2], 'z', 24);
  for (let i = 0; i < 8; i++) d.aro(H.zinc, r - 0.02, 0.05, [0, 0, -largo / 2 + 0.2 + i * 0.25], 'z', 16);
  return d;
}
export function hTope2(w, h, l) { return new Moto().suave(H.hule, [w, h, l], [0, 0, 0], 0.4).cil(H.hule, 0.45, h * 0.9, [0, -h * 0.6, 0], 'y', 14); }
export function hAbrazadera(r) { return new Moto().buje(H.zinc, r + 0.12, r, -0.45, 0.45).suave(H.zinc, [1, 0.9, 0.9], [0, r + 0.45, 0], 0.12).perno([0.5, r + 0.5, 0], '+x', 0.26); }
export function hGrapa2(r) { const d = new Moto(); return d.geo(H.acero, new THREE.TorusGeometry(r, 0.09, 8, 28, rad(330))).caja(H.acero, [0.1, 0.8, 0.3], [r + 0.3, 0.35, 0]).caja(H.acero, [0.1, 0.8, 0.3], [r + 0.3, -0.35, 0]); }
export function hManguera(material, puntos, r) { const d = new Moto(); return d.tubo(H[material], puntos, r, puntos.length * 10, 14); }

// ---------- Cuadro ----------
export function hCuadro() {
  const d = new Moto(), m = H.cuadro;
  const a = deDir(0, 84), b = deDir(0, 102);
  d.tubo(m, [a, b], 2.9, 2, 30).tubo(m, [a, deDir(0, 86.4)], 3.3, 2, 30).tubo(m, [deDir(0, 99.6), b], 3.3, 2, 30);
  // Espina, tubo delantero y placa que los une
  tubo(d, [[40.8, 84.6, 0], [32, 80.8, 0], [20, 78.4, 0], [5, 77.2, 0], [-14, 75, 0]], 2.1);
  tubo(d, [[43.6, 76.4, 0], [38, 66, 0], [31, 53, 0], [26.8, 43, 0]], 2.1);
  d.extr(m, conHuecos(contorno([[43, 80], [32, 80.4], [25, 77.6], [35, 61], [40, 69]], 2), hueco(1.6, 35.4, 73)), -0.4, 0.4, 0.1);
  d.cil(m, 1.5, 11, [-14, 75, 0], 'z', 18);
  lados((s) => {
    // La cuna: dos tubos rodean el motor por debajo y suben por detras
    tubo(d, [[27.2, 44, 0], [26, 38, s * 3.2], [22.6, 28, s * 7.6], [15, 23.6, s * 9.2], [0, 23, s * 9.4], [-13, 23.8, s * 10], [-18.4, 28, s * 11], [-19.8, 36, s * 11.2],
      [-19.6, 50, s * 11.2], [-18, 64, s * 9], [-14.4, 74.4, s * 4.6]], 1.45);
    d.extr(m, conHuecos(contorno([[-18.4, 43], [-21, 44], [-27.6, 38.6], [-28, 33], [-24, 29.4], [-18.2, 27.6]], 1.4), hueco(1.1, ...PIVOTE)), ...orden(s * 13.15, s * 13.7), 0.1);
    for (const y of [31, 41]) d.cil(m, 0.9, 2.2, [-19.8, y, s * 12.3], 'z', 14);
    // Subchasis: rieles del asiento y tirantes
    tubo(d, [[-14.6, 74, s * 4.4], [-21, 72.8, s * 9.2], [-32, 72, s * 10.8], [-60, 72.6, s * 10.8], [-80, 75.4, s * 9.8], [-86, 76.2, s * 6], [-87, 76.4, 0]], 1.25);
    tubo(d, [[-19.7, 47, s * 11.2], [-30, 54.4, s * 11.2], [-46, 65.4, s * 11], [-57, 72, s * 10.8]], 1.1);
    d.extr(m, contorno([[-55, 72.4], [-64.6, 73], [-61, 66.4], [-57.6, 66.4]], 1), ...orden(s * 11.4, s * 11.9)).cil(m, 0.8, 5, [...AMORT.arriba, s * 13.6], 'z', 16);
    // Orejas del motor
    for (const [x, y] of [[-16.8, 37.1], [-15.2, 27.9]]) d.caja(m, [3.4, 1.8, 1], [x - 1.6, y, s * 8.6]).cil(m, 1.1, 5, [x, y, s * 6.2], 'z', 16);
  });
  for (const [x, y, w] of [[-19.4, 47, 21], [-33, 72, 20], [-58, 72.4, 20], [-14, 23.7, 19]]) d.cil(m, 1.05, w, [x, y, 0], 'z', 14);
  // Soportes: tanque, bobina, reposapies y caballete
  d.cil(m, 0.7, 11, [27, 82, 0], 'z', 14).caja(m, [3, 0.4, 6], [-15.4, 77, 0]).suave(m, [0.5, 3.4, 5], [34.4, 70, -2.6], 0.1);
  d.extr(m, conHuecos(contorno([[-8, 24.4], [-3, 24.4], [-3.6, 18.6], [-7.6, 18.6]], 0.8), hueco(0.6, -5.6, 20)), -11.6, -11);
  lados((s) => d.extr(m, conHuecos(contorno([[-13, 25], [-19.6, 27], [-20, 20.6], [-15.4, 19.6]], 0.8), hueco(0.75, -17.6, 22)), ...orden(s * 9.2, s * 9.7)));
  d.cajas = [[12, 78, 0, 54, 6, 5], [-52, 73, 0, 70, 5, 23], [-20, 50, 0, 5, 50, 24], [35, 62, 0, 14, 34, 5], [2, 23.5, 0, 34, 4, 21]];
  return d;
}
// Soportes desmontables del motor.
export function hSoporteDelantero() {
  const d = new Moto();
  lados((s) => { d.extr(H.cuadro, conHuecos(contorno([[18.6, 39], [22, 39.4], [28.6, 43], [29.4, 39.8], [25, 34.6], [19, 35.6]], 1), hueco(0.5, 20.4, 37.3), hueco(0.5, 26.8, 40.4)), ...orden(s * 3.5, s * 3.9)).perno([26.8, 40.4, s * 3.9], lado(s), 0.5); });
  return d;
}
export function hSoporteCulata(s) { // placas entre la espina y la culata
  return new Moto().extr(H.cuadro, conHuecos(contorno([[-3, 79], [3, 79], [2, 72.4], [-1.6, 70.4], [-4, 72]], 1), hueco(0.5, 0, 77.4), hueco(0.5, -1.4, 72)), ...orden(s * 2.3, s * 2.7)).perno([0, 77.4, s * 2.7], lado(s), 0.5).perno([-1.4, 72, s * 2.7], lado(s), 0.5);
}
export function hPernoMotor(l) { const d = new Moto(); return d.cil(H.zinc, 0.48, l, [0, 0, 0], 'z', 16).perno([0, 0, l / 2], '+z', 0.72).perno([0, 0, -l / 2], '-z', 0.72); }
export function hTaponCuadro(r) { const d = redonda(); return d.cil(H.hule, r, 0.4, [0, 0, 0], 'z', 24).cil(H.hule, r * 0.8, 0.9, [0, 0, -0.5], 'z', 20); }
export function hPlaquita(w, h, m = 'zinc') { return new Moto().extr(H[m], conHuecos(rect(w, h, 0.4), hueco(0.32, -w / 2 + 0.8), hueco(0.32, w / 2 - 0.8)), 0, 0.22).perno([w / 2 - 0.8, 0, 0.22], '+z', 0.34).suave(H[m], [w * 0.4, 0.25, 1.4], [0, h / 2, 0.7], 0.08); }
export function hGuiaAlambre(r) { return new Moto().aro(H.zinc, r, 0.2, [0, 0, 0], 'y', 28).tubo(H.zinc, [[-r, 0, 0], [-r - 0.8, -0.3, 0], [-r - 1.6, -1.6, 0]], 0.2); }

// ---------- Basculante, cadena y amortiguadores ----------
export function hBasculante() {
  const d = new Moto(), [px, py] = PIVOTE, { x, y } = TRAS;
  d.buje(H.cuadro, 2.2, 1.5, -13, 13, PIVOTE);
  lados((s) => {
    const z = orden(s * 10, s * 13), f = contorno([[px + 1.6, py + 1.6], [px - 6, py + 2], [x + 8, y + 3], [x - 5.6, y + 2.4], [x - 5.6, y - 2.4], [x + 8, y - 3], [px - 6, py - 3.2], [px + 1.6, py - 1.8]], 1);
    f.holes.push(new THREE.Path(rect(6.4, 1.7, 0.8, x - 0.4, y).getPoints(8).reverse()));
    d.extr(H.cuadro, f, ...z, 0.35);
    d.extr(H.cuadro, contorno([[x + 9.6, y + 2.6], [x + 1, y + 2.4], [x + 3.4, y + 6.8], [x + 7.6, y + 6.8]], 1), ...orden(s * 11.2, s * 11.8)).cil(H.zinc, 0.7, 4.6, [...AMORT.abajo, s * 13.6], 'z', 16);
  });
  tubo(d, [[px - 8, py - 0.8, -10.6], [px - 8, py - 0.8, 10.6]], 1.8);
  d.cajas = [[-50, 34, 11.5, 50, 6, 3], [-50, 34, -11.5, 50, 6, 3], [px, py, 0, 4.4, 4.4, 26]];
  return d;
}
export function hDeslizador() { // guia de hule que protege el brazo de la cadena
  const [px, py] = PIVOTE;
  return new Moto().extr(H.hule, contorno([[px + 3.4, py + 2.5], [px - 14, py + 2.4], [px - 14, py + 1.6], [px + 2.4, py + 1.7], [px + 2.7, py - 2.2], [px - 12, py - 3.7], [px - 12, py - 4.5], [px + 3.4, py - 3]], 0.4), -9.9, -7.9);
}
export function hCubrecadena() {
  const d = new Moto(), { x, y } = TRAS;
  const arco = (r, a, b) => Array.from({ length: 11 }, (_, i) => polar(r, rad(a + (b - a) * i / 10), x, y));
  d.extr(H.plastico, contorno([[-31, 41.4], ...arco(12.2, 78, 150), ...arco(11.2, 150, 78), [-31, 40.4]], 0.4), -10.6, -7.6);
  d.extr(H.plastico, contorno([[-31, 41.4], ...arco(12.2, 78, 150), ...arco(7.6, 150, 78), [-31, 37.6]], 0.7), -10.9, -10.5);
  return d.perno([-38, 39.6, -10.9], '-z', 0.4).perno([x + 2, y + 10, -10.9], '-z', 0.4);
}
export function hPlacaCubre() { return new Moto().extr(H.zinc, conHuecos(rect(3.6, 1.6, 0.4), hueco(0.35, -1), hueco(0.35, 1)), -0.15, 0.15); }
export function hCadena() {
  const pasos = 104, d = new Moto(), pts = [];
  // Recorrido alrededor de la corona de 35 y el piñon de 14 dientes
  const a = [TRAS.x, TRAS.y], ra = 8.86, b = [-9.35, 34], rb = 3.57;
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]), base = Math.atan2(b[1] - a[1], b[0] - a[0]), f = Math.acos((ra - rb) / L);
  const arco = (c, r, de, h) => { for (let i = 0; i <= 10; i++) pts.push(polar(r, de + (h - de) * i / 10, ...c)); };
  const recta = (p, q) => { for (let i = 1; i < 12; i++) pts.push([p[0] + (q[0] - p[0]) * i / 12, p[1] + (q[1] - p[1]) * i / 12]); };
  arco(a, ra, base + f, base + Math.PI * 2 - f); recta(pts.at(-1), polar(rb, base - f, ...b)); arco(b, rb, base - f, base + f); recta(pts.at(-1), pts[0]);
  return d.cadena(H.acero, pts, pasos, -8.88, 1.25, 1.4, 0.5);
}
export function hAjusteCadena(s) {
  const d = new Moto();
  return d.extr(H.zinc, conHuecos(rect(5.2, 3.8, 0.4, -0.8), hueco(0.95)), ...orden(s * 13.05, s * 13.5)).caja(H.zinc, [0.4, 3.8, 3], [-3.6, 0, s * 12]);
}
export function hPernoAjuste() { return new Moto().cil(H.zinc, 0.4, 5.4, [0, 0, 0], 'x', 14).cil(H.zinc, 0.75, 0.6, [-1.6, 0, 0], 'x', 6).cil(H.zinc, 0.65, 0.6, [-2.7, 0, 0], 'x', 6); }
export function hAmortiguador() { // y de la oreja inferior a la superior
  const d = new Moto(), L = Math.hypot(AMORT.arriba[0] - AMORT.abajo[0], AMORT.arriba[1] - AMORT.abajo[1]);
  for (const y of [0, L]) d.buje(H.tapaNegra, 1.9, 1.2, -1.2, 1.2, [0, y]).buje(H.hule, 1.2, 0.75, -1.35, 1.35, [0, y]);
  d.cil(H.tapaNegra, 2.2, 8, [0, 5.6, 0], 'y', 30).cil(H.cromo, 0.7, 14, [0, 18, 0], 'y', 18);
  d.torno(H.zinc, [[2.2, 4], [3.5, 4.2], [3.5, 5.4], [2.4, 6]], [0, 0, 0], 'y', 36);
  for (let i = 0; i < 5; i++) d.caja(H.tapaNegra, [1, 1.1, 0.3], [Math.cos(i * 1.257) * 3.5, 4.8, Math.sin(i * 1.257) * 3.5], [0, -i * 72, 0]);
  // Tapa cromada de arriba
  d.tornoSuave(H.cromo, [[0, L - 9], [3.4, L - 9], [3.5, L - 8.6], [3.5, L - 3.4], [3, L - 2.2], [1.6, L - 1.4], [0, L - 1.4]], [0, 0, 0], 'y', 40);
  return d.resorte(H.cromo, 2.85, 5.4, L - 8.8, 9.5, 0.48);
}

// ---------- Reposapies, pedales y caballetes ----------
export function hSoportePie(s) {
  const d = new Moto();
  d.extr(H.cuadro, conHuecos(contorno([[-20, 43], [-23, 43.4], [-28, 38], [-27.6, 32], [-21, 25.6], [-16.4, 26.4], [-16, 31], [-18.4, 36]], 1.6), hueco(1.5, ...PIVOTE), hueco(0.6, -21, 40.6), hueco(0.6, -19.6, 31)), ...orden(s * 13.9, s * 14.6), 0.15);
  d.perno([-21, 40.6, s * 14.6], lado(s), 0.6).perno([-19.6, 31, s * 14.6], lado(s), 0.6);
  for (const y of [1.7, -1.7]) d.suave(H.cuadro, [3.2, 0.7, 2.6], [-18.6, 28.6 + y, s * 15.4], 0.2);
  return d;
}
export function hBarraPie(s) { // plegable, forrada de hule
  const d = new Moto(), x = -18.6, y = 28.6;
  return d.suave(H.zinc, [2.4, 2.4, 2.4], [x, y, s * 16], 0.4).cil(H.zinc, 0.75, 11, [x, y, s * 22], 'z', 16).cil(H.zinc, 0.45, 2.6, [x, y - 2.4, s * 26.6], 'y', 12);
}
export function hHulePie(s, x = -18.6, y = 28.6, z = 22.6, l = 9.6) {
  const d = new Moto();
  d.suave(H.hule, [3.6, 2.6, l], [x, y, s * z], 0.6).suave(H.hule, [3.9, 2.9, 0.9], [x, y, s * (z + l / 2)], 0.4);
  for (let i = 0; i < 9; i++) d.suave(H.hule, [3.4, 0.4, 0.45], [x, y + 1.35, s * z - l / 2 + 0.8 + i * (l - 1.6) / 8], 0.1);
  return d;
}
export function hPasadorPie(l) { return new Moto().cil(H.zinc, 0.45, l, [0, 0, 0], 'y', 16).cil(H.zinc, 0.75, 0.25, [0, l / 2, 0], 'y', 18).cil(H.zinc, 0.1, 1.3, [0, -l / 2 + 0.4, 0], 'x', 8); }
export function hPlaca2(w, h) { return new Moto().extr(H.zinc, conHuecos(rect(w, h, 0.5), hueco(0.3, -w / 4), hueco(0.3, w / 4)), 0, 0.2).allen([-w / 4, 0, 0.2], '+z', 0.24).allen([w / 4, 0, 0.2], '+z', 0.24); }
export function hSoporteAcomp(s) { // brazo de aluminio pulido con ventanas triangulares
  const d = new Moto();
  const v = (...p) => new THREE.Path(contorno(p, 0.8).getPoints(6).reverse());
  const f = contorno([[-20, 46], [-23.4, 46.6], [-31, 41.6], [-48, 38.4], [-51.4, 36.4], [-50.4, 32.4], [-46, 31], [-33, 32.2], [-23, 37], [-19.4, 42]], 1.6);
  conHuecos(f, v([-24.6, 42.6], [-24.4, 39], [-29, 40]), v([-27.4, 37.6], [-32.6, 39.6], [-33.6, 34.4]), v([-35.6, 34.4], [-34.8, 39], [-41, 37.8]), v([-37.8, 34.2], [-44, 36.8], [-45, 33.6]), hueco(0.5, -21.6, 44));
  d.extr(H.pulido, f, ...orden(s * 14.7, s * 15.8), 0.3);
  d.allen([-21.6, 44, s * 15.8], lado(s), 0.6).allen([-22, 40, s * 15.8], lado(s), 0.6);
  for (const y of [1.6, -1.6]) d.suave(H.pulido, [3, 0.7, 2.6], [-48, 35 + y, s * 16.6], 0.2);
  return d;
}
export function hBarraAcomp(s) { return new Moto().suave(H.zinc, [2.2, 2.4, 2.2], [-48, 35, s * 17.2], 0.4).suave(H.aluminio, [3, 1.8, 8.6], [-48, 35, s * 22.2], 0.6); }
export function hHuleAcomp(s) { return hHulePie(s, -48, 35.2, 22.6, 7.4); }
export function hPlacaClic() { const d = redonda(); return d.buje(H.zinc, 1.2, 0.5, 0, 0.25, [0, 0], 'y'); }
export function hBola(r) { const d = redonda(); return d.geo(H.cromo, new THREE.SphereGeometry(r, 16, 12)); }

export function hPedalCambio() {
  const d = new Moto(); // palanca doble: punta y talon, unida al eje de cambios
  d.buje(H.cuadro, 1.5, 0.75, -17.2, -14.9, [2.6, 28.9]);
  tubo(d, [[2.6, 28.9, -16.2], [10, 29.4, -17], [17.4, 30, -18]], 0.75, H.cuadro);
  return d.cil(H.acero, 0.5, 5.2, [17.6, 30, -20], 'z', 14).perno([2.6, 27.2, -16], '-y', 0.4);
}
export function hHulePedal() { const d = new Moto(); d.cil(H.hule, 1.15, 4.4, [0, 0, 0], 'z', 24); for (let i = 0; i < 7; i++) d.aro(H.hule, 1.15, 0.12, [0, 0, -1.8 + i * 0.6], 'z', 20); return d; }
export function hPedalFreno() {
  const d = new Moto();
  d.buje(H.cuadro, 1.7, 1.05, 14.7, 17.6, [-14.6, 25.6]);
  tubo(d, [[-14, 24.6, 17], [-7, 22.4, 19], [2, 22.6, 20.4], [9, 25, 21]], 0.8);
  d.suave(H.cuadro, [5, 0.8, 4.4], [10.4, 25.7, 21.4], 0.25, [0, 0, 14]);
  for (let i = 0; i < 4; i++) d.caja(H.cuadro, [0.35, 0.4, 4], [8.8 + i * 1.1, 25.8 + i * 0.27, 21.4], [0, 0, 14]);
  return d.extr(H.cuadro, conHuecos(contorno([[-16.2, 25], [-14, 26.8], [-19.4, 32.6], [-21, 31.4]], 0.6), hueco(0.4, -19.6, 31.4)), 15.4, 15.9);
}
export function hSoporteResorte() { return new Moto().suave(H.zinc, [2.8, 0.3, 1.6], [0, 0, 0], 0.1).caja(H.zinc, [0.3, 1.6, 1.4], [1.3, 0.8, 0]).perno([-0.6, 0.15, 0], '+y', 0.3); }
export function hCaballete() { // central
  const d = new Moto();
  lados((s) => {
    d.buje(H.cuadro, 1.5, 0.8, ...orden(s * 6.6, s * 9), [-17.6, 22]);
    tubo(d, [[-17.6, 22, s * 8], [-19.4, 13, s * 9.6], [-22.4, 3.4, s * 12.8], [-23, 1.2, s * 14.6]], 1.3);
    d.suave(H.cuadro, [6, 0.9, 4], [-23.4, 0.6, s * 15.6], 0.3);
  });
  tubo(d, [[-19.4, 12.8, -9.4], [-19.4, 12.8, 9.4]], 1.05);
  tubo(d, [[-20.4, 9, -10.8], [-27, 9.6, -13], [-33, 11, -17]], 0.8);
  return d.suave(H.cuadro, [3.4, 0.6, 3.4], [-34, 11.4, -17.6], 0.2);
}
export function hCaballeteLateral() {
  const d = new Moto();
  d.extr(H.cuadro, conHuecos(contorno([[-7.6, 21.4], [-3.8, 21.6], [-4.4, 17], [-8, 16.6]], 0.8), hueco(0.55, -5.6, 20)), -12.4, -11.7);
  tubo(d, [[-6.2, 17.6, -12.2], [-14, 16, -14], [-27, 15, -15.4], [-33, 14.6, -16.4]], 1.15);
  d.en([-34.4, 14.6, -16.8], [0, 0, -80], (q) => q.suave(H.cuadro, [5.6, 0.7, 4.4], [0, 0, 0], 0.3));
  return tubo(d, [[-26, 15, -15.4], [-26.6, 15.4, -19]], 0.55);
}
export function hInterruptorCab() { const d = new Moto(); return d.cil(H.negro, 1.7, 1.1, [0, 0, 0], 'z', 28).suave(H.negro, [1.6, 3, 0.8], [0, 1.8, 0], 0.2).tubo(H.negroMate, [[0, 3, 0], [-1, 5, 0.4], [-3, 8, 0.8], [-6, 11, 0.8]], 0.25); }

// ---------- Tanque ----------
// Secciones: x, centro, ancho, alto hacia arriba y hacia abajo.
const TANQUE = [[-19, 81, 4, 1, 1], [-18.2, 81, 9, 2.2, 2.4], [-15, 81.4, 15, 4.4, 4.6], [-10, 82, 19.6, 6.6, 6], [-3, 82.8, 23.8, 8.8, 7.4], [6, 83.8, 27.4, 11, 8.8], [15, 84.6, 30, 12.3, 9.8],
  [23, 85, 30.2, 12.1, 10.2], [29, 85.2, 27, 10.8, 9.6], [33, 85.4, 21, 8.6, 8], [35.4, 85.4, 13.6, 5.8, 5.4], [36.4, 85.4, 6, 2.6, 2.4]];
const EXP = 2.35;
// Mas secciones que las de la tabla, con transicion suave entre ellas.
const SECCIONES = TANQUE.slice(0, -1).flatMap((_, i) => {
  const p = [TANQUE[Math.max(0, i - 1)], TANQUE[i], TANQUE[i + 1], TANQUE[Math.min(TANQUE.length - 1, i + 2)]];
  return [0, 0.25, 0.5, 0.75].map((t) => p[1].map((_, j) => 0.5 * (2 * p[1][j] + (p[2][j] - p[0][j]) * t + (2 * p[0][j] - 5 * p[1][j] + 4 * p[2][j] - p[3][j]) * t * t + (3 * p[1][j] - p[0][j] - 3 * p[2][j] + p[3][j]) * t ** 3)));
}).concat([TANQUE.at(-1)]);
const corte = (x) => {
  const i = Math.max(1, SECCIONES.findIndex((t) => t[0] >= x)), a = SECCIONES[i - 1], b = SECCIONES[i], k = (x - a[0]) / (b[0] - a[0]);
  return a.map((v, j) => v + (b[j] - v) * k);
};
// Distancia del centro a la superficie del tanque en (x, y): para pegar el rotulo.
const piso = (x, y) => { const [, c, w, a, b] = corte(x), h = Math.abs(y - c) / (y > c ? a : b); return w / 2 * Math.max(0, 1 - h ** EXP) ** (1 / EXP); };
// Franjas pintadas del tanque: solo las lleva la version DLX Pro Chrome. Forman una C abierta en
// el emblema y se afinan hacia el asiento. Curvas en (x, altura): x en centimetros y la altura
// de -1 (fondo del tanque) a 1 (lomo). k: 0 en el borde de afuera y 1 en el de adentro.
const FX = [-16, 29], FV = [-0.92, 0.92];
const CURVAS = [
  (k) => [[26.7 - 7 * k, 0.22], [25.6 - 6 * k, 0.5 - 0.05 * k], [22 - 4 * k, 0.72 - 0.14 * k], [14 - 3 * k, 0.7 - 0.13 * k], [4, 0.67 - 0.08 * k], [-2, 0.56], [-7, 0.42]],
  (k) => [[26.7 - 7 * k, -0.46], [25 - 6 * k, -0.64], [20 - 3 * k, -0.84 + 0.12 * k], [13 - 3 * k, -0.86 + 0.12 * k], [3, -0.88 + 0.07 * k], [-6, -0.86], [-14, -0.8]]];
const franjas = () => impreso('hness-franjas', 2048, 1024, (c, w, h) => {
  const P = ([x, v]) => [w * (x - FX[0]) / (FX[1] - FX[0]), h * (FV[1] - v) / (FV[1] - FV[0])];
  const seguir = (pts) => { for (let i = 1; i < pts.length; i += 3) c.bezierCurveTo(...P(pts[i]), ...P(pts[i + 1]), ...P(pts[i + 2])); };
  for (const curva of CURVAS) for (const [color, k] of tinta('franjas', [])) { // cada color cubre hasta el borde de adentro
    c.fillStyle = color; c.beginPath(); c.moveTo(...P(curva(k)[0])); seguir(curva(k));
    const vuelta = curva(1).reverse();
    c.lineTo(...P(vuelta[0])); seguir(vuelta); c.fill();
  }
}, { repintable: true, transparent: true, metalness: 0.2, roughness: 0.3, alphaTest: 0.05, side: THREE.DoubleSide });
function laminaFranjas(s) {
  const g = new THREE.PlaneGeometry(1, 1, 60, 40), p = g.attributes.position, u = g.attributes.uv;
  for (let i = 0; i < p.count; i++) {
    const k = p.getX(i) + 0.5, v = p.getY(i) + 0.5, x = FX[0] + (FX[1] - FX[0]) * k, [, c, , a, b] = corte(x);
    const alto = FV[0] + (FV[1] - FV[0]) * v, y = c + alto * (alto > 0 ? a : b);
    p.setXYZ(i, x, y, s * (piso(x, y) + 0.1));
    u.setXY(i, k, v);
  }
  g.computeVertexNormals();
  return g;
}
export function hTanque() {
  const d = new Moto();
  const tunel = (x) => 81 + Math.max(0, x - 14) * 0.24;
  d.piel(H.pintura, SECCIONES.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, EXP, 72).map(([, v, z], i) => [x, Math.abs(i - 54) <= 4 ? Math.max(v, Math.min(tunel(x), y + a * 0.6)) : v, z])));
  lados((s) => d.geo(franjas(), laminaFranjas(s)));
  // Pestaña de union, boca del combustible y anclajes
  lados((s) => d.tubo(H.pintura, SECCIONES.slice(6, -5).map(([x, y, w, , b]) => [x, y - b * 0.72, s * (w / 2 * 0.768 + 0.12)]), 0.32, 120, 8));
  d.cil(H.cuadro, 3.3, 0.8, [15, 96.6, 0], 'y', 36).caja(H.cuadro, [5, 0.5, 3.4], [-19.4, 79, 0]);
  d.cajas = [[8, 85, 9.5, 48, 18, 10], [8, 85, -9.5, 48, 18, 10], [8, 90, 0, 44, 9, 12]];
  return d;
}
const letrero = (clave, w, h, pintar) => impreso(`hness-g-${clave}`, w, h, pintar, { transparent: true, metalness: 0.35, roughness: 0.3, alphaTest: 0.05, side: THREE.DoubleSide });
export function hRotuloTanque(s) { // HONDA, pegado a la curva del tanque
  const d = new Moto(), cx = 17, cy = 83.6, W = 19.5, A = 5.2;
  const m = letrero('honda', 1024, 270, (c, w, h) => {
    c.font = '900 236px "Arial Black", Arial, sans-serif'; c.textAlign = 'center'; c.lineJoin = 'round';
    c.save(); c.translate(w / 2, h / 2 + 8); c.scale(Math.min(1, 940 / c.measureText('HONDA').width), 1);
    c.lineWidth = 34; c.strokeStyle = '#141416'; c.strokeText('HONDA', 0, 0); c.fillStyle = '#f1f2f3'; c.fillText('HONDA', 0, 0); c.restore();
  });
  const g = new THREE.PlaneGeometry(W, A, 28, 8), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); p.setZ(i, piso(cx + s * x, cy + y) + 0.2); }
  g.computeVertexNormals();
  return d.geo(m, g, [cx, cy, 0], [0, s > 0 ? 0 : 180, 0]);
}
export function hTapaTanque() {
  const d = redonda();
  d.tornoSuave(H.cromo, [[0, 0], [4, 0], [4.2, 0.3], [4.2, 0.9], [3.8, 1.3], [0, 1.6]], [0, 0, 0], 'y', 48).suave(H.cromo, [3.4, 0.5, 1.9], [0.2, 1.7, 0], 0.22);
  return d.cil(H.acero, 0.6, 0.2, [0.4, 2, 0], 'y', 20).caja(H.negroMate, [0.8, 0.05, 0.14], [0.4, 2.12, 0]).cil(H.zinc, 2.6, 2, [0, -1, 0], 'y', 28);
}
export function hBombaGasolina() { // origen en la brida; cuelga dentro del tanque
  const d = new Moto();
  d.cil(H.negro, 3.4, 0.6, [0, 0, 0], 'y', 36).cil(H.negro, 2, 6.4, [0, 3.4, 0], 'y', 28).cil(H.aluminio, 1.2, 5, [1.4, 3.2, 1.2], 'y', 20);
  d.cil(H.plastico, 0.45, 2.6, [0.6, -1.2, 0], 'y', 14).cil(H.plastico, 0.45, 2.4, [1.6, -2.2, 0], 'x', 14).suave(H.negro, [2, 1.6, 2.4], [-1.8, -1, 0], 0.2);
  return d;
}
export function hFiltroGasolina() { return new Moto().suave(H.blanco, [5.4, 0.9, 3], [0, 0, 0], 0.4).cil(H.blanco, 0.6, 0.8, [1.4, 0.7, 0], 'y', 16); }
export function hPlacaBomba() { const d = new Moto(), h = [0, 1, 2, 3].map((i) => hueco(0.32, ...polar(4, rad(45 + i * 90)))); d.placa(H.zinc, conHuecos(circulo(4.6), hueco(2.4), ...h), 0, 0.25); for (let i = 0; i < 4; i++) { const [x, z] = polar(4, rad(45 + i * 90)); d.perno([x, 0, z], '-y', 0.4); } return d; }
export function hNivel() { // flotador del medidor de combustible
  const d = new Moto();
  d.placa(H.zinc, circulo(2.6), 0, 0.3).cil(H.zinc, 0.7, 2.4, [0, 1.3, 0], 'y', 16).tubo(H.acero, [[0.3, 2.2, 0], [4, 3.4, 0], [8, 6, 0]], 0.1).suave(H.beige, [3, 1.6, 2], [8.6, 6.4, 0], 0.5);
  return d.tubo(H.negroMate, [[0, -0.1, 0], [-1, -1.2, 0], [-3, -2, 0]], 0.2);
}
export function hPelicula(w, h) { const d = new Moto(); return d.extr(H.mica, rect(w, h, 1), 0, 0.05); }

// ---------- Asiento y tapas ----------
const ASIENTO = [[-86.4, 81.8, 7, 2.2, 1.4], [-85, 81.8, 13, 4, 2.4], [-82, 81.6, 17.4, 5.2, 3.2], [-76, 81.2, 21.4, 6, 4], [-66, 80.6, 24.8, 6.5, 4.6], [-57, 80, 27, 6.6, 4.8], [-51, 79.4, 28, 5.9, 4.8], [-46, 78.6, 28.6, 4.7, 4.6], [-40, 77.9, 28.6, 3.4, 4.2], [-34, 77.4, 27.6, 2.8, 3.8],
  [-28, 77.3, 25.6, 2.7, 3.6], [-22, 78, 22.4, 2.9, 3.4], [-17.6, 79, 18.6, 3, 2.8], [-15.4, 79.6, 12, 1.8, 1.8]];
export function hAsiento() {
  const d = new Moto();
  d.piel(H.asiento, ASIENTO.map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3, 48)));
  d.piel(H.plastico, ASIENTO.map(([x, y, w, , b]) => anillo(x, y - b * 0.9, w + 0.3, 0.4, b * 0.3, 4, 48)));
  d.tubo(H.negroMate, [...ASIENTO.map(([x, y, w, a]) => [x, y + a * 0.62, w * 0.465]), ...[...ASIENTO].reverse().map(([x, y, w, a]) => [x, y + a * 0.62, -w * 0.465])], 0.16, 180, 6);
  d.cajas = [[-30, 77.4, 0, 28, 6, 25], [-65, 81, 0, 42, 11, 23]];
  return d;
}
export function hAgarradera() {
  const d = new Moto();
  tubo(d, [[-60, 76, 12.6], [-66, 78, 14.2], [-74, 83, 14.6], [-82, 88, 13.6], [-89.4, 90.4, 9.4], [-91.4, 90.8, 0], [-89.4, 90.4, -9.4], [-82, 88, -13.6], [-74, 83, -14.6], [-66, 78, -14.2], [-60, 76, -12.6]], 1.15, H.tapaNegra);
  lados((s) => d.extr(H.tapaNegra, contorno([[-57.6, 78], [-62.4, 79], [-77, 77.6], [-77, 74.8], [-58, 72.4]], 1), ...orden(s * 12.2, s * 12.7)).perno([-60, 75, s * 12.7], lado(s), 0.55).perno([-74, 76.2, s * 12.7], lado(s), 0.55));
  d.cajas = [[-76, 86, 0, 32, 5, 30]];
  return d;
}
export function hCasco() { return new Moto().extr(H.zinc, contorno([[-1, -1.4], [1, -1.4], [1, 1], [3, 1], [3, 2], [-1, 2]], 0.4), 0, 0.3); }
const LATERAL = [[-20.4, 69.6], [-20, 63], [-22.6, 53.6], [-26.6, 51], [-33, 51.8], [-43, 57.4], [-50, 64.6], [-51.6, 69], [-48.6, 71.6], [-34, 71.4]];
export function hTapaLateral(s) {
  const d = new Moto();
  panel(d, H.pintura, LATERAL, s, 14, 16.2, 0.4);
  if (s > 0) d.cil(H.cromo, 0.9, 0.5, [-25.6, 55.6, 15], 'z', 22).caja(H.negroMate, [0.9, 0.2, 0.1], [-25.6, 55.6, 15.28]);
  for (const [x, y] of [[-24, 66.6], [-46, 67], [-29, 55]]) d.cil(H.plastico, 0.5, 1.6, [x, y, s * 13.2], 'z', 14);
  return d;
}
export function hTapaInterior() { return new Moto().extr(H.plastico, contorno([[-22, 68], [-24, 56], [-28, 54], [-42, 60], [-47, 67]], 2), 12.2, 12.6, 0.1); }
export function hInsignia(s) { // H'ness CB350
  const d = new Moto();
  d.extr(H.cromo, contorno([[-5.2, -0.4], [-4.4, 1.9], [4.4, 1.9], [5.2, -0.4], [4, -2.2], [-4, -2.2]], 0.7), ...orden(0, s * 0.18), 0.05);
  const m = letrero('hness', 768, 330, (c, w, h) => {
    c.fillStyle = '#c4141f'; c.beginPath(); c.moveTo(24, 176); c.lineTo(80, 18); c.lineTo(w - 80, 18); c.lineTo(w - 24, 176); c.closePath(); c.fill();
    c.save(); c.translate(w / 2, 104); c.transform(1, 0, -0.18, 1, 0, 0); texto(c, "H'ness", 0, 0, 138, '#ffffff', { alinear: 'center', peso: 'italic 800', fuente: 'Georgia, serif' }); c.restore();
    c.fillStyle = '#e9ebec'; c.beginPath(); c.moveTo(34, 200); c.lineTo(w - 34, 200); c.lineTo(w - 120, 312); c.lineTo(120, 312); c.closePath(); c.fill();
    texto(c, 'CB350', w / 2, 258, 88, '#1a1b1d', { alinear: 'center', peso: 800 });
  });
  return d.lamina(m, 9.4, 4, [0, -0.15, s * 0.2], lado(s));
}
export function hChapa() { return new Moto().cil(H.cromo, 0.75, 2.4, [0, 0, 0], 'z', 20).cil(H.zinc, 1, 0.4, [0, 0, 0.4], 'z', 6).extr(H.zinc, contorno([[-0.5, -0.5], [0.5, -0.5], [0.5, 3], [-0.5, 3]], 0.4), -1.4, -1.2); }
export function hResorteChapa() { return new Moto().extr(H.acero, contorno([[-0.9, -1.6], [0.9, -1.6], [0.9, 1.6], [0.4, 1.6], [0.4, -0.9], [-0.4, -0.9], [-0.4, 1.6], [-0.9, 1.6]], 0.2), 0, 0.12); }

// ---------- Filtro de aire y canister ----------
export function hCajaAire() {
  const d = new Moto(), p = [[-13.4, 67.6], [-13.4, 56], [-16, 50], [-21, 48.4], [-30.6, 50], [-31, 68.6], [-16, 69.6]];
  d.extr(H.plastico, contorno(p, 1.6), -8, 7.2, 0.5).cil(H.plastico, 2.9, 1.8, [-12.6, 65.2, 0], 'x', 28);
  for (let i = 0; i < 4; i++) d.caja(H.plastico, [0.5, 12, 0.5], [-17 - i * 3.6, 59, -8.1]);
  return d;
}
export function hTapaAire() {
  const d = new Moto();
  d.extr(H.plastico, contorno([[-13.8, 67.2], [-13.8, 56.4], [-16.4, 50.6], [-21, 49], [-30.2, 50.6], [-30.6, 68.2], [-16.2, 69]], 1.6), 7.4, 10.4, 0.8);
  for (const [x, y] of [[-15.2, 66.6], [-15.4, 56.6], [-20.6, 50.4], [-29, 52], [-29.4, 66.6], [-22, 68]]) d.allen([x, y, 10.2], '+z', 0.34);
  return d;
}
export function hElemento() {
  const d = new Moto();
  d.suave(H.negro, [13, 14, 0.8], [0, 0, 0], 0.3).suave(H.negro, [11.6, 12.6, 0.9], [0, 0, -2.6], 0.3);
  for (let i = 0; i < 24; i++) d.caja(H.beige, [0.16, 11.8, 2.4], [-5.4 + i * 0.47, 0, -1.4], [0, i % 2 ? 10 : -10, 0]);
  return d;
}
export function hDucto() { return new Moto().suave(H.plastico, [8, 3, 6], [0, 0, 0], 0.8).suave(H.negroMate, [6.4, 0.4, 4.6], [0, 1.4, 0], 0.15); }
export function hBotaAire() { // une la caja con el cuerpo de aceleracion
  return new Moto().torno(H.hule, [[2.2, 0], [2.9, 0], [2.9, 0.8], [2.6, 1], [2.9, 1.4], [2.6, 1.8], [2.6, 2.6], [2.2, 2.6], [2.2, 0]].reverse(), [0, 0, 0], 'x', 32);
}
export function hCanister() {
  const d = new Moto();
  d.cil(H.negro, 2.9, 13, [0, 0, 0], 'y', 32).cil(H.negro, 3.1, 0.6, [0, 5.6, 0], 'y', 32).cil(H.negro, 3.1, 0.6, [0, -5.6, 0], 'y', 32);
  for (const [x, z] of [[1.2, 0.8], [-1.2, 0.6], [0, -1.4]]) d.cil(H.negro, 0.42, 1.6, [x, 7.2, z], 'y', 12);
  return d.cil(H.negro, 0.42, 1.4, [0, -7.1, 0], 'y', 12);
}
export function hSoporteCanister() { const d = new Moto(); lados((s) => d.caja(H.zinc, [3.4, 1.6, 0.25], [-3.8, s * 4, 0])); return d.caja(H.zinc, [0.25, 10, 2], [-3, 0, 0]).buje(H.zinc, 3.35, 3.15, -0.8, 0.8, [0, 0], 'y').perno([-4.8, 4, 0.15], '+z', 0.36); }
export function hSolenoide() { return new Moto().cil(H.negro, 1.2, 3.4, [0, 0, 0], 'x', 22).cil(H.negro, 0.4, 6, [0, 0, 0], 'x', 12).suave(H.negro, [1.8, 1.8, 1.4], [0, 1.6, 0], 0.2); }

// ---------- Escape ----------
const PUERTO = [15.6, 62.9, 0];
const TUBO_ESC = [PUERTO, [19.4, 62, 0.8], [23, 58, 3], [25, 50, 8], [24.4, 40, 11.6], [22, 29.6, 13.8], [14, 21.8, 14.8], [2, 20.6, 15.4], [-12, 22, 16.4], [-26, 25, 16.9]];
const SIL = [[-20, 23.8, 16.8], [-98, 38.4, 21.4]];    // eje del silenciador
export function hTuboEscape() {
  const d = new Moto();
  d.tubo(H.cromo, TUBO_ESC, 2.15, 150, 26);
  d.en([16.6, 62.9, 0], [0, 90, 0], (q) => q.extr(H.zinc, conHuecos(contorno([[-4.4, -1.8], [0, -2.8], [4.4, -1.8], [4.4, 1.8], [0, 2.8], [-4.4, 1.8]], 1), hueco(2)), -0.35, 0.35, 0.1));
  d.cajas = [[23, 45, 7, 6, 38, 8], [-2, 22, 15, 48, 6, 6]];
  return d;
}
export function hCubreTubo() { // media caña cromada sobre el tramo inferior
  const d = new Moto(), c = new THREE.CatmullRomCurve3(TUBO_ESC.map((p) => new THREE.Vector3(...p)), false, 'centripetal');
  const anillos = Array.from({ length: 31 }, (_, i) => {
    const t = 0.36 + 0.24 * i / 30, p = c.getPointAt(t), v = c.getTangentAt(t), n = new THREE.Vector3(0, 0, 1).addScaledVector(v, -v.z).normalize(), b = new THREE.Vector3().crossVectors(v, n);
    const r = i === 0 || i === 30 ? 2.3 : 2.62;
    return Array.from({ length: 19 }, (_, j) => { const a = rad(-95 + 190 * j / 18); return p.clone().addScaledVector(n, Math.cos(a) * r).addScaledVector(b, Math.sin(a) * r).toArray(); });
  });
  return d.piel(H.cromoDoble, anillos, { tapas: false, cerrada: false });
}
export function hSilenciador() {
  const d = new Moto();
  entre(d, ...SIL, (q, L) => {
    q.tornoSuave(H.cromo, [[2.3, 0], [2.5, 0.6], [2.6, 5], [3.1, 12], [4.2, 28], [5.4, 50], [6.1, L - 11], [6.25, L - 7.6]], [0, 0, 0], 'y', 60);
    q.tornoSuave(H.cromo, [[6.25, L - 7.6], [6.35, L - 7.2], [6.3, L - 5], [5.4, L - 1.6], [4.2, L]], [0, 0, 0], 'y', 60);
    q.torno(H.negroMate, [[4.2, L], [2.6, L - 0.6], [0, L - 0.6]], [0, 0, 0], 'y', 40).buje(H.cromoDoble, 2.3, 2, L - 3, L + 0.6, [0, 0], 'y');
    q.aro(H.cromo, 6.28, 0.14, [0, L - 7.6, 0], 'y', 60);
  });
  d.extr(H.cuadro, contorno([[-44, 37], [-49, 37], [-51, 31.6], [-43, 30.6]], 1), 15, 15.5);
  d.cajas = [[-60, 31, 19, 78, 14, 12]];
  return d;
}
export function hCubreSilenciador() {
  const d = new Moto();
  return entre(d, ...SIL, (q) => {
    const f = (y, r) => Array.from({ length: 25 }, (_, i) => { const [x, z] = polar(r, rad(8 + 164 * i / 24)); return [x, y, z]; });
    q.piel(H.cromoDoble, [f(5, 2.9), f(6, 3.2), f(24, 4.5), f(44, 5.75), f(45, 5.3)], { tapas: false, cerrada: false });
    for (const [y, r] of [[8, 3.4], [41, 5.6]]) q.allen([0, y, r], '+z', 0.4);
  });
}
export function hAbrazaEscape() { const d = new Moto(); return entre(d, [-21, 24, 16.85], [-24, 24.55, 17], (q) => q.buje(H.cromo, 2.85, 2.4, 0, 2.2, [0, 0], 'y').suave(H.cromo, [1.4, 1.8, 1.6], [0, 1.1, -3.2], 0.2).perno([0.7, 1.1, -3.2], '+x', 0.42)); }
export function hEmpaque(r, ri, l) { const d = redonda(); return d.buje(H.cobre, r, ri, 0, l); }
export function hSensorOxigeno() { return new Moto().cil(H.zinc, 0.95, 1, [0, 0.5, 0], 'y', 6).cil(H.acero, 0.65, 1.6, [0, -0.7, 0], 'y', 18).cil(H.acero, 0.8, 2.6, [0, 2.2, 0], 'y', 20).cil(H.negroMate, 0.6, 1.2, [0, 4, 0], 'y', 16).tubo(H.negroMate, [[0, 4.4, 0], [0.4, 7, -0.6], [2, 11, -2.6], [3, 15, -4]], 0.24); }

// ---------- Guardabarros trasero y porta placa ----------
export function hGuardaTrasero() {
  const d = new Moto();
  arcoGuarda(d, H.guardaTras, [-74, 35.4], 35.6, 34, 156, 18.6, 4, 40);
  lados((s) => d.caja(H.plastico, [10, 3, 0.5], [-60, 69.6, s * 9.4]));
  d.cajas = [[-74, 69, 0, 40, 4, 18], [-102, 58, 0, 8, 20, 18]];
  return d;
}
export function hBrazoPlaca() { // brazo que lleva la placa y las direccionales
  const d = new Moto();
  d.piel(H.plastico, [[-98, 64, 9, 1.8], [-102.4, 62.4, 9.4, 2.4], [-107, 58.6, 9, 2.2], [-110.4, 52, 8, 1.6], [-112, 46, 7, 1]].reverse().map(([x, y, w, h]) => anillo(x, y, w, h, h, 3.4, 32)));
  return d.cil(H.plastico, 0.9, 25, [-104, 60.6, 0], 'z', 16);
}
export function hSoportePlaca() { return new Moto().en([-112.4, 50, 0], [0, 0, -16], (q) => { q.suave(H.plastico, [0.5, 13.4, 20], [0, 0, 0], 0.2); for (const s of [-1, 1]) q.perno([-0.25, 4.6, s * 7], '-x', 0.36); }); }
export function hPlacaMontaje(w, h) { return new Moto().extr(H.zinc, conHuecos(rect(w, h, 0.6), hueco(0.4, -w / 4), hueco(0.4, w / 4)), 0, 0.25); }
export function hReflector(w, h) { return new Moto().suave(H.micaRoja, [0.6, h, w], [0, 0, 0], 0.15).suave(H.plastico, [0.4, h + 0.4, w + 0.4], [0.3, 0, 0], 0.12); }
export function hBasePiloto() { return new Moto().piel(H.plastico, [anillo(-106.4, 67.6, 8, 3.2, 3.2, 3, 32), anillo(-104, 67.8, 10, 4, 4, 3, 32), anillo(-98, 68, 11, 3.4, 4, 3, 32), anillo(-92, 68.2, 9, 1.6, 3, 3, 32)]); }
export function hTapaPiloto() { return new Moto().piel(H.plastico, [anillo(-104.6, 72, 8, 0.4, 0.6, 3, 32), anillo(-100, 72.4, 10, 0.7, 0.8, 3, 32), anillo(-92, 71.6, 9, 0.5, 0.8, 3, 32)]); }
export function hCubierta(w, h, l) { return new Moto().suave(H.plastico, [w, h, l], [0, 0, 0], 0.4).perno([0, h / 2, 0], '+y', 0.32); }

export function hBancoMoto() {
  const d = new Moto();
  d.suave(H.gris, [44, 1.6, 30], [2, 0.8, 0], 0.5).cil(H.gris, 2.6, 17.4, [2, 10, 0], 'y', 24);
  return d.suave(H.grafito, [8, 1.6, 22], [2, 20.2, 0], 0.4);
}

// ---------- Freno trasero: bomba y deposito ----------
export function hBombaTrasera(parte) { // vertical; el pedal empuja desde abajo
  const d = new Moto();
  if (parte === 'cuerpo') { d.cil(H.tapaNegra, 1.1, 7.6, [0, 1.4, 0], 'y', 26).cil(H.tapaNegra, 0.75, 1.4, [0, 5.6, 0], 'y', 18); for (const y of [-1, 3.4]) d.suave(H.tapaNegra, [3.4, 1.5, 1], [1.2, y, 0.2], 0.3).perno([2.2, y, 0.7], '+z', 0.34); return d; }
  if (parte === 'piston') return d.cil(H.aluminio, 0.55, 3.6, [0, -0.6, 0], 'y', 18).cil(H.hule, 0.62, 0.35, [0, 0.8, 0], 'y', 18).cil(H.hule, 0.62, 0.35, [0, -1.4, 0], 'y', 18).resorte(H.acero, 0.45, 1.2, 4, 7, 0.07);
  if (parte === 'varilla') { d.cil(H.zinc, 0.35, 7, [0, -5.6, 0], 'y', 14).cil(H.zinc, 0.7, 0.3, [0, -2.4, 0], 'y', 18); for (let i = 0; i < 8; i++) d.aro(H.zinc, 0.35, 0.05, [0, -9 + i * 0.22, 0], 'y', 14); return d; }
  if (parte === 'seguro') return d.geo(H.acero, new THREE.TorusGeometry(0.72, 0.07, 8, 24, rad(310)), [0, -2.2, 0], [90, 0, 0]);
  if (parte === 'fuelle') return d.torno(H.hule, [[0.4, -5.2], [0.8, -4.9], [0.65, -4.4], [1.1, -3.9], [0.9, -3.4], [1.25, -2.9], [1.25, -2.4], [0.4, -2.4], [0.4, -5.2]], [0, 0, 0], 'y', 26);
  if (parte === 'horquilla') { for (const s of [-1, 1]) d.extr(H.zinc, conHuecos(rect(1.5, 3.4, 0.6, 0, -10), hueco(0.36, 0, -11)), ...orden(s * 0.65, s * 0.95)); return d.cil(H.zinc, 0.75, 1, [0, -8.5, 0], 'y', 6).caja(H.zinc, [1.3, 0.3, 1.9], [0, -8.5, 0]); }
  if (parte === 'pasador') return d.cil(H.zinc, 0.34, 2.6, [0, -11, 0], 'z', 14).cil(H.zinc, 0.6, 0.25, [0, -11, 1.3], 'z', 18).cil(H.zinc, 0.07, 1.2, [0, -11, -1.15], 'y', 8);
  if (parte === 'conector') return d.cil(H.negro, 0.65, 1, [-1.4, 4, 0], 'x', 18).tubo(H.negro, [[-1.8, 4, 0], [-2.3, 4.3, 0], [-2.3, 5.6, 0]], 0.42);
  return d.aro(H.hule, 0.5, 0.12, [-1.05, 4, 0], 'x', 24);
}
export function hDepositoTrasero(parte) {
  const d = new Moto();
  if (parte === 'vaso') return d.suave(H.beige, [5, 4.4, 3], [0, 0, 0], 0.6).cil(H.beige, 0.42, 1, [0, -2.6, 0], 'y', 14).caja(H.negroMate, [2, 0.08, 0.05], [0, 1.2, 1.51]).caja(H.negroMate, [2, 0.08, 0.05], [0, -0.8, 1.51]).suave(H.beige, [2, 1.6, 0.4], [0, 2.9, -1.2], 0.1);
  if (parte === 'diafragma') return d.suave(H.hule, [4.6, 0.3, 2.7], [0, 2.3, 0], 0.1).suave(H.hule, [3.4, 0.6, 1.8], [0, 2.05, 0], 0.15);
  if (parte === 'placa') return d.suave(H.plastico, [4.6, 0.2, 2.7], [0, 2.55, 0], 0.08);
  if (parte === 'tapa') { d.suave(H.negro, [5.3, 0.8, 3.3], [0, 3, 0], 0.3); for (const s of [-1, 1]) d.cil(H.zinc, 0.3, 0.15, [s * 1.9, 3.45, 0], 'y', 12); return d; }
  return d.suave(H.plastico, [5.6, 5, 0.3], [0, -0.2, 1.85], 0.12);
}
