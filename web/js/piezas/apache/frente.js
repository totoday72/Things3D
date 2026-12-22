// Direccion, horquilla, manubrio, farola, velocimetro y guardabarros de la Apache. Marco "aDir":
// y sube por el eje de direccion y x apunta al frente. El eje de la rueda queda en (4.12, 31.03).
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { tinta } from './../pintura.js';
import { contorno, rect, circulo, hueco, conHuecos, polar, anillo, rad } from './../moto/forma.js';
import { Moto, A, DEL, MARCOS_APACHE, LANZAMIENTO, lados, orden, lado, rotulo } from './medidas.js';

const X = 4.12, Z = 9.2, EJE = 31.03;
const acento = () => tinta('acento', '#d2121b'), clara = () => tinta('clara', '#e8eaec');
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const INV = MARCOS_APACHE.aDir.clone().invert();
// Dibuja con coordenadas de la moto una pieza que pertenece al marco de la direccion.
const enMoto = (f) => { const d = new Moto(), e = new Moto(); f(e); return d.unir(e, INV); };

// ---------- Horquilla ----------
export function aBarra(s) { return new Moto().torno(A.cromo, [[1.6, 42], [1.85, 42.3], [1.85, 101.4], [1.55, 101.6], [1.5, 99], [1.5, 43], [1.6, 42]], [X, 0, s * Z], 'y', 36); }
export function aBotella(s) { // aluminio dorado
  const d = new Moto(), p = [X, 0, s * Z], m = A.bronce;
  d.tornoSuave(m, [[0, 27.4], [1.7, 27.6], [2.2, 28.6], [2.3, 34], [2.35, 40], [2.35, 53], [2.65, 53.6], [2.65, 57], [1.92, 57.2]], p, 'y', 40).buje(m, 2, 0.8, s * Z - 2.4, s * Z + 2.4, [X, EJE]);
  for (const y of [46, 52]) d.suave(m, [1.8, 1.8, 1.5], [X - 0.8, y, s * (Z - 2.4)], 0.3);
  if (s > 0) for (const y of [36.8, 43.6]) d.suave(m, [5, 1.8, 1.4], [X - 3.8, y, Z - 1.6], 0.4);  // orejas de la mordaza
  return d.perno([X + 2, 29, s * Z], '+x', 0.4);
}
export function aEnBarra(que) { // piezas interiores: centro de la barra en x, z = 0
  const d = redonda();
  switch (que) {
    case 'resorte': return new Moto().resorte(A.oscuroMetal, 1.2, 0, 44, 46, 0.19);
    case 'resortePiston': return new Moto().resorte(A.oscuroMetal, 1.05, 0, 3, 4, 0.15);
    case 'piston': d.buje(A.aceroPulido, 0.72, 0.5, 0, 22, [0, 0], 'y').buje(A.aceroPulido, 1.42, 0.55, 20.8, 22, [0, 0], 'y'); for (const [y, a] of [[4, 0], [6, 1.6], [18, 3]]) d.cil(A.negroMate, 0.18, 0.06, [Math.cos(a) * 0.72, y, Math.sin(a) * 0.72], 'x', 10); return d;
    case 'aro': return d.buje(A.negroMate, 1.5, 1.38, 0, 0.5, [0, 0], 'y');
    case 'tapon': return d.torno(A.aluminio, [[0.75, 0], [1.6, 0], [1.6, 0.5], [1.35, 0.8], [1, 3], [0.75, 3], [0.75, 0]], [0, 0, 0], 'y', 32);
    case 'buje': return d.buje(A.laton, 2.1, 1.88, 0, 1.6, [0, 0], 'y');
    case 'cobre': return d.buje(A.cobre, 0.8, 0.45, 0, 0.15, [0, 0], 'y');
    case 'arandela': return d.buje(A.acero, 2.45, 1.9, 0, 0.2, [0, 0], 'y');
    case 'reten': return d.buje(A.hule, 2.45, 1.86, 0, 1, [0, 0], 'y').aro(A.acero, 2.1, 0.07, [0, 1, 0], 'y');
    case 'anillo': return new Moto().geo(A.acero, new THREE.TorusGeometry(2.3, 0.1, 8, 34, rad(325)), [0, 0, 0], [90, 0, 0]);
    case 'guardapolvo': return d.torno(A.hule, [[1.88, 0], [2.8, 0], [2.8, 0.6], [2.5, 0.9], [2.3, 1.6], [1.88, 1.7], [1.88, 0]], [0, 0, 0], 'y', 36);
    case 'protector': return d.torno(A.negro, [[2.7, 0], [3, 0], [3, 3.4], [2.8, 3.8], [2, 3.8]], [0, 0, 0], 'y', 36);
    default: return d.cil(A.tapaNegra, 1.75, 0.6, [0, 0.3, 0], 'y', 36).cil(A.tapaNegra, 1.1, 0.8, [0, 0.9, 0], 'y', 6).cil(A.zinc, 1.48, 1.5, [0, -0.7, 0], 'y', 30); // buje tapon de arriba
  }
}
const puente = (d, material, y, alto) => {
  const s = contorno([[-3, -3], [-3, 3], [X - 3, Z + 2.4], [X + 2.4, Z + 2.6], [X + 3, 4], [X + 2.2, 0], [X + 3, -4], [X + 2.4, -Z - 2.6], [X - 3, -Z - 2.4]], 1.8);
  s.holes.push(hueco(1.86, X, Z), hueco(1.86, X, -Z));
  return d.placa(material, s, y, y + alto, 0.3, 24);
};
export function aEspiga() { // cuna de abajo con la espiga central
  const d = new Moto();
  puente(d, A.cuadro, 78, 3.2);
  d.buje(A.aceroPulido, 1.3, 0.95, 81, 101.6, [0, 0], 'y').cil(A.aceroPulido, 1.6, 1, [0, 81.4, 0], 'y', 28);
  for (let i = 0; i < 8; i++) d.aro(A.acero, 1.3, 0.07, [0, 98 + i * 0.4, 0], 'y', 26);
  lados((s) => { for (const y of [79, 80.4]) d.perno([X - 2.8, y, s * (Z - 0.6)], '-x', 0.42); });
  return d;
}
export function aHorquillaSup() {
  const d = new Moto();
  puente(d, A.tapaNegra, 99.2, 2);
  lados((s) => d.perno([X - 2.8, 100.2, s * (Z - 0.6)], '-x', 0.4));
  return d;
}
export function aTuercaEspiga() { const d = redonda(); return d.cil(A.tapaNegra, 1.6, 1.3, [0, 0.65, 0], 'y', 6).cil(A.tapaNegra, 1.3, 0.35, [0, 1.4, 0], 'y', 28); }
export function aBalines(n) { const d = redonda(); for (let i = 0; i < n; i++) { const [x, z] = polar(2.2, i / n * Math.PI * 2); d.geo(A.cromo, new THREE.SphereGeometry(0.31, 12, 10), [x, 0, z]); } return d; }

