// Interior del Jeep Wrangler Rubicon 2026: tablero, pantalla, consola y lo propio de las cuatro puertas.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, rect, polar } from './../moto/forma.js';
import { J, Moto, par, lados, redonda, curva, suave, ancho, pisoY, LARGO } from './medidas.js';

const N = J.interior, O = J.interiorOscuro;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(8).reverse());

export function jlAlfombra() { // de los pedales a los pies de la segunda fila
  const d = new Moto(), y = (x, z) => pisoY(x, z) + 1.3 + 5 * suave((Math.abs(z) - 62) / 5);
  return d.piel(J.alfombra, tira(56, (t) => tira(60, (u) => { const x = 79 - 194 * t, z = -67 + 134 * u; return [x, y(x, z), z]; })), { tapas: false, cerrada: false }); }
const visera = (z) => 5 * suave((19 - Math.abs(z + 36)) / 6);
const cara = curva([[78, 56], [84, 51], [92, 47], [100, 45], [104, 44.4], [112, 44], [118, 46]]);
export function jlTablero() { // cuerpo horizontal con una franja acolchada y costura roja
  const d = new Moto(), sec = (z) => { const h = visera(z), k = 2.4 * suave((Math.abs(z) - 58) / 10), c = (x, y) => [x + (x < 58 ? k : 0), y, z];
    return [c(64, 88), c(65, 112), c(62, 116.4), c(56, 118 + h * 0.4), c(48, 117.8 + h), c(43.4, 116.4 + h), c(41.8, 114.6 + h * 0.9), c(42.8, 113.4 + h * 0.7), c(cara(111) + (h ? 1.5 : 0.6), 111), c(cara(104), 104), c(cara(98), 98), c(cara(92), 92), c(cara(86), 86), c(cara(80), 80), c(58, 78)]; };
  d.piel(N, tira(110, (t) => sec(-68 + 136 * t)));
  const franja = (z0, z1) => { d.piel(J.banda, tira(24, (t) => { const z = z0 + (z1 - z0) * t, k = 2.4 * suave((Math.abs(z) - 58) / 10); return [[45 + k, 111.4, z], [42.6 + k, 110.4, z], [42.2 + k, 107, z], [43 + k, 103.4, z], [46 + k, 102.8, z]]; })); for (const y of [109.8, 104]) d.tubo(J.costura, tira(14, (t) => { const z = z0 + 0.6 + (z1 - z0 - 1.2) * t; return [y > 107 ? 42.3 : 42.6, y, z].map((v, i) => (i ? v : v + 2.4 * suave((Math.abs(z) - 58) / 10))); }), 0.13, 40, 5); };
  franja(16.4, 66); franja(-66, -55.6); return d; }
export function jlMarcoCentral() { // columna central: pantalla, rejillas y mandos; mira hacia +z
  const d = new Moto(), f = contorno([[-14, -20], [14, -20], [15.6, 2], [15.6, 19.4], [-15.6, 19.4], [-15.6, 2]], 2.4); f.holes.push(huecoDe([[-13, 0.6], [13, 0.6], [13, 3.6], [-13, 3.6]], 0.7), huecoDe([[-12, -9], [12, -9], [12, -1], [-12, -1]], 1), huecoDe([[-12, -17.6], [12, -17.6], [12, -10.4], [-12, -10.4]], 0.8));
  return d.extr(O, f, -10, 0.8, 0.5); }
