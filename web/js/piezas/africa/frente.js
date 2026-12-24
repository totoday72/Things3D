// Direccion, horquilla invertida, manubrio, espejos y cubremanos. Marco "atDir": y sube por el eje
// de direccion y x apunta al frente. El eje de la rueda queda en (5.4, 33.8) de ese marco.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { Moto, T, DEL, MARCOS_AFRICA, LANZAMIENTO } from './medidas.js';
import { lados, orden, lado } from './../apache/medidas.js';
import { aPuno, aTuboPesa, aCauchoPesa, aPesaManubrio, aBujeTope, aLeva, aBombaFreno } from './../apache/frente.js';

const X = 3.2, Z = 10.4;                              // barras de la horquilla
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const INV = MARCOS_AFRICA.atDir.clone().invert();
const EJE = new THREE.Vector3(DEL.x, DEL.y, 0).applyMatrix4(INV);
export const enMoto = (dibujar) => { const d = new Moto(), e = new Moto(); dibujar(e); return d.unir(e, INV); };

// ---------- Horquilla ----------
export function atBotella(s) { return new Moto().torno(T.horquilla, [[2.3, 60.4], [2.95, 60.6], [2.95, 64], [2.75, 66], [2.75, 96], [2.7, 104], [2.7, 119.6], [2.4, 119.8], [2.3, 119.6], [2.3, 60.4]], [X, 0, s * Z], 'y', 40); }
export function atBarra(s) { // tubo que se desliza, con el pie que toma el eje y la mordaza
  const d = new Moto(), m = T.oscuroMetal, z = s * Z;
  d.torno(T.cromo, [[1.9, 41], [2.25, 41.2], [2.25, 99.6], [1.95, 99.8], [1.95, 42]], [X, 0, z], 'y', 36);
  d.tornoSuave(m, [[2.3, 45.4], [2.75, 44.8], [2.8, 38], [2.4, 36], [0, 35.6]], [X, 0, z], 'y', 36);
  d.extr(m, conHuecos(contorno([[X - 2.2, 44], [X + 2.4, 44], [EJE.x + 2.6, 37], [EJE.x + 2.6, EJE.y - 1.6], [EJE.x, EJE.y - 3], [EJE.x - 2.6, EJE.y - 1.4], [X - 2.4, 38]], 1.4), hueco(1.25, EJE.x, EJE.y)), ...orden(z - 2, z + 2), 0.35);
  for (const y of [31.6, 42.4]) d.suave(m, [4.4, 2, 2.2], [X - 3.2, y, z - s * 0.6], 0.4);  // orejas de la mordaza radial
  d.suave(m, [2.4, 9.4, 1.8], [X - 2.2, 37, z - s * 0.6], 0.5).allen([EJE.x + 0.6, EJE.y - 2.9, z], '-y', 0.42);
  return d;
}
// Piezas de dentro de cada barra: centro en x = z = 0, cada una en su altura de origen.
export function atEnHorquilla(que) {
  const d = redonda();
  switch (que) {
    case 'resorte': return new Moto().resorte(T.oscuroMetal, 1.5, 0, 34, 30, 0.21);
    case 'cartucho': d.cil(T.aluminio, 1.15, 34, [0, 17, 0], 'y', 26).cil(T.aceroPulido, 0.55, 30, [0, 48, 0], 'y', 18).cil(T.laton, 1.2, 0.8, [0, 33.6, 0], 'y', 26); return d;
    case 'collar': return d.buje(T.negro, 1.6, 0.8, 0, 6, [0, 0], 'y');
    case 'tope': return d.torno(T.acero, [[0.6, 0], [1.7, 0], [1.7, 0.4], [1, 0.9], [0.6, 0.9]], [0, 0, 0], 'y', 28);
    case 'bujeGuia': return d.buje(T.laton, 2.68, 2.3, 0, 2, [0, 0], 'y');
    case 'bujeDesliza': return d.buje(T.laton, 2.32, 2.16, 0, 1.6, [0, 0], 'y');
    case 'arandela': return d.buje(T.acero, 2.7, 2.3, 0, 0.2, [0, 0], 'y');
    case 'reten': return d.buje(T.hule, 2.7, 2.24, 0, 1.1, [0, 0], 'y').aro(T.acero, 2.45, 0.07, [0, 0, 0], 'y');
    case 'anillo': return new Moto().geo(T.acero, new THREE.TorusGeometry(2.72, 0.1, 8, 40, rad(330)), [0, 0, 0], [90, 0, 0]);
    case 'polvo': return d.torno(T.hule, [[2.24, -1.2], [2.6, -1.1], [3.05, -0.4], [3.05, 0.2], [2.5, 0.3], [2.24, 0.2], [2.24, -1.2]], [0, 0, 0], 'y', 40);
    case 'centro': return d.buje(T.acero, 1.9, 1.2, 0, 0.3, [0, 0], 'y');
    case 'respaldo': return d.buje(T.blanco, 1.86, 1.62, 0, 0.35, [0, 0], 'y');
    case 'tuerca': return d.cil(T.zinc, 0.95, 0.7, [0, 0, 0], 'y', 6);
    case 'pernoCentro': return d.cil(T.zinc, 0.62, 2.6, [0, 0, 0], 'y', 18).cil(T.zinc, 1.05, 0.7, [0, -1.5, 0], 'y', 6);
    default: return d.cil(T.tapaNegra, 2.72, 0.7, [0, 0.35, 0], 'y', 40).cil(T.azulHonda, 1.5, 0.5, [0, 0.9, 0], 'y', 6).cil(T.tapaNegra, 0.6, 0.5, [0, 1.3, 0], 'y', 18).cil(T.zinc, 2.28, 1.4, [0, -0.7, 0], 'y', 34); // tapa
  }
}
export function atMotorSuspension() { return new Moto().cil(T.negro, 1.3, 1.6, [0, 0, 0], 'y', 26).suave(T.negro, [2.6, 1, 1.4], [-1.4, 0.2, 0], 0.25).tubo(T.negroMate, [[-2.6, 0.2, 0], [-4, 0, 0.2], [-5, -1.6, 0.4]], 0.2); }
const puente = (d, m, y, alto, r) => {
  const s = contorno([[-3.4, -3], [-3.4, 3], [X - 3.4, Z + 2.6], [X, Z + 4], [X + 3.4, Z + 2.4], [X + 2.6, 4], [X + 1.4, 0], [X + 2.6, -4], [X + 3.4, -Z - 2.4], [X, -Z - 4], [X - 3.4, -Z - 2.6]], 1.8);
  s.holes.push(hueco(r, X, Z), hueco(r, X, -Z));
  return d.placa(m, s, y, y + alto, 0.35, 24);
};
export function atTijaInf() { // con el poste de direccion
  const d = new Moto();
  puente(d, T.tapaNegra, 97, 3.6, 2.72);
  d.buje(T.aceroPulido, 1.45, 1, 100.4, 121.4, [0, 0], 'y');
  for (let i = 0; i < 9; i++) d.aro(T.acero, 1.45, 0.07, [0, 114.4 + i * 0.4, 0], 'y', 28);
  lados((s) => { for (const y of [98, 99.8]) d.perno([X - 3.4, y, s * (Z + 0.6)], '-x', 0.42); });
  return d;
}
export function atTijaSup() { const d = new Moto(); puente(d, T.tapaNegra, 116.6, 2.2, 2.72); lados((s) => d.perno([X - 3.4, 117.7, s * (Z + 0.6)], '-x', 0.42).suave(T.tapaNegra, [4, 1, 3.6], [X + 0.4, 118.8, s * 3.4], 0.3)); return d; }
export function atTuercaPoste() { const d = redonda(); return d.cil(T.zinc, 1.9, 1.3, [0, 0.65, 0], 'y', 6).cil(T.zinc, 1.5, 0.3, [0, 1.4, 0], 'y', 30); }
export function atRodDir() { const d = redonda(); d.torno(T.aceroPulido, [[1.46, 0], [2.7, 0], [2.7, 0.5], [2.3, 0.6], [2.3, 0.9], [1.46, 1.1], [1.46, 0]], [0, 0, 0], 'y', 40); for (let i = 0; i < 18; i++) { const [x, z] = polar(2.35, i / 9 * Math.PI); d.geo(T.cromo, new THREE.SphereGeometry(0.33, 12, 10), [x, 0.6, z]); } return d; }
export function atSoporteManubrio(parte) { // parte de abajo y tapa; centro del tubo en el origen
  const d = new Moto();
  if (parte === 'abajo') return d.suave(T.tapaNegra, [3.6, 3.6, 2.8], [0, -2.4, 0], 0.6).cil(T.tapaNegra, 1.9, 2.8, [0, -0.6, 0], 'z', 30).cil(T.zinc, 0.55, 2.6, [0, -5, 0], 'y', 16);
  return d.suave(T.tapaNegra, [4.6, 1.5, 2.8], [0, 1.6, 0], 0.5).allen([1.7, 2.2, 0], '+y', 0.42).allen([-1.7, 2.2, 0], '+y', 0.42);
}

