// Piezas del motor. Origen en el centro del cigueñal; z negativo es el lado izquierdo
// (magneto y cadena) y z positivo el derecho (embrague y pedal de arranque).
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { Moto, P, contorno, rect, circulo, hueco, conHuecos, encoger, polar, correa, rad, anillo } from './forma.js';

const PRIMARIO = [-8.2, 1.8];      // eje principal de la caja, con el embrague
const SECUNDARIO = [-12.6, 0.1];   // eje de salida, con el piñon de la cadena
const PATADA = [-15.6, -5.2];
const LEVA = [-7.4, -5.4];         // tambor selector
const GUIA_HORQ = [-11.2, -5.2];
const CAMBIO = [-3.2, -7.4];
const BOMBA = [2.6, -5.6];
const LOCO = [-5, 5.9];            // engrane intermedio del arranque
const MARCHA = [-7, 8.6];          // motor de arranque

// Contorno del carter, del borde delantero del cilindro al trasero.
const CARTER = [[7.28, 4.8], [7.7, 2], [7.2, -2.8], [5, -7], [0, -9.7], [-8, -9.9], [-14.5, -9.2],
  [-18.4, -7.2], [-18.4, -2.8], [-17.2, 1.5], [-15.4, 4.3], [-13, 5.3], [-4.4, 5.5], [-2.49, 8.36]];
const TAPA_IZQ = [[7.4, 2], [7, -3.4], [4.6, -7], [0, -8.6], [-5.6, -8.8], [-6.8, -5], [-6.9, 0], [-9.8, 4], [-9.6, 8.6], [-7, 11], [-3, 9.6], [1, 7.6], [5.4, 6]];
const TAPA_DER = [[7.4, 3], [7, -3.6], [4.4, -8], [-1, -9.6], [-8, -9.8], [-15, -8.6], [-18.2, -6.6], [-18, -3], [-15.8, 2.4], [-14, 6.4], [-9, 9], [-4, 8], [0.4, 5.6], [4, 5.4]];
const PERNOS_CARTER = [[6.9, 1.8], [6.4, -3.2], [4.2, -6.7], [-0.2, -9], [-7.6, -9.2], [-14.2, -8.5],
  [-17.7, -6.6], [-16.6, 1.2], [-12.8, 4.6]];

// Media caja: pared del fondo entre zf0 y zf1, y borde hasta la union de las dos mitades.
function mitadCarter(lado) {
  const d = new Moto();
  const dentro = encoger(CARTER, 0.55);
  // El borde queda abierto donde entra el cilindro.
  const a = CARTER[0], b = CARTER.at(-1), ia = dentro[0], ib = dentro.at(-1);
  const m = (p, q, k) => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k];
  const aro = contorno([m(a, b, 0.17), ...CARTER, m(b, a, 0.17), m(ib, ia, 0.12), ...[...dentro].reverse(), m(ia, ib, 0.12)], 1, true);
  const [z0, z1] = lado < 0 ? [-3.1, -0.02] : [0.02, 3.1];
  d.extr(P.fundicion, aro, z0, z1);
  const pared = contorno(CARTER, 1);
  const rb = lado < 0 ? 2.5 : 2.6;
  pared.holes.push(hueco(rb), hueco(1.7, ...PRIMARIO), hueco(1.8, ...SECUNDARIO), hueco(1.05, ...LEVA));
  if (lado > 0) pared.holes.push(hueco(0.95, ...PATADA));
  else pared.holes.push(hueco(0.7, ...CAMBIO));
  d.extr(P.fundicion, pared, lado < 0 ? -4.2 : 3.1, lado < 0 ? -3.1 : 4.2);
  // Cara donde asienta la tapa lateral
  const cara = contorno(lado < 0 ? TAPA_IZQ : TAPA_DER, 1.6);
  cara.holes.push(...pared.holes);
  if (lado < 0) cara.holes = [hueco(rb), hueco(1.6, ...MARCHA)];
  d.extr(P.fundicion, cara, lado < 0 ? -4.2 : 3.6, lado < 0 ? -3.6 : 4.2);
  // Refuerzos alrededor de cada rodamiento
  const zr = lado * 4.2;
  for (const [r, c] of [[rb, [0, 0]], [1.7, PRIMARIO], [1.8, SECUNDARIO]]) {
    d.buje(P.fundicionClara, r + 0.45, r, Math.min(zr, zr + lado * 0.25), Math.max(zr, zr + lado * 0.25), c);
  }
  for (const p of PERNOS_CARTER) {
    d.cil(P.fundicion, 0.75, 3.9, [p[0], p[1], lado * 2.15], 'z', 16);
    if (lado < 0) d.perno([p[0], p[1], -4.2], '-z', 0.42);
  }
  // Orejas que se atornillan al cuadro
  for (const [x, y] of [[8.6, 3.4], [8, -6], [-18.6, 2.2], [-17.6, -8.8]]) {
    d.extr(P.fundicion, conHuecos(circulo(1.25, x, y), hueco(0.5, x, y)), lado < 0 ? -2.6 : 0.3, lado < 0 ? -0.3 : 2.6);
    d.extr(P.fundicion, contorno([[x - 0.9, y - 0.9], [x + 0.9, y - 0.9], [x + 0.9, y + 0.9], [x - 0.9, y + 0.9]].map(([u, v]) => [u - Math.sign(x + 5) * 1.3, v]), 0.4), lado < 0 ? -2.6 : 0.3, lado < 0 ? -0.3 : 2.6);
  }
  if (lado < 0) { // tapon de drenaje y soporte del interruptor de neutro
    d.cil(P.fundicion, 1.2, 0.8, [-3, -9.9, -1.8], 'y', 20);
  }
  return d;
}
export const carterIzq = () => mitadCarter(-1);
export const carterDer = () => mitadCarter(1);

export function rodamiento(r, ri, ancho) { const d = new Moto(); d.redonda = true; return d.rodamiento(r, ri, 0, ancho); }

