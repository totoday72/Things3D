// Direccion, horquilla, manubrio, mandos, faro y tablero de la H'ness. Marco "hDir": y sube por
// el eje de direccion, x apunta al frente. El eje de la rueda queda en (4.64, 34.9).
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, polar, anillo, rad } from './../moto/forma.js';
import { arcoGuarda } from './../moto/chasis.js';
import { Moto, H, DEL, MARCOS_HNESS, lados } from './medidas.js';

const X = 4.64, Z = 9.6, EJE = 34.9;     // barras de la horquilla y altura del eje
const orden = (a, b) => [Math.min(a, b), Math.max(a, b)];
const lado = (s) => (s > 0 ? '+z' : '-z');
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const recto = (d, pos, f) => d.en(pos, [0, 0, -27.5], f);    // endereza respecto al suelo

// ---------- Horquilla ----------
export function hBarra(s) { // tubo interior de 41 mm
  const d = new Moto(), p = [X, 0, s * Z];
  d.torno(H.cromo, [[1.8, 45], [2.05, 45.3], [2.05, 106.2], [1.7, 106.4], [1.7, 104], [1.7, 46], [1.8, 45]], p, 'y', 36);
  return d;
}
export function hBotella(s) { // tubo exterior negro
  const d = new Moto(), p = [X, 0, s * Z];
  d.tornoSuave(H.tapaNegra, [[0, 30.6], [1.8, 30.8], [2.4, 32], [2.5, 40], [2.6, 42], [2.6, 62], [2.95, 62.6], [2.95, 66.6], [2.12, 66.8]], p, 'y', 40);
  d.buje(H.tapaNegra, 2.2, 0.85, s * Z - 2.5, s * Z + 2.5, [X, EJE]);
  for (const y of [54, 60]) d.suave(H.tapaNegra, [1.8, 1.8, 1.6], [X - 0.8, y, s * (Z - 2.6)], 0.3);
  if (s > 0) for (const y of [43.6, 50.4]) d.suave(H.tapaNegra, [5, 1.8, 1.5], [X - 4.2, y, Z - 1.6], 0.4); // orejas de la mordaza
  for (const y of [47, 49]) d.cil(H.tapaNegra, 0.7, 1, [X + 0.2, y + 6, s * (Z + 2.6)], 'z', 14);
  return d.perno([X + 2.2, 33, s * Z], '+x', 0.42);
}
export function hEnBarra(que) { // piezas interiores: el centro de la barra en x, z = 0
  const d = redonda();
  if (que === 'resorte') return new Moto().resorte(H.oscuroMetal, 1.35, 0, 36, 40, 0.2);
  if (que === 'rebote') return new Moto().resorte(H.oscuroMetal, 1.2, 0, 3.4, 4, 0.17);
  if (que === 'collar') return d.buje(H.acero, 1.45, 1.25, 0, 13, [0, 0], 'y');
  if (que === 'cilindro') { d.buje(H.aceroPulido, 0.8, 0.55, 0, 25, [0, 0], 'y').buje(H.aceroPulido, 1.6, 0.6, 23.6, 25, [0, 0], 'y'); for (const [y, a] of [[4, 0], [6, 1.6], [20, 3], [21.6, 4.6]]) d.cil(H.negroMate, 0.2, 0.06, [Math.cos(a) * 0.8, y, Math.sin(a) * 0.8], 'x', 10); return d; }
  if (que === 'aro') return d.buje(H.negroMate, 1.72, 1.55, 0, 0.6, [0, 0], 'y');
  if (que === 'tope') return d.torno(H.aluminio, [[0.8, 0], [1.75, 0], [1.75, 0.5], [1.5, 0.8], [1.1, 3.4], [0.8, 3.4], [0.8, 0]], [0, 0, 0], 'y', 32);
  if (que === 'tapa') return d.cil(H.cromo, 2, 0.7, [0, 0.35, 0], 'y', 36).cil(H.cromo, 1.35, 0.9, [0, 1, 0], 'y', 6).cil(H.zinc, 1.68, 1.6, [0, -0.8, 0], 'y', 30);
  if (que === 'deslizante' || que === 'guia') { const r = que === 'guia' ? 2.4 : 2.3, s = new THREE.Shape(); s.absarc(0, 0, r, rad(8), rad(352), false); s.absarc(0, 0, r - 0.2, rad(352), rad(8), true); s.closePath(); return d.placa(que === 'guia' ? H.laton : H.oscuroMetal, s, 0, que === 'guia' ? 2 : 1.6); }
  if (que === 'seguro') return new Moto().geo(H.acero, new THREE.TorusGeometry(2.5, 0.1, 8, 34, rad(325)), [0, 0, 0], [90, 0, 0]);
  if (que === 'reten') return d.buje(H.hule, 2.75, 2.08, 0, 1.1, [0, 0], 'y').aro(H.acero, 2.3, 0.07, [0, 1.1, 0], 'y');
  if (que === 'guardapolvo') return d.torno(H.hule, [[2.08, 0], [3.1, 0], [3.1, 0.6], [2.8, 0.9], [2.5, 1.7], [2.08, 1.8], [2.08, 0]], [0, 0, 0], 'y', 36);
  return d.buje(H.acero, 2.72, 2.12, 0, 0.25, [0, 0], 'y'); // respaldo
}