// ---------- Manubrio ----------
const CLAMP = [3.6, 124.8], PUNTA = [-6.6, 129.6, 39];
export function atManubrio() { // tubo de aluminio conico, dorado como la horquilla
  const d = new Moto(), m = T.horquilla, [x, y] = CLAMP;
  const l = [[x, y, 0], [x, y, 5.6], [x + 0.6, y + 1.4, 10], [x + 0.4, y + 4, 15.4], [x - 1.4, y + 5, 20.6]];
  const pts = [...l.slice(1).reverse().map(([a, b, c]) => [a, b, -c]), ...l];
  d.tubo(m, pts, 1.42, 90, 24);
  lados((s) => d.tubo(m, [[x - 1.4, y + 5, s * 20.4], [-1.6, y + 5, s * 25], [PUNTA[0], PUNTA[1] + 0.1, s * PUNTA[2]], [-7.9, PUNTA[1], s * 45]], 1.1, 60, 20));
  d.cajas = [[x, y, 0, 4, 4, 14], [1, y + 4.4, 20, 7, 4, 24], [1, y + 4.4, -20, 7, 4, 24]];
  return d;
}
const enPuno = (s, dibujar) => new Moto().en([PUNTA[0], PUNTA[1], s * PUNTA[2]], [0, s * -12, 0], (d) => dibujar(d, s));
// Lleva al puño de esta moto un mando que comparte su forma con el de otra: deshace su lugar original.
const traer = (s, d) => enPuno(s, (q) => q.unir(d, new THREE.Matrix4().makeRotationY(rad(s > 0 ? -17.7 : 17.7)).setPosition(-3.4, 109, s * 26).invert()));
export const atPuno = (s) => traer(s, aPuno(s));
export const atTuboPesa = (s) => traer(s, aTuboPesa(s));
export const atCauchoPesa = (s) => traer(s, aCauchoPesa(s));
export const atPesaManubrio = (s) => traer(s, aPesaManubrio(s));
export const atBujePesa = (s) => traer(s, aBujeTope(s));
export const atLevaFreno = () => traer(1, aLeva(1));
export const atBombaDel = (parte) => traer(1, aBombaFreno(parte));
export function atSensorAcelerador() { return enPuno(1, (d) => d.cil(T.negro, 2.3, 2.4, [0, 0, -7.4], 'z', 34).suave(T.negro, [2.4, 1.6, 2], [1.8, -1.6, -7.4], 0.3)); }
export function atMando(s) {
  return enPuno(s, (d) => {
    const z = s * -(s > 0 ? 9.8 : 7.6);
    d.suave(T.negro, [4.2, s > 0 ? 4.4 : 6, 3.6], [0, s > 0 ? 0 : -0.4, z], 0.9);
    if (s > 0) { // arranque, paro y selector N, D-S, A/M de la DCT
      d.suave(T.rojoHonda, [1.2, 1.4, 2], [-1.8, 1.6, z], 0.35).suave(T.gris, [0.8, 1, 1.8], [-2.1, 0, z], 0.25);
      return d.suave(T.gris, [0.8, 0.9, 1.5], [-2.1, -1.3, z], 0.25).lamina(impreso('africa-nds', 128, 128, (c, w) => { texto(c, 'N  D-S', w / 2, 40, 32, '#eceeef', { alinear: 'center', peso: 800 }); texto(c, 'A/M', w / 2, 90, 34, '#eceeef', { alinear: 'center', peso: 800 }); }, { transparent: true }), 1.6, 1.6, [-2.52, -0.5, z], '-x');
    }
    for (let i = 0; i < 3; i++) for (let k = 0; k < 2; k++) d.suave(T.gris, [0.5, 0.75, 0.9], [-2.1, 1.5 - i * 1.1, z - 0.6 + k * 1.2], 0.18);   // menus de la pantalla
    d.suave(T.gris, [0.9, 0.7, 1.4], [-2.1, -2.2, z], 0.25);
    d.suave(T.negro, [1.4, 0.8, 2.2], [-1.9, -3.2, z - 0.3], 0.3);                             // gatillo «-»: baja velocidad
    return d.suave(T.negro, [1.2, 1.6, 2], [2.4, -0.4, z + 0.2], 0.4);                          // gatillo «+»: sube velocidad
  });
}
export function atFrenoMano(parte) { // palanca de estacionamiento, del lado izquierdo
  return enPuno(-1, (d) => {
    const c = 12.6;
    switch (parte) {
      case 'soporte': return d.buje(T.tapaNegra, 1.75, 1.14, c - 1.1, c + 1.1).suave(T.tapaNegra, [4, 1.3, 3], [2.9, 0, c], 0.4);
      case 'abrazadera': return d.suave(T.tapaNegra, [1.3, 3.4, 1.9], [-1.4, 0, c], 0.5).perno([-2, 1.1, c], '-x', 0.28).perno([-2, -1.1, c], '-x', 0.28);
      case 'palanca': return d.placa(T.tapaNegra, contorno([[3.4, -c - 0.8], [5.2, -c], [6, -8], [6.2, -3], [5.2, -2.8], [4.9, -8], [3.6, -c + 1.2]], 0.8), 0.5, 1.3, 0.25);
      case 'seguro': return d.suave(T.tapaNegra, [1.2, 0.6, 3.4], [4.4, 1.7, c - 1.6], 0.2);
      case 'tope': return d.suave(T.zinc, [2.2, 0.3, 1.6], [3.6, -0.9, c], 0.1);
      case 'resorte': return d.en([4, 1, c], [0, 0, 0], (q) => q.resorte(T.acero, 0.5, 0, 0.9, 4, 0.07));
      case 'perno': return d.cil(T.zinc, 0.35, 3.2, [4, 0.2, c], 'y', 14).cil(T.zinc, 0.6, 0.35, [4, 1.9, c], 'y', 18);
      case 'tapa': return d.cil(T.negro, 0.75, 0.35, [4, 2.25, c], 'y', 22);
      case 'ajuste': return d.cil(T.zinc, 0.4, 2.2, [3.4, 0, c + 2.2], 'z', 14).cil(T.negro, 0.75, 0.6, [3.4, 0, c + 2], 'z', 20);
      default: return d.suave(T.negro, [1.2, 0.9, 1.8], [2, -1.3, c - 0.6], 0.2);  // interruptor
    }
  });
}
export function atEspejo(s) {
  const a = enPuno(s, (q) => q.caja(T.negro, [0.01, 0.01, 0.01], [1.4, 3, -s * 13.4])).partes.get(T.negro)[0]; a.computeBoundingBox();
  const c = a.boundingBox.min, d = enPuno(s, (q) => q.cil(T.zinc, 0.45, 2, [1.4, 2, -s * 13.4], 'y', 14));
  d.tubo(T.negro, [[c.x, c.y, c.z], [c.x + 1.6, c.y + 5, c.z + s * 0.2], [c.x + 5, c.y + 10.4, c.z + s * 1.4], [c.x + 6.8, c.y + 14, c.z + s * 4]], 0.62, 44, 14);
  return d.en([c.x + 9, c.y + 18.6, c.z + s * 5.4], [0, s * 6, -LANZAMIENTO], (q) => {
    const forma = (k, x) => [[-7.6, -2], [-6.4, -5], [2, -5.4], [6, -2], [7, 3], [4, 6], [-3, 5.4], [-7, 2]].map(([z, y]) => [x, y * k, z * k * s]);
    const curva = (pts) => new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), true, 'centripetal').getSpacedPoints(44).slice(0, 44).map((p) => p.toArray());
    const filas = [[1, -0.8], [1.03, 0.2], [0.95, 1.6], [0.7, 2.8], [0.3, 3.4]].map(([k, x]) => curva(forma(k, x)));
    q.piel(T.plastico, s > 0 ? filas : filas.map((v) => [...v].reverse())).piel(T.espejo, [curva(forma(0.93, -0.95)), curva(forma(0.93, -0.8))].map((v) => (s > 0 ? v : [...v].reverse())));
  });
}
export function atEnEspejo(s, que) { return enPuno(s, (q) => { const z = -s * 13.4; if (que === 'adaptador') q.cil(T.zinc, 0.75, 1.4, [1.4, 1.9, z], 'y', 6); else if (que === 'tuerca') q.cil(T.zinc, 0.9, 0.6, [1.4, 2.9, z], 'y', 6); else q.cil(T.hule, 1, 1.6, [1.4, 3.6, z], 'y', 22, 0.8); }); }

