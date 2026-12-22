// Colores de cada version de una motocicleta. Python define las variantes (modelos/*/colores.py):
// "pinturas" cambia los materiales registrados aqui y "tintas", los colores de las calcomanias.
import { repintar } from './taller.js';

const PROPIEDADES = ['metalness', 'roughness', 'clearcoat', 'clearcoatRoughness'];
const registradas = new Map();   // nombre -> { material, original }
let tintas = {};

const leer = (m) => ({ color: `#${m.color.getHexString()}`, ...Object.fromEntries(PROPIEDADES.map((p) => [p, m[p]])) });
function poner(m, valores) {
  m.color.set(valores.color);
  for (const p of PROPIEDADES) if (valores[p] !== undefined) m[p] = valores[p];
}

// Registra un material que cambia con la version. Sus copias conservan el nombre en userData.
export function pintable(nombre, material) {
  material.userData.pintura = nombre;
  registradas.set(nombre, { material, original: leer(material) });
  return material;
}

// Color de una calcomania en la version elegida. null: esa figura no se dibuja.
export const tinta = (nombre, original) => (nombre in tintas ? tintas[nombre] : original);

// Pone una version en los materiales, las calcomanias y las piezas que ya estan en la escena.
export function aplicarVariante(variante, escena) {
  tintas = variante?.tintas ?? {};
  for (const [nombre, { material, original }] of registradas) poner(material, { ...original, ...variante?.pinturas[nombre] });
  repintar();
  escena.traverse(({ material: m }) => {
    const nombre = m?.userData?.pintura;
    if (nombre) poner(m, leer(registradas.get(nombre).material));
  });
}
