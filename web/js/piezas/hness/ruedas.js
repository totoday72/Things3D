// Ruedas, discos, mordazas y transmision final de la H'ness. Centro de la rueda en el origen, eje z.
import * as THREE from 'three';
import { contorno, rect, circulo, hueco, conHuecos, encoger, polar, rad } from './../moto/forma.js';
import { Moto, H, lados } from './medidas.js';

const orden = (a, b) => [Math.min(a, b), Math.max(a, b)];
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };

// Rin de aluminio de 14 brazos: 19 x 2.50 adelante, 18 x 3.50 atras.
export function hRin(delantero) {
  const d = redonda(), R = delantero ? 24.1 : 22.85, a = delantero ? 3.2 : 4.5, m = H.rinNegro;
  d.torno(m, [[R - 2.1, -a + 0.7], [R + 1, -a - 0.3], [R + 1.15, -a + 0.15], [R, -a + 0.7], [R - 1.2, -1], [R - 1.2, 1], [R, a - 0.7], [R + 1.15, a - 0.15], [R + 1, a + 0.3],
    [R - 2.1, a - 0.7], [R - 2.7, a - 1.6], [R - 2.7, -a + 1.6], [R - 2.1, -a + 0.7]], [0, 0, 0], 'z', 112);
  const r0 = delantero ? 3.2 : 5.6;
  for (let i = 0; i < 14; i++) d.en([0, 0, 0], [0, 0, i * 360 / 14 + 90], (q) => {
    q.extr(m, contorno([[r0 - 0.4, -0.95], [R * 0.6, -0.62], [R - 2.8, -0.85], [R - 2, -1.5], [R - 2, 1.5], [R - 2.8, 0.85], [R * 0.6, 0.62], [r0 - 0.4, 0.95]], 0.4), -1, 1, 0.35);
  });
  if (delantero) {
    d.buje(m, 3.6, 2, -4.6, 4.6);
    for (let i = 0; i < 7; i++) d.cil(m, 1, 5, [...polar(10.8, rad(90 + i * 360 / 7)), 3.1], 'z', 18).cil(m, 0.55, 5, [...polar(9.6, rad(90 + i * 360 / 7)), 2.6], 'z', 12);
  } else {
    d.buje(m, 3.4, 2.36, -2, 7.4).torno(m, [[2.6, -1.6], [8, -1.6], [8, -6.4], [7.3, -6.4], [7.3, -2.2], [2.6, -2.2], [2.6, -1.6]].reverse(), [0, 0, 0], 'z', 64);
    d.torno(m, [[2.4, 7], [2.4, 5.4], [6, 1], [6.6, 1.2], [6.6, 1.8], [3.6, 7], [2.4, 7]], [0, 0, 0], 'z', 56);
    for (let i = 0; i < 4; i++) d.cil(m, 1.05, 3.6, [...polar(5, rad(45 + i * 90)), 6.4], 'z', 18);
    for (let i = 0; i < 5; i++) d.caja(m, [3.8, 0.6, 3.6], [...polar(5.4, rad(36 + i * 72)), -4], [0, 0, 36 + i * 72]);
  }
  return d;
}
export function hValvulaLlanta(R) { return new Moto().cil(H.hule, 0.6, 1.4, [R, 0, 0], 'x', 16).cil(H.zinc, 0.36, 2.6, [R - 1.6, 0, 0], 'x', 12).cil(H.negro, 0.45, 0.9, [R - 3.2, 0, 0], 'x', 12); }
export function hContrapeso(R, z) { return new Moto().extr(H.zinc, (() => { const s = new THREE.Shape(); s.absarc(0, 0, R, rad(-4), rad(4), false); s.absarc(0, 0, R - 0.5, rad(4), rad(-4), true); s.closePath(); return s; })(), z, z + 1.8, 0.1); }

