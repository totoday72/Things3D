// Medidas del Kia Rio hatchback 2017 (cuarta generacion, YB), en centimetros. Ejes: +x adelante, +y arriba,
// +z lado derecho del conductor. y = 0 es el piso. El eje delantero esta en el mismo lugar que en el sedan
// (rio/medidas.js), para compartir la mecanica; el trasero queda 1 cm mas atras.
// Oficiales (Kia, 2017): largo 406.5, ancho 172.5, alto 145, distancia entre ejes 258, trochas 151.8 y
// 152.4, voladizos 83 y 65.5, motor de 72 x 84 mm. La carroceria sigue las fotos.
import * as THREE from 'three';
import { contorno } from './../moto/forma.js';
import { pintable } from './../pintura.js';
import { K, EJE as EJE_UB, pisoY as pisoUB, TRAMOS as TRAMOS_UB, curva, suave } from './../rio/medidas.js';

export { Moto, par, lados, redonda, curva, suave, parabrisas, parabrisasW, ALTO_PB, asentar } from './../rio/medidas.js';

const DOBLE = { side: THREE.DoubleSide };
export const Y = {
  ...K,
  pintura: pintable('kyPintura', new THREE.MeshPhysicalMaterial({ color: '#eceeed', metalness: 0, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.06, ...DOBLE })),
  rinA: new THREE.MeshStandardMaterial({ color: '#c3c7ca', metalness: 0.75, roughness: 0.32, ...DOBLE }),
  tambor: new THREE.MeshStandardMaterial({ color: '#4b4e51', metalness: 0.6, roughness: 0.6, ...DOBLE }),
  fondoOscuro: new THREE.MeshStandardMaterial({ color: '#30353a', metalness: 0.6, roughness: 0.34, ...DOBLE }),
  mica: new THREE.MeshPhysicalMaterial({ color: '#dfe6ea', metalness: 0, roughness: 0.03, clearcoat: 1, transparent: true, opacity: 0.16, depthWrite: false, ...DOBLE }),
  rojoFarol: new THREE.MeshPhysicalMaterial({ color: '#74070d', metalness: 0.1, roughness: 0.16, clearcoat: 1, emissive: '#3a0205', emissiveIntensity: 0.5, ...DOBLE }),
  humo: new THREE.MeshStandardMaterial({ color: '#4a0a0e', metalness: 0.1, roughness: 0.12, ...DOBLE }),
};

export const EJE = { ...EJE_UB, tras: -129.5 };
export const RASGO = 35.4;                     // radio de los arcos de las ruedas

// ---------- Costados ----------
const PERFIL = curva([[16, 76.4], [22, 79], [30, 81.6], [42, 83.2], [56, 84.3], [70, 84.9], [80, 84.7], [88, 83.6], [96, 81], [104, 77.8], [112, 74.2], [122, 69.5], [132, 64.4], [141, 59.4]]);
const hombro = (x) => 88.4 - 0.028 * x;        // pliegue de los costados, bajo las manijas
export function ancho(x, y) {
  let z = PERFIL(y);
  if (x > 112) z -= (6.2 + 3 * suave((y - 72) / 24)) * ((x - 112) / 78) ** 2;
  if (x < -95) z -= (7 + 4.5 * suave((y - 92) / 34)) * ((-95 - x) / 90) ** 2;
  let b = 0;
  for (const c of [EJE.del, EJE.tras]) b = Math.max(b, 1.4 * suave((68 - Math.hypot(x - c, y - EJE.y)) / 30));
  if (y < 92) z += b * suave((94 - y) / 12);
  z += 0.7 * suave((hombro(x) + 1.2 - y) / 2.4) * suave((y - 66) / 16) - 0.35;
  if (y < 92) z -= 1.6 * Math.exp(-(((y - 44 - 0.05 * (40 - x)) / 8) ** 2)) * (1 - b / 1.4);
  return z;
}
export const costado = (x, y) => [x, y, ancho(x, y)];
export const cintura = (x) => 101.4 - 0.05 * x;     // linea baja de las ventanas

export const LARGO = 110, NACE = 144;          // recorrido del centro al inicio del costado, y donde este se curva hacia el frente
const NARIZ = curva([[14, 199], [20, 206], [30, 209.8], [42, 211.5], [52, 211.2], [62, 209.2], [70, 206.8], [77, 204], [81.1, 201], [82.2, 197.5], [83.3, 193.8], [85.1, 186.2], [87.3, 176.1], [89.5, 165.3], [90.9, 157.1], [92, 148.6], [92.7, 144.6], [98, 144.4]]);
function punta(q, y, base, extremo, anchoDe, e) {
  const s = q < 0 ? -1 : 1, a = Math.abs(q), signo = Math.sign(extremo - base);
  if (a >= LARGO) { const x = base - signo * (a - LARGO); return [x, y, s * anchoDe(x, y)]; }
  const t = (1 - a / LARGO) * Math.PI / 2, c = Math.cos(t), v = Math.sin(t), r = (c ** e + v ** e) ** (-1 / e);
  return [base + (extremo - base) * v * r, y, s * anchoDe(base, y) * c * r];
}

