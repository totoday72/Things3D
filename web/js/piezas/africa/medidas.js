// Medidas de la Honda CRF1100L Africa Twin Adventure Sports, en centimetros. Ejes: +x adelante, +y arriba, +z derecha.
// Oficiales: distancia entre ejes 157, lanzamiento 27.5 grados, avance 10.6, llantas 110/80-19 y
// 150/70R18, discos de 310 y 256 mm, diametro por carrera 92 x 81.5 mm, piñon de 16 y corona de 42.
import * as THREE from 'three';
import { marco, rad } from './../moto/forma.js';
import { pintable } from './../pintura.js';
import { A, Moto as MotoA } from './../apache/medidas.js';

const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });
const laca = (color, extra = {}) =>
  new THREE.MeshPhysicalMaterial({ color, metalness: 0.1, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.08, side: THREE.DoubleSide, ...extra });

export const T = {
  ...A,
  cuerpo: pintable('atCuerpo', laca('#eceeef')),               // tanque, carenado y cola
  guarda: pintable('atGuarda', laca('#eceeef')),               // guardabarros delantero
  puno: pintable('atPuno', laca('#eceeef')),                   // parte de arriba de los cubremanos
  marco: pintable('atMarco', mat('#dcdedf', 0.15, 0.4)),       // chasis
  subcuadro: mat('#1a1b1e', 0.35, 0.42),
  tapaMotor: mat('#7d6248', 0.7, 0.4, { side: THREE.DoubleSide }),
  rin: pintable('atRin', mat('#cfa650', 0.75, 0.34)),
  horquilla: pintable('atHorquilla', mat('#a17b46', 0.75, 0.34, { side: THREE.DoubleSide })),
  asiento: pintable('atAsiento', mat('#3d57a0', 0, 0.7)),      // parte de arriba del asiento
  funda: mat('#1b1c1f', 0, 0.78),
  bloque: mat('#1f2023', 0.45, 0.48, { side: THREE.DoubleSide }),
  aluPlaca: mat('#c9cccf', 0.85, 0.42, { side: THREE.DoubleSide }),
  inox: mat('#bab7b1', 0.95, 0.32, { side: THREE.DoubleSide }),
  inoxAzul: mat('#8a7a6c', 0.95, 0.34, { side: THREE.DoubleSide }),
  mofle: mat('#1a1b1e', 0.5, 0.48, { side: THREE.DoubleSide }),
  cristal: mat('#c4d3da', 0, 0.05, { transparent: true, opacity: 0.32, depthWrite: false, side: THREE.DoubleSide }),
  cristalHumo: mat('#2a2f33', 0.1, 0.1, { transparent: true, opacity: 0.62, depthWrite: false, side: THREE.DoubleSide }),
  rayo: mat('#c3c6c9', 1, 0.3),
  franjaA: pintable('atFranja', mat('#c22431', 0, 0.35, { side: THREE.DoubleSide })),
  azulHonda: mat('#1f4fa3', 0, 0.4),
  rojoHonda: mat('#c22630', 0, 0.4),
  blancoP: mat('#eceeef', 0, 0.4),
  panal: mat('#2c2e31', 0.6, 0.55),
};

export const DEL = { x: 75.5, y: 32.6 };       // eje delantero, con la llanta apoyada
export const TRAS = { x: -81.5, y: 33.2 };     // eje trasero
export const CIG = [11.4, 44];                 // centro del cigueñal
export const PIVOTE = [-23.5, 42.5];           // eje del basculante
export const AMORT = { arriba: [-20, 74], abajo: [-33, 37] };
export const LANZAMIENTO = 27.5, INCLINACION = 10;   // direccion y cilindros, en grados
export const CZ = [-5.3, 5.3];                 // centro de cada cilindro

// Ejes del motor, medidos desde el cigueñal. Sus distancias son las que piden los engranes.
export const EJES = {
  primario: [-13.6, 1.8], secundario: [-20.2, -1.2], balD: [10.2, -4.6], balT: [-4.6, -9],
  loco1: [-6, 4.4], loco2: [-8.6, 7.86], marcha: [-10.6, 9.6],
  tambor: [-19.4, -9.4], barraP: [-13.6, -6.4], barraS: [-24.6, -7.6], bomba: [3.4, -11],
  cambio2: [-16.7, -10], cambio1: [-14.8, -9.7], servo: [-12.2, -10.4],
};
// Carroceria: puntos medidos sobre una vista lateral de la moto, pasados a centimetros.
export const f = (x, y, z = 0) => [3.23 + 0.941 * x, 0.941 * y, z];

const atMotor = marco(CIG, 0);
const atCil = marco([0, 0], -rad(INCLINACION), atMotor);
export const MARCOS_AFRICA = {
  atMotor, atCil,
  atAdm: marco([-2.4, 21.3], rad(13), atCil),
  atEsc: marco([2.4, 21.3], rad(-16), atCil),
  atDir: marco([86.1, 0], rad(LANZAMIENTO)),
};
export const deAt = (x, y, z = 0) => new THREE.Vector3(x, y, z).applyMatrix4(MARCOS_AFRICA.atDir).toArray();
export class Moto extends MotoA {}