// Disco perforado. del: 310 mm con 7 anclajes; atras: 240 mm con 4.
export function hDisco(delantero) {
  const d = redonda(), R = delantero ? 15.5 : 12, r = delantero ? 11.9 : 8.7, n = delantero ? 7 : 4, rp = delantero ? 10.8 : 5;
  const g0 = delantero ? 90 : 45, z = delantero ? [5.6, 6.05] : [8.3, 8.75];
  const s = new THREE.Shape(Array.from({ length: 120 }, (_, i) => new THREE.Vector2(...polar(R, i / 120 * Math.PI * 2)))), dentro = new THREE.Path(), N = 280;
  for (let i = 0; i < N; i++) { // borde interior con una oreja en cada anclaje
    const a = -i / N * 360, k = Math.abs(((a - g0) * n % 360 + 540) % 360 - 180) / n; // grados al anclaje mas cercano
    const w = delantero ? 6.5 : 15, q = k < w ? (delantero ? rp - 1.2 : 3.4 + 0.6) : k < w * 1.6 ? null : r;
    const rr = q ?? (() => { const t = (k - w) / (w * 0.6), u = t * t * (3 - 2 * t), i0 = delantero ? rp - 1.2 : 4; return i0 + (r - i0) * u; })();
    const p = polar(rr, rad(a)); if (i) dentro.lineTo(...p); else dentro.moveTo(...p);
  }
  dentro.closePath(); s.holes.push(dentro);
  const cols = delantero ? 28 : 22;
  for (let i = 0; i < cols; i++) for (let j = 0; j < 3; j++) s.holes.push(hueco(0.3, ...polar(r + (R - r) * (0.2 + j * 0.3), (i + j * 0.33) / cols * Math.PI * 2)));
  for (let i = 0; i < n; i++) s.holes.push(hueco(0.35, ...polar(rp, rad(g0 + i * 360 / n))));
  d.extr(H.disco, s, ...z, 0, 5);
  for (let i = 0; i < n; i++) d.cil(H.zinc, 0.72, 0.4, [...polar(rp, rad(g0 + i * 360 / n)), z[1] + 0.2], 'z', 6).cil(H.zinc, 0.9, 0.12, [...polar(rp, rad(g0 + i * 360 / n)), z[1] + 0.06], 'z', 20);
  return d;
}
export function hAnilloAbs(r, z) { // anillo ranurado que lee el sensor de velocidad
  const d = redonda(), s = circulo(r), n = 44;
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, w = 0.045; const p = [polar(r - 0.25, a - w), polar(r - 0.25, a + w), polar(r - 1, a + w), polar(r - 1, a - w)]; const h = new THREE.Path(); h.moveTo(...p[0]); h.lineTo(...p[3]); h.lineTo(...p[2]); h.lineTo(...p[1]); h.closePath(); s.holes.push(h); }
  s.holes.push(hueco(r - 1.4));
  return d.extr(H.acero, s, z, z + 0.18, 0, 40);
}

