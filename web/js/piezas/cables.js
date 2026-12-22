// Cables: cada uno tiene dos aspectos, enrollado (suelto) y siguiendo su ruta (puesto).
import * as THREE from 'three';
import { Dibujo, M } from './taller.js';

// hilos: color de cada hilo; filas: capas del mazo; r: radio; paso: separacion entre hilos.
// punta(d, centro, base): dibuja el conector en un extremo; base es una matriz de giro.
const repetir = (n, ...m) => Array.from({ length: n }, (_, i) => m[i % m.length]);
const ESTILOS = {
  atx: { hilos: repetir(12, M.negro, M.negro, M.grafito), filas: 2, r: 0.17, paso: 0.4, punta: [5.2, 1.1, 1.6, M.negro] },
  eps: { hilos: repetir(4, M.negro, M.grafito), filas: 2, r: 0.17, paso: 0.42, punta: [2, 1.1, 1.5, M.negro] },
  pcie: { hilos: repetir(4, M.negro, M.grafito), filas: 2, r: 0.17, paso: 0.42, punta: [2, 1.1, 1.5, M.negro] },
  sataPoder: { hilos: [M.amarillo, M.negro, M.rojo, M.negro, M.naranja], filas: 1, r: 0.13, paso: 0.3, punta: [2.5, 0.65, 1.2, M.negro] },
  sataDatos: { cinta: [0.8, 0.16], material: M.rojo, r: 0.1, punta: [1.2, 0.6, 1.5, M.negro] },
  frontal: { hilos: [M.rojo, M.blanco, M.verde, M.blanco, M.azul, M.naranja], filas: 1, r: 0.09, paso: 0.24, punta: [1.4, 0.5, 1.2, M.negro] },
  poder: { hilos: [M.negro], filas: 1, r: 0.42, paso: 0, punta: [2.6, 2, 3.4, M.negro] },
  hdmi: { hilos: [M.negro], filas: 1, r: 0.34, paso: 0, punta: [2.1, 1.1, 3.4, M.negro], metal: [1.4, 0.45] },
  usb: { hilos: [M.negro], filas: 1, r: 0.2, paso: 0, punta: [1.6, 0.8, 2.6, M.negro], metal: [1.2, 0.45] },
  // Motocicleta. ramal: radio de los ramales que salen del tronco.
  control: { hilos: [M.negro], filas: 1, r: 0.3, paso: 0, punta: [0.8, 0.8, 2, M.niquel] },
  manguera: { hilos: [M.negroMate], filas: 1, r: 0.48, paso: 0, punta: [1.3, 1.3, 0.7, M.acero] },
  tierra: { hilos: [M.negro], filas: 1, r: 0.32, paso: 0, punta: [1.3, 0.4, 1.8, M.niquel] },
  arnes: { hilos: [M.negroMate], filas: 1, r: 0.8, ramal: 0.34, paso: 0, punta: [2.6, 1.5, 2.2, M.blanco] },
  // Automovil
  cableGrueso: { hilos: [M.rojo], filas: 1, r: 0.5, paso: 0, punta: [1.8, 0.7, 2.2, M.niquel] },
  tuboAcero: { hilos: [M.acero, M.acero], filas: 1, r: 0.26, paso: 0.9, punta: [1.8, 1, 1.2, M.niquel] },
  mangueraGruesa: { hilos: [M.negroMate], filas: 1, r: 1.9, paso: 0, punta: [4.4, 4.4, 1.2, M.acero] },
  // Refrigerador
  tuboCobre: { hilos: [M.cobre], filas: 1, r: 0.32, paso: 0, punta: [0.8, 0.8, 0.8, M.cobre] },
  tuboFino: { hilos: [M.cobre], filas: 1, r: 0.13, paso: 0, punta: [0.4, 0.4, 0.8, M.cobre] },
  tuboAluminio: { hilos: [M.aluminio], filas: 1, r: 0.42, paso: 0, punta: [1, 1, 1, M.aluminio] },
  tuboAgua: { hilos: [M.blanco], filas: 1, r: 0.34, paso: 0, punta: [1, 1, 1.4, M.gris] },
  mangueraAgua: { hilos: [M.acero], filas: 1, r: 0.6, paso: 0, punta: [2, 2, 1.8, M.oro] },
  arnesFino: { hilos: [M.grafito], filas: 1, r: 0.42, ramal: 0.24, paso: 0, punta: [1.8, 1, 1.5, M.blanco] },
  cordon: { hilos: [M.gris], filas: 1, r: 0.42, paso: 0, punta: [2.6, 1.8, 3.2, M.gris], metal: [1.4, 0.6] },
  audio: { hilos: [M.negro], filas: 1, r: 0.17, paso: 0, punta: [0.9, 0.9, 2, M.verde], metal: [0.35, 0.35] },
};

