// Suspension, direccion, frenos, ruedas, escape y combustible del Corvette 1998.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, polar } from './../moto/forma.js';
import { krGoma } from './../rio/chasis.js';
import { C, Moto, par, lados, redonda, EJE } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const TAU = Math.PI * 2;
const mezcla = (a, b, t) => a.map((v, k) => v + (b[k] - v) * t);
const curvo = (pts, n) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());
// Viga de seccion ovalada por puntos [x, y, z]; w y h: medio ancho y medio alto.
const viga = (d, m, pts, w, h, n = 24) => { const c = curvo(pts, n), an = c.map((p, i) => { const a = c[Math.max(0, i - 1)], b = c[Math.min(n, i + 1)], t = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]).normalize(), l = new THREE.Vector3(0, 1, 0).cross(t); if (l.lengthSq() < 0.01) l.set(1, 0, 0); l.normalize(); const u = t.clone().cross(l), W = typeof w === 'function' ? w(i / n) : w, H = typeof h === 'function' ? h(i / n) : h; return Array.from({ length: 14 }, (_, k) => { const g = k / 14 * TAU, q = (v) => Math.sign(v) * Math.abs(v) ** 0.6; return p.map((v, j) => v + l.getComponent(j) * q(Math.cos(g)) * W + u.getComponent(j) * q(Math.sin(g)) * H); }); }); return d.piel(m, an); };
const buje = (d, [x, y, z], r, l, eje = 'x') => d.cil(C.aluminio, r, l, [x, y, z], eje, 26).cil(C.hule, r * 0.78, l + 0.5, [x, y, z], eje, 22).cil(C.zinc, r * 0.4, l + 1, [x, y, z], eje, 16);

// ---------- Cunas de aluminio ----------
export function cvCunaDel() {
  const d = new Moto(), A = C.fundicionClara;
  viga(d, A, [[112, 18.6, -44], [114, 14.6, -30], [115, 13.4, 0], [114, 14.6, 30], [112, 18.6, 44]], 6, 2.6, 30); viga(d, A, [[150, 20, -42], [151, 16, -28], [151, 15, 0], [151, 16, 28], [150, 20, 42]], 4.2, 2.4, 30);
  lados((s) => { viga(d, A, [[108, 19.6, s * 42], [130, 20, s * 41], [156, 20.6, s * 41]], 4.6, 3.2); for (const x of [112, 150]) d.cil(A, 3, 9, [x, 27, s * 38], 'y', 24).cil(C.zinc, 1.1, 1.2, [x, 32, s * 38], 'y', 6); for (const x of [118, 148]) d.caja(A, [6, 6, 5], [x, 19, s * 46]); d.suave(A, [9, 9, 7], [112, 21, s * 26], 1); });
  return Object.assign(d, { cajas: [[132, 17, 0, 50, 8, 90]] });
}
export function cvCunaTras() {
  const d = new Moto(), A = C.fundicionClara;
  for (const x of [-112, -154]) viga(d, A, [[x, 27, -42], [x, 20, -28], [x, 17.4, 0], [x, 20, 28], [x, 27, 42]], 4.2, 2.6, 30);
  lados((s) => { viga(d, A, [[-106, 29, s * 41], [-132, 27, s * 40], [-160, 29, s * 41]], 4, 3.2); for (const x of [-110, -154]) d.cil(A, 3, 16, [x, 38, s * 44], 'y', 24).cil(C.zinc, 1.1, 1.2, [x, 46.6, s * 44], 'y', 6); for (const x of [-118, -146]) d.caja(A, [6, 7, 5], [x, 25, s * 45]); });
  return Object.assign(d, { cajas: [[-133, 24, 0, 54, 12, 88]] });
}

