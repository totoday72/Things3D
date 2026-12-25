// Carroceria de los buses Blue Bird: arcos, laminas, ventanas, puertas, techo, frente, parte trasera y defensas.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { tinta } from './../pintura.js';
import { contorno, circulo, hueco, conHuecos, rect, polar } from './../moto/forma.js';
import { B, BUS, W, ALFEIZAR, DINTEL, ALERO, PISO, RL, Q, Moto, par, lados, redonda, suave, pared, costado, techo, techoZY, techoY, punta, qZ, enPunta, cristal, capa, enCapa, inicioCapa,
  COFRE, cofreY, cofreW, ruedaW } from './medidas.js';

const TAU = Math.PI * 2, C = B.pintura, A = [0, 150, 0];
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const vuelta = (n, f) => Array.from({ length: n }, (_, i) => f(i / n * TAU, i));
const camino = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(8).reverse());
const caja4 = (a, b, c, d) => [[a, c], [b, c], [b, d], [a, d]];
export const marcoPlano = (pts, g, r = 3) => { const s = contorno(pts, r), n = pts.length, cx = pts.reduce((t, p) => t + p[0], 0) / n, cy = pts.reduce((t, p) => t + p[1], 0) / n;
  s.holes.push(camino(pts.map(([x, y]) => [x - Math.sign(x - cx) * g, y - Math.sign(y - cy) * g]), Math.max(0.4, r - g * 0.5))); return s; };
const remaches = (d, m, pts, e = 'z') => { for (const p of pts) d.cil(m, 0.55, 0.3, p, e, 8); };
export const rotulo = (clave, t, w, h, { fondo = null, color = '#141517', tam = 0.72, nombre = null } = {}) => impreso(`bb-${clave}`, 512, Math.round(512 * h / w), (c, a, b) => {
  const tono = nombre ? tinta(nombre, color) : color; if (fondo) { c.fillStyle = fondo; c.fillRect(0, 0, a, b); } if (!tono) return;
  c.save(); c.font = `900 ${b * tam}px Arial, sans-serif`; const k = Math.min(1, a * 0.95 / c.measureText(t).width); c.translate(a / 2, b * 0.53); c.scale(k, 1); texto(c, t, 0, 0, b * tam, tono, { peso: 900, alinear: 'center' }); c.restore();
}, { transparent: !fondo, repintable: !!nombre, side: THREE.DoubleSide });

// ---------- Estructura del piso y de la jaula ----------
export function bbTravesano(ancho = 236) { const d = new Moto(); return d.caja(B.chasis, [0.5, 8, ancho], [-2.4, 0, 0]).caja(B.chasis, [5, 0.5, ancho], [0, 3.8, 0]).caja(B.chasis, [5, 0.5, ancho], [0, -3.8, 0]); }
export function bbPlancha(largo) { // lamina del piso con pliegues
  const d = new Moto(); d.caja(B.galvanizado, [largo - 0.4, 0.4, 240], [0, 0, 0]); for (let z = -108; z <= 108; z += 18) d.caja(B.galvanizado, [largo - 0.8, 0.8, 1.6], [0, -0.5, z]); return d; }
const recorrido = (b, d) => { const p = []; for (let y = PISO; y < ALERO; y += 12) p.push([-(pared(y) - d), y]); for (let i = 0; i <= 28; i++) { const [z, y] = techoZY(b, -150 + i * 300 / 28, d); p.push([z, y]); } for (let y = PISO; y < ALERO; y += 12) p.splice(p.length - (y - PISO) / 12, 0, [pared(y) - d, y]); return p; };
export function bbArco(b) { // una sola pieza de acero, de piso a piso
  const d = new Moto(), a = recorrido(b, 0.8), c = recorrido(b, 4.4); d.piel(B.imprimado, a.map(([z, y], i) => [[-3, y, z], [-3, c[i][1], c[i][0]], [3, c[i][1], c[i][0]], [3, y, z]]));
  lados((s) => d.suave(B.imprimado, [9, 1, 8], [0, PISO + 0.6, s * (W - 6)], 0.3)); return d; }
export const bbLarguero = par((b, y, h, g) => { const { x0, paso, n } = BUS[b], l = paso * n; return new Moto().caja(B.imprimado, [l, h, g], [x0 - l / 2, y, pared(y) - 2.6]); });

// ---------- Laminas del costado ----------
const paso = (x, b, r = 63) => { let y = 0; for (const e of [BUS[b].eje, -BUS[b].eje]) { const k = r * r - (x - e) ** 2; if (k > 0) y = Math.max(y, RL + Math.sqrt(k)); } return y; };
const rango = (b, i, k = 1) => { const { x0, paso: p } = BUS[b]; return [x0 - (i + k) * p + 0.2, x0 - i * p - 0.2]; };
const lamina = (d, m, f, map, o = {}) => d.lamina(m, f, map, { paso: 14, canto: 0.6, dentro: A, ...o });
const PUERTA_LATERAL = [-468, -397];       // puerta de emergencia del All American, lado derecho
export const bbPanelBajo = par((b, i, xa, xb) => { // falda, con el paso de rueda recortado
  const [x0, x1] = xa === undefined ? rango(b, i) : [xa, xb], y0 = BUS[b].falda, abajo = tira(24, (t) => { const x = x0 + (x1 - x0) * t; return [x, Math.max(y0, Math.min(117, paso(x, b)))]; });
  const s = new THREE.Shape([...abajo, [x1, 118], [x0, 118]].map((p) => new THREE.Vector2(...p))), d = new Moto(); lamina(d, C, s, costado(), { canto: 0.4 });
  remaches(d, C, tira(8, (t) => [x0 + 4 + (x1 - x0 - 8) * t, 114, W])); return d; });
export const bbPanelAlto = par((b, i, xa, xb) => { const [x0, x1] = xa === undefined ? rango(b, i) : [xa, xb], d = new Moto(); lamina(d, C, contorno(caja4(x0, x1, 118.4, ALFEIZAR - 4), 0.2), costado()); remaches(d, C, tira(8, (t) => [x0 + 4 + (x1 - x0 - 8) * t, 169, W])); return d; });
const VENT = (b) => [-(BUS[b].paso - 9) / 2, (BUS[b].paso - 9) / 2, ALFEIZAR + 1, DINTEL];
export const bbMarcoLateral = par((b, ciega) => { // lamina con el hueco de la ventana y los postes
  const p = BUS[b].paso / 2 - 0.2, f = contorno(caja4(-p, p, ALFEIZAR - 3.6, ALERO + 1), 0.2); if (!ciega) f.holes.push(camino(caja4(...VENT(b)), 4)); const d = new Moto(); return lamina(d, C, f, costado()); });