const V = (p) => new THREE.Vector3(p[0], p[1], p[2]);
const curva = (puntos) => new THREE.CatmullRomCurve3(puntos, false, 'centripetal');

// Conector en un extremo del cable, orientado segun la salida y la apertura de los hilos.
function conector(d, e, punto, hacia, abre) {
  const [ancho, alto, largo, material] = e.punta;
  const z = hacia.clone().normalize();
  const y = new THREE.Vector3().crossVectors(z, abre).normalize();
  const x = new THREE.Vector3().crossVectors(y, z);
  const giro = new THREE.Euler().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z));
  const grados = [giro.x, giro.y, giro.z].map(THREE.MathUtils.radToDeg);
  const en = (dx, dy, dz) => punto.clone().addScaledVector(x, dx).addScaledVector(y, dy).addScaledVector(z, dz).toArray();
  d.suave(material, [ancho, alto, largo], en(0, 0, 0), 0.12, grados);
  if (e.metal) d.caja(M.acero, [...e.metal, 1.2], en(0, 0, largo / 2 + 0.5), grados);
  else d.suave(material, [Math.min(0.8, ancho * 0.5), alto * 0.3, largo * 0.7], en(0, alto * 0.6, 0), 0.06, grados);
}

// Separa los hilos alrededor de la linea central. abre: direccion por punto.
function mazo(d, e, centro, abre, tramos) {
  if (e.cinta) {
    const [w] = e.cinta;
    for (let i = 0; i < 6; i++) {
      const s = (i / 5 - 0.5) * w;
      d.tubo(e.material, centro.map((p, k) => p.clone().addScaledVector(abre[k], s)), e.r, tramos, 6);
    }
    return;
  }
  const n = e.hilos.length;
  for (let f = 0; f < e.filas; f++) {
    e.hilos.forEach((m, i) => {
      const s = (i - (n - 1) / 2) * e.paso, t = (f - (e.filas - 1) / 2) * e.paso;
      const pts = centro.map((p, k) => {
        const avance = centro[Math.min(k + 1, centro.length - 1)].clone().sub(centro[Math.max(k - 1, 0)]);
        const otra = new THREE.Vector3().crossVectors(avance, abre[k]).normalize();
        return p.clone().addScaledVector(abre[k], s).addScaledVector(otra, t);
      });
      d.tubo(m, pts, e.r, tramos, n > 1 ? 6 : 10);
    });
  }
}

function ramales(ruta) {
  const lista = [[]];
  for (const p of ruta) if (p) lista.at(-1).push(p); else lista.push([]);
  return lista;
}

const abertura = (p) => (p.length > 3 ? new THREE.Vector3(p[3], p[4], p[5]).normalize() : new THREE.Vector3(1, 0, 0));