// Se dibuja con el eje del cilindro hacia arriba: biela y muñon en el punto muerto superior.
export function cigueñal() {
  const d = new Moto();
  const alma = () => {
    const s = new THREE.Shape();
    s.absarc(0, 0, 5.1, rad(205), rad(-25), false);
    s.absarc(0, 2.9, 1.9, rad(20), rad(160), false);
    s.closePath();
    return conHuecos(s, hueco(0.35, -2.4, -2.4), hueco(0.35, 2.4, -2.4));
  };
  d.extr(P.hierro, alma(), 0.75, 2.5, 0.12, 24).extr(P.hierro, alma(), -2.5, -0.75, 0.12, 24);
  d.cil(P.aceroPulido, 1.25, 5.1, [0, 2.81, 0], 'z', 24);
  // Extremo derecho: engrane primario y bomba. Extremo izquierdo: leva, arranque y magneto.
  d.cil(P.aceroPulido, 1.2, 2, [0, 0, 3.4], 'z', 28).cil(P.aceroPulido, 0.85, 3, [0, 0, 5.6], 'z', 24);
  d.cil(P.aceroPulido, 0.55, 0.9, [0, 0, 7.4], 'z', 20);
  d.cil(P.aceroPulido, 1.2, 1.9, [0, 0, -3.4], 'z', 28);
  d.engrane(P.hierro, 17, 1.5, -5.3, -4.5, [0, 0], 0.5, { alto: 0.3 });
  d.cil(P.aceroPulido, 0.95, 2.6, [0, 0, -5.6], 'z', 24);
  d.geo(P.aceroPulido, new THREE.CylinderGeometry(0.95, 0.65, 2.8, 24), [0, 0, -8.2], [90, 0, 0]);
  d.cil(P.aceroPulido, 0.5, 1.3, [0, 0, -10.1], 'z', 20);
  for (let i = 0; i < 6; i++) d.aro(P.oscuroMetal, 0.5, 0.05, [0, 0, -9.7 - i * 0.16], 'z', 16);
  // Biela
  const viga = contorno([[-1.05, 3.6], [1.05, 3.6], [0.62, 11.2], [-0.62, 11.2]], 0.3);
  d.extr(P.hierro, viga, -0.28, 0.28).extr(P.hierro, contorno([[-1.1, 3.6], [-0.75, 3.6], [-0.42, 11.2], [-0.66, 11.2]], 0.1), -0.55, 0.55)
    .extr(P.hierro, contorno([[1.1, 3.6], [0.75, 3.6], [0.42, 11.2], [0.66, 11.2]], 0.1), -0.55, 0.55);
  d.buje(P.hierro, 1.95, 1.3, -0.68, 0.68, [0, 2.81]).buje(P.hierro, 1.1, 0.76, -0.75, 0.75, [0, 12.2]);
  return d;
}

export function piston() {
  const d = new Moto();
  d.torno(P.aluminio, [[2.05, 0], [2.46, 0], [2.46, 2.35], [2.3, 2.35], [2.3, 2.6], [2.46, 2.6],
    [2.46, 2.8], [2.3, 2.8], [2.3, 2.95], [2.46, 2.95], [2.46, 3.15], [2.3, 3.15], [2.3, 3.3], [2.46, 3.3], [2.46, 3.95], [2.36, 4.05], [0, 4.05]], [0, 0, 0], 'y', 56);
  d.torno(P.aluminio, [[0, 3.4], [2.05, 3.4], [2.05, 0]].reverse(), [0, 0, 0], 'y', 40);
  for (const s of [-1, 1]) {
    d.buje(P.aluminio, 1.15, 0.77, s > 0 ? 1 : -2.4, s > 0 ? 2.4 : -1, [0, 2]);
    d.cil(P.aluminio, 0.75, 0.05, [s * 1.2, 4.06, 0], 'y', 24); // rebajes para las valvulas
  }
  d.redonda = true;
  return d;
}

export function pasador() { return new Moto().buje(P.aceroPulido, 0.75, 0.45, -2.05, 2.05); }

export function seguro(r = 0.75, grosor = 0.07) {
  const d = new Moto();
  return d.geo(P.acero, new THREE.TorusGeometry(r, grosor, 8, 28, rad(320)), [0, 0, 0], [0, 0, 110]);
}

export function anillosPiston() {
  const d = new Moto();
  for (const [y, h, m] of [[3.15, 0.14, P.cromo], [2.8, 0.14, P.oscuroMetal], [2.36, 0.22, P.acero]]) {
    const s = new THREE.Shape();
    s.absarc(0, 0, 2.52, rad(3), rad(357), false); s.absarc(0, 0, 2.3, rad(357), rad(3), true); s.closePath();
    d.placa(m, s, y, y + h, 0, 40);
  }
  d.redonda = true;
  return d;
}

// ---------- Cilindro y culata (y a lo largo del cilindro) ----------
const TUNEL = () => new THREE.Path(rect(4.6, 1.7, 0.7, 0, 4.9).getPoints(8).reverse());
const ESPARRAGOS = [[-3.9, 3.4], [3.9, 3.4], [-3.9, -3.4], [3.9, -3.4]]; // x, z
const aleta = (w, h) => conHuecos(rect(w, h, 1.1, 0, 0.7), hueco(2.75), TUNEL());

export function cilindro() {
  const d = new Moto();
  d.placa(P.fundicion, conHuecos(rect(10.4, 12.2, 0.8, 0, 0.7), hueco(2.75), TUNEL()), 7, 7.8);
  d.placa(P.fundicion, conHuecos(rect(7.8, 10.2, 1.2, 0, 0.9), hueco(2.75), TUNEL()), 7.8, 14.4);
  for (let i = 0; i < 7; i++) d.placa(P.fundicion, aleta(12.2 + (i > 4 ? 0.3 : 0), 13.4), 8.35 + i * 0.9, 8.63 + i * 0.9, 0.05, 8);
  d.buje(P.hierro, 2.85, 2.52, 5.2, 14.4, [0, 0], 'y');
  for (const [x, z] of [[-4.6, 5.2], [4.6, 5.2]]) d.perno([x, 7.8, z], '+y', 0.4);
  return d;
}

export function culata() {
  const d = new Moto();
  const cuerpo = (w, h) => rect(w, h, 1, 0, 0.7);
  d.placa(P.fundicionClara, conHuecos(cuerpo(9.4, 11.6), TUNEL(), hueco(0.9, -1.45, 0), hueco(0.8, 1.45, 0)), 14.5, 16.6);
  for (let i = 0; i < 4; i++) d.placa(P.fundicionClara, conHuecos(cuerpo(12.6 - i * 0.3, 13.4), TUNEL(), new THREE.Path(rect(8, 7.6, 1).getPoints(6).reverse())), 14.7 + i * 0.9, 14.98 + i * 0.9, 0.05, 8);
  d.placa(P.fundicionClara, conHuecos(cuerpo(9.6, 12), new THREE.Path(rect(8.2, 10.4, 0.9, 0, 0.7).getPoints(8).reverse())), 16.6, 19.8);
  // Apoyos del arbol de levas
  for (const z of [3.6]) {
    d.caja(P.fundicionClara, [3.4, 2, 0.9], [0, 17.5, z]);
    d.buje(P.fundicionClara, 1.6, 1.15, z - 0.45, z + 0.45, [0, 18.6]);
  }
  // Conducto de admision (atras) y de escape (adelante)
  d.torno(P.fundicionClara, [[1.1, 0], [1.6, 0], [1.6, 2.6], [1.1, 2.6], [1.1, 0]], [-7, 17, 0], 'x', 28);
  d.caja(P.fundicionClara, [0.7, 2.6, 5.6], [-6.8, 17, 0]);
  d.torno(P.fundicionClara, [[1.2, 0], [1.75, 0], [1.75, 2.4], [1.2, 2.4], [1.2, 0]], [4.4, 16.3, 0], 'x', 28);
  for (const s of [-1, 1]) d.cil(P.zinc, 0.3, 1.6, [6.9, 16.3, s * 2.3], 'x', 10);
  d.cil(P.fundicionClara, 1.3, 2.2, [1.2, 16.4, 5.9], 'z', 20); // rosca de la bujia
  for (const [x, z] of ESPARRAGOS) d.cil(P.fundicionClara, 0.8, 0.5, [x, 16.8, z], 'y', 16).perno([x, 17, z], '+y', 0.5);
  return d;
}