export const bbVentana = par((b, parte, cual) => { // 0: marco de aluminio; 1: vidrio de abajo; 2: vidrio que baja; 3: seguros
  const d = new Moto(), [x0, x1, y0, y1] = VENT(b), m = (y0 + y1) / 2, z = (k) => (x, y) => [x, y, pared(y) - k];
  if (!parte) { lamina(d, cual ? B.negroMate : B.plata, marcoPlano(caja4(x0 - 0.8, x1 + 0.8, y0 - 0.8, y1 + 0.8), 2.4, 4.4), z(-0.5), { canto: 2.6 }); return d.caja(cual ? B.negroMate : B.plata, [x1 - x0 - 2, 1.8, 1.6], [0, m, pared(m) - 1.4]); }
  if (parte === 3) { for (const s of [-1, 1]) d.suave(B.negroMate, [5, 2, 1.6], [s * (x1 - 9), y1 - 6, pared(y1) - 3.4], 0.4).suave(B.acero, [2, 1, 1], [s * (x1 - 5), y1 - 6, pared(y1) - 3.4], 0.2); return d; }
  const [a, e] = parte === 1 ? [y0 + 1.4, m] : [m, y1 - 1.4]; lamina(d, B.vidrioOsc, contorno(caja4(x0 + 1.4, x1 - 1.4, a, e), 2.4), z(parte === 1 ? 0.8 : 1.8), { canto: 0.3 });
  return d.caja(cual ? B.negroMate : B.plata, [x1 - x0 - 3, 1.4, 0.9], [0, parte === 1 ? a + 0.4 : a + 0.6, pared(a) - (parte === 1 ? 0.8 : 1.8)]); });
export const bbVidrioCiego = par((b) => { const [x0, x1, y0, y1] = VENT(b), d = new Moto(); lamina(d, B.vidrioOsc, contorno(caja4(x0 + 1, x1 - 1, y0 + 1, y1 - 1), 8), (x, y) => [x, y, pared(y) + 0.6], { canto: 0.4 }); return lamina(d, B.hule, marcoPlano(caja4(x0, x1, y0, y1), 1.6, 8), (x, y) => [x, y, pared(y) + 0.9], { canto: 0.8 }); });
export const bbVisera = par((b) => { const w = BUS[b].paso - 6, d = new Moto(); return d.piel(B.cromoDoble, tira(8, (t) => { const y = DINTEL + 4 - 12 * t, z = pared(y) + 0.3 + 5.4 * Math.sin(t * 1.7); return [[-w / 2, y, z], [w / 2, y, z], [w / 2, y - 0.2, z - 0.3], [-w / 2, y - 0.2, z - 0.3]]; })); });
export const bbRielRoce = par((b, y, h, xs) => { // riel de roce con dos nervios. xs: tramos [desde, hasta]
  const d = new Moto(); for (const [a, c] of xs) { const l = c - a; if (l < 2) continue; d.piel(B.franja, [a, c].map((x) => [[0, -0.5], [1.7, -0.42], [1.7, -0.2], [1, -0.1], [1, 0.1], [1.7, 0.2], [1.7, 0.42], [0, 0.5]].map(([z, k]) => [x, y + k * h, pared(y) + z]))); } return d; });
export const bbArcoRueda = par((x) => { const d = new Moto(), p = tira(40, (t) => polar(1, Math.PI * t)); d.piel(B.franja, p.map(([c, s]) => [[62, 0], [70, 0], [70, 1.4], [62, 2.6]].map(([r, z]) => [x + c * r, Math.max(52, RL + s * r), W + z]))); return d; });
export const bbCasaRueda = par((x) => { const d = new Moto(), p = tira(30, (t) => polar(1, Math.PI * (0.02 + 0.96 * t))); return d.piel(B.chasis, p.map(([c, s]) => [[62.4, 46], [62.4, 120.6], [61.8, 120.6], [61.8, 46]].map(([r, z]) => [x + c * r, Math.min(PISO + 14, RL + s * r), z])), { tapas: false }).extr(B.chasis, contorno([...p.map(([c, s]) => [x + c * 62, Math.min(PISO + 14, RL + s * 62)])], 0.1), 45.4, 46); });
export const bbGoteron = par((b) => { const { x0, paso: p, n } = BUS[b], a = x0 - p * n, c = x0 + (b === 'C' ? 100 : 90); return new Moto().piel(C, [a, c].map((x) => [[0, 0.8], [2.4, 0], [2.4, 1.6], [2, 1.6], [2, 0.6], [0, 1.6]].map(([z, y]) => [x, ALERO + 1 + y, pared(ALERO) + z]))); });

// ---------- Techo ----------
export function bbTecho(b, x0, x1, capaDe = 0) { // 0: lamina exterior; 1: aislante; 2: forro interior
  const d = new Moto(), m = [B.techo, B.lana, B.interior][capaDe], q = capaDe === 2 ? 150 : 149, prof = [0, 2.4, 5][capaDe];
  lamina(d, m, contorno(caja4(x0 + 0.1, x1 - 0.1, -q, q), 0.1), techo(b, prof), { paso: 13, canto: capaDe === 1 ? 1.6 : 0.4 });
  if (!capaDe) for (const x of [x0 + 2]) remaches(d, m, tira(16, (t) => { const [z, y] = techoZY(b, -120 + 240 * t); return [x, y, z]; }), 'y');
  if (capaDe === 2) for (const q0 of [-104, 104]) { const [z, y] = techoZY(b, q0, 5.4); d.caja(B.interior, [x1 - x0 - 1, 0.5, 5], [(x0 + x1) / 2, y, z]); } return d; }
const ave = (clave) => impreso(`bb-ave-${clave}`, 512, 160, (c, w, h) => { const t = tinta('bbAve', '#141517'); if (!t) return; c.fillStyle = t; // golondrina estilizada
  c.beginPath(); c.moveTo(506, 34); c.lineTo(430, 46); c.quadraticCurveTo(360, 20, 270, 26); c.lineTo(60, 8); c.quadraticCurveTo(180, 40, 230, 66); c.lineTo(6, 70); c.quadraticCurveTo(120, 100, 260, 92); c.lineTo(180, 150); c.quadraticCurveTo(330, 130, 400, 78); c.lineTo(440, 60); c.closePath(); c.fill(); }, { transparent: true, repintable: true, side: THREE.DoubleSide });
export const bbFranjaTecho = par((b) => { // franja que se adelgaza hacia el frente
  const { x0, paso: p, n } = BUS[b], xa = x0 - n * p - 20, xb = x0 - 8, d = new Moto(), f = (x, q) => { const r = techo(b, -0.25)(x, q); return r; };
  return d.lamina(B.franja, contorno([[xa, 124], [xb - 60, 124], [xb, 131], [xb, 133], [xa, 135]], 1), f, { paso: 12, canto: 0.2, dentro: A }); });