// ---------- Direccion ----------
const puente = (d, material, y, alto) => {
  const s = contorno([[-3.4, -3.4], [-3.4, 3.4], [X - 3.4, Z + 2.8], [X + 2.8, Z + 3], [X + 3.4, 4.4], [X + 2.6, 0], [X + 3.4, -4.4], [X + 2.8, -Z - 3], [X - 3.4, -Z - 2.8]], 2);
  s.holes.push(hueco(2.06, X, Z), hueco(2.06, X, -Z));
  return d.placa(material, s, y, y + alto, 0.3, 24);
};
export function hPuenteInferior() {
  const d = new Moto();
  puente(d, H.cuadro, 79.4, 3.4);
  d.buje(H.aceroPulido, 1.4, 1, 82, 105.6, [0, 0], 'y').cil(H.aceroPulido, 1.7, 1.6, [0, 83.4, 0], 'y', 28);
  for (let i = 0; i < 9; i++) d.aro(H.acero, 1.4, 0.07, [0, 102.6 + i * 0.36, 0], 'y', 26);
  lados((s) => { for (const y of [80.4, 81.8]) d.perno([X - 3.2, y, s * (Z - 0.6)], '-x', 0.45); });
  return d.suave(H.cuadro, [3, 1.4, 7], [X + 3.4, 80.6, 0], 0.3);
}
export function hPuenteSuperior() {
  const d = new Moto();
  puente(d, H.tapaNegra, 104, 2);
  lados((s) => d.suave(H.tapaNegra, [3.6, 2.2, 3.2], [0.4, 106.8, s * 5], 0.5).perno([X - 3.2, 105, s * (Z - 0.6)], '-x', 0.42));
  return d.buje(H.tapaNegra, 2.9, 2.2, 105.6, 106.6, [0, 0], 'y');
}
export function hTuercaPoste() { const d = redonda(); return d.cil(H.cromo, 1.75, 1.5, [0, 0.75, 0], 'y', 6).cil(H.cromo, 1.4, 0.4, [0, 1.6, 0], 'y', 28); }
export function hArandelaY(r, ri, g, m = 'zinc') { const d = redonda(); return d.buje(H[m], r, ri, 0, g, [0, 0], 'y'); }
export function hSeguroDir() { const d = new Moto(), s = circulo(2.4); for (let i = 0; i < 4; i++) { const p = polar(2.6, i * Math.PI / 2 + 0.4); d.caja(H.zinc, [0.9, 0.7, 0.12], [p[0], i % 2 ? 0.3 : -0.2, p[1]], [0, -(i * 90 + 23), 0]); } return d.placa(H.zinc, conHuecos(s, hueco(1.42)), 0, 0.12); }
export function hPistaY(r, ri) { const d = redonda(), p = [[ri, 0], [r, 0], [r, 0.9], [r - 0.3, 0.9], [ri + 0.12, 0.4], [ri, 0.4], [ri, 0]]; return d.torno(H.aceroPulido, p, [0, 0, 0], 'y', 40); }
export function hBolas(n = 23) { const d = redonda(); for (let i = 0; i < n; i++) { const [x, z] = polar(2.35, i / n * Math.PI * 2); d.geo(H.cromo, new THREE.SphereGeometry(0.3, 12, 10), [x, 0, z]); } return d.aro(H.laton, 2.35, 0.07, [0, 0, 0], 'y', 40); }