export function tapaCulata() {
  const d = new Moto();
  d.placa(P.fundicionClara, conHuecos(rect(9.8, 12.2, 1.1, 0, 0.7), new THREE.Path(rect(8.2, 10.4, 0.9, 0, 0.7).getPoints(8).reverse())), 19.9, 20.7);
  const n = 32, aros = [];
  for (const [y, w, l] of [[20.7, 9.4, 11.8], [21.8, 9.2, 11.6], [22.6, 8.4, 10.8], [23, 7, 9.4], [23.12, 3, 5]]) {
    aros.push(anillo(0, 0, l, w / 2, w / 2, 5, n).map(([, v, u]) => [v, y, u - 0.7]));
  }
  d.piel(P.fundicionClara, aros.reverse(), { tapas: false });
  d.placa(P.fundicionClara, rect(3, 5, 0.6, 0, 0.7), 23, 23.14);
  for (let i = -2; i <= 2; i++) d.suave(P.fundicionClara, [0.3, 0.7, 9.4], [i * 1.35, 23.05, -0.7], 0.12); // costillas
  for (const [x, z] of [[-4.2, 4.4], [4.2, 4.4], [-4.2, -5.8], [4.2, -5.8]]) d.cil(P.fundicionClara, 0.85, 1.6, [x, 21, z], 'y', 16).perno([x, 21.8, z], '+y', 0.42);
  for (const s of [-1, 1]) d.cil(P.fundicion, 1.35, 0.6, [s * 4.6, 21.4, 0.6], 'x', 24).cil(P.zinc, 0.9, 0.5, [s * 5, 21.4, 0.6], 'x', 6);
  return d;
}

// Juntas: la misma silueta de la pieza que sellan.
const JUNTAS = {
  base: () => conHuecos(rect(10.4, 12.2, 0.8, 0, 0.7), hueco(2.95), TUNEL(), ...ESPARRAGOS.map(([x, z]) => hueco(0.42, x, z))),
  culata: () => conHuecos(rect(9.4, 11.6, 1, 0, 0.7), hueco(2.6), TUNEL(), ...ESPARRAGOS.map(([x, z]) => hueco(0.42, x, z))),
  tapa: () => conHuecos(rect(9.8, 12.2, 1.1, 0, 0.7), new THREE.Path(rect(8.6, 10.8, 0.9, 0, 0.7).getPoints(8).reverse())),
};
export function junta(cual, y, grueso = 0.09) {
  return new Moto().placa(cual === 'culata' ? P.hierro : cual === 'tapa' ? P.hule : P.junta, JUNTAS[cual](), y, y + grueso);
}

export function esparrago() {
  const d = new Moto();
  d.cil(P.zinc, 0.34, 12, [0, 11.6, 0], 'y', 12);
  for (let i = 0; i < 7; i++) d.aro(P.acero, 0.33, 0.05, [0, 5.8 + i * 0.22, 0], 'y', 12).aro(P.acero, 0.33, 0.05, [0, 16.1 + i * 0.22, 0], 'y', 12);
  return d;
}

export function valvula(r) {
  const d = new Moto();
  d.tornoSuave(r > 1.1 ? P.aceroPulido : P.hierro, [[0, 0], [r * 0.9, 0], [r, 0.08], [r, 0.2], [r * 0.7, 0.42], [r * 0.38, 0.75], [0.25, 1.3], [0.25, 5.3]], [0, 0, 0], 'y', 32);
  d.cil(P.aceroPulido, 0.2, 0.18, [0, 5.39, 0], 'y', 16).cil(P.aceroPulido, 0.25, 0.26, [0, 5.6, 0], 'y', 16);
  return d;
}
export function selloValvula() { const d = new Moto(); d.redonda = true; return d.torno(P.verde, [[0.26, 0], [0.5, 0], [0.46, 0.55], [0.26, 0.6]], [0, 2.3, 0], 'y', 24).aro(P.acero, 0.44, 0.05, [0, 2.75, 0]); }
export function asientoResorte() { const d = new Moto(); d.redonda = true; return d.buje(P.acero, 1.15, 0.52, 2.05, 2.2, [0, 0], 'y'); }
export function resorteValvula() { return new Moto().resorte(P.oscuroMetal, 0.88, 2.2, 5.05, 6, 0.13); }
export function platillo() { const d = new Moto(); d.redonda = true; return d.torno(P.acero, [[0.4, 4.9], [0.7, 4.9], [0.7, 5.1], [1.12, 5.1], [1.12, 5.28], [0.5, 5.32], [0.4, 4.9]], [0, 0, 0], 'y', 32); }
export function cuna(s) {
  const f = new THREE.Shape(); f.absarc(0, 0, 0.42, rad(6), rad(174), false); f.absarc(0, 0, 0.24, rad(174), rad(6), true); f.closePath();
  return new Moto().en([0, 0, 0], [0, s > 0 ? 0 : 180, 0], (d) => d.placa(P.aceroPulido, f, 4.95, 5.4));
}

export function balancin(s) {
  const d = new Moto(); // s: lado de la valvula
  d.buje(P.hierro, 0.95, 0.56, -0.4, 1.6, [s * 2.35, 20.8]);
  const brazo = contorno([[s * 2.3, 21.6], [s * 3.9, 21.2], [s * 4.3, 20.5], [s * 3.4, 20.3], [s * 2.3, 20], [s * 1.2, 19.9], [s * 0.5, 20.3], [s * 0.9, 20.9]], 0.4);
  d.extr(P.hierro, brazo, 0.1, 1.1, 0.12);
  d.cil(P.aceroPulido, 0.5, 0.95, [s * 0.75, 20.35, 0.6], 'z', 16); // zapata que sigue a la leva
  return d;
}
export function ajustador(s) {
  return new Moto().en([s * 3.75, 20.4, 0.6], [0, 0, -s * 24], (d) => d.cil(P.aceroPulido, 0.22, 1.7, [0, 0.45, 0], 'y', 12).cil(P.zinc, 0.45, 0.35, [0, 0.95, 0], 'y', 6));
}
export function ejeBalancin(s) { return new Moto().cil(P.aceroPulido, 0.54, 7.6, [s * 2.35, 20.8, 0.4], 'z', 24).cil(P.oscuroMetal, 0.25, 0.1, [s * 2.35, 20.8, 4.22], 'z', 12); }

