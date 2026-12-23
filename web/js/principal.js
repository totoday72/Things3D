import * as THREE from 'three';
import { OrbitControls } from './../lib/addons/OrbitControls.js';
import { OBB } from './../lib/addons/OBB.js';
import { RoomEnvironment } from './../lib/addons/RoomEnvironment.js';
import { crearMundo, crearCuerpo, conectarCuerpo, inmovilizar, PASO } from './fisica.js';
import { COLORES, claveForma, geometriaDe, materialDe } from './bloques.js';
import { dibujarEntorno, dibujarPieza, giroDe, guiaDe, liberar } from './piezas/index.js';
import { aplicarVariante } from './piezas/pintura.js';
import { cargarMallas } from './piezas/cuerpo/mallas.js';
import { prepararCapas, quedaCortado, sePuedeTocar } from './capas.js';

const $ = (id) => document.getElementById(id);
const EJE_Y = new THREE.Vector3(0, 1, 0), EJE_Z = new THREE.Vector3(0, 0, 1);
const TOLERANCIA = 0.12;      // distancia maxima para contar un bloque "en su lugar"
const VEL_MAX = 9;            // velocidad del bloque que se arrastra
const MAX_HISTORIAL = 40;

// ---------- Escena ----------
const lienzo = $('escena');
const render = new THREE.WebGLRenderer({ canvas: lienzo, antialias: true });
render.setPixelRatio(Math.min(devicePixelRatio, 2));
render.shadowMap.enabled = true;
render.shadowMap.type = THREE.PCFShadowMap;
render.localClippingEnabled = true;

const escena = new THREE.Scene();
escena.background = new THREE.Color('#dbe6ea');
escena.fog = new THREE.Fog('#dbe6ea', 45, 95);
const camara = new THREE.PerspectiveCamera(42, 1, 0.1, 200);
const VISTAS_CASA = {
  modelo: { pos: new THREE.Vector3(10.5, 7.5, 15), centro: new THREE.Vector3(0, 2.6, 0) },
  piezas: { pos: new THREE.Vector3(11, 21, 25), centro: new THREE.Vector3(0, 0, 1) },
};
let vistas = VISTAS_CASA;
camara.position.copy(vistas.modelo.pos);

const control = new OrbitControls(camara, lienzo);
control.target.copy(vistas.modelo.centro);
control.maxPolarAngle = Math.PI / 2 - 0.03;
control.minDistance = 3;
control.maxDistance = 45;
control.addEventListener('start', () => { vista = null; });
control.addEventListener('change', () => { redibujar = true; });

const cielo = new THREE.HemisphereLight('#f4f9ff', '#8b9470', 1.7);
escena.add(cielo);
const sol = new THREE.DirectionalLight('#fff1d6', 2.6);
sol.position.set(12, 20, 14);
sol.castShadow = true;
sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, { left: -20, right: 20, top: 20, bottom: -20, near: 1, far: 60 });
sol.shadow.normalBias = 0.03;
escena.add(sol);

const suelo = new THREE.Mesh(
  new THREE.CircleGeometry(100, 64).rotateX(-Math.PI / 2),
  new THREE.MeshStandardMaterial({ color: '#a9b98a', roughness: 1 }));
suelo.receiveShadow = true;
escena.add(suelo);

// Al aire libre para los edificios; un taller con reflejos para las piezas de metal y plastico.
let reflejos = null;
function ponerAmbiente(taller) {
  const fondo = taller ? '#d9dcde' : '#dbe6ea';
  escena.background.set(fondo);
  escena.fog.color.set(fondo);
  suelo.material.color.set(taller ? '#8f979c' : '#a9b98a');
  if (taller && !reflejos) {
    const pmrem = new THREE.PMREMGenerator(render);
    reflejos = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
    pmrem.dispose();
  }
  escena.environment = taller ? reflejos : null;
  escena.environmentIntensity = 0.6;
  cielo.intensity = taller ? 0.25 : 1.7;
  sol.color.set(taller ? '#fff6ea' : '#fff1d6');
  sol.intensity = taller ? 1.6 : 2.6;
  sol.position.set(taller ? 7 : 12, 20, 14);
  render.toneMapping = taller ? THREE.NeutralToneMapping : THREE.NoToneMapping;
}

// ---------- Estado ----------
let mundo;
let modelo = null;            // datos del modelo cargado
let entorno = null;           // silueta y banco de trabajo, que no se arman
let bloques = [];             // piezas que el usuario mueve
let lugares = [];             // posiciones del modelo armado
let fisicaActiva = true;
let adherencia = false;       // cada pieza se queda donde esta aunque le falte apoyo
let adherenciaElegida = false; // el usuario ya uso el boton: se respeta su eleccion
let arrastre = null;
let puertasAbiertas = false;   // solo en los modelos con puertas
let seleccionado = null;
let animacion = null;
let vista = null;              // posicion hacia la que viaja la camara
let redibujar = true;
const historial = [];
// Como quedo cada modelo de montaje, para seguir donde se dejo al volver.
const avances = new Map();

const guiaNormal = new THREE.MeshBasicMaterial({ color: '#2d7dd2', transparent: true, opacity: 0.28, depthWrite: false });
const guiaActiva = new THREE.MeshBasicMaterial({ color: '#2f9d6b', transparent: true, opacity: 0.6, depthWrite: false });

function crearBloque(datos, interior) {
  const pieza = modelo.montaje ? dibujarPieza(datos, modelo, interior) : null;
  const malla = pieza ? new THREE.Group() : new THREE.Mesh(geometriaDe(datos), materialDe(datos));
  if (pieza) malla.add(pieza.suelto);
  // En la motocicleta hay cientos de piezas: las pequeñas no proyectan sombra.
  if (modelo.moto && Math.hypot(...datos.dim) < 0.6) malla.traverse((o) => { o.castShadow = false; });
  else { malla.castShadow = datos.material !== 'vidrio'; malla.receiveShadow = true; }
  const pos = new THREE.Vector3(...datos.pos);
  const quat = pieza ? giroDe(datos)
    : new THREE.Quaternion().setFromAxisAngle(EJE_Y, THREE.MathUtils.degToRad(datos.giro));
  malla.position.copy(pos);
  malla.quaternion.copy(quat);
  escena.add(malla);

  const guia = new THREE.Mesh(pieza ? guiaDe(datos, modelo.escala) : malla.geometry, guiaNormal);
  guia.position.copy(pos);
  guia.quaternion.copy(quat);
  guia.visible = false;
  escena.add(guia);

  // En un montaje solo son intercambiables las piezas iguales, como las dos RAM.
  const clave = datos.tipo ?? (pieza ? `${datos.dibujo}:${datos.dibujo === 'cable' ? datos.id : datos.dim.join('x')}` : claveForma(datos));
  const bloque = { datos, clave, malla, pieza, fijo: false, quitado: false, ...crearCuerpo(mundo, datos, pos, quat) };
  const lugar = { id: datos.id, datos, clave, pos, quat, guia, apoyos: datos.apoyos, despejar: datos.despejar ?? [], ocupante: null };
  malla.userData.bloque = bloque;
  guia.userData.lugar = lugar;
  bloques.push(bloque);
  lugares.push(lugar);
}