// ---------- Manubrio de dos piezas ----------
const PUNTA = [-3.4, 109, 26];                       // centro del puño
export function aMediaBarra(s) { // manubrio de cada lado, abrazado a la barra
  const d = new Moto();
  d.buje(A.tapaNegra, 2.6, 1.87, 101.8, 105, [0, 0], 'y');
  for (const g of d.partes.get(A.tapaNegra)) g.translate(X, 0, s * Z);
  d.suave(A.tapaNegra, [3.4, 2.6, 3.2], [X - 2, 105.4, s * (Z + 1)], 0.7).perno([X + 2.4, 103.4, s * Z], '+x', 0.42);
  d.tubo(A.tapaNegra, [[X - 1.4, 105.4, s * (Z + 0.4)], [2.4, 107.4, s * 13], [0.6, 108.6, s * 17], [-1.6, 109, s * 21], [-4.8, 109, s * 31]], 1.1, 60, 20);
  d.cajas = [[X - 1, 104, s * Z, 6, 6, 6], [-1, 108.6, s * 22, 7, 4, 18]];
  return d;
}
const enPuno = (s, f) => new Moto().en([PUNTA[0], PUNTA[1], s * PUNTA[2]], [0, s > 0 ? -17.7 : 17.7, 0], (d) => f(d, s));
export function aPuno(s) {
  return enPuno(s, (d) => {
    d.cil(A.hule, 1.6, 11, [0, 0, s * 0.4], 'z', 30).cil(A.hule, 2.1, 0.6, [0, 0, -s * 5], 'z', 30);
    for (let i = 0; i < 11; i++) for (let k = 0; k < 14; k++) d.caja(A.hule, [0.3, 0.5, 0.55], [...polar(1.6, k / 14 * Math.PI * 2 + (i % 2) * 0.22), s * 0.4 - 4.4 + i * 0.86], [0, 0, k / 14 * 360 + (i % 2) * 12.6]);
  });
}
export function aTuboPesa(s) { return enPuno(s, (d) => d.cil(A.zinc, 0.72, 6, [0, 0, s * 3.8], 'z', 20)); }
export function aCauchoPesa(s) { return enPuno(s, (d) => { for (const z of [1.6, 5.4]) d.buje(A.hule, 0.95, 0.73, s * z - 0.4, s * z + 0.4); }); }
export function aPesaManubrio(s) { return enPuno(s, (d) => d.cil(A.tapaNegra, 1.6, 2.4, [0, 0, s * 7.6], 'z', 30).cil(A.tapaNegra, 1.75, 0.5, [0, 0, s * 6.4], 'z', 30).allen([0, 0, s * 8.8], lado(s), 0.4)); }
export function aBujeTope(s) { return enPuno(s, (d) => d.buje(A.zinc, 1.35, 0.6, ...orden(s * 6, s * 6.3))); }
const iconos = (clave, filas) => impreso(`apache-ic-${clave}`, 128, 320, (c, w, h) => { c.fillStyle = '#191b1e'; c.fillRect(0, 0, w, h); filas.forEach((t, i) => texto(c, t, w / 2, h * (i + 0.5) / filas.length, 30, '#e8eaeb', { alinear: 'center' })); });
export function aComando(s) {
  return enPuno(s, (d) => {
    const z = -s * 7;
    d.suave(A.negro, [4, 4.6, 3.6], [0, -0.2, z], 0.8);
    if (s > 0) return d.suave(A.rojo, [0.9, 1.3, 1.8], [-2.1, 1.2, z], 0.3).cil(A.gris, 0.5, 0.6, [-2.2, -1.2, z], 'x', 18).lamina(iconos('der', ['⊗ ○', 'START']), 0.9, 3, [-2.03, 0, z - 1.3], '-x');
    d.lamina(iconos('izq', ['LUZ', '◄ ►', 'PITO', 'PASO']), 0.9, 3.4, [-2.03, -0.2, z + 1.4], '-x');
    return d.suave(A.gris, [0.8, 0.8, 1.5], [-2.1, 1.5, z - 0.2], 0.2).suave(A.gris, [0.9, 0.8, 1.3], [-2.2, 0.4, z - 0.2], 0.3).cil(A.gris, 0.48, 0.6, [-2.2, -0.8, z - 0.2], 'x', 18).suave(A.gris, [1.4, 0.8, 0.7], [1.8, 1.6, z], 0.2);
  });
}
export function aBaseLeva() { return enPuno(-1, (d) => d.buje(A.tapaNegra, 1.8, 1.12, 9.4, 11.2).suave(A.tapaNegra, [3.6, 1.5, 2.8], [2.9, -0.2, 9.8], 0.4).cil(A.tapaNegra, 0.8, 2, [1.2, 1.7, 10.3], 'y', 18).cil(A.zinc, 0.7, 1.7, [3.4, -0.2, 12], 'z', 16).perno([-1.5, 0.8, 10.3], '-x', 0.3)); }
export function aLeva(s) { // palanca de clutch o de freno
  return enPuno(s, (d) => {
    const p = [[3.2, -9.8], [5, -9.4], [5.8, -5.6], [6.4, 0], [5.9, 5.2], [6.2, 6.6], [5.2, 6.8], [4.7, 4.9], [5.2, 0], [4.6, -5], [3.4, -7.8]].map(([x, v]) => [x, -s * v]);
    d.placa(A.pulido, contorno(p, 1), -0.75, 0.2, 0.3).geo(A.pulido, new THREE.SphereGeometry(0.9, 20, 14), [5.7, -0.27, s * 6.5]).cil(A.zinc, 0.38, 2.2, [3.9, -0.2, -s * 9.2], 'y', 14).cil(A.zinc, 0.66, 0.3, [3.9, 0.9, -s * 9.2], 'y', 18);
  });
}
export function aSwicheClutch() { return enPuno(-1, (d) => d.suave(A.negro, [1.2, 0.9, 1.9], [1.8, -1.5, 9.2], 0.2).tubo(A.negroMate, [[1.4, -1.8, 10], [0.6, -2.3, 11.4], [0, -2.9, 13]], 0.16)); }
export function aBombaFreno(parte) { // bomba delantera con su deposito
  return enPuno(1, (d) => {
    const c = -10.8;
    switch (parte) {
      case 'cuerpo': return d.cil(A.tapaNegra, 1.1, 7, [2.8, 0, c - 0.8], 'z', 24).suave(A.tapaNegra, [4.2, 2.4, 4.6], [2.4, 1.6, c - 0.4], 0.5).caja(A.tapaNegra, [3.4, 1.5, 2.2], [1.4, 0, c + 0.8]).suave(A.tapaNegra, [2.6, 0.9, 2], [3.9, 0.4, c + 1.8], 0.2).cil(A.vidrio, 0.5, 0.1, [0.32, 1.6, c - 0.4], 'x', 18);
      case 'abrazadera': return d.suave(A.tapaNegra, [1.3, 3.4, 1.9], [-1.4, 0, c + 0.8], 0.5).perno([-2, 1.1, c + 0.8], '-x', 0.3).perno([-2, -1.1, c + 0.8], '-x', 0.3);
      case 'diafragma': return d.suave(A.hule, [4, 0.25, 4.4], [2.4, 2.95, c - 0.4], 0.1).suave(A.hule, [2.8, 0.7, 3.2], [2.4, 2.6, c - 0.4], 0.2);
      case 'platina': return d.suave(A.plastico, [4.1, 0.2, 4.5], [2.4, 3.15, c - 0.4], 0.08);
      case 'tapa': return d.suave(A.tapaNegra, [4.4, 0.7, 4.8], [2.4, 3.5, c - 0.4], 0.3).cil(A.zinc, 0.28, 0.12, [1.2, 3.88, c + 1.2], 'y', 12).cil(A.zinc, 0.28, 0.12, [3.6, 3.88, c - 2], 'y', 12);
      case 'piston': return d.cil(A.aluminio, 0.6, 3.6, [2.8, 0, c + 1.4], 'z', 18).cil(A.hule, 0.68, 0.4, [2.8, 0, c + 0.2], 'z', 18).cil(A.hule, 0.68, 0.4, [2.8, 0, c + 2], 'z', 18);
      case 'resorte': return d.en([2.8, 0, c - 3], [90, 0, 0], (q) => q.resorte(A.acero, 0.5, 0, 2.6, 6, 0.08));
      case 'guardapolvo': return d.cil(A.hule, 0.9, 1, [2.8, 0, c + 3.2], 'z', 20);
      default: return d.suave(A.negro, [1.4, 0.9, 2.2], [2.6, -1.6, c + 1], 0.2).cil(A.negroMate, 0.22, 1.8, [1.8, -1.9, c - 0.4], 'z', 10); // swiche del stop
    }
  });
}
export function aEspejo(s) {
  const d = enPuno(s, (q) => q.cil(A.negro, 0.8, 0.9, [1.2, 3, -s * 10.3], 'y', 6).cil(A.zinc, 0.45, 1.6, [1.2, 2.2, -s * 10.3], 'y', 14));
  const b = enPuno(s, (q) => q.caja(A.negro, [0.01, 0.01, 0.01], [1.2, 3.4, -s * 10.3])).partes.get(A.negro)[0]; b.computeBoundingBox();
  const c = b.boundingBox.min;
  d.tubo(A.negro, [[c.x, c.y, c.z], [c.x + 1, c.y + 4, c.z + s * 0.4], [c.x + 3, c.y + 9, c.z + s * 4.4], [c.x + 5, c.y + 12, c.z + s * 8]], 0.5, 44, 14);
  return d.en([c.x + 5.6, c.y + 13, c.z + s * 10.4], [0, s * 6, -LANZAMIENTO], (q) => {
    const forma = (k, x) => [[-6.4, -1.8], [-5, -3.2], [3.6, -3.4], [6.6, -0.8], [6.8, 1.6], [4.6, 3.4], [-3.6, 3], [-6.2, 0.8]].map(([z, y]) => [x, y * k * 0.92, z * k * s * 0.92]);
    const suave = (pts) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), true, 'centripetal').getSpacedPoints(40).slice(0, 40).map((p) => p.toArray());
    const filas = [[1, -0.6], [1.02, 0.2], [0.94, 1.2], [0.7, 2.2], [0.3, 2.6]].map(([k, x]) => suave(forma(k, x)));
    q.piel(A.plastico, s > 0 ? filas : filas.map((f) => [...f].reverse()));
    q.piel(A.espejo, [suave(forma(0.93, -0.75)), suave(forma(0.93, -0.6))].map((f) => (s > 0 ? f : [...f].reverse())));
  });
}
export function aSwicheEncendido() { const d = new Moto(); return d.cil(A.negro, 1.7, 4.8, [0, -2.2, 0], 'y', 30).cil(A.negro, 2, 1.1, [0, 0.8, 0], 'y', 32).cil(A.cromo, 1.25, 0.2, [0, 1.45, 0], 'y', 28).caja(A.negroMate, [0.9, 0.06, 0.18], [0, 1.57, 0]).extr(A.fundicion, conHuecos(rect(5.6, 1.7, 0.8, 0, -1.4), hueco(0.4, -2.2, -1.4), hueco(0.4, 2.2, -1.4)), -2.1, -1.4); }