// ---------- Cofre y guardabarros ----------
const COFRE = curva([[108, 102.2], [120, 101.1], [135, 99.2], [152, 96.2], [168, 92.4], [182, 88.4], [193, 84.6], [201, 81.4]]);
export const bordeCofre = curva([[90, 64], [112, 63.4], [135, 61.4], [155, 58], [175, 53], [190, 47], [200, 41]]);   // medio ancho del cofre
export const cofreY = (x, z) => COFRE(x) - 4.4 * (Math.abs(z) / 62) ** 2.3 - 0.9 * suave((Math.abs(z) - 33 + 0.1 * (190 - x)) / 6) * suave((200 - x) / 30);
export const cofre = (x, z) => [x, cofreY(x, z), z];
const H = 12, L = 21;                          // redondeo del guardabarros: alto y recorrido
const cierre = (v) => Math.min(1, Math.max(0, v)) * Math.PI / 2;
// Cierre redondeado que sale con la misma inclinacion que trae el costado; s y c: seno y coseno del avance.
const cerrar = (x, y, zh, h, s, c) => zh + (ancho(x, y) - zh) * c + (ancho(x, y) - ancho(x, y - 1)) * h * s * c;
export function guarda(x, v) {                 // v: recorrido vertical; arriba se cierra contra el cofre
  const zh = bordeCofre(x) + 0.4, yb = cofreY(x, zh) - H;
  if (v <= yb) return [x, v, ancho(x, v)];
  const a = cierre((v - yb) / L);
  return [x, yb + H * Math.sin(a), cerrar(x, yb, zh, H, Math.sin(a), Math.cos(a))];
}
export const guardaV = (x) => cofreY(x, bordeCofre(x) + 0.4) - H + L;
const YN = cofreY(NACE, bordeCofre(NACE) + 0.4) - H;
export const TOPE_N = YN + H - 0.05;           // hasta donde llega la superficie del frente
function anchoAlto(x, y) {
  const zh = bordeCofre(NACE) + 0.4, s = (y - YN) / H;
  return y <= YN ? ancho(x, y) : cerrar(x, YN, zh, H, s, Math.sqrt(Math.max(0, 1 - s * s)));
}
export const frente = (q, y) => punta(q, y, NACE, NARIZ(y), anchoAlto, 2.45);
export const NARIZ_V = (y) => (y <= YN ? y : YN + L * Math.asin(Math.min(1, (y - YN) / H)) / (Math.PI / 2));
export const nariz = (q, v) => frente(q, v <= YN ? v : YN + H * Math.sin(cierre((v - YN) / L)));

// ---------- Techo y cola ----------
const TECHO = curva([[-172, 135.2], [-150, 138.6], [-125, 141.2], [-96, 143.2], [-66, 144.6], [-35, 145], [-5, 144.4], [14, 142.4], [26, 139.8]]);
export const techoW = curva([[-172, 47.6], [-150, 49.6], [-125, 52], [-90, 54.4], [-40, 56], [0, 55], [26, 52]]);
export const techo = (x, z) => [x, TECHO(x) - 3.4 * (Math.abs(z) / 56) ** 2.6, z];
export const FIN_TECHO = -149;                 // donde termina el techo y empieza el aleron del porton
// Una sola superficie para la defensa, el porton, su vidrio y las esquinas: q es el recorrido desde el centro.
export const COLA = curva([[16, -180], [24, -187.6], [34, -193], [46, -195], [56, -194.8], [66, -193.2], [73, -191], [80, -190], [90, -189], [98, -187.2], [104, -184.6], [112, -179.8], [122, -173], [132, -166], [140, -160]]);
export const FONDO = 46;                       // lo que mide la esquina a lo largo
export const cola = (q, y) => punta(q, y, COLA(y) + FONDO, COLA(y), ancho, 2.7);

// q que corresponde a un punto z de la punta, o a un x del costado.
export function qDe(f, z, y) {
  let a = 0, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (f(m, y)[2] < Math.abs(z)) a = m; else b = m; }
  return Math.sign(z) * a;
}
export function qX(f, x, y) {
  const s = f === cola ? -1 : 1, base = f === cola ? COLA(y) + FONDO : NACE;
  if (s * x <= s * base) return LARGO + s * (base - x);
  let a = 20, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (s * f(m, y)[0] > s * x) a = m; else b = m; }
  return a;
}

// ---------- Piso ----------
export const TRAMOS = { ...TRAMOS_UB, tras: [-58, -182, 43, 41] };
export const POZO = -151;                      // centro del hueco de la llanta de repuesto
export const pisoY = (tramo, x, z) => {
  if (tramo !== 'tras') return pisoUB(tramo, x, z);
  const [x0, x1, y0, y1] = TRAMOS.tras, y = y0 + (y1 - y0) * (x - x0) / (x1 - x0);
  return y - 14 * suave((31.4 - Math.hypot(x - POZO, z)) / 3) + 2 * suave((Math.abs(z) - 48) / 5);
};

// ---------- Ayudas para los contornos ----------
export const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
export const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(10).reverse());
export const encoge = (pts, k, [cx, cy]) => pts.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k]);
export const ATRAS = [-110, 70, 0];            // puntos interiores: hacia donde mira cada lamina
export const zC = (z, y) => [qDe(cola, z || 0.001, y), y];
export const xC = (x, y) => [qX(cola, x, y), y];
// Medio ancho del porton por afuera, segun la altura.
export const bordePorton = (y) => { const t = [[74.4, 47], [80, 50.4], [86, 52], [94, 53.6], [102, 56], [107, 56.6], [115, 54.4], [125, 51], [136, 46.6]]; let i = 0; while (i < t.length - 2 && y > t[i + 1][0]) i++; const [a, b] = [t[i], t[i + 1]]; return a[1] + (b[1] - a[1]) * (y - a[0]) / (b[0] - a[0]); };
export const filo = (y, k = 0.35) => zC(bordePorton(y) + k, y);
