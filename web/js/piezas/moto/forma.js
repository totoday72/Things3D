// Formas y materiales para dibujar la motocicleta. Medidas en centimetros.
// Ejes de la moto: +x adelante, +y arriba, +z lado derecho del conductor.
import * as THREE from 'three';
import { Dibujo, M } from './../taller.js';
import { pintable } from './../pintura.js';

const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });

export const P = {
  ...M,
  pintura: pintable('cTanque', new THREE.MeshPhysicalMaterial({ color: '#0a76ad', metalness: 0.45, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.08, side: THREE.DoubleSide })),
  pinturaGuarda: pintable('cGuarda', new THREE.MeshPhysicalMaterial({ color: '#0a76ad', metalness: 0.45, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.08, side: THREE.DoubleSide })),
  botella: pintable('cBotella', mat('#b4b8bc', 0.55, 0.36, { side: THREE.DoubleSide })),
  cuna: pintable('cCuna', mat('#b4b8bc', 0.55, 0.36, { side: THREE.DoubleSide })),
  negroBrillante: mat('#121417', 0.3, 0.2, { side: THREE.DoubleSide }),
  cuadro: mat('#15171a', 0.35, 0.36),
  plata: mat('#b4b8bc', 0.55, 0.36, { side: THREE.DoubleSide }),
  fundicion: mat('#a4a8ab', 0.75, 0.52),
  fundicionClara: mat('#c2c5c7', 0.8, 0.4),
  hierro: mat('#6d7074', 0.8, 0.5),
  cromo: mat('#eceef0', 1, 0.1),
  cromoDoble: mat('#eceef0', 1, 0.12, { side: THREE.DoubleSide }),
  aceroPulido: mat('#cfd3d6', 1, 0.22),
  rin: mat('#1b1d20', 0.5, 0.38),
  hule: mat('#232527', 0, 0.86, { side: THREE.DoubleSide }),
  plastico: mat('#1d1f22', 0.05, 0.62, { side: THREE.DoubleSide }),
  vinilo: mat('#202225', 0, 0.72),
  junta: mat('#3f6b67', 0.1, 0.75),
  balata: mat('#6b5442', 0, 0.95),
  corcho: mat('#5f4a34', 0, 0.9),
  escape: mat('#26282b', 0.6, 0.45),
  laton: mat('#c9a24a', 0.9, 0.32),
  zinc: mat('#c8b98a', 0.8, 0.4),
  espuma: mat('#5b6268', 0, 1),
  espejo: mat('#dfe8ee', 1, 0.03),
  reflector: mat('#eef2f4', 0.25, 0.25, { emissive: '#aab4ba', emissiveIntensity: 0.55, side: THREE.DoubleSide }),
  mica: mat('#e9f1f5', 0, 0.04, { transparent: true, opacity: 0.28, depthWrite: false }),
  micaRoja: mat('#c0101a', 0, 0.16),
  micaAmbar: mat('#ee8210', 0, 0.18),
  micaClara: mat('#e9f1f5', 0, 0.03, { transparent: true, opacity: 0.07, depthWrite: false }),
  aguja: mat('#e23a26', 0, 0.5, { emissive: '#e23a26', emissiveIntensity: 0.12 }),
  filamento: mat('#6b4a10', 0, 0.4, { emissive: '#ffb940', emissiveIntensity: 1.2 }),
  porcelana: mat('#f4f2ec', 0, 0.25),
  bobinado: mat('#b4602c', 0.7, 0.4),
};

export const grados = THREE.MathUtils.radToDeg;
export const rad = THREE.MathUtils.degToRad;
export const polar = (r, a, cx = 0, cy = 0) => [cx + Math.cos(a) * r, cy + Math.sin(a) * r];

// ---------- Marcos: sistemas de ejes inclinados dentro de la moto ----------
const LANZAMIENTO = rad(26);             // angulo de la direccion, del manual
const CILINDRO = rad(20);                // inclinacion del cilindro hacia adelante
export const EJE_TRASERO = [-61.6, 29.2];
export const EJE_DELANTERO = [63.9, 28.4];   // distancia entre ejes: 125.5 cm
export const CIGUENAL = [5, 34.5];

