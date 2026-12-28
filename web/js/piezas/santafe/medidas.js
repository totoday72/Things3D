// Medidas del Hyundai Santa Fe 2006 (SM), en centimetros. Ejes: +x adelante, +y arriba,
// +z lado derecho del conductor. y = 0 es el piso y x = 0 el centro entre los ejes.
// Oficiales: largo 450, ancho 182, alto 167.5, distancia entre ejes 262, trochas 154,
// llantas 225/70 R16, motor V6 a 60 grados de 86.7 x 75 mm. La carroceria es aproximada.
import * as THREE from 'three';
import { Moto as MotoBase, P, marco, rad } from './../moto/forma.js';
import { pintable } from './../pintura.js';

const DOBLE = { side: THREE.DoubleSide };
const mat = (color, metalness, roughness, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, metalness, roughness, ...extra });
const laca = (color, metalness = 0.5) =>
  new THREE.MeshPhysicalMaterial({ color, metalness, roughness: 0.34, clearcoat: 1, clearcoatRoughness: 0.06, ...DOBLE });

export const F = {
  ...P,
  pintura: pintable('sfPintura', laca('#8b9095')),
  moldura: pintable('sfMoldura', mat('#5e6266', 0.3, 0.42, DOBLE)),
  interior: pintable('sfInterior', mat('#7f8284', 0, 0.78, DOBLE)),
  interiorOscuro: pintable('sfInteriorOscuro', mat('#3c3e41', 0, 0.8, DOBLE)),
  tela: pintable('sfTela', mat('#8a8c8e', 0, 0.94, DOBLE)),
  chasis: mat('#24262a', 0.4, 0.55, DOBLE),
  imprimado: mat('#9aa0a4', 0.35, 0.6, DOBLE),
  vidrioA: mat('#2f383b', 0.15, 0.04, { transparent: true, opacity: 0.6, depthWrite: false, ...DOBLE }),
  vidrioOsc: mat('#1d2528', 0.2, 0.05, { transparent: true, opacity: 0.76, depthWrite: false, ...DOBLE }),
  lente: mat('#eef5f8', 0, 0.03, { transparent: true, opacity: 0.24, depthWrite: false, ...DOBLE }),
  rojoLente: mat('#a80d14', 0.1, 0.14, { emissive: '#5a0508', emissiveIntensity: 0.5, ...DOBLE }),
  ambarLente: mat('#e27a12', 0.1, 0.16, DOBLE),
  blancoLente: mat('#e6ecef', 0.2, 0.14, DOBLE),
  hule: mat('#1d1f21', 0, 0.88, DOBLE),
  aluminio: mat('#d2d6d9', 0.88, 0.4, DOBLE),
  tapaV: mat('#2b2e33', 0.55, 0.44, DOBLE),
  plastico: mat('#1f2124', 0.05, 0.6, DOBLE),
  alfombra: mat('#4a4c4e', 0, 1, DOBLE),
  rinA: mat('#c6cacd', 0.85, 0.32, DOBLE),
  disco: mat('#b9bdc0', 0.95, 0.32),
  espejoVidrio: mat('#c3ccd2', 1, 0.06),
  tanqueC: mat('#cfcfc4', 0, 0.5, { transparent: true, opacity: 0.85 }),
  galvanizado: mat('#aeb4b8', 0.8, 0.46, DOBLE),
  aislante: mat('#5c5f61', 0, 1, DOBLE),
  luzCabina: mat('#f4f1e4', 0, 0.4, { emissive: '#fff4d2', emissiveIntensity: 0.5 }),
};

export const EJE = { del: 131, tras: -131, y: 35.5, z: 77 };
export const MOTOR = [150, 48, 20];            // centro del cigueñal
export const DECK = 21.4;                      // del cigueñal a la cara superior del bloque

const enZ = (m, z) => new THREE.Matrix4().makeTranslation(0, 0, z).multiply(m);
const sMotor = enZ(marco([MOTOR[0], MOTOR[1]], 0), MOTOR[2]);
const banco = (g) => sMotor.clone().multiply(new THREE.Matrix4().makeRotationZ(rad(g)));
const valv = (base, x, g) => base.clone().multiply(new THREE.Matrix4().makeRotationZ(rad(g)).setPosition(x, DECK + 1.2, 0));
export const MARCOS_SANTAFE = {
  sMotor,
  sDel: banco(-30), sTras: banco(30),          // y a lo largo de los cilindros de cada bancada
  // Valvulas: la admision mira al centro de la V y el escape hacia afuera.
  sDelAdm: valv(banco(-30), -1.9, 14), sDelEsc: valv(banco(-30), 1.9, -14),
  sTrasAdm: valv(banco(30), 1.9, -14), sTrasEsc: valv(banco(30), -1.9, 14),
};