// ---------- Farola ----------
const OPTICA = new THREE.MeshStandardMaterial({ color: '#e9eef1', metalness: 0.45, roughness: 0.22, emissive: '#b9c3ca', emissiveIntensity: 0.35, side: THREE.DoubleSide, flatShading: true });
const CARA = [58, 81.6, 0], INCL = 17;     // centro de la mica y su inclinacion hacia atras
const enCara = (d, f) => d.en(CARA, [0, 0, INCL], (q) => q.en([0, 0, 0], [0, 90, 0], f));  // x = -z de la moto, y arriba, z al frente
const FORMA = [[-10.4, 9], [-11.4, 4], [-9.6, -4], [-6, -10], [0, -11.4], [6, -10], [9.6, -4], [11.4, 4], [10.4, 9], [6, 7], [0, 5.6], [-6, 7]];
const CONTORNO = new THREE.CatmullRomCurve3(FORMA.map(([x, y]) => new THREE.Vector3(x, y, 0)), true, 'centripetal').getSpacedPoints(72).slice(0, 72);
const vuelta = (k, z, dy = 0) => CONTORNO.map((p) => [p.x * k, p.y * k + dy, z - Math.abs(p.x * k) * 0.16 - Math.max(0, p.y * k) * 0.04]);
export function aFarola(parte) {
  return enMoto((d) => enCara(d, (q) => {
    if (parte === 'caja') q.piel(A.plastico, [vuelta(0.5, -9, 0.6), vuelta(0.8, -7), vuelta(0.96, -3), vuelta(1.02, 0.2)], { tapas: false }).cil(A.plastico, 2.8, 1.6, [0, 0.4, -9.4], 'z', 30);
    else if (parte === 'optica') { // reflector de facetas, division al centro y dos guias de luz
      q.piel(OPTICA, [vuelta(0.97, 0.1), vuelta(0.86, -1.6), vuelta(0.62, -3.2), vuelta(0.24, -4.2)], { tapas: false });
      q.tornoSuave(OPTICA, [[1.6, -4.2], [3.6, -3], [5, -1]], [0, -2.4, 0], 'z', 14).aro(A.negroMate, 5.1, 0.16, [0, -2.4, -0.9], 'z', 40);
      q.suave(A.negroMate, [12.6, 0.7, 1], [0, 3.5, -1], 0.2);
      lados((s) => q.suave(A.luzBlanca, [1, 9.4, 0.7], [s * 8.9, 1.2, -1.2], 0.3, [0, 0, s * -13]).suave(A.luzBlanca, [5, 0.9, 0.6], [s * 6.2, 6, -0.9], 0.25, [0, 0, s * 14]).suave(A.negroMate, [0.7, 9, 0.6], [s * 7.6, 0.4, -1.5], 0.2, [0, 0, s * -15]));
      q.piel(A.mica, [vuelta(1, 0.2), vuelta(0.97, 1.1), vuelta(0.84, 2), vuelta(0.5, 2.7), vuelta(0.12, 3)]);
    } else q.tubo(A.zinc, [[-2.4, 0.4, -9.8], [-1.4, 2, -10.2], [1.4, 2, -10.2], [2.4, 0.4, -9.8]], 0.12, 24, 6);  // abrazadera del bombillo
  }));
}
export function aPosicion(s) { // luz de posicion, arriba de la farola
  return enMoto((d) => enCara(d, (q) => q.piel(A.luzBlanca, [[1, 0], [0.92, 0.7], [0.4, 1]].map(([k, z]) => { const pts = Array.from({ length: 24 }, (_, i) => { const t = i / 24 * Math.PI * 2; return [-s * 7.4 + Math.cos(t) * 2.4 * k, 10 + Math.sin(t) * 0.7 * k + Math.cos(t) * -s * 0.5 * k, z - 1.4]; }); return pts; }))));
}
const MASCARA = [
  [[36, 93.6, 8.4], [42, 95, 8.8], [48, 95, 9], [53, 92.4, 9.4]],
  [[36.4, 89, 11.4], [42, 90, 12.6], [49, 89.6, 12.6], [55.4, 87.6, 11.6]],
  [[38.6, 83.6, 12], [44, 84, 13.2], [50, 83, 12.8], [56.6, 81.8, 10.8]],
  [[42.6, 78, 11.4], [47, 77.6, 12], [52, 76.4, 10.8], [57.8, 75.6, 8.4]],
  [[48, 73.4, 8.6], [51.4, 72.4, 8.2], [55, 71.4, 7], [59.4, 70.6, 5]]];