// ---------- Suspension de doble brazo ----------
export const cvBrazoInf = par((tras) => {
  const d = new Moto(), x = tras ? EJE.tras : EJE.del, y = tras ? 23 : 18.6, a = [x - 15, y + 1, 47], b = [x + 15, y + 1, 47], p = [x, y - 1, 68];
  for (const q of [a, b]) { viga(d, C.fundicionClara, [q, mezcla(q, p, 0.5).map((v, k) => v - (k === 1 ? 0.6 : 0)), p], (t) => 2.6 + 1.2 * t, 1.8, 14); buje(d, q, 2.5, 6); }
  viga(d, C.fundicionClara, [mezcla(a, p, 0.5), mezcla(b, p, 0.5)], 1.6, 1.4, 8); return d.torno(C.fundicionClara, [[0, -2.6], [3, -2.4], [3.3, 0], [2.6, 2.2], [1.8, 2.4]], p, 'y', 30).tornoSuave(C.hule, [[2.2, 2.2], [2.4, 3.2], [1.2, 4.6]], p, 'y', 24).cil(C.zinc, 0.8, 4, [p[0], p[1] + 5.4, p[2]], 'y', 16);
});
export const cvBrazoSup = par((tras) => {
  const d = new Moto(), x = tras ? EJE.tras : EJE.del, y = tras ? 51 : 50.4, a = [x - 11, y, 47.4], b = [x + 11, y, 47.4], p = [x - (tras ? 0 : 2), y - 1.4, 62.6];
  for (const q of [a, b]) { viga(d, C.aluminio, [q, mezcla(q, p, 0.55).map((v, k) => v + (k === 1 ? 0.8 : 0)), p], 1.6, 1.3, 14); buje(d, q, 2, 4.6); }
  return d.cil(C.zinc, 0.8, 28, [x, y, 47.4], 'x', 14).torno(C.aluminio, [[0, 1.8], [2.4, 1.6], [2.6, 0], [2, -1.6]], p, 'y', 28).tornoSuave(C.hule, [[1.9, -1.4], [2.1, -2.4], [1, -3.6]], p, 'y', 22).cil(C.zinc, 0.7, 3, [p[0], p[1] - 4, p[2]], 'y', 14);
});
export const cvMangueta = par((tras) => {
  const d = new Moto(), x = tras ? EJE.tras : EJE.del, y = tras ? EJE.yt : EJE.y, A = C.aluminio, b = tras ? 26.4 : 22, t = tras ? 46.6 : 46;
  d.buje(A, 6.4, 4.4, 62.4, 67.6, [x, y]); viga(d, A, [[x, y + 5, 65], [x - 0.6, (y + t) / 2 + 3, 63.4], [x - (tras ? 0 : 2), t, 62.6]], 2.4, 1.7, 12); viga(d, A, [[x, y - 5, 65], [x, b + 0.6, 67]], 2.8, 1.8, 8); d.cil(A, 2.2, 3, [x - (tras ? 0 : 2), t, 62.6], 'y', 22).cil(A, 2.6, 2.6, [x, b, 67.6], 'y', 22);
  const s = tras ? -1 : 1; viga(d, A, [[x - 5 * s, y - 2, 64], [x - 11 * s, y - 4, 62], [x - 15 * s, y - 4, 61]], 1.9, 1.5, 10); d.cil(A, 1.9, 3, [x - 15 * s, y - 4, 61], 'y', 18); for (const k of [-6, 6]) viga(d, A, [[x + s * (tras ? -4 : -4), y + k * 0.8, 65], [x - s * -9.4, y + k, 65]], 1.6, 1.4, 6); return d;
});
export const cvBarraConv = par(() => { const d = new Moto(); d.tubo(C.zinc, [[-147.7, 29.9, 61], [-150, 29, 50], [-151, 28, 40]], 0.8, 20, 12); for (const p of [[-147.7, 29.9, 60], [-151, 28, 41]]) d.geo(C.hierro, new THREE.SphereGeometry(1.7, 20, 14), p); return d.cil(C.hierro, 1.3, 7, [-149.6, 29.2, 52], 'z', 6); });   // brazo que fija la convergencia trasera
export const cvMaza = (estrias) => { const d = redonda(); d.torno(C.acero, [[1.6, -6], [4.3, -6], [4.3, 0], [4.8, 0.4], [7.4, 0.8], [7.4, 2.2], [3.6, 2.2], [3.6, 4], [3, 4], [3, 2.6], [1.6, 2.6], [1.6, -6]], [0, 0, 0], 'z', 48); for (let i = 0; i < 5; i++) d.cil(C.zinc, 0.62, 4.6, [...polar(6.03, i * TAU / 5 + Math.PI / 2), 4.2], 'z', 12); if (!estrias) d.cil(C.acero, 3, 0.6, [0, 0, 2.6], 'z', 24); return d; };
export function cvResorteHoja(tras) {          // una sola hoja atravesada, de fibra de vidrio
  const d = new Moto(), x = tras ? EJE.tras - 24 : EJE.del + 1, y = tras ? 20 : 12.8, w = tras ? 60 : 61, k = tras ? 5.4 : 4.4;
  d.piel(C.resorteC, tira(40, (t) => { const z = -w + 2 * w * t, u = Math.abs(z) / w, Y = y + k * u ** 2.2, h = (tras ? 1.5 : 1.35) - 0.45 * u, a = (tras ? 3.2 : 4) - 0.5 * u; return [[x - a, Y - h, z], [x + a, Y - h, z], [x + a, Y + h, z], [x - a, Y + h, z]]; }));
  lados((s) => d.suave(C.hule, [7, 1.6, 4], [x, y + k + 1.7, s * (w - 3)], 0.5)); return d;
}
export const cvSoporteHoja = par((tras) => { const x = tras ? EJE.tras - 24 : EJE.del + 1, y = tras ? 20 : 12.8, z = tras ? 22 : 30; return new Moto().suave(C.aluminio, [11, 1.4, 6], [x, y - 1.8, z], 0.4).suave(C.hule, [9, 0.8, 5], [x, y - 0.9 + 0.6, z], 0.3).perno([x - 4.6, y - 2.5, z], '-y', 0.7).perno([x + 4.6, y - 2.5, z], '-y', 0.7); });
export const cvPernoHoja = par((tras) => { const x = tras ? EJE.tras - 24 : EJE.del + 1; return new Moto().cil(C.zinc, 0.7, tras ? 12 : 9, [x, tras ? 28 : 19, tras ? 57 : 57.6], 'y', 16).suave(C.hule, [4, 1.6, 4], [x, tras ? 23.6 : 15.6, tras ? 57 : 57.6], 0.5); });
export const cvAmortiguadorS = () => { const d = redonda(); d.cil(C.negroBrillante, 2.3, 17, [0, 11, 0], 'y', 30).cil(C.cromo, 0.7, 14, [0, 25, 0], 'y', 20).torno(C.negroBrillante, [[2.7, 18], [2.7, 30], [2.2, 30.4], [0, 30.4]], [0, 0, 0], 'y', 30).cil(C.zinc, 0.5, 4, [0, 32.4, 0], 'y', 14).torno(C.hule, [[0.6, 30.4], [2, 30.4], [2, 31.8], [0.6, 31.8]], [0, 0, 0], 'y', 24).cil(C.acero, 1.7, 3.4, [0, 0.8, 0], 'x', 22).cil(C.hule, 1.2, 3.8, [0, 0.8, 0], 'x', 20).cil(C.zinc, 0.5, 8, [0, 0.8, 0], 'x', 12); return d; };
export function cvBarraEstab(tras) { const d = new Moto(), r = tras ? 0.96 : 1.27, p = tras ? [[-134, 27, 58], [-140, 27, 55], [-160, 31, 50], [-165, 33, 40], [-166, 33, 0]] : [[134, 25, 60], [140, 25, 57], [160, 25, 52], [166, 25, 42], [167, 25, 0]]; const c = [...p, ...[...p.slice(0, -1)].reverse().map(([x, y, z]) => [x, y, -z])]; return d.tubo(C.negroBrillante, c, r, 110, 14); }
export const cvBujeBarra = par((tras) => { const [x, y] = tras ? [-166, 33] : [166.6, 25]; return new Moto().suave(C.hule, [4, 4, 4], [x, y, 33], 1).suave(C.zinc, [5, 4.8, 2.4], [x, y, 33], 1.2).suave(C.zinc, [1, 9, 2.4], [x + (tras ? 2.2 : -2.2), y, 33], 0.3); });
export const cvTerminalBarra = par((tras) => { const x = tras ? -134 : 134; return new Moto().cil(C.zinc, 0.5, 6, [x, tras ? 25 : 22, tras ? 60 : 61.6], 'y', 14).geo(C.hierro, new THREE.SphereGeometry(1.2, 16, 12), [x, tras ? 27.6 : 25, tras ? 60 : 61.6]).geo(C.hierro, new THREE.SphereGeometry(1.2, 16, 12), [x, tras ? 22.4 : 19.4, tras ? 60 : 61.6]); });