export function arbolLevas() {
  const d = new Moto();
  const lobulo = (a) => { const s = new THREE.Shape(); s.absarc(0, 0, 0.98, a + rad(100), a + rad(260), false); const [x, y] = polar(0.55, a); s.absarc(x, y, 0.98, a - rad(75), a + rad(75), false); s.closePath(); return s; };
  d.cil(P.hierro, 0.75, 8.4, [0, 18.6, -0.3], 'z', 28);
  d.extr(P.aceroPulido, lobulo(rad(-60)), 0.1, 1.1, 0.04).extr(P.aceroPulido, lobulo(rad(-130)), -1.4, -0.4, 0.04);
  // Los lobulos se dibujan en el origen: se suben al eje
  const partes = d.partes.get(P.aceroPulido); partes.slice(-2).forEach((g) => g.translate(0, 18.6, 0));
  d.rodamiento(1.55, 0.75, -3.6, -2.6, [0, 18.6]);
  d.cil(P.aceroPulido, 1.12, 0.9, [0, 18.6, 3.6], 'z', 28);
  return d;
}
export function engraneLevas() {
  const d = new Moto();
  d.engrane(P.hierro, 34, 2.95, -5.2, -4.6, [0, 18.6], 0.42, { aligerado: 5, alto: 0.3 }).perno([0, 18.6, -5.2], '-z', 0.55);
  d.redonda = true;
  return d;
}
export function cadenilla() { return new Moto().cadena(P.acero, correa([0, 0], 1.55, [0, 18.6], 3), 84, -4.9, 0.42, 0.42, 0.16); }
export function guiaCadena(s) {
  const pts = [[0, 0], [s * 0.35, 3], [s * 0.45, 7], [s * 0.3, 11], [s * -0.1, 14.2]];
  const d = new Moto();
  const y0 = s > 0 ? 2.6 : 3.2;
  const linea = (o) => pts.map(([x, y]) => [x + o + s * (2.15 + y * 0.045), y + y0]);
  d.extr(P.plastico, contorno([...linea(0), ...linea(s * 0.42).reverse()], 0.5), -5.25, -4.55);
  d.extr(P.acero, contorno([...linea(s * 0.42), ...linea(s * 0.55).reverse()], 0.5), -5.15, -4.65);
  const [x, y] = linea(s * 0.2)[s > 0 ? 4 : 0];
  d.buje(P.acero, 0.55, 0.3, -5.4, -4.4, [x, y]);
  return d;
}
export function tensor() {
  const d = new Moto(); // detras del cilindro
  d.caja(P.fundicionClara, [0.7, 4, 3], [-5.9, 11, -4.9]);
  d.cil(P.fundicionClara, 1.05, 2.4, [-7.4, 11, -4.9], 'x', 24).cil(P.zinc, 0.7, 0.5, [-8.8, 11, -4.9], 'x', 6);
  d.cil(P.aceroPulido, 0.42, 2.8, [-4.2, 11, -4.9], 'x', 16).cil(P.hule, 0.6, 0.3, [-2.9, 11, -4.9], 'x', 16);
  for (const s of [-1, 1]) d.allen([-6.25, 11 + s * 1.5, -4.9], '-x', 0.35);
  return d;
}
export function juntaTensor() { return new Moto().geo(P.junta, new THREE.ExtrudeGeometry(conHuecos(rect(3, 4, 0.4), hueco(0.7)), { depth: 0.08, bevelEnabled: false }), [-5.52, 11, -4.9], [0, 90, 0]); }

// ---------- Lubricacion ----------
export function bombaAceite() {
  const d = new Moto(), [x, y] = BOMBA;
  d.extr(P.fundicionClara, conHuecos(contorno([[x - 2.4, y - 1], [x - 0.6, y - 2.2], [x + 1.9, y - 1.6], [x + 2.1, y + 1], [x, y + 1.9], [x - 2, y + 1.2]], 0.9), hueco(0.4, x, y)), 4.3, 5.2, 0.1);
  d.cil(P.aceroPulido, 0.4, 1.7, [x, y, 5.4], 'z', 16);
  d.engrane(P.plastico, 30, 2.05, 5.5, 6, [x, y], 0.4, { aligerado: 4 });
  for (const p of [[x - 1.7, y], [x + 1.4, y - 1]]) d.allen([...p, 5.2], '+z', 0.28);
  return d;
}
export function coladorAceite() {
  const d = new Moto();
  d.cil(P.plastico, 1.7, 0.5, [-3, -8.6, 0], 'y', 28).cil(malla(), 1.5, 0.54, [-3, -8.6, 0], 'y', 28);
  d.tubo(P.plastico, [[-3, -8.2, 0], [-2.4, -7.6, 0.6], [-0.8, -7.2, 1.8], [0.4, -7, 2.8]], 0.4);
  return d;
}
const malla = () => impreso('moto-malla', 128, 128, (c) => {
  c.fillStyle = '#8a8d90'; c.fillRect(0, 0, 128, 128); c.fillStyle = '#26282a';
  for (let i = 0; i < 128; i += 8) for (let j = 0; j < 128; j += 8) c.fillRect(i + 1, j + 1, 5, 5);
}, { metalness: 0.6, roughness: 0.5 });
export function tapon(r = 0.9) { return new Moto().cil(P.zinc, r * 1.35, 0.25, [0, -0.13, 0], 'y', 24).cil(P.zinc, r, 0.7, [0, -0.6, 0], 'y', 6).cil(P.acero, r * 0.75, 1.1, [0, 0.5, 0], 'y', 20); }
export function anilloO(r, g = 0.13) { const d = new Moto(); d.redonda = true; return d.aro(P.hule, r, g, [0, 0, 0], 'y', 36); }
export function medidorAceite() {
  const d = new Moto();
  d.cil(P.plastico, 1.15, 0.7, [0, 0, 0.35], 'z', 24).suave(P.plastico, [1.9, 0.4, 0.7], [0, 0, 0.95], 0.1);
  d.cil(P.plastico, 0.85, 0.8, [0, 0, -0.4], 'z', 20).cil(P.plastico, 0.2, 5, [0, 0, -3], 'z', 8);
  return d;
}

