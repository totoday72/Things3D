// Panel para ver el interior: capas que se vuelven transparentes o se ocultan, y un corte plano.
import * as THREE from 'three';

const $ = (id) => document.getElementById(id);
const ESTADOS = [['visible', 'Se ve'], ['suave', 'Suave'], ['oculta', 'Oculta']];
const EJES = { x: new THREE.Vector3(-1, 0, 0), y: new THREE.Vector3(0, -1, 0), z: new THREE.Vector3(0, 0, -1) };
const recuerdo = new Map();     // modelo -> estado de sus capas, para cuando se vuelve a abrir

let bloques = [], estado = new Map(), alCambiar = () => {}, caja = null;
const plano = new THREE.Plane(EJES.x.clone(), 0);
let cortando = false;

const materiales = (b, f) => b.malla.traverse(({ material: m }) => { if (m) f(m); });

function aplicarCapa(b) {
  const e = estado.get(b.datos.capa) ?? 'visible';
  b.oculta = e === 'oculta';
  b.suave = e === 'suave';
  for (const aspecto of b.malla.children) aspecto.visible = !b.oculta;
  materiales(b, (m) => {
    const o = (m.userData.sinCapa ??= { transparent: m.transparent, opacity: m.opacity, depthWrite: m.depthWrite });
    const cambia = m.transparent !== (b.suave || o.transparent);
    m.transparent = b.suave || o.transparent;
    m.opacity = b.suave ? Math.min(o.opacity, 0.2) : o.opacity;
    m.depthWrite = !b.suave && o.depthWrite;
    if (cambia) m.needsUpdate = true;
  });
  b.malla.traverse((o) => { if (o.isMesh) o.castShadow = b.suave || b.oculta ? false : (o.userData.sombra ??= o.castShadow); });
}

function aplicarCorte() {
  cortando = $('corte-activo').checked;
  for (const c of ['corte-eje', 'corte-lugar', 'corte-lado']) $(c).disabled = !cortando;
  const eje = $('corte-eje').value, lugar = $('corte-lugar').value / 100, s = $('corte-lado').checked ? -1 : 1;
  plano.normal.copy(EJES[eje]).multiplyScalar(s);
  plano.constant = s * THREE.MathUtils.lerp(caja.min[eje], caja.max[eje], lugar);
  for (const b of bloques) materiales(b, (m) => {
    const habia = !!m.clippingPlanes?.length;
    m.clippingPlanes = cortando ? [plano] : null;
    m.clipShadows = cortando;
    if (habia !== cortando) m.needsUpdate = true;
  });
  alCambiar();
}

function fila(nombre, id) {
  const f = document.createElement('fieldset');
  const titulo = document.createElement('legend');
  titulo.textContent = nombre;
  f.append(titulo, ...ESTADOS.map(([valor, texto]) => {
    const etiqueta = document.createElement('label');
    const opcion = Object.assign(document.createElement('input'), { type: 'radio', name: id, value: valor, checked: (estado.get(nombre) ?? 'visible') === valor });
    opcion.onchange = () => {
      estado.set(nombre, valor);
      bloques.filter((b) => b.datos.capa === nombre).forEach(aplicarCapa);
      alCambiar();
    };
    etiqueta.append(opcion, texto);
    return etiqueta;
  }));
  return f;
}

// Prepara el panel para el modelo cargado. Solo aparece en los que piden corte y capas.
export function prepararCapas(modelo, piezas, cambio) {
  $('capas').hidden = !modelo.corte;
  bloques = modelo.corte ? piezas : [];
  if (!modelo.corte) return;
  alCambiar = cambio;
  if (!recuerdo.has(modelo.id)) recuerdo.set(modelo.id, new Map());
  estado = recuerdo.get(modelo.id);
  const nombres = [...new Set(piezas.map((b) => b.datos.capa))];
  $('capas-lista').replaceChildren(...nombres.map((n, i) => fila(n, `capa-${i}`)));
  $('capas-lista').hidden = nombres.length < 2;
  caja = new THREE.Box3();
  for (const { datos: { pos, dim } } of piezas) { // caja amplia: la pieza puede estar girada
    const r = Math.hypot(...dim) / 2, p = new THREE.Vector3(...pos);
    caja.union(new THREE.Box3(p.clone().subScalar(r), p.clone().addScalar(r)));
  }
  $('corte-activo').checked = false;
  bloques.forEach(aplicarCapa);
  aplicarCorte();
}

// Una pieza oculta, transparente o cortada en ese punto deja pasar el clic hacia lo de atras.
export const sePuedeTocar = (b) => !b.oculta && !b.suave;
export const quedaCortado = (punto) => cortando && plano.distanceToPoint(punto) < 0;

for (const c of ['corte-activo', 'corte-eje', 'corte-lado']) $(c).onchange = aplicarCorte;
$('corte-lugar').oninput = aplicarCorte;
