// Medidas del Chevrolet Corvette 1998 (C5) cupé, en centimetros. Ejes: +x adelante, +y arriba,
// +z lado derecho del conductor. y = 0 es el piso y x = 0 el centro entre los ejes.
// De fabrica: distancia entre ejes 265.4, largo 456.4, ancho 186.9, alto 121.2, trochas 157.5 y 157.7,
// llantas 245/45 ZR17 y 275/40 ZR18, motor de 99 x 92 mm. La carroceria sigue las fotos de referencia.
import * as THREE from 'three';
import { rad } from './../moto/forma.js';
import { pintable } from './../pintura.js';
import { F, Moto as MotoBase, curva, suave } from './../santafe/medidas.js';

export { par, lados, redonda, curva, suave } from './../santafe/medidas.js';

const DOBLE = { side: THREE.DoubleSide };
const mat = (color, metalness, roughness, extra = {}) => new THREE.MeshStandardMaterial({ color, metalness, roughness, ...DOBLE, ...extra });
export const C = {
  ...F,
  pintura: pintable('cvPintura', new THREE.MeshPhysicalMaterial({ color: '#0f56b8', metalness: 0.5, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.05, ...DOBLE })),
  interior: pintable('cvInterior', mat('#26282b', 0, 0.8)),        // plastico de tablero y puertas
  interiorOscuro: mat('#1b1d20', 0, 0.8),
  piel: pintable('cvPiel', mat('#222428', 0, 0.6)),                // cuero de los asientos
  alfombra: pintable('cvAlfombra', mat('#232528', 0, 1)),
  smc: mat('#3a3d40', 0, 0.85),                // panel compuesto sin pintar, por dentro
  compuesto: mat('#5d574a', 0, 0.9),           // piso de fibra con nucleo de balsa
  balsa: mat('#c9a878', 0, 0.95),
  resorteC: mat('#57604a', 0, 0.55),           // resorte de fibra de vidrio
  vidrioA: mat('#1b2428', 0.2, 0.04, { transparent: true, opacity: 0.58, depthWrite: false }),
  vidrioOsc: mat('#141b1e', 0.25, 0.04, { transparent: true, opacity: 0.74, depthWrite: false }),
  rinA: mat('#c4c8cb', 0.8, 0.28),
  nailon: mat('#17191b', 0.05, 0.5),
  inox: mat('#b9b2a6', 0.85, 0.32),
  negroPiano: mat('#08090a', 0.2, 0.1),
  ledRojo: mat('#a80d14', 0.1, 0.18, { emissive: '#5a0508', emissiveIntensity: 0.6 }),
  amarilloC: mat('#e0b414', 0, 0.45),
};

// La pintura brillante marca cualquier cambio brusco: en ella la inclinacion se mide en un tramo mas largo.
export class Moto extends MotoBase {
  lamina(material, forma, f, opciones) { return super.lamina(material, forma, f, { e: material === C.pintura ? 3 : 0.4, ...opciones }); }
}

export const EJE = { del: 132.7, tras: -132.7, y: 32.6, yt: 33.9, z: 78.8 };
export const RASGO = 36.4, RASGO_T = 38;       // radio de los arcos de las ruedas
export const MOTOR = [114, 37];                // centro del cigueñal
export const DECK = 23.47;                     // del cigueñal a la cara superior del bloque
export const VALV = 15;                        // inclinacion de las valvulas respecto al cilindro
export const CAJA = [-63, 36];                 // frente de la caja de cambios, atras del tubo de torsion
// Marcos: dentro de ellos +z mira al frente del auto, +y arriba y +x a la izquierda del conductor.
const largo = ([x, y]) => new THREE.Matrix4().makeRotationY(Math.PI / 2).setPosition(x, y, 0);
const girado = (m, g) => m.clone().multiply(new THREE.Matrix4().makeRotationZ(rad(g)));
const vMotor = largo(MOTOR);
const valvula = (g, a) => girado(vMotor, g).multiply(new THREE.Matrix4().makeRotationZ(rad(-a * VALV)).setPosition(-a, DECK + 1.2, 0));
export const MARCOS_CORVETTE = {
  vMotor,
  vValIzq: valvula(-45, -1), vValDer: valvula(45, 1),            // y a lo largo de las valvulas
  vIzq: girado(vMotor, -45), vDer: girado(vMotor, 45),   // y a lo largo de los cilindros de cada bancada
  vCaja: largo(CAJA), vDif: new THREE.Matrix4().makeTranslation(EJE.tras, EJE.yt, 0),
};