export function jlPantalla() { // Uconnect 5 de 12.3 pulgadas; mira hacia +z
  const d = new Moto(); return d.suave(J.negroBrillante, [30.6, 13.2, 2.4], [0, 0, 0], 0.9).geo(impreso('jl-radio', 768, 306, (c, w, h) => { const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#101a24'); g.addColorStop(1, '#24303a'); c.fillStyle = g; c.fillRect(0, 0, w, h); texto(c, 'Off Road+', 40, 44, 32, '#ffffff'); texto(c, '12:30', w - 40, 44, 30, '#cfd8de', { alinear: 'right' });
    const filas = [['Inclinación', '0°'], ['Balanceo', '0°'], ['Transferencia', '4H']]; filas.forEach(([a, b], i) => { c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(36 + i * 236, 84, 224, 130); texto(c, a, 148 + i * 236, 112, 24, '#aebac2', { alinear: 'center' }); texto(c, b, 148 + i * 236, 168, 54, i === 2 ? '#ff5a4d' : '#ffffff', { alinear: 'center' }); });
    ['Radio', 'Mapa', 'Clima', 'Cámara', 'Teléfono'].forEach((t, i) => texto(c, t, 90 + i * 147, 262, 25, '#dfe6ea', { alinear: 'center' })); }, { emite: 0.55 }), new THREE.PlaneGeometry(29, 11.6), [0, 0, 1.24]).suave(O, [12, 6, 4], [0, -1, -2.8], 0.8); }
export function jlRejillaCentral() { const d = new Moto(); lados((s) => { d.suave(J.negroMate, [12.2, 2.8, 0.6], [s * 6.3, 0, -2.4], 0.2); for (let i = 0; i < 3; i++) d.suave(O, [11.8, 0.3, 1.6], [s * 6.3, -0.8 + i * 0.8, -0.6], 0.1); d.suave(J.negroBrillante, [0.9, 1.6, 0.8], [s * 6.3, 0, 0.3], 0.2); }); return d; }
export function jlControlClima() { // tres perillas: temperatura, volumen y temperatura
  const d = new Moto(); d.suave(J.negro, [23.8, 7.8, 6], [0, 0, -3], 0.4); for (const x of [-8.4, 0, 8.4]) d.cil(O, 2.5, 2, [x, 0.6, 1], 'z', 36).cil(J.plata, 2.55, 0.24, [x, 0.6, 0.6], 'z', 36).cil(J.negroBrillante, 1.9, 0.1, [x, 0.6, 2.05], 'z', 32); for (let i = 0; i < 8; i++) d.suave(J.negroMate, [2.2, 1.2, 0.5], [-9.6 + i * 2.74, -2.9, 0.2], 0.2).caja(J.blanco, [0.8, 0.2, 0.05], [-9.6 + i * 2.74, -2.9, 0.47]); return d; }
export function jlBotonera() { // vidrios, desconexion de la barra, bloqueos de los ejes y auxiliares
  const d = new Moto(), b = (x, y, w, m) => d.suave(J.negroMate, [w, 2.6, 0.9], [x, y, 0.3], 0.3).caja(m, [w * 0.4, 0.4, 0.06], [x, y + 0.5, 0.78]); d.suave(J.negro, [23.8, 7, 5], [0, 0, -2.5], 0.3);
  for (let i = 0; i < 6; i++) b(-9.8 + i * 3.92, 1.8, 3.5, J.blanco); b(-8.8, -1.8, 5.4, J.ledAmbar); b(-3, -1.8, 5.4, J.ledAmbar); for (let i = 0; i < 4; i++) b(2.2 + i * 2.8, -1.8, 2.5, J.blanco); return d; }
