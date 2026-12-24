// Medidas del Kia Rio sedan 2017 (tercera generacion, UB), en centimetros. Ejes: +x adelante, +y arriba,
// +z lado derecho del conductor. y = 0 es el piso y x = 0 el centro entre los ejes.
// Oficiales (Kia, 2017): largo 436.9, ancho 172, alto 145.5, distancia entre ejes 257, trochas 151.9 y
// 152.4, voladizos 81.5 y 98.5, llantas 185/65 R15, motor de 77 x 85.44 mm. La carroceria sigue las fotos.
import * as THREE from 'three';
import { marco, rad } from './../moto/forma.js';
import { pintable } from './../pintura.js';
import { F, curva, suave } from './../santafe/medidas.js';

export { Moto, par, lados, redonda, curva, suave } from './../santafe/medidas.js';

const DOBLE = { side: THREE.DoubleSide };
const mat = (color, metalness, roughness, extra = {}) => new THREE.MeshStandardMaterial({ color, metalness, roughness, ...DOBLE, ...extra });
export const K = {
  ...F,
  pintura: pintable('krPintura', new THREE.MeshPhysicalMaterial({ color: '#c3c7ca', metalness: 0.55, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.06, ...DOBLE })),
  interior: mat('#33363a', 0, 0.8),            // plastico gris carbon de tablero y puertas
  interiorOscuro: mat('#202225', 0, 0.82),
  techoTela: mat('#b9b4a9', 0, 0.95),          // tapizado claro del techo y los pilares
  tela: mat('#303239', 0, 0.96),
  plataInt: mat('#a3a7ab', 0.6, 0.4),
  negroPiano: mat('#08090a', 0.2, 0.08),
  vidrioA: mat('#1b2225', 0.2, 0.05, { transparent: true, opacity: 0.66, depthWrite: false }),
  fondoFaro: mat('#8f979c', 0.75, 0.28),
  rinA: mat('#c9cdd0', 0.75, 0.34),
  rinNegro: mat('#2a2c2f', 0.4, 0.6),
  verdeAgua: mat('#3b8f63', 0, 0.5),
};

export const EJE = { del: 128.5, tras: -128.5, y: 31, z: 76 };
export const RASGO = 35.4;                     // radio de los arcos de las ruedas
export const MOTOR = [142, 41, 14];            // centro del cigueñal
export const DECK = 20.6;                      // del cigueñal a la cara superior del bloque
const enZ = (m, z) => new THREE.Matrix4().makeTranslation(0, 0, z).multiply(m);
export const INCLINA = 6;                      // el motor se acuesta un poco hacia la cabina
const kMotor = enZ(marco([MOTOR[0], MOTOR[1]], 0), MOTOR[2]);
const kCil = kMotor.clone().multiply(new THREE.Matrix4().makeRotationZ(rad(INCLINA)));
const valv = (x, g) => kCil.clone().multiply(new THREE.Matrix4().makeRotationZ(rad(g)).setPosition(x, DECK + 1.2, 0));
export const MARCOS_RIO = { kMotor, kCil, kAdm: valv(1.7, -17), kEsc: valv(-1.7, 17) };   // admision al frente

// ---------- Costados ----------
const PERFIL = curva([[16, 75.6], [22, 78], [30, 80.9], [42, 82.5], [56, 83.7], [70, 84.5], [80, 84.3], [88, 82.8], [96, 80.2], [104, 77.4], [112, 74.2], [122, 69.6], [132, 64.2], [141, 58.6]]);
export function ancho(x, y) {
  let z = PERFIL(y);
  if (x > 112) z -= (6.2 + 3 * suave((y - 72) / 24)) * ((x - 112) / 78) ** 2;
  if (x < -100) z -= (7.5 + 3 * suave((y - 88) / 26)) * ((-100 - x) / 100) ** 2;
  let b = 0;
  for (const c of [EJE.del, EJE.tras]) b = Math.max(b, 1.7 * suave((68 - Math.hypot(x - c, y - EJE.y)) / 30));
  if (y < 92) z += b * suave((94 - y) / 12);
  // Hundido de la parte baja de las puertas y pliegue que sube hacia el farol
  if (y < 92) z -= 1.5 * Math.exp(-(((y - 43 - 0.03 * (40 - x)) / 8.5) ** 2)) * (1 - b / 1.7);
  return z;
}
export const costado = (x, y) => [x, y, ancho(x, y)];
export const cintura = (x) => 100.8 - 0.099 * x;    // linea baja de las ventanas: sube hacia atras