// Mordaza. Centro de los pistones en el origen; el disco pasa por z = 0, el eje de la rueda queda hacia -y.
export function hMordaza(pistones) {
  const d = new Moto(), w = pistones * 3.4 + 1.6;
  d.extr(H.tapaNegra, contorno([[-w / 2, -2.4], [w / 2, -2.4], [w / 2 + 0.6, 0.4], [w / 2 - 0.6, 2.8], [-w / 2 + 0.6, 2.8], [-w / 2 - 0.6, 0.4]], 1), 1.4, 4.4, 0.4);
  d.extr(H.tapaNegra, contorno([[-w / 2, -2], [w / 2, -2], [w / 2, 2.6], [-w / 2, 2.6]], 0.8), -2.6, -1.4, 0.25);
  d.suave(H.tapaNegra, [w * 0.8, 1, 6.4], [0, 2.8, 0.9], 0.35);
  for (let i = 0; i < pistones; i++) { const x = (i - (pistones - 1) / 2) * 3.4; d.cil(H.tapaNegra, 1.75, 1, [x, 0, 4.5], 'z', 28).buje(H.tapaNegra, 1.75, 1.45, 0.9, 1.5, [x, 0]); }
  for (const s of [-1, 1]) d.cil(H.tapaNegra, 0.75, 3.6, [s * (w / 2 + 1), 0.6, 2.8], 'z', 18);
  return d.extr(H.tapaNegra, conHuecos(circulo(0.95, -w / 2 + 1.4, 3.2), hueco(0.35, -w / 2 + 1.4, 3.2)), 2.4, 4);
}
export function hSoporteMordaza(pistones) {
  const d = new Moto(), w = pistones * 3.4 + 1.6;
  d.extr(H.zinc, conHuecos(contorno([[-w / 2 - 1.8, 1.6], [-w / 2 - 1.8, -3.6], [w / 2 + 1.8, -3.6], [w / 2 + 1.8, 1.6], [w / 2 + 0.3, 1.6], [w / 2 + 0.3, -2.6], [-w / 2 - 0.3, -2.6], [-w / 2 - 0.3, 1.6]], 0.6), hueco(0.4, -w / 2 - 1, 0.6)), 0.5, 1.2, 0.1);
  for (const s of [-1, 1]) d.cil(H.acero, 0.42, 3, [s * (w / 2 + 1), 0.6, 2.6], 'z', 14);
  return d;
}
export function hPastillas(pistones) {
  const d = new Moto(), w = pistones * 3.4 + 0.6;
  lados((s) => {
    const f = contorno([[-w / 2, -1.7], [w / 2, -1.7], [w / 2 - 0.4, 1.6], [-w / 2 + 0.4, 1.6]], 0.5);
    d.extr(H.balata, f, ...orden(s * 0.28, s * 0.8)).extr(H.zinc, f, ...orden(s * 0.8, s * 1.15)).extr(H.zinc, conHuecos(circulo(0.7, 0, 1.9), hueco(0.25, 0, 1.9)), ...orden(s * 0.8, s * 1.15));
  });
  return d;
}
export function hPistonFreno() { const d = redonda(); return d.torno(H.pulido, [[0, 0], [1.4, 0], [1.4, 1.9], [1.05, 1.9], [1.05, 0.5], [0, 0.5]], [0, 0, 0], 'z', 32); }
export function hSello(r, g = 0.12) { const d = redonda(); return d.buje(H.hule, r, r - 0.18, 0, g * 2); }
export function hResortePastilla(w) { const d = new Moto(); return d.tubo(H.acero, [[-w / 2, 0, 0], [-w / 4, 0.5, 0], [0, 0, 0], [w / 4, 0.5, 0], [w / 2, 0, 0]], 0.12).caja(H.acero, [w * 0.5, 0.08, 1.6], [0, 0.25, 0]); }
export function hPurgador() { return new Moto().cil(H.zinc, 0.45, 0.5, [0, 0, 0], 'y', 6).cil(H.zinc, 0.28, 1.4, [0, 0.8, 0], 'y', 12).cil(H.zinc, 0.3, 0.9, [0, -0.6, 0], 'y', 12); }
export function hTaponPurga() { return new Moto().cil(H.hule, 0.42, 0.9, [0, 0, 0], 'y', 16).tubo(H.hule, [[0.4, -0.2, 0], [0.9, -0.4, 0], [0.9, -1.2, 0]], 0.08); }
export function hFuelle(r, l) { const d = redonda(), n = 4, p = [[r * 0.6, 0]]; for (let i = 0; i < n; i++) p.push([r, l * (i + 0.25) / n], [r * 0.75, l * (i + 0.75) / n]); p.push([r * 0.6, l], [r * 0.6, 0]); return d.torno(H.hule, p, [0, 0, 0], 'z', 24); }
export function hLaminita(w, h) { return new Moto().extr(H.acero, contorno([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [w / 2 - 0.3, h / 2], [w / 2 - 0.3, -h / 2 + 0.3], [-w / 2 + 0.3, -h / 2 + 0.3], [-w / 2 + 0.3, h / 2], [-w / 2, h / 2]], 0.1), 0, 0.9); }
export function hSensorRueda() { return new Moto().cil(H.negro, 0.75, 1.8, [0, 0, 0], 'z', 20).suave(H.negro, [3.6, 1.5, 0.7], [1.2, 0, 0.6], 0.25).perno([2.3, 0, 0.95], '+z', 0.34).cil(H.negroMate, 0.3, 2, [-0.6, 0.8, 0.9], 'y', 10); }