export function aCubiertaFarola(s) { const d = enMoto((q) => q.manto(A.cuerpo, MASCARA, s)); d.cajas = [[2, 91, s * 12, 14, 18, 4]]; return d; }
export function aCalcaFarola(s) {
  const z = [36, 69, 60, 95];
  return enMoto((d) => d.calcomania(rotulo('mascara', s, z, (r) => {
    r.poli(acento(), [[37, 92], [44, 93.4], [51, 89], [55, 84], [49, 85.6], [42, 89.4], [37, 89.4]]);
    r.poli(clara(), [[37, 86.6], [44, 86.6], [52, 81.6], [44, 84.6], [37, 84.8]]);
    r.poli(acento(), [[40, 81], [48, 79.4], [54, 74.4], [47, 76.6], [41, 78.8]]);
  }), MASCARA, s, z));
}
export function aCubiertaFrente() { // pieza del centro, entre los costados y encima de la farola
  return enMoto((d) => d.piel(A.cola, [[37, 94.2, 8.2], [42, 95.8, 8.8], [48, 95.8, 9], [53, 93, 9.2], [56, 89.2, 7.4]].map(([x, y, k]) => Array.from({ length: 17 }, (_, i) => { const t = i / 8 - 1; return [x, y - Math.abs(t) ** 2.6 * 1.3, t * k]; })), { tapas: false, cerrada: false }));
}
export function aComplementoFarola() { return enMoto((d) => d.piel(A.plastico, [[45, 72.6, 9], [51, 70.4, 8.4], [56, 69, 6.6], [59.4, 69.4, 5]].map(([x, y, k]) => Array.from({ length: 13 }, (_, i) => { const t = i / 6 - 1; return [x, y + Math.abs(t) ** 2.4 * 1.6, t * k]; })), { tapas: false, cerrada: false })); }
export function aSoporteFarola() { // estructura de acero que une farola y velocimetro con la horquilla
  const d = new Moto();
  lados((s) => { d.tubo(A.cuadro, [[X + 1.6, 81.6, s * 5], [X + 6, 83, s * 7], [X + 8.4, 90, s * 8], [X + 7.4, 98, s * 6.6], [X + 1, 102, s * 4]], 0.55, 50, 12); d.suave(A.cuadro, [2.4, 0.4, 2.4], [X + 1.4, 101.6, s * 4], 0.15); });
  return d.tubo(A.cuadro, [[X + 8.4, 90, -8], [X + 9.4, 90, 0], [X + 8.4, 90, 8]], 0.5, 30, 12);
}
export function aPlatinaDir(s) { return enMoto((d) => d.suave(A.zinc, [4, 3, 0.4], [45, 83, s * 11.6], 0.1)); }