// En un montaje, cada pieza colocada queda atornillada o enchufada mientras siga puesto
// aquello que la sostiene. Si le falta, se suelta y cae, salvo que la adherencia la sostenga.
function fijarPiezas() {
  if (!modelo?.montaje) { bloques.forEach(sostener); return; }
  const firmes = new Set();
  let cambio = true;
  while (cambio) {
    cambio = false;
    for (const l of lugares) {
      if (l.ocupante && !firmes.has(l.id) && (adherencia || l.apoyos.every((id) => firmes.has(id)))) { firmes.add(l.id); cambio = true; }
    }
  }
  if (entorno?.banco) { // el banco se retira cuando la moto ya se sostiene sola
    const apoyo = lugares.find((l) => l.datos.clave === modelo.banco.ocultar);
    entorno.banco.visible = !(apoyo && firmes.has(apoyo.id));
  }
  const lugarDe = new Map(lugares.filter((l) => firmes.has(l.id)).map((l) => [l.ocupante, l]));
  for (const b of bloques) ponerFijo(b, lugarDe.get(b));
  mostrarPiezas();
  // El monitor o la bombilla encienden cuando no falta ninguna pieza.
  const completo = modelo.enciende !== false && firmes.size === lugares.length && !faltanEnCase();
  for (const b of bloques) b.pieza.suelto.userData.encender?.(completo);
  redibujar = true;
}

// Con adherencia, solo se mueve la pieza que el usuario lleva en la mano.
function sostener(b) {
  inmovilizar(b.cuerpo, b.fijo || (adherencia && b !== arrastre?.bloque));
}

function ponerFijo(b, lugar) {
  if (b.fijo === !!lugar) { sostener(b); return; }
  b.fijo = !!lugar;
  if (lugar) ponerPose(b, lugar.pos, lugar.quat);
  if (b.pieza.puesto !== b.pieza.suelto) {
    b.malla.remove(b.pieza.suelto, b.pieza.puesto);
    b.malla.add(b.fijo ? b.pieza.puesto : b.pieza.suelto);
  }
  conectarCuerpo(b);
  sostener(b);
  if (b === seleccionado) resaltar(b, true);
}

// ---------- Poses ----------
function ponerPose(b, pos, quat) {
  b.malla.position.copy(pos);
  b.malla.quaternion.copy(quat);
  b.cuerpo.setTranslation(pos, false);
  b.cuerpo.setRotation(quat, false);
  b.cuerpo.setLinvel({ x: 0, y: 0, z: 0 }, false);
  b.cuerpo.setAngvel({ x: 0, y: 0, z: 0 }, false);
}

function ponerQuitado(b, quitado) {
  if (b.quitado === quitado) return;
  b.quitado = quitado;
  b.malla.visible = !quitado;
  b.cuerpo.setEnabled(!quitado);
}

const despertar = () => bloques.forEach((b) => { if (!b.quitado) b.cuerpo.wakeUp(); });

// ---------- Bloques en su lugar ----------
const SIMETRIAS = [[0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]].map((q) => new THREE.Quaternion(...q));
const qTmp = new THREE.Quaternion();

// Una caja girada 180 grados se ve igual: devuelve el giro equivalente mas cercano.
function giroEquivalente(quat, lugar) {
  const opciones = lugar.datos.forma === 'caja' ? 4 : 1;
  let mejor = null, angulo = Infinity;
  for (let i = 0; i < opciones; i++) {
    qTmp.copy(lugar.quat).multiply(SIMETRIAS[i]);
    const a = quat.angleTo(qTmp);
    if (a < angulo) { angulo = a; mejor = qTmp.clone(); }
  }
  return { quat: mejor, angulo };
}

function revisarLugares() {
  // Hay piezas iguales muy juntas (los dos fusibles): cada una ocupa solo su lugar mas cercano.
  const pares = [];
  for (const l of lugares) {
    l.ocupante = null;
    for (const b of bloques) {
      if (b.quitado || b === arrastre?.bloque || b.clave !== l.clave) continue;
      const distancia = b.malla.position.distanceToSquared(l.pos);
      if (distancia > TOLERANCIA ** 2) continue;
      if (giroEquivalente(b.malla.quaternion, l).angulo > 0.12) continue;
      pares.push({ l, b, distancia });
    }
  }
  const usados = new Set();
  for (const { l, b } of pares.sort((x, y) => x.distancia - y.distancia)) {
    if (l.ocupante || usados.has(b)) continue;
    l.ocupante = b;
    usados.add(b);
  }
  const llenos = usados.size;
  if (!animacion) fijarPiezas();
  $('colocados').textContent = llenos;
  $('avance').style.transform = `scaleX(${lugares.length ? llenos / lugares.length : 0})`;
  if (!animacion) mostrarPaso();
  return llenos;
}

function obbDe(datos, pos, quat, margen) {
  const m = new THREE.Matrix4().makeRotationFromQuaternion(quat);
  return new OBB(pos.clone(),
    new THREE.Vector3(...datos.dim).multiplyScalar(0.5).subScalar(margen).clampScalar(0.004, 1e3),
    new THREE.Matrix3().setFromMatrix4(m));
}

function hayChoque(datos, pos, quat, margen, excepto) {
  const cajas = obbsDe(datos, pos, quat, margen);
  const radio = Math.hypot(...datos.dim) / 2;
  return bloques.some((b) => {
    if (b === excepto || b.quitado) return false;
    if (b.fijo && b.datos.dibujo === 'cable') return false; // un cable conectado no estorba
    const r = radio + Math.hypot(...b.datos.dim) / 2;
    if (b.malla.position.distanceToSquared(pos) > r * r) return false;
    const otras = obbsDe(b.datos, b.malla.position, b.malla.quaternion, margen);
    return cajas.some((c) => otras.some((o) => c.intersectsOBB(o)));
  });
}

// Una pieza hueca, como el case, se compone de varias cajas.
function obbsDe(datos, pos, quat, margen) {
  if (!datos.cajas) return [obbDe(datos, pos, quat, margen)];
  return datos.cajas.map(([x, y, z, ...dim]) =>
    obbDe({ dim }, new THREE.Vector3(x, y, z).applyQuaternion(quat).add(pos), quat, margen));
}

// Muestra donde puede encajar el bloque arrastrado: huecos libres y con apoyo.
function mostrarGuias() {
  for (const l of lugares) {
    l.guia.visible = !!arrastre && l.clave === arrastre.bloque.clave && !l.ocupante
      && (adherencia || l.apoyos.every((id) => lugares[id].ocupante))
      && (modelo.montaje ? !l.despejar.some((id) => lugares[id].ocupante)
        : !hayChoque(l.datos, l.pos, l.quat, 0.05, arrastre.bloque));
    l.guia.material = guiaNormal;
  }
}

// Si la pieza tomada todavia no puede colocarse, dice que hay que hacer antes.
function explicarEspera(b) {
  if (!modelo.montaje || lugares.some((l) => l.guia.visible)) return;
  const lugar = lugares.find((l) => l.clave === b.clave && !l.ocupante);
  if (!lugar) return;
  const nombres = (ids) => ids.map((id) => lugares[id].datos.nombre).join(', ');
  const faltan = adherencia ? [] : lugar.apoyos.filter((id) => !lugares[id].ocupante);
  const estorban = lugar.despejar.filter((id) => lugares[id].ocupante);
  if (faltan.length) avisar(`Antes coloca: ${nombres(faltan)}`);
  else if (estorban.length) avisar(`Antes quita: ${nombres(estorban)}`);
}

// ---------- Historial ----------
function guardarHistorial() {
  const estado = bloques.map((b) => ({
    pos: b.malla.position.clone(), quat: b.malla.quaternion.clone(), quitado: b.quitado }));
  historial.push(Object.assign(estado, { puertas: puertasAbiertas }));
  if (historial.length > MAX_HISTORIAL) historial.shift();
  $('deshacer').disabled = false;
}

