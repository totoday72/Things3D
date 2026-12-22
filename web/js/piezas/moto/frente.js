// Direccion, horquilla, manubrio, faro y tablero. Marco "dir": y sube por el eje de
// direccion, x apunta al frente. El eje de la rueda queda en (4.9, 29.2).
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { Moto, P, contorno, rect, circulo, hueco, conHuecos, polar, anillo, rad, MARCOS, EJE_DELANTERO } from './forma.js';
import { arcoGuarda } from './chasis.js';

const X = 4.9, Z = 9;                    // barras de la horquilla
const doble = (f) => { for (const s of [-1, 1]) f(s); };

// ---------- Horquilla ----------
export function barraInterior(s) {
  const d = new Moto();
  return d.cil(P.cromo, 1.35, 46, [X, 63, s * Z], 'y', 28).cil(P.zinc, 1.5, 0.5, [X, 86.2, s * Z], 'y', 6);
}
export function botella(s) {
  const d = new Moto();
  d.tornoSuave(P.plata, [[0, 25.4], [1.4, 25.4], [1.9, 26.6], [1.95, 34], [2.05, 36], [2.05, 54], [2.35, 54.6], [2.35, 57.6], [1.5, 57.8]], [X, 0, s * Z], 'y', 32);
  d.buje(P.plata, 1.6, 0.66, s * Z - 1.9, s * Z + 1.9, [X, 29.2]);
  // Orejas del guardabarros y tope del plato de freno
  for (const y of [47.4, 53]) d.suave(P.plata, [1.6, 1.5, 1.4], [X - 0.6, y, s * (Z - 1.9)], 0.3);
  if (s < 0) d.suave(P.plata, [1.6, 5, 1.2], [X - 1.8, 36, s * (Z - 1)], 0.4);
  return d.cil(P.zinc, 0.4, 0.4, [X + 1.7, 27.6, s * Z], 'x', 6);
}
export function resorteHorquilla(s) { return new Moto().en([X, 40, s * Z], [0, 0, 0], (d) => d.resorte(P.oscuroMetal, 0.95, 0, 34, 44, 0.16)); }
export function cilindroHorquilla(s) {
  const d = new Moto();
  d.cil(P.aceroPulido, 0.62, 24, [X, 40.4, s * Z], 'y', 18).cil(P.aceroPulido, 0.98, 1.2, [X, 52.4, s * Z], 'y', 20).aro(P.negro, 0.98, 0.09, [X, 52.4, s * Z], 'y', 24);
  return d.resorte(P.oscuroMetal, 0.85, 48.6, 51.6, 4, 0.12, [X, s * Z]).cil(P.aluminio, 0.95, 2, [X, 28.6, s * Z], 'y', 18);
}
export function retenHorquilla(s) { const d = new Moto(); d.redonda = true; return d.buje(P.hule, 2.15, 1.4, 0, 0.9, [X, s * Z], 'y').aro(P.acero, 1.6, 0.07, [X, 0.9, s * Z], 'y'); }
export function guardapolvo(s) { const d = new Moto(); d.redonda = true; return d.en([X, 0, s * Z], [0, 0, 0], (q) => q.torno(P.hule, [[1.38, 0], [2.6, 0], [2.6, 1.1], [2.1, 1.5], [1.9, 2.4], [1.38, 2.5], [1.38, 0]], [0, 0, 0], 'y', 32)); }
export function seguroHorquilla(s) { const d = new Moto(); return d.geo(P.acero, new THREE.TorusGeometry(2.1, 0.09, 8, 30, rad(320)), [X, 0, s * Z], [90, 0, 0]); }

