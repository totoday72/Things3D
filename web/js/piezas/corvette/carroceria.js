// Carroceria del Corvette 1998: bastidor hidroformado, pisos, paneles, puertas, vidrios, techo y luces.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, hueco, conHuecos, rect } from './../moto/forma.js';
import { C, Moto, par, lados, curva, suave, EJE, RASGO, RASGO_T, LARGO, NACE, NACE_T, SALIDA, ancho, costadoLiso, cofre, cofreY, cajuelaY, bordeZ, bordeY, ladoV, lado, ladoLiso, vidrioZ, ventana, nariz, narizTope, narizV, cola, colaTope, colaV, qZ, qX, ALTO_PB, ALTO_LU, parabrisas, parabrisasW, techo, techoW, luneta, lunetaW, asentar } from './medidas.js';

const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(10).reverse());
const simetrico = (pts) => [...pts, ...[...pts].reverse().map(([a, b]) => [a, -b])];        // refleja la segunda coordenada
const espejoQ = (pts) => [...pts, ...[...pts].reverse().filter(([q]) => Math.abs(q) > 0.01).map(([q, y]) => [-q, y])];
const DEL = [130, 45, 0], TRAS = [-150, 60, 0], CEN = [0, 60, 0], ALTO = [-40, 80, 0];
const fino = (c, n = 40) => new THREE.CatmullRomCurve3(c.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(n).map((v) => v.toArray());
// Tubo de seccion rectangular a lo largo de una ruta [x, y, z, medio ancho, medio alto].
const cajon = (d, m, ruta, n = 60) => d.piel(m, tira(n, (t) => {
  const p = t * (ruta.length - 1), i = Math.min(ruta.length - 2, Math.floor(p)), k = suave(p - i), v = ruta[i].map((a, j) => a + (ruta[i + 1][j] - a) * k), [x, y, z, w, h] = v;
  return [[x, y - h, z - w * 0.8], [x, y - h, z + w * 0.8], [x, y - h * 0.8, z + w], [x, y + h * 0.8, z + w], [x, y + h, z + w * 0.8], [x, y + h, z - w * 0.8], [x, y + h * 0.8, z - w], [x, y - h * 0.8, z - w]];
}));

// ---------- Bastidor ----------
export const cvRiel = par(() => {              // un solo tubo de acero, formado con agua a presion
  const d = new Moto();
  cajon(d, C.chasis, [[206, 37, 40, 4, 6], [186, 37, 40, 4, 6.4], [150, 40, 38, 4, 7], [112, 39, 37.5, 4, 7], [92, 28, 48, 5, 7], [74, 19.5, 64, 6, 7.5], [20, 19, 67.5, 6.4, 7.6], [-40, 19, 67.5, 6.4, 7.6], [-72, 24, 63, 6, 7.4], [-92, 40, 50, 4.6, 6.8], [-130, 53, 46, 4, 6], [-176, 51, 46, 4, 6], [-206, 47, 46, 4, 5.6]], 90);
  for (const x of [150, 120, -110, -152]) d.cil(C.zinc, 1.3, 1, [x, x > 0 ? 32.4 : 46, x > 0 ? 38 : 46], 'y', 18);
  return d.caja(C.chasis, [1.4, 16, 12], [207, 37, 40]).caja(C.chasis, [1.4, 14, 11], [-207, 47, 46]);
});
const TUNEL = curva([[-62, 47], [-20, 46.4], [40, 46], [80, 52]]);
export function cvTunel() {                    // espina central: por dentro pasa el tubo de torsion
  const d = new Moto(), s = (x, k) => { const h = TUNEL(x) - k, w = 14.6 + 4 * suave((x - 50) / 30) - k; return [[x, 14, -w - 1], [x, h - 6, -w], [x, h - 2, -w + 1.6], [x, h, -w + 5], [x, h, w - 5], [x, h - 2, w - 1.6], [x, h - 6, w], [x, 14, w + 1]]; };
  d.piel(C.chasis, tira(30, (t) => s(-62 + 144 * t, 0)), { tapas: false, cerrada: false });
  for (const x of [-56, -20, 16, 52, 78]) d.piel(C.chasis, [s(x - 1.6, -0.5), s(x + 1.6, -0.5)], { tapas: false, cerrada: false });
  return d;
}
export function cvTapaTunel() { const d = new Moto(); d.suave(C.aluminio, [138, 0.5, 34], [10, 12.8, 0], 0.2); for (let i = 0; i < 9; i++) lados((s) => d.perno([-54 + i * 16, 12.6, s * 15.6], '-y', 0.6)); for (let i = 0; i < 7; i++) d.caja(C.aluminio, [10, 0.5, 22], [-44 + i * 18, 12.4, 0]); return d; }
const PLANTA = (x) => 13.6 + 26 * suave((x - 62) / 26);
export function cvPiso() {                     // dos caras de fibra con nucleo de balsa
  const d = new Moto();
  lados((s) => { const w = (x) => 61 - 7 * suave((x - 60) / 28); const sup = (k) => tira(34, (i) => tira(6, (j) => { const x = -60 + 146 * i; return [x, PLANTA(x) + k, s * (15.4 + (w(x) - 15.4) * j)]; }));
    d.piel(C.compuesto, sup(2.6), { tapas: false, cerrada: false }).piel(C.compuesto, sup(0), { tapas: false, cerrada: false });
    d.piel(C.balsa, [sup(0).map((f) => f.at(-1)), sup(2.6).map((f) => f.at(-1))], { tapas: false, cerrada: false }).piel(C.balsa, [sup(0)[0], sup(2.6)[0]], { tapas: false, cerrada: false });
    for (const x of [-44, 2]) d.caja(C.chasis, [5, 2.6, 44], [x, 17, s * 38]);
  });
  return Object.assign(d, { cajas: [[10, 15, 0, 140, 4, 124]] });
}
export function cvCortafuego() {
  const d = new Moto(), s = conHuecos(contorno([[-62, 24], [62, 24], [66, 60], [66, 84], [-66, 84], [-66, 60]], 5), hueco(4, -34, 62), hueco(3, -46, 62), hueco(6, 30, 66), hueco(2.6, 48, 54));
  s.holes.push(huecoDe([[-17, 25.5], [17, 25.5], [17, 50], [-17, 50]], 4));
  d.lamina(C.compuesto, s, (z, y) => [86 + 0.0006 * z * z, y, z], { canto: 1.6, dentro: CEN }).lamina(C.aislante, contorno([[-60, 66], [60, 66], [60, 80], [-60, 80]], 3), (z, y) => [87.4 + 0.0006 * z * z, y, z], { canto: 0.8, paso: 12, dentro: CEN });
  return d;
}
export function cvTorpedo() {                  // viga de aluminio detras del tablero
  const d = new Moto(); d.tubo(C.aluminio, [[70, 74, -66], [66, 76, -30], [66, 76, 30], [70, 74, 66]], 2.4, 40, 14); lados((s) => d.caja(C.aluminio, [8, 14, 1.4], [71, 72, s * 66]).caja(C.aluminio, [3, 26, 4], [67, 62, s * 13]));
  return d.suave(C.aluminio, [12, 4, 14], [62, 74, -36], 0.8);
}
const MED = (f, w, v, k) => { const p = f(w(v) - k, v); return p; };
export function cvMarcoParabrisas() {          // pilares y travesaño superior
  const d = new Moto(), op = { cerrada: true };
  lados((s) => d.piel(C.chasis, tira(20, (t) => { const v = -5 + (ALTO_PB + 5) * t, a = MED(parabrisas, parabrisasW, v, -0.4), b = MED(parabrisas, parabrisasW, v, 4.2); return [a, b, [b[0] - 3.6, b[1] - 3.4, b[2]], [a[0] - 4.2, a[1] - 3.2, a[2] - 1.6]].map(([x, y, z]) => [x, y - 1.6, z * s]); }), op));
  const w = parabrisasW(ALTO_PB); d.piel(C.chasis, tira(24, (t) => { const z = -w + 2 * w * t, a = parabrisas(z, ALTO_PB - 5), b = parabrisas(z, ALTO_PB - 0.4); return [[a[0], a[1] - 1.6, z], [b[0], b[1] - 1.4, z], [b[0] - 1, b[1] - 4.4, z], [a[0] - 1, a[1] - 4.8, z]]; }), op);
  d.piel(C.chasis, tira(24, (t) => { const z = -64 + 128 * t, p = parabrisas(z, 0); return [[p[0] + 1, p[1] - 2, z], [p[0] - 4, p[1] - 2.6, z], [p[0] - 4, p[1] - 9, z], [p[0] + 1, p[1] - 9, z]]; }), op);
  return d;
}
// Borde trasero del vidrio de la puerta: sube inclinado hacia adelante.
const atrasV = (y) => -61.6 + 16 * suave((y - bordeY(-61)) / 27) ** 1.1;
export function cvArcoTraseroInt() {           // arco de acero que une los dos costados
  const d = new Moto(), alto = techoW(-54) - 3, P = [...[88, 95, 102, 109].map((y) => [-70 + 0.4 * (y - 88), y, vidrioZ(-70, y) - 5]), [-57, 111, alto - 3], [-55, 112.6, alto - 11], [-54, 114, 0]], r = [...P, ...[...P.slice(0, -1)].reverse().map(([x, y, z]) => [x, y, -z])];
  d.tubo(C.chasis, [[-72, 26, 62], [-72, 60, 64], ...r, [-72, 60, -64], [-72, 26, -62]], 2.7, 110, 12);
  return d.caja(C.chasis, [5, 6, 122], [-70, 58, 0]).suave(C.smc, [1, 34, 120], [-66, 40, 0], 0.4);
}
export function cvPisoCarga() {                // piso y paredes del area de carga
  const d = new Moto(), w = 52, f = (x) => 64.5 - 2 * suave((-150 - x) / 30);
  const s = contorno([[-70, -w - 8], [-70, w + 8], [-94, w], [-172, w], [-206, w - 2], [-212, 30], [-212, -30], [-206, -w + 2], [-172, -w], [-94, -w]], 5);
  for (const [z0, z1] of [[-46, -20], [-14, 14], [20, 46]]) s.holes.push(huecoDe([[-176, z0], [-176, z1], [-204, z1], [-204, z0]], 3));
  d.lamina(C.compuesto, s, (x, z) => [x, f(x), z], { canto: 1.4, paso: 9, dentro: [-140, 0, 0] });
  for (const [z0, z1, h] of [[-46, -20, 16], [-14, 14, 11], [20, 46, 16]]) { const c = [(z0 + z1) / 2, z1 - z0]; d.caja(C.compuesto, [27, 0.8, c[1]], [-190, f(-190) - h, c[0]]); for (const x of [-176.4, -203.6]) d.caja(C.compuesto, [0.8, h, c[1]], [x, f(-190) - h / 2, c[0]]); for (const z of [z0, z1]) d.caja(C.compuesto, [27, h, 0.8], [-190, f(-190) - h / 2, z]); }
  lados((k) => d.entre(C.compuesto, tira(24, (t) => { const x = -72 - 104 * t; return [x, f(x), k * w]; }), tira(24, (t) => { const x = -72 - 104 * t; return [x, 87, k * Math.min(61, bordeZ(x) - 9)]; }), 0));
  return Object.assign(d, { cajas: [[-140, 64, 0, 140, 3, 110]] });
}
export const cvPasoRuedaTras = par(() => {     // forro del paso de rueda
  const r = RASGO_T + 0.6, a = tira(30, (t) => { const g = (4 + 172 * t) * Math.PI / 180, x = EJE.tras + Math.cos(g) * r, y = EJE.yt + Math.sin(g) * r; return [x, y, lado(x, vL(x, y))[2] - 1.4]; }), d = new Moto();
  return d.entre(C.plastico, a, a.map(([x, y]) => [x, y, 53]), 0).extr(C.plastico, contorno([...a.filter((_, i) => i % 3 === 0).map(([x, y]) => [x, y]), [EJE.tras - r, EJE.yt], [EJE.tras + r, EJE.yt]], 1), 52, 52.6);
});
export const cvPasoRuedaDel = par(() => { const r = RASGO + 0.8, a = tira(30, (t) => { const g = (-12 + 196 * t) * Math.PI / 180, x = EJE.del + Math.cos(g) * r, y = EJE.y + Math.sin(g) * r; return [x, y, enCosta(x, y)[2] - 1.4]; }); return new Moto().entre(C.plastico, a, a.map(([x, y]) => [x, y, 54]), 0); });
export function cvVigaDef(tras) {              // barra de aluminio de la defensa
  const d = new Moto(), s = tras ? -1 : 1, x0 = tras ? -213 : 217, y0 = tras ? 42 : 32;
  d.piel(C.aluminio, tira(16, (t) => { const z = -56 + 112 * t, x = x0 - s * 14 * (Math.abs(z) / 56) ** 2.2; return [[x, y0, z], [x, y0 + 11, z], [x - s * 5, y0 + 11, z], [x - s * 5, y0, z]]; })); lados((k) => d.caja(C.aluminio, [8, 9, 9], [x0 - s * 13, y0 + 5, k * (tras ? 45 : 40)])); return d;
}
export function cvAbsorbedor(tras) { const f = tras ? cola : nariz, s = tras ? 1 : -1, y = tras ? [43, 56] : [31, 42]; return new Moto().lamina(C.espuma, contorno([[-58, y[0]], [58, y[0]], [58, y[1]], [-58, y[1]]], 3), (q, v) => { const p = f(q, v); return [p[0] + s * 4, v, p[2] * 0.95]; }, { canto: 4, paso: 9, dentro: tras ? TRAS : DEL }); }
export function cvSoporteRadiador() { const d = new Moto(); d.suave(C.plastico, [6, 4, 84], [190, 58, 0], 1).suave(C.plastico, [8, 4, 84], [198, 21, 0], 1); lados((s) => d.suave(C.plastico, [6, 38, 4], [194, 39.5, s * 40], 0.8)); return d.caja(C.plastico, [2, 34, 3], [196, 39, 0]); }

// ---------- Costados ----------
// v del costado que queda a la altura y (arriba la lamina se acuesta).
function vL(x, y) { let a = 5, b = ladoV(x); if (lado(x, b)[1] <= y) return b; for (let i = 0; i < 26; i++) { const m = (a + b) / 2; if (lado(x, m)[1] < y) a = m; else b = m; } return a; }
const enCosta = (x, y) => (x > NACE ? nariz(qX(nariz, x, Math.min(y, 56)), y) : x < NACE_T ? cola(qX(cola, x, y), y) : lado(x, vL(x, y)));
const arco = (cx, cy, r, a0, a1, n) => tira(n, (t) => { const a = (a0 + (a1 - a0) * t) * Math.PI / 180; return [cx + Math.cos(a) * r, cy + Math.sin(a) * r]; });
const cofreZ = curva([[60, 66.4], [85, 63.4], [110, 59.6], [140, 53.4], [165, 47], [184, 41]]);      // medio ancho del cofre
const COSTURA = [161.6, 54.4];                 // union del guardabarros con la nariz, en el arco
const qs = (x, y = 50) => qX(nariz, x, y);
// Tapa del faro escamoteable, en planta.
const FAROS = [[152.6, 59], [153.4, 53.4], [163, 49.6], [176, 45.6], [183.4, 45], [184.6, 47.4], [180, 53.4], [172, 58], [162, 60.6]];
export const cvGuardabarros = par(() => {
  const d = new Moto(), op = { paso: 3.4, canto: 1.4, dentro: DEL }, top = (x) => ladoV(x);
  const sal = tira(9, (t) => { const y = 69 - 47 * t; return [SALIDA(y), y]; });
  const a = arco(EJE.del, EJE.y, RASGO, 90 - 22, 196, 16).map(([x, y]) => [x, vL(x, y)]).filter(([x]) => x < NACE - 0.5);
  const forma = contorno([[59.4, 71.5], [59.4, top(59.4)], [75, top(75)], [90, top(90)], [110, top(110)], [130, top(130)], [NACE, top(NACE)], [NACE, vL(NACE, 65)], ...a, [96, 16], [93, 16], ...[...sal].reverse()], 0.5);
  d.lamina(C.pintura, forma, ladoLiso, op);
  const pa = arco(EJE.del, EJE.y, RASGO, 37, 62, 5).map(([x, y]) => [qs(x, y), y]);
  d.lamina(C.pintura, contorno([[LARGO, vL(NACE, 65)], [LARGO, narizV(LARGO)], [qs(161, 56), narizV(qs(161, 56))], ...pa], 0.4), nariz, op);
  // cara de arriba, del cofre al hombro
  const xs = [62, 80, 100, 120, 140, NACE], borde = [...xs.map((x) => [x, bordeZ(x)]), ...tira(4, (t) => { const p = narizTope(LARGO + (qs(161, 56) - LARGO) * t); return [p[0], p[2]]; }).slice(1), [162, 61.4], [152, 60], [151.8, 52.6], ...[...xs].reverse().slice(0, -1).map((x) => [x, cofreZ(x) + 0.45]), [63, 66.6]];
  d.lamina(C.negroMate, contorno(FAROS.map(([x, z]) => [168 + (x - 168) * 1.12, 53 + (z - 53) * 1.2]), 1), (x, z) => [x, cofreY(x, z) - 3, z], { canto: 0, dentro: DEL });
  return Object.assign(d.lamina(C.pintura, contorno(borde, 0.3), cofre, op), { cajas: [[106, 60, 78, 100, 70, 16]] });
});
export const cvVentila = par(() => {           // fondo negro de la salida de aire, detras de la rueda
  const d = new Moto(), a = tira(16, (t) => { const y = 68 - 46 * t; return ladoLiso(SALIDA(y), vL(SALIDA(y), y)); }), b = a.map(([x, y]) => [x - 7 - 5 * suave((60 - y) / 30), y, ancho(x - 10, y) - 1.8]);
  d.entre(C.negroMate, a.map(([x, y, z]) => [x + 1, y, z - 3]), b, 0);
  for (const k of [0.3, 0.62]) d.tubo(C.plastico, a.slice(5, 13).map((p, i) => p.map((v, j) => v + (b[i + 5][j] - v) * k - (j === 2 ? 1 : 0))), 0.5, 30, 6);
  return d;
});
export const cvPanelSalida = par(() => {       // lamina hundida entre la salida de aire y la puerta
  const sal = tira(9, (t) => { const y = 69 - 53 * t; return [Math.max(SALIDA(y), 0) - 0.8, y]; });
  return new Moto().lamina(C.pintura, contorno([[59.4, 71.2], ...sal, [59.4, 16]], 0.4), (x, y) => { const p = lado(x, y), k = suave((x - SALIDA(y) + 14) / 14) * suave((62 - y) / 14); return [p[0], p[1], p[2] - 3.4 * k * k]; }, { paso: 2.4, canto: 1.4, dentro: CEN });
});
const PUERTA = [[58.4, 24.6], [58.4, 0], [30, 0], [0, 0], [-30, 0], [-61.4, 0], [-61.4, 60], [-60, 40], [-55.6, 24.6]].map(([x, y]) => [x, y || ladoV(x) - 0.3]);
const pliegue = (x, y) => 0.55 * Math.exp(-(((y - (52.4 - 0.05 * x)) / 2.6) ** 2)) * suave((x + 58) / 12) * suave((70 - x) / 20);
const cara = (x, v) => { const p = lado(x, v); return [p[0], p[1], p[2] + pliegue(x, v)]; };
export const cvPanelPuerta = par(() => {
  const d = new Moto(); d.lamina(C.pintura, contorno(PUERTA, 1), cara, { paso: 2.2, canto: 2.4, dentro: CEN });
  return Object.assign(d, { cajas: [[-2, 56, 82, 118, 64, 8]] });
});
export const cvEstructuraPuerta = par(() => {  // marco interior de la puerta con barra de impacto
  const d = new Moto(), c = conHuecos(contorno([[55, 28], [55, 83], [-58, 84], [-58, 46], [-52, 28]], 4), hueco(9, 34, 46), hueco(9, -4, 46), hueco(7, -34, 50), hueco(6, 16, 68));
  d.lamina(C.galvanizado, c, (x, y) => [x, y, ancho(x, y) - 7.4], { canto: 1, paso: 9, dentro: CEN }).tubo(C.chasis, [[54, 58, ancho(54, 58) - 4.6], [-2, 46, ancho(0, 46) - 4], [-57, 40, ancho(-57, 40) - 4]], 1.8, 40, 12);
  return d.suave(C.galvanizado, [3, 10, 5], [-58.4, 66, ancho(-58, 66) - 6], 0.4);
});
export const cvManija = par(() => {            // manija hundida del color de la carroceria
  const cx = -45, cy = 71.6, d = new Moto(), ov = (a, b) => new THREE.Shape(tira(35, (t) => new THREE.Vector2(cx + Math.cos(t * 6.11) * a, cy + Math.sin(t * 6.11) * b))), z = lado(cx, cy)[2];
  d.lamina(C.negroMate, ov(6.9, 3.35), cara, { paso: 2, canto: 0.6, alza: 0.12, dentro: CEN }).lamina(C.pintura, ov(6.7, 3.2), (u, v) => { const p = cara(u, v), k = suave((1 - Math.hypot((u - cx) / 6.7, (v - cy) / 3.2)) * 2.2); return [p[0], p[1], p[2] - 1.6 * k]; }, { paso: 1.4, canto: 0, alza: 0.22, dentro: CEN });
  return d.piel(C.pintura, tira(14, (t) => { const u = cx - 5.4 + 10.8 * t, h = 1.1 * Math.sin(Math.PI * t) ** 0.4 + 0.1; return Array.from({ length: 12 }, (_, i) => { const a = i / 12 * Math.PI * 2; return [u, cy + 0.9 + Math.sin(a) * h, z - 0.1 + Math.cos(a) * 0.55]; }); }));
});
export const cvCerraduraExt = par(() => new Moto().en([-45, 64.6, lado(-45, 64.6)[2]], [0, 0, 0], (q) => q.torno(C.pintura, [[1.7, -0.5], [1.7, 0.2], [1.3, 0.4], [1.1, 0.3]], [0, 0, 0], 'z', 28).cil(C.acero, 1.1, 0.7, [0, 0, 0], 'z', 24).caja(C.negroMate, [0.25, 1.1, 0.1], [0, 0, 0.36])));
export const cvEmpaquePuerta = par(() => { const c = [[56, 26], [56, 60], [56, ladoV(56) - 5]].concat([[-59, ladoV(-59) - 5], [-59, 60], [-57, 42], [-53, 26]]), g = contorno(c, 3).getPoints(6).map((p) => { const q = lado(p.x, p.y); q[2] -= 4.4; return q; }); return new Moto().tubo(C.hule, [...g, g[0]], 0.8, 150, 6); });
export const cvEstribo = par(() => new Moto().lamina(C.pintura, contorno([[92.4, 15.4], [58, 23.6], [-55, 23.6], [-80, 25], [-93.6, 27], [-91, 15], [-60, 11.6], [60, 11.6], [88, 12.6]], 1.4), (x, y) => [x, y, lado(x, Math.max(y, 24))[2] - 0.24 * Math.max(0, 24 - y)], { paso: 4, canto: 4, dentro: CEN }));

// Vidrio de la puerta: sin marco. x del canto delantero segun la altura, junto al pilar del parabrisas.
const pilarX = (() => { const t = tira(16, (k) => { const v = ALTO_PB * k, p = parabrisas(parabrisasW(v), v); return [p[1], p[0]]; }).filter((p, i, a) => !i || p[0] > a[i - 1][0] + 0.1); return curva(t); })();
const altoV = (x) => techo(x, techoW(x))[1];   // altura del techo en su orilla
const VID = () => { const y0 = (x) => bordeY(x) - 1, arriba = (x) => Math.min(altoV(x), 113.2 + 0) - 0.4; const sube = tira(8, (t) => { const y = 90.4 + (arriba(2) - 91) * t; return [pilarX(y) - 1, y]; }); const top = [-4, -16, -30, -42].map((x) => [x, arriba(x)]); const baja = [110, 104, 97, bordeY(-60)].map((y) => [atrasV(y) + 1, y]); return [...tira(6, (t) => { const x = -60 + 118 * t; return [x, y0(x)]; }), ...sube, ...top, ...baja]; };
export const cvVidrioPuerta = par(() => new Moto().lamina(C.vidrioA, contorno(VID(), 0.8), ventana, { paso: 5, canto: 0.5, alza: -0.5, dentro: CEN }));
export const cvVarillaVidrio = par(() => new Moto().tubo(C.hule, tira(16, (t) => { const x = 57 - 118 * t; return [x, bordeY(x) + 0.35, bordeZ(x) - 0.1]; }), 0.62, 50, 6));
export const cvMolduraPilar = par(() => new Moto().entre(C.negroPiano, tira(24, (t) => { const p = parabrisas(parabrisasW(ALTO_PB * t), ALTO_PB * t); return [p[0] - 0.8, p[1] - 0.2, p[2] + 0.45]; }), tira(24, (t) => { const v = ALTO_PB * t, p = parabrisas(parabrisasW(v) - 3, v); return [p[0] + 0.3, p[1] + 0.5, p[2]]; }), 0.35));
export const cvEspejo = par(() => {            // carcasa del color de la carroceria sobre un pie corto
  const c = [47, 96.2], d = new Moto(), f = (v) => Math.sign(v) * Math.abs(v) ** 0.78, an = (z, w, h, dx = 0, dy = 0) => Array.from({ length: 28 }, (_, i) => { const a = i / 28 * Math.PI * 2, k = f(Math.cos(a)); return [c[0] + dx + k * w * (k > 0 ? 1.25 : 0.72), c[1] + dy + f(Math.sin(a)) * h, z]; });
  d.piel(C.pintura, [an(77, 3, 3, 1, -1), an(78.6, 4.6, 4.8, 0.4, -0.6), an(83, 6, 6, 0, 0), an(90, 6.2, 6.2, -0.6, 0.2), an(95.6, 5.4, 5.2, -1.4, 0), an(98.4, 3.8, 3.8, -2, -0.2), an(99.6, 1.4, 1.6, -2.6, -0.4)]);
  return d.piel(C.pintura, [[70.6, 89, 6.6], [74, 89.8, 5.8], [78, 92.4, 4.8], [81, 94.6, 4.4]].map(([z, y, w]) => Array.from({ length: 18 }, (_, i) => { const a = i / 18 * Math.PI * 2; return [48 + Math.cos(a) * w, y + Math.sin(a) * 1.5, z]; })));
});
export const cvLunaEspejo = par(() => new Moto().en([42.2, 96.2, 88], [0, -90 - 5, 0], (e) => e.extr(C.plastico, rect(18.4, 10.6, 4.4), -0.3, 0.4, 0.1).extr(C.espejo, rect(17, 9.4, 4), 0.4, 0.55)));

// ---------- Costado trasero, arco y techo ----------
const orillaL = (v) => { const p = luneta(lunetaW(v), v); return p; };
const lunetaV = (x) => { let a = 0, b = ALTO_LU; for (let i = 0; i < 26; i++) { const m = (a + b) / 2; if (orillaL(m)[0] > x) a = m; else b = m; } return a; };
const X_ESQ = orillaL(ALTO_LU)[0];             // esquina de abajo del vidrio trasero
const vVid = (x, y) => ladoV(x) + y - bordeY(x);
const filoTapa = tira(16, (t) => { const x = X_ESQ + (-214 - X_ESQ) * t, z = orillaL(ALTO_LU)[2] * (1 - t) + 55 * t; return [x, z]; });
export const yTapa = (x, z) => { const f = suave((x + 214) / (214 + X_ESQ)), y1 = luneta(z, ALTO_LU)[1], b = cajuelaY(X_ESQ, z); return cajuelaY(x, z) + (y1 - b) * f * 0.92; };
export const cvAleta = par(() => {             // costado trasero, atornillado al bastidor
  const d = new Moto(), op = { paso: 3.4, canto: 1.4, dentro: TRAS };
  const a = arco(EJE.tras, EJE.yt, RASGO_T, 184, -8, 24).map(([x, y]) => [x, vL(x, y)]).filter(([x]) => x > NACE_T + 0.4);
  const orilla = tira(12, (t) => { const v = ALTO_LU * (1 - 0.92 * t), p = orillaL(v); return [p[0], vVid(p[0], p[1]) - 0.5]; });
  const arribaP = (y) => [atrasV(y) - 0.4, vVid(atrasV(y), y)];
  const forma = contorno([[NACE_T, 23.4], [-172.4, 23.4], ...a.slice(1), [-93.8, 27.6], [-80, 25.6], [-56, 24.4], [-60.8, 40], [-62.2, 60], [-62.2, ladoV(-62)], arribaP(95), arribaP(102), arribaP(108), ...[...orilla].reverse(), [X_ESQ, ladoV(X_ESQ) + 2], [X_ESQ - 0.1, ladoV(X_ESQ)], [NACE_T, ladoV(NACE_T)]], 0.4);
  // el hombro es una arista: la lamina se parte alli
  for (const alto of [false, true]) d.lamina(C.pintura, contorno(recorta(forma.getPoints(3).map((p) => [p.x, p.y]), ladoV, alto), 0.05), lado, op);
  const n = 26, A = [], B = [];                // cubierta entre la tapa y el hombro
  for (let i = 0; i <= n; i++) { const t = i / n, k = filoTapa[Math.min(15, Math.floor(t * 16))], m = filoTapa[Math.min(16, Math.floor(t * 16) + 1)], u = t * 16 - Math.min(15, Math.floor(t * 16)), x = k[0] + (m[0] - k[0]) * u, z = k[1] + (m[1] - k[1]) * u + 0.4; A.push([x, yTapa(x, z), z]); if (t < 0.34) { const X = X_ESQ + (NACE_T - X_ESQ) * t / 0.34; B.push([X, bordeY(X), bordeZ(X)]); } else B.push(colaTope(LARGO - (LARGO - qLat) * (t - 0.34) / 0.66)); }
  d.entre(C.pintura, A, B, 0.25, TRAS);
  return Object.assign(d, { cajas: [[-128, 70, 78, 110, 60, 14]] });
});
const qLat = (() => { let a = 20, b = LARGO; for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (colaTope(m)[2] < 56.4) a = m; else b = m; } return a; })();
// Parte de un contorno que queda sobre (o bajo) la linea y = f(x).
const recorta = (pts, f, arriba) => {
  const sal = [], n = pts.length, g = ([x, y]) => (arriba ? 1 : -1) * (y - f(x));
  for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n], ga = g(a), gb = g(b); if (ga >= 0) sal.push(a); if (ga * gb < 0) { const t = ga / (ga - gb); sal.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } }
  return sal.filter((p, i, l) => Math.hypot(p[0] - l[(i + 1) % l.length][0], p[1] - l[(i + 1) % l.length][1]) > 0.12);
};
const HOOP = [-67, -44];
export function cvArco() {                     // franja pintada del techo detras del panel desmontable
  const d = new Moto(), op = { paso: 4, canto: 1.4, dentro: ALTO }, x1 = HOOP[1];
  const atras = tira(12, (t) => { const z = lunetaW(0.6) * (1 - 2 * t); return [luneta(z, 0)[0] + 0.7, z]; });
  d.lamina(C.pintura, contorno([[x1, techoW(x1)], [x1 - 10, techoW(x1 - 10)], ...atras, [x1 - 10, -techoW(x1 - 10)], [x1, -techoW(x1)]], 0.4), techo, op);
  lados((s) => { // une el techo con la parte alta del costado
    const p = [...tira(5, (t) => { const y = 107.6 + (altoV(-46) - 107.6) * t; return [Math.min(atrasV(y) - 0.4, x1), y]; }), [x1 - 10, altoV(x1 - 10)], [-60, altoV(-60)], [-66, altoV(-66)], ...[0.02, 0.05, 0.1].map((k) => { const q = orillaL(ALTO_LU * k); return [q[0] + 0.5, q[1]]; })];
    d.lamina(C.pintura, contorno(p, 0.3), (x, y) => { const q = ventana(x, y); return [q[0], q[1], q[2] * s]; }, op);
  });
  return d;
}
const PANEL = () => { const xs = [-43, -30, -16, -4], ad = tira(10, (t) => { const z = parabrisasW(ALTO_PB) * (1 - 2 * t); return [parabrisas(z, ALTO_PB)[0] - 0.8, z]; }); return contorno([...xs.map((x) => [x, techoW(x)]), ...ad, ...[...xs].reverse().map((x) => [x, -techoW(x)])], 0.8); };
export function cvPanelTecho() { const d = new Moto().lamina(C.pintura, PANEL(), techo, { paso: 4, canto: 1.4, dentro: ALTO }); lados((s) => d.entre(C.pintura, tira(12, (t) => { const x = -43 + 42 * t, p = techo(x, techoW(x)); return [p[0], p[1], p[2] * s]; }), tira(12, (t) => { const x = -43 + 42 * t, p = techo(x, techoW(x)); return [p[0], p[1] - 2.2, (p[2] + 1) * s]; }), 0.2)); return Object.assign(d, { cajas: [[-21, 119, 0, 44, 5, 106]] }); }
export function cvForroPanel() { return new Moto().lamina(C.interior, contorno([[-41, -48], [-41, 48], [-3, 47], [-1, 0], [-3, -47]], 4), (x, z) => { const p = techo(x, z); return [p[0], p[1] - 3, p[2]]; }, { canto: 0.8, paso: 8, dentro: [-20, 200, 0] }); }
export const cvSelloTecho = par(() => new Moto().tubo(C.hule, tira(24, (t) => { const x = 0 - 45 * t, p = techo(x, techoW(x)); return [p[0], p[1] - 2.6, p[2] - 0.4]; }), 0.9, 50, 8));
export const cvSeguroTecho = par(() => new Moto().en([-7, 112.4, 34], [0, 0, 0], (q) => q.suave(C.interiorOscuro, [6, 2.4, 5], [0, 0, 0], 0.8).suave(C.negroMate, [8, 1, 2.2], [-4, -1.6, 0], 0.4).cil(C.acero, 0.6, 5, [4.4, 0.4, 0], 'x', 14)));