export const lados = (f) => { for (const s of [-1, 1]) f(s); };
export const suave = (t) => { const k = Math.min(1, Math.max(0, t)); return k * k * (3 - 2 * k); };

// Curva suave que pasa por puntos [x, y] ordenados en x.
export function curva(pts) {
  const n = pts.length;
  const m = pts.map((p, i) => {
    const a = pts[Math.max(0, i - 1)], b = pts[Math.min(n - 1, i + 1)];
    return (b[1] - a[1]) / (b[0] - a[0]);
  });
  return (x) => {
    if (x <= pts[0][0]) return pts[0][1] + m[0] * (x - pts[0][0]);
    if (x >= pts[n - 1][0]) return pts[n - 1][1] + m[n - 1] * (x - pts[n - 1][0]);
    let i = 0; while (x > pts[i + 1][0]) i++;
    const h = pts[i + 1][0] - pts[i][0], t = (x - pts[i][0]) / h, t2 = t * t, t3 = t2 * t;
    return pts[i][1] * (2 * t3 - 3 * t2 + 1) + m[i] * h * (t3 - 2 * t2 + t) + pts[i + 1][1] * (3 * t2 - 2 * t3) + m[i + 1] * h * (t3 - t2);
  };
}

// ---------- Superficies de la carroceria ----------
const PERFIL = curva([[18, 82], [30, 85.2], [50, 87], [70, 87.4], [85, 86.8], [96, 85.4], [104, 83], [110, 80.6], [125, 75], [140, 69.6], [152, 65.2], [158, 62], [164, 58]]);
// Medio ancho del costado en cada punto: guardabarros abultados y puertas mas metidas.
export function ancho(x, y) {
  let z = PERFIL(y);
  if (x > 130) z -= 8.5 * ((x - 130) / 75) ** 2;
  if (x < -115) z -= (4.5 + 2.5 * suave((y - 90) / 26)) * ((-115 - x) / 95) ** 2;
  let b = 0;
  for (const c of [EJE.del, EJE.tras]) {
    const r = Math.hypot(x - c, y - EJE.y);
    b = Math.max(b, 4 * suave((96 - r) / 42) ** 1.25);
  }
  if (y < 106) z += b * suave((108 - y) / 14);
  return z - (y < 104 ? 0.9 * Math.exp(-(((y - 76) / 9) ** 2)) * (1 - b / 4) : 0);
}
export const costado = (x, y) => [x, y, ancho(x, y)];

const NARIZ = curva([[20, 208], [28, 215], [38, 219.5], [50, 221.5], [62, 221], [69, 219.4], [73, 213.6], [80, 212], [87, 208.4], [92, 196], [95.5, 180], [99.5, 167]]);
const COLA = curva([[20, -216], [30, -224], [44, -229], [58, -227.5], [66, -222], [72, -217], [90, -215], [104, -211.5], [112, -207], [130, -195.5], [146, -185], [156, -178]]);
export const LARGO = 115;                      // recorrido del centro al inicio del costado
const EXP = 2.9;
// Punta redondeada. q: distancia desde el centro; pasado LARGO sigue por el costado.
function punta(q, y, base, extremo, ancho) {
  const s = q < 0 ? -1 : 1, a = Math.abs(q), signo = Math.sign(extremo - base);
  if (a >= LARGO) { const x = base - signo * (a - LARGO); return [x, y, s * ancho(x, y)]; }
  const t = (1 - a / LARGO) * Math.PI / 2, c = Math.cos(t), v = Math.sin(t);
  const r = (c ** EXP + v ** EXP) ** (-1 / EXP);
  return [base + (extremo - base) * v * r, y, s * ancho(base, y) * c * r];
}
export const NACE = 166;                       // donde el costado empieza a curvarse hacia el frente
export const frente = (q, y) => punta(q, y, NACE, NARIZ(y), anchoAlto);
export const cola = (q, y) => punta(q, y, COLA(y) + 44, COLA(y), ancho);
// q que corresponde a un punto z de la punta.
export function qDe(f, z, y) {
  let a = 0, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (f(m, y)[2] < Math.abs(z)) a = m; else b = m; }
  return Math.sign(z) * a;
}

