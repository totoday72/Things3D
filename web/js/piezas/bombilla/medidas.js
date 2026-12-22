// Medidas y materiales de la bombilla LED A60 con casquillo E27. En centimetros.
// Eje y: del contacto central (y = 0) a la punta del difusor (y = 11.2).
import * as THREE from 'three';
import { Moto, P } from './../moto/forma.js';

const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });
const doble = { side: THREE.DoubleSide };

export const F = {
  niquel: mat('#d3d3ce', 1, 0.27, doble),
  aislador: mat('#17171b', 0.1, 0.18, doble),
  carcasa: mat('#f1f1ee', 0, 0.42, doble),
  difusor: mat('#fbfaf6', 0, 0.55, { ...doble, transparent: true, opacity: 0.94 }),
  aluminio: mat('#cfd3d6', 0.85, 0.42, doble),
  funda: mat('#e2ddcf', 0, 0.6, doble),
  silicona: mat('#e9ecee', 0, 0.3),
  pasta: mat('#c9ccce', 0, 0.85),
  dielectrico: mat('#d8c48c', 0, 0.6),
  cobre: mat('#c8743f', 0.9, 0.36),
  mascara: mat('#f7f7f4', 0, 0.45),
  fr4: mat('#2f7a4c', 0.05, 0.45),
  fr4Canto: mat('#c9b883', 0, 0.7),
  estano: mat('#c4c8cb', 0.9, 0.34),
  ferrita: mat('#35373b', 0.25, 0.62),
  carrete: mat('#1d1e21', 0, 0.55),
  cinta: mat('#e2b322', 0, 0.42),
  esmalte: mat('#b5551f', 0.6, 0.34),
  epoxiAzul: mat('#2360a8', 0, 0.35),
  pelicula: mat('#a63a22', 0, 0.32),
  fundaCap: mat('#1d2733', 0.05, 0.36),
  fundaCap2: mat('#2a2d57', 0.05, 0.36),
  tapaCap: mat('#c9cdd0', 0.9, 0.4),
  resina: mat('#7fa9a4', 0, 0.45),
  termo: mat('#2a2c30', 0, 0.6, { ...doble, transparent: true, opacity: 0.62 }),
  ceramica: mat('#d9d4c8', 0, 0.7),
  condensador: mat('#b08a5a', 0, 0.6),
  encapsuladoLed: mat('#f6f4ec', 0, 0.4),
  fosforo: mat('#f2c230', 0, 0.35),
  porcelana: mat('#f4f2ec', 0, 0.22, doble),
  // Interior del LED
  marcoLed: mat('#dfe2e4', 1, 0.2),
  adhesivo: mat('#e8e4da', 0, 0.5),
  espejoLed: mat('#9fb6c9', 1, 0.08),
  zafiro: mat('#bfe0f2', 0.05, 0.06, { transparent: true, opacity: 0.6 }),
  ganN: mat('#6d8fc4', 0.1, 0.2),
  pozo: mat('#2b57e8', 0, 0.3),
  ganP: mat('#8d7cc9', 0.1, 0.2),
  ito: mat('#cfeee2', 0.1, 0.1, { transparent: true, opacity: 0.55 }),
  silicona2: mat('#f4c431', 0, 0.22, { ...doble, transparent: true, opacity: 0.55, depthWrite: false }),
};
export { P };

// Radio exterior de la carcasa a cada altura.
const PERFIL = [[1.42, 2.74], [1.45, 3.1], [1.6, 3.6], [1.86, 4.2], [2.22, 4.9], [2.6, 5.6], [2.86, 6.1], [2.94, 6.38]];
const curva = new THREE.SplineCurve(PERFIL.map(([r, y]) => new THREE.Vector2(r, y)));
export const perfilCarcasa = (n = 40) => curva.getPoints(n).map(({ x, y }) => [x, y]);
export function radioCarcasa(y) {
  const pts = perfilCarcasa(120);
  const i = Math.max(1, pts.findIndex((p) => p[1] >= y));
  const [a, b] = [pts[i - 1], pts[i]];
  return a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]);
}

// Tarjeta del controlador: vertical, componentes con patas en +z y de montaje superficial en -z.
export const TARJETA = { z0: -0.38, z1: -0.22, abajo: 1.5, arriba: 5.65 };

// Placa de LEDs: alturas de cada capa.
export const CAPAS = { copa: 6.0, pasta: 6.02, aluminio: 6.12, dielectrico: 6.135, cobre: 6.15, mascara: 6.165 };
// 12 LEDs en el aro de afuera y 6 en el de adentro. Angulos en el plano (x, -z).
export const LEDS = [
  ...Array.from({ length: 12 }, (_, i) => ({ r: 1.98, a: 15 + 30 * i })),
  ...Array.from({ length: 6 }, (_, i) => ({ r: 1.12, a: 330 - 60 * i })),
];
export const TORNILLOS = [60, 240].map((a) => [Math.cos(a * Math.PI / 180) * 1.56, Math.sin(a * Math.PI / 180) * 1.56]);
export const SALIDAS = [[-0.35, 0.17], [0.35, 0.17]];     // postes + y -, en (x, -z)

export class Foco extends Moto {
  // Superficie roscada: radio que ondula con la altura y el angulo.
  rosca(material, r, relieve, y0, y1, paso = 0.362) {
    const n = 64, filas = Math.round((y1 - y0) / paso * 14), anillos = [];
    for (let i = 0; i <= filas; i++) {
      const y = y0 + (y1 - y0) * i / filas;
      const borde = Math.min(1, (y - y0) / 0.16, (y1 - y) / 0.16);
      anillos.push(Array.from({ length: n }, (_, j) => {
        const a = j / n * Math.PI * 2;
        const rr = r + relieve * borde * Math.cos(Math.PI * 2 * (y / paso + j / n));
        return [Math.cos(a) * rr, y, Math.sin(a) * rr];
      }));
    }
    return this.piel(material, anillos, { tapas: false });
  }

  // Volumen solido de una pieza hueca: cuatro paredes, para que la fisica deje libre el interior.
  paredes(r, y0, y1, grueso = 0.15, tapa = null) {
    const alto = y1 - y0, y = (y0 + y1) / 2, l = r * 0.92;
    this.cajas = [[l, y, 0, grueso, alto, l * 1.6], [-l, y, 0, grueso, alto, l * 1.6],
      [0, y, l, l * 1.6, alto, grueso], [0, y, -l, l * 1.6, alto, grueso]];
    if (tapa !== null) this.cajas.push([0, tapa, 0, l * 1.6, grueso, l * 1.6]);
    return this;
  }

  // Patas que cruzan la tarjeta, con su soldadura en la cara de atras. puntos: [x, y].
  patas(puntos, z, r = 0.03) {
    for (const [x, y] of puntos) {
      this.cil(F.estano, r, z - TARJETA.z0 + 0.09, [x, y, (z + TARJETA.z0 - 0.09) / 2], 'z', 10);
      this.cil(F.estano, 0.035, 0.06, [x, y, TARJETA.z0 - 0.03], 'z', 14, 0.075);
    }
    return this;
  }
}
