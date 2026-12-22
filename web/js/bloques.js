// Aspecto de los bloques: geometrias, colores y texturas simples.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './../lib/addons/RoundedBoxGeometry.js';

export const COLORES = {
  ladrillo: '#d9a066', dintel: '#8f9a9f', madera: '#8a5a3b', teja: '#b5482f',
  relleno: '#ead9b8', puerta: '#2f6f73', vidrio: '#a9d8ea',
};

const geometrias = new Map();

export function claveForma(datos) {
  return `${datos.forma}:${datos.dim.join('x')}`;
}

export function geometriaDe(datos) {
  const clave = claveForma(datos);
  if (!geometrias.has(clave)) {
    const [x, y, z] = datos.dim.map((d) => d - 0.012);
    geometrias.set(clave, datos.forma === 'cuna'
      ? geometriaCuna(x, y, z) : new RoundedBoxGeometry(x, y, z, 2, 0.03));
  }
  return geometrias.get(clave);
}

// Prisma triangular: alto en -z, y baja hasta cero en +z.
function geometriaCuna(x, y, z) {
  const perfil = new THREE.Shape();
  perfil.moveTo(-z / 2, -y / 2);
  perfil.lineTo(z / 2, -y / 2);
  perfil.lineTo(-z / 2, y / 2);
  const g = new THREE.ExtrudeGeometry(perfil, { depth: x, bevelEnabled: false });
  g.translate(0, 0, -x / 2);
  g.rotateY(-Math.PI / 2); // el perfil pasa de (x, y) a (z, y)
  g.computeVertexNormals();
  return g;
}

export function materialDe(datos) {
  // Variacion leve y repetible de tono, para distinguir un bloque de otro.
  const azar = ((datos.id * 7919) % 101) / 101 - 0.5;
  const color = new THREE.Color(COLORES[datos.material]).offsetHSL(0, 0, azar * 0.07);
  const vidrio = datos.material === 'vidrio';
  return new THREE.MeshStandardMaterial({
    color, roughness: vidrio ? 0.15 : 0.85, transparent: vidrio, opacity: vidrio ? 0.6 : 1,
  });
}