export function marco([x, y], giro, padre) {
  const m = new THREE.Matrix4().makeRotationZ(giro).setPosition(x, y, 0);
  return padre ? padre.clone().multiply(m) : m;
}
const motor = marco(CIGUENAL, 0);
const cil = marco([0, 0], -CILINDRO, motor);
export const MARCOS = {
  moto: new THREE.Matrix4(),
  motor,                                             // origen en el centro del cigueñal
  cil,                                               // y a lo largo del cilindro
  valAdm: marco([-1.45, 14.85], rad(24), cil),       // y a lo largo de cada valvula
  valEsc: marco([1.45, 14.85], rad(-24), cil),
  dir: marco([72.3, 0], LANZAMIENTO),                // y a lo largo del eje de direccion
};
export const aMoto = (nombre, [x, y, z = 0]) => new THREE.Vector3(x, y, z).applyMatrix4(MARCOS[nombre]).toArray();

// ---------- Contornos ----------
// Poligono con esquinas redondeadas.
export function contorno(pts, r = 0.8, abierto = false) {
  const s = new THREE.Shape();
  const n = pts.length;
  const hacia = (a, b, d) => {
    const l = Math.hypot(b[0] - a[0], b[1] - a[1]);
    const k = Math.min(d, l * 0.48) / l;
    return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
  };
  for (let i = 0; i < n; i++) {
    const p = pts[i];
    if (abierto && (i === 0 || i === n - 1)) { if (i) s.lineTo(...p); else s.moveTo(...p); continue; }
    const e = hacia(p, pts[(i + n - 1) % n], r), f = hacia(p, pts[(i + 1) % n], r);
    if (i) s.lineTo(...e); else s.moveTo(...e);
    s.quadraticCurveTo(...p, ...f);
  }
  s.closePath();
  return s;
}
export const rect = (w, h, r = 0.6, cx = 0, cy = 0) =>
  contorno([[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2]], r);
export const circulo = (r, cx = 0, cy = 0) => new THREE.Shape().absarc(cx, cy, r, 0, Math.PI * 2, false);
export const hueco = (r, cx = 0, cy = 0) => new THREE.Path().absarc(cx, cy, r, 0, Math.PI * 2, true);
export function conHuecos(forma, ...huecos) { forma.holes.push(...huecos); return forma; }
export const encoger = (pts, d) => {      // desplaza cada vertice hacia adentro
  const n = pts.length;
  const area = pts.reduce((a, p, i) => a + p[0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * p[1], 0);
  const s = area > 0 ? 1 : -1;
  return pts.map((p, i) => {
    const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n];
    const na = [-(p[1] - a[1]), p[0] - a[0]], nb = [-(b[1] - p[1]), b[0] - p[0]];
    const la = Math.hypot(...na), lb = Math.hypot(...nb);
    const v = [na[0] / la + nb[0] / lb, na[1] / la + nb[1] / lb];
    const k = 2 * d * s / Math.max(0.6, v[0] ** 2 + v[1] ** 2);
    return [p[0] + v[0] * k, p[1] + v[1] * k];
  });
};

// Anillo cerrado con forma de superelipse, en el plano perpendicular a x.
// arriba y abajo permiten que la mitad superior e inferior tengan distinta altura.
export function anillo(x, cy, ancho, arriba, abajo = arriba, e = 2.4, n = 36, cz = 0) {
  return Array.from({ length: n }, (_, i) => {
    const a = i / n * Math.PI * 2, c = Math.cos(a), s = Math.sin(a);
    const f = (v) => Math.sign(v) * Math.abs(v) ** (2 / e);
    return [x, cy + f(s) * (s > 0 ? arriba : abajo), cz + f(c) * ancho / 2];
  });
}