// ---------- Direccion ----------
const puente = (y, alto, r) => (d, material) => {
  const s = contorno([[-3.2, -3.2], [-3.2, 3.2], [X - 2.6, Z + 2.4], [X + 2.4, Z + 2.4], [X + 2.8, 4], [X + 2.2, 0], [X + 2.8, -4], [X + 2.4, -Z - 2.4], [X - 2.6, -Z - 2.4]], 1.8);
  s.holes.push(hueco(r, X, Z), hueco(r, X, -Z));
  return d.placa(material, s, y, y + alto, 0.2);
};
export function puenteInferior() {
  const d = new Moto();
  puente(62.4, 3, 1.4)(d, P.cuadro);
  d.cil(P.aceroPulido, 1.28, 22.4, [0, 76.4, 0], 'y', 28).cil(P.aceroPulido, 1.6, 1.4, [0, 66, 0], 'y', 28);
  for (let i = 0; i < 10; i++) d.aro(P.acero, 1.28, 0.06, [0, 83.4 + i * 0.36, 0], 'y', 24);
  doble((s) => d.perno([X - 2.4, 63.9, s * (Z - 0.4)], '-x', 0.55));
  return d;
}
export function puenteSuperior() {
  const d = new Moto();
  puente(85, 1.8, 1.4)(d, P.plata);
  return d.cil(P.cromo, 1.7, 1.4, [0, 87.4, 0], 'y', 6).cil(P.zinc, 2, 0.25, [0, 86.9, 0], 'y', 28);
}
export function pista(r) { const d = new Moto(); d.redonda = true; return d.torno(P.aceroPulido, [[r - 0.75, 0], [r, 0], [r, 0.8], [r - 0.35, 0.8], [r - 0.75, 0.35], [r - 0.75, 0]], [0, 0, 0], 'y', 36); }
export function canastilla(n = 22) {
  const d = new Moto(); d.redonda = true;
  d.aro(P.laton, 1.95, 0.1, [0, 0, 0], 'y', 36);
  for (let i = 0; i < n; i++) { const [x, z] = polar(1.95, i / n * Math.PI * 2); d.geo(P.cromo, new THREE.SphereGeometry(0.24, 12, 10), [x, 0, z]); }
  return d;
}
export function tapaPista() { const d = new Moto(); d.redonda = true; return d.torno(P.zinc, [[1.3, 0.7], [2.9, 0.7], [2.9, 0], [3.05, 0], [3.05, 0.85], [1.3, 0.85], [1.3, 0.7]], [0, 0, 0], 'y', 36); }
export function tuercaDireccion() { const d = new Moto(); d.redonda = true; const s = new THREE.Shape(); for (let i = 0; i < 48; i++) { const p = polar(i % 12 < 3 ? 1.85 : 2.2, i / 48 * Math.PI * 2); if (i) s.lineTo(...p); else s.moveTo(...p); } s.closePath(); s.holes.push(hueco(1.3)); return d.placa(P.zinc, s, 0, 0.7); }