export const bbAve = par((b) => { const d = new Moto(), x = BUS[b].x0 + 44; return d.lamina(ave('der'), contorno(caja4(x - 26, x + 26, 116, 135), 0.1), techo(b, -0.35), { paso: 8, canto: 0, dentro: A }); });
export function bbEscotilla(parte) { const d = new Moto(); // 0: marco; 1: tapa; 2: manija y sello
  if (!parte) { const s = marcoPlano(caja4(-33, 33, -33, 33), 4, 5); return d.placa(B.negroMate, s, 0, 5, 0.4); }
  if (parte === 1) return d.piel(B.blanco, [[33, 0], [34, 1], [33, 3], [26, 5.6], [10, 6.6], [0.5, 6.8]].map(([r, y]) => contorno(caja4(-r, r, -r, r), Math.min(6, r * 0.4)).getPoints(5).map((p) => [p.x, y, p.y])));
  return d.suave(B.rojo, [26, 2, 3], [0, -4, 0], 0.8).cil(B.negroMate, 1.4, 5, [-10, -1.6, 0]).cil(B.negroMate, 1.4, 5, [10, -1.6, 0]).placa(B.hule, marcoPlano(caja4(-32, 32, -32, 32), 1.4, 5), -0.8, 0); }
const LUCES = { C: { z: [100, 80], y: 264 }, R: { z: [101, 79], y: 267 } };
export function bbCapa(cual) { // extremo redondeado del techo
  const d = new Moto(), b = cual[0]; lamina(d, B.techo, contorno(caja4(-149.6, 149.6, 0, 60), 0.1), (q, v) => capa(cual)(q, v), { paso: 5, canto: 0.6, dentro: [BUS[b][cual[1] === 'F' ? 'frente' : 'atras'] * 0.6, 150, 0] });
  if (b === 'R') lados((s) => lamina(d, B.negroBrillante, contorno([[s * 60, 30], [s * 66, 59.8], [s * 149, 59.8], [s * 149, 24], [s * 100, 26]], 0.6), (q, v) => capa(cual, -0.7)(q, v), { paso: 5, canto: 0.1, dentro: [0, 150, 0] }));
  return d; }
export function bbForroCapa(cual) { // forro claro por dentro de la capa
  const d = new Moto(); return lamina(d, B.interior, contorno(caja4(-150, 150, 0, 58), 0.1), (q, v) => capa(cual, 4)(q, v), { paso: 8, canto: 0.4, dentro: [BUS[cual[0]][cual[1] === 'F' ? 'frente' : 'atras'] * 0.6, 150, 0] }); }
export function bbLetrero(cual) { // SCHOOL BUS, sobre la capa
  const d = new Moto(), s = cual[1] === 'F' ? 1 : -1, w = 58, y0 = 256, y1 = cual[0] === 'R' ? 284 : 280, f = (z, y) => { const p = enCapa(cual, z, y); return [p[0] + s * 0.6, y, z]; };
  lamina(d, rotulo(`escolar-${s}`, 'SCHOOL BUS', 116, 28, { nombre: 'bbRotulo', tam: 0.86 }), contorno([[-w, y0], [w, y0], [w, y1], [-w, y1]], 0.1), (u, y) => f(-s * u, y), { paso: 7, canto: 0 }); return d; }
export function bbVentanaCapa() { const d = new Moto(), f = (k) => (z, y) => { const p = enCapa('CF', z, y); return [p[0] + k, y, z]; }; lamina(d, B.vidrioOsc, contorno(caja4(-44, 44, 257, 282), 5), f(0.5), { paso: 6 }); return lamina(d, B.negroMate, marcoPlano(caja4(-46, 46, 255, 284), 2.4, 6), f(0.9), { paso: 6 }); }
export const bbViseraCapa = () => { const d = new Moto(); return d.piel(B.techo, tira(30, (t) => { const z = -108 + 216 * t, p = enCapa('CF', z, 262), y = techoY('C', z) - 9, x = enCapa('CF', z, y)[0], l = 17 * (1 - Math.abs(z / 110) ** 4); return [[x - 1, y, z], [x + l, y + 3, z], [x + l, y + 4, z], [x - 1, y + 2.4, z], [Math.min(x - 1, p[0]), y + 1, z]]; })); };
export function bbFocoEscolar(cual, z, color, parte) { // 0: alojamiento negro con visera; 1: lente
  const d = new Moto(), b = cual[0], s = cual[1] === 'F' ? 1 : -1, y = LUCES[b].y, p = enCapa(cual, z, y), r = 8.6, x = Math.max(Math.abs(p[0]), Math.abs(enCapa(cual, z, y - r)[0])) * Math.sign(p[0]);
  return d.en([x, y, z], [0, s * 90, 0], (q) => { if (!parte) { q.torno(B.negroMate, [[r + 1.2, -6], [r + 1.2, 1.6], [r, 1.6], [r, 0], [0, -1]], [0, 0, 0], 'z', 36); q.piel(B.negroMate, tira(16, (t) => { const a = Math.PI * (0.06 + 0.88 * t), l = 9 * Math.sin(a) ** 0.6; return [[r + 1.2, 0], [r + 1.2, l], [r + 0.7, l], [r + 0.7, 0]].map(([k, zz]) => [...polar(k, a), zz + 1]); })); }
    else { q.tornoSuave(B[color], [[r, 0.4], [r * 0.96, 1.8], [r * 0.6, 3.2], [0.1, 3.6]], [0, 0, 0], 'z', 36); for (const k of [0.3, 0.55, 0.8]) q.aro(B[color], r * k, 0.16, [0, 0, 3.4 - k * k * 1.6], 'z', 30); } }); }
export const bbLuzAltura = (cual, z, color) => { const s = cual[1] === 'F' ? 1 : -1, y = techoY(cual[0], z) - 5, p = enCapa(cual, z, y); return new Moto().en([p[0], y, z], [0, 0, s * -58], (d) => d.suave(B.negroMate, [4.4, 1.2, 10], [0, 0, 0], 0.4).suave(B[color], [3.2, 1.8, 7.6], [0, 1, 0], 0.8)); };

// ---------- Frente del Conventional ----------
export const bbPosteC = par(() => { // costado de la cabina, entre la puerta y el cofre
  const d = new Moto(); lamina(d, C, contorno([[262, 56], [287, 56], [289.6, 168], [262, 168]], 0.6), costado()); const f = contorno([[262, 168.4], [289, 168.4], [274, 249], [262, 249]], 0.6); f.holes.push(camino([[266, 173], [284, 173], [271.6, 239], [266, 239]], 2.4)); return lamina(d, C, f, costado()); });