// ---------- Manubrio ----------
const MITAD = [[0.4, 109, 5], [0.7, 109.6, 9], [1.5, 114.4, 15.6], [1, 118.2, 20.4], [-0.8, 119.2, 25], [-4.4, 119.1, 37.4]];
export function hManubrio() {
  const d = new Moto();
  d.tubo(H.tapaNegra, [...MITAD.map(([x, y, z]) => [x, y, -z]).reverse(), [0.4, 109, 0], ...MITAD], 1.12, 160, 20);
  lados((s) => { for (let i = 0; i < 5; i++) d.aro(H.zinc, 1.12, 0.06, [0.4, 109, s * (4 + i * 0.5)], 'z', 18); });
  d.cajas = [[-1, 115, 25, 7, 10, 26], [-1, 115, -25, 7, 10, 26], [0.4, 109, 0, 3, 3, 20]];
  return d;
}
export function hTapaManubrio() { // sujetador superior, una sola pieza
  const d = new Moto();
  d.suave(H.tapaNegra, [3.8, 1.7, 13.4], [0.4, 110.4, 0], 0.5);
  lados((s) => { for (const x of [-1, 1.8]) d.allen([x, 111.1, s * 5], '+y', 0.45); });
  return d;
}
export function hTaponPerno() { const d = redonda(); return d.cil(H.hule, 0.6, 0.35, [0, 0, 0], 'y', 20); }
// Dibuja a lo largo del puño: z crece hacia la punta.
const ZP = 31.4;
const enPuno = (s, f) => new Moto().en([-2.6, 119.15, s * ZP], [0, s > 0 ? -15.6 : 15.6, 0], (d) => f(d, s));
export function hPuno(s) {
  return enPuno(s, (d) => {
    d.cil(H.hule, 1.68, 11.6, [0, 0, 0], 'z', 30).cil(H.hule, 2.2, 0.6, [0, 0, -s * 5.8], 'z', 30);
    for (let i = 0; i < 12; i++) for (let k = 0; k < 14; k++) d.caja(H.hule, [0.34, 0.5, 0.6], [...polar(1.68, k / 14 * Math.PI * 2 + (i % 2) * 0.22), -4.8 + i * 0.86], [0, 0, k / 14 * 360 + (i % 2) * 12.6]);
    if (s > 0) d.buje(H.plastico, 2.3, 1.25, -7.4, -6);
  });
}
export function hContrapesoManubrio(s) { return enPuno(s, (d) => d.cil(H.tapaNegra, 1.75, 2.2, [0, 0, s * 7.2], 'z', 30).cil(H.zinc, 0.5, 0.2, [0, 0, s * 8.35], 'z', 16)); }
const iconos = (clave, filas) => impreso(`hness-ic-${clave}`, 128, 320, (c, w, h) => { c.fillStyle = '#191b1e'; c.fillRect(0, 0, w, h); filas.forEach((t, i) => texto(c, t, w / 2, h * (i + 0.5) / filas.length, 30, '#e8eaeb', { alinear: 'center' })); });
export function hMando(s) { // cajas de interruptores
  return enPuno(s, (d) => {
    d.suave(H.negro, [4.4, 5, 3.8], [0, -0.2, -s * 8.4], 0.9);
    if (s > 0) return d.suave(H.rojo, [0.9, 1.5, 1.8], [-2.3, 1.3, -8.4], 0.3).suave(H.gris, [0.9, 1.3, 1.8], [-2.3, -1.3, -8.4], 0.3).cil(H.rojo, 0.42, 0.4, [-2.4, 0, -8.4], 'x', 16).lamina(iconos('der', ['⊗ ○', '▲', 'START']), 1, 3.4, [-2.23, 0, -9.7], '-x');
    d.lamina(iconos('izq', ['LUZ', '◄ ►', 'BOCINA', 'MENÚ']), 1, 3.8, [-2.23, -0.2, 9.8], '-x');
    return d.suave(H.gris, [0.8, 0.8, 1.6], [-2.3, 1.6, 8.2], 0.2).suave(H.gris, [0.9, 0.8, 1.4], [-2.4, 0.5, 8.2], 0.3).cil(H.gris, 0.5, 0.6, [-2.4, -0.7, 8.2], 'x', 18).suave(H.gris, [0.7, 0.7, 1.5], [-2.3, -1.8, 8.2], 0.2);
  });
}
export function hTapaMando() { return enPuno(-1, (d) => d.suave(H.negro, [1.2, 4.6, 3.6], [2.2, -0.2, 8.4], 0.4).cil(H.zinc, 0.25, 0.3, [2, -2.6, 8.4], 'y', 8)); }
export function hBasePalanca() { // soporte de la palanca de embrague
  return enPuno(-1, (d) => {
    d.buje(H.tapaNegra, 1.95, 1.16, 11.4, 13.4).suave(H.tapaNegra, [3.8, 1.6, 3], [3, -0.2, 11.8], 0.4).cil(H.tapaNegra, 0.85, 2.2, [1.2, 1.8, 12.4], 'y', 18).cil(H.zinc, 0.75, 1.8, [3.6, -0.2, 14.2], 'z', 16);
    d.perno([-1.6, 0.8, 12.4], '-x', 0.32);
  });
}
export function hPalanca(s) {
  return enPuno(s, (d) => {
    const z = (v) => s * v, p = [[3.4, -11.6], [5.2, -11.2], [6.2, -7], [6.9, 0], [6.2, 5.6], [6.5, 7], [5.4, 7.2], [4.9, 5.2], [5.6, 0], [4.9, -6], [3.6, -9.2]].map(([x, v]) => [x, -z(v)]);
    d.placa(H.pulido, contorno(p, 1), -0.75, 0.25, 0.32).geo(H.pulido, new THREE.SphereGeometry(0.95, 20, 14), [5.95, -0.25, z(6.8)]);
  });
}
export function hCubrePalanca() { return enPuno(-1, (d) => d.suave(H.hule, [4.8, 2.3, 3.6], [3.3, 0, 11.6], 0.9)); }
export function hPernoPalanca(s) { return enPuno(s, (d) => d.cil(H.zinc, 0.4, 2.2, [4.1, -0.2, -s * 11], 'y', 14).cil(H.zinc, 0.7, 0.35, [4.1, 1, -s * 11], 'y', 18)); }
export function hAjusteCable() { return enPuno(-1, (d) => d.cil(H.zinc, 0.75, 0.8, [3.6, -0.2, 15.4], 'z', 20).cil(H.zinc, 0.42, 2.4, [3.6, -0.2, 16.4], 'z', 14)); }
export function hCilindroMaestro(parte) { // bomba del freno delantero con su deposito
  return enPuno(1, (d) => {
    if (parte === 'cuerpo') return d.cil(H.tapaNegra, 1.15, 7.6, [2.8, 0, -13.6], 'z', 24).suave(H.tapaNegra, [4.2, 2.4, 5], [2.4, 1.6, -13], 0.5).caja(H.tapaNegra, [3.4, 1.5, 2.4], [1.4, 0, -11.8]).suave(H.tapaNegra, [2.6, 0.9, 2], [4, 0.4, -10.6], 0.2).cil(H.vidrio, 0.5, 0.1, [0.32, 1.6, -13], 'x', 18);
    if (parte === 'abrazadera') return d.suave(H.tapaNegra, [1.4, 3.6, 2], [-1.5, 0, -11.8], 0.5).perno([-2.1, 1.1, -11.8], '-x', 0.3).perno([-2.1, -1.1, -11.8], '-x', 0.3);
    if (parte === 'diafragma') return d.suave(H.hule, [4, 0.25, 4.8], [2.4, 2.95, -13], 0.1).suave(H.hule, [2.8, 0.7, 3.4], [2.4, 2.6, -13], 0.2);
    if (parte === 'placa') return d.suave(H.plastico, [4.1, 0.2, 4.9], [2.4, 3.15, -13], 0.08);
    if (parte === 'tapa') return d.suave(H.tapaNegra, [4.4, 0.7, 5.2], [2.4, 3.5, -13], 0.3).cil(H.zinc, 0.28, 0.12, [1.2, 3.88, -11.4], 'y', 12).cil(H.zinc, 0.28, 0.12, [3.6, 3.88, -14.6], 'y', 12);
    if (parte === 'piston') return d.cil(H.aluminio, 0.6, 4, [2.8, 0, -11.4], 'z', 18).cil(H.hule, 0.68, 0.4, [2.8, 0, -12.6], 'z', 18).cil(H.hule, 0.68, 0.4, [2.8, 0, -10.6], 'z', 18);
    if (parte === 'fuelle') return d.cil(H.hule, 0.95, 1.1, [2.8, 0, -9.4], 'z', 20);
    if (parte === 'seguro') return d.geo(H.acero, new THREE.TorusGeometry(0.75, 0.07, 8, 24, rad(310)), [2.8, 0, -9.8]);
    if (parte === 'protector') return d.suave(H.hule, [3, 1.8, 1.2], [3.6, -0.2, -17.6], 0.3);
    return d.suave(H.negro, [1.5, 1, 2.4], [2.6, -1.7, -11.4], 0.2).cil(H.negroMate, 0.22, 2, [1.8, -2, -12.8], 'z', 10); // interruptor de freno
  });
}
export function hEspejo(s) { // redondo, cromado
  const d = enPuno(s, (q) => q.cil(H.cromo, 0.85, 0.9, [1.2, 3.4, -s * 12.4], 'y', 6));
  d.tubo(H.cromo, [[0.6, 122.6, s * 19], [1.4, 125.4, s * 19.2], [5, 131, s * 22.6], [8.4, 136, s * 25.8]], 0.5, 44, 14);
  return d.en([9, 139.4, s * 27.4], [0, s * 6, -27.5], (q) => {
    q.tornoSuave(H.cromo, [[0, 1.9], [2.4, 1.75], [4.4, 1.1], [5.2, 0.2], [5.3, -0.5], [4.95, -0.7]].reverse(), [0, 0, 0], 'x', 56);
    q.cil(H.espejo, 4.95, 0.12, [-0.6, 0, 0], 'x', 56).cil(H.cromo, 0.9, 1.2, [1.7, -1.6, -s * 0.6], 'x', 18);
  });
}
export function hPartEspejo(s, cual) { return enPuno(s, (d) => (cual === 'adaptador' ? d.cil(H.zinc, 0.75, 1, [1.2, 2.6, -s * 12.4], 'y', 6).cil(H.zinc, 0.5, 1.8, [1.2, 2, -s * 12.4], 'y', 14) : cual === 'tuerca' ? d.cil(H.zinc, 0.95, 0.6, [1.2, 3.15, -s * 12.4], 'y', 6) : d.cil(H.hule, 1.15, 0.9, [1.2, 3.35, -s * 12.4], 'y', 22))); }