function deshacer() {
  if (animacion || arrastre || !historial.length) return;
  pausarPasos();
  const estado = historial.pop();
  $('deshacer').disabled = !historial.length;
  if (estado.puertas !== puertasAbiertas) ubicarPuertas(estado.puertas);
  animarHacia(estado, 0.35);
}

// ---------- Animaciones de armar, desarmar y deshacer ----------
function animarHacia(destinos, duracion, demora = () => 0) {
  seleccionar(null);
  const piezas = bloques.map((b, i) => {
    const d = destinos[i];
    if (!d.quitado) ponerQuitado(b, false);
    if (b.pieza && (d.quitado || b.malla.position.distanceTo(d.pos) > 0.01)) ponerFijo(b, null);
    return { b, d, pos: b.malla.position.clone(), quat: b.malla.quaternion.clone(), demora: demora(i) };
  });
  const total = duracion + Math.max(...piezas.map((p) => p.demora));
  animacion = { piezas, duracion, total, t: 0 };
}

function avanzarAnimacion(dt) {
  const a = animacion;
  a.t += dt;
  for (const { b, d, pos, quat, demora, camino } of a.piezas) {
    const k = THREE.MathUtils.smoothstep(a.t - demora, 0, a.duracion);
    if (camino) { const p = camino(k); b.malla.position.copy(p.pos); b.malla.quaternion.copy(p.quat); continue; }
    b.malla.position.lerpVectors(pos, d.pos, k);
    b.malla.position.y += Math.sin(Math.PI * k) * Math.min(1.5, pos.distanceTo(d.pos) * 0.2);
    b.malla.quaternion.slerpQuaternions(quat, d.quat, k);
  }
  if (a.t < a.total) return;
  animacion = null;
  for (const { b, d } of a.piezas) {
    ponerPose(b, d.pos, d.quat);
    ponerQuitado(b, d.quitado);
  }
  revisarLugares();
  despertar();
  mostrarQuitados();
  a.alTerminar?.();
}

// ---------- Puertas ----------
// Las piezas de una puerta giran con ella sobre su bisagra. abierta: de 0 a 1.
function poseEnPuerta({ datos, cerrada }, abierta) {
  const { x = 0, y = 0, z = 0, giro, eje: sobre = 'y' } = modelo.puertas[datos.puerta];
  const eje = new THREE.Vector3(x, y, z).sub(new THREE.Vector3(...modelo.origen)).multiplyScalar(modelo.escala);
  const vuelta = new THREE.Quaternion().setFromAxisAngle(sobre === 'z' ? EJE_Z : EJE_Y, THREE.MathUtils.degToRad(giro * abierta));
  return { pos: cerrada.pos.clone().sub(eje).applyQuaternion(vuelta).add(eje), quat: vuelta.clone().multiply(cerrada.quat), vuelta };
}

// Cambia el lugar donde encajan las piezas de las puertas.
function ubicarPuertas(abiertas) {
  puertasAbiertas = abiertas;
  for (const l of lugares) {
    if (!l.datos.puerta) continue;
    l.cerrada ??= { pos: l.pos, quat: l.quat };
    Object.assign(l, poseEnPuerta(l, +abiertas));
    l.guia.position.copy(l.pos);
    l.guia.quaternion.copy(l.quat);
  }
  $('puertas').textContent = abiertas ? 'Cerrar puertas' : 'Abrir puertas';
  $('puertas').setAttribute('aria-pressed', abiertas);
}

function moverPuertas(abiertas, alTerminar) {
  if (animacion || arrastre || !modelo?.puertas) return;
  revisarLugares();
  guardarHistorial();
  const desde = +puertasAbiertas;
  ubicarPuertas(abiertas);
  const piezas = lugares.filter((l) => l.datos.puerta && l.ocupante).map((l) => ({
    b: l.ocupante, d: { pos: l.pos, quat: l.quat, quitado: false }, demora: 0,
    camino: (k) => poseEnPuerta(l, desde + (abiertas - desde) * k) }));
  animacion = { piezas, duracion: 1, total: 1, t: 0, alTerminar, puertas: true };
}

$('puertas').onclick = () => { pausarPasos(); moverPuertas(!puertasAbiertas); };

const destinoDe = (lugar, destinos) => bloques[destinos.findIndex((d) => d.pos === lugar.pos)];

function armar() {
  if (animacion || arrastre) return;
  pausarPasos();
  guardarHistorial();
  // Los bloques que ya estan en un lugar se quedan; los demas llenan los huecos.
  revisarLugares();
  const puestos = new Set(lugares.map((l) => l.ocupante).filter(Boolean));
  const libres = bloques.filter((b) => !puestos.has(b));
  const paso = Math.min(0.16, 20 / libres.length); // los modelos grandes no pasan de unos 20 segundos
  const destinos = [];
  const espera = [];
  for (const l of lugares) {
    const b = l.ocupante ?? libres.splice(libres.findIndex((x) => x.clave === l.clave), 1)[0];
    const i = bloques.indexOf(b);
    destinos[i] = { pos: l.pos, quat: giroEquivalente(b.malla.quaternion, l).quat, quitado: false };
    espera[i] = l.ocupante ? 0 : l.pos.y * 0.22;
  }
  if (modelo.montaje) { // en el orden en que se arma de verdad
    let turno = 0;
    lugares.forEach((l) => { if (!l.ocupante) espera[bloques.indexOf(destinoDe(l, destinos))] = turno++ * paso; });
  }
  vista = vistas.modelo;
  animarHacia(destinos, 0.7, (i) => espera[i]);
}

function desarmar() {
  if (animacion || arrastre) return;
  pausarPasos();
  guardarHistorial();
  const destinos = repartoEnMesa();
  const alto = Math.max(...bloques.map((b) => b.malla.position.y));
  vista = vistas.piezas;
  const paso = Math.min(0.06, 8 / bloques.length);
  animarHacia(destinos, 0.8, (i) => (modelo.montaje ? (bloques.length - i) * paso : (alto - bloques[i].malla.position.y) * 0.18));
}

// Lugar de cada pieza sobre la mesa, con el modelo desarmado.
function repartoEnMesa() {
  // Muros al frente y techo atras, en filas ordenadas por tipo.
  const destinos = [];
  const { ancho, adelante, atras } = modelo.reparto ?? { ancho: 24, adelante: 4.2, atras: -4.8 };
  const borde = ancho / 2;
  const zonas = [
    { z: adelante, signo: 1, lista: bloques.filter((b) => !vaAtras(b) && !b.datos.base) },
    { z: atras, signo: -1, lista: bloques.filter(vaAtras) },
  ];
  if (modelo.reparto?.repartir) repartirZonas(zonas);
  // La base del montaje no se mueve; si estaba quitada, vuelve a su lugar.
  bloques.forEach((b, i) => {
    if (b.datos.base) destinos[i] = { pos: lugares[i].pos, quat: lugares[i].quat, quitado: false };
  });
  for (const { z, signo, lista } of zonas) {
    lista.sort((a, b) => b.datos.dim[2] - a.datos.dim[2] || a.clave.localeCompare(b.clave));
    let x = -borde, fila = z, fondo = 0;
    for (const b of lista) {
      const [dx, dy, dz] = b.datos.dim;
      if (x + dx > borde) { x = -borde; fila += signo * (fondo + 0.35); fondo = 0; }
      destinos[bloques.indexOf(b)] = {
        pos: new THREE.Vector3(x + dx / 2, dy / 2, fila + signo * dz / 2),
        quat: new THREE.Quaternion(), quitado: false };
      x += dx + 0.35;
      fondo = Math.max(fondo, dz);
    }
  }
  return destinos;
}

