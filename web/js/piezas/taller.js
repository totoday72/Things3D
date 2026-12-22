// Herramientas para dibujar piezas realistas: materiales, texturas y un acumulador
// de geometria que junta todo lo del mismo material en una sola malla.
// Las medidas van en centimetros.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './../../lib/addons/RoundedBoxGeometry.js';
import { mergeGeometries } from './../../lib/addons/BufferGeometryUtils.js';

const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });

export const M = {
  acero: mat('#b9bec3', 0.95, 0.38),
  aluminio: mat('#d5d9dc', 0.9, 0.42),
  oscuroMetal: mat('#3b3f45', 0.85, 0.42),
  niquel: mat('#d9d8d2', 1, 0.24),
  cobre: mat('#c8743f', 1, 0.28),
  oro: mat('#e3b341', 1, 0.3),
  pintura: mat('#b4b9bd', 0.25, 0.5),
  negro: mat('#191b1e', 0.1, 0.48),
  negroMate: mat('#101113', 0, 0.85),
  grafito: mat('#2c2f34', 0.2, 0.55),
  gris: mat('#7d848b', 0.1, 0.6),
  blanco: mat('#ecebe6', 0, 0.5),
  beige: mat('#d9d3c0', 0, 0.6),
  rojo: mat('#b3261e', 0, 0.45),
  amarillo: mat('#d9a514', 0, 0.5),
  naranja: mat('#d5661c', 0, 0.5),
  azul: mat('#1f5fae', 0, 0.45),
  verde: mat('#2f8f4e', 0, 0.5),
  chip: mat('#17181a', 0.05, 0.6),
  sustrato: mat('#20523a', 0.1, 0.5),
  pcbNegra: mat('#14191d', 0.15, 0.5),
  aspas: mat('#26292d', 0, 0.42, { side: THREE.DoubleSide }),
  vidrio: mat('#8fa3ad', 0.1, 0.05, { transparent: true, opacity: 0.16, depthWrite: false }),
  luzVerde: mat('#0d3d1a', 0, 0.4, { emissive: '#3dff7a', emissiveIntensity: 1.6 }),
  luzAzul: mat('#0c2b4a', 0, 0.4, { emissive: '#4db2ff', emissiveIntensity: 1.8 }),
};

const V = (p) => new THREE.Vector3(...p);
const EJE = { x: V([1, 0, 0]), y: V([0, 1, 0]), z: V([0, 0, 1]) };
const CARAS = {
  '+z': [0, 0, 0], '-z': [0, Math.PI, 0], '+x': [0, Math.PI / 2, 0],
  '-x': [0, -Math.PI / 2, 0], '+y': [-Math.PI / 2, 0, 0], '-y': [Math.PI / 2, 0, 0],
};

export class Dibujo {
  constructor() { this.partes = new Map(); }

  // Agrega una geometria cualquiera, girada (grados) y luego movida.
  geo(material, geometria, pos = [0, 0, 0], giro = [0, 0, 0]) {
    let g = geometria.index ? geometria.toNonIndexed() : geometria;
    for (const n of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(n)) g.deleteAttribute(n);
    g.clearGroups();
    const e = new THREE.Euler(...giro.map(THREE.MathUtils.degToRad));
    g.applyMatrix4(new THREE.Matrix4().makeRotationFromEuler(e).setPosition(...pos));
    if (!this.partes.has(material)) this.partes.set(material, []);
    this.partes.get(material).push(g);
    return this;
  }

  caja(material, [x, y, z], pos, giro) {
    return this.geo(material, new THREE.BoxGeometry(x, y, z), pos, giro);
  }

  // Caja con cantos suavizados, para carcasas y piezas que se ven de cerca.
  suave(material, [x, y, z], pos, radio = 0.15, giro) {
    return this.geo(material, new RoundedBoxGeometry(x, y, z, 2, Math.min(radio, x / 2.01, y / 2.01, z / 2.01)), pos, giro);
  }