export function soporteManubrio(cual, s) {
  const d = new Moto();
  if (cual === 'abajo') return d.suave(P.plata, [3.4, 2, 2.4], [1.4, 87.9, s * 4.6], 0.4).cil(P.zinc, 0.5, 2, [1.4, 86.4, s * 4.6], 'y', 14);
  return d.suave(P.plata, [3.6, 1.5, 2.4], [1.4, 90.1, s * 4.6], 0.5).allen([0.2, 90.8, s * 4.6], '+y', 0.38).allen([2.6, 90.8, s * 4.6], '+y', 0.38);
}
const MANUBRIO = [[1.4, 89.2, 0], [1.4, 89.2, 7], [1, 90.6, 10.6], [-1.6, 101, 18.4], [-3.4, 104.6, 22.6], [-6, 105.6, 28], [-8.6, 105.8, 36]];
export const PUNO = { x: -7, y: 105.7, giro: -18 };   // zona del puño, a z = 30
export function manubrio() {
  const d = new Moto();
  const mitad = MANUBRIO.slice(1).map(([x, y, z]) => [x, y, -z]).reverse();
  d.tubo(P.cromo, [...mitad, ...MANUBRIO], 1.1, 140, 18);
  d.cajas = [[-3, 100, 26, 10, 12, 22], [-3, 100, -26, 10, 12, 22], [1.4, 89.2, 0, 3, 3, 16]];
  return d;
}
// Dibuja a lo largo del puño: z crece hacia la punta.
const enPuno = (s, dibujar) => new Moto().en([-7.1, 105.7, s * 31.4], [0, s > 0 ? -18 : 18, 0], (d) => dibujar(d, s));
export function puno(s) {
  return enPuno(s, (d) => {
    d.cil(P.hule, 1.62, 11.4, [0, 0, 0], 'z', 28).cil(P.hule, 2, 0.7, [0, 0, -s * 5.6], 'z', 28).cil(P.hule, 1.8, 0.6, [0, 0, s * 5.8], 'z', 28);
    for (let i = 0; i < 14; i++) d.aro(P.hule, 1.6, 0.13, [0, 0, -4.6 + i * 0.72], 'z', 24);
    if (s > 0) d.buje(P.plastico, 2.1, 1.3, -7.6, -6);
  });
}
export function interruptores(s) {
  return enPuno(s, (d) => {
    d.suave(P.negro, [4.2, 4.6, 3.6], [0, 0, -s * 8.2], 0.8);
    if (s < 0) {
      d.suave(P.gris, [0.8, 0.9, 1.7], [-2.2, 1.2, 8.2], 0.2).suave(P.gris, [0.9, 0.9, 1.4], [-2.2, 0, 8.4], 0.3).cil(P.amarillo, 0.55, 0.7, [-2.3, -1.3, 8.2], 'x', 18);
      d.lamina(iconos('izq', ['≡D', '◄ ►', 'BOCINA']), 1.1, 3, [-2.13, 0, 6.95], '-x');
    } else d.cil(P.verde, 0.65, 0.8, [-2.3, 0, -8.2], 'x', 20).lamina(iconos('der', ['', '', 'START']), 2, 2.8, [-2.13, -0.1, -8.2], '-x');
    d.cil(P.zinc, 0.25, 0.3, [0.8, -2.3, -s * 8.2], 'y', 8);
  });
}
const iconos = (clave, filas) => impreso(`moto-ic-${clave}`, 128, 300, (c, w, h) => { c.fillStyle = '#191b1e'; c.fillRect(0, 0, w, h); filas.forEach((t, i) => texto(c, t, w / 2, h * (i + 0.5) / 3, 30, '#e8eaeb', { alinear: 'center' })); });
export function soportePalanca(s) {
  return enPuno(s, (d) => {
    d.buje(P.cuadro, 1.95, 1.15, -s * 11.6 - 1, -s * 11.6 + 1).suave(P.cuadro, [4, 1.5, 2.8], [3, -0.2, -s * 10.8], 0.4).cil(P.zinc, 0.45, 2, [4.2, -0.2, -s * 10.2], 'y', 14);
    d.cil(P.zinc, 0.75, 1.6, [3.4, -0.2, -s * 12.9], 'z', 16);
    if (s < 0) d.cil(P.cuadro, 0.5, 2, [0, 2, 11.6], 'y', 12);
  });
}
export function palanca(s) {
  return enPuno(s, (d) => {
    const z = (v) => s * v;
    const p = [[3.4, z(-11.4)], [5.1, z(-11)], [6, z(-7)], [6.6, z(0)], [6, z(6)], [6.2, z(7.4)], [5.2, z(7.6)], [4.8, z(5.6)], [5.4, z(0)], [4.8, z(-6)], [3.6, z(-9)]].map(([x, v]) => [x, -v]);
    d.placa(P.aluminio, contorno(p, 1), -0.7, 0.3, 0.3);
    d.geo(P.aluminio, new THREE.SphereGeometry(0.85, 18, 14), [5.7, -0.2, z(7.2)]);
  });
}
export function cubrePalanca(s) { return enPuno(s, (d) => d.suave(P.hule, [4.6, 2.2, 3.4], [3.2, 0.1, -s * 10.9], 0.8).cil(P.hule, 0.8, 2, [3.4, -0.2, -s * 13.4], 'z', 16)); }
export function espejo(s) {
  const d = enPuno(s, (q) => q.cil(P.zinc, 0.85, 1, [0, 2.4, -s * 11.6], 'y', 6));
  d.tubo(P.cuadro, [[-4, 107.4, s * 20.2], [-3.4, 112, s * 20.6], [0.4, 120, s * 25], [0, 124, s * 28]], 0.5, 40, 12);
  // La luna mira hacia atras; el marco de direccion esta inclinado 26 grados
  return d.en([0.4, 125.6, s * 30], [0, s * 7, -26], (q) => {
    const f = (e) => contorno([[-6.2 + e, -3.6 + e], [6.2 - e, -4 + e], [6.6 - e, 2.6 - e], [4.6 - e, 4.2 - e], [-5.4 + e, 3.8 - e]], 1.8);
    const g = new THREE.ExtrudeGeometry(f(0.4), { depth: 0.8, bevelEnabled: true, bevelSize: 0.4, bevelThickness: 0.5, bevelSegments: 4, curveSegments: 10 });
    if (s < 0) { g.scale(-1, 1, 1); const p = g.attributes.position.array, n = g.attributes.normal.array; for (let i = 0; i < p.length; i += 9) for (let k = 0; k < 3; k++) { [p[i + 3 + k], p[i + 6 + k]] = [p[i + 6 + k], p[i + 3 + k]]; [n[i + 3 + k], n[i + 6 + k]] = [n[i + 6 + k], n[i + 3 + k]]; } }
    q.geo(P.plastico, g, [0, 0, 0], [0, 90, 0]);
    const h = new THREE.ShapeGeometry(f(0.7), 10); if (s < 0) h.scale(-1, 1, 1);
    q.geo(P.espejo, h, [-0.56, 0, 0], [0, -90, 0]);
  });
}