// ---------- Frenos ----------
export const cvDisco = (r, g, hr, hh) => { // ventilado, con sombrero y cinco agujeros
  const d = redonda(), ri = hr + 0.4; for (const [a, b] of [[0, -g * 0.32], [-g * 0.68, -g]]) d.torno(C.disco, [[ri, a], [r, a], [r, b], [ri, b], [ri, a]], [0, 0, 0], 'z', 80);
  for (let i = 0; i < 40; i++) d.caja(C.disco, [r - ri - 0.6, 0.5, g * 0.38], [...polar((r + ri) / 2, i * TAU / 40), -g / 2], [0, 0, i * 9]);
  d.torno(C.hierro, [[ri + 0.1, -0.1], [hr, -0.1], [hr, hh], [3.7, hh], [3.7, hh - 0.7], [hr - 0.8, hh - 0.7], [hr - 0.8, -g + 0.1], [ri + 0.1, -g + 0.1]], [0, 0, 0], 'z', 60); for (let i = 0; i < 5; i++) d.cil(C.negroMate, 0.8, 0.06, [...polar(6.03, i * TAU / 5 + Math.PI / 2 + TAU / 10), hh + 0.02], 'z', 14); return d;
};
export const cvMordaza = (tras) => {           // pinza flotante de aluminio: abraza el disco por fuera
  const d = new Moto(), A = C.aluminio, L = tras ? 12 : 16; d.piel(A, [[-3.6, 5.6], [-3, 6.4], [3.4, 6.4], [4, 5.4]].map(([z, h]) => contorno([[-L / 2, -h * 0.55], [L / 2, -h * 0.55], [L / 2 - 1, h * 0.5], [-L / 2 + 1, h * 0.5]], 1.6).getPoints(5).map((p) => [p.x, p.y, z])));
  for (const x of tras ? [0] : [-3.4, 3.4]) d.cil(A, tras ? 2.4 : 2.5, 3.6, [x, -0.4, -5], 'z', 28); d.lamina(impreso('cv-corvette-freno', 256, 48, (c, w, h) => { c.clearRect(0, 0, w, h); texto(c, 'CORVETTE', w / 2, h / 2, 40, '#23262a', { peso: 900, alinear: 'center' }); }, { transparent: true, side: THREE.DoubleSide }), contorno([[-4.6, -0.8], [4.6, -0.8], [4.6, 0.9], [-4.6, 0.9]], 0.1), (x, y) => [x, y, 4.05], { canto: 0, paso: 40, dentro: [0, 0, -40] });
  return d.cil(C.zinc, 0.5, 1.6, [L * 0.3, 3, -5], 'y', 10);
};
export const cvSoporteMordaza = (tras) => { const d = new Moto(), L = tras ? 15 : 19; d.suave(C.hierro, [L, 2, 1.4], [0, -4.4, -4], 0.4); lados((s) => d.suave(C.hierro, [2, 5, 8], [s * (L / 2 - 1), -2, -0.6], 0.5).cil(C.zinc, 0.6, 5, [s * (L / 2 - 1), 1.2, -4], 'z', 14).cil(C.hule, 0.9, 1.6, [s * (L / 2 - 1), 1.2, -2], 'z', 16)); return d; };
export const cvPastilla = (L) => { const d = new Moto(), s = contorno([[-L / 2, -2.4], [L / 2, -2.4], [L / 2 - 0.6, 2.4], [-L / 2 + 0.6, 2.4]], 0.8); return d.extr(C.balata, s, 0, 1, 0.1).extr(C.negroMate, contorno([[-L / 2 - 0.8, -2.4], [L / 2 + 0.8, -2.4], [L / 2, 2.8], [-L / 2, 2.8]], 0.8), -0.6, 0, 0.05).caja(C.negroMate, [0.3, 5, 0.12], [0, 0, 1.01]); };
export const cvPistonFreno = (r) => { const d = redonda(); return d.torno(C.beige, [[0, -1.6], [r, -1.6], [r, 1.4], [r - 0.6, 1.4], [r - 0.6, -0.6], [0, -0.6]], [0, 0, 0], 'z', 36).aro(C.hule, r + 0.1, 0.22, [0, 0, 0.8], 'z', 36); };
export const cvZapata = (abajo) => { const d = new Moto(), g = abajo ? Math.PI : 0, s = new THREE.Shape(); s.absarc(0, 0, 8.7, g + 0.35, g + Math.PI - 0.35, false); s.absarc(0, 0, 8.3, g + Math.PI - 0.35, g + 0.35, true); d.extr(C.balata, s, -1.2, 1.2, 0, 24); const q = new THREE.Shape(); q.absarc(0, 0, 8.3, g + 0.2, g + Math.PI - 0.2, false); q.absarc(0, 0, 6.4, g + Math.PI - 0.2, g + 0.2, true); return d.extr(C.hierro, q, -0.2, 0.2, 0, 24); };   // freno de mano, dentro del disco
export const cvGuardapolvo = (r) => new Moto().extr(C.galvanizado, (() => { const s = new THREE.Shape(); s.absarc(0, 0, r, 0.7, TAU - 0.7, false); s.absarc(0, 0, 5, TAU - 0.7, 0.7, true); return s; })(), -0.1, 0.1, 0, 40).buje(C.galvanizado, r, r - 0.2, -0.1, 0.8);
export function cvBooster() { const d = new Moto(); d.tornoSuave(C.negroBrillante, [[3, -6], [8, -5.6], [11, -3], [11.6, 0], [11.6, 0.6]], [0, 0, 0], 'x', 48).tornoSuave(C.negroBrillante, [[11.6, 0.6], [11.4, 1.6], [9.6, 4], [5, 5.4], [3, 6]], [0, 0, 0], 'x', 48).aro(C.negroBrillante, 11.7, 0.35, [0.5, 0, 0], 'x', 56).cil(C.plastico, 1, 3, [6, 5, 4], 'x', 16); for (const z of [-5, 5]) d.cil(C.zinc, 0.5, 4, [-7, 0, z], 'x', 12); return d.cil(C.acero, 0.7, 8, [-9, 0, 0], 'x', 14); }
export const cvBombaFrenos = () => { const d = new Moto(); d.cil(C.aluminio, 2.2, 16, [8, 0, 0], 'x', 28).suave(C.aluminio, [2, 4, 11], [1, 0, 0], 0.6).cil(C.aluminio, 2.8, 2, [16, 0, 0], 'x', 28); for (const x of [6, 12]) d.cil(C.laton, 0.8, 1.6, [x, 0, -2.8], 'z', 6); return d; };
export const cvDepositoFrenos = () => new Moto().suave(C.tanqueC, [15, 6, 6.4], [9, 5.4, 0], 1.4).cil(C.negroMate, 2.4, 1.6, [6, 9, 0], 'y', 28).suave(C.negroMate, [0.8, 1.2, 4], [6, 10, 0], 0.3);

