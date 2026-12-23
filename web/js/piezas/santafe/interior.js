// Interior del Santa Fe: tablero, asientos, tapizados, cinturones y piezas electricas de la cabina.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, rad } from './../moto/forma.js';
import { F, Moto, par, lados, ancho, frente, cola, techo, parabrisas, parabrisasW, EJE, suave } from './medidas.js';
import { sfAsentar as asiento, pisoY } from './carroceria.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const super2 = (a, e) => Math.sign(a) * Math.abs(a) ** e;

// Cojin a lo largo de +x, con soportes laterales; la cara de arriba es la que toca la persona.
function cojin(d, tela, L, W, H, { bol = 0, punta = 0.5, estrecho = 0, x0 = 0, z0 = 0 } = {}) {
  const N = 40, anillos = tira(22, (t) => {
    const u = 2 * t - 1, k = Math.max(0.02, 1 - Math.abs(u) ** (4 / punta)) ** 0.5, w = W / 2 * (1 - estrecho * t) * (0.86 + 0.14 * k);
    return Array.from({ length: N }, (_, i) => {
      const a = i / N * Math.PI * 2, z = super2(Math.cos(a), 0.5) * w, s = Math.sin(a), q = Math.abs(z) / w;
      let y = super2(s, 0.5) * H / 2 * k;
      if (s > 0) y += k * (bol * suave((q - 0.5) / 0.3) * (1 - 0.7 * suave((q - 0.86) / 0.14)) + 0.5 * (1 - q) - 0.35 * Math.exp(-(((q - 0.56) / 0.035) ** 2)));
      return [x0 + L * t, y, z0 + z];
    });
  });
  d.piel(tela, anillos);
  if (bol) lados((s) => d.tubo(F.interiorOscuro, tira(10, (t) => { const u = 0.1 + 0.8 * t; return [x0 + L * u, H / 2 + 0.05, z0 + s * W * 0.278 * (1 - estrecho * u)]; }), 0.18, 24, 5));
  return d;
}
export const sfCojin = (L, W, H, bol = 0, estrecho = 0, divisiones = 1) => {
  const d = new Moto();
  for (let i = 0; i < divisiones; i++) cojin(d, F.tela, L, W / divisiones, H, { bol, estrecho, z0: W * ((i + 0.5) / divisiones - 0.5) });
  return d;
};
export const sfArmazonRespaldo = (L, W) => { const d = new Moto(); return d.tubo(F.chasis, [[0, 0, -W / 2], [L * 0.8, 0, -W / 2 + 3], [L, 0, -W / 2 + 8], [L, 0, W / 2 - 8], [L * 0.8, 0, W / 2 - 3], [0, 0, W / 2]], 1.1).tubo(F.chasis, [[L * 0.2, 0, -W / 2 + 1], [L * 0.2, 0, W / 2 - 1]], 0.7).caja(F.galvanizado, [L * 0.5, 0.4, W * 0.5], [L * 0.52, -0.6, 0]); };
export const sfApoyacabezas = (W) => { const d = new Moto(); cojin(d, F.tela, 17, W, 9, { punta: 1 }); lados((s) => d.cil(F.cromo, 0.6, 15, [-6, 0, s * W * 0.24], 'x', 14)); return d; };
export const sfRiel = () => { const d = new Moto(); d.caja(F.galvanizado, [52, 1.6, 4], [0, 0, 0]).caja(F.chasis, [46, 2, 2.6], [0, 1.6, 0]); for (const x of [-24, 24]) d.suave(F.chasis, [5, 3.6, 4.4], [x, -1.4, 0], 0.4).perno([x, 0.8, 0], '+y', 0.8); return d; };

