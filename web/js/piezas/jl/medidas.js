// Medidas del Jeep Wrangler Rubicon 2026 (JL, cuatro puertas), en centimetros. Mismos ejes que el JK de
// jeep/medidas.js: el eje delantero queda en el mismo lugar y todo lo de atras se corre LARGO hacia atras.
// El piso esta en y = PISO, porque las llantas son mas altas. Oficiales (Stellantis, 2026): 478.5 de largo con
// el repuesto, 187.7 de ancho, 186.8 de alto, 300.8 entre ejes, trochas 163.6, llantas LT285/70 R17.
import * as THREE from 'three';
import { pintable } from './../pintura.js';
import * as jk from './../jeep/medidas.js';

export { Moto, curva, suave, par, lados, redonda, ancho, costado, CINTURA, dobla as doblaJK, cofreW } from './../jeep/medidas.js';
const { curva, suave, ancho, CINTURA } = jk;
const DOBLE = { side: THREE.DoubleSide };
const mat = (color, metalness, roughness, extra = {}) => new THREE.MeshStandardMaterial({ color, metalness, roughness, ...DOBLE, ...extra });
export const J = {
  ...jk.J,
  grisNeutro: mat('#7f8386', 0.55, 0.42),       // biseles de la parrilla y de las defensas
  rojoGancho: mat('#c3141b', 0.1, 0.38),
  techoNegro: pintable('jlTecho', mat('#191a1c', 0.05, 0.74)),
  banda: pintable('jlBanda', mat('#2a2b2d', 0, 0.66)),   // franja acolchada del tablero
  ledBlanco: mat('#f6fbff', 0, 0.2, { emissive: '#dcecff', emissiveIntensity: 0.7 }),
  ledRojo: mat('#d3121b', 0, 0.25, { emissive: '#ff1a22', emissiveIntensity: 0.55 }),
  ledAmbar: mat('#ff9a2a', 0, 0.25, { emissive: '#ff7a00', emissiveIntensity: 0.35 }),
};

export const LARGO = 58.5;                      // lo que crece entre ejes respecto al JK de dos puertas
export const PISO = -1.5;
export const EJE = { del: 121.15, tras: 121.15 - 300.8, y: 40, z: 81.8 };
export const RA = 21.59, RL = 41.5, ZC = -1.2; // rin de 17 pulgadas, llanta y centro de la rueda desde la maza

// La transferencia va detras de una caja mas larga: su marco es el del motor, corrido hacia atras.
export const CORRE_T = 14;
const jlTransf = jk.MARCOS_JEEP.jMotor.clone().multiply(new THREE.Matrix4().makeTranslation(0, 0, -CORRE_T));
export const MARCOS_JL = { jlTransf };

// ---------- Superficies de la carroceria ----------
export const atrasX = (y) => jk.atrasX(y) - LARGO;
export function esquina(q, y) { // q avanza hacia atras y, pasada la esquina, hacia el centro
  if (q <= jk.dobla(y) + LARGO) return [-q, y, ancho(-150, y)];
  const p = jk.esquina(q - LARGO, y); return [p[0] - LARGO, p[1], p[2]];
}
export const qAtras = (z, y) => jk.qAtras(z, y) + LARGO;

const TECHO = curva([[-238, 180], [-226, 182.6], [-170, 185], [-110, 185.3], [-50, 184.4], [-10, 182.2], [18, 178.6], [34, 175.4]]);
const RT = 8;
export function techo(x, s) { // s va del centro al canto y baja por el costado
  const w = ancho(x, 172) - RT, y = TECHO(x) - 1.4 * (Math.min(Math.abs(s), w) / w) ** 2.4, g = s < 0 ? -1 : 1, a = Math.abs(s) - w;
  if (a <= 0) return [x, y, s];
  if (a < RT * Math.PI / 2) return [x, y - RT + Math.cos(a / RT) * RT, g * (w + Math.sin(a / RT) * RT)];
  const h = y - RT - (a - RT * Math.PI / 2); return [x, h, g * ancho(x, h)];
}
export const techoS = (x, y) => { const w = ancho(x, 172) - RT; return w + RT * Math.PI / 2 + TECHO(x) - 1.4 - RT - y; };
export const CASCO = 56, CANTO = RT * Math.PI / 2;
const alero = (q) => TECHO(esquina(q, 172)[0]) - 1.4 - RT;
export function casco(q, v) { // costado, esquina y canto del techo rigido trasero
  const h = alero(q), y = CINTURA + 0.5 + (h - CINTURA - 0.5) * Math.min(1, v / CASCO), p = esquina(q, y);
  if (v <= CASCO) return p;
  const t = Math.min(1, (v - CASCO) / CANTO) * Math.PI / 2, m = RT * (1 - Math.cos(t)), a = Math.min(1, Math.max(0, (q - LARGO - jk.dobla(y)) / (4 * Math.PI))) * Math.PI / 2;
  return [p[0] + Math.sin(a) * m, h + Math.sin(t) * RT, p[2] - Math.cos(a) * m];
}
export const cascoV = (q, y) => (y - CINTURA - 0.5) / (alero(q) - CINTURA - 0.5) * CASCO;

// Parabrisas mas acostado que el del JK.
export const ALTO_PB = 70;
export const parabrisas = (z, v) => [64.5 - 41 * v / ALTO_PB - 5.5 * (z / 68) ** 2, CINTURA + 1 + 57.4 * v / ALTO_PB, z];
export const parabrisasW = (v) => 71 - 7.4 * v / ALTO_PB;

// Cofre con domo central. s: recorrido desde el centro.
const ALTO_COFRE = curva([[82, 118], [110, 117.6], [140, 116], [160, 113.8], [174, 110.6]]);
const cofreW = jk.cofreW;
export function cofre(x, s) {
  const w = cofreW(x) - 5, a = Math.abs(s), g = s < 0 ? -1 : 1, k = suave((34 - 6 * (x - 84) / 92 - a) / 11) * suave((170 - x) / 26);
  const y = ALTO_COFRE(x) - 3 * (Math.min(a, w) / w) ** 2 + 3 * k * suave((x - 80) / 9 + 0.4) - 3.4 * Math.max(0, (x - 166) / 10) ** 2;
  if (a <= w) return [x, y, s];
  const t = (a - w) / 5;
  if (t < Math.PI / 2) return [x, y - 5 + Math.cos(t) * 5, g * (w + Math.sin(t) * 5)];
  return [x, y - 5 - (a - w - 2.5 * Math.PI), g * (w + 5)];
}
export const cofreS = (x, y = 103) => cofreW(x) - 5 + 2.5 * Math.PI + Math.max(0, ALTO_COFRE(x) - 8 - y);
// Parrilla: baja casi vertical y arriba se quiebra hacia atras, como en los CJ.
export const parrilla = (z, y) => [181 - 0.05 * (y - 62) - 7.5 * (z / 60) ** 2 - 0.42 * Math.max(0, y - 97) - 0.1 * Math.max(0, y - 104) ** 2, y, z];
export const pisoY = (x, z) => { // piso bajo hasta los pies de la segunda fila
  const a = Math.abs(z); if (x < -50) return x < -116 ? jk.pisoY(x + LARGO, z) : 60 + 16 * suave((22 - a) / 9) * (0.72 - 0.4 * suave((-50 - x) / 40)) + 9 * suave((-112 - x) / 5);
  return jk.pisoY(Math.max(x, -57), z);
};