// ---------- Dibujo con formas de motocicleta ----------
export class Moto extends Dibujo {
  // Une otro dibujo, girado y movido.
  unir(otro, matriz) {
    for (const [m, lista] of otro.partes) {
      if (!this.partes.has(m)) this.partes.set(m, []);
      for (const g of lista) this.partes.get(m).push(g.clone().applyMatrix4(matriz));
    }
    return this;
  }

  en(pos, giro, dibujar) {
    const d = new this.constructor();
    dibujar(d);
    const e = new THREE.Euler(...giro.map(rad));
    return this.unir(d, new THREE.Matrix4().makeRotationFromEuler(e).setPosition(...pos));
  }

  // Perfil del plano xy con espesor de z0 a z1.
  extr(material, forma, z0, z1, bisel = 0, curvas = 14) {
    const b = Math.min(bisel, (z1 - z0) * 0.45);
    const g = new THREE.ExtrudeGeometry(forma, {
      depth: z1 - z0 - 2 * b, curveSegments: curvas, bevelEnabled: b > 0,
      bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 3 });
    return this.geo(material, g, [0, 0, z0 + b]);
  }

  // Lo mismo, acostado: el perfil usa (x, -z) y el espesor va de y0 a y1.
  placa(material, forma, y0, y1, bisel = 0, curvas = 14) {
    const b = Math.min(bisel, (y1 - y0) * 0.45);
    const g = new THREE.ExtrudeGeometry(forma, {
      depth: y1 - y0 - 2 * b, curveSegments: curvas, bevelEnabled: b > 0,
      bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 3 });
    return this.geo(material, g, [0, y0 + b, 0], [-90, 0, 0]);
  }

  // Solido de revolucion. perfil: [radio, altura a lo largo del eje].
  torno(material, perfil, pos = [0, 0, 0], eje = 'z', lados = 48) {
    const giro = eje === 'x' ? [0, 0, -90] : eje === 'z' ? [90, 0, 0] : [0, 0, 0];
    const cerrado = [...perfil];
    // Cada tramo por separado, para que las aristas queden vivas.
    for (let i = 0; i < cerrado.length - 1; i++) {
      this.geo(material, new THREE.LatheGeometry([cerrado[i], cerrado[i + 1]].map(([r, h]) => new THREE.Vector2(r, h)), lados), pos, giro);
    }
    return this;
  }

  // Igual, pero con el perfil suavizado.
  tornoSuave(material, perfil, pos = [0, 0, 0], eje = 'z', lados = 48) {
    const giro = eje === 'x' ? [0, 0, -90] : eje === 'z' ? [90, 0, 0] : [0, 0, 0];
    return this.geo(material, new THREE.LatheGeometry(perfil.map(([r, h]) => new THREE.Vector2(r, h)), lados), pos, giro);
  }

  // Tubo hueco corto: buje, reten, collarin.
  buje(material, r, ri, z0, z1, [x, y] = [0, 0], eje = 'z') {
    return this.torno(material, [[ri, z0], [r, z0], [r, z1], [ri, z1], [ri, z0]], [x, y, 0], eje, 32);
  }