// ---------- Tablero ----------
const domo = (z) => suave((26 - Math.abs(z + 36)) / 9);    // visera sobre los instrumentos
export function sfTableroMandos() {
  const d = new Moto(), W = 69;
  d.piel(F.interiorOscuro, tira(70, (t) => {
    const z = -W + 2 * W * t, k = domo(z), c = suave((17 - Math.abs(z)) / 5), b = 9 * suave((Math.abs(z) - 52) / 18), g = suave((z - 18) / 6) * suave((60 - z) / 6);
    return [[93 - b * 1.6, 104], [80, 106 + 2 * k], [66, 105 + 5.6 * k], [55 + b * 0.2, 103 + 5.4 * k], [51.4, 100.6 + 6 * k], [51.6, 98.4 + 6 * k], [54 + 7 * k, 97 + 3 * k], [55.4 + 6 * k - 2 * c, 88 - k], [54.6 - 2 * c, 84], [53.6 - 2.4 * c, 81], [58 - 4 * c - 1.4 * g, 68], [66 - 9 * c, 61 - 6 * c], [78, 60], [90, 66], [93 - b * 1.6, 80]].map(([x, y]) => [x, y, z]);
  }));
  return Object.assign(d, { cajas: [[72, 84, 0, 40, 40, 138]] });
}
export function sfInstrumentos() { // conjunto de cuatro relojes, visto desde el asiento
  const m = impreso('sf-instrumentos', 1024, 400, (c, w, h) => {
    c.fillStyle = '#0d0f12'; c.fillRect(0, 0, w, h);
    const reloj = (x, y, r, n, max, rot, valor, tam) => {
      c.strokeStyle = '#c9ced2'; c.lineWidth = 5; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke();
      for (let i = 0; i <= n * 2; i++) { const a = rad(135 + 270 * i / (n * 2)), q = i % 2 ? 0.9 : 0.84; c.lineWidth = i % 2 ? 2 : 4; c.beginPath(); c.moveTo(x + Math.cos(a) * r * q, y + Math.sin(a) * r * q); c.lineTo(x + Math.cos(a) * r * 0.96, y + Math.sin(a) * r * 0.96); c.stroke(); if (!(i % 2)) texto(c, String(Math.round(max * i / (n * 2))), x + Math.cos(a) * r * 0.68, y + Math.sin(a) * r * 0.68, tam, '#f2f4f5', { alinear: 'center' }); }
      texto(c, rot, x, y + r * 0.42, tam * 0.7, '#9fb4c4', { alinear: 'center' });
      const a = rad(135 + 270 * valor); c.strokeStyle = '#ff4a26'; c.lineWidth = 7; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * r * 0.8, y + Math.sin(a) * r * 0.8); c.stroke(); c.fillStyle = '#22262a'; c.beginPath(); c.arc(x, y, r * 0.13, 0, 7); c.fill();
    };
    const chico = (x, y, r, a1, a2, t, v) => { c.strokeStyle = '#c9ced2'; c.lineWidth = 4; c.beginPath(); c.arc(x, y, r, rad(200), rad(340)); c.stroke(); texto(c, a1, x - r * 0.9, y + 12, 22, '#f2f4f5', { alinear: 'center' }); texto(c, a2, x + r * 0.9, y + 12, 22, '#f2f4f5', { alinear: 'center' }); texto(c, t, x, y + 40, 18, '#9fb4c4', { alinear: 'center' }); const a = rad(200 + 140 * v); c.strokeStyle = '#ff4a26'; c.lineWidth = 5; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * r * 0.85, y + Math.sin(a) * r * 0.85); c.stroke(); };
    reloj(330, 200, 165, 8, 8, 'x1000 rpm', 0, 34); reloj(700, 200, 165, 11, 220, 'km/h', 0, 28);
    chico(100, 230, 80, 'C', 'H', 'TEMP', 0.3); chico(925, 230, 80, 'E', 'F', 'GASOLINA', 0.8);
    c.fillStyle = '#28331f'; c.fillRect(640, 285, 120, 36); texto(c, '000006', 700, 304, 26, '#c8e89a', { alinear: 'center' });
    texto(c, 'P R N D 2 L', 330, 300, 20, '#c8e89a', { alinear: 'center' });
  }, { roughness: 0.4, emissive: '#ffffff', emissiveIntensity: 0.12, side: THREE.DoubleSide });
  const d = new Moto();
  d.suave(F.plastico, [6, 15, 38], [3.6, 0, 0], 1.6);
  d.lamina(m, rect(36, 13.4, 2.4), (z, y) => [0.5, y, z], { canto: 0, paso: 60, dentro: [40, 0, 0] });
  return d;
}
export function sfMicaInstrumentos() { return new Moto().lamina(F.lente, rect(37, 14.2, 2.6), (z, y) => [-1.6 + 0.0013 * z * z, y, z], { canto: 1.4, paso: 6, dentro: [40, 0, 0] }); }
export function sfAireVentila(w, h) { const d = new Moto(); d.piel(F.interiorOscuro, [[0, 1], [1.2, 1.03], [1.2, 0.86], [-2, 0.84]].map(([x, k]) => rect(w * k, h * k, 1.4).getPoints(5).map((p) => [-x, p.y, p.x])), { tapas: false }); d.caja(F.negroMate, [0.4, h * 0.86, w * 0.86], [2.2, 0, 0]); for (let i = 0; i < 5; i++) d.caja(F.plastico, [2.2, 0.24, w * 0.84], [0.6, h * (-0.34 + i * 0.17), 0], [0, 0, 16]); return d.caja(F.plastico, [1, 1.4, 1.4], [-0.6, 0, 0]); }
export function sfRadio() {
  const m = impreso('sf-radio', 720, 400, (c, w, h) => {
    c.fillStyle = '#17191c'; c.fillRect(0, 0, w, h); c.fillStyle = '#1c3a35'; c.fillRect(200, 30, 320, 90); texto(c, 'FM1  98.1', 360, 78, 48, '#8df0d8', { alinear: 'center' });
    c.fillStyle = '#050607'; c.fillRect(150, 142, 420, 18); texto(c, 'AM/FM   CD   MP3', 360, 190, 22, '#cfd4d8', { alinear: 'center' });
    for (let i = 0; i < 6; i++) { c.fillStyle = '#30343a'; c.fillRect(120 + i * 82, 225, 72, 50); texto(c, String(i + 1), 156 + i * 82, 252, 28, '#e8ebed', { alinear: 'center' }); }
    ['FM', 'AM', 'CD', 'SEEK', 'TRACK', 'SETUP'].forEach((t, i) => { c.fillStyle = '#30343a'; c.fillRect(120 + i * 82, 300, 72, 50); texto(c, t, 156 + i * 82, 326, 19, '#e8ebed', { alinear: 'center' }); });
  }, { roughness: 0.4, side: THREE.DoubleSide });
  const d = new Moto(); d.suave(F.plastico, [15, 10.4, 19], [7.7, 0, 0], 0.6).lamina(m, rect(18.4, 9.8, 0.4), (z, y) => [0.1, y, z], { canto: 0, paso: 60, dentro: [40, 0, 0] });
  lados((s) => d.cil(F.interiorOscuro, 1.3, 2, [-0.8, 1.6, s * 7.4], 'x', 24).caja(F.blanco, [0.2, 0.8, 0.2], [-1.9, 2.2, s * 7.4])); return d;
}
export function sfControlClima() {
  const d = new Moto(); d.suave(F.plastico, [8, 7.4, 19], [4.2, 0, 0], 0.8);
  for (const z of [-6, 0, 6]) d.torno(F.interiorOscuro, [[0, -2.2], [1.9, -2.2], [2.3, 0], [2.3, 0.2]], [0, 0.4, z], 'x', 28).caja(F.blanco, [0.2, 1.4, 0.24], [-2.3, 1.2, z]);
  const m = impreso('sf-clima', 512, 190, (c, w, h) => { c.clearRect(0, 0, w, h); [['AIRE', 90], ['TEMP', 256], ['MODO', 422]].forEach(([t, x]) => texto(c, t, x, 170, 22, '#e3e7ea', { alinear: 'center' })); }, { transparent: true, side: THREE.DoubleSide });
  return d.lamina(m, rect(18, 7, 0.3), (z, y) => [0.12, y, z], { canto: 0, paso: 60, dentro: [40, 0, 0] });
}
export function sfMarcoCentral() { const d = new Moto(), s = rect(24, 42, 4); for (const [y, h, w] of [[13, 8, 20.4], [2.4, 11, 19.6], [-7, 8, 19.6]]) s.holes.push(new THREE.Path(rect(w, h, 1).getPoints(5).map((p) => new THREE.Vector2(p.x, p.y + y)).reverse())); return d.lamina(F.interior, s, (z, y) => [0.0016 * z * z, y, z], { canto: 1.6, paso: 5, dentro: [40, 0, 0] }); }
export function sfGuantera() { const d = new Moto(); return d.suave(F.interiorOscuro, [3, 15, 40], [0, 0, 0], 1.4).suave(F.interiorOscuro, [14, 11, 36], [8, 0, 0], 1).suave(F.plastico, [1.4, 2.4, 9], [-1.6, 4.6, 0], 0.5); }
export function sfPanelRodillas() { return new Moto().lamina(F.interiorOscuro, contorno([[-61, 63], [-17, 63], [-17, 80], [-61, 80]], 3), (z, y) => [57.4 - (y - 63) * 0.24, y, z], { canto: 1.6, paso: 8, dentro: [90, 70, -40] }); }
export function sfClimatizador() { const d = new Moto(); d.suave(F.plastico, [22, 30, 30], [0, 0, 0], 3).suave(F.plastico, [18, 20, 26], [0, 4, 28], 3).tornoSuave(F.plastico, [[3, 8], [10, 8], [11.4, 4], [11.4, -5], [8, -7], [0, -7]], [0, 0, 46], 'y', 40); lados((s) => d.suave(F.plastico, [8, 6, 9], [-6, 16, s * 8], 1)); for (const z of [-3, 3]) d.cil(F.aluminio, 1, 9, [13, 3, z], 'x', 16); return d; }
export function sfAislanteTablero() { return new Moto().lamina(F.alfombra, contorno([[-70, 34], [70, 34], [71, 70], [68, 96], [-68, 96], [-71, 70]], 5), (z, y) => [93.6 - 6 * suave((52 - y) / 20), y, z], { canto: 1.6, paso: 12, dentro: [200, 60, 0] }); }
export function sfConsola() { const d = new Moto(); d.piel(F.interior, tira(26, (t) => { const x = 54 - 96 * t, y = t < 0.1 ? 60 - 40 * t : t < 0.56 ? 56 + (t > 0.45 ? 8 * suave((t - 0.45) / 0.1) : 0) : 64, w = 11.5 - 1.2 * suave(t * 3); return [[x, 40, -w], [x, y - 2, -w + 0.6], [x, y, -w + 2.6], [x, y, w - 2.6], [x, y - 2, w - 0.6], [x, 40, w]]; })); lados((s) => d.torno(F.negroMate, [[0, -5], [3.7, -5], [4, 0.3], [4.4, 0.6]], [6, 56.4, s * 4.4], 'y', 32)); return d; }
export function sfApoyabrazos() { const d = new Moto(); return cojin(d, F.tela, 27, 19, 4.6, { punta: 1 }); }
export function sfPalanca() { const d = new Moto(); return d.tubo(F.cromo, [[0, -6, 0], [0, 4, 0], [-1, 12, 0]], 0.7).suave(F.interiorOscuro, [6, 8, 4.4], [-1.6, 15.4, 0], 1.9).caja(F.cromo, [1, 2, 1.4], [-1.4, 15.6, -2.4]); }
export function sfPlacaMarchas() { const m = impreso('sf-marchas', 220, 420, (c, w, h) => { c.fillStyle = '#15171a'; c.fillRect(0, 0, w, h); ['P', 'R', 'N', 'D', '2', 'L'].forEach((t, i) => texto(c, t, 50, 50 + i * 64, 40, t === 'D' ? '#8df0a0' : '#e8ebed', { alinear: 'center' })); c.fillStyle = '#050506'; c.fillRect(110, 30, 34, 360); }, { roughness: 0.5 }); const d = new Moto(); d.suave(F.interiorOscuro, [22, 1.6, 13], [0, 0, 0], 0.7); return d.lamina(m, rect(11, 20, 0.6), (z, x) => [x, 0.9, z], { canto: 0, paso: 60, dentro: [0, -20, 0] }); }
export function sfBolsa() { const d = new Moto(); return d.suave(F.negroMate, [16, 9, 26], [0, 0, 0], 2).cil(F.galvanizado, 3, 18, [0, -6, 0], 'z', 26).suave(F.interiorOscuro, [17, 1, 28], [0, 5, 0], 0.4); }
export function sfTapaVolante() { const d = new Moto(); return d.suave(F.interiorOscuro, [13, 10.6, 3], [0, 0, 0], 2.2).suave(F.galvanizado, [9, 7, 2.4], [0, 0, -2], 0.8); }