// ---------- Cofre y nariz ----------
const COFRE_ADEL = curva([[0, 199.6], [14, 199], [28, 196], [36, 191], [41.4, 184]]);
export function cvCofre() {
  const xs = [66, 85, 110, 140, 165, 183], ad = tira(14, (t) => { const z = 41 - 82 * t; return [COFRE_ADEL(Math.abs(z)), z]; }), at = tira(12, (t) => { const z = -64 + 128 * t; return [80 - 20 * (z / 66) ** 2, z]; });
  const d = new Moto(); d.lamina(C.pintura, contorno([...xs.map((x) => [x, cofreZ(x)]), ...ad, ...[...xs].reverse().map((x) => [x, -cofreZ(x)]), ...at], 0.7), cofre, { paso: 4, canto: 1.4, dentro: [130, 20, 0] });
  const h = (z0, z1) => huecoDe([[96, z0], [96, z1], [150, z1 * 0.9], [178, z1 * 0.72], [178, z0 * 0.9]], 5);
  d.lamina(C.smc, conHuecos(contorno([[84, -56], [140, -48], [180, -36], [192, 0], [180, 36], [140, 48], [84, 56], [88, 0]], 5), h(8, 48)), (x, z) => [x, cofreY(x, z) - 2.6, z], { paso: 8, canto: 0, dentro: [130, 20, 0] });
  return Object.assign(d, { cajas: [[132, 80, 0, 130, 4, 110]] });
}
export function cvAislanteCofre() { return new Moto().lamina(C.aislante, contorno([[92, -50], [138, -43], [174, -32], [184, 0], [174, 32], [138, 43], [92, 50], [95, 0]], 6), (x, z) => [x, cofreY(x, z) - 3.4, z], { canto: 0.9, paso: 11, dentro: [130, 20, 0] }); }
const TOMA = [[16.4, 45.6], [30, 45.2], [50, 43.6], [51.4, 41], [49.6, 38.6], [30, 38.4], [16.4, 38.8]];
const LUZ = [[55.4, 44], [62, 44.8], [73, 45.6], [81, 44.6], [81.6, 42], [77, 39.6], [64, 38.6], [55.4, 38.6]];
const NIEBLA = [[46, 32.4], [66, 33.6], [68, 30.6], [64, 28.8], [47, 27.8]];
const PLACA_D = [[0, 49.4], [12.4, 49.4], [13.4, 47], [12.6, 36.6], [10.6, 35.4], [0, 35.2]];
const hundir = (p, k, c = 140) => { const x = p[0] - c, r = Math.hypot(x, p[2]) || 1; return [p[0] - x / r * k, p[1], p[2] - p[2] / r * k]; };
const narizD = (q, v) => { const p = nariz(q, v), y = p[1]; return hundir(p, 0.9 * suave((v - 34) / 3) * suave((49 - v) / 4) * suave((56 - Math.abs(q)) / 6) + 0.7 * suave((30 - y) / 4) * suave((50 - Math.abs(q)) / 10)); };
export function cvDefensaDel() {               // cubierta flexible de la nariz
  const d = new Moto(), op = { paso: 3, canto: 1.8, dentro: DEL }, qc = qs(161, 56), a = arco(EJE.del, EJE.y, RASGO, 36.5, -20, 12).map(([x, y]) => [qs(x, y) - 0.4, y]);
  const top = tira(20, (t) => { const q = (qc - 0.5) * t; return [q, narizV(q)]; }), lad = [...top, ...a, [86, 16.4], [58, 15], [0, 14.4]], s = contorno([...lad, ...[...lad].slice(1, -1).reverse().map(([q, v]) => [-q, v])], 0.4);
  for (const k of [1, -1]) for (const h of [TOMA, LUZ, NIEBLA]) s.holes.push(k > 0 ? huecoDe(h, 1) : new THREE.Path(contorno([...h].map(([q, y]) => [-q, y]), 1).getPoints(10)));
  s.holes.forEach((h) => { const p = h.getPoints(); if (!THREE.ShapeUtils.isClockWise(p)) { h.curves = new THREE.Path(p.reverse()).curves; } });
  d.lamina(C.pintura, s, narizD, op);
  // cara de arriba, delante del cofre y de los faros
  const t0 = tira(30, (t) => { const p = narizTope(-qc + 0.5 + (2 * qc - 1) * t); return [p[0], p[2]]; }), der = [[162, 61.4], [172.4, 58.8], [180.6, 54], [185.4, 47.6], [184, 44.4], [184, 41.8]], ce = tira(12, (t) => { const z = 41 - 82 * t; return [COFRE_ADEL(Math.abs(z)) + 0.5, z]; });
  d.lamina(C.pintura, contorno([...t0, ...der, ...ce, ...[...der].reverse().map(([x, z]) => [x, -z])], 0.2), cofre, op);
  return Object.assign(d, { cajas: [[205, 38, 0, 44, 40, 140]] });
}
export const cvRejillaToma = par(() => {       // boca negra de la nariz, con dos barras
  const d = new Moto(), g = (k) => contorno(TOMA.map(([q, y]) => [q + (q < 30 ? -k : k), y + (y > 42 ? k : -k)]), 1);
  d.lamina(C.negroMate, g(0.8), (q, y) => hundir(nariz(q, y), 6), { canto: 0, paso: 5, dentro: DEL }); const c = contorno(TOMA, 1).getPoints(8);
  d.piel(C.plastico, [c.map((p) => narizD(p.x, p.y)), c.map((p) => hundir(nariz(p.x, p.y), 6))], { tapas: false }); for (const y of [40.6, 42.8]) d.tubo(C.plastico, tira(8, (t) => hundir(nariz(17 + 32 * t, y), 3)), 0.35, 20, 6); return d;
});
export const cvLuzPosicion = par(() => {       // direccional ambar y luz de dia en la esquina
  const d = new Moto(), op = { paso: 2.6, dentro: DEL }; d.lamina(C.reflector, contorno(LUZ, 1), (q, y) => hundir(nariz(q, y), 3), { ...op, canto: 1 });
  d.lamina(C.blancoLente, contorno([[56.6, 39.4], [56.6, 43.4], [65, 44.4], [65, 39.4]], 0.6), (q, y) => hundir(nariz(q, y), 1.4), { ...op, canto: 1.4 }).lamina(C.ambarLente, contorno([[66, 39.6], [66, 44.5], [76, 44.7], [79.8, 43.6], [80, 42], [76, 40.2]], 0.6), (q, y) => hundir(nariz(q, y), 1.4), { ...op, canto: 1.4 });
  return d.lamina(C.lente, contorno(LUZ, 1), nariz, { ...op, canto: 1.2, alza: 0.05 });
});
export const cvAntiniebla = par(() => {
  const d = new Moto(), c = contorno(NIEBLA, 1).getPoints(6); d.piel(C.plastico, [c.map((p) => nariz(p.x, p.y)), c.map((p) => hundir(nariz(p.x, p.y), 6))], { tapas: false }).lamina(C.negroMate, contorno(NIEBLA, 1), (q, y) => hundir(nariz(q, y), 6), { canto: 0, dentro: DEL });
  return d.en(...asentar(nariz, 56, 30.8, 2.4, 0.8), (e) => e.torno(C.plastico, [[2, -4], [2.3, 0], [2, 0.3]], [0, 0, 0], 'x', 30).torno(C.reflector, [[0.4, -2.4], [1.4, -1.6], [2, 0]], [0, 0, 0], 'x', 28).suave(C.lente, [0.4, 4, 8.4], [0.3, 0, 0], 0.2).suave(C.reflector, [0.4, 3.4, 7.6], [-1, 0, 0], 0.2));
});
const LETRAS = (clave, w, h, tono, sombra) => impreso(`cv-${clave}`, 1024, Math.round(1024 * h / w), (c, a, b) => { c.font = `900 ${b * 0.86}px "Arial Black", Arial, sans-serif`; const l = [...'CORVETTE'], paso = a / 8.4; c.textAlign = 'center'; l.forEach((t, i) => { const x = paso * (i + 0.7); if (sombra) { c.fillStyle = sombra; c.fillText(t, x + 3, b * 0.58); } c.fillStyle = tono; c.fillText(t, x, b * 0.54); }); }, { transparent: true, roughness: 0.35, metalness: 0.2, side: THREE.DoubleSide });
export function cvPortaPlacaDel() {            // tapa central con el nombre en relieve
  const f = (q, y) => { const p = narizD(q, y); return [p[0] + 0.3, p[1], p[2]]; }, d = new Moto().lamina(C.pintura, contorno(espejoQ(PLACA_D), 1.6), f, { paso: 3, canto: 1.6, alza: 0.25, dentro: DEL });
  return d.lamina(LETRAS('nombre-frente', 19, 2.4, 'rgba(4,12,28,.95)', 'rgba(255,255,255,.35)'), rect(20, 2.9, 0.1, 0, 42.6), (q, y) => f(-q, y), { canto: 0, paso: 3, alza: 0.34, dentro: DEL });
}
export function cvEmblema(tras) {              // dos banderas cruzadas: la de cuadros y la roja
  const s = tras ? cajuelaY : cofreY, x0 = tras ? -199 : 203, k = tras ? -1 : 1, d = new Moto(), g = Math.atan((s(x0 + 2, 0) - s(x0 - 2, 0)) / 4);
  const m = impreso('cv-banderas', 512, 256, (c) => { const b = (gi, f) => { c.save(); c.translate(256, 236); c.rotate(gi); c.fillStyle = '#d9dde0'; c.fillRect(-5, -196, 10, 200); f(); c.restore(); };
    b(-0.92, () => { c.beginPath(); c.moveTo(-3, -196); c.quadraticCurveTo(-60, -226, -122, -190); c.lineTo(-112, -98); c.quadraticCurveTo(-58, -130, -3, -100); c.closePath(); c.fillStyle = '#f3f3f1'; c.fill(); c.save(); c.clip(); c.fillStyle = '#121316'; for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if ((i + j) % 2) c.fillRect(-124 + i * 17, -226 + j * 17, 17, 17); c.restore(); c.strokeStyle = '#c8ccd0'; c.lineWidth = 6; c.stroke(); });
    b(0.92, () => { c.beginPath(); c.moveTo(3, -196); c.quadraticCurveTo(60, -226, 122, -190); c.lineTo(112, -98); c.quadraticCurveTo(58, -130, 3, -100); c.closePath(); c.fillStyle = '#b5121b'; c.fill(); c.strokeStyle = '#c8ccd0'; c.lineWidth = 6; c.stroke(); c.fillStyle = '#e9c65a'; c.fillRect(40, -168, 44, 13); c.fillRect(56, -184, 13, 44); }); }, { transparent: true, roughness: 0.25, metalness: 0.3, side: THREE.DoubleSide });
  return d.en([x0, s(x0, 0) + 0.9, 0], [0, 0, g * 57.3], (q) => { const t = new Moto(); q.geo(m, new THREE.PlaneGeometry(13, 6.5).rotateX(-Math.PI / 2).rotateY(k > 0 ? Math.PI / 2 : -Math.PI / 2)); return t; });
}
// la tapa del faro sigue el borde del cofre por dentro
const FARO_T = FAROS.map(([x, z], i) => { const X = i === 4 ? 183.8 : 168 + (x - 168) * 1.04; return [X, i > 0 && i < 5 ? cofreZ(X) + 0.5 : 53 + (z - 53) * 1.09]; });
export const cvTapaFaro = par(() => new Moto().lamina(C.pintura, contorno(FARO_T, 0.6), cofre, { paso: 2.6, canto: 2, dentro: DEL }).lamina(C.smc, contorno(FAROS.map(([x, z]) => [168 + (x - 168) * 0.86, 53 + (z - 53) * 0.8]), 1), (x, z) => [x, cofreY(x, z) - 2, z], { canto: 0.6, dentro: DEL }));
export const cvFaro = par(() => {              // faro rectangular, montado en la tapa que gira; aqui guardado
  const d = new Moto(); return d.en([173, 52, 52], [0, 0, -42], (e) => e.suave(C.plastico, [7, 9, 13], [-4, 0, 0], 1).suave(C.pintura, [1, 5, 15], [0.2, 6.6, 0], 0.4).suave(C.pintura, [1, 1.4, 15], [0.2, -5, 0], 0.4).extr(C.pintura, contorno([[0.6, -5.4], [0.6, 7.2], [-8, -4.6]], 0.6), 6.7, 7.5, 0.15).extr(C.pintura, contorno([[0.6, -5.4], [0.6, 7.2], [-8, -4.6]], 0.6), -7.5, -6.7, 0.15).piel(C.reflector, [[0.3, -5], [0.7, -3.6], [1, 0]].map(([k, x]) => rect(11.6 * k, 7.6 * k, 1.2 * k).getPoints(6).map((p) => [x, p.y, p.x])), { tapas: false }).suave(C.lente, [0.6, 8, 12.2], [0.3, 0, 0], 0.3).cil(C.plastico, 1.6, 3, [-8.6, 0, 0], 'x', 20));
});
export const cvMotorFaro = par(() => new Moto().cil(C.oscuroMetal, 2.6, 7, [164, 47, 45], 'z', 28).suave(C.plastico, [7, 7, 3.6], [165, 48, 50], 0.8).cil(C.hule, 2.2, 2.2, [164, 47, 40.6], 'z', 24).tubo(C.zinc, [[166, 50, 52.4], [170, 54, 52.4], [171, 57, 52]], 0.6));
export const cvMarcoFaro = par(() => { const d = new Moto(); lados((s) => d.tubo(C.zinc, [[156, 60, 52 + s * 7.4], [160, 52, 52 + s * 7.4], [168, 49, 52 + s * 6.4], [171, 48, 52 + s * 6]], 0.9, 30, 8)); return d.cil(C.zinc, 0.7, 15.6, [156, 60, 52], 'z', 16).caja(C.zinc, [3, 1, 14], [168, 50.6, 52]); });
export function cvDeflector() { const d = new Moto(); return d.lamina(C.hule, contorno([[-58, 6.4], [58, 6.4], [62, 15], [-62, 15]], 2), (q, v) => { const p = nariz(q, 15); return [p[0] - 26, v, p[2] * 0.92]; }, { canto: 0.6, paso: 5, dentro: DEL }); }
export const cvLuzLateral = par((tras) => { // luz de posicion lateral
  const [x, y] = tras ? [-186, 50.6] : [184, 44], f = tras ? cola : nariz, q = qX(f, x, y), w = tras ? 6 : 4.2, s = new THREE.Shape(tira(31, (t) => new THREE.Vector2(q + Math.cos(t * 6.08) * w, y + Math.sin(t * 6.08) * (tras ? 2.2 : 1.5))));
  return new Moto().lamina(C.plastico, s, f, { paso: 2, canto: 1, alza: 0.1, dentro: tras ? TRAS : DEL }).lamina(tras ? C.rojoLente : C.ambarLente, new THREE.Shape(tira(31, (t) => new THREE.Vector2(q + Math.cos(t * 6.08) * (w - 0.4), y + Math.sin(t * 6.08) * (tras ? 1.8 : 1.15)))), f, { paso: 2, canto: 0.4, alza: 0.35, dentro: tras ? TRAS : DEL });
});

