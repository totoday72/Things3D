// Medidas de los buses escolares Blue Bird, en centimetros. Ejes: +x adelante, +y arriba, +z lado
// derecho del conductor. y = 0 es el piso y x = 0 el centro entre los ejes.
// C: Conventional, con cofre, sobre chasis International 3800 (276 pulgadas entre ejes, motor DT466E).
// R: All American de motor trasero, sin cofre (273 pulgadas entre ejes, motor Cummins ISL de 8.9 litros).
// Oficiales: ancho 96 pulgadas, alto y distancia entre ejes, llantas 11R22.5, diametro y carrera del motor.
// Las formas de la carroceria siguen las dos imagenes de referencia y son aproximadas.
import * as THREE from 'three';
import { marco } from './../moto/forma.js';
import { pintable } from './../pintura.js';
import { J, Moto, curva, suave } from './../jeep/medidas.js';

export { Moto, curva, suave };
export { par, lados, redonda } from './../santafe/medidas.js';

const DOBLE = { side: THREE.DoubleSide };
const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...DOBLE, ...extra });
const laca = (color) => new THREE.MeshPhysicalMaterial({ color, metalness: 0.02, roughness: 0.36, clearcoat: 0.8, clearcoatRoughness: 0.1, ...DOBLE });
export const B = {
  ...J,
  pintura: pintable('bbPintura', laca('#ffc000')),
  techo: pintable('bbTecho', laca('#ffc000')),
  franja: pintable('bbFranja', mat('#141517', 0.1, 0.5)),       // rieles laterales y defensas
  imprimado: mat('#8d9297', 0.3, 0.6),
  interior: mat('#dfe0da', 0.05, 0.55),                          // lamina interior clara
  tablero: mat('#2c2e31', 0, 0.8),
  vinilo: mat('#3d4a3f', 0, 0.62),                               // asientos verde oscuro
  viniloC: mat('#5b5f63', 0, 0.62),
  tela: mat('#2a2c30', 0, 0.9),
  triplay: mat('#b98f58', 0, 0.9),
  piso: mat('#33363a', 0, 0.9),
  lana: mat('#e3c34a', 0, 1), papel: mat('#e6dcc0', 0, 0.95),
  azulMotor: mat('#1d4fa0', 0.25, 0.5),
  rojoMotor: mat('#a31b1d', 0.2, 0.5),
  grisMotor: mat('#5a5f64', 0.4, 0.55),
  freno: mat('#3a3431', 0.5, 0.7),
  malla: mat('#6f7010', 0.1, 0.7),
  rojoFoco: mat('#d3180c', 0, 0.2, { emissive: '#7a0a04', emissiveIntensity: 0.7 }),
  ambarFoco: mat('#ff8a14', 0, 0.2, { emissive: '#8a3c02', emissiveIntensity: 0.7 }),
  aire: mat('#1b1c1f', 0, 0.6), aireAzul: mat('#1c4f9e', 0, 0.55), aireRojo: mat('#a51d1f', 0, 0.55), aireVerde: mat('#2a7a43', 0, 0.55),
};

export const W = 121.5, ALFEIZAR = 176, DINTEL = 238, ALERO = 248, PISO = 104, RL = 52.5;
export const BUS = {
  C: { eje: 350.5, x0: 178, paso: 88, n: 10, alto: 310, falda: 54, frente: 290, atras: -737, puerta: [180, 262],
    motor: { x: 316, y: 90, dir: 1 }, bastidor: [416, -728] },
  R: { eje: 346.5, x0: 435, paso: 83, n: 12, alto: 318, falda: 50, frente: 575, atras: -652, puerta: [437, 530],
    motor: { x: -568, y: 80, dir: -1 }, bastidor: [566, -648] },
};
export const seccion = (b, i) => BUS[b].x0 - i * BUS[b].paso;       // borde delantero de cada seccion

// Motores: seis cilindros en linea. paso: entre cilindros; mu: manivela; bi: biela; hp: del pasador a la corona.
export const MOTORES = {
  C: { r: 5.83, mu: 5.945, bi: 21.4, hp: 6.6, paso: 14.4, valv: 2, color: 'grisMotor', tren: 1 },
  R: { r: 5.7, mu: 7.225, bi: 21.6, hp: 6.4, paso: 13.6, valv: 4, color: 'rojoMotor', tren: -1 },
};
for (const m of Object.values(MOTORES)) Object.assign(m, { deck: m.mu + m.bi + m.hp, medio: m.paso * 3 + 4 });
export const cilZ = (b, i) => (2.5 - i) * MOTORES[b].paso;
// Encendido 1-5-3-6-2-4: angulo de cada muñon con el cilindro 1 arriba.
export const MUNON = [0, 120, 240, 240, 120, 0];

// Marco del motor: z a lo largo del cigueñal (+ hacia el ventilador) y y arriba.
const giraMotor = ({ x, y, dir }) => marco([x, y], 0).multiply(new THREE.Matrix4().makeRotationY(dir * Math.PI / 2));
export const MARCOS_BLUEBIRD = { bbMotorC: giraMotor(BUS.C.motor), bbMotorR: giraMotor(BUS.R.motor) };