export const bbVidrioPosteC = par(() => { const d = new Moto(), p = [[265.4, 172.4], [284.8, 172.4], [272, 239.6], [265.4, 239.6]]; lamina(d, B.vidrioOsc, contorno(p, 2.4), costado(0.6), { canto: 0.4 }); return lamina(d, B.hule, marcoPlano(p, 1.2, 2.6), costado(-0.3), { canto: 0.8 }); });
export const bbVentanaChofer = par((b, parte) => { // ventana corrediza del conductor. 0: panel; 1: marco; 2 y 3: vidrios
  const [x0, x1] = BUS[b].puerta, d = new Moto(), v = caja4(x0 + 6, x1 - 5, 164, DINTEL);
  if (!parte) { const f = contorno(caja4(x0 - 4 + 2, x1 + (b === 'R' ? 1.2 : 0), BUS[b].falda + 2, ALERO + 1), 0.4); f.holes.push(camino(v, 4)); return lamina(d, C, f, costado()); }
  if (parte === 1) return lamina(d, B.negroMate, marcoPlano(v.map(([x, y]) => [x + Math.sign(x - (x0 + x1) / 2) * 0.8, y + Math.sign(y - 200) * 0.8]), 2.6, 4.4), costado(-0.4), { canto: 2.4 });
  const m = (x0 + x1) / 2; return lamina(d, B.vidrioOsc, contorno(caja4(parte === 2 ? x0 + 7 : m - 2, parte === 2 ? m + 2 : x1 - 6, 165, DINTEL - 1), 2), costado(parte === 2 ? 1 : 1.9), { canto: 0.4 }); });
export function bbCortafuego() { // pared de lamina entre el motor y la cabina
  const d = new Moto(); d.en([0, 0, 0], [0, 90, 0], (q) => { const s = contorno([[-117, 58], [-60, 58], [-60, 88], [60, 88], [60, 58], [117, 58], [117, 168], [-117, 168]], 2); s.holes.push(hueco(4, -42, 140), hueco(3, 60, 120), hueco(3, 74, 110)); q.extr(B.imprimado, s, 280, 281, 0.2); });
  for (const y of [104, 128, 152]) d.caja(B.imprimado, [1.4, 1.6, 200], [279.4, y, 0]); return d.piel(C, tira(20, (t) => { const z = -118 + 236 * t; return [[281, 167, z], [290 - 5 * (z / 118) ** 2, 167.4, z], [290 - 5 * (z / 118) ** 2, 168.4, z], [281, 168.4, z]]; })); }
export function bbMarcoParabrisasC() { const f = contorno(caja4(-117.6, 117.6, 0, 80), 2); lados((s) => f.holes.push(camino(caja4(...(s > 0 ? [2.6, 112] : [-112, -2.6]), 3.6, 76), 5))); const d = new Moto(); return lamina(d, C, f, cristal, { canto: 3, dentro: [0, 200, 0] }); }
export const bbParabrisasC = par((parte) => { const d = new Moto(), f = (k) => (z, v) => { const p = cristal(z, v); return [p[0] + k, p[1], p[2]]; }; if (parte) return lamina(d, B.hule, marcoPlano(caja4(1.8, 112.8, 2.8, 76.8), 2, 5.4), f(0.7), { dentro: [0, 200, 0] }); return lamina(d, B.vidrioA, contorno(caja4(3, 111.6, 4, 75.6), 5), f(-0.4), { canto: 0.4, dentro: [0, 200, 0] }); });
const mezcla = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
export function bbCofre() { // cofre y guardafangos de fibra de vidrio en una sola pieza
  const d = new Moto(), { x0, x1 } = COFRE, wa = (x) => cofreW(x), F = 58;
  const alero = (x) => (Math.abs(x - 350.5) < 66 ? Math.max(66, RL + Math.sqrt(Math.max(0, 66 ** 2 - (x - 350.5) ** 2))) : 66);
  const corte = (x) => { const y = cofreY(x), w = wa(x), r = ruedaW(x), h = 141 - 6 * suave((x - 340) / 74); const p = [[0, y + 1.6], [w * 0.3, y + 1.5], [w * 0.44, y + 1], [w * 0.52, y - 0.6], [w * 0.8, y - 1.6], [w * 0.93, y - 3], [w, y - 7], [w + 1, y - 14], [w + 3, h + 6], [w + 9, h + 1.4], [w + 18, h], [r - 10, h - 1.6], [r - 3, h - 5], [r, h - 12], [r + 0.4, h - 22]], b = Math.min(h - 23, alero(x)); for (let i = 1; i <= 5; i++) p.push([r + 0.4, h - 22 + (b - h + 22) * i / 5]); return p; };
  for (const g of [0, -1]) d.piel(g ? B.imprimado : C, tira(46, (t) => { const x = x0 + (x1 - x0) * t, c = corte(x).map(([z, y]) => [x, y + g, z * (1 + g * 0.008)]); return [...c.slice(1).reverse().map(([a, y, z]) => [a, y, -z]), ...c]; }), { tapas: false, cerrada: false });
  // Cara delantera: une el borde del cofre con la parrilla y los faros.
  const c = corte(x1), cara = contorno([...c.map(([z, y]) => [z, y]), [ruedaW(x1), 80], [-ruedaW(x1), 80], ...c.slice(1).reverse().map(([z, y]) => [-z, y])], 0.4); cara.holes.push(camino([[-59, 88], [59, 88], [57, 150], [-57, 150]], 3)); lados((s) => cara.holes.push(camino(caja4(s * 85 - 14.4, s * 85 + 14.4, 95.6, 120.4), 3)));
  lamina(d, C, cara, (z, y) => [x1 + 1.6 - 4 * (Math.abs(z) / 116) ** 3, y, z], { paso: 8, canto: 2, dentro: [300, 120, 0] });
  lados((s) => d.piel(C, tira(24, (t) => { const a = Math.PI * (0.04 + 0.9 * t), k = (r) => [350.5 + Math.cos(a) * r, RL + Math.sin(a) * r]; return [[64.4, 0], [66.4, 0], [66.4, 3], [64.4, 3.4]].map(([r, z]) => { const [x, y] = k(r); return [x, Math.max(66, y), s * (ruedaW(x) + z - 1)]; }); })));
  return Object.assign(d, { cajas: [[349, 168, 0, 130, 10, 140]] }); }
export function bbParrilla() { // marco cromado con barras horizontales y division central
  const d = new Moto(), x = COFRE.x1 + 1; d.en([0, 0, 0], [0, 90, 0], (q) => q.extr(B.cromoDoble, marcoPlano([[-58, 89], [58, 89], [56, 149], [-56, 149]], 5, 3), x - 1.4, x + 2, 0.6));
  for (let i = 0; i < 5; i++) d.suave(B.cromo, [2.4, 3.4, 106], [x + 0.4, 99 + i * 10, 0], 0.7); d.suave(B.cromo, [3, 52, 5], [x + 0.7, 119, 0], 0.8); lados((s) => d.suave(B.cromo, [2.6, 52, 9], [x + 0.6, 119, s * 47], 0.8)); return d.caja(B.negroMate, [0.6, 54, 104], [x - 2, 119, 0]); }
