// Medidas del refrigerador de dos puertas verticales, en centimetros.
// Ejes: +x derecha (visto de frente), +y arriba, +z hacia el usuario. y = 0 es el piso.
// Oficiales (Whirlpool WRS325SDH): 91.1 de ancho, 174.3 de alto al gabinete, 71 de fondo sin
// puertas, 80.3 con puertas y 85.4 con manijas. El reparto interior es aproximado.
import * as THREE from 'three';
import { P, Moto, contorno, marco } from './../moto/forma.js';
import { impreso, texto } from './../taller.js';
import { pintable } from './../pintura.js';

const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });
const DOBLE = { side: THREE.DoubleSide };

export const R = {
  ...P,
  puerta: pintable('rfPuerta', mat('#c3c6c8', 0.82, 0.36)),
  manija: pintable('rfManija', mat('#d3d6d8', 0.95, 0.26)),
  lamina: pintable('rfLamina', mat('#8f9498', 0.3, 0.5)),
  blancoP: mat('#eef0ee', 0, 0.42, DOBLE),
  espumaP: mat('#e3cf95', 0, 0.95),
  claro: mat('#dfeaf0', 0, 0.12, { transparent: true, opacity: 0.4, depthWrite: false, ...DOBLE }),
  vidrioR: mat('#b4dcd6', 0, 0.06, { transparent: true, opacity: 0.36, depthWrite: false }),
  canto: mat('#7fb8ab', 0, 0.2, { transparent: true, opacity: 0.75 }),
  hielo: mat('#dcf0fb', 0, 0.08, { transparent: true, opacity: 0.72 }),
  aceite: mat('#d9a93a', 0, 0.15, { transparent: true, opacity: 0.62 }),
  brillo: mat('#08090a', 0.2, 0.12),
  luz: mat('#dfe9ff', 0, 0.4, { emissive: '#eaf2ff', emissiveIntensity: 1.5 }),
  galvanizado: mat('#b6bcbf', 0.85, 0.45),
  carcasa: mat('#17181a', 0.35, 0.42, DOBLE),
  tarjeta: mat('#1d5a3a', 0.1, 0.5),
  azulClaro: mat('#a9d3e8', 0, 0.4),
  empaque: mat('#d5d8d8', 0, 0.8),
};

export const FRENTE = 35.5;                        // plano frontal del gabinete
export const CONG = [-40.9, -9.1], REFRI = [-4.9, 40.9]; // interior de cada compartimiento, en x
export const PISO = 12, TECHO = 169.8;
export const PUERTA = { y0: 11.2, y1: 173.8, z0: 36.9, z1: 45, cong: [-45.5, -7.4], refri: [-6.8, 45.5] };
export const VENTANA = { x: -26.5, y: 117, w: 22.4, h: 41.4 };  // hueco del dispensador en la puerta

export const MARCOS_REFRI = { rfComp: marco([26, 10], 0).setPosition(26, 10, -23) }; // fondo del compresor

export const signos = (f) => { for (const s of [-1, 1]) f(s); };
export const veces = (n, f) => { for (let i = 0; i < n; i++) f(i); };

export const etiqueta = (clave, w, h, fondo, lineas, opciones = {}) => impreso(`rf-${clave}`, w, h, (c) => {
  c.fillStyle = fondo; c.fillRect(0, 0, w, h);
  lineas.forEach(([t, tam, color = '#17191c'], i) => texto(c, t, w / 2, h * (i + 0.5) / lineas.length, tam, color, { alinear: 'center', peso: 700 }));
}, { roughness: 0.5, ...opciones });

export class Refri extends Moto {
  // Perfil visto de lado, con puntos [z, y], extendido de x0 a x1.
  perfil(material, pts, x0, x1, r = 0) {
    const forma = r ? contorno(pts.map(([z, y]) => [-z, y]), r) : new THREE.Shape(pts.map(([z, y]) => new THREE.Vector2(-z, y)));
    const g = new THREE.ExtrudeGeometry(forma, { depth: x1 - x0, bevelEnabled: false, curveSegments: 8 });
    return this.geo(material, g, [x0, 0, 0], [0, 90, 0]);
  }

  // Caja a partir de sus limites.
  entre(material, [x0, x1], [y0, y1], [z0, z1]) {
    return this.caja(material, [x1 - x0, y1 - y0, z1 - z0], [(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]);
  }

  // Recipiente abierto por arriba, con el centro del fondo en el origen.
  bandeja(material, [w, h, d], e = 0.35, { borde = 0.5, frente = h } = {}) {
    this.suave(material, [w, e, d], [0, e / 2, 0], 0.12);
    signos((s) => {
      this.suave(material, [e, h, d], [s * (w - e) / 2, h / 2, 0], 0.12);
      if (borde) this.suave(material, [borde * 2, e, d], [s * (w / 2 - borde + borde * 0.6), h - e / 2, 0], 0.12);
      const a = s > 0 ? frente : h;
      this.suave(material, [w - 2 * e, a, e], [0, a / 2, s * (d - e) / 2], 0.12);
    });
    this.cajas = [[0, e / 2, 0, w, e, d], [-w / 2 + e / 2, h / 2, 0, e, h, d], [w / 2 - e / 2, h / 2, 0, e, h, d],
      [0, h / 2, -d / 2 + e / 2, w, h, e], [0, frente / 2, d / 2 - e / 2, w, frente, e]];
    return this;
  }
}

// Recorrido en zigzag dentro de un plano: n pasadas de largo l separadas p. eje a a lo largo, b avanza.
export function serpentin(n, l, p, punto, redondeo = 5) {
  const pts = [];
  veces(n, (i) => {
    const s = i % 2 ? -1 : 1, b = i * p;
    pts.push(punto(-s * l / 2, b), punto(-s * l / 6, b), punto(s * l / 6, b), punto(s * l / 2, b));
    if (i < n - 1) for (let k = 1; k < redondeo; k++) {
      const a = Math.PI * k / redondeo;
      pts.push(punto(s * (l / 2 + Math.sin(a) * p / 2), b + (1 - Math.cos(a)) * p / 2));
    }
  });
  return pts;
}