const COFRE = curva([[94, 108.5], [115, 107.6], [140, 105], [165, 102.4], [185, 98.4], [200, 93], [210, 87.8]]);
export const cofreY = (x, z) => COFRE(x) - 5.2 * (Math.abs(z) / 70) ** 2 + 1.1 * suave((46 - Math.abs(z)) / 9) * suave((206 - x) / 40);
export const cofre = (x, z) => [x, cofreY(x, z), z];
export const bordeCofre = (x) => 71 - 7 * suave((x - 110) / 95);   // medio ancho del cofre
// Altura de la nariz por recorrido, como en guarda: v crece parejo aunque arriba la lamina se acueste.
export const NARIZ_V = (y) => { const b = cofreY(NACE, bordeCofre(NACE) + 0.5) - 15; return y <= b ? y : b + 27 * Math.asin(Math.min(1, (y - b) / 15)) / (Math.PI / 2); };
export const nariz = (q, v) => { const b = cofreY(NACE, bordeCofre(NACE) + 0.5) - 15; return frente(q, v <= b ? v : b + 15 * Math.sin(Math.min(1, (v - b) / 27) * Math.PI / 2)); };
// Medio ancho del frente: arriba se cierra como el guardabarros, para que los dos coincidan.
function anchoAlto(x, y) {
  const zh = bordeCofre(NACE) + 0.5, yb = cofreY(NACE, zh) - 15;
  return y <= yb ? ancho(x, y) : zh + (ancho(x, yb) - zh) * Math.sqrt(Math.max(0, 1 - ((y - yb) / 15) ** 2));
}
// q que corresponde a un punto x del costado, tambien donde ya se curva hacia el frente.
export function qCosta(x, y) {
  if (x <= NACE) return LARGO + NACE - x;
  let a = 40, b = LARGO;
  for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (frente(m, y)[0] > x) a = m; else b = m; }
  return a;
}
// Guardabarros: costado abajo y una curva que se cierra contra el cofre. v: recorrido vertical.
export function guarda(x, v) {
  const h = 15, zh = bordeCofre(x) + 0.5, yb = cofreY(x, zh) - h, L = 27;
  if (v <= yb) return [x, v, ancho(x, v)];
  const a = Math.min(1, (v - yb) / L) * Math.PI / 2;
  return [x, yb + h * Math.sin(a), zh + (ancho(x, yb) - zh) * Math.cos(a)];
}
export const guardaV = (x) => cofreY(x, bordeCofre(x) + 0.5) - 15 + 27;   // v del borde superior

const TECHO = curva([[24, 156.6], [0, 160.6], [-40, 162.8], [-90, 162.4], [-140, 159.6], [-178, 155.2]].reverse());
export const techo = (x, z) => [x, TECHO(x) - 5 * (Math.abs(z) / 60) ** 2.6, z];
// Parabrisas: z, y recorrido v desde abajo (0 a 82).
export function parabrisas(z, v) {
  const t = v / 82, c = (z / 72) ** 2;
  return [95 - 67 * t - 13 * c * (1 - 0.25 * t), 107 + 49.5 * t + 1.8 * Math.sin(Math.PI * t) - 2.4 * c, z];
}
export const parabrisasW = (v) => 72 - 13 * v / 82;

// ---------- Dibujo ----------
export class Moto extends MotoBase {
  perno(p, eje, r, material = F.galvanizado) { return super.perno(p, eje, r, material); }

