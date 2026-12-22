// Medidas de la TVS Apache RTR 200 4V, en centimetros. Ejes: +x adelante, +y arriba, +z derecha.
// Oficiales: distancia entre ejes 135.3, llantas 90/90-17 y 130/70-17, discos de 270 y 240 mm,
// diametro por carrera 66 x 57.8 mm, piñon de 13, corona de 43 y cadena de 116 eslabones.
import * as THREE from 'three';
import { marco, rad } from './../moto/forma.js';
import { impreso } from './../taller.js';
import { pintable } from './../pintura.js';
import { H, Moto as MotoH } from './../hness/medidas.js';

const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });

export const A = {
  ...H,
  negroMateP: new THREE.MeshPhysicalMaterial({ color: '#191a1c', metalness: 0.25, roughness: 0.46, clearcoat: 0.25, clearcoatRoughness: 0.5, side: THREE.DoubleSide }),
  negroP: new THREE.MeshPhysicalMaterial({ color: '#0d0e10', metalness: 0.2, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.1, side: THREE.DoubleSide }),
  cuerpo: pintable('aCuerpo', new THREE.MeshPhysicalMaterial({ color: '#191a1c', metalness: 0.25, roughness: 0.46, clearcoat: 0.25, clearcoatRoughness: 0.5, side: THREE.DoubleSide })), // tanque, cubiertas y farola
  cola: pintable('aCola', new THREE.MeshPhysicalMaterial({ color: '#0d0e10', metalness: 0.2, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.1, side: THREE.DoubleSide })), // cola y guardabarros
  filete: pintable('aFilete', mat('#d2121b', 0.1, 0.36, { side: THREE.DoubleSide })),       // raya de los rines
  grisP: new THREE.MeshPhysicalMaterial({ color: '#3b3d41', metalness: 0.4, roughness: 0.5, clearcoat: 0.2, clearcoatRoughness: 0.5, side: THREE.DoubleSide }),
  rojoP: mat('#d2121b', 0.1, 0.36, { side: THREE.DoubleSide }),
  bronce: mat('#a98455', 0.75, 0.36),               // botellas de la horquilla y tubo de escape
  humo: mat('#0c0d0f', 0.1, 0.12, { transparent: true, opacity: 0.86, side: THREE.DoubleSide }),
  mofle: mat('#1b1c1f', 0.5, 0.42, { side: THREE.DoubleSide }),
};

export const DEL = { x: 68.3, y: 29.7 };       // eje delantero
export const TRAS = { x: -67, y: 30.7 };       // eje trasero
export const CIG = [4, 37.5];                  // centro del cigueñal
export const PIVOTE = [-22, 35.5];             // eje del brazo oscilante
export const AMORT = { arriba: [-29, 67.5], abajo: [-31.5, 39.5] };
export const LANZAMIENTO = 26, INCLINACION = 14;  // direccion y cilindro, en grados

// Ejes del motor, medidos desde el cigueñal.
export const EJES = {
  primario: [-10.6, 1.8], secundario: [-15.56, -2.6], balanceador: [6.6, -3.4], loco: [-5, 5.6],
  marcha: [-8, 9.3], tambor: [-8.2, -6.4], barraP: [-4.9, -4.4], barraS: [-13.6, -7.9],
  cambio: [-5.4, -9.2], bomba: [0.6, -6.2], filtro: [6.4, -6.8],
};

const aMotor = marco(CIG, 0);
const aCil = marco([0, 0], -rad(INCLINACION), aMotor);
export const MARCOS_APACHE = {
  aMotor, aCil,
  aAdm: marco([-1.5, 17], rad(20), aCil),
  aEsc: marco([1.5, 17], rad(-20), aCil),
  aDir: marco([78.2, 0], rad(LANZAMIENTO)),
};
export const deDir = (x, y, z = 0) => new THREE.Vector3(x, y, z).applyMatrix4(MARCOS_APACHE.aDir).toArray();
export const lados = (f) => { for (const s of [-1, 1]) f(s); };
export const orden = (a, b) => [Math.min(a, b), Math.max(a, b)];
export const lado = (s) => (s > 0 ? '+z' : '-z');

// Superficie suave que pasa por una cuadricula de puntos: filas de arriba hacia abajo,
// columnas de atras hacia adelante. Sirve para las piezas de carroceria.
export function superficie(filas) {
  const suave = (pts, t) => {
    const n = pts.length - 1, x = Math.min(t * n, n - 1e-6), i = Math.floor(x), f = x - i;
    const p = [pts[Math.max(0, i - 1)], pts[i], pts[i + 1], pts[Math.min(n, i + 2)]];
    return p[1].map((_, k) => 0.5 * (2 * p[1][k] + (p[2][k] - p[0][k]) * f + (2 * p[0][k] - 5 * p[1][k] + 4 * p[2][k] - p[3][k]) * f * f + (3 * p[1][k] - p[0][k] - 3 * p[2][k] + p[3][k]) * f ** 3));
  };
  return (u, v) => suave(filas.map((fila) => suave(fila, u)), v);
}