// ---------- Faro ----------
const FARO = [16.6, 90, 0];
export function hLunaFaro(parte) {
  const d = new Moto();
  return recto(d, FARO, (q) => {
    if (parte === 'caja') {
      q.tornoSuave(H.tapaNegra, [[0, -9], [4, -8.8], [7, -6.8], [8.7, -3], [9.1, 0.6]], [0, 0, 0], 'x', 60);
      lados((s) => q.cil(H.tapaNegra, 1.3, 1.6, [-2.4, 0, s * 8.8], 'z', 22));
    } else if (parte === 'aro') {
      q.torno(H.cromoDoble, [[9.1, 0], [9.6, 0.1], [9.7, 1.2], [9.3, 2.6], [8.5, 3.2], [8.3, 2.6]], [0, 0, 0], 'x', 72);
    } else if (parte === 'fijador') q.suave(H.zinc, [1.2, 0.8, 0.9], [1.4, 0, 0], 0.15);
    else { // optica LED: cuatro celdas, aro de posicion y mica transparente
      q.tornoSuave(H.cromoDoble, [[2, -3.4], [6, -2.2], [8.2, 0.6]], [0, 0, 0], 'x', 60).cil(H.plastico, 6.4, 0.5, [-3.2, 0, 0], 'x', 40).cil(H.aluminio, 5, 1.6, [-4.2, 0, 0], 'x', 30);
      q.aro(H.luzBlanca, 7.5, 0.34, [1.5, 0, 0], 'x', 72);
      lados((s) => { q.suave(H.luzBlanca, [1.2, 2.6, 3.4], [0.2, 1.9, s * 2.6], 0.5).suave(H.luzBlanca, [1.2, 2, 3], [0, -2.6, s * 2.4], 0.5).suave(H.negro, [2, 0.7, 6.4], [0, -0.4, s * 3.4], 0.15); });
      q.suave(H.negro, [1.6, 8, 0.45], [0, 0, 0], 0.12);
      q.tornoSuave(H.mica, [[0, 3.9], [4, 3.7], [7, 3.2], [8.3, 2.5]].reverse(), [0, 0, 0], 'x', 60);
      q.tubo(H.negroMate, [[-5, 0, 0], [-6.6, -0.6, 0.6], [-7.6, -2, 0.8]], 0.4);
    }
  });
}
export function hSoporteFaro(s) { // oreja que abraza la barra
  const d = new Moto();
  d.buje(H.tapaNegra, 2.35, 2.07, 85, 87, [0, 0], 'y').buje(H.tapaNegra, 2.35, 2.07, 99, 101, [0, 0], 'y');
  for (const g of d.partes.get(H.tapaNegra)) g.translate(X, 0, s * Z);
  d.extr(H.tapaNegra, contorno([[X - 1, 85], [X + 3, 85], [X + 9, 87.6], [X + 11.6, 90], [X + 10, 93], [X + 3, 101], [X - 1, 101]], 1.4), ...orden(s * (Z + 1.8), s * (Z + 2.2)));
  return d.perno([X + 9.4, 90.4, s * (Z + 2.2)], lado(s), 0.6);
}
export function hBaseFaro() { const d = new Moto(); return d.tubo(H.cuadro, [[8, 81, -3], [11, 80.6, -3], [14, 82, -1.6], [14, 82, 1.6], [11, 80.6, 3], [8, 81, 3]], 0.5, 50, 12); }