// ---------- Faro y tablero (y sigue inclinado: se endereza 26 grados) ----------
const FARO = [15.4, 82];
const recto = (d, pos, f) => d.en([...pos, 0], [0, 0, -26], f);
export function soporteFaro() {
  const d = new Moto();
  doble((s) => {
    d.extr(P.cuadro, contorno([[X - 2.4, 67], [X + 2.4, 67], [X + 5.6, 76], [X + 8, 80], [X + 6, 84], [X - 2.4, 84.4]], 1.4), s * 10.6 - 0.18, s * 10.6 + 0.18);
    d.buje(P.cuadro, 1.85, 1.45, 66.6, 84.6, [0, 0], 'y');
  });
  // Los dos tubos envuelven las barras de la horquilla
  const tubos = d.partes.get(P.cuadro).filter((g) => { g.computeBoundingBox(); const b = g.boundingBox; return Math.abs(b.max.x + b.min.x) < 0.01; });
  tubos.forEach((g, i) => g.translate(X, 0, i < tubos.length / 2 ? Z : -Z));
  return d;
}
export function cuerpoFaro() {
  const d = new Moto();
  return recto(d, FARO, (q) => {
    q.piel(P.plastico, [[-7, 0, 0.4, 0.2, 0.2], [-7, 0, 9, 4, 4], [-6, 0, 14, 6, 6.4], [-2, 0, 18, 7.6, 8], [2.6, 0, 19.6, 8.2, 8.6]].map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 2.9, 44)), { tapas: false });
    doble((s) => q.cil(P.plastico, 1.1, 1.6, [-1, 0.6, s * 9.6], 'z', 18).cil(P.zinc, 0.7, 0.5, [-1, 0.6, s * 11.2], 'z', 6));
    // Mascara pintada sobre el faro
    const m = [[-5, 6.6, 15, 1.2], [-1, 8.6, 18.6, 1.4], [2.4, 9.2, 20, 1.2], [3.6, 9, 19, 0.6]];
    q.piel(P.pinturaRoja, m.map(([x, y, w, h]) => anillo(x, y, w, h, h * 2.4, 3.4, 40)));
  });
}
const lente = () => impreso('moto-lente', 512, 512, (c, w) => {
  const g = c.createRadialGradient(w / 2, w / 2, 20, w / 2, w / 2, w / 2);
  g.addColorStop(0, '#ffffff'); g.addColorStop(0.3, '#dfe6ea'); g.addColorStop(0.75, '#b4bfc6'); g.addColorStop(1, '#eef2f4');
  c.fillStyle = g; c.fillRect(0, 0, w, w);
  for (let i = 0; i < 18; i++) { c.fillStyle = i % 2 ? 'rgba(255,255,255,.28)' : 'rgba(30,40,48,.2)'; c.fillRect(i * w / 18, 0, w / 36, w); }
}, { metalness: 0.25, roughness: 0.2, emite: 0.22 });
export function unidadFaro() {
  const d = new Moto();
  return recto(d, FARO, (q) => {
    const aro = (x, w, a, b) => anillo(x, 0, w, a, b, 2.9, 44);
    q.piel(lente(), [aro(-3.4, 4.4, 2, 2), aro(-2, 10, 4.6, 4.8), aro(0.4, 14.6, 6.2, 6.6), aro(3, 17.2, 7.2, 7.6)], { tapas: false });
    q.piel(P.mica, [aro(3, 17.4, 7.3, 7.7), aro(4.2, 16.2, 6.7, 7.1), aro(5, 11, 4.4, 4.8), aro(5.3, 2, 0.8, 0.8)], { tapas: false });
    q.cil(P.cromo, 1.5, 2, [-1, 0, 0], 'x', 20);
  });
}
export function aroFaro() {
  const d = new Moto();
  return recto(d, FARO, (q) => q.piel(P.cromoDoble, [[2.5, 17.2, 7.2, 7.6], [2.4, 19.9, 8.4, 8.8], [3.3, 19.9, 8.4, 8.8], [3.7, 18.4, 7.7, 8.1], [3.2, 17.2, 7.2, 7.6]].map(([x, w, a, b]) => anillo(x, 0, w, a, b, 2.9, 44)), { tapas: false }));
}
export function foco(tipo) {
  const d = new Moto(); // y hacia la punta de vidrio
  if (tipo === 'faro') {
    d.cil(P.zinc, 1.9, 0.2, [0, 0, 0], 'y', 28).cil(P.zinc, 1.15, 1.6, [0, 0.8, 0], 'y', 24).tornoSuave(P.mica, [[0.85, 1.6], [0.85, 4.4], [0.6, 4.9], [0, 5]], [0, 0, 0], 'y', 24);
    d.cil(P.filamento, 0.09, 0.9, [0.2, 2.8, 0], 'z', 8).cil(P.filamento, 0.09, 0.9, [-0.1, 3.7, 0], 'z', 8);
    for (const [x, z] of [[-0.7, 0], [0.7, 0], [0, 0.7]]) d.caja(P.laton, x ? [0.12, 1.4, 0.7] : [0.7, 1.4, 0.12], [x, -0.8, z]);
    return d;
  }
  const r = tipo === 'cola' ? 1.25 : tipo === 'tablero' ? 0.5 : 0.95, k = r / 0.95;
  d.cil(P.laton, 0.72 * k, 1.5 * k, [0, 0, 0], 'y', 20).tornoSuave(P.mica, [[0.6 * k, 0.7 * k], [0.95 * k, 1.6 * k], [0.9 * k, 2.2 * k], [0, 2.75 * k]], [0, 0, 0], 'y', 24);
  d.cil(P.filamento, 0.07, 0.7 * k, [0, 1.7 * k, 0], 'z', 6).cil(P.zinc, 0.3 * k, 0.25, [0, -0.85 * k, 0], 'y', 12);
  if (tipo === 'cola') d.cil(P.filamento, 0.07, 0.7, [0, 1.2, 0], 'x', 6);
  return d;
}
const caratula = () => impreso('moto-tablero', 1024, 560, (c, w, h) => {
  c.fillStyle = '#0c0e11'; c.fillRect(0, 0, w, h);
  const cx = 400, cy = 330, R = 250;
  for (let v = 0; v <= 140; v += 5) {
    const a = Math.PI * (0.92 + 1.16 * v / 140), g = v % 20 === 0;
    c.strokeStyle = '#eef1f2'; c.lineWidth = g ? 8 : 3; c.beginPath();
    c.moveTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); c.lineTo(cx + Math.cos(a) * (R - (g ? 34 : 18)), cy + Math.sin(a) * (R - (g ? 34 : 18))); c.stroke();
    if (g) texto(c, String(v), cx + Math.cos(a) * (R - 72), cy + Math.sin(a) * (R - 72), 44, '#eef1f2', { alinear: 'center' });
  }
  texto(c, 'km/h', cx, cy - 70, 34, '#b9c0c4', { alinear: 'center' });
  c.fillStyle = '#eef0ef'; c.fillRect(cx - 120, cy + 70, 240, 56);
  texto(c, '000110', cx, cy + 99, 48, '#101214', { alinear: 'center', fuente: 'Consolas, monospace' });
  c.strokeStyle = '#e5351f'; c.lineWidth = 11; c.beginPath(); c.moveTo(cx + 24, cy + 6); c.lineTo(cx - 205, cy - 8); c.stroke();
  c.fillStyle = '#2a2d31'; c.beginPath(); c.arc(cx, cy, 34, 0, 7); c.fill();
  for (const [i, t, col] of [[0, '◄ ►', '#35d06a'], [1, 'N', '#35d06a'], [2, '≡D', '#4aa3ff']]) { c.fillStyle = '#1a1d21'; c.fillRect(760, 90 + i * 135, 190, 105); texto(c, t, 855, 144 + i * 135, 56, col, { alinear: 'center' }); }
  texto(c, 'YAMAHA', 855, 516, 38, '#d7dcdf', { alinear: 'center', peso: 800 });
}, { emite: 0.35, roughness: 0.4 });
const tablero = (d, f) => d.en([11.6, 98, 0], [0, 0, -26 + 32], f);  // inclinado hacia el conductor
export function velocimetro() {
  const d = new Moto();
  return tablero(d, (q) => q.placa(P.negro, rect(10, 18, 2.4), -1, 0.4, 0.2).geo(caratula(), plano(17.4, 9.5), [0, 0.45, 0], [-90, 0, -90]).cil(P.cromo, 0.7, 2.6, [1.4, -2, 1.4], 'y', 16));
}
const plano = (w, h) => new THREE.PlaneGeometry(w, h);
export function cajaTablero(cual) {
  const d = new Moto();
  return tablero(d, (q) => {
    if (cual === 'arriba') return q.placa(P.plastico, conHuecos(rect(12.4, 20.6, 3), new THREE.Path(rect(10, 18, 2.4).getPoints(8).reverse())), -0.6, 1.8, 0.4).placa(P.mica, rect(10.6, 18.6, 2.5), 1.2, 1.35);
    const s = [[-5.4, 8, 14], [-3.6, 10.6, 18], [-0.7, 12.2, 20.4]].map(([y, w, l]) => anillo(0, 0, l, w / 2, w / 2, 3.6, 40).map(([, v, u]) => [v, y, u]));
    return q.piel(P.plastico, s).cil(P.hule, 0.9, 1, [1.4, -5.8, 1.4], 'y', 16);
  });
}
export function arnesTablero() {
  const d = new Moto();
  return tablero(d, (q) => { [P.rojo, P.verde, P.amarillo, P.azul].forEach((m, i) => q.tubo(m, [[-2 + i * 0.4, -1.4, -4 + i * 2.6], [0, -2.6, -2 + i * 1.2], [2 + i * 0.2, -4, 0], [3, -7, 0.3 * i]], 0.13).cil(P.hule, 0.55, 1.1, [-2 + i * 0.4, -1.4, -4 + i * 2.6], 'y', 12)); q.suave(P.blanco, [1.6, 1.8, 2.4], [3, -7.6, 0.4], 0.2); });
}