export const jlInstrumentos = (g) => new Moto().en([0, 0, 0], [-g, 0, 0], (d) => { // dos relojes y pantalla de 7 pulgadas; mira hacia +z
  d.suave(O, [34, 14, 5], [0, 0, -2.8], 2.4);
  const reloj = (clave, max, paso, rotulo) => impreso(`jl-${clave}`, 256, 256, (c) => { c.fillStyle = '#0c0d0e'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill(); c.translate(128, 128);
    for (let i = 0; i <= max; i += paso) { const a = (0.75 + 1.5 * i / max) * Math.PI; c.strokeStyle = '#f2f4f5'; c.lineWidth = 4; c.beginPath(); c.moveTo(Math.cos(a) * 116, Math.sin(a) * 116); c.lineTo(Math.cos(a) * 100, Math.sin(a) * 100); c.stroke(); texto(c, String(i), Math.cos(a) * 80, Math.sin(a) * 80 + 4, 22, '#f2f4f5', { alinear: 'center' }); }
    texto(c, rotulo, 0, 62, 18, '#cfd3d6', { alinear: 'center' }); c.strokeStyle = '#e8412c'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(0.75 * Math.PI) * 92, Math.sin(0.75 * Math.PI) * 92); c.stroke(); c.fillStyle = '#26282b'; c.beginPath(); c.arc(0, 0, 14, 0, 7); c.fill(); });
  for (const [x, m] of [[-11.6, reloj('rpm', 8, 1, 'RPM x1000')], [11.6, reloj('kmh', 220, 20, 'km/h')]]) d.geo(m, new THREE.CircleGeometry(4.9, 44), [x, 0, -0.2]).aro(J.rojo, 5, 0.22, [x, 0, 0], 'z', 48);
  d.geo(impreso('jl-7', 330, 230, (c, w, h) => { c.fillStyle = '#05090c'; c.fillRect(0, 0, w, h); texto(c, 'Jeep', w / 2, 52, 44, '#dfe5e8', { peso: 900, alinear: 'center' }); texto(c, '4H', w / 2, 118, 56, '#ff5a4d', { alinear: 'center' }); texto(c, '24 °C     12345 km', w / 2, 194, 24, '#c4ced4', { alinear: 'center' }); }, { emite: 0.5 }), new THREE.PlaneGeometry(11.6, 8.1), [0, 0, -0.1]); });
export const jlLateralRollo = par(() => { const d = new Moto(); d.tubo(J.negroMate, [[20, 169, 54], [4, 172.4, 55.4], [-20, 173.6, 56], [-46, 174.4, 56], [-120, 174.8, 56], [-190, 173.4, 56], [-208, 166, 56.6], [-217, 144, 60], [-221.5, 118, 62], [-222.5, 93, 62]], 3.2, 150, 18); return d.suave(J.negroBrillante, [12, 1, 12], [-220.5, 92.8, 62], 0.4); });
export const jlForroPuertaTras = par(() => { const d = new Moto(), f = contorno([[-54, 61], [-54, 116.6], [-119, 116.6], [-118.4, 86], [-115, 72], [-110.6, 61]], 4), g = (x, y) => [x, y, ancho(x, y) - 7.4]; f.holes.push(huecoDe([[-60, 65], [-60, 76], [-96, 76], [-96, 65]], 3));
  const z = ancho(-86, 94) - 7.4; d.lamina(N, f, g, { paso: 7, canto: -1.6, dentro: [-86, 90, 200] }).suave(O, [44, 5, 6.4], [-85, 93, z - 3], 2).suave(J.banda, [34, 1.6, 6], [-86, 95.6, z - 3], 0.7).tubo(J.costura, [[-70, 96.5, z - 5.6], [-102, 96.5, z - 5.6]], 0.13, 8, 5).suave(J.negroMate, [36, 12, 1], [-78, 70.4, z + 0.2], 1);
  for (let i = 0; i < 8; i++) d.caja(J.negro, [0.3, 10, 0.3], [-94 + i * 4.4, 70.4, z - 0.5]); return d; });
export function jlSelector() { // palanca de la caja automatica con boton y reloj de marchas
  const d = new Moto(); return d.suave(J.negroBrillante, [15, 1, 11], [0, 0, 0], 0.4).geo(impreso('jl-prnd', 64, 256, (c) => { c.fillStyle = '#0b0c0d'; c.fillRect(0, 0, 64, 256); ['P', 'R', 'N', 'D', 'M'].forEach((t, i) => texto(c, t, 32, 34 + i * 47, 34, t === 'P' ? '#ff5a4d' : '#e8ecee', { alinear: 'center' })); }, { emite: 0.4 }), new THREE.PlaneGeometry(2.4, 11), [0, 0.56, -4], [-90, 0, 90])
    .tubo(J.cromo, [[0, 0, 1], [-0.6, 7, 1], [-1.8, 13, 1]], 0.7, 24, 14).suave(J.negroMate, [5, 5.4, 6.6], [-2.4, 15.6, 1], 1.8).suave(J.plata, [5.2, 0.8, 6.8], [-2.4, 13.6, 1], 0.3).suave(J.cromo, [1.6, 1.4, 0.8], [-2, 16, -2.6], 0.3); }