  // Cilindro a lo largo de un eje. r2 permite conos.
  cil(material, r, alto, pos, eje = 'y', lados = 20, r2 = r) {
    const giro = eje === 'x' ? [0, 0, 90] : eje === 'z' ? [90, 0, 0] : [0, 0, 0];
    return this.geo(material, new THREE.CylinderGeometry(r2, r, alto, lados), pos, giro);
  }

  aro(material, r, grosor, pos, eje = 'y', lados = 40) {
    const giro = eje === 'x' ? [0, 90, 0] : eje === 'y' ? [90, 0, 0] : [0, 0, 0];
    return this.geo(material, new THREE.TorusGeometry(r, grosor, 8, lados), pos, giro);
  }

  // Tubo suave que pasa por los puntos.
  tubo(material, puntos, r, tramos = puntos.length * 8, lados = 7) {
    const curva = new THREE.CatmullRomCurve3(puntos.map((p) => (p.isVector3 ? p : V(p))), false, 'centripetal');
    return this.geo(material, new THREE.TubeGeometry(curva, tramos, r, lados));
  }

  // Lamina con textura pegada a una cara. giro: grados dentro del plano.
  lamina(material, ancho, alto, pos, cara = '+y', giro = 0) {
    const g = new THREE.PlaneGeometry(ancho, alto);
    g.rotateZ(THREE.MathUtils.degToRad(giro));
    return this.geo(material, g, pos, CARAS[cara].map(THREE.MathUtils.radToDeg));
  }

  tornillo(pos, eje = 'y', r = 0.32) {
    this.cil(M.acero, r, 0.16, pos, eje, 14);
    const l = { x: [0.18, r, 0.07], y: [r * 1.2, 0.18, 0.07], z: [r * 1.2, 0.07, 0.18] }[eje];
    const l2 = { x: [0.18, 0.07, r], y: [0.07, 0.18, r * 1.2], z: [0.07, r * 1.2, 0.18] }[eje];
    return this.caja(M.negroMate, l, pos).caja(M.negroMate, l2, pos);
  }

  // Ventilador con marco cuadrado (lado) o solo aspas (marco = false). Gira sobre y.
  ventilador(lado, grueso, [x, y, z], { aspas = 9, marco = true, rotor = 1 } = {}) {
    const r = lado / 2;
    if (marco) {
      const s = new THREE.Shape();
      const c = r - 0.05;
      s.moveTo(-c, -c); s.lineTo(c, -c); s.lineTo(c, c); s.lineTo(-c, c); s.closePath();
      const hueco = new THREE.Path().absarc(0, 0, r * 0.95, 0, Math.PI * 2, true);
      s.holes.push(hueco);
      const e = c * 0.875;
      for (const [a, b] of [[e, e], [-e, e], [e, -e], [-e, -e]]) s.holes.push(new THREE.Path().absarc(a, b, 0.22, 0, Math.PI * 2, true));
      this.geo(M.negro, new THREE.ExtrudeGeometry(s, { depth: grueso, bevelEnabled: false, curveSegments: 24 }), [x, y + grueso / 2, z], [90, 0, 0]);
      for (const a of [45, 135, 225, 315]) { // brazos que sostienen el motor
        const t = THREE.MathUtils.degToRad(a);
        this.caja(M.negro, [r * 0.75, 0.2, 0.35], [x + Math.cos(t) * r * 0.6, y - grueso / 2 + 0.12, z - Math.sin(t) * r * 0.6], [0, a, 0]);
      }
    }
    const rc = r * 0.3, re = r * 0.91;
    this.cil(M.negro, rc, grueso * 0.8, [x, y, z], 'y', 28);
    this.cil(M.aluminio, rc * 0.72, 0.04, [x, y + grueso * 0.4 + 0.01, z], 'y', 24);
    for (let i = 0; i < aspas; i++) {
      const g = new THREE.PlaneGeometry(1, 1, 5, 3);
      const p = g.attributes.position;
      for (let k = 0; k < p.count; k++) {
        const u = p.getX(k) + 0.5, v = p.getY(k);
        const radio = rc * 0.95 + (re - rc * 0.95) * u;
        const arco = (v * (Math.PI * 2 / aspas) * 0.86 + u * 0.42) * rotor;
        p.setXYZ(k, Math.cos(arco) * radio, v * grueso * 0.62 * (1 - u * 0.25) + Math.sin((v + 0.5) * Math.PI) * grueso * 0.05, -Math.sin(arco) * radio);
      }
      g.computeVertexNormals();
      this.geo(M.aspas, g, [x, y, z], [0, (360 / aspas) * i, 0]);
    }
    return this;
  }