// ---------- Embrague (centro en el eje primario) ----------
export function engranePrimario() { const d = new Moto(); d.redonda = true; d.engrane(P.hierro, 19, 1.9, 4.9, 5.9, [0, 0], 0.86); return d.cil(P.zinc, 1.05, 0.5, [0, 0, 6.2], 'z', 6); }
export function chaveta() { return new Moto().extr(P.aceroPulido, contorno([[-0.7, 0], [0.7, 0], [0.4, -0.5], [-0.4, -0.5]], 0.25), -0.18, 0.18); }
export function campana() {
  const d = new Moto(); d.redonda = true;
  d.engrane(P.hierro, 65, 6.5, 4.9, 5.7, [0, 0], 1.25, { alto: 0.22 });
  d.torno(P.fundicion, [[1.25, 5.7], [5.7, 5.7], [5.7, 6], [1.25, 6]], [0, 0, 0], 'z');
  for (let i = 0; i < 12; i++) { // paredes con ranuras para los discos
    const a = i / 12 * Math.PI * 2, s = new THREE.Shape();
    s.absarc(0, 0, 5.75, a, a + 0.36, false); s.absarc(0, 0, 5.35, a + 0.36, a, true); s.closePath();
    d.extr(P.fundicion, s, 6, 8.6);
  }
  for (let i = 0; i < 6; i++) { const p = polar(3.6, i / 6 * Math.PI * 2 + 0.3); d.cil(P.oscuroMetal, 0.75, 0.12, [...p, 6.03], 'z', 16); }
  return d;
}
export function arandela(r, ri, g, material = 'aceroPulido') { const d = new Moto(); d.redonda = true; return d.buje(P[material], r, ri, 0, g); }
export function mazaEmbrague() {
  const d = new Moto(); d.redonda = true;
  d.engrane(P.aluminio, 30, 3.75, 6.35, 8.1, [0, 0], 0.75, { alto: 0.4 });
  d.torno(P.aluminio, [[0.75, 6.15], [5.1, 6.15], [5.1, 6.4], [0.75, 6.4]], [0, 0, 0], 'z');
  for (let i = 0; i < 4; i++) { const p = polar(2.45, i / 4 * Math.PI * 2 + Math.PI / 4); d.buje(P.aluminio, 0.55, 0.25, 8.1, 9.3, p); }
  return d;
}
export function discoFriccion() {
  const d = new Moto(); d.redonda = true;
  d.buje(P.aluminio, 5.2, 4, 0.08, 0.22);
  for (let i = 0; i < 24; i++) {
    const a = i / 24 * Math.PI * 2, s = new THREE.Shape();
    s.absarc(0, 0, 5.15, a, a + 0.215, false); s.absarc(0, 0, 4.1, a + 0.215, a, true); s.closePath();
    d.extr(P.corcho, s, 0, 0.3);
  }
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2 + 0.44; d.caja(P.aluminio, [0.6, 0.75, 0.24], [...polar(5.4, a), 0.15], [0, 0, a * 180 / Math.PI]); }
  return d;
}
export function discoAcero() {
  const d = new Moto(); d.redonda = true;
  const s = circulo(5.05), h = new THREE.Path();
  for (let i = 0; i < 60; i++) { const p = polar(i % 2 ? 3.95 : 3.7, -i / 60 * Math.PI * 2); if (i) h.lineTo(...p); else h.moveTo(...p); }
  h.closePath(); s.holes.push(h);
  for (let i = 0; i < 12; i++) s.holes.push(hueco(0.16, ...polar(4.5, i / 12 * Math.PI * 2)));
  return d.extr(P.acero, s, 0, 0.16, 0, 30);
}
export function platoPresion() {
  const d = new Moto(); d.redonda = true;
  const s = circulo(5.05);
  s.holes.push(hueco(0.9));
  for (let i = 0; i < 4; i++) s.holes.push(hueco(0.95, ...polar(2.45, i / 4 * Math.PI * 2 + Math.PI / 4)));
  d.extr(P.aluminio, s, 0, 0.4, 0.06, 30).buje(P.aluminio, 5.05, 4, -0.18, 0);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; d.caja(P.aluminio, [2, 0.25, 0.25], [...polar(3.8, a), 0.5], [0, 0, a * 180 / Math.PI]); }
  return d.rodamiento(1.1, 0.45, 0.35, 0.8);
}
export function resorteEmbrague() {
  const d = new Moto();
  d.resorte(P.verde, 0.68, 0, 1.6, 5, 0.12);
  return d.cil(P.zinc, 0.85, 0.12, [0, 1.62, 0], 'y', 20).perno([0, 1.68, 0], '+y', 0.36);
}
export function varillaEmpuje() { return new Moto().cil(P.aceroPulido, 0.3, 2.3, [0, 0, 9.6], 'z', 16).cil(P.aceroPulido, 0.62, 0.25, [0, 0, 9.3], 'z', 20); }
export function palancaEmbrague() {
  const d = new Moto(); // eje vertical con brazo para el cable
  d.cil(P.aceroPulido, 0.5, 8.4, [0, 4.6, 0], 'y', 20).caja(P.aceroPulido, [0.55, 1.1, 0.5], [0, 0.6, 0]);
  d.placa(P.zinc, conHuecos(contorno([[-0.8, -0.8], [0.9, -0.8], [0.5, 4.6], [-0.5, 4.6]], 0.6), hueco(0.3, 0, 3.9)), 8.6, 8.9);
  d.resorte(P.acero, 0.75, 7.2, 8.5, 3, 0.1);
  return d;
}

// ---------- Caja de cambios ----------
export function ejePrimario() {
  const d = new Moto();
  d.cil(P.aceroPulido, 0.78, 13.2, [0, 0, 2.7], 'z', 24);
  d.engrane(P.hierro, 17, 0.72, 4.2, 9.2, [0, 0], 0.2, { alto: 0.12 }).cil(P.aceroPulido, 0.5, 0.8, [0, 0, 9.5], 'z', 16);
  for (const [z, n] of [[2.05, 11], [0.7, 24], [-0.7, 21], [-2.1, 17]]) d.engrane(P.hierro, n, n * 0.1, z - 0.5, z + 0.5, [0, 0], 0.7);
  d.buje(P.acero, 1.5, 0.78, -0.12, 0.12); // ranura de la horquilla
  return d;
}
export function ejeSecundario() {
  const d = new Moto();
  d.cil(P.aceroPulido, 0.85, 7.6, [0, 0, -0.1], 'z', 24).engrane(P.aceroPulido, 14, 0.86, -7.3, -3.9, [0, 0], 0.2, { alto: 0.16 });
  return d.engrane(P.aceroPulido, 18, 0.95, -2.4, 2.4, [0, 0], 0.4, { alto: 0.14 });
}
export function engraneCaja(dientes, garras = 0) {
  const d = new Moto(); d.redonda = true;
  d.engrane(P.hierro, dientes, dientes * 0.1, -0.48, 0.48, [0, 0], 0.98, { aligerado: garras ? 0 : 5 });
  d.buje(P.acero, 1.45, 0.98, -0.6, 0.6);
  for (let i = 0; i < garras; i++) { const a = i / garras * Math.PI * 2; d.caja(P.aceroPulido, [0.55, 0.7, 1.35], [...polar(1.55, a), 0], [0, 0, a * 180 / Math.PI]); }
  return d;
}
export function tamborCambios() {
  const d = new Moto(); d.redonda = true;
  const perfil = [[0.4, -3], [1, -3], [1, -2.6], [2, -2.6]];
  for (const z of [-0.7, 0.9]) perfil.push([2, z - 0.35], [1.6, z - 0.35], [1.6, z + 0.35], [2, z + 0.35]);
  perfil.push([2, 2.6], [1, 2.6], [1, 4], [0.4, 4], [0.4, -3]);
  d.torno(P.hierro, perfil, [0, 0, 0], 'z', 40);
  return d;
}
export function segmentoCambios() {
  const d = new Moto(); d.redonda = true;
  const s = new THREE.Shape();
  for (let i = 0; i < 40; i++) { const a = i / 40 * Math.PI * 2, p = polar(1.75 + 0.28 * Math.cos(a * 5), a); if (i) s.lineTo(...p); else s.moveTo(...p); }
  s.closePath(); s.holes.push(hueco(0.25));
  d.extr(P.acero, s, -5, -4.4);
  for (let i = 0; i < 5; i++) d.cil(P.aceroPulido, 0.22, 0.9, [...polar(1.1, i / 5 * Math.PI * 2 + 0.6), -5.2], 'z', 12);
  return d.allen([0, 0, -5], '-z', 0.4);
}
export function horquillaCambio(destino, z) {
  const d = new Moto(); // gira sobre la barra guia (origen) y abraza un engrane
  const [dx, dy] = destino, a = Math.atan2(dy, dx), l = Math.hypot(dx, dy);
  d.buje(P.hierro, 0.85, 0.52, z - 0.8, z + 0.8);
  const s = new THREE.Shape(), [cx, cy] = [dx, dy], r = 1.9;
  s.absarc(cx, cy, r + 0.5, a + rad(85), a + rad(275), false); s.absarc(cx, cy, r, a + rad(275), a + rad(85), true); s.closePath();
  d.extr(P.hierro, s, z - 0.16, z + 0.16);
  const n = [-Math.sin(a), Math.cos(a)], q = (k, w) => [Math.cos(a) * k + n[0] * w, Math.sin(a) * k + n[1] * w];
  d.extr(P.hierro, contorno([q(0.7, 0.6), q(l - r - 0.2, 0.9), q(l - r - 0.2, -0.9), q(0.7, -0.6)], 0.2), z - 0.2, z + 0.2);
  return d.cil(P.aceroPulido, 0.28, 0.9, [1.1, -0.1, z], 'x', 12);
}
export function barraGuia() { return new Moto().cil(P.aceroPulido, 0.5, 6.4, [0, 0, 0], 'z', 20); }
export function estrellaTope() {
  const d = new Moto();
  d.extr(P.acero, conHuecos(contorno([[0, -0.9], [0.8, 0], [-1.6, 3.6], [-2.8, 3.2]], 0.5), hueco(0.35)), -4.9, -4.6);
  return d.cil(P.aceroPulido, 0.6, 0.5, [-2.1, 3.1, -4.75], 'z', 20).allen([0, 0, -4.9], '-z', 0.35);
}
export function ejeCambio() {
  const d = new Moto();
  d.cil(P.aceroPulido, 0.62, 12.6, [0, 0, -5.4], 'z', 20).engrane(P.aceroPulido, 20, 0.6, -11.9, -10.6, [0, 0], 0.2, { alto: 0.12 });
  d.extr(P.zinc, contorno([[0.6, -1], [0.9, 0.6], [-3, 3.6], [-4.6, 2.6], [-3.8, 1.6]], 0.6), -5.6, -5.25);
  return d.geo(P.acero, new THREE.TorusGeometry(0.95, 0.12, 8, 30, rad(300)), [0, 0, -5]);
}
export function pedalCambio() {
  const d = new Moto();
  d.buje(P.cuadro, 1.05, 0.6, -12.7, -11.1).allen([0.2, -1.05, -11.9], '-y', 0.32);
  d.tubo(P.cuadro, [[0.6, 0.1, -11.9], [4, 0, -12.6], [9, -0.4, -13], [13.2, 0.4, -13]], 0.5, 24, 10);
  d.cil(P.hule, 0.95, 3.6, [13.4, 0.5, -15], 'z', 20).cil(P.cuadro, 0.45, 4.6, [13.4, 0.5, -14.6], 'z', 12);
  for (let i = 0; i < 6; i++) d.aro(P.hule, 0.95, 0.1, [13.4, 0.5, -13.6 - i * 0.55], 'z', 20);
  return d;
}

