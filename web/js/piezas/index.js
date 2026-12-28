// Une los datos de una pieza (Python) con la funcion que la dibuja.
import * as THREE from 'three';
import * as internas from './internas.js';
import * as externas from './externas.js';
import * as motor from './moto/motor.js';
import * as ruedas from './moto/ruedas.js';
import * as chasis from './moto/chasis.js';
import * as frente from './moto/frente.js';
import * as electrico from './moto/electrico.js';
import * as hnessMotor from './hness/motor.js';
import * as hnessChasis from './hness/chasis.js';
import * as hnessRuedas from './hness/ruedas.js';
import * as hnessFrente from './hness/frente.js';
import * as hnessElectrico from './hness/electrico.js';
import * as apacheMotor from './apache/motor.js';
import * as apacheChasis from './apache/chasis.js';
import * as apacheRuedas from './apache/ruedas.js';
import * as apacheFrente from './apache/frente.js';
import * as apacheElectrico from './apache/electrico.js';
import * as africaMotor from './africa/motor.js';
import * as africaChasis from './africa/chasis.js';
import * as africaRuedas from './africa/ruedas.js';
import * as africaFrente from './africa/frente.js';
import * as africaCarroceria from './africa/carroceria.js';
import * as africaElectrico from './africa/electrico.js';
import * as focoCuerpo from './bombilla/cuerpo.js';
import * as focoControlador from './bombilla/controlador.js';
import * as focoLuces from './bombilla/luces.js';
import * as refriGabinete from './refri/gabinete.js';
import * as refriFrio from './refri/frio.js';
import * as refriHielo from './refri/hielo.js';
import * as sfForma from './santafe/forma.js';
import * as sfCarroceria from './santafe/carroceria.js';
import * as sfMotor from './santafe/motor.js';
import * as sfChasis from './santafe/chasis.js';
import * as sfInterior from './santafe/interior.js';
import * as krForma from './rio/forma.js';
import * as krCarroceria from './rio/carroceria.js';
import * as krMotor from './rio/motor.js';
import * as krTransmision from './rio/transmision.js';
import * as krChasis from './rio/chasis.js';
import * as krInterior from './rio/interior.js';
import { MARCOS_RIO } from './rio/medidas.js';
import * as kyForma from './rio-yb/forma.js';
import * as kyCarroceria from './rio-yb/carroceria.js';
import * as kyPorton from './rio-yb/porton.js';
import * as kyMotor from './rio-yb/motor.js';
import * as kyChasis from './rio-yb/chasis.js';
import * as kyInterior from './rio-yb/interior.js';
import * as jpForma from './jeep/forma.js';
import * as jpMotor from './jeep/motor.js';
import * as jpTransmision from './jeep/transmision.js';
import * as jpChasis from './jeep/chasis.js';
import * as jpCarroceria from './jeep/carroceria.js';
import * as jpInterior from './jeep/interior.js';
import * as bbForma from './bluebird/forma.js';
import * as bbCarroceria from './bluebird/carroceria.js';
import * as bbMotor from './bluebird/motor.js';
import * as bbTransmision from './bluebird/transmision.js';
import * as bbChasis from './bluebird/chasis.js';
import * as bbInterior from './bluebird/interior.js';
import { MARCOS_BLUEBIRD } from './bluebird/medidas.js';
import * as cvForma from './corvette/forma.js';
import * as cvCarroceria from './corvette/carroceria.js';
import * as cvMotor from './corvette/motor.js';
import * as cvTransmision from './corvette/transmision.js';
import * as cvChasis from './corvette/chasis.js';
import * as cvInterior from './corvette/interior.js';
import { MARCOS_CORVETTE } from './corvette/medidas.js';
import * as cuerpo from './cuerpo/index.js';
import * as rkAdaptar from './rubicon-jk/adaptar.js';
import * as rkCarroceria from './rubicon-jk/carroceria.js';
import * as rkChasis from './rubicon-jk/chasis.js';
import { MARCOS_JEEP } from './jeep/medidas.js';
import * as jlForma from './jl/forma.js';
import * as jlCarroceria from './jl/carroceria.js';
import * as jlMecanica from './jl/mecanica.js';
import * as jlInterior from './jl/interior.js';
import { MARCOS_JL } from './jl/medidas.js';
import { MARCOS_SANTAFE } from './santafe/medidas.js';
import { MARCOS_REFRI } from './refri/medidas.js';
import { MARCOS_APACHE } from './apache/medidas.js';
import { MARCOS_AFRICA } from './africa/medidas.js';
import { MARCOS_HNESS } from './hness/medidas.js';
import { MARCOS as MARCOS_CRUX, Moto } from './moto/forma.js';
import { cablePuesto, cableSuelto, guiaCable } from './cables.js';