  // Convierte lo acumulado en un grupo. Cada pieza clona sus materiales para poder resaltarla.
  terminar() {
    const grupo = new THREE.Group();
    for (const [material, lista] of this.partes) {
      const malla = new THREE.Mesh(mergeGeometries(lista), material.clone());
      malla.castShadow = !material.transparent;
      malla.receiveShadow = true;
      grupo.add(malla);
    }
    return grupo;
  }
}

// ---------- Texturas dibujadas ----------
const texturas = new Map();
const repintables = [];        // calcomanias que cambian con el color de la moto
export const repintar = () => repintables.forEach((f) => f());

// Material con un dibujo hecho en canvas. pintar(ctx, ancho, alto) usa pixeles.
export function impreso(clave, ancho, alto, pintar, opciones = {}) {
  if (!texturas.has(clave)) {
    const lienzo = document.createElement('canvas');
    lienzo.width = ancho; lienzo.height = alto;
    const c = lienzo.getContext('2d');
    c.textBaseline = 'middle';
    pintar(c, ancho, alto);
    const t = new THREE.CanvasTexture(lienzo);
    if (opciones.repintable) repintables.push(() => { c.clearRect(0, 0, ancho, alto); pintar(c, ancho, alto); t.needsUpdate = true; });
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    const { emite, repintable, ...resto } = opciones;
    const m = new THREE.MeshStandardMaterial({ map: t, metalness: 0, roughness: 0.6, ...resto });
    if (emite) { m.emissiveMap = t; m.emissive.set('#ffffff'); m.emissiveIntensity = emite; }
    texturas.set(clave, m);
  }
  return texturas.get(clave);
}

export function texto(c, t, x, y, tam, color = '#fff', { peso = 600, alinear = 'left', fuente = 'Arial, sans-serif' } = {}) {
  c.font = `${peso} ${tam}px ${fuente}`;
  c.fillStyle = color;
  c.textAlign = alinear;
  c.fillText(t, x, y);
}

// Lamina perforada: agujeros en tresbolillo.
export function rejilla(clave, ancho, alto, fondo, hueco, paso = 14) {
  return impreso(`rejilla-${clave}`, ancho, alto, (c) => {
    c.fillStyle = fondo; c.fillRect(0, 0, ancho, alto);
    c.fillStyle = hueco;
    for (let j = 0, y = paso; y < alto - paso / 2; j++, y += paso * 0.87) {
      for (let x = paso + (j % 2) * paso / 2; x < ancho - paso / 2; x += paso) {
        c.beginPath(); c.arc(x, y, paso * 0.36, 0, 7); c.fill();
      }
    }
  }, { metalness: 0.3, roughness: 0.55 });
}

export function codigoBarras(c, x, y, ancho, alto, semilla = 7) {
  c.fillStyle = '#111';
  for (let i = 0, p = x; p < x + ancho; i++) {
    const w = 1 + ((i * semilla * 31 + 17) % 4);
    if (i % 2 === 0) c.fillRect(p, y, w, alto);
    p += w;
  }
}

// Numeros repetibles entre 0 y 1.
export function azar(semilla) {
  let s = semilla;
  return () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
}