// ---------- Tablero ----------
const MED = [9.4, 109.4, 0];
const enTablero = (f) => new Moto().en(MED, [0, 0, -27.5 + 34], f);
const caratula = () => impreso('hness-tablero', 1024, 1024, (c, w) => {
  const m = w / 2; c.fillStyle = '#0b0c0e'; c.fillRect(0, 0, w, w);
  for (let v = 0; v <= 180; v += 5) {
    const a = Math.PI * (0.78 + 1.44 * v / 180), g = v % 20 === 0, R = 480;
    c.strokeStyle = '#eef1f2'; c.lineWidth = g ? 10 : 4; c.beginPath(); c.moveTo(m + Math.cos(a) * R, m + Math.sin(a) * R); c.lineTo(m + Math.cos(a) * (R - (g ? 46 : 24)), m + Math.sin(a) * (R - (g ? 46 : 24))); c.stroke();
    if (g) texto(c, String(v), m + Math.cos(a) * (R - 92), m + Math.sin(a) * (R - 92), 58, '#eef1f2', { alinear: 'center' });
  }
  texto(c, 'km/h', m, 300, 44, '#b9c0c4', { alinear: 'center' });
  c.fillStyle = '#c9d6d2'; c.fillRect(300, 580, 424, 210); texto(c, 'N', 366, 648, 104, '#14181a', { alinear: 'center', peso: 800 });
  texto(c, '12:35', 570, 632, 70, '#14181a', { alinear: 'center' }); texto(c, '000350 km', 512, 740, 58, '#14181a', { alinear: 'center' });
  [['ABS', '#e8a21c'], ['HSTC', '#e8a21c'], ['◄ ►', '#35d06a'], ['≡D', '#4aa3ff']].forEach(([t, col], i) => texto(c, t, 290 + i * 150, 868, 38, col, { alinear: 'center' }));
  c.strokeStyle = '#e5351f'; c.lineWidth = 13; c.beginPath(); c.moveTo(m, m); c.lineTo(m + Math.cos(Math.PI * 0.78) * 400, m + Math.sin(Math.PI * 0.78) * 400); c.stroke();
  c.fillStyle = '#2a2d31'; c.beginPath(); c.arc(m, m, 46, 0, 7); c.fill();
}, { emite: 0.35, roughness: 0.4 });
export function hMedidor(parte) {
  return enTablero((q) => {
    if (parte === 'reloj') return q.cil(H.negro, 4.9, 2.6, [0, -1, 0], 'y', 48).geo(caratula(), new THREE.CircleGeometry(4.9, 60), [0, 0.32, 0], [-90, 0, -90]);
    if (parte === 'arriba') return q.torno(H.cromoDoble, [[4.9, 0.4], [5.1, 1.5], [5.7, 1.6], [5.9, 0.8], [5.9, -1]], [0, 0, 0], 'y', 64).cil(H.mica, 5, 0.15, [0, 1.2, 0], 'y', 48);
    if (parte === 'abajo') return q.tornoSuave(H.plastico, [[0, -5], [3, -4.9], [5, -3.6], [5.7, -1]], [0, 0, 0], 'y', 56).cil(H.plastico, 1.2, 1.4, [1, -5.4, 0], 'y', 20);
    if (parte === 'goma') return q.cil(H.hule, 1.5, 1.2, [1, -6.1, 0], 'y', 24);
    if (parte === 'guia') return q.tubo(H.zinc, [[3, -5, 3], [4, -7, 3.4], [5.4, -7.6, 2], [5.4, -7.6, -1]], 0.22);
    lados((s) => q.tubo(H.cuadro, [[-1.4, -4.4, s * 3], [-3.6, -5, s * 4], [-6.6, -4.4, s * 4.6]], 0.45)); // soporte
    return q.suave(H.cuadro, [5, 0.35, 8.6], [-0.6, -5.4, 0], 0.12).perno([-1.6, -5.6, 2.6], '-y', 0.36).perno([-1.6, -5.6, -2.6], '-y', 0.36);
  });
}
export function hInterruptorLlave() {
  const d = new Moto(); // va a un lado del puente superior
  d.cil(H.negro, 1.8, 5, [0, -2.2, 0], 'y', 30).cil(H.negro, 2.1, 1.2, [0, 0.9, 0], 'y', 32).cil(H.cromo, 1.35, 0.2, [0, 1.6, 0], 'y', 28).caja(H.negroMate, [0.9, 0.06, 0.18], [0, 1.72, 0]);
  return d.extr(H.fundicion, conHuecos(rect(6, 1.8, 0.8, 0, -1.4), hueco(0.4, -2.4, -1.4), hueco(0.4, 2.4, -1.4)), -2.2, -1.4);
}
export function hLlaves() { const d = new Moto(); return d.caja(H.pulido, [0.85, 3.2, 0.18], [0, 1.6, 0]).suave(H.negro, [2.8, 2.8, 0.7], [0, 4.4, 0], 0.6).cil(H.cromo, 0.7, 0.72, [0, 4.5, 0], 'z', 20).aro(H.zinc, 1.3, 0.1, [0, 6.6, 0], 'z', 24); }
export function hEmblemaRedondo(r, t) { const d = redonda(); return d.cil(H.cromo, r, 0.12, [0, 0, 0], 'y', 28).geo(impreso(`hness-em-${t}`, 128, 128, (c, w) => { c.fillStyle = '#17181a'; c.fillRect(0, 0, w, w); texto(c, t, w / 2, w / 2, 40, '#f1f2f3', { alinear: 'center', peso: 800 }); }), new THREE.CircleGeometry(r * 0.88, 28), [0, 0.07, 0], [-90, 0, -90]); }