const DIBUJOS = { ...internas, ...externas };
// Las piezas propias de la H'ness empiezan con h, las de la Apache con a, las de la Africa Twin con at y las del refrigerador con rf; las demas sirven para cualquier moto.
// Si dos archivos exportan el mismo nombre se conserva la primera pieza y se avisa en la consola:
// antes la ultima tapaba a las demas y dejaba de cargar otro modelo.
const MOTO = new Proxy({}, { set(piezas, nombre, valor) {
  if (!(nombre in piezas)) piezas[nombre] = valor;
  else if (typeof valor === 'function' && piezas[nombre] !== valor) console.error(`Pieza repetida: ${nombre}. Cambia el nombre en uno de los archivos.`);
  return true;
} });
Object.assign(MOTO, motor, ruedas, chasis, frente, electrico, hnessMotor, hnessChasis, hnessRuedas, hnessFrente, hnessElectrico, apacheMotor, apacheChasis, apacheRuedas, apacheFrente, apacheElectrico, africaMotor, africaChasis, africaRuedas, africaFrente, africaCarroceria, africaElectrico, refriGabinete, refriFrio, refriHielo);
// Las de la bombilla empiezan con foco, y las del interior de un LED con led.
Object.assign(MOTO, focoCuerpo, focoControlador, focoLuces);
// Las del Santa Fe empiezan con sf.
Object.assign(MOTO, sfForma, sfCarroceria, sfMotor, sfChasis, sfInterior);
// Las del Kia Rio empiezan con kr; usa ademas algunas piezas mecanicas sf.
Object.assign(MOTO, krForma, krCarroceria, krMotor, krTransmision, krChasis, krInterior);
// Las del Rio hatchback (YB) empiezan con ky. Usan ademas las del sedan que no cambiaron.
Object.assign(MOTO, kyForma, kyCarroceria, kyPorton, kyMotor, kyChasis, kyInterior);
// Las del Jeep empiezan con jp; usa ademas algunas piezas mecanicas sf.
Object.assign(MOTO, jpForma, jpMotor, jpTransmision, jpChasis, jpCarroceria, jpInterior);
// Las de la Rubicon de cuatro puertas empiezan con rk; el resto son las del Jeep, corridas o alargadas.
Object.assign(MOTO, rkAdaptar, rkCarroceria, rkChasis);
// Las del Rubicon 2026 empiezan con jl; las que no cambiaron siguen siendo jp y sf.
Object.assign(MOTO, jlForma, jlCarroceria, jlMecanica, jlInterior);
// Las de los buses Blue Bird empiezan con bb.
Object.assign(MOTO, bbForma, bbCarroceria, bbMotor, bbTransmision, bbChasis, bbInterior);
// Las del Corvette empiezan con cv; usa ademas algunas piezas mecanicas sf y las de la caja jp.
Object.assign(MOTO, cvForma, cvCarroceria, cvMotor, cvTransmision, cvChasis, cvInterior);
// Las del cuerpo humano empiezan con cu; sus mallas se leen de web/datos/cuerpo/.
Object.assign(MOTO, cuerpo);
const MARCOS = { ...MARCOS_CRUX, ...MARCOS_HNESS, ...MARCOS_APACHE, ...MARCOS_AFRICA, ...MARCOS_REFRI, ...MARCOS_SANTAFE, ...MARCOS_RIO, ...MARCOS_JEEP, ...MARCOS_JL, ...MARCOS_BLUEBIRD, ...MARCOS_CORVETTE };

const EJES = { x: [1, 0, 0], y: [0, 1, 0], z: [0, 0, 1] };
const vector = (e) => new THREE.Vector3(...EJES[e[1]]).multiplyScalar(e[0] === '-' ? -1 : 1);

// Giro que lleva la pieza, acostada, a su posicion en el modelo.
export function giroDe(datos) {
  if (datos.quat) return datos.quat.clone();
  return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(...datos.ejes.map(vector)));
}

function escalar(grupo, escala) {
  grupo.scale.setScalar(escala);
  return grupo;
}

// Devuelve los dos aspectos de la pieza. Solo los cables cambian al colocarse.
// interior: { modelo, puestas } del case, para mostrar dentro lo que ya se armo.
export function dibujarPieza(datos, modelo, interior) {
  const { escala } = modelo;
  if (datos.dibujo === 'cable') {
    return { suelto: escalar(cableSuelto(datos, escala), escala), puesto: escalar(cablePuesto(datos, escala), escala) };
  }
  if (datos.dibujo === 'caseArmado') {
    const g = caseArmado(interior, escala);
    return { suelto: g, puesto: g };
  }
  if (datos.dibujo === 'motorArmado') {
    const g = motorArmado(datos, interior, modelo);
    return { suelto: g, puesto: g };
  }
  if (datos.marco) {
    const g = prepararPieza(datos, modelo);
    return { suelto: g, puesto: g };
  }
  const g = escalar(DIBUJOS[datos.dibujo](), escala);
  return { suelto: g, puesto: g };
}