// ---------- Tapizados ----------
const arcoTras = (r, a0, a1, n) => tira(n, (t) => { const a = rad(a0 + (a1 - a0) * t); return [EJE.tras + Math.cos(a) * r, EJE.y + Math.sin(a) * r]; });
export const sfForro = par((cual) => { // tapizado de puerta con descansabrazos, manija, bolsillo y parlante
  const d = new Moto(), s = contorno(cual ? [[-25, 41], [-25, 103.4], [-103, 104], [-101, 86], ...arcoTras(48.4, 50, 14, 6), [-84, 41]] : [[79, 41], [76, 92], [80, 103], [-16, 103.4], [-16, 41]], 3), c = cual ? -56 : 30;
  const f = (h) => (x, y) => [x, y, ancho(x, y) - 8.6 - h - 1.4 * suave((y - 70) / 6) * suave((92 - y) / 6)];
  d.lamina(F.interior, s, f(0), { paso: 6, canto: 1.4, dentro: [0, 60, 200] });
  const z = (x, y) => ancho(x, y) - 10;
  d.lamina(F.tela, contorno([[c + 24, 80], [c + 26, 96], [c - 36, 96], [c - 38, 80]], 4), f(0.5), { paso: 6, canto: 0.5, dentro: [0, 60, 200] });
  d.suave(F.interiorOscuro, [54, 4, 7], [c - 4, 76, z(c, 76) - 3], 1.8).suave(F.interior, [48, 12, 4.6], [c + 6, 49, z(c, 49) - 1.6], 1.6);
  d.suave(F.cromo, [9, 2, 1], [c + 20, 88, z(c, 88) - 2], 0.4).suave(F.plastico, [13, 5, 1.4], [c + 20, 88, z(c, 88) - 1.2], 1);
  d.suave(F.plastico, [12, 1, 4.4], [c + 8, 78.2, z(c, 76) - 3], 0.4);
  const p = cual ? [-48, 60] : [62, 58]; d.cil(F.plastico, cual ? 6 : 8, 1.2, [p[0], p[1], z(...p) - 0.3], 'z', 36);
  return d;
});
export const sfForroPilarA = par(() => { const a = [[84, 104], [64, 119], [45, 136], [30, 147.4], [18, 151]].map(([x, y]) => [x, y, ancho(x, y) - 7]); const b = [2, 26, 52, 72, 82].map((v) => { const p = parabrisas(parabrisasW(v) - 1, v); return [p[0] - 2, p[1] - 2, p[2]]; }); const f = (c) => new THREE.CatmullRomCurve3(c.map((p) => new THREE.Vector3(...p))).getPoints(24).map((v) => v.toArray()); return new Moto().entre(F.interior, f(a), f(b), -0.8); });
export const sfForroPilarB = par((alto) => new Moto().piel(F.interior, tira(12, (t) => { const y = alto ? 92 + 58 * t : 38 + 54 * t, z = ancho(-20, y) - 11, w = alto ? 6 : 6 + 5 * (1 - t); return [[-20 - w, y, z + 4], [-20 - w + 1, y, z + 0.6], [-20, y, z - 0.4], [-20 + w - 1, y, z + 0.6], [-20 + w, y, z + 4]]; }), { tapas: false, cerrada: false }));
export const sfForroCostado = par(() => { // lateral de la zona de carga
  const f = (x, y) => [x, y, Math.min(54.6 + 12 * suave((y - 82) / 10) * suave((x + 212) / 40), ancho(x, y) - 7)];
  const d = new Moto().lamina(F.interior, contorno([[-106, 50], [-106, 107.6], [-188, 109], [-199, 100], [-206, 50]], 4), f, { paso: 6, canto: 1.4, dentro: [-150, 70, 200] });
  return d.suave(F.interiorOscuro, [22, 8, 1.6], [-168, 70, 54], 0.8);
});
export const sfForroPilarC = par(() => { const s = contorno([[-105, 107.4], [-101, 151], [-172, 149], [-190, 110.4]], 3); s.holes.push(new THREE.Path(contorno([[-112.6, 111], [-110, 146], [-128, 147.6], [-157, 145], [-172, 130], [-181, 113]], 5).getPoints(8).reverse())); return new Moto().lamina(F.interior, s, (x, y) => [x, y, ancho(x, y) - 7.4], { paso: 6, canto: 1, dentro: [-140, 70, 200] }); });
export const sfForroEstribo = par((cual) => { const [x0, x1] = cual ? [-26, -84] : [78, -13]; return new Moto().suave(F.interior, [x0 - x1, 2, 9], [(x0 + x1) / 2, 37.4, 73.6], 0.7).suave(F.interiorOscuro, [(x0 - x1) * 0.8, 0.5, 4], [(x0 + x1) / 2, 38.5, 74], 0.2); });
export function sfForroPorton() { const f = (z, y) => { const p = cola(0, y); return [p[0] + 6.4 + 3 * (z / 55) ** 2, y, z]; }; const d = new Moto().lamina(F.interior, contorno([[-52, 72], [52, 72], [51, 106], [-51, 106]], 4), f, { paso: 8, canto: 1.2, dentro: [-300, 90, 0] }); return d.suave(F.interiorOscuro, [2, 4, 14], [f(20, 80)[0] + 0.4, 80, 20], 0.8); }
export function sfForroTecho() { const s = contorno([[24, -49], [25, 0], [24, 49], [14, 56], [-160, 54], [-170, 46], [-172, 0], [-170, -46], [-160, -54], [14, -56]], 5); return new Moto().lamina(F.interior, s, techo, { paso: 9, canto: 1, alza: -4.6, dentro: [-70, 100, 0] }); }
export const sfVisera = par(() => new Moto().en([19, 151.6, 30], [0, 0, 5], (q) => q.suave(F.interior, [15, 1.8, 38], [-7, -1, 0], 0.8).cil(F.interiorOscuro, 0.6, 40, [0.6, -0.6, 0], 'z', 12)));
export function sfAlfombra(tramo) { const r = { del: [90, 8], cen: [8, -61], tras: [-112, -208] }[tramo], w = tramo === 'tras' ? 54 : 70; return new Moto().piel(F.alfombra, tira(20, (i) => tira(56, (j) => { const x = r[0] + (r[1] - r[0]) * i, z = -w + 2 * w * j; return [x, pisoY(tramo, x, z) + 1.6, z]; })), { tapas: false, cerrada: false }); }
export function sfTapete(w, l) { const d = new Moto(); d.suave(F.hule, [l, 1, w], [0, 0, 0], 0.4); for (let i = 0; i < 9; i++) d.caja(F.hule, [l * 0.8, 0.5, 0.8], [0, 0.6, w * (-0.36 + i * 0.09)]); return d; }
export function sfCubreCarga() { const d = new Moto(); return d.cil(F.interiorOscuro, 3.2, 104, [0, 0, 0], 'z', 26).piel(F.interiorOscuro, tira(10, (t) => { const x = -58 * t, y = 2.6 - 1.4 * Math.sin(Math.PI * t); return [[x, y, -51], [x, y, 51], [x, y + 0.4, 51], [x, y + 0.4, -51]]; })).suave(F.interiorOscuro, [3, 1.6, 100], [-58, 2.8, 0], 0.6); }

