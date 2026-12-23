// Medidas del Jeep Wrangler Sahara 2016 (JK, dos puertas), en centimetros. Ejes: +x adelante,
// +y arriba, +z lado derecho del conductor. y = 0 es el piso y x = 0 el centro entre los ejes.
// Oficiales: largo 416 con la llanta de repuesto, ancho 187, alto 184, distancia entre ejes 242.3,
// trochas 157.2, llantas 255/70 R18, V6 a 60 grados de 96 x 83 mm. La carroceria es aproximada.
import * as THREE from 'three';
import { marco, rad } from './../moto/forma.js';
import { pintable } from './../pintura.js';
import { F, Moto, curva, suave } from './../santafe/medidas.js';

export { Moto, curva, suave };
export { par, lados, redonda } from './../santafe/medidas.js';

const DOBLE = { side: THREE.DoubleSide };
const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...DOBLE, ...extra });
export const J = {
  ...F,
  pintura: pintable('jpPintura', new THREE.MeshPhysicalMaterial({ color: '#8f1216', metalness: 0.2, roughness: 0.34, clearcoat: 1, clearcoatRoughness: 0.06, ...DOBLE })),
  calca: pintable('jpCalca', mat('#c9ccce', 0.5, 0.4)),
  interior: pintable('jpInterior', mat('#2b2c2e', 0, 0.8)),
  interiorOscuro: mat('#1e1f21', 0, 0.78),
  tela: pintable('jpTela', mat('#26272a', 0, 0.72)),
  costura: pintable('jpCostura', mat('#a8abad', 0, 0.7)),
  textura: mat('#1c1d1f', 0.05, 0.82),          // plastico negro texturizado de defensas y estribos
  chasis: mat('#17191b', 0.35, 0.5),
  imprimado: pintable('jpImprimado', mat('#7c1013', 0.2, 0.5)),   // el interior de la tina va pintado
  plata: mat('#c4c8cb', 0.75, 0.3),
  granito: mat('#3f4347', 0.6, 0.36),           // cavidades del rin
  rinPulido: mat('#d3d6d8', 0.95, 0.2),
  vidrioA: mat('#3b4648', 0.12, 0.04, { transparent: true, opacity: 0.42, depthWrite: false }),
  vidrioOsc: mat('#161b1d', 0.2, 0.05, { transparent: true, opacity: 0.74, depthWrite: false }),
  resina: mat('#2a2c2e', 0, 0.9),
};

export const EJE = { del: 121.15, tras: -121.15, y: 40, z: 78.6 };
export const MOTOR = [108, 66, 0], INCLINA = 4;    // centro del cigueñal y grados que cae hacia atras
export const DECK = 22.4;                          // del cigueñal a la cara superior del bloque
export const VALVULA = { x: 2.1, giro: 20 };       // separacion e inclinacion de las valvulas
export const LEVA = [6.37, DECK + 9.12];           // centro de cada arbol de levas, en su bancada

// En el marco del motor: z a lo largo del cigueñal (+ al frente) y x hacia la izquierda del vehiculo.
const jMotor = marco([MOTOR[0], MOTOR[1]], rad(INCLINA)).multiply(new THREE.Matrix4().makeRotationY(Math.PI / 2));
const gira = (g, x = 0, y = 0) => new THREE.Matrix4().makeRotationZ(rad(g)).setPosition(x, y, 0);
const banco = (g) => jMotor.clone().multiply(gira(g));
const val = (g, a) => banco(g).multiply(gira(-a * VALVULA.giro, a * VALVULA.x, DECK + 1.2));
export const MARCOS_JEEP = {
  jMotor,
  jIzq: banco(-30), jDer: banco(30),               // y a lo largo de los cilindros de cada bancada
  jIzqAdm: val(-30, -1), jIzqEsc: val(-30, 1),     // la admision mira al centro de la V
  jDerAdm: val(30, 1), jDerEsc: val(30, -1),
};

// ---------- Superficies de la carroceria ----------
export const CINTURA = 118;                        // borde superior de la lamina de las puertas
const PERFIL = curva([[46, 74.5], [58, 76.6], [75, 78.2], [95, 78.8], [110, 78.2], [118, 77], [130, 74.2], [150, 69.8], [174, 64.6]]);
// Medio ancho del costado: casi plano, mas angosto del poste delantero hacia adelante.
export const ancho = (x, y) => PERFIL(y) - 5.2 * suave((x - 40) / 44);
export const costado = (x, y) => [x, y, ancho(x, y)];
// Parte trasera: el costado dobla con una esquina de radio R. q avanza hacia atras y luego al centro.
const R = 8, CUARTO = R * Math.PI / 2;
export const atrasX = (y) => -180 + 9 * suave((y - 112) / 90) * (y > CINTURA ? 1.7 : 1);
export const dobla = (y) => -(atrasX(y) + R);      // q donde empieza la esquina
export function esquina(q, y) {
  const x0 = atrasX(y), q0 = dobla(y), w = ancho(-150, y);
  if (q <= q0) return [-q, y, w];
  if (q < q0 + CUARTO) { const a = (q - q0) / R; return [x0 + R - Math.sin(a) * R, y, w - R + Math.cos(a) * R]; }
  return [x0, y, w - R - (q - q0 - CUARTO)];
}
// q que corresponde a un z de la cara trasera.
export const qAtras = (z, y) => dobla(y) + CUARTO + ancho(-150, y) - R - z;