// ---------- Velocimetro y visor ----------
const enReloj = (f) => enMoto((d) => d.en([43.2, 99.2, 0], [0, 0, 34], f));   // y mira hacia el conductor
const pantalla = () => impreso('apache-tablero', 1024, 620, (c, w, h) => {
  c.fillStyle = '#0a0b0d'; c.fillRect(0, 0, w, h); c.fillStyle = '#cfe0ea'; c.fillRect(120, 90, 784, 400);
  const n = '#14181b';
  for (let i = 0; i < 26; i++) { c.fillStyle = i > 20 ? '#c4242b' : i < 5 ? n : '#8fa1ab'; c.fillRect(150 + i * 28, 168 - i * 2.2, 20, 26 + i * 2.2); }
  for (let i = 0; i <= 12; i += 2) texto(c, String(i), 160 + i * 58, 116, 26, n, { alinear: 'center' });
  texto(c, '0', 560, 310, 190, n, { alinear: 'center', peso: 800 }); texto(c, 'km/h', 720, 360, 40, n, { alinear: 'center' });
  texto(c, 'N', 220, 300, 130, n, { alinear: 'center', peso: 800 }); texto(c, '12:35', 220, 430, 58, n, { alinear: 'center' });
  texto(c, '0000.0 km', 560, 446, 46, n, { alinear: 'center' });
  for (let i = 0; i < 6; i++) { c.fillStyle = n; c.fillRect(820, 420 - i * 34, 46, 24); }
  [['◄', '#35d06a'], ['N', '#35d06a'], ['≡D', '#4aa3ff'], ['SHIFT', '#e5351f'], ['►', '#35d06a']].forEach(([t, col], i) => texto(c, t, 160 + i * 176, 560, 46, col, { alinear: 'center' }));
}, { emite: 0.45, roughness: 0.4 });
const RELOJ = [[-4, -7.6], [3.6, -6.4], [4.6, -3], [4.8, 0], [4.6, 3], [3.6, 6.4], [-4, 7.6], [-4.8, 0]];
export function aReloj(parte) {
  return enReloj((q) => {
    const forma = (k = 1) => contorno(RELOJ.map(([x, z]) => [x * k, -z * k]), 1.6);
    if (parte === 'caja') return q.placa(A.negro, forma(), -1.6, 0.6, 0.3).placa(A.plastico, forma(0.8), -3.2, -1.6, 0.4).suave(A.negro, [2, 1.6, 5], [-1, -3.8, 0], 0.3).geo(pantalla(), new THREE.PlaneGeometry(12.6, 7.4), [0, 0.63, 0], [-90, 0, -90]);
    if (parte === 'visor') return q.placa(A.mica, forma(0.97), 0.75, 0.95, 0.05);
    if (parte === 'cubierta') { const f = forma(1.09); f.holes.push(new THREE.Path(forma(0.93).getPoints(8).reverse())); return q.placa(A.tapaNegra, f, 0.1, 1.5, 0.3); }
    if (parte === 'soporte') { q.suave(A.cuadro, [6, 0.35, 12.6], [0, -4.8, 0], 0.12); lados((s) => q.tubo(A.cuadro, [[1, -4.8, s * 5], [2.6, -6.4, s * 6], [2.4, -9.4, s * 6.4]], 0.45, 20, 10)); return q; }
    return q.piel(A.negroMate, [[-1, -1.4, 6.4], [0.4, -4, 6], [0.8, -7.4, 5.4]].map(([x, y, k]) => Array.from({ length: 9 }, (_, i) => [x + 3, y - 3 - Math.abs(i / 4 - 1) ** 2 * 1.4, (i / 4 - 1) * k])), { tapas: false, cerrada: false }); // soporte del visor
  });
}
const VISOR = (dz = 0) => [[41.4, 109.4, 3.4], [43.4, 107.8, 6], [46.4, 104, 8], [49.6, 99.8, 9], [52.6, 96, 8.8], [54.6, 93, 7.4]].map(([x, y, k]) => Array.from({ length: 21 }, (_, i) => { const t = i / 10 - 1; return [x - Math.abs(t) ** 2.2 * 5 + dz, y - Math.abs(t) ** 2.2 * 1.2, t * k]; }));
export function aCupula() { return enMoto((d) => d.piel(A.humo, VISOR(), { tapas: false, cerrada: false }).piel(A.negroMate, VISOR(0.12).slice(3), { tapas: false, cerrada: false })); }