// Dibujo impreso en una zona [x0, y0, x1, y1] vista de lado, en centimetros de la moto. En el lado
// izquierdo las figuras se reflejan, pero las letras se siguen leyendo bien.
export function rotulo(clave, s, [x0, y0, x1, y1], pintar, px = 26) {
  return impreso(`apache-${clave}-${s}`, Math.round((x1 - x0) * px), Math.round((y1 - y0) * px), (c) => {
    const en = ([x, y]) => [(s > 0 ? x - x0 : x1 - x) * px, (y1 - y) * px];
    const camino = (pts) => { c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(...en(p)) : c.moveTo(...en(p)))); };
    pintar({
      poli(color, pts) { if (!color) return; camino(pts); c.closePath(); c.fillStyle = color; c.fill(); },
      linea(color, ancho, pts) { camino(pts); c.lineJoin = 'round'; c.lineWidth = ancho * px; c.strokeStyle = color; c.stroke(); },
      letra(t, p, alto, color, { fuente = 'Arial, sans-serif', peso = 'italic 900', giro = 0, hueca = 0, ancho } = {}) {
        c.save(); c.translate(...en(p)); c.rotate(-rad(giro) * s); c.font = `${peso} ${alto * px}px ${fuente}`; c.textAlign = 'center'; c.textBaseline = 'middle';
        if (ancho) c.scale(ancho * px / c.measureText(t).width, 1);
        if (hueca) { c.lineWidth = hueca * px; c.lineJoin = 'round'; c.strokeStyle = color; c.strokeText(t, 0, 0); } else { c.fillStyle = color; c.fillText(t, 0, 0); }
        c.restore();
      },
    });
  }, { repintable: true, transparent: true, metalness: 0.2, roughness: 0.4, alphaTest: 0.05, side: THREE.DoubleSide });
}

export class Moto extends MotoH {
  // Lamina de carroceria con espesor. s: lado (+1 derecha, -1 izquierda).
  manto(material, filas, s = 1, { nu = 40, nv = 20, grueso = 0.35, dz = 0 } = {}) {
    const f = superficie(filas), rejilla = [];
    const P = (u, v) => new THREE.Vector3(...f(u, v));
    for (let j = 0; j <= nv; j++) rejilla.push(Array.from({ length: nu + 1 }, (_, i) => {
      const u = i / nu, v = j / nv, e = 0.01, p = P(u, v);
      const a = P(Math.min(1, u + e), v).sub(P(Math.max(0, u - e), v)), b = P(u, Math.min(1, v + e)).sub(P(u, Math.max(0, v - e)));
      const n = a.cross(b).normalize(); // hacia afuera, porque las filas van de arriba abajo
      if (n.z * 1 + 0.0001 < 0 && Math.abs(n.z) > 0.35) n.negate();
      return { p, n };
    }));
    const capa = (d) => rejilla.map((fila) => fila.map(({ p, n }) => { const q = p.clone().addScaledVector(n, d); return [q.x, q.y, q.z * s]; }));
    const fuera = capa(dz), poner = (capas) => this.piel(material, s > 0 ? capas : capas.map((c) => [...c].reverse()), { tapas: false, cerrada: false });
    poner(fuera);
    if (grueso) {
      const dentro = capa(dz - grueso);
      poner([...dentro].reverse());
      const borde = (c) => [...c[0], ...c.map((r) => r.at(-1)).slice(1), ...[...c.at(-1)].reverse().slice(1), ...c.map((r) => r[0]).reverse().slice(1, -1)];
      this.piel(material, [borde(dentro), borde(fuera)], { tapas: false });
    }
    return this;
  }

  // Calcomania: copia de la lamina, un poco afuera, con un dibujo visto de lado.
  // zona: [x0, y0, x1, y1] en centimetros; el dibujo se pinta en esa zona.
  calcomania(material, filas, s, [x0, y0, x1, y1], opciones = {}) {
    this.manto(material, filas, s, { nu: 60, nv: 30, ...opciones, grueso: 0, dz: 0.12 });
    const g = this.partes.get(material).at(-1), p = g.attributes.position, u = g.attributes.uv;
    for (let i = 0; i < p.count; i++) {
      const k = (p.getX(i) - x0) / (x1 - x0);
      u.setXY(i, s > 0 ? k : 1 - k, (p.getY(i) - y0) / (y1 - y0));
    }
    return this;
  }
}