const TECHO = curva([[-180, 178.2], [-168, 180.4], [-120, 182.6], [-60, 182.8], [-10, 181], [20, 177.6], [34, 175]]);
const RT = 9;                                      // radio del canto del techo
// Techo rigido: s va del centro al canto y baja por el costado.
export function techo(x, s) {
  const w = ancho(x, 172) - RT, y = TECHO(x) - 1.6 * (Math.min(Math.abs(s), w) / w) ** 2.4, g = s < 0 ? -1 : 1, a = Math.abs(s) - w;
  if (a <= 0) return [x, y, s];
  if (a < RT * Math.PI / 2) return [x, y - RT + Math.cos(a / RT) * RT, g * (w + Math.sin(a / RT) * RT)];
  const h = y - RT - (a - RT * Math.PI / 2);
  return [x, h, g * ancho(x, h)];
}
export const techoS = (x, y) => { // s que corresponde a una altura del costado
  const w = ancho(x, 172) - RT; return w + RT * Math.PI / 2 + TECHO(x) - 1.6 - RT - y; };

// Parabrisas casi plano. v: recorrido desde la base.
export const ALTO_PB = 66;
export const parabrisas = (z, v) => [63 - 36 * v / ALTO_PB - 4.5 * (z / 68) ** 2, CINTURA + 1 + 55.4 * v / ALTO_PB, z];
export const parabrisasW = (v) => 71 - 7.4 * v / ALTO_PB;

// Cofre: tapa abombada con costados que bajan. s: recorrido desde el centro.
const ALTO_COFRE = curva([[82, 118], [110, 117.2], [140, 115.6], [165, 113], [174, 111]]);
export const cofreW = (x) => 72.2 - 13.4 * (x - 84) / 92;
export function cofre(x, s) {
  const w = cofreW(x) - 4, a = Math.abs(s), g = s < 0 ? -1 : 1, k = suave((44 - a) / 9) * suave((172 - x) / 22);
  const cae = 2.6 * Math.max(0, (x - 168) / 9) ** 2;
  const y = ALTO_COFRE(x) - 3 * (Math.min(a, w) / w) ** 2 + 2 * k - cae;
  if (a <= w) return [x, y, s];
  const t = (a - w) / 4;
  if (t < Math.PI / 2) return [x, y - 4 + Math.cos(t) * 4, g * (w + Math.sin(t) * 4)];
  return [x, y - 4 - (a - w - 2 * Math.PI), g * (w + 4 + 0.4 * (t - Math.PI / 2))];
}
// Parrilla: casi vertical, con los costados apenas hacia atras.
export const parrilla = (z, y) => [178.6 - 0.05 * (y - 62) - 5 * (z / 62) ** 2 - 3 * Math.max(0, (y - 102) / 6) ** 2, y, z];
export const pisoY = (x, z) => { // piso con el tunel central
  const a = Math.abs(z), base = x > -58 ? 60 : 60 + 9 * suave((-58 - x) / 8);
  return base + (x > -58 ? 16 * suave((22 - a) / 9) * (0.72 + 0.28 * suave((x + 20) / 60)) : 0) + 12 * suave((x - 66) / 16) ** 2;
};
// Largo del recorrido s del cofre hasta la altura y del faldon.
export const cofreS = (x, y = 103) => cofreW(x) - 4 + 2 * Math.PI + Math.max(0, ALTO_COFRE(x) - 7 - y);
// Casco del techo rigido: sigue el costado y la esquina, y arriba dobla hacia el centro.
// q como en esquina(); v crece desde la cintura: hasta CASCO sube recto y luego sigue el canto.
export const CASCO = 52, CANTO = RT * Math.PI / 2;
export function casco(q, v) {
  const x = esquina(q, 172)[0], h = TECHO(x) - 1.6 - RT, y = CINTURA + 0.5 + (h - CINTURA - 0.5) * Math.min(1, v / CASCO);
  const p = esquina(q, y); if (v <= CASCO) return p;
  const t = Math.min(1, (v - CASCO) / CANTO) * Math.PI / 2, m = RT * (1 - Math.cos(t)), a = Math.min(1, Math.max(0, (q - dobla(y)) / CUARTO)) * Math.PI / 2;
  return [p[0] + Math.sin(a) * m, h + Math.sin(t) * RT, p[2] - Math.cos(a) * m];
}
export const cascoV = (y) => (y - CINTURA - 0.5) / 53.4 * CASCO;
