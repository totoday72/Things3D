// Ruedas de rayos sin camara, discos y mordazas de la Africa Twin. Centro de la rueda en el origen, eje z.
import * as THREE from 'three';
import { contorno, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { impreso, texto } from './../taller.js';
import { Moto, T } from './medidas.js';
import { lados, orden } from './../apache/medidas.js';

const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
// Aro: radio del asiento de la llanta y media anchura. 19 x 2.50 adelante, 18 x 4.00 atras.
export const ARO = { del: { R: 24.1, a: 3.2, maza: 3.4, z: [-5.2, 5.2] }, tras: { R: 22.85, a: 5.1, maza: 5, z: [-5.6, 5] } };

export function atAro(cual) {
  const { R, a } = ARO[cual], d = redonda();
  return d.torno(T.rin, [[R - 1.4, -a - 0.5], [R + 1, -a - 0.5], [R + 1.15, -a + 0.1], [R, -a + 0.5], [R - 1.1, -a * 0.35], [R - 1.1, a * 0.35], [R, a - 0.5], [R + 1.15, a - 0.1], [R + 1, a + 0.5],
    [R - 1.4, a + 0.5], [R - 1.5, a - 0.4], [R - 2, a * 0.4], [R - 2, -a * 0.4], [R - 1.5, -a + 0.4], [R - 1.4, -a - 0.5]], [0, 0, 0], 'z', 128);
}
export function atMaza(cual) { // centro de aluminio, con las cejas donde nacen los rayos
  const d = redonda(), m = T.tapaNegra;
  if (cual === 'del') {
    d.torno(m, [[2.12, -4.6], [3.2, -4.8], [2.9, -2.6], [2.9, 2.6], [3.2, 4.8], [2.12, 4.6]], [0, 0, 0], 'z', 48);
    lados((s) => d.torno(m, [[3, s * 2.6], [4.6, s * 3], [4.6, s * 3.6], [3, s * 3.9]].slice()[s > 0 ? 'slice' : 'reverse'](), [0, 0, 0], 'z', 48));
    lados((s) => { for (let i = 0; i < 6; i++) d.cil(m, 0.8, 2.2, [...polar(4.7, rad(30 + i * 60)), s * 4.3], 'z', 16); });
    return d;
  }
  d.torno(m, [[2.4, -5.2], [6.2, -5.2], [6.6, -4.6], [6.6, -2.4], [4.4, -1.6], [3.6, 0], [3.6, 3], [4.2, 5], [2.4, 5.4]], [0, 0, 0], 'z', 56);
  d.torno(m, [[4, 2.4], [5.4, 2.8], [5.4, 3.4], [4, 3.8]], [0, 0, 0], 'z', 48);
  for (let i = 0; i < 4; i++) d.cil(m, 0.9, 4.6, [...polar(4.6, rad(45 + i * 90)), 6.3], 'z', 16);
  for (let i = 0; i < 5; i++) d.caja(m, [3, 0.6, 3], [...polar(4.6, rad(36 + i * 72)), -4], [0, 0, 36 + i * 72]);
  return d;
}
// Un juego de rayos. lado: de que ceja nacen; cruce: hacia donde se inclinan.
export function atRayos(cual, lado, cruce) {
  const { R, a } = ARO[cual], d = redonda(), r = cual === 'del' ? 4.4 : lado < 0 ? 6.4 : 5.2, z = lado * (cual === 'del' ? 3.3 : 3.1), n = 8;
  for (let i = 0; i < n; i++) {
    const g = i / n * Math.PI * 2 + (cruce > 0 ? 0 : Math.PI / n) + (lado > 0 ? 0.2 : 0), p = [...polar(r, g), z];
    const q = [...polar(R - 1.5, g + cruce * (cual === 'del' ? 0.24 : 0.3)), lado * (a + 0.1)];   // llegan a la orilla del aro
    d.tubo(T.rayo, [p, p.map((v, k) => (v + q[k]) / 2), q], 0.17, 2, 8);
    d.en(q, [0, 0, THREE.MathUtils.radToDeg(Math.atan2(q[1], q[0]))], (e) => e.cil(T.rayo, 0.3, 1.4, [-0.3, 0, 0], 'x', 6));
  }
  return d;
}
export function atCalcaAro(cual) { // tres rayas azul, blanca y roja
  const { R, a } = ARO[cual], d = new Moto();
  lados((s) => [-150, 30].forEach((g) => [[0, 8, T.azulHonda], [8.6, 5, T.blancoP], [14.2, 8, T.rojoHonda]].forEach(([k, w, m]) => {
    const h = new THREE.Shape(); h.absarc(0, 0, R + 0.7, rad(g + k), rad(g + k + w), false); h.absarc(0, 0, R - 1.1, rad(g + k + w), rad(g + k), true); h.closePath();
    d.extr(m, h, ...orden(s * (a + 0.51), s * (a + 0.56)));
  })));
  return d;
}

// Llanta mixta: bloques grandes con surcos diagonales.
export function atLlanta(R, w, RIN) {
  const d = redonda(), alto = R - RIN, n = 24;
  const punto = (a, k = 0) => [RIN + alto * 0.42 + Math.cos(a) * (alto * (Math.cos(a) > 0 ? 0.58 : 0.85) - k), Math.sin(a) * (w / 2 - k)];
  const v = (a, g, k = 0) => { const [r, z] = punto(a, k); return [Math.cos(g) * r, Math.sin(g) * r, z]; };
  const perfil = Array.from({ length: n + 1 }, (_, i) => punto(rad(-116 + 232 * i / n), 0.3));
  d.tornoSuave(T.negroMate, perfil, [0, 0, 0], 'z', 96).tornoSuave(T.hule, perfil.map(([r, z]) => [r - 0.3, z * 0.9]).reverse(), [0, 0, 0], 'z', 72);
  for (const s of [-1, 1]) d.tornoSuave(T.hule, Array.from({ length: 10 }, (_, i) => punto(rad(s > 0 ? 62 + 54 * i / 9 : -116 + 54 * i / 9))), [0, 0, 0], 'z', 96);
  const N = 34, pos = [], paso = Math.PI * 2 / N;
  const parche = (a0, a1, g0, ancho, corte, m = 5) => {
    for (let i = 0; i < m; i++) for (let j = 0; j < 3; j++) {
      const p = (u, k) => v(a0 + (a1 - a0) * u, g0 + corte * u + ancho * k);
      const q = [p(i / m, j / 3), p((i + 1) / m, j / 3), p((i + 1) / m, (j + 1) / 3), p(i / m, (j + 1) / 3)];
      pos.push(...(a1 > a0 ? [q[0], q[2], q[1], q[0], q[3], q[2]] : [q[0], q[1], q[2], q[0], q[2], q[3]]).flat());
    }
  };
  for (let i = 0; i < N; i++) for (const s of [-1, 1]) {
    const g = i * paso + (s > 0 ? paso / 2 : 0);
    parche(s * rad(2.5), s * rad(26), g, paso * 0.86, -paso * 0.55);
    parche(s * rad(30), s * rad(64), g - paso * 0.6, paso * 0.82, -paso * 0.5);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(new Array(pos.length / 3 * 2).fill(0), 2));
  g.computeVertexNormals();
  return d.geo(T.hule, g);
}

// ---------- Discos ondulados ----------
function ondulado(R, r, ondas, fuera) {
  const s = new THREE.Shape(Array.from({ length: 200 }, (_, i) => { const a = i / 100 * Math.PI; return new THREE.Vector2(...polar(R - 0.35 + 0.35 * Math.cos(a * ondas), a)); }));
  s.holes.push(new THREE.Path(Array.from({ length: 200 }, (_, i) => { const a = -i / 100 * Math.PI; return new THREE.Vector2(...polar(r + 0.25 * Math.cos(a * ondas), a)); })));
  for (let i = 0; i < ondas * 2; i++) for (const [k, g] of fuera) s.holes.push(hueco(g, ...polar(r + (R - r) * k, (i + k) / ondas * Math.PI)));
  return s;
}
export function atDisco(cual) { // centro de aluminio negro y pista flotante de acero; z = 0 en el medio de la pista
  const d = redonda(), del = cual === 'del', R = del ? 15.5 : 12.8, r = del ? 11.9 : 9.2, n = del ? 6 : 4, m = del ? T.tapaNegra : T.disco;
  d.extr(T.disco, ondulado(R, r, del ? 14 : 12, [[0.3, 0.32], [0.62, 0.42]]), -0.22, 0.22, 0, 6);
  if (!del) { // el de atras es de una pieza
    for (let i = 0; i < 4; i++) d.en([0, 0, 0], [0, 0, 45 + i * 90], (q) => q.extr(m, conHuecos(contorno([[3.8, -1.4], [9.8, -2.6], [9.8, 2.6], [3.8, 1.4]], 0.6), hueco(0.42, 4.6, 0)), -0.22, 0.22).perno([4.6, 0, 0.22], '+z', 0.4));
    return d.buje(m, 4.6, 3.6, -0.22, 0.22);
  }
  d.buje(m, 5.4, 3.6, -0.6, -0.2);
  for (let i = 0; i < n; i++) d.en([0, 0, 0], [0, 0, 30 + i * 60], (q) => {
    q.extr(m, conHuecos(contorno([[4.6, -1.5], [8, -0.8], [11.8, -1], [11.8, 1], [8, 0.8], [4.6, 1.5]], 0.5), hueco(0.42, 4.7, 0)), -0.5, 0.1, 0.08);
    q.cil(T.zinc, 0.9, 0.7, [11.6, 0, 0], 'z', 22).cil(T.negroMate, 0.45, 0.72, [11.6, 0, 0], 'z', 16);
  });
  return d.buje(m, 8.3, 7.6, -0.45, 0);
}

// ---------- Mordaza radial de cuatro pistones ----------
// Centro entre los pistones en el origen; el eje de la rueda queda hacia -y. El disco pasa por z = 0.
export const PISTONES = [[-2, 0.1], [2, 0.1]];
const cara = (s, k = 0) => contorno([[-4.8 + k, -2.2 + k], [4.8 - k, -2.2 + k], [5.6 - k, 0.4], [4.4 - k, 3 - k], [-4.4 + k, 3 - k], [-5.6 + k, 0.4]], 1);
export function atMordazaDel(s) {
  const d = new Moto(), m = T.tapaNegra;
  lados((q) => { d.extr(m, cara(s), ...orden(q * 1.3, q * 4), 0.4); for (const [x, y] of PISTONES) d.cil(m, 1.7, 0.7, [x, y, q * 4.1], 'z', 30); });
  lados((q) => d.suave(m, [2, 1.7, 7.6], [q * 4, 2.6, 0], 0.4));
  lados((q) => d.cil(m, 0.85, 2.2, [q * 5.2, 2.2, 0], 'y', 20).allen([q * 5.2, 3.3, 0], '+y', 0.55));
  return d.lamina(impreso('africa-nissin', 320, 90, (c, w, h) => texto(c, 'NISSIN', w / 2, h / 2, 70, '#e4e6e8', { alinear: 'center', peso: 800 }), { transparent: true }), 3.6, 1, [0, -1.4, s * 4.02], s > 0 ? '+z' : '-z');
}
export function atPastillaDel(s) { const f = contorno([[-4, -1.8], [4, -1.8], [4, 1.7], [-4, 1.7]], 0.5), d = new Moto(); return d.extr(T.balata, f, ...orden(s * 0.28, s * 0.72)).extr(T.zinc, f, ...orden(s * 0.72, s * 1.1)).extr(T.zinc, conHuecos(circulo(0.7, 0, 2.1), hueco(0.24, 0, 2.1)), ...orden(s * 0.72, s * 1.1)); }
export function atPistonDel(chico) { const d = redonda(), r = chico ? 1.38 : 1.5; return d.torno(T.pulido, [[0, 0], [r, 0], [r, 1.9], [r - 0.35, 1.9], [r - 0.35, 0.5], [0, 0.5]], [0, 0, 0], 'z', 32); }
export function atSeparadorMordaza() { return redonda().buje(T.zinc, 0.8, 0.5, 0, 1, [0, 0], 'y'); }

// ---------- Mordaza de estacionamiento, solo en la DCT ----------
export function atMordazaPark(parte) {
  const d = new Moto();
  if (parte === 'cuerpo') return d.extr(T.tapaNegra, contorno([[-3, -1.6], [3, -1.6], [3, 1.8], [-3, 1.8]], 0.8), 1.2, 3.6, 0.3).extr(T.tapaNegra, contorno([[-2.8, -1.4], [2.8, -1.4], [2.8, 1.6], [-2.8, 1.6]], 0.6), -2.4, -1.3, 0.2).suave(T.tapaNegra, [4, 0.9, 5.4], [0, 1.9, 0.6], 0.3).perno([-2, 0, 3.6], '+z', 0.36).perno([2, 0, 3.6], '+z', 0.36);
  if (parte === 'pastillas') { const f = contorno([[-2.2, -1.2], [2.2, -1.2], [2.2, 1.1], [-2.2, 1.1]], 0.4); lados((s) => d.extr(T.balata, f, ...orden(s * 0.28, s * 0.66)).extr(T.zinc, f, ...orden(s * 0.66, s * 1))); return d; }
  if (parte === 'eje') return d.cil(T.zinc, 0.5, 2.6, [0, 0, 0], 'z', 18).engrane(T.zinc, 14, 0.6, -0.8, 0.6, [0, 0], 0.15, { alto: 0.14 });
  if (parte === 'fuelle') return d.torno(T.hule, [[0.6, 0], [1.3, 0], [1.3, 0.4], [0.9, 0.6], [1.1, 1], [0.6, 1.2]], [0, 0, 0], 'z', 28);
  return d.extr(T.zinc, conHuecos(contorno([[-0.8, -0.8], [0.8, -0.8], [0.7, 3.4], [-0.5, 3.6]], 0.5), hueco(0.45), hueco(0.25, 0, 2.8)), 0, 0.4); // brazo
}

// ---------- Portacorona y corona ----------
export function atPortaCorona() {
  const d = redonda();
  d.torno(T.tapaNegra, [[3.2, -9.6], [4.2, -9.6], [6.6, -8.4], [6.8, -5.8], [6.2, -5.8], [6, -7.6], [3.2, -8]], [0, 0, 0], 'z', 56).buje(T.tapaNegra, 3.4, 3.1, -9.6, -7);
  for (let i = 0; i < 5; i++) d.cil(T.tapaNegra, 1.1, 1.8, [...polar(6.4, rad(i * 72 + 36)), -9.3], 'z', 18).caja(T.tapaNegra, [2.6, 0.8, 2.6], [...polar(4.8, rad(i * 72)), -6.8], [0, 0, i * 72]);
  return d;
}
export function atGoma() { const s = new THREE.Shape(); s.absarc(0, 0, 6, rad(-26), rad(26), false); s.absarc(0, 0, 3.6, rad(24), rad(-24), true); s.closePath(); return new Moto().extr(T.hule, s, -7.8, -5.3, 0.3); }
export function atCorona() {
  const d = redonda(), h = [];
  for (let i = 0; i < 5; i++) h.push(hueco(0.55, ...polar(6.4, rad(i * 72 + 36))), hueco(1.5, ...polar(8, rad(i * 72))));
  return d.engrane(T.acero, 42, 10.62, -10.9, -10.2, [0, 0], 9.6, { alto: 0.85, recto: false }).extr(T.acero, conHuecos(circulo(9.8), hueco(5), ...h), -10.9, -10.2, 0, 40);
}