// ---------- Arranque a pedal ----------
export function ejePatada() {
  const d = new Moto();
  d.cil(P.aceroPulido, 0.88, 13, [0, 0, 5.4], 'z', 24).engrane(P.aceroPulido, 24, 0.86, 9.9, 11.8, [0, 0], 0.2, { alto: 0.14 });
  return d.engrane(P.aceroPulido, 16, 1.02, 0.6, 1.6, [0, 0], 0.4, { alto: 0.2 });
}
export function engranePatada() { const d = new Moto(); d.redonda = true; return d.engrane(P.hierro, 25, 2.5, 1.6, 2.4, [0, 0], 0.92, { aligerado: 5 }); }
export function trinquete() {
  const d = new Moto(); d.redonda = true;
  const s = new THREE.Shape();
  for (let i = 0; i < 18; i++) { const a = -i / 18 * Math.PI * 2; for (const [r, k] of [[1.55, 0], [1.95, 0.1]]) { const p = polar(r, a - k); if (i || r > 1.6) s.lineTo(...p); else s.moveTo(...p); } }
  s.closePath(); s.holes.push(hueco(1.05));
  return d.extr(P.acero, s, 0.7, 1.3).buje(P.acero, 1.5, 1.05, 0.2, 0.7);
}
export function resortePatada() {
  const d = new Moto();
  return d.en([0, 0, 4.5], [90, 0, 0], (q) => q.resorte(P.oscuroMetal, 1.75, 0, 1.8, 5, 0.17)).cil(P.oscuroMetal, 0.17, 2, [2.4, 0.6, 4.6], 'x', 8);
}
export function guiaResorte() { const d = new Moto(); d.redonda = true; return d.torno(P.plastico, [[0.92, 4.5], [1.4, 4.5], [1.4, 6.2], [1.9, 6.2], [1.9, 6.45], [0.92, 6.45], [0.92, 4.5]], [0, 0, 0], 'z', 32); }
export function pedalArranque() {
  const d = new Moto();
  d.buje(P.cromo, 1.35, 0.85, 10, 12).perno([-0.9, -0.9, 11], '-x', 0.35);
  d.tubo(P.cromo, [[0, 1, 11.2], [-0.6, 5, 11.8], [-2.2, 10, 12.4], [-4.4, 15.4, 12.8]], 0.62, 24, 12);
  d.cil(P.cromo, 1, 1.9, [-4.5, 15.8, 12.8], 'y', 20);
  d.cil(P.cromo, 0.55, 6.4, [-4.5, 16.2, 15.6], 'z', 14).cil(P.hule, 1.05, 4.2, [-4.5, 16.2, 16.8], 'z', 20);
  for (let i = 0; i < 6; i++) d.aro(P.hule, 1.05, 0.1, [-4.5, 16.2, 15 + i * 0.7], 'z', 20);
  return d;
}