// ---------- Superficies de la carroceria ----------
export const pared = (y) => (y <= ALFEIZAR ? W : W - 3 * Math.min(1, (y - ALFEIZAR) / (ALERO - ALFEIZAR)) ** 1.5);
export const costado = (d = 0) => (x, y) => [x, y, pared(y) - d];
const WT = W - 3, ET = 2.5;
// Arco del techo. q: de -150 (izquierda) a 150 (derecha); d: cuanto queda hacia adentro.
export function techoZY(b, q, d = 0) {
  const t = (1 - q / 150) * Math.PI / 2, c = Math.cos(t), s = Math.sin(t), h = BUS[b].alto - ALERO;
  return [Math.sign(c) * Math.abs(c) ** (2 / ET) * (WT - d), ALERO + (h - d) * Math.max(0, s) ** (2 / ET)];
}
export const techo = (b, d = 0) => (x, q) => { const [z, y] = techoZY(b, q, d); return [x, y, z]; };
export const techoY = (b, z) => ALERO + (BUS[b].alto - ALERO) * Math.max(0, 1 - Math.abs(z / WT) ** ET) ** (1 / ET);

// Frente (F) y parte trasera (T): pared plana con las esquinas redondeadas que sigue por el costado.
export const Q = 125;
const FIN = {
  CT: { x: -737, fondo: 12, dir: -1, e: 4, inclina: 0 },
  RF: { x: 575, fondo: 30, dir: 1, e: 4.4, inclina: 15 },
  RT: { x: -652, fondo: 14, dir: -1, e: 4, inclina: 9 },
};
const recuesta = (f, y) => f.dir * f.inclina * Math.max(0, Math.min(1.2, (y - 118) / 130)) ** 1.5;
export const punta = (cual, d = 0) => (q, y) => {
  const f = FIN[cual], s = q < 0 ? -1 : 1, a = Math.abs(q), base = f.x - f.dir * f.fondo, ancho = pared(y) - d;
  if (a >= Q) return [base - f.dir * (a - Q), y, s * ancho];
  const t = (1 - a / Q) * Math.PI / 2, c = Math.cos(t), v = Math.sin(t), r = (c ** f.e + v ** f.e) ** (-1 / f.e);
  return [base + f.dir * (f.fondo - d) * v * r - recuesta(f, y) * Math.min(1, v * r), y, s * ancho * c * r];
};
export const qZ = (cual, z) => { const n = Math.min(0.9999, Math.abs(z) / W), e = FIN[cual].e; return Math.sign(z) * (1 - Math.atan2((1 - n ** e) ** (1 / e), n) * 2 / Math.PI) * Q; };
export const enPunta = (cual, z, y, d = 0) => punta(cual, d)(qZ(cual, z), y);

// Parabrisas del Conventional: dos vidrios planos. v: altura desde el borde de abajo.
export const cristal = (z, v) => [BUS.C.frente - 15 * v / 80 - 5 * (Math.abs(z) / 118) ** 2, 168 + v, z];

// Capa redondeada del techo: une el arco con la pared de cada extremo. t: 0 en el techo y 1 en la pared.
const CAPAS = {
  CF: { x: 240, borde: (z) => 293 - 6 * (Math.abs(z) / 118) ** 4, e: 3.4 },
  CT: { x: -704, borde: (z) => enPunta('CT', z, ALERO)[0], e: 3 },
  RF: { x: 500, borde: (z) => enPunta('RF', z, ALERO)[0], e: 4 },
  RT: { x: -600, borde: (z) => enPunta('RT', z, ALERO)[0], e: 4 },
};
export const inicioCapa = (cual) => CAPAS[cual].x;
export function capa(cual, d = 0) {
  const f = CAPAS[cual], b = cual[0];
  return (q, v) => { // v: 0 a 60, con puntos mas juntos en los dos extremos de la curva
    const u = Math.min(1, Math.max(0, v / 60)), p = u ** 1.7, r = (1 - u) ** 1.7, a = p / (p + r) * Math.PI / 2, s = Math.sin(a) ** (2 / f.e), k = Math.cos(a) ** (2 / f.e), [z, y] = techoZY(b, q, d);
    return [f.x + (f.borde(z * W / WT) - (cual[1] === 'F' ? d : -d) - f.x) * s, ALERO + (y - ALERO) * k, z];
  };
}
export const enCapa = (cual, z, y) => { // punto de la cara de la capa que queda en (y, z)
  const f = CAPAS[cual], k = Math.min(1, (y - ALERO) / (techoY(cual[0], z) - ALERO)), s = Math.max(0, 1 - k ** f.e) ** (1 / f.e);
  return [f.x + (f.borde(z) - f.x) * s, y, z];
};

// ---------- Cofre del International 3800 ----------
export const COFRE = { x0: 284, x1: 414, bisagra: [408, 76] };
export const cofreY = curva([[284, 177], [310, 176], [350, 173.4], [385, 170], [404, 166], [414, 160]]);
export const cofreW = (x) => 74 - 6 * suave((x - 284) / 130);        // medio ancho de la parte alta
export const ruedaW = (x) => 116 - 4 * suave((x - 380) / 34);        // medio ancho de los guardafangos