// ---------- Luces direccionales, comunes adelante y atras (apuntan a +z) ----------
export function direccional(s) {
  const d = new Moto();
  d.cil(P.hule, 1, 4.4, [0, 0, s * 2.4], 'z', 18).cil(P.plastico, 0.7, 7, [0, 0, s * 3.4], 'z', 14);
  const f = (x, k) => anillo(x, 0, 8.6 * k, 2.5 * k, 2.5 * k, 2.6, 32).map(([a, b, c]) => [a, b, c + s * 9.6]);
  d.piel(P.plastico, [f(-2.4, 0.45), f(-1.6, 0.8), f(0, 0.98), f(1, 1)]);
  return d.tubo(P.verde, [[-0.6, -0.4, s * 0.4], [-2, -1.4, -s * 0.6], [-2.6, -4, -s]], 0.14).tubo(P.negro, [[-0.6, -0.8, s * 0.4], [-2.4, -1.6, -s * 0.6], [-3, -4, -s]], 0.14);
}
export function micaDireccional(s) {
  const d = new Moto();
  const f = (x, k) => anillo(x, 0, 8.6 * k, 2.5 * k, 2.5 * k, 2.6, 32).map(([a, b, c]) => [a, b, c + s * 9.6]);
  d.piel(P.micaAmbar, [f(1.05, 1), f(2, 0.97), f(2.8, 0.8), f(3.1, 0.4)]);
  return d.cil(P.zinc, 0.28, 0.2, [2.6, -1.4, s * 12], 'x', 10);
}
export function soporteDireccional(s) { return new Moto().extr(P.cuadro, conHuecos(contorno([[-1.4, -1.4], [1.4, -1.4], [1.4, 1.6], [-1.4, 1.6]], 0.6), hueco(0.7)), s > 0 ? -0.2 : 0, s > 0 ? 0 : 0.2).perno([0.2, 1, s * 0.1], s > 0 ? '+z' : '-z', 0.3); }