// ---------- Direccion ----------
export function cvCremallera() { const d = new Moto(); d.cil(C.aluminio, 2.4, 66, [0, 0, 0], 'z', 28).cil(C.aceroPulido, 1.3, 88, [0, 0, 0], 'z', 20).en([0, 3, -20], [12, 0, 30], (q) => q.cil(C.aluminio, 3.1, 10, [0, 0, 0], 'y', 28).cil(C.negro, 3.4, 3, [0, 3, 0], 'y', 28).cil(C.aceroPulido, 0.9, 5, [0, 7, 0], 'y', 16)); d.tubo(C.zinc, [[1, 3, -18], [3, 2.6, 0], [2.4, 2.4, 20]], 0.4, 24, 8).tubo(C.zinc, [[1, 4.4, -18], [4.4, 3, -26], [2.4, 2.4, -30]], 0.4, 24, 8); lados((s) => d.suave(C.aluminio, [6, 5, 4], [0, -1, s * 26], 0.8).cil(C.hule, 2.9, 4, [0, 0, s * 26], 'z', 24)); return d; }
export const cvTerminalDir = par(() => { const d = new Moto(), a = [147.7, 28.6, 44], b = [147.7, 28.4, 61]; return d.tubo(C.zinc, [a, mezcla(a, b, 0.5), b], 0.85, 16, 12).geo(C.hierro, new THREE.SphereGeometry(1.8, 20, 14), b).cil(C.hierro, 1.3, 2, [147.7, 28.5, 52], 'z', 6).tornoSuave(C.hule, [[1.7, 1.2], [1.5, 2.2], [0.7, 3]], b, 'y', 20); });
export const cvFuelleDir = par(() => { const p = [], n = 8; for (let i = 0; i <= n * 2; i++) p.push([(i % 2 ? 2.2 : 3) - i * 0.07, 33 + i * 0.7]); return new Moto().tornoSuave(C.hule, p, [147.7, 28.6, 0], 'z', 32); });
export function cvVolante() {                  // cuatro radios con bolsa de aire; mira hacia +z
  const d = new Moto(); d.aro(C.piel, 17.6, 1.6, [0, 0, 0], 'z', 80);
  lados((s) => { d.extr(C.interiorOscuro, contorno([[s * 5, 4.6], [s * 16.8, 4.4], [s * 16.8, 0.2], [s * 6, -0.8]], 1.2), -2, 0.2, 0.5).extr(C.interiorOscuro, contorno([[s * 3, -4], [s * 6.4, -3], [s * 11, -13.4], [s * 7.6, -15.2]], 1.2), -2, 0.2, 0.5); d.suave(C.negroMate, [3.4, 2.2, 0.6], [s * 10, 2.4, 0.4], 0.5); });
  return d.suave(C.interiorOscuro, [14, 12, 3], [0, 0, -1.6], 2.6).cil(C.acero, 2, 3, [0, 0, -4], 'z', 24);
}
export function cvBolsaVolante() { const d = new Moto(); d.piel(C.interiorOscuro, [[-1, 1], [0.8, 1], [1.8, 0.92], [2.3, 0.7]].map(([z, k]) => contorno([[-7 * k, -5.4 * k], [7 * k, -5.4 * k], [8 * k, 3 * k], [5 * k, 6 * k], [-5 * k, 6 * k], [-8 * k, 3 * k]], 2.4).getPoints(6).map((p) => [p.x, p.y, z]))); return d.suave(C.galvanizado, [9, 7, 2], [0, 0, -2], 0.6); }
export function cvColumna() { const d = new Moto(); return d.tubo(C.cuadro, [[0, 0, 0], [-16, 7, 0], [-34, 15, 0]], 2.4).tubo(C.aceroPulido, [[-32, 14, 0], [-41, 18, 0]], 1).suave(C.aluminio, [14, 7, 9], [-20, 9, 0], 1.2, [0, 0, -23]).suave(C.negro, [6, 5, 6], [-12, 9, 5], 0.6).cil(C.negro, 3, 5, [-28, 12, 5], 'z', 24); }