export const bbEmblema = (t, w, h, color) => { const d = new Moto(); return d.extr(B.negroBrillante, rect(w, h, h * 0.2), -0.3, 0.1, 0.1).geo(rotulo(`emb-${t}`, t, w, h, { color }), new THREE.PlaneGeometry(w * 0.94, h * 0.9), [0, 0, 0.14]); };
export const bbFaroC = par((parte) => { const d = new Moto(), x = COFRE.x1 + 1, y = 108, z = 85; // 0: bisel; 1: faro sellado rectangular
  return d.en([x, y, z], [0, 90, 0], (q) => { if (!parte) return q.extr(B.cromoDoble, marcoPlano(caja4(-15, 15, -12.8, 12.8), 4.6, 3), -0.6, 2, 0.6); q.piel(B.reflector, [[10.2, 0], [9.4, -3], [5, -7], [1.6, -8.4]].map(([k, zz]) => contorno(caja4(-k, k, -k * 0.76, k * 0.76), k * 0.2).getPoints(5).map((p) => [p.x, p.y, zz]))).extr(B.lente, rect(20.8, 16, 1.6), 0, 1.4, 0.5).cil(B.blanco, 1.7, 3, [0, 0, -4], 'z', 20); for (let i = -4; i <= 4; i++) q.caja(B.lente, [0.24, 15, 0.3], [i * 2.2, 0, 1.4]); }); });
export function bbForroCofre() { const d = new Moto(); return d.piel(B.aislante, tira(14, (t) => { const x = 292 + 106 * t, w = cofreW(x) * 0.8; return tira(10, (u) => { const z = -w + 2 * w * u; return [x, cofreY(x) - 3.4 - 2 * (z / w) ** 4, z]; }); }), { cerrada: false, tapas: false }); }
export const bbDefensaC = (parte) => { const d = new Moto(), x = 426; // 0: defensa cromada; 1: soporte
  if (parte) { lados((s) => d.suave(B.chasis, [16, 12, 1.6], [x - 14, 66, s * 43], 0.3).suave(B.chasis, [1.6, 20, 18], [x - 6, 62, s * 43], 0.3)); return d; }
  const f = contorno(caja4(-119, 119, 44, 80), 3); lados((s) => f.holes.push(hueco(3.4, s * 62, 52))); return lamina(d, B.cromoDoble, f, (z, y) => [x - 9 * (Math.abs(z) / 119) ** 4 - 2.4 * ((y - 62) / 18) ** 4, y, z], { paso: 7, canto: 5, dentro: [300, 62, 0] }); };
export const bbGancho = () => new Moto().tubo(B.negroBrillante, [[-6, 0, 0], [0, 0, 0], [6, 0.4, 0], [8, 4, 0], [5, 6.6, 0], [1.4, 5, 0]], 1.3, 40, 14).suave(B.negroBrillante, [7, 5, 3.4], [-6, 0, 0], 0.6);

// ---------- Puerta de pasajeros ----------
const hojas = (b) => { const [a, c] = BUS[b].puerta, m = (a + c) / 2; return { 0: [m + 0.8, c - 1.4], 1: [a + 1.4, m - 0.8] }; };
const cortesHoja = ([x0, x1]) => [caja4(x0 + 4.6, x1 - 4.6, 73, 132), caja4(x0 + 4.6, x1 - 4.6, 140, 228)];
export const bbMarcoPuerta = par((b) => { const [a, c] = BUS[b].puerta, d = new Moto(), m = b === 'R' ? B.negroMate : C; d.piel(m, [[a, 40], [a, 239], [c, 239], [c, 40]].map(([x, y], i) => { const k = (x === a ? 1 : -1) * 3, v = i === 1 || i === 2 ? -3 : 0; return [[x, y, pared(y) + 0.4], [x + k, y + v, pared(y) + 0.4], [x + k, y + v, pared(y) - 5], [x, y, pared(y) - 5]]; })); // y el dintel
  return lamina(d, C, contorno(caja4(a - 1.8, c + (b === 'R' ? 1.2 : 0), 240, ALERO + 1), 0.3), costado()); });
export const bbHoja = par((b, cual, parte) => { // 0: hoja; 1: vidrio de abajo; 2: vidrio de arriba; 3: sello de hule
  const r = hojas(b)[cual], c = cortesHoja(r), d = new Moto(); if (parte === 1 || parte === 2) { const p = c[parte - 1]; lamina(d, B.vidrioA, contorno(p, 3), costado(1.6), { canto: 0.4 }); return lamina(d, B.hule, marcoPlano(p, 1.2, 3), costado(-0.2), { canto: 0.6 }); }
  if (parte === 3) { const x = cual ? r[1] : r[0]; return d.suave(B.hule, [1.6, 196, 3.4], [x + (cual ? 0.6 : -0.6), 138, W - 1.6], 0.6); }
  const f = contorno(caja4(r[0], r[1], 41, 236), 2); c.forEach((p) => f.holes.push(camino(p, 3))); return lamina(d, b === 'R' ? B.negroMate : C, f, costado(0.2), { canto: 3 }); });
export const bbBrazoPuerta = par((b) => { const { 0: p, 1: q } = hojas(b), d = new Moto(); for (const [x, s] of [[(p[0] + p[1]) / 2, 1], [(q[0] + q[1]) / 2, -1]]) d.tubo(B.acero, [[x, 233, W - 5], [x - s * 10, 236, W - 14], [x - s * 4, 238, W - 22]], 1, 24, 12); return d.suave(B.negroMate, [34, 9, 12], [(p[0] + q[1]) / 2, 240, W - 24], 1.4).cil(B.acero, 3.4, 20, [(p[0] + q[1]) / 2, 240, W - 33], 'x', 24); });
export const bbEscalon = par((b, i, parte) => { // caja de gradas: tres pisadas y tres contrahuellas
  const [a, c] = BUS[b].puerta, l = c - a - 7, x = (a + c) / 2, y = [42, 62.6, 83.4][i], z1 = W - 5 - i * 27, z0 = z1 - 27, d = new Moto(); if (parte) { d.suave(B.piso, [l - 2, 0.7, 26], [x, y + 0.8, (z0 + z1) / 2], 0.2).suave(B.blanco, [l - 2, 0.9, 3], [x, y + 0.9, z1 - 1.6], 0.2); for (let k = 0; k < 7; k++) d.caja(B.piso, [l - 6, 0.4, 0.8], [x, y + 1.3, z0 + 4 + k * 2.6]); return d; }
  d.caja(B.galvanizado, [l, 0.4, 27], [x, y, (z0 + z1) / 2]).caja(B.galvanizado, [l, 20.6, 0.4], [x, y + 10.3, z0]); for (const s of [-1, 1]) d.caja(B.galvanizado, [0.4, 62 - i * 20, 27], [x + s * l / 2, y + 31 - i * 10, (z0 + z1) / 2]); return d; });