// ---------- Costados ----------
const CUERPO = curva([[12, 80], [18, 83.6], [28, 86.8], [40, 88.4], [54, 89.2], [66, 89.2], [76, 88.5], [90, 86.6]]);
const PLANTA = curva([[-228, -3], [-180, 2], [-152, 4], [-122, 4.1], [-85, 1.8], [-35, -1.4], [15, -2.6], [60, -1.2], [98, 1.4], [130, 2], [150, 0.4], [190, -6]]);
export const costadoLiso = (x, y) => CUERPO(y) + PLANTA(x);
// Borde de la salida de aire detras de la rueda delantera. Hacia atras el costado va hundido.
export const SALIDA = curva([[22, 91], [34, 90.4], [46, 87.6], [56, 82.6], [64, 75], [69, 66]]);
const hundido = (x, y) => 6.2 * suave((x + 62) / 140) ** 1.2 * suave((y - 23) / 14) * suave((67.5 - 0.03 * x - y) / 8);
export const ancho = (x, y) => costadoLiso(x, y) - hundido(x, y);

// ---------- Cofre ----------
const CENTRO = curva([[56, 90.2], [84, 88.9], [105, 87], [130, 83.4], [155, 77.8], [180, 70.6], [200, 63.4], [212, 58.6], [226, 52]]);
const CAIDA = curva([[56, 1.2], [90, 2.4], [130, 5], [160, 6.6], [200, 5.4]]);
const LOMO = curva([[60, 0.2], [95, 2.4], [130, 4.8], [160, 3.8], [185, 1.6], [208, 0]]);   // guardabarros mas alto que el cofre
export const cofreY = (x, z) => { const a = Math.abs(z); return CENTRO(x) - CAIDA(x) * (a / 64) ** 2 + LOMO(x) * Math.exp(-(((a - 61) / 15) ** 2)); };
export const cofre = (x, z) => [x, cofreY(x, z), z];