// ---------- Cinturones ----------
function sfCinta(puntos, w = 4.8) { // cinta plana con el ancho a lo largo de x
  const c = new THREE.CatmullRomCurve3(puntos.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(40), d = new Moto();
  return d.piel(F.negroMate, c.map((p, i) => { const t = c[Math.min(40, i + 1)].clone().sub(c[Math.max(0, i - 1)]).normalize(), n = new THREE.Vector3(1, 0, 0).cross(t).normalize().multiplyScalar(0.12); return [[p.x - w / 2, p.y + n.y, p.z + n.z], [p.x + w / 2, p.y + n.y, p.z + n.z], [p.x + w / 2, p.y - n.y, p.z - n.z], [p.x - w / 2, p.y - n.y, p.z - n.z]]; }));
}
export const sfCintaPar = par((puntos) => sfCinta(puntos));
export function sfHebilla() { const d = new Moto(); return d.suave(F.plastico, [3.4, 9, 5.4], [0, 8, 0], 0.9).suave(F.rojo, [2, 1, 4], [0, 12.6, 0], 0.3).caja(F.galvanizado, [0.5, 9, 2.4], [0, 0, 0]).perno([0.3, -3, 0], '+x', 0.9); }

// ---------- Electricidad ----------
const SUP = { frente, cola };
export const sfFoco = par((donde, q, y, hondo, ambar) => { // bombillo con su portalamparas, dentro de la lampara
  const p = SUP[donde](q, y), s = donde === 'cola' ? -1 : 1;
  return new Moto().en(s > 0 ? asiento(q, y, hondo, 0.85)[0] : [p[0] + hondo, y, p[2] - 2], s > 0 ? asiento(q, y, hondo, 0.85)[1] : [0, 180, 0], (e) => e.cil(F.plastico, 1.7, 2.6, [-2, 0, 0], 'x', 20).cil(F.zinc, 0.9, 1.6, [0, 0, 0], 'x', 18).tornoSuave(ambar ? F.ambarLente : F.lente, [[0.85, 0.6], [1.05, 1.6], [1, 3], [0.6, 3.8], [0, 4]], [0, 0, 0], 'x', 20).cil(F.luzCabina, 0.15, 1.2, [2.2, 0, 0], 'z', 8));
});
export function sfBateria() { const d = new Moto(), m = impreso('sf-bateria', 512, 256, (c, w, h) => { c.fillStyle = '#e9ecee'; c.fillRect(0, 0, w, h); c.fillStyle = '#b3171d'; c.fillRect(0, 0, w, 62); texto(c, 'BATERÍA', w / 2, 33, 40, '#fff', { alinear: 'center' }); texto(c, '12 V  68 Ah', w / 2, 130, 54, '#17191c', { alinear: 'center', peso: 800 }); texto(c, '600 CCA', w / 2, 200, 36, '#17191c', { alinear: 'center' }); }); d.suave(F.plastico, [17, 17, 23], [0, 0, 0], 0.7).suave(F.plastico, [17.6, 2.4, 23.6], [0, 8.4, 0], 0.5); for (const [z, c] of [[-8, 'rojo'], [8, 'negro']]) d.cil(F.zinc, 0.95, 2, [5, 10.4, z], 'y', 20).cil(F[c], 1.5, 0.4, [5, 9.7, z], 'y', 20); return d.lamina(m, rect(20, 10, 0.4), (z, y) => [8.6, y - 1.6, z], { canto: 0, paso: 60, dentro: [0, 0, 0] }); }
export function sfCajaFusibles(l, w, relevos, fusibles) { const d = new Moto(); d.suave(F.plastico, [l, 7, w], [0, 0, 0], 0.8); for (let i = 0; i < relevos; i++) d.suave(F.negroMate, [2.6, 3, 2.6], [-l / 2 + 2.6 + (i % 5) * 3, 4.6, -w / 2 + 2.4 + Math.floor(i / 5) * 3], 0.2); const col = ['rojo', 'azul', 'amarillo', 'verde', 'naranja']; for (let i = 0; i < fusibles; i++) d.caja(F[col[i % 5]], [0.5, 1.4, 1.6], [-l / 2 + 1.8 + (i % 14) * 1.12, 4, w / 2 - 2 - Math.floor(i / 14) * 2.2]); return d; }
export function sfModulo(w, h, l, pines = 40) { const d = new Moto(); d.suave(F.aluminio, [w, h, l], [0, 0, 0], 0.4); for (let i = 0; i < 5; i++) d.caja(F.aluminio, [w * 0.8, 0.5, 0.5], [0, h / 2 + 0.2, l * (-0.3 + i * 0.15)]); d.suave(F.negro, [2.4, h * 0.8, l * 0.8], [w / 2 + 0.8, 0, 0], 0.2); for (let i = 0; i < pines / 2; i++) for (const y of [-0.4, 0.4]) d.caja(F.laton, [0.5, 0.16, 0.16], [w / 2 + 2.1, y, l * 0.7 * (i / (pines / 2 - 1) - 0.5)]); return d; }
export function sfBocina() { const d = new Moto(); return d.torno(F.negroBrillante, [[0, -2], [4.4, -2], [5, -0.6], [5, 0.6], [4, 1.4], [1.2, 2], [0, 2]], [0, 0, 0], 'x', 36).torno(F.negroBrillante, [[4.9, 0], [5.4, 0], [5.4, 0.4], [4.9, 0.4]], [0, 0, 0], 'x', 36).caja(F.zinc, [0.4, 8, 2], [-2, 5, 0]); }
export function sfMotorLimpia() { const d = new Moto(); d.tubo(F.chasis, [[0, 0, -52], [2, -1, -20], [2, -1, 10], [0, 0, 22]], 1); for (const z of [-52, 6]) d.cil(F.aluminio, 1.6, 6, [0, 1, z], 'y', 20).cil(F.zinc, 0.8, 3, [0, 5, z], 'y', 14); return d.cil(F.negro, 3.4, 12, [5, -5, -20], 'z', 28).cil(F.fundicionClara, 5, 3.4, [2, -5, -11], 'y', 28).caja(F.zinc, [2, 0.6, 26], [-2, -2.6, -2]).caja(F.zinc, [2, 0.6, 40], [-2.6, -3.6, -28]); }
export function sfCableado(pts, ramales = []) { const d = new Moto().tubo(F.negroMate, pts, 0.8, pts.length * 14, 8); for (const r of ramales) { d.tubo(F.negroMate, r, 0.4, r.length * 10, 6); d.suave(F.blanco, [1.8, 1.4, 1.8], r.at(-1), 0.3); } for (const p of pts.slice(1, -1)) d.aro(F.hule, 0.95, 0.2, p, 'x', 14); return d; }
