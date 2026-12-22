// Une los datos de una pieza (Python) con la funcion que la dibuja.
import * as THREE from 'three';
import * as internas from './internas.js';
import * as externas from './externas.js';
import { cablePuesto, cableSuelto, guiaCable } from './cables.js';

const DIBUJOS = { ...internas, ...externas };

const EJES = { x: [1, 0, 0], y: [0, 1, 0], z: [0, 0, 1] };
const vector = (e) => new THREE.Vector3(...EJES[e[1]]).multiplyScalar(e[0] === '-' ? -1 : 1);

// Giro que lleva la pieza, acostada, a su posicion en el modelo.
export function giroDe(datos) {
  return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(...datos.ejes.map(vector)));
}

function escalar(grupo, escala) {
  grupo.scale.setScalar(escala);
  return grupo;
}

// Devuelve los dos aspectos de la pieza. Solo los cables cambian al colocarse.
// interior: { modelo, puestas } del case, para mostrar dentro lo que ya se armo.
export function dibujarPieza(datos, escala, interior) {
  if (datos.dibujo === 'cable') {
    return { suelto: escalar(cableSuelto(datos, escala), escala), puesto: escalar(cablePuesto(datos, escala), escala) };
  }
  if (datos.dibujo === 'caseArmado') {
    const g = caseArmado(interior, escala);
    return { suelto: g, puesto: g };
  }
  const g = escalar(DIBUJOS[datos.dibujo](), escala);
  return { suelto: g, puesto: g };
}

function caseArmado({ modelo, puestas }, escala) {
  const grupo = new THREE.Group();
  const razon = escala / modelo.escala;
  const centro = new THREE.Vector3(...modelo.bloques[0].pos);
  for (const datos of modelo.bloques) {
    if (!puestas.has(datos.id)) continue;
    const g = dibujarPieza(datos, modelo.escala).puesto;
    const marco = new THREE.Group().add(g);
    marco.position.set(...datos.pos).sub(centro);
    marco.quaternion.copy(giroDe(datos));
    grupo.add(marco);
  }
  grupo.scale.setScalar(razon);
  return grupo;
}

export function guiaDe(datos, escala) {
  if (datos.dibujo === 'cable') return guiaCable(datos, escala).scale(escala, escala, escala);
  const [x, y, z] = datos.dim;
  return new THREE.BoxGeometry(x, y, z);
}

export function liberar(objeto) {
  objeto.traverse((o) => { o.geometry?.dispose(); o.material?.dispose?.(); });
}