// ---------- Vidrios ----------
const PB = (k) => [...tira(10, (t) => { const v = k + (ALTO_PB - 2 * k) * t; return [-parabrisasW(v) + k, v]; }), ...tira(10, (t) => { const v = ALTO_PB - k - (ALTO_PB - 2 * k) * t; return [parabrisasW(v) - k, v]; })];
export const cvParabrisas = () => new Moto().lamina(C.vidrioA, contorno(PB(1), 3), parabrisas, { paso: 6, canto: 0.6, dentro: [0, 60, 0] }).lamina(impreso('cv-banda', 8, 64, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(10,20,26,.75)'); g.addColorStop(1, 'rgba(10,20,26,0)'); c.fillStyle = g; c.fillRect(0, 0, w, h); }, { transparent: true, depthWrite: false, roughness: 0.1, side: THREE.DoubleSide }), contorno([[-parabrisasW(72) + 2, 72], [parabrisasW(72) - 2, 72], [parabrisasW(82) - 2, 82.6], [-parabrisasW(82) + 2, 82.6]], 1), parabrisas, { canto: 0, alza: 0.1, dentro: [0, 60, 0] });
export const cvMolduraParabrisas = () => { const w = parabrisasW(ALTO_PB); return new Moto().entre(C.negroPiano, tira(16, (t) => { const p = parabrisas(-w + 2 * w * t, ALTO_PB - 3); p[1] += 0.35; return p; }), tira(16, (t) => { const p = parabrisas(-w + 2 * w * t, ALTO_PB); p[1] += 0.2; return p; }), 0.1).tubo(C.hule, tira(24, (t) => parabrisas(-66 + 132 * t, 0.4)), 0.5, 60, 6); };
export function cvToldilla() {                 // rejilla plastica entre el cofre y el parabrisas
  const a = tira(28, (t) => { const p = parabrisas(-67 + 134 * t, 0); return [p[0] + 0.2, p[1] + 0.1, p[2]]; }), b = a.map(([, , z]) => { const x = 84 - 20 * (z / 66) ** 2; return [x, cofreY(x, z) - 1.8, z]; }), d = new Moto().entre(C.plastico, a, b, 0.1); lados((s) => { for (let i = 0; i < 9; i++) d.caja(C.negroMate, [3.4, 0.4, 0.9], [80.6 - 0.05 * i, 87.7, s * (12 + i * 3)]); }); return d;
}
const lunaF = (k) => [...tira(12, (t) => { const v = k + (ALTO_LU - 2 * k) * t; return [-lunetaW(v) + k, v]; }), ...tira(12, (t) => { const v = ALTO_LU - k - (ALTO_LU - 2 * k) * t; return [lunetaW(v) - k, v]; })];
export function cvLuneta() { const d = new Moto().lamina(C.vidrioOsc, contorno(lunaF(1.4), 5), luneta, { paso: 6, canto: 0.6, dentro: [-130, 50, 0] }); for (let i = 0; i < 17; i++) { const v = 14 + i * 5.3, w = lunetaW(v) - 7; d.tubo(C.naranja, tira(14, (t) => { const p = luneta(-w + 2 * w * t, v); return [p[0], p[1] - 0.35, p[2]]; }), 0.05, 24, 4); } return d; }
export const cvMolduraLuneta = () => { const f = (k) => contorno(lunaF(k), k > 1 ? 5 : 1.5).getPoints(8), s = contorno(lunaF(0), 1.5); s.holes.push(new THREE.Path(f(2.6).reverse())); return new Moto().lamina(C.negroPiano, s, luneta, { paso: 5, canto: 0.8, alza: 0.12, dentro: [-130, 50, 0] }); };
export function cvTapaTras() {                 // cubierta pintada de la compuerta, detras del vidrio
  const fr = tira(14, (t) => { const w = orillaL(ALTO_LU)[2] * (1 - 2 * t), p = luneta(w, ALTO_LU); return [p[0] - 0.3, w]; }), at = tira(14, (t) => { const z = -55 + 110 * t; return [-216 + 2 * (z / 55) ** 2, z]; });
  return Object.assign(new Moto().lamina(C.pintura, contorno([...fr, ...filoTapa.slice(1, -1).map(([x, z]) => [x, -z]), ...at, ...filoTapa.slice(1, -1).reverse()], 0.3), (x, z) => [x, yTapa(x, z), z], { paso: 3.4, canto: 1.4, dentro: TRAS }), { cajas: [[-194, 96, 0, 44, 4, 112]] });
}

// ---------- Cola ----------
const FOCOS = [[36.6, 76.4], [57.6, 75.8]];    // z y altura de los faroles redondos
const NICHO = [[0, 73.4], [23.6, 73.4], [24.8, 71], [21.4, 54.6], [19, 53], [0, 53]];
const zQ = (z, y) => (z ? qZ(cola, z, y) : 0);
const oval = (z, y, a, b, n = 40) => tira(n - 1, (t) => { const g = t * Math.PI * 2 * (n - 1) / n, yy = y + Math.sin(g) * b; return [zQ(Math.max(0.01, z + Math.cos(g) * a), yy), yy]; });
const colaD = (q, v) => { const p = cola(q, v), y = p[1]; return [p[0] + 1.1 * suave((44 - y) / 5) * suave((y - 22) / 8) * suave((78 - Math.abs(q)) / 12), y, p[2]]; };
const ESCAPES = [[0, 33.4], [21, 33.4], [24, 31], [26, 20], [26, 14], [0, 14]];
export function cvDefensaTras() {
  const d = new Moto(), op = { paso: 3, canto: 1.8, dentro: TRAS };
  const arr = tira(20, (t) => { const q = LARGO * t; return [q, colaV(q)]; });
  const w = [...arr, [LARGO, vL(NACE_T, 44)], [LARGO, 23.4], [LARGO - 3, 20.4], [80, 18.6], [40, 18], [29, 18.2], [27.6, 21], [25.6, 31], [22, 34.6], [0, 34.6]];
  const s = contorno([...w, ...w.slice(1, -1).reverse().map(([q, v]) => [-q, v])], 0.6), h = (pts, r) => { const p = contorno(pts, r).getPoints(8); s.holes.push(new THREE.Path(THREE.ShapeUtils.isClockWise(p) ? p : p.reverse())); };
  h(espejoQ(NICHO.map(([z, y]) => [zQ(z, y), y])), 1.4); for (const k of [1, -1]) for (const [z, y] of FOCOS) h(oval(z, y, 8.3, 7.4).map(([q, v]) => [q * k, v]), 0.1);
  d.lamina(C.pintura, s, colaD, op);
  // franja de arriba, del borde de la tapa a la cola
  const at = tira(24, (t) => { const z = -55 + 110 * t; return [-216.4 + 2 * (z / 55) ** 2, z]; }), fin = at.map(([, z]) => { let q = 0, m = LARGO; for (let i = 0; i < 26; i++) { const k = (q + m) / 2; if (colaTope(k)[2] < Math.abs(z)) q = k; else m = k; } return colaTope(z < 0 ? -q : q); });
  d.entre(C.pintura, at.map(([x, z]) => [x, yTapa(x, z), z]), fin, 0.1, TRAS);
  return Object.assign(d, { cajas: [[-212, 56, 0, 24, 70, 150]] });
}
export const cvFarol = par((i) => {            // farol redondo de mica roja abombada
  const [z, y] = FOCOS[i], d = new Moto(), op = { paso: 2.4, dentro: TRAS }, c = (k) => new THREE.Shape(oval(z, y, 8.2 * k, 7.3 * k).map((p) => new THREE.Vector2(...p)));
  const q0 = zQ(z, y); d.lamina(C.plastico, c(1.06), cola, { ...op, canto: 5, alza: -1.6 }).lamina(C.rojoLente, c(0.99), (q, v) => { const p = cola(q, v), k = Math.max(0, 1 - ((q - q0) / 9) ** 2 - ((v - y) / 8) ** 2); return [p[0] - 1.2 * Math.sqrt(k), p[1], p[2]]; }, { ...op, canto: 2, alza: -0.7 });
  const p = cola(q0, y); return d.en([p[0] - 0.75, p[1], p[2]], [0, 0, 0], (e) => { for (const r of [2.4, 4.4, 6]) e.aro(C.ledRojo, r, 0.12, [-0.1 + (r - 2.4) * 0.22, 0, 0], 'x', 40); });
});
export function cvNicho() {                    // hueco del color de la carroceria para la placa
  const d = new Moto(), c = contorno(espejoQ(NICHO.map(([z, y]) => [zQ(z, y), y])), 1.4).getPoints(8), f = (p, k) => { const o = cola(p.x, p.y); return [o[0] + k, p.y, o[2] * (1 - k * 0.012)]; };
  return d.piel(C.pintura, [c.map((p) => f(p, 0.3)), c.map((p) => f(p, 5))], { tapas: false }).lamina(C.pintura, contorno(espejoQ(NICHO.map(([z, y]) => [zQ(z, y), y])), 1.4), (q, y) => f({ x: q, y }, 5), { canto: 0, paso: 4, dentro: TRAS });
}
const PLACA = () => impreso('cv-placa', 512, 256, (c, w, h) => { c.fillStyle = '#eef0ec'; c.fillRect(0, 0, w, h); c.strokeStyle = '#23395d'; c.lineWidth = 9; c.strokeRect(10, 10, w - 20, h - 20); texto(c, 'THINGS3D', w / 2, h * 0.56, 88, '#23395d', { peso: 800, alinear: 'center' }); }, { side: THREE.DoubleSide });
export function cvPlaca() { const f = (z, y) => [cola(0, y)[0] + 3.4, y, z]; const d = new Moto().lamina(PLACA(), rect(30, 15, 0.8, 0, 63), f, { canto: 0.3, paso: 40, dentro: TRAS }); for (const [z, y] of [[-9, 69], [9, 69], [-9, 57], [9, 57]]) d.cil(C.acero, 0.5, 0.4, [f(z, y)[0] - 0.2, y, z], 'x', 12); return d; }
export function cvLetrasTras() { return new Moto().lamina(LETRAS('nombre-atras', 40, 3.6, 'rgba(5,14,32,.82)', 'rgba(255,255,255,.3)'), contorno([[-26, 77], [26, 77], [26, 81.4], [-26, 81.4]], 0.1), (q, y) => { const p = cola(q, y); return [p[0] - 0.1, p[1], p[2]]; }, { canto: 0, paso: 3, dentro: TRAS }); }
export function cvTercerStop() { return new Moto().lamina(C.plastico, contorno([[-10.4, 0], [10.4, 0], [9.6, 1], [-9.6, 1]].map(([q, t]) => [q, colaV(0) - 5.6 + t * 4.4]), 0.8), cola, { paso: 2, canto: 2, alza: 0.15, dentro: TRAS }).lamina(C.rojoLente, contorno([[-9.6, 0.12], [9.6, 0.12], [9, 0.88], [-9, 0.88]].map(([q, t]) => [q, colaV(0) - 5.6 + t * 4.4]), 0.6), cola, { paso: 2, canto: 0.6, alza: 0.5, dentro: TRAS }); }
export const cvReversa = par(() => { const z = 27.6; return new Moto().lamina(C.blancoLente, contorno([[zQ(z + 5, 27), 24.4], [zQ(z + 16, 27), 24.4], [zQ(z + 15, 27), 28.6], [zQ(z + 5, 27), 28.6]], 0.8), cola, { paso: 3, canto: 1, alza: 0.2, dentro: TRAS }); });
export const cvRanuras = par(() => { const d = new Moto(); for (const y of [21.4, 23.8, 26.2]) d.tubo(C.negroMate, tira(10, (t) => { const p = colaD(56 + 40 * t, y); return [p[0] - 0.05, p[1], p[2] + 0.05]; }), 0.45, 24, 6); return d; });
export function cvDifusor() { return new Moto().suave(C.plastico, [26, 1, 96], [-196, 20.4, 0], 0.4, [0, 0, -9]).suave(C.plastico, [1, 12, 52], [-207, 27, 0], 0.4); }
export const cvTapaGasolina = par(() => { const cx = -122, cy = vL(-122, 87), ov = (r) => new THREE.Shape(tira(35, (t) => new THREE.Vector2(cx + Math.cos(t * 6.1) * r, cy + Math.sin(t * 6.1) * r))); return new Moto().lamina(C.pintura, ov(8), lado, { paso: 3, canto: 1, alza: 0.16, dentro: TRAS }).tubo(C.negroMate, tira(36, (t) => lado(cx + Math.cos(t * 6.283) * 8.15, cy + Math.sin(t * 6.283) * 8.15)), 0.13, 70, 5); });
export const cvBisagraPuerta = par((y) => new Moto().suave(C.chasis, [5, 5, 1.4], [61, y, 66], 0.3).suave(C.chasis, [5, 5, 1.4], [56, y, 69], 0.3).cil(C.galvanizado, 0.8, 6, [58.8, y, 68.4], 'y', 16));
export const cvBisagraCofre = par(() => new Moto().suave(C.chasis, [14, 1.2, 3], [84, cofreY(84, 54) - 3.8, 54], 0.4).suave(C.chasis, [3, 7, 1.6], [77, cofreY(84, 54) - 7, 54], 0.4).cil(C.galvanizado, 0.8, 4, [77, cofreY(84, 54) - 4, 54], 'z', 16));
export const cvBisagraLuneta = par(() => new Moto().tubo(C.chasis, [[-60, 114, 34], [-66, 115.6, 34], [-74, 114.4, 34]], 1, 20, 10).cil(C.galvanizado, 1.2, 4, [-61, 113.6, 34], 'z', 16));
export const cvAmortiguador = par((largo, r = 0.95) => new Moto().cil(C.negroMate, r, largo * 0.56, [0, largo * 0.28, 0], 'y', 20).cil(C.aceroPulido, r * 0.48, largo * 0.46, [0, largo * 0.77, 0], 'y', 16).geo(C.zinc, new THREE.SphereGeometry(r * 0.9, 14, 10), [0, 0, 0]).geo(C.zinc, new THREE.SphereGeometry(r * 0.9, 14, 10), [0, largo, 0]));
export const cvPlumilla = (z0, largo, s = 1) => { const d = new Moto(), e = (z, v, h) => { const p = parabrisas(z, v); return [p[0] + h * 0.4, p[1] + h * 0.9, p[2]]; }; d.cil(C.plastico, 1.4, 3, e(z0, -3, 0.4), 'y', 20).tubo(C.negroMate, [e(z0, -3, 2), e(z0 + s * 8, 2, 2.4), e(z0 + s * largo * 0.5, 6.4, 2)], 0.55, 24, 8); return d.tubo(C.hule, tira(10, (t) => e(z0 + s * (1 + largo * t), 4 + 6 * t, 0.6)), 0.45, 40, 6).tubo(C.negroMate, tira(8, (t) => e(z0 + s * (5 + (largo - 8) * t), 4.4 + 5.2 * t, 1.3)), 0.3, 30, 6); };
export function cvAntena() { const p = [-178, cajuelaY(-184, 58), -60]; return new Moto().torno(C.negroMate, [[1.7, 0], [1.6, 0.8], [0.9, 1.4]], p, 'y', 24).cil(C.cromo, 0.32, 5, [p[0], p[1] + 3.4, p[2]], 'y', 12).geo(C.cromo, new THREE.SphereGeometry(0.5, 12, 8), [p[0], p[1] + 6, p[2]]); }
export function cvCaballetes() { const d = new Moto(); for (const x of [66, -64]) lados((s) => { const p = (y, w) => [[x + w, y, s * 62 + w], [x - w, y, s * 62 + w], [x - w, y, s * 62 - w], [x + w, y, s * 62 - w]]; d.piel(C.amarillo, [p(-10, 10), p(3, 4)]).cil(C.acero, 1.8, 7, [x, 6, s * 62], 'y', 18).suave(C.acero, [9, 1.6, 5], [x, 10, s * 62], 0.4); }); return d; }
export const cvForroTrasero = par(() => new Moto().lamina(C.alfombra, contorno([[-76, 66], [-76, 86], [-120, 88], [-168, 90], [-174, 78], [-174, 65]], 3), (x, y) => [x, y, 50 + 6 * suave((y - 72) / 14)], { paso: 8, canto: 0.8, dentro: [0, 60, 300] }));