// ---------- Arranque electrico y magneto ----------
export function engraneLoco() { const d = new Moto(); d.redonda = true; return d.engrane(P.hierro, 27, 2.7, -6.2, -5.5, [0, 0], 0.5, { aligerado: 5 }); }
export function ejeLoco() { return new Moto().cil(P.aceroPulido, 0.48, 3, [0, 0, -5.4], 'z', 16); }
export function placaLoco() { const d = new Moto(); d.extr(P.zinc, conHuecos(contorno([[-1.8, -1], [1.8, -1], [1.8, 1], [-1.8, 1]], 0.8), hueco(0.5)), -6.6, -6.4); return d.allen([-1.2, 0, -6.6], '-z', 0.3).allen([1.2, 0, -6.6], '-z', 0.3); }
export function ruedaArranque() { const d = new Moto(); d.redonda = true; return d.engrane(P.hierro, 50, 5, -6.2, -5.5, [0, 0], 1.6, { aligerado: 6 }).buje(P.aceroPulido, 2.2, 1.6, -7, -5.5); }
export function jaulaAgujas() {
  const d = new Moto(); d.redonda = true;
  for (let i = 0; i < 20; i++) d.cil(P.cromo, 0.17, 1.3, [...polar(1.28, i / 20 * Math.PI * 2), -6.2], 'z', 8);
  return d.buje(P.oscuroMetal, 1.42, 1.1, -7, -6.8).buje(P.oscuroMetal, 1.42, 1.1, -5.6, -5.4);
}
export function embragueArranque() {
  const d = new Moto(); d.redonda = true;
  d.buje(P.hierro, 3.6, 2.3, -7.3, -6.35);
  for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2; d.cil(P.cromo, 0.5, 0.9, [...polar(2.55, a), -6.85], 'z', 16).allen([...polar(3.05, a + 0.9), -6.35], '+z', 0.32); }
  return d;
}
export function rotor() {
  const d = new Moto(); d.redonda = true;
  d.torno(P.hierro, [[5.6, -10.6], [5.6, -7.6], [5.4, -7.4], [0.95, -7.4]], [0, 0, 0], 'z', 64);
  d.torno(P.hierro, [[0.95, -7.9], [5.1, -7.9], [5.1, -10.6], [5.6, -10.6]], [0, 0, 0], 'z', 64);
  d.buje(P.hierro, 1.7, 0.9, -9.6, -7.9);
  for (let i = 0; i < 6; i++) { // imanes
    const a = i / 6 * Math.PI * 2, s = new THREE.Shape();
    s.absarc(0, 0, 5.1, a, a + 0.86, false); s.absarc(0, 0, 4.55, a + 0.86, a, true); s.closePath();
    d.extr(P.oscuroMetal, s, -10.4, -8.1);
  }
  d.caja(P.acero, [0.35, 2.4, 1], [5.65, 0, -9]); // marca que lee el sensor de encendido
  return d;
}
export function estator() {
  const d = new Moto(); d.redonda = true;
  d.buje(P.oscuroMetal, 2.4, 1.9, -10.3, -8.5);
  for (let i = 0; i < 8; i++) {
    const a = i / 8 * Math.PI * 2, g = a * 180 / Math.PI;
    d.caja(P.oscuroMetal, [2, 0.8, 1.5], [...polar(3.2, a), -9.4], [0, 0, g]);
    d.suave(i ? P.bobinado : P.blanco, [1.35, 1.5, 2.1], [...polar(3.15, a), -9.4], 0.35, [0, 0, g]);
    const s = new THREE.Shape(); s.absarc(0, 0, 4.4, a - 0.3, a + 0.3, false); s.absarc(0, 0, 4.1, a + 0.3, a - 0.3, true); s.closePath();
    d.extr(P.oscuroMetal, s, -10.1, -8.7);
  }
  d.tubo(P.hule, [[-2, 2.4, -10.5], [-3.6, 4.6, -10.9], [-5.5, 7, -10.9]], 0.32);
  d.suave(P.negro, [1.1, 2.6, 1.5], [6.4, 1.2, -9.2], 0.2); // sensor de pulsos
  return d;
}
export function motorArranque() {
  const d = new Moto(); // eje z, piñon hacia la izquierda
  d.cil(P.cuadro, 2.5, 6.6, [0, 0, 0.6], 'z', 32).cil(P.fundicionClara, 2.55, 1.2, [0, 0, -3.2], 'z', 32).tornoSuave(P.fundicionClara, [[2.5, 3.9], [2.5, 4.3], [2, 4.8], [0, 4.9]], [0, 0, 0], 'z', 32);
  d.cil(P.fundicionClara, 1.4, 1, [0, 0, -4.2], 'z', 24).aro(P.hule, 1.4, 0.12, [0, 0, -4.3], 'z').engrane(P.aceroPulido, 9, 0.62, -6.3, -4.7, [0, 0], 0.1, { alto: 0.3 });
  d.caja(P.fundicionClara, [6.4, 1.3, 0.8], [0, -1, -3.2]);
  for (const s of [-1, 1]) d.perno([s * 2.8, -1, -2.8], '+z', 0.38).cil(P.acero, 0.16, 7, [s * 2.45, 0.9, 0.6], 'z', 8);
  return d.cil(P.negro, 0.6, 0.8, [0, 2.7, 1.8], 'y', 14).cil(P.cobre, 0.24, 1.1, [0, 3.2, 1.8], 'y', 10).cil(P.zinc, 0.42, 0.3, [0, 3.3, 1.8], 'y', 6);
}

// ---------- Tapas laterales ----------
export function tapaLateral(pts, lado, z0, z1, material) {
  const d = new Moto();
  // Borde recto y frente abombado
  const capas = [[0, z0], [0, z0 + (z1 - z0) * 0.62], [0.35, z0 + (z1 - z0) * 0.82], [1.1, z0 + (z1 - z0) * 0.95], [2, z1]];
  const anillos = capas.map(([e, z]) => {
    return contorno(encoger(pts, e), 1.6).getSpacedPoints(96).slice(0, 96).map((p) => [p.x, p.y, lado * z]);
  });
  d.piel(material, anillos, { tapas: false });
  const f = contorno(encoger(pts, 2), 1.6);
  d.extr(material, f, lado > 0 ? z1 - 0.3 : -z1, lado > 0 ? z1 : -z1 + 0.3);
  const aro = conHuecos(contorno(pts, 1.6), new THREE.Path(contorno(encoger(pts, 0.6), 1.4).getPoints(10).reverse()));
  d.extr(material, aro, lado > 0 ? z0 : -z0 - 0.8, lado > 0 ? z0 + 0.8 : -z0);
  return d;
}
export const pernosTapa = (d, pts, cuales, z, lado, material = P.plata) => { const q = encoger(pts, 0.55); for (const i of cuales) d.cil(material, 0.7, 1.4, [...q[i], lado * (z - 0.6)], 'z', 14).allen([...q[i], lado * z], lado > 0 ? '+z' : '-z', 0.36); };
const letrero = (clave, t, ancho, alto) => impreso(`moto-${clave}`, 512, Math.round(512 * alto / ancho), (c, w, h) => {
  c.fillStyle = '#23262a'; c.fillRect(0, 0, w, h); texto(c, t, w / 2, h / 2, h * 0.62, '#d9dde0', { alinear: 'center', peso: 700 });
}, { metalness: 0.4, roughness: 0.4 });