  engrane(material, dientes, r, z0, z1, [x, y] = [0, 0], ri = 0.7, { aligerado = 0, alto = 0.24, recto = true } = {}) {
    const s = new THREE.Shape();
    const paso = Math.PI * 2 / dientes, re = r + alto * 0.45, rb = r - alto * 0.55;
    for (let i = 0; i < dientes; i++) {
      const a = i * paso;
      const pts = recto ? [[rb, 0], [re, 0.2], [re, 0.42], [rb, 0.62]] : [[rb, 0], [re, 0.24], [re, 0.32], [rb, 0.56]];
      for (const [rr, k] of pts) { const p = polar(rr, a + k * paso); if (i || k) s.lineTo(...p); else s.moveTo(...p); }
    }
    s.closePath();
    s.holes.push(hueco(ri));
    if (aligerado) {
      const rm = (ri + rb) / 2, rh = (rb - ri) * 0.27;
      for (let i = 0; i < aligerado; i++) s.holes.push(hueco(rh, ...polar(rm, i / aligerado * Math.PI * 2)));
    }
    const g = new THREE.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false, curveSegments: 10 });
    return this.geo(material, g, [x, y, z0]);
  }

  resorte(material, r, y0, y1, vueltas, hilo, [x, z] = [0, 0]) {
    const n = Math.round(vueltas * 14);
    const pts = Array.from({ length: n + 1 }, (_, i) => {
      const a = i / 14 * Math.PI * 2;
      return new THREE.Vector3(x + Math.cos(a) * r, y0 + hilo + (y1 - y0 - 2 * hilo) * i / n, z + Math.sin(a) * r);
    });
    return this.geo(material, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), n * 2, hilo, 6));
  }

  // Cabeza hexagonal con arandela. eje con signo: hacia donde mira la cabeza.
  perno([x, y, z], eje = '+z', r = 0.5, material = P.zinc) {
    const s = eje[0] === '-' ? -1 : 1, e = eje[1];
    const mover = (d) => [x + (e === 'x' ? s * d : 0), y + (e === 'y' ? s * d : 0), z + (e === 'z' ? s * d : 0)];
    this.cil(material, r * 1.35, r * 0.22, mover(r * 0.11), e, 16);
    return this.cil(material, r, r * 0.8, mover(r * 0.62), e, 6);
  }

  // Tornillo de cabeza redonda con hexagono interior.
  allen([x, y, z], eje = '+z', r = 0.42) {
    const s = eje[0] === '-' ? -1 : 1, e = eje[1];
    const mover = (d) => [x + (e === 'x' ? s * d : 0), y + (e === 'y' ? s * d : 0), z + (e === 'z' ? s * d : 0)];
    this.cil(P.acero, r, r, mover(r * 0.5), e, 16);
    return this.cil(P.negroMate, r * 0.5, 0.04, mover(r + 0.01), e, 6);
  }

  // Rodamiento de bolas, eje z.
  rodamiento(r, ri, z0, z1, [x, y] = [0, 0]) {
    const h = (r - ri) * 0.27, zm = (z0 + z1) / 2;
    this.buje(P.aceroPulido, r, r - h, z0, z1, [x, y]);
    this.buje(P.aceroPulido, ri + h, ri, z0, z1, [x, y]);
    this.buje(P.oscuroMetal, r - h, ri + h, zm - 0.06, zm + 0.06, [x, y]);
    const rm = (r + ri) / 2, rb = Math.min((r - ri) * 0.27, (z1 - z0) * 0.45);
    const n = Math.floor(Math.PI * 2 * rm / (rb * 2.7));
    for (let i = 0; i < n; i++) {
      const p = polar(rm, i / n * Math.PI * 2, x, y);
      this.geo(P.cromo, new THREE.SphereGeometry(rb, 10, 8), [...p, zm]);
    }
    return this;
  }

  // Superficie que une anillos con igual cantidad de puntos.
  piel(material, anillos, { tapas = true, cerrada = true } = {}) {
    const n = anillos[0].length, pos = [], uv = [], idx = [];
    const vueltas = cerrada ? n + 1 : n;
    anillos.forEach((a, i) => {
      for (let j = 0; j < vueltas; j++) { pos.push(...a[j % n]); uv.push(j / n, i / (anillos.length - 1)); }
    });
    for (let i = 0; i < anillos.length - 1; i++) {
      for (let j = 0; j < vueltas - 1; j++) {
        const a = i * vueltas + j, b = a + 1, c = a + vueltas, d = c + 1;
        idx.push(a, c, b, b, c, d);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    g.setIndex(idx);
    g.computeVertexNormals();
    if (cerrada) { // une las normales de la costura
      const m = g.attributes.normal;
      for (let i = 0; i < anillos.length; i++) {
        const a = i * vueltas, b = a + n;
        const v = new THREE.Vector3(m.getX(a) + m.getX(b), m.getY(a) + m.getY(b), m.getZ(a) + m.getZ(b)).normalize();
        m.setXYZ(a, v.x, v.y, v.z); m.setXYZ(b, v.x, v.y, v.z);
      }
    }
    this.geo(material, g);
    if (!tapas) return this;
    for (const [a, alReves] of [[anillos[0], false], [anillos.at(-1), true]]) {
      const c = a.reduce((s, p) => s.map((v, k) => v + p[k] / n), [0, 0, 0]);
      const t = [];
      for (let j = 0; j < n; j++) { const q = a[j], r = a[(j + 1) % n]; t.push(...c, ...(alReves ? r : q), ...(alReves ? q : r)); }
      const h = new THREE.BufferGeometry();
      h.setAttribute('position', new THREE.Float32BufferAttribute(t, 3));
      h.setAttribute('uv', new THREE.Float32BufferAttribute(new Array(n * 6).fill(0), 2));
      h.computeVertexNormals();
      this.geo(material, h);
    }
    return this;
  }

  // Cadena de rodillos sobre un recorrido cerrado de puntos [x, y], en el plano z.
  cadena(material, recorrido, eslabones, z, ancho, alto, r) {
    const c = new THREE.CatmullRomCurve3(recorrido.map(([x, y]) => new THREE.Vector3(x, y, z)), true, 'centripetal');
    c.arcLengthDivisions = 800;
    const pts = c.getSpacedPoints(eslabones);
    for (let i = 0; i < eslabones; i++) {
      const a = pts[i], b = pts[(i + 1) % eslabones];
      const medio = a.clone().add(b).multiplyScalar(0.5), l = a.distanceTo(b), g = grados(Math.atan2(b.y - a.y, b.x - a.x));
      const sep = i % 2 ? ancho / 2 : ancho / 2 - 0.09;
      for (const s of [-1, 1]) this.caja(i % 2 ? material : P.oscuroMetal, [l + alto * 0.55, alto, 0.08], [medio.x, medio.y, z + s * sep], [0, 0, g]);
      this.cil(material, r, ancho + 0.08, [a.x, a.y, z], 'z', 8);
    }
    return this;
  }
}

// Recorrido cerrado que abraza dos ruedas dentadas en a y b.
export function correa([ax, ay], ra, [bx, by], rb) {
  const d = Math.hypot(bx - ax, by - ay), base = Math.atan2(by - ay, bx - ax);
  const f = Math.acos((ra - rb) / d), pts = [];
  const arco = (cx, cy, r, de, a) => { const n = 9; for (let i = 0; i <= n; i++) pts.push(polar(r, de + (a - de) * i / n, cx, cy)); };
  const recta = (p, q) => { for (let i = 1; i < 10; i++) pts.push([p[0] + (q[0] - p[0]) * i / 10, p[1] + (q[1] - p[1]) * i / 10]); };
  arco(ax, ay, ra, base + f, base + Math.PI * 2 - f);
  recta(pts.at(-1), polar(rb, base - f, bx, by));
  arco(bx, by, rb, base - f, base + f);
  recta(pts.at(-1), pts[0]);
  return pts;
}

// Emblema de los tres diapasones dentro de un aro, dibujado en un lienzo.
export function diapasones(c, x, y, r, color = '#eef1f3') {
  c.save(); c.translate(x, y); c.scale(r / 118, r / 118);
  c.strokeStyle = color; c.lineWidth = 12; c.beginPath(); c.arc(0, 0, 112, 0, 7); c.stroke();
  for (let i = 0; i < 3; i++) {
    c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -32); c.stroke();
    c.beginPath(); c.moveTo(-25, -96); c.lineTo(-25, -57); c.arc(0, -57, 25, Math.PI, 0, true); c.lineTo(25, -96); c.stroke();
    c.rotate(Math.PI * 2 / 3);
  }
  c.restore();
}