// ---------- Cubremanos ----------
const MANO = [ // en el marco del puño: x adelante, y arriba, z hacia afuera
  [[4.6, 4.4, -16], [7.6, 5.2, -11], [9.6, 5, -5], [9.8, 4, 0], [8, 2.8, 4]],
  [[6.6, 2.4, -16.6], [9.8, 2.8, -11], [11.8, 2.4, -5], [11.6, 1.8, 0.6], [9, 1, 5.4]],
  [[6.8, -0.8, -16.6], [10, -0.8, -11], [12.2, -1, -5], [11.8, -1.2, 0.8], [8.6, -1.2, 5.8]]];
const MANO_BAJA = [MANO[2], [[6, -3, -15], [8.6, -3.8, -10], [10.2, -4, -5], [10, -3.8, 0.6], [7.4, -3, 5.4]]];
export function atCubremano(s, parte) {
  return enPuno(s, (d) => {
    const filas = (parte === 'arriba' ? MANO : MANO_BAJA).map((r) => r.map(([x, y, z]) => [x, y, z * s]));
    const m = parte === 'arriba' ? T.puno : T.plastico;
    d.piel(m, filas.map((r) => new THREE.CatmullRomCurve3(r.map((p) => new THREE.Vector3(...p))).getSpacedPoints(24).map((p) => p.toArray())), { tapas: false, cerrada: false });
    if (parte === 'arriba') d.allen([10.6, 1.8, s * 3.4], '+x', 0.42);
    else d.tubo(T.plastico, [[0.4, -0.2, s * 9.2], [3.6, -0.8, s * 9], [7, -1.6, s * 6.4], [8.4, -2, s * 5]], 0.95, 20, 12);
  });
}
export function atPernoCubremano(s) { return enPuno(s, (d) => d.allen([0, 0, s * 8.9], lado(s), 0.5)); }
export function atSwicheEncendido() { return new Moto().cil(T.negro, 1.8, 5, [0, -2.4, 0], 'y', 30).cil(T.negro, 2.1, 1, [0, 0.6, 0], 'y', 32).cil(T.cromo, 1.2, 0.2, [0, 1.2, 0], 'y', 28).caja(T.negroMate, [0.9, 0.06, 0.18], [0, 1.32, 0]).extr(T.fundicion, conHuecos(rect(6.4, 1.8, 0.8, 0, -1.4), hueco(0.4, -2.6, -1.4), hueco(0.4, 2.6, -1.4)), -2, -1.4); }
export function atGuiaHorquilla(s) { // protege la barra de las piedras
  return enMoto((d) => d.manto(T.grisP, [
    [[56.6, 62, Z + 2.4], [58.6, 64, Z + 3.4], [61.6, 65.4, Z + 2.6]],
    [[60, 52, Z + 2.6], [63, 53.6, Z + 3.6], [66.4, 55, Z + 2.8]],
    [[64.6, 42.4, Z + 2.8], [67.8, 43, Z + 3.7], [71.6, 43.6, Z + 3]],
    [[69.4, 34.6, Z + 2.8], [72.4, 34.2, Z + 3.6], [76.4, 35.4, Z + 2.8]]], s, { nu: 16, nv: 26 }));
}