// Pone lo mas voluminoso atras, hasta igualar el espacio que ocupa cada zona.
function repartirZonas([frente, fondo]) {
  const area = (b) => (b.datos.dim[0] + 0.35) * (b.datos.dim[2] + 0.35);
  frente.lista.sort((a, b) => area(b) - area(a));
  const mitad = frente.lista.reduce((t, b) => t + area(b), 0) / 2;
  for (let t = 0; t < mitad;) { const b = frente.lista.shift(); t += area(b); fondo.lista.push(b); }
}

const vaAtras = (b) => b.datos.zona === 'atras' || ['madera', 'teja', 'relleno'].includes(b.datos.material);

// ---------- Armar por pasos ----------
const RITMOS = { lenta: { mover: 1.4, pausa: 2.4 }, normal: { mover: 0.8, pausa: 0.8 }, rapida: { mover: 0.3, pausa: 0.05 } };
let automatico = null;        // { espera }: segundos que faltan para el siguiente paso
const recorrido = [];         // pasos dados, para volver atras: pieza, lugar y donde estaba

const ritmo = () => RITMOS[$('paso-ritmo').value];
const ocupado = (id) => !!lugares[id].ocupante;

// Huecos libres en el orden en que se arma de verdad.
function lugaresPendientes() {
  const libres = lugares.filter((l) => !l.ocupante);
  const listos = libres.filter((l) => l.apoyos.every(ocupado) && !l.despejar.some(ocupado));
  // Si una tapa ya puesta estorba, la pieza se coloca de todos modos.
  return listos.length ? listos : libres;
}

function moverPieza(b, pos, quat, alTerminar) {
  ponerQuitado(b, false);
  if (b.pieza) ponerFijo(b, null);
  const { mover: duracion } = ritmo();
  const pieza = { b, d: { pos, quat, quitado: false }, pos: b.malla.position.clone(), quat: b.malla.quaternion.clone(), demora: 0 };
  animacion = { piezas: [pieza], duracion, total: duracion, t: 0, alTerminar };
}

// Coloca la pieza que sigue. Devuelve false si no quedaba ninguna.
function pasoSiguiente() {
  if (animacion || arrastre || !modelo) return true;
  if (!adherencia) { ponerAdherencia(true); avisar('Adherencia activada, para que nada se caiga entre un paso y otro'); }
  revisarLugares();
  const [lugar, despues] = lugaresPendientes();
  if (!lugar) return false;
  if (modelo.puertas && !puertasAbiertas) { moverPuertas(true, pasoSiguiente); return true; } // cerradas taparian el interior
  guardarHistorial();
  const puestas = new Set(lugares.map((l) => l.ocupante));
  const propia = bloques[lugar.id];
  const b = puestas.has(propia) ? bloques.find((x) => !puestas.has(x) && x.clave === lugar.clave) : propia;
  recorrido.push({ b, lugar, pos: b.malla.position.clone(), quat: b.malla.quaternion.clone() });
  seleccionar(b);
  seguirPieza(lugar, despues);
  moverPieza(b, lugar.pos, giroEquivalente(b.malla.quaternion, lugar).quat, () => {
    if (automatico) automatico.espera = ritmo().pausa;
    if (lugares.every((l) => l.ocupante)) { pausarPasos(); vista = vistas.modelo; avisarCompleto(); }
  });
  mostrarPaso();
  return true;
}

// Devuelve a la mesa la ultima pieza colocada.
function pasoAnterior() {
  if (animacion || arrastre || !modelo) return;
  pausarPasos();
  revisarLugares();
  let paso = recorrido.pop();
  while (paso && paso.lugar.ocupante !== paso.b) paso = recorrido.pop();
  if (!paso) { // el modelo no se armo por pasos: sale la ultima que no sostiene ni tapa a otra
    const sostienen = new Set(lugares.filter((l) => l.ocupante).flatMap((l) => l.apoyos));
    const lugar = lugares.findLast((l) => l.ocupante && !l.datos.base && !sostienen.has(l.id) && !l.despejar.some(ocupado));
    if (!lugar) return;
    const b = lugar.ocupante;
    paso = { b, lugar, ...repartoEnMesa()[bloques.indexOf(b)] };
  }
  if (!adherencia) ponerAdherencia(true);
  guardarHistorial();
  seleccionar(paso.b);
  seguirPieza(paso.lugar);
  moverPieza(paso.b, paso.pos, paso.quat);
  mostrarPaso();
}

// Acerca la camara al lugar de la pieza. Cambia de lado solo si tambien lo pide la que sigue.
function seguirPieza(lugar, despues) {
  if (!$('paso-seguir').checked || $('paso-ritmo').value === 'rapida') {
    if (recorrido.length <= 1) vista = vistas.modelo;
    return;
  }
  const { pos, centro } = vistas.modelo, entera = pos.distanceTo(centro);
  const desde = recorrido.length <= 1 ? vistas.modelo : vista ?? { pos: camara.position, centro: control.target };
  const hacia = desde.pos.clone().sub(desde.centro);
  const lado = (l) => Math.sign(Math.abs(l.pos.z) > entera * 0.02 ? l.pos.z : 0);
  if (modelo.moto && lado(lugar) * hacia.z < 0 && (!despues || lado(despues) === lado(lugar))) hacia.z *= -1;
  if (lugar.datos.mira) { // la pieza dice desde donde se ve mejor
    hacia.set(...lugar.datos.mira);
    if (lugar.vuelta) hacia.applyQuaternion(lugar.vuelta);
  }
  hacia.setLength(THREE.MathUtils.clamp(Math.hypot(...lugar.datos.dim) * 2.6, entera * 0.42, entera));
  const punto = lugar.pos.clone();
  vista = { pos: punto.clone().add(hacia), centro: punto };
  vista.pos.y = Math.max(vista.pos.y, 0.6);
}

// Con el modelo ya completo, primero se desarma.
function empezarPasos(continuar) {
  if (animacion || arrastre || !modelo) return;
  revisarLugares();
  if (lugares.some((l) => !l.ocupante)) { continuar(); return; }
  desdeCero(continuar);
}

function desdeCero(alTerminar) {
  if (animacion || arrastre || !modelo) return;
  recorrido.length = 0;
  desarmar();
  animacion.alTerminar = () => { mostrarPaso(); alTerminar?.(); };
}

function pausarPasos() {
  automatico = null;
  $('paso-auto').textContent = '▶ Automático';
  $('paso-auto').setAttribute('aria-pressed', false);
}

function alternarAutomatico() {
  if (automatico) { pausarPasos(); return; }
  empezarPasos(() => {
    automatico = { espera: 0 };
    $('paso-auto').textContent = '⏸ Pausar';
    $('paso-auto').setAttribute('aria-pressed', true);
  });
}

function mostrarPaso() {
  const puestas = lugares.filter((l) => l.ocupante).length;
  const actual = animacion?.piezas.length === 1 && !animacion.puertas ? animacion.piezas[0] : null;
  const coloca = actual && recorrido.at(-1)?.b === actual.b;
  $('paso-texto').textContent = actual
    ? `Paso ${puestas + (coloca ? 1 : -1)} de ${lugares.length}: ${coloca ? '' : 'sale '}${actual.b.datos.nombre}`
    : `${puestas} de ${lugares.length} piezas colocadas`;
}