export function tapaMagneto() {
  const d = tapaLateral(TAPA_IZQ, -1, 4.35, 11.6, P.plata);
  pernosTapa(d, TAPA_IZQ, [0, 1, 2, 3, 5, 8, 9, 12], 9, -1);
  d.cil(P.fundicion, 3.4, 0.25, [0, -0.6, -11.7], 'z', 40).cil(P.plata, 1.2, 0.3, [0, -0.6, -11.8], 'z', 6);
  return d.lamina(letrero('yamaha', 'YAMAHA', 5, 0.95), 5, 0.95, [0, 1.4, -11.84], '-z');
}
export function tapaCadena() {
  const pts = [[-7.2, -1], [-7, -5.6], [-10, -7.4], [-15.6, -6], [-17.6, -1], [-16.6, 3.2], [-13, 5], [-10, 4]];
  const d = tapaLateral(pts, -1, 4.6, 9.4, P.plata);
  pernosTapa(d, pts, [1, 6], 8, -1);
  return d;
}
export function tapaEmbrague() {
  const d = tapaLateral(TAPA_DER, 1, 4.3, 10.3, P.plata);
  pernosTapa(d, TAPA_DER, [0, 1, 2, 3, 5, 6, 8, 10, 13], 8.4, 1);
  d.buje(P.plata, 1.7, 1, 9.6, 10.5, PATADA).cil(P.fundicion, 5, 0.22, [PRIMARIO[0], PRIMARIO[1] - 0.4, 10.35], 'z', 48);
  d.lamina(letrero('bluecore', 'BLUE CORE', 6, 1), 6, 1, [PRIMARIO[0], PRIMARIO[1] - 0.4, 10.48], '+z');
  d.caja(P.plata, [2.6, 1.2, 1.4], [-4.6, 8.3, 7]); // sujetador del cable del embrague
  return d;
}
export function juntaTapa(lado) {
  const pts = lado < 0 ? TAPA_IZQ : TAPA_DER, z = lado < 0 ? -4.34 : 4.22;
  return new Moto().extr(P.junta, conHuecos(contorno(pts, 1.6), new THREE.Path(contorno(encoger(pts, 0.7), 1.4).getPoints(10).reverse())), z, z + 0.08);
}
export function reten(r, ri, g = 0.6) {
  const d = new Moto(); d.redonda = true;
  return d.buje(P.hule, r, ri + 0.12, 0, g).buje(P.oscuroMetal, r, r - 0.1, -0.02, g).aro(P.acero, ri + 0.18, 0.05, [0, 0, g], 'z', 30);
}
export function pinonSalida() { const d = new Moto(); d.redonda = true; return d.engrane(P.hierro, 14, 2.85, -6.95, -6.4, [0, 0], 0.95, { alto: 0.75, recto: false }); }
export function seguroPinon() { const d = new Moto(); return d.extr(P.zinc, conHuecos(contorno([[-1.9, -0.9], [1.9, -0.9], [1.9, 0.9], [-1.9, 0.9]], 0.7), hueco(0.9)), -7.25, -7.05).perno([1.4, 0, -7.25], '-z', 0.28).perno([-1.4, 0, -7.25], '-z', 0.28); }
export function interruptorNeutro() { return new Moto().cil(P.plastico, 1, 0.7, [0, 0, -4.7], 'z', 20).cil(P.cobre, 0.25, 0.8, [0, 0, -4.1], 'z', 10).tubo(P.azul, [[0.4, 0, -5.1], [2, 1.4, -5.3], [3, 4, -5.3]], 0.12); }

// ---------- Admision y escape ----------
export function multiple() {
  const d = new Moto();
  d.tubo(P.fundicionClara, [[-0.2, 18.2, 0], [-1.6, 18.8, 0], [-3, 19, 0], [-4.4, 19, 0]], 1.35, 20, 22);
  d.en([0.05, 18.1, 0], [0, 0, -20], (q) => { q.suave(P.fundicionClara, [0.7, 2.8, 5.8], [-0.4, 0, 0], 0.2); for (const s of [-1, 1]) q.allen([-0.75, 0, s * 2.3], '-x', 0.36); });
  return d.suave(P.fundicionClara, [0.7, 3, 5.6], [-4.6, 19, 0], 0.2);
}
export function carburador() {
  const d = new Moto(); // eje de paso de aire en x
  d.torno(P.aluminio, [[0.9, -3.6], [2.1, -3.6], [2.1, -2.6], [1.7, -2.4], [1.7, 2.6], [0.9, 2.6]], [0, 0, 0], 'x', 32);
  d.suave(P.aluminio, [0.7, 3, 5.6], [2.9, 0, 0], 0.2);
  for (const s of [-1, 1]) d.perno([2.5, 0, s * 2.3], '-x', 0.38);
  d.cil(P.aluminio, 1.75, 4.6, [0, 2, 0], 'y', 32).cil(P.negro, 2, 1.1, [0, 4.7, 0], 'y', 28);
  for (let i = 0; i < 18; i++) d.cil(P.negro, 0.14, 1.1, [Math.cos(i / 9 * Math.PI) * 2, 4.7, Math.sin(i / 9 * Math.PI) * 2], 'y', 6);
  d.cil(P.negro, 0.5, 1.2, [0, 5.8, 0], 'y', 12).cil(P.zinc, 0.32, 1.4, [0, 6.8, 0], 'y', 10);
  // Cuba del flotador, con tornillos y drenaje
  d.suave(P.aluminio, [5, 0.5, 4.6], [-0.2, -1.9, 0], 0.2).suave(P.fundicionClara, [4.6, 2.6, 4.2], [-0.2, -3.3, 0], 0.6).cil(P.zinc, 0.75, 0.6, [-0.2, -4.8, 0], 'y', 6);
  for (const [x, z] of [[-2.2, 1.8], [1.8, 1.8], [-2.2, -1.8]]) d.cil(P.zinc, 0.28, 0.4, [x, -2.3, z], 'y', 10);
  d.cil(P.cobre, 0.35, 1.2, [0.6, 0.6, 2.2], 'z', 10).cil(P.zinc, 0.3, 1, [-1.4, -0.5, 2.2], 'z', 10);
  d.cil(P.cobre, 0.35, 1.8, [-1, -0.8, -2.8], 'z', 12);            // entrada de gasolina
  d.cil(P.aluminio, 0.7, 1.4, [-2, 1.6, -2], 'z', 16).extr(P.negro, contorno([[-2.4, 1.2], [-1.6, 1.2], [-1.2, 5], [-2, 5]], 0.3), -3, -2.7); // ahogador
  return d.tubo(P.hule, [[-1.2, -4.4, 1], [-1.2, -8, 1.2], [-0.6, -13, 1.6]], 0.28);
}
export function filtroCaja() {
  const d = new Moto();
  d.suave(P.plastico, [12, 13, 7.6], [0, 0, 0], 1.6).suave(P.plastico, [11, 1.4, 7], [0.2, -6.8, 0], 0.5);
  for (const y of [-3, 0, 3]) d.suave(P.plastico, [10, 0.35, 7.9], [0, y, 0], 0.15);
  d.cil(P.plastico, 0.6, 3, [-2, -8.4, 0], 'y', 14).cil(P.hule, 0.75, 2, [-2, -9.8, 0], 'y', 14);
  return d.cil(P.plastico, 2.3, 1.4, [6.4, 1, -3], 'x', 28);
}
export function filtroTapa() {
  const d = new Moto();
  d.suave(P.plastico, [11.6, 12.6, 1.2], [0, 0, 4.4], 0.5).suave(P.plastico, [8, 8.6, 0.8], [0, 0, 5.1], 0.4);
  for (const [x, y] of [[-5, -5.4], [5, -5.4], [-5, 5.4], [5, 5.4]]) d.cil(P.zinc, 0.45, 0.3, [x, y, 5.1], 'z', 14);
  return d;
}
export function filtroElemento() {
  const d = new Moto();
  d.suave(P.plastico, [9.6, 10.4, 0.6], [0, 0, 0.6], 0.2).suave(P.plastico, [9.6, 10.4, 0.6], [0, 0, 2.4], 0.2);
  for (let i = 0; i < 22; i++) d.caja(P.beige, [0.12, 9.6, 1.7], [-4.4 + i * 0.42, 0, 1.5], [0, i % 2 ? 16 : -16, 0]);
  return d;
}
export function filtroUnion() {
  const d = new Moto();
  d.tornoSuave(P.hule, [[2.35, 0], [2.6, 0.4], [2.5, 1], [2.7, 1.5], [2.3, 2], [2.5, 2.6], [2.35, 3.4], [2.2, 5], [2.3, 7.4], [2.2, 10]], [0, 0, 0], 'x', 36);
  return d.aro(P.zinc, 2.45, 0.14, [9.2, 0, 0], 'x').perno([9.2, 2.7, 0], '+z', 0.3);
}