// ---------- Ruedas ----------
export function cvRin(tras) {                  // cinco rayos de aluminio fundido
  const d = redonda(), RA = tras ? 22.9 : 21.6, W = tras ? 12.05 : 10.8, f = W - 1.2;
  d.torno(C.rinA, [[RA + 1.3, W - 0.4], [RA + 1.5, W], [RA + 0.1, W], [RA - 0.6, W - 0.8], [RA - 0.9, W - 3], [RA - 1.8, 2], [RA - 1.6, -W + 1], [RA + 1.3, -W + 0.4], [RA + 1.5, -W], [RA + 0.1, -W], [RA - 0.8, -W + 1], [RA - 1, 1], [RA, W - 3], [RA + 0.2, W - 1], [RA + 1.3, W - 0.4]], [0, 0, 0], 'z', 110);
  for (let i = 0; i < 5; i++) d.en([0, 0, 0], [0, 0, i * 72 + 90], (q) => { // rayo ancho con un surco al centro
    const an = (x, w, z, g, h) => [[-w, z - g], [-w, z - 0.7], [-w * 0.72, z], [-w * 0.2, z - h], [w * 0.2, z - h], [w * 0.72, z], [w, z - 0.7], [w, z - g]].map(([y, k]) => [x, y, k]);
    q.piel(C.rinA, [an(4.4, 3.5, f - 3.2, 3, 0.1), an(8, 3.3, f - 2, 3, 0.4), an(12, 3.3, f - 0.8, 2.8, 0.7), an(17, 3.9, f - 0.1, 2.6, 0.6), an(RA - 1.2, 4.9, f - 0.1, 2.8, 0.1)]);
  });
  d.torno(C.rinA, [[3.6, 0], [8.2, 0], [8.2, f - 5], [7.6, f - 3.4], [3.6, f - 3], [3.6, 0]], [0, 0, 0], 'z', 56);
  for (let i = 0; i < 5; i++) { const p = polar(6.03, i * TAU / 5 + Math.PI / 2 + TAU / 10); d.cil(C.negroMate, 1.5, 0.12, [...p, f - 3.14], 'z', 20); } return d.cil(C.negroMate, 0.4, 2.6, [...polar(RA - 1.4, 0.3), W - 1.4], 'z', 10);
}
export const cvTapaRin = (tras) => { const d = redonda(), z = tras ? 8.2 : 6.9; d.torno(C.rinA, [[0, z + 1.4], [2.6, z + 1.3], [3.4, z + 0.8], [3.5, z - 1], [3, z - 1]], [0, 0, 0], 'z', 40); return d.lamina(impreso('cv-tapa-rin', 128, 128, (c, w) => { c.clearRect(0, 0, w, w); c.translate(64, 74); for (const [g, k] of [[-0.8, 0], [0.8, 1]]) { c.save(); c.rotate(g); c.fillStyle = '#33383d'; c.fillRect(-2, -50, 4, 60); c.fillStyle = k ? '#b5121b' : '#17181a'; c.fillRect(k ? 2 : -30, -50, 28, 24); if (!k) { c.fillStyle = '#f0f0ee'; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if ((i + j) % 2) c.fillRect(-30 + i * 7, -50 + j * 6, 7, 6); } c.restore(); } }, { transparent: true, roughness: 0.4, side: THREE.DoubleSide }), circulo(2.4), (x, y) => [x, y, z + 1.44], { canto: 0, paso: 40, dentro: [0, 0, -40] }); };
export function cvLlanta(tras) { const R = tras ? EJE.yt : EJE.y, W = tras ? 27.5 : 24.5, RA = tras ? 22.9 : 21.6, d = krGoma(redonda(), R, W, tras ? 58 : 60, RA); lados((s) => d.aro(C.hule, RA + 5.4, 0.16, [0, 0, s * W * 0.493], 'z', 80)); return d.lamina(impreso(`cv-letra-llanta-${tras ? 't' : 'd'}`, 1024, 1024, (c, w) => { c.clearRect(0, 0, w, w); c.translate(w / 2, w / 2); const t = (s, a0) => { c.save(); c.rotate(a0); c.font = '900 52px Arial'; c.fillStyle = '#4b4e52'; c.textAlign = 'center'; [...s].forEach((l) => { c.save(); c.translate(0, -w * 0.405); c.fillText(l, 0, 0); c.restore(); c.rotate(0.092); }); c.restore(); }; t('EAGLE F1', -0.35); t(tras ? '275/40ZR18' : '245/45ZR17', Math.PI - 0.4); }, { transparent: true, roughness: 0.9, side: THREE.DoubleSide }), conHuecos(circulo(R * 0.93), hueco(RA + 1)), (x, y) => [x, y, W * 0.5 + 0.02], { canto: 0, paso: 60, dentro: [0, 0, -40] }); }
export const cvTuerca = () => { const d = redonda(); return d.cil(C.cromo, 1.05, 2, [0, 0, 1], 'z', 6).tornoSuave(C.cromo, [[1, 2], [0.7, 2.7], [0, 2.9]], [0, 0, 0], 'z', 20); };
export const cvValvulaAire = () => redonda().cil(C.hule, 0.5, 2, [0, 0, 1], 'z', 14).cil(C.negroMate, 0.42, 1.2, [0, 0, 2.6], 'z', 12);
export const cvSensorPresion = () => new Moto().suave(C.negro, [6, 2, 3.4], [0, 0, 0], 0.5).cil(C.aluminio, 0.5, 3, [0, 0, 2.8], 'z', 14);