$('paso-cero').onclick = () => desdeCero();
$('paso-atras').onclick = pasoAnterior;
$('paso-auto').onclick = alternarAutomatico;
$('paso-ritmo').onchange = () => { $('paso-seguir').disabled = $('paso-ritmo').value === 'rapida'; }; // en rápida la vista queda fija
$('paso-sigue').onclick = () => { pausarPasos(); empezarPasos(pasoSiguiente); };

// ---------- Quitar y devolver ----------
function quitar(b) {
  if (!b || b.quitado || animacion || arrastre) return;
  pausarPasos();
  guardarHistorial();
  seleccionar(null);
  ponerQuitado(b, true);
  despertar();
  revisarLugares();
  mostrarQuitados();
  redibujar = true;
}

function devolver(b) {
  if (animacion || arrastre) return;
  guardarHistorial();
  const pos = new THREE.Vector3(0, b.datos.dim[1] / 2 + 0.05, 5.5);
  const quat = new THREE.Quaternion();
  buscarEspacio(b, pos, quat);
  ponerPose(b, pos, quat);
  ponerQuitado(b, false);
  seleccionar(b);
  despertar();
  mostrarQuitados();
  redibujar = true;
}

function buscarEspacio(b, pos, quat) {
  while (hayChoque(b.datos, pos, quat, 0.01, b)) pos.y += 0.1;
}

function mostrarQuitados() {
  const grupos = new Map();
  for (const b of bloques) {
    if (b.quitado) grupos.set(b.clave, [...(grupos.get(b.clave) ?? []), b]);
  }
  $('quitados').hidden = !grupos.size;
  $('quitados-lista').replaceChildren(...[...grupos.values()].map((lista) => {
    const { nombre, material, dim } = lista[0].datos;
    const boton = document.createElement('button');
    const muestra = document.createElement('i');
    muestra.style.background = COLORES[material] ?? '#2c2f34';
    const cuenta = document.createElement('span');
    cuenta.textContent = `× ${lista.length}`;
    boton.append(muestra, nombre === 'Relleno' ? `${nombre} ${dim[2]} m` : nombre, cuenta);
    boton.onclick = () => devolver(lista.at(-1));
    return boton;
  }));
}

function resaltar(b, si) {
  if (!b.pieza) { b.malla.material.emissive.set(si ? '#5a3c10' : '#000000'); return; }
  for (const aspecto of [b.pieza.suelto, b.pieza.puesto]) {
    aspecto.traverse(({ material: m }) => {
      // Las luces y la pantalla conservan su propio brillo.
      if (!m || m.emissiveMap || m.userData.luz || (m.emissive.getHex() && !m.userData.resaltado)) return;
      m.emissive.set(si ? '#2e1c05' : '#000000');
      m.userData.resaltado = si;
    });
  }
}

function seleccionar(b) {
  if (seleccionado) resaltar(seleccionado, false);
  seleccionado = b;
  if (b) resaltar(b, true);
  $('quitar').disabled = !b || b.quitado;
  mostrarFicha(b);
  mostrarPiezas();
  redibujar = true;
}

// ---------- Ficha y lista de piezas ----------
let fichaVista = false;
function mostrarFicha(b) {
  const info = b?.datos.info;
  $('ficha').hidden = !info;
  if (!info) return;
  // La primera ficha pliega los controles, para que quepa completa.
  if (!fichaVista && $('ayuda-boton').getAttribute('aria-expanded') === 'true') $('ayuda-boton').click();
  fichaVista = true;
  $('ficha-nombre').textContent = b.datos.nombre;
  $('ficha-definicion').textContent = info.definicion;
  $('ficha-uso').textContent = info.uso;
  $('ficha-conexion').textContent = info.conexion;
  $('ficha-original').parentElement.hidden = !info.original;
  $('ficha-original-titulo').textContent = modelo.original ?? 'En la moto original';
  $('ficha-original').textContent = info.original ?? '';
  $('ficha-cerca').hidden = !modelo.moto || b.quitado;
  $('ficha-cerca').onclick = () => verDeCerca(b);
  $('ficha-abrir').hidden = !b.datos.abre;
  $('ficha-abrir').textContent = b.datos.abreTexto ?? 'Abrir y armar el case';
  $('ficha-abrir').onclick = () => cargarModelo(b.datos.abre);
  $('ficha-detalle').hidden = !b.datos.detalle;
  if (b.datos.detalle) {
    const [otro, texto] = b.datos.detalle;
    $('ficha-detalle').textContent = texto;
    $('ficha-detalle').onclick = () => cargarModelo(otro);
  }
  $('ficha').scrollTop = 0;
}

// Acerca la camara sin cambiar el angulo desde el que se mira.
function verDeCerca(b) {
  const centro = b.malla.position.clone();
  const lejos = Math.max(control.minDistance, Math.hypot(...b.datos.dim) * 1.9);
  const hacia = camara.position.clone().sub(control.target).setLength(lejos);
  vista = { pos: centro.clone().add(hacia), centro };
}

let filas = [];
function crearListaPiezas() {
  $('piezas').hidden = !modelo.montaje;
  filas = modelo.montaje ? bloques.map((b) => {
    const boton = document.createElement('button');
    const estado = document.createElement('span');
    boton.append(b.datos.nombre, estado);
    boton.onclick = () => { if (!animacion && !arrastre) seleccionar(b); };
    return { b, boton, estado };
  }) : [];
  // Con muchas piezas, la lista va por secciones.
  const secciones = new Map();
  for (const f of filas) {
    const s = f.b.datos.seccion;
    if (!secciones.has(s)) secciones.set(s, []);
    secciones.get(s).push(f.boton);
  }
  $('piezas-lista').replaceChildren(...[...secciones].flatMap(([nombre, botones]) => {
    if (!nombre) return botones;
    const titulo = document.createElement('h3');
    titulo.textContent = nombre;
    return [titulo, ...botones];
  }));
}

function mostrarPiezas() {
  for (const { b, boton, estado } of filas) {
    const t = b.quitado ? 'Quitada' : b.fijo ? 'Puesta' : 'Suelta';
    if (estado.textContent !== t) estado.textContent = t;
    boton.classList.toggle('puesta', b.fijo);
    boton.setAttribute('aria-pressed', b === seleccionado);
  }
}

// ---------- Arrastrar ----------
const rayo = new THREE.Raycaster();
const puntero = new THREE.Vector2();
const golpe = new THREE.Vector3();
const planoSuelo = new THREE.Plane();

function apuntar(e) {
  puntero.set((e.clientX / innerWidth) * 2 - 1, 1 - (e.clientY / innerHeight) * 2);
  rayo.setFromCamera(puntero, camara);
}

function bloqueBajoCursor(excepto) {
  const mallas = bloques.filter((b) => !b.quitado && b !== excepto && sePuedeTocar(b)).map((b) => b.malla);
  return rayo.intersectObjects(mallas, true).find((t) => !quedaCortado(t.point));
}

function bloqueDe(objeto) {
  while (!objeto.userData.bloque) objeto = objeto.parent;
  return objeto.userData.bloque;
}

let pulsado = null; // bloque presionado que todavia no se arrastra

// En fase de captura, para apagar la camara antes de que reciba el evento.
lienzo.addEventListener('pointerdown', (e) => {
  if (e.button !== 0 || !e.isPrimary || animacion || !mundo) return;
  apuntar(e);
  const toque = bloqueBajoCursor();
  if (!toque) { seleccionar(null); return; }
  control.enabled = false;
  vista = null;
  lienzo.setPointerCapture(e.pointerId);
  const b = bloqueDe(toque.object);
  seleccionar(b);
  pulsado = { b, punto: toque.point.clone(), x: e.clientX, y: e.clientY };
}, true);