export const LARGO = 110;                      // recorrido del centro al inicio del costado
export const NACE = 144, NACE_T = -170;        // donde el costado empieza a curvarse hacia cada punta
const NARIZ = curva([[14, 199], [20, 205.4], [30, 208.6], [42, 210], [52, 209.4], [62, 207], [70, 204.2], [77, 200.6], [82, 196.4], [87, 189], [92, 178], [98, 160]]);
const COLA = curva([[18, -209], [26, -218], [38, -224.5], [50, -227], [62, -226.6], [69, -225], [73, -221], [80, -218], [90, -216.8], [99, -217.2], [106, -219], [111, -220.6], [114, -219]]);
function punta(q, y, base, extremo, anchoDe, e) {
  const s = q < 0 ? -1 : 1, a = Math.abs(q), signo = Math.sign(extremo - base);
  if (a >= LARGO) { const x = base - signo * (a - LARGO); return [x, y, s * anchoDe(x, y)]; }
  const t = (1 - a / LARGO) * Math.PI / 2, c = Math.cos(t), v = Math.sin(t), r = (c ** e + v ** e) ** (-1 / e);
  return [base + (extremo - base) * v * r, y, s * anchoDe(base, y) * c * r];
}

// ---------- Cofre y guardabarros ----------
const COFRE = curva([[108, 102.2], [120, 101], [135, 98.8], [152, 95.4], [168, 91.2], [182, 86.8], [193, 82.6], [200, 79]]);
export const bordeCofre = curva([[90, 64], [112, 63.4], [135, 61], [155, 57], [175, 51.5], [190, 46], [200, 41]]);   // medio ancho del cofre
export const cofreY = (x, z) => COFRE(x) - 4.6 * (Math.abs(z) / 62) ** 2.2 - 0.7 * suave((Math.abs(z) - 36 + 0.06 * (190 - x)) / 7) * suave((198 - x) / 30);
export const cofre = (x, z) => [x, cofreY(x, z), z];
const H = 12, L = 21;                          // redondeo del guardabarros: alto y recorrido
const cierre = (v) => Math.min(1, Math.max(0, v)) * Math.PI / 2;
// Cierre redondeado que sale con la misma inclinacion que trae el costado; s y c: seno y coseno del avance.
const pend = (x, y) => (ancho(x, y) - ancho(x, y - 1));
const cerrar = (x, y, zh, h, s, c) => zh + (ancho(x, y) - zh) * c + pend(x, y) * h * s * c;
export function guarda(x, v) {                 // v: recorrido vertical; arriba se cierra contra el cofre
  const zh = bordeCofre(x) + 0.4, yb = cofreY(x, zh) - H;
  if (v <= yb) return [x, v, ancho(x, v)];
  const a = cierre((v - yb) / L);
  return [x, yb + H * Math.sin(a), cerrar(x, yb, zh, H, Math.sin(a), Math.cos(a))];
}
export const guardaV = (x) => cofreY(x, bordeCofre(x) + 0.4) - H + L;
const YN = cofreY(NACE, bordeCofre(NACE) + 0.4) - H;
function anchoAlto(x, y) {
  const zh = bordeCofre(NACE) + 0.4;
  const s = (y - YN) / H;
  return y <= YN ? ancho(x, y) : cerrar(x, YN, zh, H, s, Math.sqrt(Math.max(0, 1 - s * s)));
}
export const frente = (q, y) => punta(q, y, NACE, NARIZ(y), anchoAlto, 2.45);
export const NARIZ_V = (y) => (y <= YN ? y : YN + L * Math.asin(Math.min(1, (y - YN) / H)) / (Math.PI / 2));
export const nariz = (q, v) => frente(q, v <= YN ? v : YN + H * Math.sin(cierre((v - YN) / L)));