// ---------- Transmision final ----------
export function hGoma() { const s = new THREE.Shape(); s.absarc(0, 0, 7, rad(-29), rad(29), false); s.absarc(0, 0, 3.6, rad(27), rad(-27), true); s.closePath(); return new Moto().extr(H.hule, s, -5.9, -2.3, 0.3); }
export function hPortaCorona() {
  const d = redonda();
  d.extr(H.fundicion, conHuecos(circulo(7.9), hueco(2.45)), -7.4, -6.6, 0.12, 40).buje(H.fundicion, 3.6, 2.45, -9, -6.8);
  for (let i = 0; i < 5; i++) d.caja(H.fundicion, [3, 0.9, 3.8], [...polar(5.3, rad(i * 72)), -4.9], [0, 0, i * 72]).cil(H.fundicion, 1.1, 1, [...polar(6.2, rad(i * 72 + 36)), -7.9], 'z', 18);
  return d;
}
export function hCorona() {
  const d = redonda(), h = [];
  for (let i = 0; i < 5; i++) h.push(hueco(0.5, ...polar(6.2, rad(i * 72 + 36))), hueco(1.1, ...polar(6.2, rad(i * 72))));
  return d.engrane(H.acero, 35, 8.86, -9.2, -8.55, [0, 0], 7.6, { alto: 0.85, recto: false }).extr(H.acero, conHuecos(circulo(7.7), hueco(4), ...h), -9.2, -8.55, 0, 40);
}
export function hEsparragoRueda() { return new Moto().cil(H.zinc, 0.45, 3.2, [0, 0, 0], 'z', 16); }
export function hTuercaRueda(r, ri, g) { const d = new Moto(); return d.extr(H.zinc, conHuecos(contorno(Array.from({ length: 6 }, (_, i) => polar(r, i * Math.PI / 3)), 0.12), hueco(ri)), -g, 0).buje(H.zinc, r * 1.15, ri, -0.12, 0.1).buje(H.azul, r * 0.72, ri - 0.02, -g - 0.15, -g + 0.05); }

// ---------- Llanta de calle: banda lisa con surcos diagonales ----------
export function hLlanta(R, w, RIN) {
  const d = redonda(), alto = R - RIN, n = 24;
  const punto = (a, k = 0) => [RIN + alto * 0.44 + Math.cos(a) * (alto * (Math.cos(a) > 0 ? 0.56 : 0.9) - k), Math.sin(a) * (w / 2 - k)];
  const perfil = Array.from({ length: n + 1 }, (_, i) => punto(rad(-118 + 236 * i / n), 0.22));
  d.tornoSuave(H.negroMate, perfil, [0, 0, 0], 'z', 96).tornoSuave(H.hule, perfil.map(([r, z]) => [r - 0.3, z * 0.9]).reverse(), [0, 0, 0], 'z', 72);
  // Costados y bloques de la banda; el hueco que queda entre bloques es el surco
  for (const s of [-1, 1]) d.tornoSuave(H.hule, Array.from({ length: 9 }, (_, i) => punto(rad(s > 0 ? 56 + 62 * i / 8 : -118 + 62 * i / 8))), [0, 0, 0], 'z', 96);
  const N = 46, pos = [], paso = Math.PI * 2 / N;
  const v = (a, g) => { const [r, z] = punto(a); return [Math.cos(g) * r, Math.sin(g) * r, z]; };
  const parche = (a0, a1, g0, ancho, corte, m = 5) => {
    for (let i = 0; i < m; i++) for (let j = 0; j < 3; j++) {
      const f = (u, k) => { const a = a0 + (a1 - a0) * u; return v(a, g0 + corte * u ** 1.4 + ancho * k); };
      const q = [f(i / m, j / 3), f((i + 1) / m, j / 3), f((i + 1) / m, (j + 1) / 3), f(i / m, (j + 1) / 3)];
      pos.push(...(a1 > a0 ? [q[0], q[2], q[1], q[0], q[3], q[2]] : [q[0], q[1], q[2], q[0], q[2], q[3]]).flat());
    }
  };
  for (let i = 0; i < N; i++) {
    const g = i * paso;
    parche(rad(-7), rad(7), g, paso * 1.001, 0, 2);
    for (const s of [-1, 1]) { const g1 = g + (s > 0 ? paso / 2 : 0); parche(s * rad(10), s * rad(58), g1, paso * 0.86, paso * 1.5); }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(new Array(pos.length / 3 * 2).fill(0), 2));
  g.computeVertexNormals();
  return d.geo(H.hule, g);
}