// ---------- Motocicleta ----------
// Sus piezas se dibujan en el lugar que ocupan, dentro de un marco inclinado si hace falta.
// De ahi salen su tamaño, su posicion y la forma en que descansan sobre la mesa.
const matrizDe = ({ marco, pos, giro }) => {
  const e = new THREE.Euler(...giro.map(THREE.MathUtils.degToRad));
  return MARCOS[marco].clone().multiply(new THREE.Matrix4().makeRotationFromEuler(e).setPosition(...pos));
};
const ACOSTAR = {
  x: new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), Math.PI / 2),
  y: new THREE.Quaternion(),
  z: new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2),
};

function prepararPieza(datos, modelo) {
  const { escala, origen } = modelo;
  const d = MOTO[datos.dibujo](...datos.args);
  const grupo = d.terminar();
  const caja = new THREE.Box3();
  const medir = () => { caja.makeEmpty(); grupo.children.forEach(({ geometry: g }) => { g.computeBoundingBox(); caja.union(g.boundingBox); }); return caja.getSize(new THREE.Vector3()); };
  const t = medir();
  const arriba = datos.acostar ?? (t.y <= t.x && t.y <= t.z ? 'y' : t.z <= t.x ? 'z' : 'x');
  const giro = ACOSTAR[arriba];
  grupo.children.forEach((o) => o.geometry.applyQuaternion(giro));
  const dim = medir(), centro = caja.getCenter(new THREE.Vector3());
  grupo.children.forEach((o) => { o.geometry.translate(-centro.x, -centro.y, -centro.z); o.geometry.scale(escala, escala, escala); });

  const m = matrizDe(datos), inverso = giro.clone().invert();
  datos.pos = centro.clone().applyQuaternion(inverso).applyMatrix4(m).sub(new THREE.Vector3(...origen)).multiplyScalar(escala).toArray();
  datos.quat = new THREE.Quaternion().setFromRotationMatrix(m).multiply(inverso);
  datos.dim = dim.multiplyScalar(escala).toArray().map((v) => Math.max(v, 0.012));
  datos.redonda = !!d.redonda && Math.abs(dim.x - dim.z) < dim.x * 0.05;
  if (d.cajas) {
    datos.cajas = d.cajas.map(([x, y, z, ...medidas]) => {
      const c = new THREE.Vector3(x, y, z).applyQuaternion(giro).sub(centro).multiplyScalar(escala);
      const s = new THREE.Vector3(...medidas).applyQuaternion(giro).multiplyScalar(escala);
      return [...c.toArray(), Math.abs(s.x), Math.abs(s.y), Math.abs(s.z)];
    });
  }
  // Una pieza con luz propia dice como se enciende al completar el modelo.
  if (d.encender) grupo.userData.encender = d.encender(grupo);
  return grupo;
}

// Varias piezas en su lugar, unidas en pocas mallas: el motor armado, la silueta de fondo.
function unirPiezas(piezas, origen) {
  const todo = new Moto();
  for (const p of piezas) if (p.dibujo !== 'cable') todo.unir(MOTO[p.dibujo](...p.args), matrizDe(p));
  const grupo = todo.terminar();
  grupo.children.forEach((o) => o.geometry.translate(...origen.map((v) => -v)));
  return grupo;
}

function motorArmado(datos, { modelo, puestas }, { escala, origen }) {
  const completo = unirPiezas(modelo.bloques, [0, 0, 0]);
  const caja = new THREE.Box3().setFromObject(completo), centro = caja.getCenter(new THREE.Vector3());
  liberar(completo);
  // Lo que ya quedo encerrado bajo una tapa puesta no se ve: no hace falta dibujarlo.
  const visible = (b) => puestas.has(b.id) && !b.despejar.some((id) => puestas.has(id));
  const grupo = unirPiezas(modelo.bloques.filter(visible), centro.toArray());
  datos.dim = caja.getSize(new THREE.Vector3()).multiplyScalar(escala).toArray();
  datos.pos = centro.clone().sub(new THREE.Vector3(...origen)).multiplyScalar(escala).toArray();
  datos.quat = new THREE.Quaternion();
  return escalar(grupo, escala);
}

// Lo que rodea al modelo y no se arma: el banco de trabajo y la silueta del resto de la moto.
export function dibujarEntorno({ fondo = [], banco, escala, origen }) {
  const entorno = { silueta: null, banco: null };
  if (fondo.length) {
    const material = new THREE.MeshStandardMaterial({ color: '#5f7d92', transparent: true, opacity: 0.13, roughness: 0.6, depthWrite: false });
    entorno.silueta = escalar(unirPiezas(fondo, origen), escala);
    entorno.silueta.children.forEach((o) => { o.material.dispose(); o.material = material; o.castShadow = o.receiveShadow = false; });
  }
  if (banco) entorno.banco = escalar(unirPiezas([banco], origen), escala);
  return entorno;
}

function caseArmado({ modelo, puestas }, escala) {
  const grupo = new THREE.Group();
  const razon = escala / modelo.escala;
  const centro = new THREE.Vector3(...modelo.bloques[0].pos);
  for (const datos of modelo.bloques) {
    if (!puestas.has(datos.id)) continue;
    const g = dibujarPieza(datos, modelo).puesto;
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