// ---------- Parte trasera del Conventional ----------
const PT = { z: 47, y0: 78, y1: 241 };          // puerta de emergencia
export const bbTraseraC = par((parte) => { // 0: lamina con hueco de ventana; 1: vidrio; 2: empaque; 3: placa pulida
  const d = new Moto(), q = (z) => qZ('CT', z), f = punta('CT'), v = [[q(56), 185], [q(108), 185], [q(108), 238], [q(56), 238]];
  if (!parte) { const s = contorno([[q(PT.z + 1), 74], [Q + 21, 74], [Q + 21, ALERO + 1], [q(PT.z + 1), ALERO + 1]], 0.4); s.holes.push(camino(v, 5)); return lamina(d, C, s, f, { paso: 8 }); }
  if (parte === 3) return lamina(d, B.cromoDoble, contorno([[q(PT.z + 2), 79], [q(112), 79], [q(112), 122], [q(PT.z + 2), 122]], 0.6), punta('CT', -0.4), { paso: 8, canto: 0.3 });
  return parte === 1 ? lamina(d, B.vidrioOsc, contorno(v, 5), punta('CT', 0.5), { paso: 8, canto: 0.4 }) : lamina(d, B.hule, marcoPlano(v, 1.8, 5), punta('CT', -0.4), { paso: 8, canto: 0.8 }); });
const vidriosPT = [caja4(-38, 38, 183, 233), caja4(-38, 38, 104, 142)];
export function bbPuertaTrasera(parte) { // 0: hoja; 1: vidrio alto; 2: vidrio bajo; 3: sello; 4: manija y barra
  const d = new Moto(), g = (k) => (z, y) => { const p = enPunta('CT', z, y); return [p[0] - k, y, z]; }; if (parte === 1 || parte === 2) { const v = vidriosPT[parte - 1]; lamina(d, B.vidrioOsc, contorno(v, 5), g(-0.4), { canto: 0.4 }); return lamina(d, B.hule, marcoPlano(v, 1.8, 5), g(0.5), { canto: 0.8 }); }
  if (parte === 3) return lamina(d, B.hule, marcoPlano(caja4(-PT.z - 0.6, PT.z + 0.6, PT.y0 - 0.6, PT.y1 + 0.6), 1.6, 2), g(-1), { canto: 1.2 });
  if (parte === 4) return d.suave(B.negroMate, [2.4, 4, 15], [-739, 166, -34], 0.8).suave(B.negroMate, [2, 1.6, 15], [-741.6, 166, -34], 0.6).suave(B.rojo, [2, 3, 30], [-731, 164, -26], 0.8).cil(B.acero, 0.9, 130, [-732.4, 160, -42], 'y', 12);
  const f = contorno(caja4(-PT.z, PT.z, PT.y0, PT.y1), 1.6); vidriosPT.forEach((v) => f.holes.push(camino(v, 5))); lamina(d, C, f, g(0.4), { canto: 3 }); return d.geo(rotulo('emergencia', 'EMERGENCY DOOR', 60, 7), new THREE.PlaneGeometry(56, 6.6), [-738.2, 174, 0], [0, -90, 0]); }
export const bbDinteltrasero = () => { const d = new Moto(); return lamina(d, C, contorno(caja4(-PT.z - 1, PT.z + 1, PT.y1 + 1, ALERO + 1), 0.2), (z, y) => enPunta('CT', z, y)); };
export function bbDefensaT(b) { // viga envolvente negra
  const d = new Moto(), x = BUS[b].atras - 3, y0 = b === 'C' ? 50 : 46, y1 = b === 'C' ? 77 : 74, p = tira(40, (t) => { const u = -1 + 2 * t, a = Math.abs(u), k = Math.max(0, (a - 0.8) / 0.2); return [x - 10 + 46 * k ** 2.4, u < 0 ? -1 : 1, Math.min(1, a / 0.86) * 124]; });
  d.piel(B.franja, p.map(([px, s, z]) => { const n = Math.max(0, (z - 110) / 14); return [[0, y0], [-0.4, y0 + 3], [1.6, (y0 + y1) / 2 - 2], [1.6, (y0 + y1) / 2 + 2], [-0.4, y1 - 3], [0, y1], [5, y1], [5, y0]].map(([k, y]) => [px + k * (1 - n), y, s * (z - k * n * 0.6)]); }));
  lados((s) => d.suave(B.chasis, [18, 10, 1.4], [x + 6, (y0 + y1) / 2, s * 43], 0.3)); return d.geo(rotulo('trasero', 'BLUE BIRD', 40, 6, { color: '#e3c22a' }), new THREE.PlaneGeometry(40, 6), [x - 10.6, y1 - 5, 0], [0, -90, 0]); }
export const bbLodera = (x, alto, s) => { const d = new Moto(); return d.suave(B.hule, [0.9, alto, 60], [x, 60 - alto / 2 + 8, s * 88], 0.2).geo(rotulo('lodera', 'Blue Bird', 56, 17, { fondo: '#f4f4f2' }), new THREE.PlaneGeometry(56, 17), [x - 0.6, 60 - alto + 18, s * 88], [0, -90, 0]).caja(B.acero, [1.6, 3, 60], [x, 67, s * 88]); };

// ---------- Frente y parte trasera del All American ----------
const PB = [[0, 146], [30, 147.4], [70, 152], [104, 158], [Q + 8, 166], [Q + 8, 240], [0, 240]];      // medio parabrisas: q, y
const espejoP = (p) => p.map(([a, y]) => [-a, y]).reverse();
const RQ = (z) => qZ('RF', z);
const TOMA = [[-47, 92], [47, 92], [45, 136], [-45, 136]];
const FAROS_R = [[72, 79], [92, 84]];
export function bbMascaraR() { // frente con el hueco de la toma y de los faros
  const d = new Moto(), izq = PB.slice(0, 5), f = contorno([[-Q - 13.6, 48], [Q + 13.6, 48], [Q + 13.6, 166], ...[...izq].reverse().map(([a, y]) => [a, y - 2.4]), ...espejoP(izq).reverse().slice(1).map(([a, y]) => [a, y - 2.4]), [-Q - 13.6, 166]], 0.4);
  f.holes.push(camino(TOMA.map(([z, y]) => [RQ(z), y]), 3)); lados((s) => FAROS_R.forEach(([z, y]) => f.holes.push(camino(vuelta(28, (a) => [RQ(s * z + Math.cos(a) * 8.4), y + Math.sin(a) * 8.4]), 0.1)))); return lamina(d, C, f, punta('RF'), { paso: 7 }); }