// ---------- Linea del hombro: donde el costado se cierra contra el cofre, las ventanas o la cola ----------
const COLA_ALTA = curva([[-228, 95.8], [-218, 95.9], [-200, 95.7], [-178, 96.6]]);
export const cajuelaY = (x, z) => COLA_ALTA(x) - 1.7 * (Math.abs(z) / 66) ** 2.4;
export const cajuela = (x, z) => [x, cajuelaY(x, z), z];
export const bordeZ = curva([[-228, 60], [-180, 68], [-140, 72.4], [-100, 74.4], [-62, 75], [0, 74.7], [40, 74], [62, 72.6], [85, 69], [110, 66.4], [135, 64.4], [152, 62.6]]);
const HOMBRO = curva([[-180, cajuelaY(-180, 68)], [-140, 93.6], [-100, 91.2], [-62, 89.8], [-20, 89.1], [30, 88.9], [62, cofreY(62, 72.6)]]);
export const bordeY = (x) => (x >= 62 ? cofreY(x, bordeZ(x)) : x <= -180 ? cajuelaY(x, bordeZ(x)) : HOMBRO(x));
const ALTO = curva([[-228, 10], [-180, 15], [-130, 15], [-85, 12], [-62, 11], [30, 11], [62, 12], [90, 15], [130, 19], [152, 20]]);
const CIERRE = curva([[-228, 88], [-180, 88], [-120, 74], [-62, 64], [40, 64], [66, 78], [88, 88], [152, 88]]);
export const ladoV = (x) => bordeY(x) + 0.4 * ALTO(x);     // recorrido v en la linea del hombro
export const vidrioZ = (x, y) => { const h = y - bordeY(x), q = h / 25.5; return bordeZ(x) - 0.79 * h + 6 * q * (1 - q); };
export const ventana = (x, y) => [x, y, vidrioZ(x, y)];
function cerrar(x, v, w) {
  const h = ALTO(x), Y = bordeY(x), yb = Y - h, V = Y + 0.4 * h;
  if (v <= yb) return [x, v, w(x, v)];
  if (v >= V) { const y = Y + v - V; return [x, y, vidrioZ(x, y)]; }
  const A = rad(CIERRE(x)), a = (v - yb) / (1.4 * h) * A, z0 = w(x, yb);
  const u = a / A, m = (z0 - w(x, yb - 0.5)) * 2 * 1.4 * h;   // m: sigue la inclinacion del costado
  return [x, yb + h * Math.sin(a) / Math.sin(A), z0 + m * u * (1 - u) ** 2 + (bordeZ(x) - z0) * (1 - Math.cos(a)) / (1 - Math.cos(A))];
}
export const lado = (x, v) => cerrar(x, v, ancho);           // costado con la parte hundida
export const ladoLiso = (x, v) => cerrar(x, v, costadoLiso);
export const vDe = (x, y) => ladoV(x) + y - bordeY(x);       // v de una altura por encima del hombro

// ---------- Puntas: nariz y cola ----------
export const LARGO = 110, NACE = 150, NACE_T = -182;         // recorrido del centro al costado y donde empieza cada curva
const NARIZ = curva([[10, 212], [16, 219], [24, 225.6], [33, 229.6], [42, 231.4], [50, 230.2], [58, 226]]);
const COLA = curva([[16, -203], [24, -209], [34, -214.6], [48, -219.6], [62, -222.8], [76, -224.6], [86, -224.9], [93, -224.2], [97, -223]]);
const plano = (q, base, extremo, w, e) => {
  const s = q < 0 ? -1 : 1, t = (1 - Math.min(1, Math.abs(q) / LARGO)) * Math.PI / 2, c = Math.cos(t), v = Math.sin(t), r = (c ** e + v ** e) ** (-1 / e);
  return [base + (extremo - base) * v * r, s * w * c * r];
};
// Pared de la punta hasta yb y luego un cierre redondeado contra la superficie de arriba.
const punta = ({ base, extremo, e, y0, tope, arriba }) => {
  const s = Math.sign(extremo(50) - base), ys = bordeY(base) - ALTO(base), Ls = 1.4 * ALTO(base), P1 = (q) => { const [x, z] = plano(q, base, tope, bordeZ(base), e); return [x, arriba(x, z), z]; }, L0 = (P1(0)[1] - y0) * 1.7;
  const yb = (q) => y0 + (ys - y0) * (Math.min(LARGO, Math.abs(q)) / LARGO) ** 2.2, L = (q) => L0 + (Ls - L0) * Math.min(LARGO, Math.abs(q)) / LARGO;
  const pared = (q, y) => { const [x, z] = plano(q, base, extremo(y), costadoLiso(base, y), e); return [x, y, z]; };
  const f = (q, v) => {
    const a = Math.abs(q), k = q < 0 ? -1 : 1;
    if (a >= LARGO) { const p = ladoLiso(base - s * (a - LARGO), v); return [p[0], p[1], p[2] * k]; }
    const b = yb(q); if (v <= b) return pared(q, v);
    const g = Math.min(1, (v - b) / L(q)) * Math.PI / 2, p = pared(q, b), t = P1(q);
    return [p[0] + (t[0] - p[0]) * (1 - Math.cos(g)), b + (t[1] - b) * Math.sin(g), p[2] + (t[2] - p[2]) * (1 - Math.cos(g))];
  };
  return { f, pared, tope: P1, topeV: (q) => (Math.abs(q) >= LARGO ? ladoV(base - s * (Math.abs(q) - LARGO)) : yb(q) + L(q)) };
};
const FRENTE = punta({ base: NACE, extremo: NARIZ, e: 2.25, y0: 49, tope: 209, arriba: cofreY });
const ATRAS = punta({ base: NACE_T, extremo: COLA, e: 2.9, y0: 90, tope: -220.4, arriba: cajuelaY });
export const nariz = FRENTE.f, narizTope = FRENTE.tope, narizV = FRENTE.topeV;
export const cola = ATRAS.f, colaTope = ATRAS.tope, colaV = ATRAS.topeV;
// q de un punto z de la punta a la altura v, o de una x del costado.
export function qZ(f, z, v) {
  let a = 0, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (f(m, v)[2] < Math.abs(z)) a = m; else b = m; }
  return Math.sign(z) * a;
}
export function qX(f, x, v) {
  const s = f === cola ? -1 : 1, base = f === cola ? NACE_T : NACE;
  if (s * x <= s * base) return LARGO + s * (base - x);
  let a = 20, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (s * f(m, v)[0] > s * x) a = m; else b = m; }
  return a;
}