// ---------- Techo, vidrios y cola ----------
const TECHO = curva([[-112, 138.4], [-96, 141.6], [-70, 144.4], [-35, 145.5], [-5, 144.6], [14, 142.4], [26, 139.8]]);
export const techoW = curva([[-112, 50], [-90, 53.5], [-40, 56], [0, 55], [26, 52]]);
export const techo = (x, z) => [x, TECHO(x) - 3.6 * (Math.abs(z) / 56) ** 2.6, z];
export const ALTO_PB = 100;
export function parabrisas(z, v) {
  const t = v / ALTO_PB, c = (z / 70) ** 2;
  return [115 - 91 * t - 15 * c * (1 - 0.35 * t), 102.6 + 37.6 * t + 4 * Math.sin(Math.PI * t) - 1.6 * c, z];
}
export const parabrisasW = (v) => 69 - 17 * v / ALTO_PB;
export const ALTO_LU = 66;
export function luneta(z, v) {                 // vidrio trasero; v: recorrido desde arriba
  const t = v / ALTO_LU, c = (z / 58) ** 2;
  return [-109 - 61 * t + (7 + 8 * t) * c, 138.9 - 24 * t + 2 * Math.sin(Math.PI * t) - 2.6 * c, z];
}
export const lunetaW = (v) => 49 + 9 * v / ALTO_LU;
// Borde alto del costado trasero: larguero del techo, lado del vidrio y canto de la cajuela.
const E = (v) => luneta(lunetaW(v) + 0.8, v);
const BORDE = [[-222, 109.6, 55], [-205, 110.8, 57.4], [-180, 112.2, 58.8], E(62), E(48), E(34), E(20), E(6), [-92, 139, 54.6], [-60, 141.2, 56.4], [-20, 141.6, 56.6]];
export const bordeY = curva(BORDE.map(([x, y]) => [x, y])), bordeZ = curva(BORDE.map(([x, , z]) => [x, z]));
const HT = curva([[-222, 9], [-170, 11], [-140, 11], [-110, 8], [-90, 5], [-20, 5]]), LT = 17;
export function aleta(x, v) {                  // costado trasero; arriba se cierra contra el borde
  const zh = bordeZ(x), h = HT(x), yb = bordeY(x) - h;
  if (v <= yb) return [x, v, ancho(x, v)];
  const a = cierre((v - yb) / LT);
  return [x, yb + h * Math.sin(a), cerrar(x, yb, zh, h, Math.sin(a), Math.cos(a))];
}
export const aletaV = (x) => bordeY(x) - HT(x) + LT;
const HC = HT(NACE_T), YT = bordeY(NACE_T) - HC, ZT = bordeZ(NACE_T);
const anchoCola = (x, y) => { const s = (y - YT) / HC; return y <= YT ? ancho(x, y) : cerrar(x, YT, ZT, HC, s, Math.sqrt(Math.max(0, 1 - s * s))); };
export const cola = (q, y) => punta(q, y, NACE_T, COLA(y), anchoCola, 2.9);
export const COLA_V = (y) => (y <= YT ? y : YT + LT * Math.asin(Math.min(1, (y - YT) / HC)) / (Math.PI / 2));
export const colaV = (q, v) => cola(q, v <= YT ? v : YT + HC * Math.sin(cierre((v - YT) / LT)));
const CAJUELA = curva([[-222, 112.2], [-216, 112.9], [-204, 113.4], [-185, 114.2], [-166, 115.4]]);
export const cajuela = (x, z) => [x, CAJUELA(x) - 2.4 * (Math.abs(z) / 58) ** 2.4, z];

// q que corresponde a un punto z de la punta, o a un x del costado.
export function qDe(f, z, y) {
  let a = 0, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (f(m, y)[2] < Math.abs(z)) a = m; else b = m; }
  return Math.sign(z) * a;
}
export function qX(f, x, y) {
  const s = f === cola ? -1 : 1, base = f === cola ? NACE_T : NACE;
  if (s * x <= s * base) return LARGO + s * (base - x);
  let a = 20, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (s * f(m, y)[0] > s * x) a = m; else b = m; }
  return a;
}

// ---------- Piso ----------
export const TRAMOS = { del: [92, 8, 24, 23], cen: [8, -58, 23, 24], tras: [-58, -208, 43, 41] };
export const pisoY = (tramo, x, z) => {        // altura del piso, con el tunel central
  const [x0, x1, y0, y1] = TRAMOS[tramo], a = Math.abs(z), y = y0 + (y1 - y0) * (x - x0) / (x1 - x0);
  if (tramo === 'tras') return y - 14 * suave((32 - Math.hypot(x + 176, z)) / 3) + 2 * suave((a - 48) / 5);   // pozo del repuesto
  return y + 12 * suave((14 - a) / 6) + 4 * suave((a - 64) / 5);
};

// Lugar y giro para apoyar una pieza sobre la punta f, hundida k.
export const asentar = (f, q, y, k, mira = 1) => { const p = f(q, y), a = f(q - 1, y), b = f(q + 1, y), g = Math.atan2(a[0] - b[0], b[2] - a[2]); return [[p[0] - Math.cos(g) * k, y, p[2] - Math.sin(g) * k], [0, -g * mira * 180 / Math.PI, 0]]; };