export function bbTomaR() { const d = new Moto(); for (let i = 0; i < 8; i++) { const y = 95.4 + i * 5.3; lamina(d, C, contorno([[-RQ(45), y], [RQ(45), y], [RQ(45), y + 3.4], [-RQ(45), y + 3.4]], 0.8), punta('RF', -0.4), { paso: 8, canto: 2.4 }); } return lamina(d, B.negroMate, contorno([[-RQ(46), 93], [RQ(46), 93], [RQ(44), 135], [-RQ(44), 135]], 2), punta('RF', 2.6), { paso: 10 }); }
export const bbParabrisasR = par((parte) => { const d = new Moto(), p = [[0.8, 147], ...PB.slice(1, 4).map(([a, y]) => [a, y + 0.6]), [Q + 6, 167], [Q + 6, 239], [0.8, 239]]; if (parte) return lamina(d, B.hule, marcoPlanoLibre([[0.2, 145], ...PB.slice(1, 4).map(([a, y]) => [a, y - 1.2]), [Q + 8, 165], [Q + 8, 241], [0.2, 241]], p), punta('RF', -0.5), { paso: 7, canto: 1 }); return lamina(d, B.vidrioA, contorno(p, 1.4), punta('RF', 0.2), { paso: 7, canto: 0.4 }); });
function marcoPlanoLibre(fuera, dentro) { const c = [Q / 2, 195], s = contorno(fuera, 1.6); s.holes.push(camino(dentro.map(([a, y]) => [c[0] + (a - c[0]) * 0.965, c[1] + (y - c[1]) * 0.965]), 1.6)); return s; }
export const bbDintelR = () => { const d = new Moto(); return lamina(d, B.negroBrillante, contorno([[-Q - 13.6, 240], [Q + 13.6, 240], [Q + 13.6, ALERO + 1], [-Q - 13.6, ALERO + 1]], 0.3), punta('RF', -0.1), { paso: 8 }); };
export const bbPosteR = par(() => { const d = new Moto(); return lamina(d, B.negroBrillante, contorno([[Q + 8.4, 166.2], [Q + 13.6, 166.2], [Q + 13.6, 240], [Q + 8.4, 240]], 0.3), punta('RF'), { paso: 8 }); });
export const bbFaroR = par((k, parte) => { const [z, y] = FAROS_R[k], p = enPunta('RF', z, y), g = Math.atan2(enPunta('RF', z - 4, y)[0] - enPunta('RF', z + 4, y)[0], 8) * 180 / Math.PI;
  return new Moto().en([p[0], y, z], [0, 90 - g, 0], (q) => { if (!parte) return q.torno(B.plata, [[8.4, -1], [9.6, 0.4], [9, 1.6], [7.8, 0.8], [7.8, -1]], [0, 0, 0], 'z', 44); if (parte === 1) return q.torno(B.negroMate, [[8.2, -2], [8.2, -8], [5, -11], [0, -11]], [0, 0, 0], 'z', 32); return q.tornoSuave(B.reflector, [[7.6, -0.6], [6.4, -4], [3, -6.6], [0.2, -7]], [0, 0, 0], 'z', 36).tornoSuave(B.lente, [[7.7, -0.4], [7.4, 0.8], [4, 1.5], [0.1, 1.7]], [0, 0, 0], 'z', 36).cil(B.blanco, 1, 4, [0, 0, -4], 'z', 16); }); });
export const bbDefensaR = (parte) => { const d = new Moto(); if (parte) { lados((s) => d.suave(B.chasis, [20, 12, 1.6], [570, 58, s * 43], 0.3)); return d; } const f = contorno([[-Q - 16, 44], [Q + 16, 44], [Q + 16, 73], [-Q - 16, 73]], 2); lamina(d, B.franja, f, punta('RF', -7), { paso: 7, canto: 6 }); return lamina(d, B.amarillo, contorno([[-RQ(70), 60], [RQ(94), 60], [RQ(94), 63.6], [-RQ(70), 63.6]], 0.4), punta('RF', -7.4), { paso: 8, canto: 0.2 }); };
export const bbEsquinaR = par((parte) => { // 0: esquina trasera; 1: rejilla baja; 2: rejilla media; 3: rejilla alta
  const d = new Moto(), x0 = -561, qx = (x) => Q + (-638 - x) * -1, r = [null, [-618, -572, 56, 82], [-630, -570, 87, 139], [-612, -578, 214, 234]][parte];
  if (!parte) { const f = contorno([[qZ('RT', 106), 50], [qx(x0), 50], [qx(x0), ALERO + 1], [qZ('RT', 106), ALERO + 1]], 0.4); for (const [a, c, e, g] of [[-618, -572, 56, 82], [-630, -570, 87, 139], [-612, -578, 214, 234]]) f.holes.push(camino([[qx(a), e], [qx(c), e], [qx(c), g], [qx(a), g]], 1.4)); return lamina(d, C, f, punta('RT'), { paso: 9 }); }
  const [a, c, e, g] = r, xs = (a + c) / 2, l = c - a; d.caja(B.negroMate, [l + 8, g - e + 6, 0.4], [xs, (e + g) / 2, W - 5 - (parte === 3 ? 2 : 0)]); for (let y = e + 1.4; y < g; y += 3) d.caja(B.malla, [l, 1.9, 0.6], [xs, y, pared(y) - 1.2], [40, 0, 0]); return d; });
const VE = caja4(-68, 68, 184, 240), CM = caja4(-103, 103, 78, 178);
export function bbPortonMotor(parte) { // 0: tapa; 1: rejillas; 2: bisagras y cerraduras
  const d = new Moto(), g = (k) => (z, y) => { const p = enPunta('RT', z, y); return [p[0] - k, y, z]; }, rej = [caja4(-36, 36, 160, 168), caja4(-46, 46, 143, 153), caja4(-46, 46, 127, 137), caja4(-46, 46, 111, 121)];
  if (parte === 1) { for (const r of rej) { const [a, , c] = r; for (let y = a[1] + 1; y < c[1]; y += 2.4) d.caja(B.malla, [0.6, 1.7, c[0] - a[0]], [enPunta('RT', 0, y)[0] + 0.8, y, 0], [0, 0, -35]); } return d; }
  if (parte === 2) { lados((s) => { d.suave(B.negroMate, [2, 4, 18], [enPunta('RT', 0, 179)[0] - 1.2, 179, s * 60], 0.6).suave(B.negroMate, [2.4, 5, 9], [enPunta('RT', 0, 84)[0] - 1.4, 84, s * 70], 0.8); }); return d; }
  const f = contorno(CM, 2); rej.forEach((r) => f.holes.push(camino(r, 1.4))); return lamina(d, C, f, g(0.3), { canto: 2.4 }); }