lienzo.addEventListener('pointermove', (e) => {
  if (!e.isPrimary || !mundo) return;
  apuntar(e);
  if (pulsado && !arrastre && Math.hypot(e.clientX - pulsado.x, e.clientY - pulsado.y) > 5) empezarArrastre();
  if (arrastre) { redibujar = true; return; }
  if (e.pointerType === 'mouse' && !e.buttons) {
    lienzo.classList.toggle('sobre-bloque', !!bloqueBajoCursor());
  }
});

function empezarArrastre() {
  const { b, punto } = pulsado;
  pausarPasos();
  guardarHistorial();
  // Una pieza montada sale hacia la camara, para no quedar atrapada dentro del case.
  const salida = b.fijo ? modelo.sacar : 0;
  if (b.pieza) ponerFijo(b, null);
  const euler = new THREE.Euler().setFromQuaternion(b.malla.quaternion, 'YXZ');
  arrastre = {
    bloque: b,
    distancia: Math.max(3, punto.clone().sub(camara.position).dot(camara.getWorldDirection(new THREE.Vector3())) - salida),
    agarre: b.malla.position.clone().sub(punto),
    // El bloque se endereza al tomarlo, al cuarto de vuelta mas cercano.
    giro: Math.round(euler.y / (Math.PI / 2)) * (Math.PI / 2),
    quat: new THREE.Quaternion(),
    destino: b.malla.position.clone(),
    lugar: null,
    solido: false,
  };
  // Atraviesa a sus vecinos hasta quedar libre; despues ya puede empujar.
  sostener(b);
  b.colision.setSensor(true);
  b.cuerpo.setGravityScale(0, false);
  b.cuerpo.enableCcd(true);
  despertar();
  revisarLugares();
  mostrarGuias();
  explicarEspera(b);
  lienzo.classList.add('moviendo');
}

function actualizarArrastre() {
  const a = arrastre;
  const frente = camara.getWorldDirection(new THREE.Vector3());
  const medio = a.bloque.datos.dim[1] / 2;

  // Un hueco solo cuenta si se ve, es decir, si no lo tapa otro bloque.
  const guias = lugares.filter((l) => l.guia.visible);
  const toque = rayo.intersectObjects(guias.map((l) => l.guia), false)[0];
  const tapa = toque && bloqueBajoCursor(a.bloque);
  if (modelo.montaje) a.lugar = toque?.object.userData.lugar ?? lugarCercano(guias);
  else a.lugar = toque && (!tapa || toque.distance < tapa.distance + 0.1) ? toque.object.userData.lugar : null;
  for (const l of guias) l.guia.material = l === a.lugar ? guiaActiva : guiaNormal;

  if (a.lugar) {
    a.destino.copy(a.lugar.pos);
    a.quat.copy(giroEquivalente(a.bloque.malla.quaternion, a.lugar).quat);
  } else {
    const alturaAgarre = medio - a.agarre.y + 0.02;
    const t = a.distancia / rayo.ray.direction.dot(frente);
    rayo.ray.at(t, golpe);
    if (golpe.y < alturaAgarre) {
      // Bajo el horizonte del plano, el bloque se desliza sobre el suelo.
      planoSuelo.set(EJE_Y, -alturaAgarre);
      if (!rayo.ray.intersectPlane(planoSuelo, golpe)) rayo.ray.at(t, golpe);
    }
    a.destino.copy(golpe).add(a.agarre);
    a.destino.y = Math.max(a.destino.y, medio + 0.02);
    a.destino.x = THREE.MathUtils.clamp(a.destino.x, -30, 30);
    a.destino.z = THREE.MathUtils.clamp(a.destino.z, -30, 30);
    a.quat.setFromAxisAngle(EJE_Y, a.giro);
  }

  const { malla } = a.bloque;
  const solido = !a.lugar && fisicaActiva && !modelo.montaje
    && (a.solido || !hayChoque(a.bloque.datos, malla.position, malla.quaternion, -0.03, a.bloque));
  if (solido !== a.solido) {
    a.solido = solido;
    a.bloque.colision.setSensor(!solido);
  }
}

// Hay huecos muy delgados (M.2, RAM): basta con pasar cerca con el cursor.
function lugarCercano(guias) {
  let mejor = null, minima = 34;
  for (const l of guias) {
    golpe.copy(l.pos).project(camara);
    const d = Math.hypot((golpe.x - puntero.x) * innerWidth, (golpe.y - puntero.y) * innerHeight) / 2;
    if (d < minima) { minima = d; mejor = l; }
  }
  return mejor;
}

// Lleva el bloque hacia el cursor con velocidad limitada, para que empuje sin explotar.
function moverArrastrado(dt) {
  const { bloque, destino, quat } = arrastre;
  const { malla, cuerpo } = bloque;
  const v = destino.clone().sub(malla.position).multiplyScalar(Math.min(0.35 / dt, 21)).clampLength(0, VEL_MAX);
  if (!fisicaActiva) {
    malla.position.addScaledVector(v, dt);
    malla.quaternion.slerp(quat, 0.3);
    cuerpo.setTranslation(malla.position, false);
    cuerpo.setRotation(malla.quaternion, false);
    return;
  }
  cuerpo.setLinvel(v, true);
  const dq = quat.clone().multiply(malla.quaternion.clone().invert());
  if (dq.w < 0) dq.set(-dq.x, -dq.y, -dq.z, -dq.w);
  const angulo = 2 * Math.acos(Math.min(1, dq.w));
  const w = new THREE.Vector3(dq.x, dq.y, dq.z);
  if (w.lengthSq() > 1e-10) w.setLength(Math.min(angulo * 15, 12)); else w.set(0, 0, 0);
  cuerpo.setAngvel(w, true);
}

function soltar() {
  control.enabled = true;
  pulsado = null;
  if (!arrastre) return;
  const { bloque: b, lugar, solido } = arrastre;
  lienzo.classList.remove('moviendo');
  b.cuerpo.setGravityScale(1, false);
  b.cuerpo.enableCcd(false);
  b.colision.setSensor(false);

  if (lugar) {
    ponerPose(b, lugar.pos, arrastre.quat);
    // Acomoda los vecinos que se corrieron un poco, para que todo calce.
    for (const l of lugares) {
      if (l.ocupante) ponerPose(l.ocupante, l.pos, giroEquivalente(l.ocupante.malla.quaternion, l).quat);
    }
  } else if (adherencia) {
    ponerPose(b, b.malla.position.clone(), b.malla.quaternion.clone()); // se queda donde la sueltan
  } else if (!solido) {
    const pos = b.malla.position.clone();
    buscarEspacio(b, pos, b.malla.quaternion);
    ponerPose(b, pos, b.malla.quaternion);
  } else {
    const v = new THREE.Vector3().copy(b.cuerpo.linvel()).clampLength(0, 3);
    b.cuerpo.setLinvel(v, true);
    b.cuerpo.setAngvel({ x: 0, y: 0, z: 0 }, true);
  }
  arrastre = null;
  mostrarGuias();
  despertar();
  if (revisarLugares() === lugares.length && lugar) avisarCompleto();
  redibujar = true;
}

function faltanEnCase() {
  const caso = bloques.find((b) => b.datos.abre);
  return caso ? caso.total - caso.puestas : 0;
}