// ---------- Guardabarros delantero (coordenadas de la moto) ----------
const RG = 35;
export function hGuardaDelantero() {
  const d = new Moto();
  arcoGuarda(d, H.guardaDel, [DEL.x, DEL.y], RG, 38, 186, 12.6, 4.4, 40);
  d.cajas = [[DEL.x, DEL.y + 30, 0, 40, 10, 12], [40, 44, 0, 6, 20, 12]];
  return d;
}
export function hTiranteGuarda() { // aro metalico que lo une a las botellas
  const d = new Moto(), inv = MARCOS_HNESS.hDir, en = (x, y) => new THREE.Vector3(x, y, 0).applyMatrix4(inv).toArray();
  lados((s) => {
    const [a, b] = [en(X - 0.8, 54), en(X - 0.8, 60)], m = en(X - 0.8, 57);
    d.en([m[0], m[1], s * 6.65], [0, 0, 27.5], (q) => q.suave(H.cuadro, [2.4, 9, 0.35], [0, 0, 0], 0.15));
    for (const p of [a, b]) d.perno([p[0], p[1], s * 6.45], lado(-s), 0.4);
  });
  const arco = Array.from({ length: 15 }, (_, i) => { const a = rad(-78 + 156 * i / 14); const [x, y] = en(X - 0.8, 60); return [x, y + Math.cos(a) * 3.4 + 1.2, Math.sin(a) * 6.7]; });
  return d.tubo(H.cuadro, arco, 0.4, 50, 10);
}
export function hReflectorHorq(s, parte) {
  const d = new Moto();
  if (parte === 'soporte') return d.suave(H.negro, [3, 7.4, 0.5], [X + 0.4, 54, s * (Z + 3.2)], 0.2);
  return d.suave(H.micaAmbar, [2.7, 6.4, 0.6], [X + 0.4, 54, s * (Z + 3.7)], 0.25).suave(H.negro, [3, 6.8, 0.3], [X + 0.4, 54, s * (Z + 3.4)], 0.12);
}
// Direccional redonda de LED: brazo hacia +z o -z, luz hacia +x.
export function hDireccional(s, atras) {
  const d = new Moto(), z = s * 5.6;
  d.cil(H.tapaNegra, 0.75, 4, [0, 0, s * 1.6], 'z', 20).cil(H.hule, 1.1, 0.9, [0, 0, 0], 'z', 20);
  d.tornoSuave(atras ? H.tapaNegra : H.cromo, [[0, -2.6], [1.6, -2.4], [2.7, -1.2], [2.9, 0.4]], [0, 0, z], 'x', 40).aro(H.cromo, 2.85, 0.18, [0.5, 0, z], 'x', 44);
  d.cil(atras ? H.micaAmbar : H.blanco, 1.1, 0.3, [0.3, 0, z], 'x', 28).cil(H.pulido, 2.7, 0.1, [0.1, 0, z], 'x', 36);
  return d.tornoSuave(H.mica, [[2.8, 0.5], [2.4, 1.2], [1.2, 1.6], [0, 1.7]], [0, 0, z], 'x', 40);
}
export function hSoporteDir(s) { return new Moto().buje(H.tapaNegra, 2.4, 2.07, 0, 2.2, [0, 0], 'y').suave(H.tapaNegra, [2, 2, 3.4], [0.8, 1.1, s * 3], 0.3); }
export function hGrapaCable() { return new Moto().buje(H.zinc, 0.7, 0.5, -0.3, 0.3).caja(H.zinc, [0.12, 1.4, 0.6], [0.64, -0.9, 0]).perno([0.7, -1.2, 0], '+x', 0.26); }
export function hInterruptorEmbrague() { return enPuno(-1, (d) => d.suave(H.negro, [1.2, 0.9, 2], [1.8, -1.6, 11], 0.2).tubo(H.negroMate, [[1.4, -1.9, 12], [0.6, -2.4, 13.4], [0, -3, 15]], 0.16)); }