export function cablePuesto(datos, escala) {
  const e = ESTILOS[datos.estilo];
  const d = new Dibujo();
  const origen = V(datos.pos).divideScalar(escala);
  ramales(datos.ruta).forEach((r, i) => {
    const c = r.map((p) => V(p).sub(origen));
    const a = r.map(abertura);
    mazo(d, i && e.ramal ? { ...e, r: e.ramal } : e, c, a, r.length * 9);
    if (datos.estilo === 'sataPoder') { // un conector en cada equipo
      const x = new THREE.Vector3(1, 0, 0);
      for (const k of [4, 6, 7]) {
        const p = c[k].clone().add(new THREE.Vector3(k === 4 ? 0.7 : 0.9, 0, 0));
        conector(d, e, p, x, a[k]);
      }
    } else {
      const abre = (k) => (Math.abs(a[k].dot(c[k].clone().sub(c[k ? k - 1 : 1]).normalize())) > 0.95 ? new THREE.Vector3(0, 0, 1) : a[k]);
      conector(d, e, c.at(-1), c.at(-1).clone().sub(c.at(-2)), abre(c.length - 1));
      if (i === 0 && datos.estilo !== 'usb') conector(d, e, c[0], c[0].clone().sub(c[1]), abre(0));
    }
  });
  return d.terminar();
}

export function cableSuelto(datos, escala) {
  const e = ESTILOS[datos.estilo];
  const d = new Dibujo();
  const [w, h, f] = datos.dim.map((v) => v / escala);
  const grueso = e.cinta ? 0.5 : e.filas * Math.max(e.paso, e.r * 2) + (e.hilos.length > 1 ? 0.5 : 0);
  const vueltas = 2.6, n = 44;
  const pts = [], abre = [];
  const rx = w / 2 - 2, rz = f / 2 - 1.6;
  for (let i = 0; i <= n; i++) {
    const t = i / n, a = t * vueltas * Math.PI * 2;
    const s = 1 - 0.16 * Math.sin(t * Math.PI * 3) ** 2;
    pts.push(new THREE.Vector3(Math.cos(a) * rx * s, -h / 2 + grueso / 2 + t * (h - grueso), Math.sin(a) * rz * s));
    // Los hilos se juntan en un mazo mientras esta enrollado
    abre.push(new THREE.Vector3(Math.cos(a), 0, Math.sin(a)).multiplyScalar(e.hilos?.length > 6 ? 0.45 : 0.8));
  }
  // Las puntas salen hacia afuera
  const y0 = -h / 2 + Math.max(grueso, e.punta[1]) / 2;
  const punta1 = new THREE.Vector3(w / 2 - 1.2, y0, -f / 2 + e.punta[2] / 2);
  const punta2 = new THREE.Vector3(-w / 2 + e.punta[2] / 2, y0 + 0.2, f / 2 - 1.2);
  pts.splice(0, 2, punta1, punta1.clone().add(new THREE.Vector3(-0.2, 0, e.punta[2] * 0.7)));
  abre.splice(0, 2, new THREE.Vector3(1, 0, 0), new THREE.Vector3(1, 0, 0));
  pts.push(punta2.clone().add(new THREE.Vector3(e.punta[2] * 0.7, 0, 0)), punta2);
  abre.push(new THREE.Vector3(0, 0, 1), new THREE.Vector3(0, 0, 1));
  mazo(d, e, pts, abre, 150);
  conector(d, e, punta1, new THREE.Vector3(0, 0, -1), new THREE.Vector3(1, 0, 0));
  conector(d, e, punta2, new THREE.Vector3(-1, 0, 0), new THREE.Vector3(0, 0, 1));
  d.suave(M.negroMate, [1.4, h * 0.95, 2.4], [0, 0, rz * 0.95], 0.3); // cinta que lo amarra
  return d.terminar();
}

// Tubo grueso para marcar el hueco del cable y poder apuntarle.
export function guiaCable(datos, escala) {
  const d = new Dibujo();
  const origen = V(datos.pos).divideScalar(escala);
  for (const r of ramales(datos.ruta)) d.tubo(M.azul, r.map((p) => V(p).sub(origen)), 1.1 * (0.2 / escala) ** 0.4, r.length * 7, 8);
  return d.terminar().children[0].geometry;
}