function avisarCompleto() {
  const faltan = faltanEnCase(), caso = bloques.find((b) => b.datos.abre);
  if (faltan) avisar(`Todo conectado, pero ${caso.datos.abreNombre ?? (modelo.moto ? 'al motor' : 'al case')} le ${faltan === 1 ? 'falta 1 pieza' : `faltan ${faltan} piezas`}`);
  else avisar(modelo.montaje ? `${modelo.nombre}: armado completo` : 'Modelo completo');
}

lienzo.addEventListener('pointerup', (e) => { if (e.isPrimary) soltar(); });
lienzo.addEventListener('pointercancel', soltar);
addEventListener('blur', soltar);

lienzo.addEventListener('wheel', (e) => {
  if (!arrastre) return;
  e.preventDefault();
  arrastre.distancia = THREE.MathUtils.clamp(arrastre.distancia - Math.sign(e.deltaY) * 0.4, 2, 50);
}, { passive: false });

lienzo.addEventListener('dblclick', () => quitar(seleccionado));

addEventListener('keydown', (e) => {
  const tecla = e.key.toLowerCase();
  if ((e.ctrlKey || e.metaKey) && tecla === 'z') { e.preventDefault(); deshacer(); }
  else if (tecla === 'delete' || tecla === 'backspace') quitar(seleccionado);
  else if (arrastre && tecla === 'q') arrastre.giro += Math.PI / 2;
  else if (arrastre && tecla === 'e') arrastre.giro -= Math.PI / 2;
});

// ---------- Botones ----------
$('armar').onclick = armar;
$('desarmar').onclick = desarmar;
$('deshacer').onclick = deshacer;
$('quitar').onclick = () => quitar(seleccionado);
$('fisica').onclick = () => {
  fisicaActiva = !fisicaActiva;
  $('fisica').setAttribute('aria-pressed', fisicaActiva);
  $('fisica').textContent = fisicaActiva ? 'Física: activa' : 'Física: en pausa';
  if (fisicaActiva) despertar();
  else avisar('En pausa las piezas no se caen');
};
$('adherencia').onclick = () => {
  adherenciaElegida = true;
  ponerAdherencia(!adherencia);
  avisar(adherencia ? 'Las piezas se quedan donde están' : 'Las piezas sin apoyo se caen');
};

// Con la adherencia activa nada puede caerse, asi que pausar la fisica no tendria efecto.
function ponerAdherencia(si) {
  adherencia = si;
  $('adherencia').setAttribute('aria-pressed', si);
  $('adherencia').textContent = si ? 'Adherencia: activa' : 'Adherencia: apagada';
  $('fisica').disabled = si;
  $('fisica').title = si ? 'Apaga la adherencia para que las piezas puedan caerse' : '';
  if (animacion) return; // al terminar, la animacion revisa cada pieza
  revisarLugares();
  if (arrastre) mostrarGuias();
  if (!si) despertar();
  redibujar = true;
}
$('ayuda-boton').onclick = (e) => {
  const abierta = e.currentTarget.getAttribute('aria-expanded') === 'true';
  e.currentTarget.setAttribute('aria-expanded', !abierta);
};
if (innerWidth <= 760) $('ayuda-boton').click();

let relojAviso;
function avisar(texto, fijo = false) {
  $('aviso').textContent = texto;
  $('aviso').classList.add('visible');
  clearTimeout(relojAviso);
  if (!fijo) relojAviso = setTimeout(() => $('aviso').classList.remove('visible'), 2200);
}

// ---------- Ciclo principal ----------
let anterior = 0, sobrante = 0, cuadro = 0;

// Las piezas de la moto van unas dentro de otras. Al soltarse el motor fisico las separa
// de golpe: se limita su velocidad para que caigan y se acomoden, sin salir disparadas.
function calmar() {
  for (const b of bloques) {
    if (b.quitado || b.fijo || b === arrastre?.bloque || b.cuerpo.isSleeping()) continue;
    const v = b.cuerpo.linvel(), lado = Math.hypot(v.x, v.z), k = lado > 1.5 ? 1.5 / lado : 1;
    if (k < 1 || v.y > 1) b.cuerpo.setLinvel({ x: v.x * k, y: Math.min(v.y, 1), z: v.z * k }, false);
    const w = b.cuerpo.angvel(), giro = Math.hypot(w.x, w.y, w.z);
    if (giro > 6) b.cuerpo.setAngvel({ x: w.x * 6 / giro, y: w.y * 6 / giro, z: w.z * 6 / giro }, false);
  }
}

function pasoFisico() {
  if (arrastre) moverArrastrado(PASO);
  if (!fisicaActiva) return !!arrastre;
  mundo.step();
  if (modelo?.moto) calmar();
  let movimiento = false;
  for (const b of bloques) {
    if (b.quitado || b.cuerpo.isFixed() || b.cuerpo.isSleeping()) continue;
    movimiento = true;
    b.malla.position.copy(b.cuerpo.translation());
    b.malla.quaternion.copy(b.cuerpo.rotation());
  }
  return movimiento;
}

function avanzar(dt) {
  if (animacion) { avanzarAnimacion(dt); redibujar = true; return; }
  if (automatico && !arrastre && (automatico.espera -= dt) <= 0) {
    if (!pasoSiguiente()) pausarPasos();
    return;
  }
  if (arrastre) actualizarArrastre();
  sobrante = Math.min(sobrante + dt, PASO * 3); // en equipos lentos va mas despacio, sin saltos
  let movimiento = false;
  while (sobrante >= PASO) {
    movimiento = pasoFisico() || movimiento;
    sobrante -= PASO;
  }
  if (movimiento) {
    redibujar = true;
    if (++cuadro % 12 === 0) { revisarLugares(); if (arrastre) mostrarGuias(); }
  }
}

function ciclo(ahora) {
  avanzar(Math.min((ahora - anterior) / 1000, 0.1));
  anterior = ahora;
  if (vista) {
    camara.position.lerp(vista.pos, 0.07);
    control.target.lerp(vista.centro, 0.07);
    if (camara.position.distanceTo(vista.pos) < 0.05) vista = null;
  }
  control.update();
  if (redibujar) { redibujar = false; render.render(escena, camara); }
}

function ajustarTamano() {
  render.setSize(innerWidth, innerHeight, false);
  camara.aspect = innerWidth / innerHeight;
  camara.fov = camara.aspect < 1 ? 62 : 42;
  camara.updateProjectionMatrix();
  redibujar = true;
}
addEventListener('resize', ajustarTamano);

// ---------- Menu y carga de modelos ----------
async function pedir(ruta) {
  const respuesta = await fetch(ruta);
  if (!respuesta.ok) throw new Error(`El servidor respondió ${respuesta.status}`);
  return respuesta.json();
}

function vaciarEscena() {
  soltar();
  pausarPasos();
  seleccionar(null);
  if (animacion) { animacion.alTerminar = null; animacion.t = animacion.total; avanzarAnimacion(0); }
  recorrido.length = 0;
  if (modelo?.montaje) {
    avances.set(modelo.id, {
      puertas: puertasAbiertas,
      poses: bloques.map((b) => ({ pos: b.malla.position.clone(), quat: b.malla.quaternion.clone(), quitado: b.quitado })),
      puestas: new Set(lugares.filter((l) => l.ocupante?.fijo).map((l) => l.id)),
    });
  }
  bloques.forEach((b, i) => {
    escena.remove(b.malla, lugares[i].guia);
    if (b.pieza) {
      liberar(b.pieza.suelto);
      if (b.pieza.puesto !== b.pieza.suelto) liberar(b.pieza.puesto);
      lugares[i].guia.geometry.dispose();
    } else b.malla.material.dispose();
    mundo.removeRigidBody(b.cuerpo);
  });
  for (const o of [entorno?.silueta, entorno?.banco]) if (o) { escena.remove(o); liberar(o); }
  entorno = null;
  bloques = [];
  lugares = [];
  historial.length = 0;
  $('deshacer').disabled = true;
  mostrarQuitados();
}

