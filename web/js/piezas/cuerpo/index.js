// Piezas del cuerpo humano. Sus funciones empiezan con cu.
import * as THREE from 'three';
import { Moto, P } from '../moto/forma.js';
import { aspectoDe, texturar } from './aspecto.js';
import { geometriaCuerpo } from './mallas.js';

class Tejido extends Moto {
  constructor(material, geometria, fibras) { super(); this.fibras = fibras; this.partes.set(material, [geometria]); }

  terminar() {
    const grupo = new THREE.Group();
    for (const [material, [g]] of this.partes) {
      const malla = new THREE.Mesh(tejer(g, this.fibras), texturar(material.clone(), this.fibras));
      malla.castShadow = !material.transparent;
      malla.receiveShadow = !material.transparent;
      grupo.add(malla);
    }
    return grupo;
  }
}

export function cuPieza(archivo, clave) {
  const material = aspectoDe(archivo, clave);
  return new Tejido(material, geometriaCuerpo(archivo, clave), !!material.userData.fibras);
}

// Guarda en cada vertice su lugar en el tejido, que no cambia al girar la pieza. Con fibras, x va a lo largo del musculo.
function tejer(g, fibras) {
  const { array: p, count: n } = g.attributes.position;
  const t = new Float32Array(n * 4);
  const c = [0, 0, 0];
  for (let i = 0; i < n * 3; i++) c[i % 3] += p[i] / n;
  let ejes = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  if (fibras) {
    const m = [0, 0, 0, 0, 0, 0, 0, 0, 0];
    for (let i = 0; i < n; i++) for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) m[a * 3 + b] += (p[i * 3 + a] - c[a]) * (p[i * 3 + b] - c[b]);
    const u = new THREE.Vector3(0.4, 0.8, 0.3), M = new THREE.Matrix3().fromArray(m);
    for (let k = 0; k < 24; k++) u.applyMatrix3(M).normalize();
    const v = new THREE.Vector3(0.31, 0.12, 0.94).cross(u).normalize(), w = u.clone().cross(v);
    ejes = [u.toArray(), v.toArray(), w.toArray()];
  }
  let min = Infinity, max = -Infinity;
  for (let i = 0; i < n; i++) {
    for (let k = 0; k < 3; k++) t[i * 4 + k] = (p[i * 3] - c[0]) * ejes[k][0] + (p[i * 3 + 1] - c[1]) * ejes[k][1] + (p[i * 3 + 2] - c[2]) * ejes[k][2];
    min = Math.min(min, t[i * 4]); max = Math.max(max, t[i * 4]);
  }
  for (let i = 0; i < n; i++) t[i * 4 + 3] = (t[i * 4] - min) / (max - min || 1) - 0.5;
  g.setAttribute('tejido', new THREE.BufferAttribute(t, 4));
  return g;
}

// Base redonda. El cuerpo se para en ella; lo demas queda en alto, sobre una varilla. k: centimetros por unidad de la escena.
export function cuSoporte(k, entero, [x, y, z], ancho, hondo, [ox, oy, oz]) {
  const d = new Moto();
  const r = entero ? Math.max(ancho, hondo) * 0.42 : 1.25 * k;
  d.torno(P.oscuroMetal, [[0.01, 0], [r, 0], [r, 0.12 * k], [r * 0.97, 0.17 * k], [0.01, 0.17 * k]], [ox, oy, oz], 'y', 64);
  if (!entero) d.tubo(P.aceroPulido, [[ox, oy + 0.15 * k, oz], [ox, oy + 0.4 * k, oz], [x, y - 0.12 * k, z], [x, y + 0.03 * k, z]], 0.05 * k, 40, 12);
  return d;
}