// ---------- Guardabarros delantero ----------
const RG = 32.4;
const HOJA = (g) => { // media anchura y altura de la hoja segun el angulo, medido desde el eje
  const t = Math.max(0, (62 - g) / 34);       // hacia adelante se angosta hasta terminar en punta
  return { k: 6.2 * (1 - t ** 1.7) + 0.25, r: RG + 0.4 * Math.sin((g - 28) / 40) - 0.6 * t, caida: 3.8 * (1 - 0.75 * t) };
};
export function aGuardaDelantero() {
  return enMoto((d) => {
    const hoja = (dr) => Array.from({ length: 45 }, (_, i) => { const g = 156 - 128 * i / 44, { k, r, caida } = HOJA(g); return Array.from({ length: 17 }, (_, j) => { const t = j / 8 - 1, p = polar(r + dr - Math.abs(t) ** 2.6 * caida, rad(g), DEL.x, DEL.y); return [...p, t * k]; }); });
    d.piel(A.cola, hoja(0), { tapas: false, cerrada: false }).piel(A.negroMate, hoja(-0.3).reverse(), { tapas: false, cerrada: false });
    d.cajas = [[DEL.x + 4, DEL.y + 30, 0, 40, 8, 12]];
  });
}
export function aComplementoGuarda(s) { // costado que llega a la botella
  const p = [
    [[53, 58.6, 5.8], [62, 60.4, 6.4], [72, 59.6, 6.4], [82, 55.4, 5.4]],
    [[51.6, 53, 7], [60, 55, 7.7], [70, 55, 7.5], [79, 52.4, 6]],
    [[53.4, 45.4, 7], [59, 47.4, 7.4], [65, 50, 7.3], [73, 51.2, 6.4]]];
  return enMoto((d) => d.manto(A.cola, p, s, { nu: 24, nv: 12 }));
}
export function aCalcaGuarda() { return enMoto((d) => lados((s) => d.en([82, 57.4, s * 4.9], [0, 0, -30], (q) => q.lamina(rotulo('guarda', s, [0, 0, 6, 3], (r) => { r.poli(clara(), [[0, 0.4], [1.8, 0.4], [2.6, 2.6], [0.8, 2.6]]); r.poli(acento(), [[2.2, 0.4], [4, 0.4], [4.8, 2.6], [3, 2.6]]); }, 60), 3.6, 1.8, [0, 0, s * 0.35], lado(s))))); }
export function aSoporteGuarda() { // platina entre las botellas
  const d = new Moto(), Y = 49.2;
  lados((s) => d.suave(A.zinc, [2, 8, 0.35], [X - 0.8, Y, s * 6], 0.12).perno([X - 0.8, 46, s * 6.2], lado(-s), 0.36).perno([X - 0.8, 52, s * 6.2], lado(-s), 0.36));
  return d.tubo(A.zinc, Array.from({ length: 13 }, (_, i) => { const a = rad(-80 + 160 * i / 12); return [X - 0.6, 53 + Math.cos(a) * 5.4 + 2.6, Math.sin(a) * 6.1]; }), 0.4, 50, 10);
}
export function aHerramienta() { const d = new Moto(); return d.suave(A.negroMate, [12, 1.6, 5], [0, 0, 0], 0.7).cil(A.zinc, 0.35, 9, [0, 1.1, 1], 'x', 12).cil(A.rojoP, 0.6, 4, [-4, 1.2, -1], 'x', 16).cil(A.zinc, 0.2, 5, [1, 1.2, -1], 'x', 10).suave(A.negro, [1, 1.9, 5.3], [3, 0.1, 0], 0.3); }