// ---------- Guardabarros delantero (coordenadas de la moto) ----------
export function guardabarrosDelantero() {
  const d = new Moto();
  arcoGuarda(d, P.pinturaRoja, EJE_DELANTERO, 31.4, 50, 198, 11.4, 4.6, 34);
  arcoGuarda(d, P.plastico, EJE_DELANTERO, 31, 192, 216, 11, 4.2, 8);
  const inv = MARCOS.dir;
  doble((s) => { // orejas atornilladas a la horquilla
    for (const y of [47.4, 53]) {
      const [x, h] = new THREE.Vector3(X - 0.4, y, 0).applyMatrix4(inv).toArray();
      d.cil(P.cuadro, 1, 1.4, [x, h, s * 6.2], 'z', 16).perno([x, h, s * 6.9], s > 0 ? '-z' : '+z', 0.42);
    }
    d.en([...new THREE.Vector3(X - 0.4, 50, 0).applyMatrix4(inv).toArray().slice(0, 2), s * 5.7], [0, 0, 26], (q) => q.suave(P.cuadro, [3, 9, 0.5], [0, 0, 0], 0.2));
  });
  return d;
}
export function guiaCable() { const d = new Moto(); return d.aro(P.zinc, 1.4, 0.18, [0, 0, 0], 'y', 28).caja(P.zinc, [2, 0.36, 0.9], [-2, 0, 0]); }