const vistasDe = (v) => Object.fromEntries(Object.entries(v).map(([k, { pos, centro }]) =>
  [k, { pos: new THREE.Vector3(...pos), centro: new THREE.Vector3(...centro) }]));

// ---------- Color de las motocicletas ----------
const motoDe = new Map();      // id de cada parte -> motocicleta del menu
const colorDe = new Map();     // motocicleta -> color elegido

const pintar = () => { aplicarVariante(colorDe.get(motoDe.get(modelo.id)), escena); redibujar = true; };

// Botones con los colores de la moto. El cambio se ve al momento, sin perder lo armado.
function selectorColor(moto) {
  const caja = document.createElement('fieldset');
  caja.className = 'colores';
  const titulo = document.createElement('legend');
  titulo.textContent = 'Elige el color';
  const muestras = document.createElement('div');
  const texto = document.createElement('p');
  const nombre = document.createElement('strong');
  const detalle = document.createElement('span');
  texto.append(nombre, ' ', detalle);
  const elegir = (v) => {
    colorDe.set(moto, v);
    nombre.textContent = `${v.nombre}.`;
    detalle.textContent = v.detalle;
  };
  muestras.append(...moto.colores.map((v, i) => {
    const opcion = document.createElement('input');
    Object.assign(opcion, { type: 'radio', name: `color-${moto.id}`, value: v.id, title: v.nombre, checked: i === 0 });
    opcion.setAttribute('aria-label', v.nombre);
    opcion.style.background = `linear-gradient(135deg, ${v.muestra[0]} 58%, ${v.muestra[1]} 58%)`;
    opcion.onchange = () => { elegir(v); if (modelo && motoDe.get(modelo.id) === moto) pintar(); };
    return opcion;
  }));
  elegir(moto.colores[0]);
  caja.append(titulo, muestras, texto);
  return caja;
}

let cargaActual = 0; // si se eligen dos modelos seguidos, solo cuenta el ultimo

async function cargarModelo(id) {
  const carga = ++cargaActual;
  avisar('Cargando…', true);
  try {
    const nuevo = await pedir(`/api/modelos/${encodeURIComponent(id)}`);
    // Una pieza puede ser otro modelo entero, como el case: se dibuja con lo que lleva dentro.
    const conjunto = nuevo.bloques.find((b) => b.abre);
    const dentro = conjunto && await pedir(`/api/modelos/${encodeURIComponent(conjunto.abre)}`);
    await cargarMallas(nuevo.mallas);
    if (carga !== cargaActual) return;
    vaciarEscena();
    modelo = { ...nuevo, id };
    pintar();
    ponerAmbiente(!!modelo.montaje);
    vistas = modelo.vistas ? vistasDe(modelo.vistas) : VISTAS_CASA;
    let interior = null;
    if (dentro) {
      const todas = new Set(dentro.bloques.map((b) => b.id));
      interior = { modelo: dentro, puestas: new Set(avances.get(conjunto.abre)?.puestas ?? todas) };
    }
    const cuenta = interior && { total: interior.modelo.bloques.length, puestas: interior.puestas.size };
    interior?.puestas.add(0); // el chasis siempre se ve, para poder tomarlo
    modelo.bloques.forEach((b) => crearBloque(b, interior));
    if (cuenta) Object.assign(bloques.find((b) => b.datos.abre), cuenta);
    if (modelo.moto) {
      entorno = dibujarEntorno(modelo);
      for (const o of [entorno.silueta, entorno.banco]) if (o) escena.add(o);
    }
    control.minDistance = modelo.moto ? 0.8 : 3;
    prepararCapas(modelo, bloques, () => { redibujar = true; });
    crearListaPiezas();
    const avance = avances.get(id);
    $('puertas').hidden = !modelo.puertas;
    ubicarPuertas(!!modelo.puertas && (avance?.puertas ?? !modelo.puertasCerradas));
    for (const b of bloques) if (b.datos.puerta && !avance) ponerPose(b, lugares[b.datos.id].pos, lugares[b.datos.id].quat);
    if (avance) {
      bloques.forEach((b, i) => {
        const { pos, quat, quitado } = avance.poses[i];
        ponerPose(b, pos, quat);
        ponerQuitado(b, quitado);
      });
      mostrarQuitados();
    }
    $('titulo').textContent = modelo.nombre;
    $('total').textContent = lugares.length;
    $('estado').hidden = false;
    $('menu-ayuda').hidden = true;
    for (const boton of ['armar', 'desarmar', 'adherencia', 'paso-cero', 'paso-atras', 'paso-auto', 'paso-sigue']) $(boton).disabled = false;
    // La casa empieza con piezas que se caen, y los montajes con piezas que se sostienen.
    ponerAdherencia(adherenciaElegida ? adherencia : !!modelo.montaje);
    for (const boton of $('menu-lista').querySelectorAll('button')) {
      boton.setAttribute('aria-current', boton.dataset.modelo === id);
      if (boton.dataset.modelo === id) for (let d = boton.closest('details'); d; d = d.parentElement.closest('details')) d.open = true;
    }
    const armado = revisarLugares() > lugares.length / 2;
    despertar();
    vista = armado ? vistas.modelo : vistas.piezas;
    redibujar = true;
    $('aviso').classList.remove('visible');
  } catch (error) {
    console.error(error);
    if (carga === cargaActual) avisar(`No se pudo cargar el modelo: ${error.message}`, true);
  }
}

function mostrarMenu(categorias) {
  $('menu-lista').replaceChildren(...categorias.map(({ nombre, modelos }) => {
    const grupo = document.createElement('details');
    const titulo = document.createElement('summary');
    titulo.textContent = nombre;
    const opcion = (m) => {
      if (m.partes) { // submenu: el modelo completo y cada una de sus partes
        const sub = document.createElement('details');
        sub.className = 'submenu';
        const s = document.createElement('summary');
        s.textContent = m.nombre;
        m.partes.forEach((p) => motoDe.set(p.id, m));
        sub.append(s, ...(m.colores.length ? [selectorColor(m)] : []), ...m.partes.map(opcion));
        return sub;
      }
      const boton = document.createElement('button');
      boton.textContent = m.nombre;
      boton.dataset.modelo = m.id;
      boton.onclick = () => cargarModelo(m.id);
      return boton;
    };
    grupo.append(titulo, ...modelos.map(opcion));
    return grupo;
  }));
}

async function iniciar() {
  const [categorias, m] = await Promise.all([pedir('/api/modelos'), crearMundo()]);
  mundo = m;
  mostrarMenu(categorias);
  ajustarTamano();
  $('aviso').classList.remove('visible');
  render.setAnimationLoop(ciclo);
  // Acceso desde la consola del navegador, util para pruebas.
  window.things3d = { camara, escena, render, mundo, avanzar, quitar, deshacer, armar, desarmar, revisarLugares, ponerAdherencia, cargarModelo, seleccionar, pasoSiguiente, pasoAnterior, moverPuertas,
    get vista() { return vista; }, get control() { return control; }, get animacion() { return animacion; }, get automatico() { return automatico; },
    get bloques() { return bloques; }, get lugares() { return lugares; } };
}

avisar('Cargando…', true);
iniciar().catch((error) => {
  console.error(error);
  avisar(`No se pudo iniciar: ${error.message}`, true);
});