// ---------- Vidrios y techo ----------
// Medio ancho en que una superficie toca el plano de las ventanas.
const topa = (f) => { let a = 30, b = 75; for (let i = 0; i < 30; i++) { const m = (a + b) / 2, p = f(m); if (vidrioZ(p[0], p[1]) > m) a = m; else b = m; } return a; };
const tabla = (n, max, f) => { const t = Array.from({ length: n + 1 }, (_, i) => [max * i / n, f(max * i / n)]); return curva(t); };
export const ALTO_PB = 84, ALTO_LU = 114;
export function parabrisas(z, v) {
  const t = v / ALTO_PB, c = (z / 73) ** 2;
  return [80 - 79 * t - (25 - 13 * t) * c, 88.8 + 29.4 * t + 2.2 * Math.sin(Math.PI * t) - (7.4 * t - 0.4) * c, z];
}
export const parabrisasW = tabla(12, ALTO_PB, (v) => topa((z) => parabrisas(z, v)));
const TECHO = curva([[-68, 119.1], [-50, 120.7], [-30, 121.2], [-12, 120], [2, 118.1]]);
export const techo = (x, z) => [x, TECHO(x) - 5.6 * (Math.abs(z) / 54) ** 2.4, z];
export const techoW = (() => { const t = tabla(10, 76, (u) => topa((z) => techo(u - 72, z))); return (x) => t(x + 72); })();
const LUNETA = curva([[-180, 96.8], [-150, 104.4], [-120, 111], [-92, 116], [-66, 119.2]]);
export function luneta(z, v) {                 // vidrio de la compuerta; v: recorrido desde arriba
  const t = v / ALTO_LU, a = Math.abs(z) / 60, x = -67 - 111 * t + (2 + 13 * t) * a * a;
  return [x, LUNETA(x) - (5.8 - 3.4 * t) * a ** 2.3, z];
}
export const lunetaW = tabla(14, ALTO_LU, (v) => topa((z) => luneta(z, v)));

// Lugar y giro para apoyar una pieza sobre la punta f, hundida k.
export const asentar = (f, q, y, k, mira = 1) => { const p = f(q, y), a = f(q - 1, y), b = f(q + 1, y), g = Math.atan2(a[0] - b[0], b[2] - a[2]); return [[p[0] - Math.cos(g) * k, p[1], p[2] - Math.sin(g) * k], [0, -g * mira * 180 / Math.PI, 0]]; };