// ---------- Escape y combustible ----------
export const cvTuboY = par(() => new Moto().tubo(C.inox, [[93, 27, 24], [80, 21, 22], [62, 20.5, 15], [20, 20.4, 9], [-30, 20.4, 9], [-66, 21, 9.6], [-86, 23, 20]], 3.1, 100, 22).aro(C.inox, 3.5, 0.45, [93, 27, 24], 'x', 32).cil(C.hierro, 5, 1, [92.4, 27, 24], 'x', 30));
export const cvCatalizador = par(() => { const d = new Moto(); d.piel(C.inox, tira(16, (t) => { const x = 60 - 32 * t, g = Math.min(1, Math.min(t, 1 - t) * 5), r = 3.2 + 3.6 * g ** 0.8, z = 14.6 - 5.4 * t; return Array.from({ length: 28 }, (_, i) => { const a = i / 28 * TAU; return [x, 20.4 + Math.sin(a) * r * 0.78, z + Math.cos(a) * r * 1.05]; }); }), { tapas: false }); for (const x of [51, 44, 37]) d.piel(C.inox, [x - 0.5, x + 0.5].map((X) => Array.from({ length: 28 }, (_, i) => { const a = i / 28 * TAU, z = 14.6 - 5.4 * (60 - X) / 32; return [X, 20.4 + Math.sin(a) * 5.6, z + Math.cos(a) * 7.4]; }))); return d; });
export function cvCruceEscape() { return new Moto().tubo(C.inox, [[10, 20.4, 9], [2, 20.4, 0], [-6, 20.4, -9]], 2.6, 20, 18).tubo(C.inox, [[10, 20.4, -9], [2, 20.4, 0], [-6, 20.4, 9]], 2.6, 20, 18); }
export const cvTuboAxial = par(() => new Moto().tubo(C.inox, [[-86, 23, 20], [-100, 33, 27], [-122, 46, 28], [-146, 46, 28], [-166, 36, 27], [-174, 32, 27]], 2.9, 70, 22).aro(C.inox, 3.3, 0.4, [-86, 23, 20], 'x', 30));
export const cvSilenciador = par(() => { const d = new Moto(), an = (x, k) => Array.from({ length: 36 }, (_, i) => { const a = i / 36 * TAU, q = (v) => Math.sign(v) * Math.abs(v) ** 0.7; return [x, 31 + q(Math.sin(a)) * 7.4 * k, 30 + q(Math.cos(a)) * 15 * k]; }); d.piel(C.inox, [an(-170, 0.5), an(-171, 0.96), an(-172, 1), an(-194, 1), an(-195, 0.96), an(-196, 0.5)]); for (const x of [-178, -188]) d.piel(C.inox, [an(x - 0.5, 1.02), an(x + 0.5, 1.02)]); return d; });
export const cvSalidaEscape = par(() => { const d = new Moto(); for (const z of [6.4, 15.2]) d.tubo(C.inox, [[-194, 30, z + 9], [-200, 27, z + 3], [-208, 25, z]], 2.6, 24, 20).torno(C.cromoDoble, [[3.5, 0], [3.7, -1], [3.7, -13], [3.4, -13.4], [3.2, -13], [3.2, 0]], [-203, 25, z], 'x', 40); return d; });
export const cvColganteEscape = par((x, y, z) => new Moto().suave(C.hule, [2, 6, 3], [x, y, z], 0.8).cil(C.zinc, 0.5, 6, [x, y + 2, z], 'x', 12).cil(C.zinc, 0.5, 6, [x, y - 2, z], 'x', 12));
export const cvPantallaCalor = () => new Moto().piel(C.aluminio, tira(24, (t) => { const x = 74 - 130 * t; return Array.from({ length: 13 }, (_, i) => { const a = Math.PI * i / 12; return [x, 25 + Math.sin(a) * (3 + 0.25 * Math.sin(x * 1.5)), Math.cos(a) * 13.6]; }); }), { tapas: false, cerrada: false });
export const cvTanque = par(() => {            // dos tanques, uno a cada lado, delante del eje trasero
  const d = new Moto(), c = (z, k, dy = 0) => contorno([[-68, 22 + dy], [-68, 52], [-72, 57], [-92, 57], [-95, 52], [-95, 34], [-88, 22 + dy]].map(([x, y]) => [-82 + (x + 82) * k, 40 + (y - 40) * k]), 3).getPoints(6).map((p) => [p.x, p.y, z]);
  d.piel(C.plastico, [c(17, 0.86), c(18.4, 1), c(34, 1), c(46, 0.98), c(48, 0.84)]); return d.torno(C.plastico, [[6.6, 57], [6.6, 58], [5.6, 58]], [-81, 0, 32], 'y', 36);
});
export function cvTuboCruce() { return new Moto().tubo(C.plastico, [[-90, 27, 17], [-93, 24, 10], [-94, 23.4, 0], [-93, 24, -10], [-90, 27, -17]], 1.6, 40, 16).tubo(C.plastico, [[-86, 27, 17], [-89, 27, 10], [-90, 27, 0], [-89, 27, -10], [-86, 27, -17]], 0.6, 40, 12); }
export const cvBomba = () => { const d = redonda(); d.cil(C.negro, 6.2, 1.2, [0, 18.6, 0], 'y', 36).cil(C.plastico, 4.2, 14, [0, 9, 0], 'y', 32).cil(C.acero, 1.9, 12, [1.4, 9, 0], 'y', 24).cil(C.blanco, 4.6, 1, [0, 1.4, 0], 'y', 30).cil(C.negro, 0.5, 3, [2, 20, 1], 'x', 12); for (const [x, z] of [[-3, 2], [-3, -2]]) d.cil(C.zinc, 0.35, 17, [x, 10, z], 'y', 10); return d; };
export const cvAroTanque = () => redonda().torno(C.zinc, [[5.6, 0], [7, 0], [7, 1], [6.6, 1.4], [5.6, 1.4], [5.6, 0]], [0, 0, 0], 'y', 40);
export const cvCuello = () => new Moto().tubo(C.negroMate, [[-122, 82, -68], [-116, 72, -58], [-104, 60, -44], [-92, 55, -36]], 2.3, 40, 20).torno(C.negroMate, [[5, 0], [4.6, 2], [2.4, 3]], [-122, 82, -68], 'y', 30);
export const cvTapon = () => { const d = redonda(); d.cil(C.negroMate, 3.2, 2, [0, 0, 0], 'y', 32).suave(C.negroMate, [5.4, 1.6, 1], [0, 1.6, 0], 0.3); for (let i = 0; i < 24; i++) d.caja(C.negroMate, [0.3, 1.8, 0.4], [Math.cos(i * TAU / 24) * 3.2, 0, Math.sin(i * TAU / 24) * 3.2]); return d; };
export const cvCincho = par(() => { const d = new Moto(); for (const z of [24, 41]) d.tubo(C.acero, [[-66, 56, z], [-67.4, 40, z], [-67.6, 24, z], [-78, 21.4, z], [-89, 21.6, z], [-96, 34, z], [-96, 54, z]], 0.4, 60, 6); return d; });

