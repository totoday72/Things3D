// Medidas de la Honda H'ness CB350, en centimetros. Ejes: +x adelante, +y arriba, +z derecha.
// Oficiales: distancia entre ejes 144.1, lanzamiento 27.5 grados, avance 12, llantas
// 100/90-19 y 130/70-18, diametro por carrera 70 x 90.5 mm.
import * as THREE from 'three';
import { Moto as MotoBase, P, marco, rad } from './../moto/forma.js';
import { pintable } from './../pintura.js';

const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });

export const H = {
  ...P,
  rojo: new THREE.MeshPhysicalMaterial({ color: '#86091a', metalness: 0.45, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.05, side: THREE.DoubleSide }),
  pintura: pintable('hPintura', new THREE.MeshPhysicalMaterial({ color: '#86091a', metalness: 0.45, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.05, side: THREE.DoubleSide })),
  guardaDel: pintable('hGuardaDel', new THREE.MeshPhysicalMaterial({ color: '#45484c', metalness: 0.25, roughness: 0.55, clearcoat: 0, side: THREE.DoubleSide })),
  guardaTras: pintable('hGuardaTras', new THREE.MeshPhysicalMaterial({ color: '#1d1f22', metalness: 0.05, roughness: 0.62, clearcoat: 0, side: THREE.DoubleSide })),
  asiento: pintable('hAsiento', mat('#202225', 0, 0.72)),
  motorNegro: mat('#232427', 0.45, 0.46),
  tapaNegra: mat('#191a1d', 0.4, 0.34, { side: THREE.DoubleSide }),
  zinc: mat('#b4b3ad', 0.85, 0.4),
  pulido: mat('#dcdfe2', 1, 0.24),
  colado: mat('#8f9498', 0.75, 0.46),         // aluminio fundido de los soportes
  filo: mat('#d9dcde', 0.95, 0.3),           // canto maquinado de las aletas
  gris: mat('#33363a', 0.3, 0.5, { side: THREE.DoubleSide }),
  rinNegro: mat('#1c1d20', 0.55, 0.36),
  disco: mat('#c3c7ca', 0.95, 0.3),
  aguja: mat('#e02808', 0, 0.5, { emissive: '#ff2a00', emissiveIntensity: 0.25 }),
  micaClara: mat('#ffffff', 0, 0.03, { transparent: true, opacity: 0.05, depthWrite: false }),   // la del tablero
  luzBlanca: mat('#dfe9f2', 0, 0.3, { emissive: '#dcebff', emissiveIntensity: 0.55 }),
  luzRoja: mat('#a30d14', 0, 0.25, { emissive: '#c01018', emissiveIntensity: 0.5 }),
};

export const DEL = { x: 72.1, y: 33.1 };       // eje delantero
export const TRAS = { x: -72, y: 32 };         // eje trasero
export const CIG = [7.2, 36.5];                // centro del cigueñal
export const PIVOTE = [-24.5, 35.5];           // eje del basculante
export const AMORT = { arriba: [-59.5, 69], abajo: [-66.5, 37], z: 14.6 };

// Ejes del motor, medidos desde el cigueñal. La distancia entre ellos es la que piden los
// engranes: 42/88 dientes al embrague, 58/58 al contrapeso trasero y 42/42 al delantero.
export const EJES = {
  primario: [-11.2, 2], secundario: [-16.55, -2.5], balanceador: [7.2, 1.5], loco: [-5.2, 4.8],
  marcha: [-7.2, 8.2], tambor: [-8.5, -6], barra: [-12.3, -6.6], cambio: [-4.6, -7.6],
  bomba: [2.5, -7.8], filtro: [6.7, 4.7],
};

const hMotor = marco(CIG, 0);
const hCil = marco([1, 0], 0, hMotor);         // cilindro desplazado 10 mm hacia adelante
const enZ = (m, z) => m.clone().multiply(new THREE.Matrix4().makeTranslation(0, 0, z));
export const MARCOS_HNESS = {
  hMotor, hCil,
  hAdm: enZ(marco([-1.75, 24.2], rad(22), hCil), 1),
  hEsc: enZ(marco([1.75, 24.2], rad(-22), hCil), -1),
  hDir: marco([84.1, 0], rad(27.5)),
};
// Punto del marco de la direccion en coordenadas de la moto.
export const deDir = (x, y, z = 0) => new THREE.Vector3(x, y, z).applyMatrix4(MARCOS_HNESS.hDir).toArray();
export const lados = (f) => { for (const s of [-1, 1]) f(s); };

// Tornilleria de acero claro, en lugar del zinc amarillo de la Crux.
export class Moto extends MotoBase {
  perno(p, eje, r, material = H.zinc) { return super.perno(p, eje, r, material); }

  // Tornillo plateado de cabeza redonda, el que rodea las tapas del motor. s: lado al que mira.
  domo([x, y, z], s, r = 0.62) {
    const p = [[r * 1.3, 0], [r * 1.3, r * 0.3], [r, r * 0.36], [r, r * 0.8], [r * 0.72, r * 1.15], [0, r * 1.3]];
    return this.tornoSuave(H.pulido, s > 0 ? p : p.map(([a, b]) => [a, -b]).reverse(), [x, y, z], 'z', 20);
  }
}
