// Lee las mallas del cuerpo, comprimidas con meshoptimizer por herramientas/cuerpo/empacar.mjs.
import * as THREE from 'three';
import { MeshoptDecoder } from '../../../lib/meshopt_decoder.js';

const archivos = new Map();    // «hombre/huesos» -> { min, paso, piezas, datos, normales }

export async function cargarMallas(nombres = []) {
  await MeshoptDecoder.ready;
  await Promise.all(nombres.filter((n) => !archivos.has(n)).map(async (n) => {
    const r = await fetch(`/web/datos/cuerpo/${n}.bin`);
    if (!r.ok) throw new Error(`No se pudo leer ${n}`);
    const b = await r.arrayBuffer();
    const largo = new DataView(b).getUint32(0, true);
    const { min, paso, piezas } = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, largo)));
    archivos.set(n, { min, paso, datos: new Uint8Array(b, 4 + largo), piezas: new Map(piezas.map(([clave, ...p]) => [clave, p])) });
  }));
}

function abrir({ min, paso, piezas, datos }, clave) {
  const [v, i, vDe, vLargo, iDe, iLargo] = piezas.get(clave);
  const q = new Uint8Array(v * 8), indices = new Uint8Array(i * 4);
  MeshoptDecoder.decodeVertexBuffer(q, v, 8, datos.subarray(vDe, vDe + vLargo));
  MeshoptDecoder.decodeIndexBuffer(indices, i, 4, datos.subarray(iDe, iDe + iLargo));
  const entero = new Uint16Array(q.buffer), p = new Float32Array(v * 3);
  for (let n = 0; n < v; n++) for (let k = 0; k < 3; k++) p[n * 3 + k] = min[k] + entero[n * 4 + k] * paso;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  g.setIndex(new THREE.BufferAttribute(new Uint32Array(indices.buffer), 1));
  g.computeVertexNormals();
  return g;
}

// Geometria de una pieza, en centimetros y en su lugar del cuerpo.
export function geometriaCuerpo(archivo, clave) {
  const a = archivos.get(archivo);
  const g = abrir(a, clave);
  if (archivo.endsWith('/piel')) coserNormales(a, g);
  return g;
}

// La piel va por regiones: en los bordes, las normales se suman para que no se note la union.
const llave = (p, n) => `${Math.round(p.getX(n) * 500)},${Math.round(p.getY(n) * 500)},${Math.round(p.getZ(n) * 500)}`;
function coserNormales(a, g) {
  if (!a.normales) {
    a.normales = new Map();
    for (const clave of a.piezas.keys()) {
      if (!clave.startsWith('piel_')) continue;
      const { position: p, normal } = abrir(a, clave).attributes;
      for (let n = 0; n < p.count; n++) {
        const k = llave(p, n), s = a.normales.get(k) ?? [0, 0, 0];
        s[0] += normal.getX(n); s[1] += normal.getY(n); s[2] += normal.getZ(n);
        a.normales.set(k, s);
      }
    }
  }
  const { position: p, normal } = g.attributes, v = new THREE.Vector3();
  for (let n = 0; n < p.count; n++) {
    const s = a.normales.get(llave(p, n));
    if (s && v.set(...s).lengthSq() > 1e-6) { v.normalize(); normal.setXYZ(n, v.x, v.y, v.z); }
  }
}
