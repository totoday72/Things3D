// Medidas del Jeep Wrangler Unlimited Rubicon (JK, cuatro puertas) de las fotos de Erick, en centimetros.
// Comparte ejes, frente y ancho con el Wrangler de dos puertas (jeep/medidas.js); la diferencia es la
// distancia entre ejes: 294.6 en vez de 242.3. x = 0 sigue siendo el centro entre los ejes del de dos puertas.
// Llantas 33x12.50 R20 y repuesto LT255/75 R17. La carroceria es aproximada.
import * as THREE from 'three';
import { J, curva, esquina, qAtras, casco, techo } from './../jeep/medidas.js';

export const PORTON = 56.4;                        // media anchura del hueco del porton
export const LARGO = 52.3;                         // lo que se alarga por detras de las puertas delanteras
const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, side: THREE.DoubleSide, ...extra });
export const R = {
  ...J,
  textura: mat('#26272a', 0.05, 0.8),              // recubrimiento negro rugoso de aletas, techo y defensas
  rinNegro: mat('#0e0f11', 0.45, 0.24),
  rinMate: mat('#141517', 0.2, 0.5),
  maquinado: mat('#c9cccf', 0.95, 0.24),
  dorado: mat('#b99a5b', 0.8, 0.34),
  aroLed: mat('#e6e6dc', 0, 0.35, { emissive: '#d8d6c4', emissiveIntensity: 0.35 }),
  vidrioPolar: mat('#1b2124', 0.2, 0.04, { transparent: true, opacity: 0.66, depthWrite: false }),
  ambarLed: mat('#d98a2b', 0, 0.3, { emissive: '#c26a10', emissiveIntensity: 0.6 }),
};

// Pasa de las x del Jeep de dos puertas a las de este. puntos: [x, x nueva]; fuera de ellos solo se desplaza.
export function estirar(puntos) {
  const p = [...puntos].sort((a, b) => a[0] - b[0]), n = p.length - 1;
  return (x) => {
    if (x <= p[0][0]) return x - p[0][0] + p[0][1];
    if (x >= p[n][0]) return x - p[n][0] + p[n][1];
    let i = 0; while (x > p[i + 1][0]) i++;
    return p[i][1] + (p[i + 1][1] - p[i][1]) * (x - p[i][0]) / (p[i + 1][0] - p[i][0]);
  };
}

// Superficies traseras, corridas hacia atras. El techo se alarga donde es casi plano.
export const esquinaL = (q, y) => { const p = esquina(q - LARGO, y); p[0] -= LARGO; return p; };
export const qAtrasL = (z, y) => qAtras(z, y) + LARGO;
const PLANO = 80;
export function cascoL(q, v) { const k = q < PLANO ? q : Math.max(PLANO, q - LARGO), p = casco(k, v); p[0] -= q - k; return p; }
export function techoL(x, z) { const k = x > -PLANO ? x : Math.min(-PLANO, x + LARGO), p = techo(k, z); p[0] += x - k; return p; }
export { curva };