  // Lamina curva: una forma plana (u, v) llevada al espacio por f, con el canto doblado hacia adentro.
  lamina(material, forma, f, { paso = 6, canto = 1.2, dentro = [0, 60, 0], alza = 0, e = 0.4 } = {}) { // e: tramo con que se mide la inclinacion
    const { shape, holes } = forma.extractPoints(10);
    const bordes = [shape, ...holes].map((b) => (b[0].distanceTo(b.at(-1)) < 1e-6 ? b.slice(0, -1) : b));
    const v = bordes.flat();
    let tri = THREE.ShapeUtils.triangulateShape(bordes[0], bordes.slice(1)).map((t) => t.map((i) => v[i]));
    for (let k = 0; k < 9; k++) { // parte los lados largos: los triangulos vecinos comparten el corte
      let cambio = false; const otra = [];
      for (const [a, b, c] of tri) {
        const L = [a.distanceTo(b), b.distanceTo(c), c.distanceTo(a)], g = L.map((l) => l > paso);
        if (!g.some(Boolean)) { otra.push([a, b, c]); continue; }
        cambio = true;
        const p = [a, b, c], m = p.map((q, i) => (g[i] ? q.clone().add(p[(i + 1) % 3]).multiplyScalar(0.5) : null));
        const n = g.filter(Boolean).length;
        if (n === 3) { otra.push([a, m[0], m[2]], [m[0], b, m[1]], [m[2], m[1], c], [m[0], m[1], m[2]]); continue; }
        const i = n === 1 ? g.indexOf(true) : (g.indexOf(false) + 1) % 3, q = p[i], r = p[(i + 1) % 3], s = p[(i + 2) % 3];
        if (n === 1) otra.push([q, m[i], s], [m[i], r, s]);
        else otra.push([m[i], r, m[(i + 1) % 3]], [q, m[i], m[(i + 1) % 3]], [q, m[(i + 1) % 3], s]);
      }
      tri = otra; if (!cambio) break;
    }
    const V = (p) => new THREE.Vector3(...f(p.x, p.y)), centro = new THREE.Vector3(...dentro);
    const memo = new Map();
    const punto = (p) => {
      const k = `${p.x.toFixed(3)},${p.y.toFixed(3)}`;
      if (!memo.has(k)) {
        const o = V(p), du = V({ x: p.x + e, y: p.y }).sub(V({ x: p.x - e, y: p.y })), dv = V({ x: p.x, y: p.y + e }).sub(V({ x: p.x, y: p.y - e }));
        const n = du.cross(dv).normalize();
        if (n.dot(o.clone().sub(centro)) < 0) n.negate();
        memo.set(k, { o: o.addScaledVector(n, alza), n });
      }
      return memo.get(k);
    };
    const pos = [], nor = [], uv = [];
    const caja = new THREE.Box2().setFromPoints(shape), t = caja.getSize(new THREE.Vector2());
    const cara = (ps) => {
      const q = ps.map(punto), n = q[1].o.clone().sub(q[0].o).cross(q[2].o.clone().sub(q[0].o));
      const orden = n.dot(q[0].n) < 0 ? [0, 2, 1] : [0, 1, 2];
      for (const i of orden) { pos.push(...q[i].o.toArray()); nor.push(...q[i].n.toArray()); uv.push((ps[i].x - caja.min.x) / t.x, (ps[i].y - caja.min.y) / t.y); }
    };
    tri.forEach(cara);
    if (canto) for (const b of bordes) {
      for (let i = 0; i < b.length; i++) {
        const a = b[i], c = b[(i + 1) % b.length], n = Math.max(1, Math.ceil(a.distanceTo(c) / paso));
        for (let k = 0; k < n; k++) {
          const p = punto(a.clone().lerp(c, k / n)), q = punto(a.clone().lerp(c, (k + 1) / n));
          const pi = p.o.clone().addScaledVector(p.n, -canto), qi = q.o.clone().addScaledVector(q.n, -canto);
          const m = q.o.clone().sub(p.o).cross(pi.clone().sub(p.o)).normalize();
          for (const w of [p.o, q.o, qi, p.o, qi, pi]) { pos.push(...w.toArray()); nor.push(...m.toArray()); uv.push(0, 0); }
        }
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    return this.geo(material, g);
  }

  // Lamina entre dos curvas con igual cantidad de puntos, abombada hacia afuera.
  entre(material, a, b, comba = 0, dentro = [0, 60, 0]) {
    const n = 5, c = new THREE.Vector3(...dentro);
    return this.piel(material, a.map((p, i) => Array.from({ length: n }, (_, k) => {
      const t = k / (n - 1), m = new THREE.Vector3(...p).lerp(new THREE.Vector3(...b[i]), t);
      const h = m.clone().sub(c); h.x = 0; h.normalize();
      return m.addScaledVector(h, comba * 4 * t * (1 - t)).toArray();
    })), { tapas: false, cerrada: false });
  }

  // Copia de espejo: las piezas se dibujan para el lado derecho.
  espejo() {
    for (const lista of this.partes.values()) for (const g of lista) {
      g.scale(1, 1, -1);
      const { position: p, normal: n, uv } = g.attributes;
      for (const at of [p, n, uv]) for (let i = 0; i < at.count; i += 3) for (let k = 0; k < at.itemSize; k++) {
        const j = (i + 1) * at.itemSize + k, h = j + at.itemSize, t = at.array[j]; at.array[j] = at.array[h]; at.array[h] = t;
      }
    }
    if (this.cajas) this.cajas = this.cajas.map(([x, y, z, ...m]) => [x, y, -z, ...m]);
    return this;
  }
}
// Ultimo argumento: lado del vehiculo (1 derecho, -1 izquierdo).
export const par = (dibujar) => (...a) => { const s = a.pop(), d = dibujar(...a); return s < 0 ? d.espejo() : d; };
export const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