// ---------- Enfriamiento ----------
export function cvRadiador() { const d = new Moto(), h = 17, w = 33; d.caja(C.negroMate, [2.4, h * 2, w * 2], [0, 0, 0]); for (let i = 0; i < 37; i++) d.caja(C.aluminio, [2.7, 0.24, w * 2], [0, -h + 0.5 + i * 0.92, 0]); lados((s) => { d.suave(C.plastico, [5, h * 2 + 3, 5], [0, 0, s * (w + 2)], 1.2); for (let i = 0; i < 8; i++) d.caja(C.plastico, [5.3, 0.5, 5.2], [0, -14 + i * 4, s * (w + 2)]); }); return d.cil(C.plastico, 2, 5, [-4, 13, w + 2], 'x', 24).cil(C.plastico, 2, 5, [-4, -12, w + 2], 'x', 24); }
export function cvCondensador() { const d = new Moto(); d.caja(C.oscuroMetal, [1, 31, 62], [0, 0, 0]); for (let i = 0; i < 24; i++) d.caja(C.aluminio, [1.6, 0.4, 62], [0, -14.6 + i * 1.27, 0]); lados((s) => d.cil(C.aluminio, 1.1, 32, [0, 0, s * 32], 'y', 20)); return d.cil(C.aluminio, 0.7, 4, [-1.6, 12, -32], 'x', 12).cil(C.aluminio, 0.7, 4, [-1.6, -11, -32], 'x', 12); }
export function cvMarcoVent() { const d = new Moto(); d.en([0, 0, 0], [0, 90, 0], (q) => q.extr(C.plastico, conHuecos(contorno([[-32, -15], [32, -15], [32, 15], [-32, 15]], 2), hueco(13.4, -15.6, 0), hueco(13.4, 15.6, 0)), 0, 1.4, 0.2, 40)); lados((s) => { d.torno(C.plastico, [[13.4, 0], [13.4, -5], [13.8, -5], [13.8, 0]], [0, 0, s * 15.6], 'x', 50).torno(C.plastico, [[4, -5], [4.4, -5], [4.4, -1], [4, -1]], [0, 0, s * 15.6], 'x', 30); for (let i = 0; i < 3; i++) d.caja(C.plastico, [1, 27, 1], [-4.4, 0, s * 15.6], [i * 60, 0, 0]); }); return d; }