export function bbTraseraR() { const d = new Moto(), z = 106, f = contorno(caja4(-z, z, 74, ALERO + 1), 0.4); f.holes.push(camino(VE, 4), camino(caja4(-99, 99, 82, 174), 3)); return lamina(d, C, f, (a, y) => enPunta('RT', a, y), { paso: 9 }); }
export function bbVentanaEmergencia(parte) { // 0: marco; 1: vidrio; 2: sello; 3: manija
  const d = new Moto(), g = (k) => (z, y) => { const p = enPunta('RT', z, y); return [p[0] - k, y, z]; }; if (parte === 3) return d.suave(B.rojo, [2.4, 2.6, 34], [enPunta('RT', 0, 192)[0] + 5, 192, 0], 0.8); const f = (m, p) => p.map(([z, y]) => [z - Math.sign(z) * m, y + (y > 212 ? -m : m)]);
  if (!parte) return lamina(d, C, marcoPlano(f(0.6, VE), 8, 4), g(0.6), { canto: 2.4 }); return parte === 1 ? lamina(d, B.vidrioOsc, contorno(f(8, VE), 3), g(0.2), { canto: 0.4 }) : lamina(d, B.negroMate, marcoPlano(f(-2, VE), 2.2, 5), g(0.8), { canto: 1.6 }); }

// ---------- Puerta de emergencia lateral del All American ----------
export const bbPuertaLateral = par((parte) => { const [a, c] = PUERTA_LATERAL, d = new Moto(), v = caja4(a + 9, c - 9, 184, 234); // 0: hoja; 1: vidrio; 2: sello; 3: manija
  if (parte === 1) { lamina(d, B.vidrioOsc, contorno(v, 6), costado(0.4), { canto: 0.4 }); return lamina(d, B.hule, marcoPlano(v, 1.8, 6), costado(-0.8), { canto: 0.8 }); } if (parte === 2) return lamina(d, B.hule, marcoPlano(caja4(a - 1, c + 1, 107, 243), 1.8, 2), costado(1.4), { canto: 1.4 });
  if (parte === 3) return d.suave(B.negroMate, [12, 4, 2.4], [a + 12, 172, W + 1.4], 0.8).suave(B.rojo, [26, 2.6, 2], [a + 18, 168, W - 6], 0.8); const f = contorno(caja4(a, c, 108, 242), 1.6); f.holes.push(camino(v, 6)); lamina(d, C, f, costado(-0.6), { canto: 3 });
  for (const y of [170, 146, 128]) d.suave(B.franja, [c - a - 2, 5, 1.6], [(a + c) / 2, y, W + 1.2], 0.4); return d; });
export const bbMarcoEmergencia = par(() => { const [a, c] = PUERTA_LATERAL, [x0, x1] = rango('R', 10), d = new Moto(), f = contorno(caja4(x0, x1, 118.4, ALERO + 1), 0.3); f.holes.push(camino(caja4(a, c, 119, 242.6), 1)); return lamina(d, C, f, costado()); });

// ---------- Espejos y otros ----------
export const bbEspejoPlano = par((b, parte) => { // 0: brazo; 1: cabeza con dos espejos; 2: vidrios
  const d = new Moto(), m = b === 'C' ? B.cromo : B.negroMate, x = b === 'C' ? 304 : 590, z = b === 'C' ? 134 : 131, x0 = b === 'C' ? 284 : 552;
  if (!parte) { for (const y of [168, 243]) d.tubo(m, [[x0, y + (y < 200 ? 6 : 0), pared(y) - 1], [x - 4, y + (y < 200 ? 6 : 0), z - 4], [x, y + (y < 200 ? 12 : -8), z]], 1.2, 30, 12).suave(m, [6, 6, 2], [x0, y + (y < 200 ? 6 : 0), pared(y)], 0.6); return d.cil(m, 1.2, 60, [x, 206, z], 'y', 14); }
  if (parte === 1) { d.suave(m, [5, 34, 19], [x + 1, 219, z], 1.6).suave(m, [5, 20, 19], [x + 1, 190, z], 1.6); if (b === 'C') for (let i = 0; i < 3; i++) d.suave(B.ambarFoco, [1.6, 3, 5], [x + 4, 208 + i * 10, z], 0.6); return d; }
  return d.suave(B.espejoVidrio, [0.4, 31, 16.4], [x - 1.7, 219, z], 0.2).geo(B.espejoVidrio, new THREE.SphereGeometry(40, 20, 12, 0, 0.42, Math.PI / 2 - 0.2, 0.4), [x + 38, 190, z + 8.4], [0, 0, 0]); });
export const bbEspejoCruce = par((b, parte) => { // espejo redondo que muestra el frente del bus
  const d = new Moto(), [x, y, z] = b === 'C' ? [428, 150, 122] : [606, 140, 134], m = b === 'C' ? B.cromo : B.negroMate; if (!parte) return d.tubo(m, b === 'C' ? [[414, 84, 112], [421, 100, 119], [424, 130, 122], [424, 146, 122]] : [[568, 122, 112], [584, 126, 124], [602, 134, 133]], 1, 30, 12);
  return parte === 1 ? d.geo(m, new THREE.SphereGeometry(10.4, 24, 16, 0, TAU, 0, Math.PI / 2), [x, y, z], [0, 0, -90]).torno(m, [[10.4, -0.2], [11, 0], [10.4, 0.4]], [x, y, z], 'x', 36) : d.geo(B.espejoVidrio, new THREE.SphereGeometry(14.2, 28, 10, 0, TAU, 0, 0.8), [x + 9.6, y, z], [0, 0, 90]); });
export const bbPlaca = () => { const d = new Moto(); return d.en([0, 0, 0], [0, -90, 0], (q) => q.extr(B.blanco, rect(30.4, 15.2, 1), 0, 0.2, 0.05).geo(rotulo('placa', 'THINGS3D', 28, 12, { color: '#1d3d77', tam: 0.6 }), new THREE.PlaneGeometry(27, 11), [0, 0, 0.3])); };
export const bbCaballetes = (b) => { const d = new Moto(); for (const x of [250, -230, -480]) lados((s) => { const p = (h, w) => [[x + w, h, s * 43 + w], [x - w, h, s * 43 + w], [x - w, h, s * 43 - w], [x + w, h, s * 43 - w]], y = 70; d.piel(B.amarillo, [p(0, 18), p(y - 12, 6)]).cil(B.acero, 3, 14, [x, y - 7, s * 43], 'y', 18).suave(B.acero, [12, 2, 13], [x, y - 1, s * 43], 0.4); }); return d; };
