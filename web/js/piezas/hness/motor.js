// Motor de la H'ness CB350: 348.36 cc, un cilindro vertical, SOHC de 2 valvulas, aire.
// Origen en el centro del cigueñal. Lado izquierdo (z negativo): cadena de distribucion,
// arranque y generador. Lado derecho: contrapeso trasero, embrague, bomba y filtro.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, encoger, polar, correa, rad, anillo } from './../moto/forma.js';
import { tapaLateral, valvula, selloValvula, asientoResorte, resorteValvula, platillo, cuna } from './../moto/motor.js';
import { Moto, H, EJES, lados } from './medidas.js';
import { escribirHonda } from './rotulos.js';

const { primario: PRIM, secundario: SEC, balanceador: BAL, tambor: TAMBOR, barra: BARRA, cambio: CAMBIO, bomba: BOMBA, filtro: FILTRO, marcha: MARCHA } = EJES;
const redonda = () => { const d = new Moto(); d.redonda = true; return d; };
const orden = (a, b) => [Math.min(a, b), Math.max(a, b)];
const rz = (w, h, r, cx = 0, cz = 0) => rect(w, h, r, cx, -cz);     // rectangulo visto desde arriba
const huecoRz = (w, h, r, cx = 0, cz = 0) => new THREE.Path(rz(w, h, r, cx, cz).getPoints(8).reverse());

// ---------- Carter ----------
const CARTER = [[7.2, 10.2], [9.8, 6.9], [11.9, 3.6], [11.9, -1.6], [9, -6.6], [4, -9.4], [-6, -9.9], [-16, -9.7], [-21.4, -7.8],
  [-22.8, -2.5], [-21, 3], [-15.5, 6.3], [-10.8, 6.6], [-9.6, 5.1], [-5.3, 5.1], [-5, 7.2], [-5, 10.2]];
// Contorno de las tapas (la pestaña con tornillos) y del cuerpo abombado que sale de ellas.
const TAPA_I = [[14.2, 3.2], [14.8, -1], [12.6, -6.2], [8.4, -9.6], [1, -10.4], [-6.6, -10], [-8.4, -5], [-8.7, 0], [-9.9, 4.4], [-10.4, 9.2],
  [-8, 11.6], [-4.4, 10.8], [3, 10.4], [9, 8.4]];
const TAPA_D = [[14.6, 3.2], [15.2, -1], [13.4, -6], [9, -9.6], [0, -10.4], [-14.4, -9.8], [-19.4, -6.2], [-21.6, 1.6], [-20.6, 7.4], [-17.6, 11.4],
  [-13, 13.2], [-8, 12.8], [-3.7, 11], [2, 9.8], [6.3, 8.9], [11.6, 6.6]];
const arco = (r, de, a, [x, y], n) => Array.from({ length: n + 1 }, (_, i) => polar(r, rad(de + (a - de) * i / n), x, y));
const CUERPO_I = [...arco(8.4, -60, -28, [0, 0], 3), [11.9, -1.6], [11.9, 4], ...arco(8.4, 40, 110, [0, 0], 6), [-5.6, 9.6], [-8.7, 8.2], [-8.4, 3.4], [-7.5, -1.4], [-6.8, -5.8], [-3, -8.2]];
const CUERPO_D = [...arco(8.9, 35, 290, PRIM, 22), [-1, -6.7], [8, -6.5], [12, -4.7], [13.3, -1], [12.4, 2.6], [8.6, 5], [0, 6.3]];
const TORNILLOS_I = [[13, 2.6], [13.1, -2.8], [10.4, -7], [5, -9.2], [-1, -9.4], [-5.6, -8.9], [-9.3, 8.4], [-6.8, 10.5], [0, 9.6], [6, 8.5], [11, 6.2]];
const TORNILLOS_D = [[-14, 12], [-7.7, 11.8], [-1.8, 9.5], [4.2, 8.5], [10.6, 6.2], [13.5, 2.5], [13.7, -2.8], [11, -7], [4.6, -9.1], [1.4, -9.4], [-8.2, -9.1], [-14.2, -8.8], [-18.5, -5.6], [-20.5, 2.2], [-18.9, 8.2]];
const PERNOS = [[10.6, 3.2], [10.7, -1.2], [8.2, -5.6], [3.4, -8.4], [-6, -8.9], [-15.6, -8.6], [-20.3, -6.8], [-21.6, -2.4], [-19.8, 2.2], [-14.8, 5.2]];
const ALOJAMIENTOS = { // radio del rodamiento a la izquierda y a la derecha
  cig: [[0, 0], 3.8, 4.25], prim: [PRIM, 2.1, 2.5], sec: [SEC, 3.1, 2.35], bal: [BAL, 2.35, 2.6], tam: [TAMBOR, 1, 2.1],
};
export function hCarter(lado) {
  const d = new Moto(), m = H.motorNegro;
  const dentro = encoger(CARTER, 0.6), a = CARTER[0], b = CARTER.at(-1), ia = dentro[0], ib = dentro.at(-1);
  const mez = (p, q, k) => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k];
  const z = (u, v) => orden(lado * u, lado * v);
  d.extr(m, contorno([mez(a, b, 0.12), ...CARTER, mez(b, a, 0.12), mez(ib, ia, 0.08), ...[...dentro].reverse(), mez(ia, ib, 0.08)], 0.9, true), ...z(0.02, 4.4));
  const huecos = Object.values(ALOJAMIENTOS).map(([c, i, r]) => hueco(lado < 0 ? i : r, ...c));
  huecos.push(hueco(0.75, ...CAMBIO));
  const pared = contorno(CARTER, 1); pared.holes.push(...huecos);
  d.extr(m, pared, ...z(4.4, 5.1));
  const cara = contorno(lado < 0 ? TAPA_I : TAPA_D, 1.6); cara.holes.push(...huecos.filter((h, i) => lado > 0 || i !== 2));
  d.extr(m, cara, ...z(5.0, 5.5));
  // Asiento de la tapa: sobresale del carter, como en la moto real
  const borde = lado < 0 ? TAPA_I : TAPA_D;
  d.extr(m, conHuecos(contorno(borde, 1.6), new THREE.Path(contorno(encoger(borde, 0.9), 1.3).getPoints(10).reverse())), ...z(3.6, 5.1), 0.12);
  if (lado < 0) d.buje(H.fundicionClara, 3.9, 3.1, -5.9, -4.4, SEC);
  // Refuerzos de los rodamientos; los del cigueñal entran hacia los contrapesos
  for (const [c, i, r] of Object.values(ALOJAMIENTOS)) { const q = lado < 0 ? i : r; d.buje(H.fundicionClara, q + 0.42, q, ...z(c[0] || c[1] ? 3.95 : 3.1, 5.42), c); }
  // Camara sellada del cigueñal: la separa de la caja de cambios
  const arco = new THREE.Shape(); arco.absarc(0, 0, 7.1, rad(150), rad(268), false); arco.absarc(0, 0, 6.6, rad(268), rad(150), true); arco.closePath();
  d.extr(H.fundicion, arco, ...z(0.05, 4.4));
  for (const p of PERNOS) { d.cil(m, 0.8, 5.2, [...p, lado * 2.75], 'z', 16); if (lado < 0) d.perno([...p, -5.5], '-z', 0.42); }
  // Orejas que se atornillan al cuadro
  for (const [x, y] of [[13.2, 0.8], [11.2, -7.8], [-24, 0.6], [-22.4, -8.6]]) {
    d.extr(m, conHuecos(circulo(1.35, x, y), hueco(0.5, x, y)), ...z(0.3, 3.2)).caja(m, [2.6, 2, 2.9], [x - Math.sign(x) * 1.7, y, lado * 1.75]);
  }
  for (const x of [-3.9, 5.9]) d.cil(m, 0.85, 3, [x, 8.6, lado * 4.6], 'y', 16);
  return d;
}
export function hTapaAceite() { const d = redonda(); return d.buje(H.zinc, 1.85, 0.3, -5.9, -5.6).cil(H.zinc, 1.2, 0.3, [0, 0, -6], 'z', 24); }
export function hValvulaLamina() { return new Moto().suave(H.aluminio, [4, 0.7, 2.6], [0, 0, 0], 0.2).suave(H.acero, [3.2, 0.1, 1.8], [0, -0.42, 0], 0.04).allen([-1.7, 0.35, 0.9], '+y', 0.22).allen([1.7, 0.35, -0.9], '+y', 0.22); }
export function hSurtidor() { return new Moto().tubo(H.acero, [[0, 0, 0], [0.6, 0.8, 0], [0.8, 2, 0.4]], 0.28, 14, 10).suave(H.acero, [1.8, 0.3, 1.1], [0, 0, 0], 0.1).cil(H.laton, 0.2, 0.5, [0.84, 2.2, 0.45], 'y', 12); }
export function hTapon() { return new Moto().cil(H.zinc, 1.3, 0.25, [0, -0.13, 0], 'y', 24).cil(H.zinc, 0.95, 0.9, [0, -0.7, 0], 'y', 6).cil(H.acero, 0.6, 1.2, [0, 0.55, 0], 'y', 20); }
export function hSensorCiguenal() { return new Moto().cil(H.negro, 0.85, 2.4, [0, 0, 0], 'x', 20).cil(H.acero, 0.5, 0.4, [-1.3, 0, 0], 'x', 14).suave(H.negro, [1, 1, 3], [0.7, 0, -1], 0.2).suave(H.negro, [1.6, 1.4, 1.6], [2, 0, 0], 0.2); }
export function hContactoCambios() { const d = redonda(); d.cil(H.negro, 2.1, 0.7, [0, 0, 0], 'z', 32); for (let i = 0; i < 6; i++) d.cil(H.laton, 0.2, 0.12, [...polar(1.35, i * Math.PI / 3), 0.38], 'z', 10); return d.suave(H.negro, [1.4, 2, 0.9], [2.1, 0.6, -0.1], 0.2); }

// ---------- Cigueñal y piston ----------
const CODO = 4.525, PASADOR = CODO + 15;      // media carrera, y altura del pasador arriba
export function hCiguenal() {
  const d = new Moto();
  const alma = () => {
    const s = new THREE.Shape();
    s.absarc(0, 0, 6.2, rad(198), rad(-18), false); s.absarc(0, CODO, 2.25, rad(12), rad(168), false); s.closePath();
    return conHuecos(s, hueco(0.45, -3.4, -2.8), hueco(0.45, 3.4, -2.8));
  };
  d.extr(H.hierro, alma(), 1.05, 2.95, 0.16, 28).extr(H.hierro, alma(), -2.95, -1.05, 0.16, 28);
  lados((s) => d.torno(H.aceroPulido, s > 0 ? [[2.6, 2.95], [2.6, 3.08], [0, 3.08]] : [[0, -3.08], [2.6, -3.08], [2.6, -2.95]], [0, 0, 0], 'z', 32));
  d.cil(H.aceroPulido, 1.9, 5.7, [0, CODO, 0], 'z', 28);
  d.cil(H.aceroPulido, 2, 2.5, [0, 0, 4.2], 'z', 32).cil(H.aceroPulido, 1.6, 2, [0, 0, 6.2], 'z', 28).cil(H.aceroPulido, 1.1, 2.4, [0, 0, 8.1], 'z', 24).cil(H.aceroPulido, 0.8, 1.6, [0, 0, 10], 'z', 20);
  d.cil(H.aceroPulido, 1.6, 3.2, [0, 0, -4.6], 'z', 32).cil(H.aceroPulido, 1.3, 1.6, [0, 0, -6.7], 'z', 24).cil(H.aceroPulido, 1.55, 1.4, [0, 0, -8.1], 'z', 28);
  d.geo(H.aceroPulido, new THREE.CylinderGeometry(1.3, 0.95, 3.4, 28), [0, 0, -10.4], [90, 0, 0]);
  // Biela asimetrica
  const viga = (w0, w1) => contorno([[-w0, CODO + 1.6], [w0, CODO + 1.6], [w1 + 0.12, PASADOR - 1], [-w1 + 0.12, PASADOR - 1]], 0.3);
  d.extr(H.hierro, viga(1.5, 0.95), -0.3, 0.3);
  lados((s) => d.extr(H.hierro, contorno([[s * 1.5, CODO + 1.6], [s * 1.05, CODO + 1.6], [s * 0.6 + 0.12, PASADOR - 1], [s * 0.95 + 0.12, PASADOR - 1]], 0.1), -0.62, 0.62));
  return d.buje(H.hierro, 2.75, 1.95, -0.9, 0.9, [0, CODO]).buje(H.hierro, 1.35, 0.86, -0.95, 0.95, [0, PASADOR]);
}
export function hPiston() {
  const d = redonda(), r = 3.46;                // origen en el centro del pasador
  d.torno(H.aluminio, [[2.95, -2.3], [r, -2.3], [r, 1.5], [3.2, 1.5], [3.2, 1.8], [r, 1.8], [r, 2.05], [3.2, 2.05], [3.2, 2.17], [r, 2.17], [r, 2.45], [3.2, 2.45], [3.2, 2.57], [r, 2.57], [r, 3.2], [3.34, 3.32], [0, 3.32]], [0, 0, 0], 'y', 64);
  d.torno(H.aluminio, [[2.95, -2.3], [2.95, 2.4], [0, 2.6]], [0, 0, 0], 'y', 48);
  lados((s) => { d.buje(H.aluminio, 1.35, 0.86, ...orden(s * 1.25, s * 3.3)); d.cil(H.fundicion, 1.25, 0.05, [s * 1.5, 3.33, 0], 'y', 28); });
  return d;
}
export function hPasador() { return new Moto().buje(H.aceroPulido, 0.85, 0.5, -2.75, 2.75); }
export function hAnillos() {
  const d = redonda();
  for (const [y, h, m] of [[2.45, 0.12, H.cromo], [2.05, 0.12, H.oscuroMetal], [1.5, 0.28, H.acero]]) {
    const s = new THREE.Shape(); s.absarc(0, 0, 3.52, rad(2), rad(358), false); s.absarc(0, 0, 3.22, rad(358), rad(2), true); s.closePath();
    d.placa(m, s, y, y + h, 0, 48);
  }
  return d;
}

// Rueda dentada con cubo, sobre el eje z. m: modulo en milimetros.
const rueda = (n, m) => n * m / 20;
export function hEngrane(n, m, z0, z1, ri, aligerado = 0) {
  const d = redonda(), r = rueda(n, m);
  d.engrane(H.hierro, n, r, z0, z1, [0, 0], ri, { aligerado, alto: m * 0.19 });
  return d.buje(H.aceroPulido, Math.min(ri + 0.55, r * 0.8), ri, z0 - 0.08, z1 + 0.08);
}
// Contrapesos: media luna que gira en sentido contrario al cigueñal.
export function hPesoDelantero() {
  const d = new Moto(), s = new THREE.Shape();
  s.absarc(0, 0, 4.2, rad(-105), rad(75), false); s.absarc(0, 0, 1.6, rad(75), rad(-105), true); s.closePath();
  return d.extr(H.hierro, s, -7.3, -5.95, 0.1, 30).buje(H.hierro, 1.7, 0.72, -7.4, -5.85);
}
export function hEjeBalanceador() {
  const d = new Moto();
  d.cil(H.aceroPulido, 1, 10.6, [0, 0, 0], 'z', 24).cil(H.aceroPulido, 0.85, 3, [0, 0, -5.9], 'z', 20).cil(H.aceroPulido, 0.7, 4.4, [0, 0, 7.3], 'z', 20);
  const s = new THREE.Shape(); s.absarc(0, 0, 1.75, rad(-100), rad(70), false); s.closePath();
  return d.extr(H.hierro, s, -3.4, 3.4);
}
export function hContrapesoTrasero() {
  const d = redonda(), r = rueda(58, 1.96);
  d.engrane(H.hierro, 58, r, 5.65, 6.35, [0, 0], 1.65, { alto: 0.34 });
  const s = new THREE.Shape(); s.absarc(0, 0, r - 0.7, rad(100), rad(260), false); s.absarc(0, 0, 2.2, rad(260), rad(100), true); s.closePath();
  return d.extr(H.oscuroMetal, s, 6.35, 6.95).buje(H.aceroPulido, 2.2, 1.65, 5.6, 6.95);
}
export function hAgujas(ri, r, largo) { // rodamiento de agujas centrado en z = 0
  const d = redonda(), n = Math.round(ri * 14);
  for (let i = 0; i < n; i++) d.cil(H.cromo, 0.13, largo * 0.8, [...polar((ri + r) / 2, i / n * Math.PI * 2), 0], 'z', 8);
  lados((s) => d.buje(H.oscuroMetal, r, ri, ...orden(s * largo * 0.38, s * largo / 2)));
  return d.buje(H.oscuroMetal, (ri + r) / 2 + 0.05, (ri + r) / 2 - 0.05, -largo / 2, largo / 2);
}
export function hTuerca(r, ri, g) { const d = new Moto(); return d.extr(H.zinc, conHuecos(contorno(Array.from({ length: 6 }, (_, i) => polar(r, i * Math.PI / 3)), 0.12), hueco(ri)), 0, g); }
export function hChaveta(l = 2.5) { const s = new THREE.Shape(); s.absarc(0, 0, l / 2, Math.PI, 0, false); s.closePath(); return new Moto().extr(H.aceroPulido, s, -0.2, 0.2); }

// ---------- Cilindro y culata ----------
const TUNEL = () => huecoRz(8.4, 2.1, 0.8, 0, -6.5);
const ESPARRAGOS = [[-4.9, 4.7], [4.9, 4.7], [-4.9, -4.4], [4.9, -4.4]];   // x, z
const agujeros = () => ESPARRAGOS.map(([x, z]) => hueco(0.6, x, -z));
// Contorno de una aleta vista desde arriba. muesca: ancho del corte al centro de los costados.
const contornoAleta = (w, h, cx, cz, muesca = 0) => {
  const x0 = cx - w / 2, x1 = cx + w / 2, z0 = cz - h / 2, z1 = cz + h / 2, m = muesca / 2, f = 1.9;
  const der = m ? [[cx + m, -z1], [cx + m, -z1 + f], [cx - m, -z1 + f], [cx - m, -z1]] : [];
  const izq = m ? [[cx - m, -z0], [cx - m, -z0 - f], [cx + m, -z0 - f], [cx + m, -z0]] : [];
  return [[x1, -z1], ...der, [x0, -z1], [x0, -z0], ...izq, [x1, -z0]].reverse();
};
// Aletas de la culata: el canto maquinado queda brillante y sobresale un poco.
const aletaCulata = (d, y, w, h, cx, muesca, ...huecos) => {
  const pts = contornoAleta(w, h, cx, -1, muesca), r = muesca ? 0.7 : 2.2, dentro = encoger(pts, 0.32);
  d.placa(H.motorNegro, conHuecos(contorno(encoger(pts, 0.12), r), ...huecos), y, y + 0.56, 0.08, 8);
  d.placa(H.filo, conHuecos(contorno(pts, r), new THREE.Path(contorno(dentro, r * 0.9).getPoints(8).reverse())), y + 0.1, y + 0.46, 0.07, 8);
};
const FUERA_CULATA = 0.8;                       // la culata queda corrida hacia el escape
export function hCilindro() {
  const d = new Moto();
  d.placa(H.motorNegro, conHuecos(rz(13.4, 15.4, 1.4, 0, -1.1), hueco(3.9), TUNEL(), ...agujeros()), 10.3, 11.2);
  d.placa(H.motorNegro, conHuecos(rz(11.8, 14.2, 1.8, 0, -1.1), hueco(3.9), TUNEL(), ...agujeros()), 11.2, 23);
  // Las aletas crecen hacia arriba y tienen el canto redondo
  for (let i = 0; i < 9; i++) {
    const k = i / 8, f = conHuecos(rz(13.9 + 5 * k, 15.8 + 2.4 * k, 2.4, 0.5 * k, -1), hueco(3.9), TUNEL(), ...agujeros());
    d.placa(H.motorNegro, f, 11.85 + i * 1.24, 12.41 + i * 1.24, 0.22, 10);
  }
  // Nervios entre aletas y tapa de la cadena
  lados((s) => { for (const x of [-4.4, 4.4]) d.caja(H.motorNegro, [0.7, 11.4, 0.7], [x, 17.2, -1.1 + s * 7.2]); });
  d.buje(H.hierro, 3.95, 3.5, 8.3, 23, [0, 0], 'y');
  return d.perno([5.6, 11.2, -7.4], '+y', 0.42);
}
export function hCulata() {
  const d = new Moto(), m = H.motorNegro, cx = FUERA_CULATA;
  d.placa(m, conHuecos(rz(12.4, 14.8, 1.6, 0, -1.1), TUNEL(), hueco(1.55, -1.75, -1), hueco(1.25, 1.75, 1), ...agujeros()), 23.1, 26.2);
  for (let i = 0; i < 6; i++) aletaCulata(d, 23.3 + i * 1.3, 20.6 - Math.max(0, i - 3) * 0.3, 18.6, cx, i > 2 ? 6.8 : 0, huecoRz(11, 13, 1, 0, -1.1));
  d.placa(m, conHuecos(rz(12.6, 15, 1.7, 0, -1.1), huecoRz(11.2, 13.6, 1.2, 0, -1.1)), 26.2, 31);
  d.placa(m, conHuecos(rz(18.4, 16.8, 2.4, cx, -1.1), huecoRz(11.2, 13.6, 1.2, 0, -1.1)), 30.4, 31, 0.1);
  // Puertos de admision y de escape, que asoman entre las aletas
  d.torno(m, [[1.5, 0], [2.6, 0], [2.6, 3.2], [1.5, 3.2], [1.5, 0]], [-9.3, 27.2, 0], 'x', 28).suave(m, [0.9, 5, 7.4], [-8.6, 27.2, 0], 0.3);
  d.torno(m, [[1.6, 0], [3, 0], [3, 5], [1.6, 5], [1.6, 0]], [6, 26.4, 0], 'x', 28);
  lados((s) => d.cil(H.zinc, 0.38, 2.4, [12.2, 26.4, s * 2.9], 'x', 12).cil(m, 0.85, 5, [8.6, 26.4, s * 2.9], 'x', 14));
  d.en([0, 24.4, 3.7], [46, 0, 0], (q) => q.buje(m, 1.7, 0.75, 0.4, 3.6, [0, 0], 'y'));     // asiento de la bujia
  for (const [x, z] of ESPARRAGOS) d.cil(H.zinc, 1, 0.2, [x, 26.3, z], 'y', 20).cil(H.zinc, 0.85, 0.9, [x, 26.85, z], 'y', 6);
  return d;
}
const domo = (d, m, capas, cx = 0, cz = -1.1) => d.piel(m, capas.map(([y, w, h, e = 5]) => anillo(0, 0, h, w / 2, w / 2, e, 44).map(([, v, u]) => [v + cx, y, u + cz])).reverse(), { tapas: true });
export function hTapaCulata() {
  const d = new Moto(), m = H.tapaNegra, cx = FUERA_CULATA;
  d.placa(m, conHuecos(rz(18.8, 17.2, 2.6, cx, -1.1), huecoRz(11.2, 13.6, 1.2, 0, -1.1)), 31.1, 31.9, 0.12);
  d.placa(m, conHuecos(rz(18, 16.6, 2.6, cx, -1.1), huecoRz(11.2, 13.6, 1.2, 0, -1.1)), 31.9, 32.5, 0.12);
  domo(d, m, [[32.4, 17, 15.8, 4], [33.8, 16.5, 15.2, 4], [35, 15.6, 14.2, 4], [36.1, 13.6, 12.4, 3.6], [36.9, 10.4, 9.6, 3.2], [37.2, 5, 5, 3]], cx);
  // Panel central, separado por dos canales, que baja hasta el corte de las aletas
  lados((s) => {
    const z = -1.1 + s * 7.5;
    d.suave(m, [5, 5.2, 1.5], [cx, 33, z], 0.35).suave(m, [5.2, 3.6, 1.1], [cx, 29.8, -1.1 + s * 7.3], 0.25).suave(m, [4, 0.3, 0.3], [cx, 34.6, z + s * 0.72], 0.12);
    for (const q of [-1, 1]) d.suave(m, [0.55, 5.6, 1.7], [cx + q * 3.3, 33.2, z - s * 0.1], 0.2);
  });
  // Torres de los cuatro pernos, con goma y arandela plateada
  for (const x of [-6, 6]) for (const z of [4.6, -6.8]) {
    d.cil(m, 1.7, 3.4, [x + cx, 33.9, z], 'y', 26, 1.35).cil(m, 1.75, 0.35, [x + cx, 32.6, z], 'y', 26).cil(H.hule, 1.1, 0.3, [x + cx, 35.75, z], 'y', 24);
    d.cil(H.pulido, 1, 0.16, [x + cx, 35.98, z], 'y', 24).cil(H.pulido, 0.56, 0.5, [x + cx, 36.3, z], 'y', 6);
  }
  lados((s) => d.suave(m, [0.6, 0.7, 9.6], [cx + s * 3.3, 36.7, -1.1], 0.28));
  return d;
}
const JUNTAS = {
  base: () => conHuecos(rz(13.4, 15.4, 1.4, 0, -1.1), hueco(4.05), TUNEL(), ...agujeros()),
  culata: () => conHuecos(rz(12.2, 14.6, 1.6, 0, -1.1), hueco(3.55), TUNEL(), ...agujeros()),
  tapa: () => conHuecos(rz(18.4, 16.8, 2.4, FUERA_CULATA, -1.1), huecoRz(11.8, 14.2, 1.4, 0, -1.1)),
};
export function hJunta(cual, y) { return new Moto().placa(cual === 'culata' ? H.acero : cual === 'tapa' ? H.hule : H.junta, JUNTAS[cual](), y, y + 0.1); }
export function hEsparrago(l) {
  const d = new Moto();
  d.cil(H.zinc, 0.42, l, [0, l / 2, 0], 'y', 14);
  for (let i = 0; i < 9; i++) d.aro(H.acero, 0.42, 0.05, [0, 0.2 + i * 0.2, 0], 'y', 12).aro(H.acero, 0.42, 0.05, [0, l - 0.2 - i * 0.2, 0], 'y', 12);
  return d;
}

// Valvulas: las mismas formas que en un motor chico, a escala.
const K = 1.42;
const aEscala = (d) => { const q = new Moto().unir(d, new THREE.Matrix4().makeScale(K, K, K)); q.redonda = d.redonda; return q; };
export const hValvula = (r) => aEscala(valvula(r / K));
export const hSelloValvula = () => aEscala(selloValvula());
export const hAsientoResorte = () => aEscala(asientoResorte());
export const hResorteValvula = () => aEscala(resorteValvula());
export const hPlatillo = () => aEscala(platillo());
export const hCuna = (s) => aEscala(cuna(s));
export function hGuiaValvula() { const d = redonda(); return d.buje(H.laton, 0.62, 0.37, 1.2, 3.2, [0, 0], 'y').aro(H.acero, 0.62, 0.08, [0, 2.6, 0]); }

const LEVA_Y = 31.6;
export function hSoporteLevas() { // sostiene el arbol de levas y los ejes de los balancines
  const d = new Moto();
  for (const [z, r] of [[3.9, 1.35], [-3.9, 1.7]]) {
    d.extr(H.aluminio, conHuecos(contorno([[-5.4, 27.4], [5.4, 27.4], [5, 30.4], [3.9, 34.9], [1.6, 34.8], [-1.6, 34.8], [-3.9, 34.9], [-5, 30.4]], 1), hueco(r, 0, LEVA_Y), hueco(0.66, 2.75, 33.8), hueco(0.66, -2.75, 33.8)), z - 0.6, z + 0.6, 0.08);
  }
  lados((s) => d.suave(H.aluminio, [0.9, 1.4, 6.8], [s * 5, 28.1, 0], 0.2));
  return d;
}
export function hArbolLevas() {
  const d = new Moto();
  const lobulo = (a) => { const s = new THREE.Shape(); s.absarc(0, 0, 1.3, a + rad(105), a + rad(255), false); const [x, y] = polar(0.68, a); s.absarc(x, y, 1.05, a - rad(72), a + rad(72), false); s.closePath(); return s; };
  d.cil(H.hierro, 0.85, 10.4, [0, 0, -0.6], 'z', 28).extr(H.aceroPulido, lobulo(rad(-125)), 0.4, 1.6, 0.04).extr(H.aceroPulido, lobulo(rad(-55)), -1.6, -0.4, 0.04);
  d.cil(H.aceroPulido, 1.33, 1.2, [0, 0, 3.9], 'z', 28).rodamiento(1.7, 0.85, -4.45, -3.35).cil(H.hierro, 1.4, 0.5, [0, 0, -5.6], 'z', 24);
  return d;
}
export function hEngraneLevas() {
  const d = redonda();
  d.engrane(H.hierro, 34, 3.44, -6.8, -6.2, [0, 0], 0.9, { aligerado: 4, alto: 0.32 });
  return d.perno([1.15, 0, -6.8], '-z', 0.32).perno([-1.15, 0, -6.8], '-z', 0.32);
}
export function hCadenilla() { return new Moto().cadena(H.acero, correa([0, 0], 1.8, [1, LEVA_Y], 3.5), 112, -6.5, 0.5, 0.5, 0.19); }
export function hBalancin(s) { // s: lado de la valvula. Pivota en (s*2.75, 33.8)
  const d = new Moto(), z = s < 0 ? 1 : -1;
  d.buje(H.hierro, 1.08, 0.66, z - 0.95, z + 0.95, [s * 2.75, 33.8]);
  d.extr(H.hierro, contorno([[s * 2.7, 34.75], [s * 4.9, 33.9], [s * 5.9, 33.1], [s * 5.4, 32.2], [s * 4.4, 32.7], [s * 2.8, 32.9]], 0.4), z - 0.5, z + 0.5, 0.12);
  lados((q) => d.extr(H.hierro, contorno([[s * 2.6, 34.6], [s * 1, 34.4], [s * 0.35, 33.7], [s * 1, 33], [s * 2.6, 33]], 0.45), ...orden(z + q * 0.52, z + q * 0.8)));
  return d.cil(H.cromo, 0.62, 0.95, [s * 1.05, 33.65, z], 'z', 24).cil(H.aceroPulido, 0.28, 1.64, [s * 1.05, 33.65, z], 'z', 14);   // rodillo que sigue a la leva
}
export function hEjeBalancin(s) { return new Moto().cil(H.aceroPulido, 0.64, 9.6, [s * 2.75, 33.8, 0], 'z', 24).cil(H.oscuroMetal, 0.28, 0.1, [s * 2.75, 33.8, 4.82], 'z', 14); }
export function hAjustador(s) { return new Moto().en([s * 5.15, 32.5, s < 0 ? 1 : -1], [0, 0, -s * 22], (d) => d.cil(H.aceroPulido, 0.28, 2.3, [0, 0.5, 0], 'y', 14).cil(H.zinc, 0.55, 0.42, [0, 1.2, 0], 'y', 6)); }
const guia = (s) => (o) => [[0, 0], [0.4, 4], [0.7, 10], [0.6, 16], [0.2, 22.5]].map(([x, y]) => [1 * y / 26 + s * (2.15 + y * 0.055 + x * 0.35 + o), y + 5]);
export function hGuiaCadena(s) { // 1: guia fija delantera; -1: tensora trasera
  const d = new Moto(), l = guia(s), lado = s > 0 ? 1 : 1;
  d.extr(H.plastico, contorno([...l(0), ...l(0.5).reverse()], 0.4), -6.95, -6.05).extr(H.acero, contorno([...l(0.5), ...l(0.66).reverse()], 0.4), -6.85, -6.15 * lado);
  const [x, y] = s < 0 ? l(0.3)[0] : l(0.3)[4];
  return d.buje(H.acero, 0.7, 0.35, -7.1, -5.9, [x, y]);
}
export function hPlacaTensor() { return new Moto().extr(H.acero, conHuecos(contorno([[-1.4, -0.8], [1.4, -0.8], [1.4, 0.8], [-1.4, 0.8]], 0.6), hueco(0.35)), -7.4, -7.2).allen([0, 0, -7.4], '-z', 0.34); }
export function hTensor() {
  const d = new Moto();                    // detras del cilindro; empuja la guia tensora
  d.suave(H.fundicionClara, [0.8, 5.2, 2.6], [-7.2, 17.5, -6.5], 0.25).cil(H.fundicionClara, 1.05, 3, [-9, 17.5, -6.5], 'x', 24).cil(H.zinc, 0.7, 0.5, [-10.7, 17.5, -6.5], 'x', 6);
  d.cil(H.aceroPulido, 0.45, 3.2, [-5.4, 17.5, -6.5], 'x', 16);
  lados((s) => d.perno([-7.6, 17.5 + s * 1.95, -6.5], '-x', 0.36));
  return d;
}
export function hJuntaTensor() { return new Moto().geo(H.junta, new THREE.ExtrudeGeometry(conHuecos(rect(2.6, 5.2, 0.4), hueco(0.7)), { depth: 0.1, bevelEnabled: false }), [-6.8, 17.5, -6.5], [0, 90, 0]); }
export function hSensorTemp() { return new Moto().cil(H.laton, 0.7, 0.7, [0, 0, 0], 'y', 6).cil(H.laton, 0.4, 1.4, [0, -0.9, 0], 'y', 14).suave(H.negro, [1.3, 1.6, 1.3], [0, 1, 0], 0.25).tubo(H.verde, [[0, 1.8, 0], [0.4, 2.8, 0.2], [1.6, 3.4, 0.4]], 0.14); }

// ---------- Lado derecho: bomba, embrague y tapa ----------
export function hRotores() {
  const d = redonda();
  const lob = (n, r, a) => { const s = new THREE.Shape(); for (let i = 0; i <= 72; i++) { const t = i / 72 * Math.PI * 2, p = polar(r + a * Math.cos(n * t), t); if (i) s.lineTo(...p); else s.moveTo(...p); } return s; };
  const fuera = circulo(1.75); fuera.holes.push(new THREE.Path(lob(5, 1.12, 0.2).getPoints(4).reverse()));
  return d.extr(H.acero, fuera, 5.5, 6.3).extr(H.oscuroMetal, conHuecos(lob(4, 0.9, 0.2), hueco(0.4)), 5.5, 6.32);
}
export function hTapaBomba() { const d = new Moto(); d.extr(H.aluminio, conHuecos(contorno([[-2.4, -1.4], [2.4, -1.4], [2.6, 0.8], [0, 2.4], [-2.6, 0.8]], 1), hueco(0.72)), 6.34, 6.8, 0.08); for (const p of [[-1.95, -0.8], [1.95, -0.8], [0, 1.85]]) d.perno([...p, 6.8], '+z', 0.3); return d; }
export function hEjeBomba() { return new Moto().cil(H.aceroPulido, 0.4, 5.6, [0, 0, 7.4], 'z', 18).caja(H.aceroPulido, [0.3, 0.75, 0.6], [0, 0, 10.4]); }
export function hCampana() {
  const d = redonda(), r = rueda(88, 1.75);
  d.engrane(H.hierro, 88, r, 7.2, 8.4, [0, 0], 1.65, { alto: 0.32 });
  d.torno(H.fundicion, [[1.65, 8.4], [6.9, 8.4], [6.9, 8.8], [1.65, 8.8]], [0, 0, 0], 'z', 56);
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, s = new THREE.Shape(); s.absarc(0, 0, 6.95, a, a + 0.37, false); s.absarc(0, 0, 6.5, a + 0.37, a, true); s.closePath(); d.extr(H.fundicion, s, 8.8, 13); }
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + 0.3; d.cil(H.oscuroMetal, 0.9, 1.3, [...polar(4.6, a), 7.8], 'z', 18); }
  return d;
}
export function hCasquillo(r, ri, l) { const d = redonda(); return d.buje(H.aceroPulido, r, ri, 0, l); }
export function hMaza() {
  const d = redonda();
  d.engrane(H.aluminio, 36, 4.7, 9.2, 12.3, [0, 0], 1.1, { alto: 0.45 }).torno(H.aluminio, [[1.1, 9], [6.2, 9], [6.2, 9.3], [1.1, 9.3]], [0, 0, 0], 'z', 48);
  for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2 + 0.5; d.buje(H.aluminio, 0.75, 0.3, 12.3, 13.1, polar(3, a)).caja(H.aluminio, [1.4, 1.6, 0.5], [...polar(3, a + 1), 12.5], [0, 0, THREE.MathUtils.radToDeg(a)]); }  // rampas del antirrebote
  return d;
}
export function hDiscos() { // seis de friccion y cinco de acero, alternados
  const d = redonda();
  for (let k = 0; k < 6; k++) {
    const z = 9.45 + k * 0.5;
    d.buje(H.aluminio, 6.4, 4.95, z + 0.09, z + 0.21);
    for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2, s = new THREE.Shape(); s.absarc(0, 0, 6.35, a, a + 0.215, false); s.absarc(0, 0, 5.1, a + 0.215, a, true); s.closePath(); d.extr(H.corcho, s, z, z + 0.3, 0, 4); }
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2 + 0.44; d.caja(H.aluminio, [0.6, 0.85, 0.26], [...polar(6.65, a), z + 0.15], [0, 0, THREE.MathUtils.radToDeg(a)]); }
    if (k < 5) d.buje(H.acero, 6.25, 4.75, z + 0.32, z + 0.48);
  }
  return d;
}
export function hPlatoPresion() {
  const d = redonda(), s = circulo(6.3);
  s.holes.push(hueco(1.2)); for (let i = 0; i < 3; i++) s.holes.push(hueco(1.3, ...polar(3, i / 3 * Math.PI * 2 + 0.5)));
  d.extr(H.aluminio, s, 12.5, 12.95, 0.08, 36).buje(H.aluminio, 6.3, 5, 12.35, 12.5);
  for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2 + 0.15; d.caja(H.aluminio, [2.4, 0.28, 0.3], [...polar(4.9, a), 13.05], [0, 0, THREE.MathUtils.radToDeg(a)]); }
  return d;
}
export function hAroMuelle(r, ri, cono) { const d = redonda(); return d.torno(H.acero, [[ri, 0], [r, cono], [r, cono + 0.12], [ri, 0.12], [ri, 0]], [0, 0, 0], 'z', 48); }
export function hResorteEmbrague() { return new Moto().en([0, 0, 0], [90, 0, 0], (d) => d.resorte(H.oscuroMetal, 0.95, 0, 2.2, 5, 0.17)); }
export function hAsientoMuelle() { const d = redonda(); return d.torno(H.zinc, [[0.35, 0], [1.2, 0], [1.2, 0.35], [1.08, 0.35], [1.08, 0.12], [0.35, 0.12], [0.35, 0]], [0, 0, 0], 'z', 28); }
export function hPlacaAjuste() { const d = new Moto(), s = circulo(1.6); for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2 + 0.5; d.extr(H.zinc, contorno([[0.4, -0.7], [3.6, -0.7], [3.6, 0.7], [0.4, 0.7]].map(([x, y]) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]), 0.5), 0, 0.22).perno([...polar(3, a), 0.22], '+z', 0.34); } return d.extr(H.zinc, conHuecos(s, hueco(0.6)), 0, 0.23); }
export function hPiezaUnion() { const d = redonda(); return d.torno(H.aceroPulido, [[0, 0], [0.9, 0], [0.9, 0.3], [0.55, 0.3], [0.55, 1], [0, 1]], [0, 0, 0], 'z', 24); }
export function hVarilla(l, r) { return new Moto().cil(H.aceroPulido, r, l, [0, 0, 0], 'z', 16); }
export function hLevaEmbrague() { // eje vertical con brazo para el cable
  const d = new Moto();
  d.cil(H.aceroPulido, 0.6, 13.2, [0, 7.5, 0], 'y', 20).caja(H.aceroPulido, [0.7, 1.2, 0.6], [0, 1.2, 0]);
  return d.placa(H.zinc, conHuecos(contorno([[-0.9, -0.9], [1, -0.9], [0.6, 5.2], [-0.6, 5.2]], 0.6), hueco(0.3, 0, 4.4)), 13.7, 14.05);
}
export function hResortePalanca() { return new Moto().resorte(H.acero, 0.85, 0, 1.6, 4, 0.12).cil(H.acero, 0.12, 2.2, [0.85, 1, 0.8], 'z', 8); }
export function hSoporteCable() { return new Moto().suave(H.zinc, [3, 0.35, 2.2], [0, 0, 0], 0.12).suave(H.zinc, [0.4, 2.2, 2], [1.4, 1, 0], 0.15).perno([-0.6, 0.18, 0], '+y', 0.34); }

// Rotulo HONDA plateado sobre fondo negro, con filo claro alrededor.
const rotuloTapa = () => impreso('hness-tapa', 1024, 256, (c, w, h) => { c.fillStyle = '#141517'; c.fillRect(0, 0, w, h); escribirHonda(c, w / 2, h / 2, w * 0.8, h * 0.54, '#e9ebec'); }, { metalness: 0.5, roughness: 0.3 });
// Tapa del motor: pestaña plana con tornillos plateados y un cuerpo abombado encima.
const PESTANA = 10.9, FRENTE = 14.2;
function tapaMotor(borde, cuerpo, tornillos, lado) {
  const d = new Moto(), m = H.tapaNegra;
  const capa = (pts, r, e, z) => contorno(e ? encoger(pts, e) : pts, r).getSpacedPoints(140).slice(0, 140).map((p) => [p.x, p.y, lado * z]);
  const cerrar = (pts, r, e, z) => d.extr(m, contorno(encoger(pts, e), r), ...orden(lado * (z - 0.3), lado * z));
  d.piel(m, [[0, 5.62], [0, 9.4], [0.12, 10.1], [0.4, 10.6], [0.9, PESTANA]].map(([e, z]) => capa(borde, 1.6, e, z)), { tapas: false });
  cerrar(borde, 1.6, 0.9, PESTANA);
  d.extr(m, conHuecos(contorno(borde, 1.6), new THREE.Path(contorno(encoger(borde, 0.6), 1.4).getPoints(10).reverse())), ...orden(lado * 5.62, lado * 6.4));
  d.piel(m, [[-0.5, PESTANA - 0.1], [-0.12, PESTANA + 0.3], [0, PESTANA + 0.9], [0.12, 12.6], [0.5, 13.4], [1.2, 13.95], [2.1, FRENTE]].map(([e, z]) => capa(cuerpo, 1.3, e, z)), { tapas: false });
  cerrar(cuerpo, 1.3, 2.1, FRENTE);
  for (const [x, y] of tornillos) d.cil(m, 1.12, 2.4, [x, y, lado * (PESTANA - 0.9)], 'z', 22).domo([x, y, lado * (PESTANA + 0.3)], lado);
  return d;
}
export function hTapaDerecha() {
  const d = tapaMotor(TAPA_D, CUERPO_D, TORNILLOS_D, 1), m = H.tapaNegra;
  d.buje(m, 8.1, 5.9, 14, 14.8, PRIM).cil(m, 3.5, 4.2, [...FILTRO, 12.2], 'z', 44);
  for (const a of [148, -35]) d.cil(m, 1.05, 4.2, [...polar(3.5, rad(a), ...FILTRO), 12.2], 'z', 20);
  for (let i = 0; i < 3; i++) d.cil(m, 0.8, 1, [...polar(5.7, rad(90 + i * 120), ...PRIM), 14.5], 'z', 16);
  d.cil(m, 1.15, 3.6, [PRIM[0], 11.6, 13.2], 'y', 24).suave(m, [2.2, 3, 3], [PRIM[0], 11.4, 11.6], 0.5);     // cuello de la leva del embrague
  return d.cil(m, 1.6, 4, [-1.6, -7.2, 12.3], 'z', 24);
}
export function hTapaIzquierda() {
  const d = tapaMotor(TAPA_I, CUERPO_I, TORNILLOS_I, -1), m = H.tapaNegra;
  d.buje(m, 7.8, 5.6, -14.8, -14);
  for (let i = 0; i < 3; i++) d.cil(m, 0.8, 1, [...polar(5.7, rad(90 + i * 120)), -14.5], 'z', 16);
  return d.cil(m, 1.9, 1, [0, 0, -14.2], 'z', 28).cil(m, 1.3, 2.4, [-6, 6.6, -13.3], 'z', 24);
}
export function hTapaPinon() {
  const d = new Moto().unir(tapaLateral([[-9.2, 3.6], [-8.9, -5], [-10.4, -8.4], [-17, -8.6], [-22.2, -6], [-23, -1], [-21, 3.4], [-15, 5.6]], -1, 6, 12.6, H.tapaNegra), new THREE.Matrix4());
  for (const [x, y] of [[-10.9, -6.9], [-14.8, 3.9], [-21, -4.4]]) d.cil(H.tapaNegra, 1.05, 5, [x, y, -9.2], 'z', 20).domo([x, y, -11.7], -1);
  return d.piel(H.tapaNegra, [[5.4, 12.5], [5.2, 12.9], [4.4, 13.1]].map(([r, z]) => Array.from({ length: 40 }, (_, i) => [...polar(r, i / 40 * Math.PI * 2, -15.8, -1.6), -z])), { tapas: true });
}
// Tapa redonda cromada, la que lleva el rotulo HONDA.
export function hTapaCromada(s) {
  const d = redonda(), p = [[7.3, 0], [7.4, 0.5], [7.25, 0.95], [6.8, 1.25], [6.65, 1.2], [6.5, 1.42], [5, 1.72], [2.6, 1.86], [0, 1.9]];
  d.tornoSuave(H.cromo, s > 0 ? p.map(([r, z]) => [r, z]) : p.map(([r, z]) => [r, -z]).reverse(), [0, 0, 0], 'z', 72);
  for (let i = 0; i < 3; i++) {
    const q = polar(5.7, rad(90 + i * 120)), z = (u, v) => orden(s * u, s * v);
    d.buje(H.cromo, 1.05, 0.72, ...z(1.4, 1.85), q).buje(H.negroMate, 0.72, 0.5, ...z(1.4, 1.62), q).cil(H.pulido, 0.52, 0.5, [...q, s * 1.62], 'z', 20).cil(H.negroMate, 0.26, 0.04, [...q, s * 1.89], 'z', 6);
  }
  return d;
}
export function hEmblemaTapa(s) {
  const d = new Moto();
  d.extr(H.cromo, rect(9.8, 2.6, 0.7), ...orden(0, s * 0.16), 0.05).extr(H.tapaNegra, rect(9.4, 2.2, 0.55), ...orden(s * 0.1, s * 0.22));
  return d.lamina(rotuloTapa(), 8.4, 2, [0, 0, s * 0.235], s > 0 ? '+z' : '-z');
}
export function hTaponGoma() { const d = redonda(); return d.buje(H.hule, 0.85, 0.42, 0, 0.5); }
export function hFiltroAceite() {
  const d = redonda();
  for (let i = 0; i < 40; i++) d.caja(H.beige, [0.95, 0.1, 3.4], [...polar(1.75, i / 40 * Math.PI * 2), 0], [0, 0, i * 9 + (i % 2 ? 14 : -14)]);
  lados((s) => d.buje(H.acero, 2.35, 0.7, ...orden(s * 1.7, s * 1.9)));
  return d.buje(H.acero, 1.15, 1.05, -1.7, 1.7);
}
export function hTapaFiltro() {
  const d = redonda();
  for (const a of [148, -35]) d.cil(H.tapaNegra, 1.05, 0.7, [...polar(3.5, rad(a)), 0.35], 'z', 20).domo([...polar(3.5, rad(a)), 0.7], 1);
  d.torno(H.tapaNegra, [[0, 0.8], [2.6, 0.8], [2.6, 1.15], [2.85, 1.25], [3.2, 1.1], [3.5, 0.6], [3.5, 0]].reverse(), [0, 0, 0], 'z', 48);
  return d.cil(H.negroMate, 2.55, 0.12, [0, 0, 0.86], 'z', 40);
}
export function hColador() { return new Moto().suave(H.plastico, [5.4, 0.5, 3.6], [0, 0, 0], 0.2).suave(H.acero, [4.8, 0.55, 3], [0, 0, 0], 0.1); }
export function hJuntaTapa(lado) {
  const pts = lado < 0 ? TAPA_I : TAPA_D;
  return new Moto().extr(H.junta, conHuecos(contorno(pts, 1.6), new THREE.Path(contorno(encoger(pts, 0.7), 1.4).getPoints(10).reverse())), ...orden(lado * 5.52, lado * 5.61));
}
export function hTaponRegistro(r) { const d = redonda(); return d.cil(H.cromo, r, 0.4, [0, 0, -0.2], 'z', 36).cil(H.oscuroMetal, r * 0.4, 0.1, [0, 0, -0.42], 'z', 6); }

// ---------- Caja de cambios ----------
const DIENTES = { primario: { 1: 14, 2: 19, 3: 27, 4: 30, 5: 30 }, secundario: { 1: 43, 2: 37, 3: 38, 4: 33, 5: 27 } };
const Z = { 1: 3.3, 4: 1.7, 3: 0.1, 5: -1.5, 2: -3.1 };
const radio = (eje, v) => 6.99 * DIENTES[eje][v] / (DIENTES.primario[v] + DIENTES.secundario[v]);
export function hEjePrimario() {
  const d = new Moto();
  d.cil(H.aceroPulido, 1.1, 9.6, [0, 0, 0.6], 'z', 28).cil(H.aceroPulido, 0.85, 1.6, [0, 0, -4.8], 'z', 24).cil(H.aceroPulido, 1.1, 4, [0, 0, 7.2], 'z', 28);
  d.engrane(H.hierro, 14, radio('primario', 1), Z[1] - 0.6, Z[1] + 0.6, [0, 0], 0.9, { alto: 0.34 }).engrane(H.aceroPulido, 22, 1.05, -3.8, 2.4, [0, 0], 0.4, { alto: 0.16 });
  return d.engrane(H.aceroPulido, 20, 1, 9, 12, [0, 0], 0.35, { alto: 0.16 }).cil(H.aceroPulido, 0.88, 1.2, [0, 0, 12.5], 'z', 20);
}
export function hEjeSecundario() {
  const d = new Moto();
  d.cil(H.aceroPulido, 1.4, 6.6, [0, 0, -0.9], 'z', 28).cil(H.aceroPulido, 1, 3, [0, 0, 3.8], 'z', 24).cil(H.aceroPulido, 1.25, 2.2, [0, 0, -5], 'z', 26);
  return d.engrane(H.aceroPulido, 26, 1.36, -4, 2.2, [0, 0], 0.4, { alto: 0.16 }).engrane(H.aceroPulido, 16, 1.18, -9.3, -6, [0, 0], 0.4, { alto: 0.18 });
}
export function hEngraneCaja(eje, v) { // los que se deslizan llevan ranura para la horquilla y garras
  const d = redonda(), r = radio(eje, v), z = Z[v], ri = eje === 'primario' ? 1.15 : v === 1 ? 1.16 : 1.46;
  const desliza = eje === 'primario' ? v === 3 : v === 4 || v === 5, n = DIENTES[eje][v];
  d.engrane(H.hierro, n, r, z - 0.6, z + (desliza ? 0.1 : 0.6), [0, 0], ri, { alto: 0.36, aligerado: !desliza && r > 3.8 ? 6 : 0 });
  if (desliza) d.torno(H.aceroPulido, [[ri, z + 0.1], [2.6, z + 0.1], [2.6, z + 0.2], [2.15, z + 0.2], [2.15, z + 0.48], [2.6, z + 0.48], [2.6, z + 0.6], [ri, z + 0.6]], [0, 0, 0], 'z', 40);
  if (desliza) for (let i = 0; i < 3; i++) d.caja(H.aceroPulido, [0.5, 0.7, 0.3], [...polar(ri + 0.55, i / 3 * Math.PI * 2), z - 0.7], [0, 0, i * 120]);
  return d;
}
export function hTambor() {
  const d = redonda(), p = [[0.3, -4.3], [0.95, -4.3], [0.95, -3.7], [2.1, -3.7]];
  for (const z of [-2.3, 0, 2.1]) p.push([2.1, z - 0.35], [1.65, z - 0.35], [1.65, z + 0.35], [2.1, z + 0.35]);
  p.push([2.1, 3.7], [1.25, 3.7], [1.25, 5.5], [0.3, 5.5], [0.3, -4.3]);
  return d.torno(H.hierro, p, [0, 0, 0], 'z', 44);
}
export function hHorquilla([dx, dy], z, r) {
  const d = new Moto(), a = Math.atan2(dy, dx), l = Math.hypot(dx, dy);
  d.buje(H.hierro, 0.95, 0.62, z - 0.85, z + 0.85);
  const s = new THREE.Shape(); s.absarc(dx, dy, r + 0.65, a + rad(88), a + rad(272), false); s.absarc(dx, dy, r, a + rad(272), a + rad(88), true); s.closePath();
  const n = [-Math.sin(a), Math.cos(a)], q = (k, w) => [Math.cos(a) * k + n[0] * w, Math.sin(a) * k + n[1] * w];
  d.extr(H.hierro, s, z - 0.12, z + 0.12).extr(H.hierro, contorno([q(0.8, 0.7), q(l - r - 0.3, 1.1), q(l - r - 0.3, -1.1), q(0.8, -0.7)], 0.2), z - 0.2, z + 0.2);
  return d.cil(H.aceroPulido, 0.3, 1.1, [1.3, 0.2, z], 'x', 14);
}
export function hEstrella() {
  const d = redonda(), s = new THREE.Shape();
  for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 2, p = polar(2 + 0.28 * Math.cos(a * 6), a); if (i) s.lineTo(...p); else s.moveTo(...p); }
  s.closePath(); s.holes.push(hueco(0.32)); d.extr(H.acero, s, 5.6, 6.2);
  for (let i = 0; i < 6; i++) d.cil(H.aceroPulido, 0.24, 0.7, [...polar(1.25, i / 3 * Math.PI + 0.5), 6.5], 'z', 12);
  return d;
}
export function hTope() { return new Moto().extr(H.acero, conHuecos(contorno([[-0.9, -0.9], [0.9, -0.9], [0.7, 3], [-0.7, 3]], 0.6), hueco(0.4)), 5.7, 5.95).cil(H.aceroPulido, 0.7, 0.6, [0, 2.5, 5.9], 'z', 22); }
export function hEjeCambio() {
  const d = new Moto();
  d.cil(H.aceroPulido, 0.7, 24.4, [0, 0, -5.6], 'z', 22).engrane(H.aceroPulido, 22, 0.68, -17.7, -16.2, [0, 0], 0.2, { alto: 0.12 });
  return d.extr(H.zinc, contorno([[0.9, -1], [0.7, 1], [-3.6, 4], [-5.2, 3], [-4.6, 1.7], [-1, -1]], 0.6), 6.35, 6.7);
}
export function hResorteRetorno() { return new Moto().en([0, 0, 0], [90, 0, 0], (d) => d.resorte(H.oscuroMetal, 1.05, 0, 0.9, 3, 0.15)).cil(H.oscuroMetal, 0.15, 2.2, [-1.6, 0.9, 0.1], 'x', 8).cil(H.oscuroMetal, 0.15, 2.2, [-1.6, -0.5, -0.8], 'x', 8); }
export function hPerno(l, r = 0.35) { return new Moto().cil(H.acero, r, l, [0, 0, 0], 'z', 14).perno([0, 0, l / 2], '+z', r * 1.35); }
export function hResorte(r, l, v, h) { return new Moto().en([0, 0, 0], [90, 0, 0], (d) => d.resorte(H.oscuroMetal, r, 0, l, v, h)); }
export function hPlacaRodamiento() { return new Moto().extr(H.zinc, conHuecos(contorno([[-1.6, -0.7], [1.6, -0.7], [1.6, 0.7], [-1.6, 0.7]], 0.5), hueco(0.3, -0.9), hueco(0.3, 0.9)), 0, 0.2).allen([-0.9, 0, 0.2], '+z', 0.3); }
export function hSeguro(r) { const d = new Moto(); return d.extr(H.acero, (() => { const s = new THREE.Shape(); s.absarc(0, 0, r + 0.28, rad(20), rad(340), false); s.absarc(0, 0, r, rad(340), rad(20), true); s.closePath(); return s; })(), 0, 0.12, 0, 24); }
export function hArandelaEstriada(r, ri) { const d = redonda(), h = new THREE.Path(); for (let i = 0; i < 40; i++) { const p = polar(i % 2 ? ri : ri + 0.14, -i / 40 * Math.PI * 2); if (i) h.lineTo(...p); else h.moveTo(...p); } h.closePath(); return d.extr(H.aceroPulido, conHuecos(circulo(r), h), 0, 0.14, 0, 28); }
export function hPinon() { const d = redonda(); d.engrane(H.hierro, 14, 3.567, -9.15, -8.6, [0, 0], 1.25, { alto: 0.85, recto: false }); return d.buje(H.hule, 2.4, 1.9, -9.3, -9.15); }
export function hPlacaPinon() { const s = conHuecos(contorno([[-2, -1], [2, -1], [2, 1], [-2, 1]], 0.8), hueco(1.2)); return new Moto().extr(H.zinc, s, -9.55, -9.35).perno([1.55, 0, -9.55], '-z', 0.3).perno([-1.55, 0, -9.55], '-z', 0.3); }

// ---------- Lado izquierdo: arranque y generador ----------
export function hEngraneDoble() { // 62 dientes hacia el motor de arranque y 15 hacia el cigueñal
  const d = redonda();
  return d.engrane(H.hierro, 62, 3.36, -9.5, -8.9, [0, 0], 0.52, { aligerado: 5, alto: 0.2 }).engrane(H.aceroPulido, 15, 1.125, -8.9, -7.6, [0, 0], 0.52, { alto: 0.28 });
}
export function hEmbragueArranque() {
  const d = redonda();
  d.buje(H.hierro, 3.55, 2.75, -9.8, -8.65).buje(H.hierro, 3.9, 2.75, -9.9, -9.6);
  for (let i = 0; i < 18; i++) d.cil(H.cromo, 0.22, 1, [...polar(2.5, i / 18 * Math.PI * 2), -9.2], 'z', 10);
  return d.buje(H.oscuroMetal, 2.62, 2.35, -8.78, -8.66);
}
export function hVolante() {
  const d = redonda(), m = H.oscuroMetal;
  d.torno(H.hierro, [[6.3, -13.6], [6.3, -10.2], [6, -9.95], [1.3, -9.95]], [0, 0, 0], 'z', 72).torno(H.hierro, [[1.3, -10.5], [5.8, -10.5], [5.8, -13.6], [6.3, -13.6]], [0, 0, 0], 'z', 72).buje(H.hierro, 2.2, 1.28, -12, -10.5);
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, s = new THREE.Shape(); s.absarc(0, 0, 5.8, a, a + 0.46, false); s.absarc(0, 0, 5.3, a + 0.46, a, true); s.closePath(); d.extr(m, s, -13.4, -10.7); }
  for (let i = 0; i < 6; i++) d.allen([...polar(3.4, i / 3 * Math.PI), -10.5], '-z', 0.45);
  for (let i = 0; i < 11; i++) d.caja(H.acero, [0.3, 0.9, 1], [...polar(6.4, i / 12 * Math.PI * 2), -11.4], [0, 0, i * 30]);   // dientes que lee el sensor
  return d;
}
export function hEstator() {
  const d = redonda();
  d.buje(H.oscuroMetal, 3.1, 2.45, -13.2, -11.2);
  for (let i = 0; i < 12; i++) {
    const a = i / 12 * Math.PI * 2, g = i * 30;
    d.caja(H.oscuroMetal, [2, 0.6, 1.7], [...polar(3.9, a), -12.2], [0, 0, g]).suave(H.bobinado, [1.4, 1.35, 2.2], [...polar(3.95, a), -12.2], 0.35, [0, 0, g]);
    const s = new THREE.Shape(); s.absarc(0, 0, 5.1, a - 0.21, a + 0.21, false); s.absarc(0, 0, 4.75, a + 0.21, a - 0.21, true); s.closePath(); d.extr(H.oscuroMetal, s, -13, -11.4);
  }
  for (let i = 0; i < 3; i++) d.allen([...polar(2.75, i / 3 * Math.PI * 2 + 0.3), -11.2], '+z', 0.3);
  return d.tubo(H.hule, [[-2.6, 3, -13.3], [-4.6, 6, -13.6], [-6.4, 9.4, -12.4], [-7.6, 11, -9]], 0.36);
}
export function hGrapa() { return new Moto().suave(H.zinc, [2.4, 0.9, 0.3], [0, 0, 0], 0.1).perno([-0.7, 0, 0.15], '+z', 0.3); }
export function hMotorArranque() {
  const d = new Moto();                    // origen en su eje; el piñon mira a la izquierda
  d.cil(H.cuadro, 2.55, 7, [0, 0, 1.6], 'z', 36).cil(H.fundicionClara, 2.6, 1.6, [0, 0, -2.8], 'z', 36).tornoSuave(H.fundicionClara, [[2.55, 5.1], [2.55, 5.6], [2, 6.1], [0, 6.2]], [0, 0, 0], 'z', 36);
  d.cil(H.fundicionClara, 1.5, 2.6, [0, 0, -4.9], 'z', 28).cil(H.aceroPulido, 0.45, 2.8, [0, 0, -7.4], 'z', 16).engrane(H.aceroPulido, 9, 0.5, -9.5, -8.8, [0, 0], 0.15, { alto: 0.2 });
  d.suave(H.fundicionClara, [7.4, 1.4, 0.9], [0, -0.6, -2.8], 0.3);
  lados((s) => d.perno([s * 3.2, -0.6, -2.3], '+z', 0.4).cil(H.acero, 0.17, 8.4, [s * 2.5, 1, 1.4], 'z', 8));
  return d.cil(H.cobre, 0.26, 1.2, [0, 2.9, 3.4], 'y', 12).cil(H.zinc, 0.45, 0.35, [0, 3.3, 3.4], 'y', 6);
}
export function hPorta() { const d = redonda(); d.buje(H.negro, 2.2, 0.7, -0.15, 0.15); for (let i = 0; i < 4; i++) d.suave(H.laton, [0.9, 0.9, 0.9], [...polar(1.45, i * Math.PI / 2 + 0.78), 0.55], 0.1, [0, 0, 45 + i * 90]); return d; }
export function hEscobilla() { return new Moto().suave(H.negroMate, [0.7, 0.65, 0.65], [0, 0, 0], 0.05).tubo(H.cobre, [[0.3, 0.2, 0], [0.8, 0.8, 0.2], [0.6, 1.5, 0.5]], 0.09); }

// ---------- Inyeccion y admision (marco del cilindro) ----------
export function hMultiple() {
  const d = new Moto();
  d.tubo(H.motorNegro, [[-8.6, 27.2, 0], [-10.6, 27.6, 0], [-12.6, 28.2, 0]], 1.95, 20, 28).suave(H.motorNegro, [0.8, 3.6, 7.2], [-9, 27.2, 0], 0.3);
  lados((s) => d.perno([-9.4, 27.2, s * 2.9], '-x', 0.42));
  return d.en([-10.8, 29.6, 0], [0, 0, 28], (q) => q.buje(H.motorNegro, 1.05, 0.6, -0.8, 0.9, [0, 0], 'y'));
}
export function hAislador() { return new Moto().geo(H.negroMate, new THREE.ExtrudeGeometry(conHuecos(contorno([[-3.6, -1.5], [3.6, -1.5], [3.6, 1.5], [-3.6, 1.5]], 1.3), hueco(1.5)), { depth: 0.4, bevelEnabled: false }), [-8.85, 27.2, 0], [0, 90, 0]); }
export function hInyector() { return new Moto().cil(H.negro, 0.75, 2.6, [0, 1.8, 0], 'y', 20).cil(H.acero, 0.5, 1.4, [0, 0, 0], 'y', 18).cil(H.acero, 0.42, 0.9, [0, 3.5, 0], 'y', 16).suave(H.negro, [2, 1.2, 1.2], [-1.4, 2.2, 0], 0.2); }
export function hUnionInyector() { return new Moto().cil(H.aluminio, 0.85, 1.6, [0, 0, 0], 'y', 20).cil(H.aluminio, 0.4, 2.8, [0, 0.4, 1.8], 'z', 16).suave(H.aluminio, [2.6, 0.5, 1.2], [0.8, -0.3, 0], 0.2).perno([1.7, -0.05, 0], '+y', 0.3); }
export function hCuerpoAcelerador() {
  const d = new Moto();                    // eje del paso de aire en x
  d.torno(H.aluminio, [[1.8, -2.7], [2.45, -2.7], [2.45, 2.7], [1.8, 2.7], [1.8, -2.7]], [0, 0, 0], 'x', 36).cil(H.laton, 1.8, 0.12, [0, 0, 0], 'x', 32).cil(H.aceroPulido, 0.35, 7.6, [0, 0, 0], 'z', 16);
  const polea = conHuecos(circulo(2.1), hueco(0.3)); d.extr(H.zinc, polea, -4, -3.5).aro(H.zinc, 2.1, 0.14, [0, 0, -3.5], 'z').aro(H.zinc, 2.1, 0.14, [0, 0, -4], 'z');
  d.en([0, 0, -3.4], [90, 0, 0], (q) => q.resorte(H.acero, 0.9, 0, 0.9, 3, 0.1));
  return d.suave(H.aluminio, [4, 2, 4.4], [0, 2.6, 0.4], 0.4).cil(H.zinc, 0.3, 0.9, [1.6, -2.4, 1.6], 'y', 10);
}
export function hSensores() { return new Moto().suave(H.negro, [3.4, 3, 1.5], [0, 0, 0], 0.4).suave(H.negro, [1.6, 1.2, 1.8], [-1.6, -1.2, 0.8], 0.2).cil(H.zinc, 0.3, 0.3, [1.2, 1, 0.8], 'z', 6); }
export function hValvulaRalenti() { return new Moto().cil(H.negro, 1, 2.6, [0, 0, 0], 'x', 22).cil(H.zinc, 0.5, 0.8, [1.6, 0, 0], 'x', 14).suave(H.negro, [1.3, 1.4, 1.6], [-1, 1, 0], 0.2); }
export function hSoporteCables() { return new Moto().suave(H.zinc, [3.6, 0.3, 1.6], [0, 0, 0], 0.1).suave(H.zinc, [0.3, 1.8, 2.6], [1.7, 0.8, 0], 0.1).perno([-1, 0.15, 0], '+y', 0.28); }
export function hTapaAcelerador(s) { // cubierta cromada en dos partes, con una ranura
  const d = new Moto(), z = (u, v) => orden(s * u, s * v), frente = s > 0 ? '+z' : '-z';
  const F = [[-5.4, -2.4], [-4, -4], [3.8, -4], [4.6, -3.1], [4.6, 1.5], [3.4, 2.7], [-4.2, 2.7], [-5.4, 1.5]];
  // Superficie curva: mas salida al centro que arriba y abajo
  const curva = (pts, base, alto) => {
    const capas = [[0, 0], [0, base], [0.18, base + 0.16], [0.6, base + 0.24], [1.3, base + 0.24], [2, base + 0.24]];
    d.piel(H.cromoDoble, capas.map(([e, u], i) => contorno(e ? encoger(pts, Math.min(e, alto)) : pts, 0.7).getSpacedPoints(72).slice(0, 72)
      .map((p) => [p.x, p.y, s * (u + (i ? 0.75 * (1 - ((p.y + 0.65) / 3.5) ** 2) : 0))])), { tapas: true });
  };
  curva([[-5.4, -2.4], [-4, -4], [3.8, -4], [4.6, -3.1], [4.6, 0.55], [-5.4, 0.55]], 0.8, 1.9);
  curva([[-5.4, 0.72], [4.6, 0.72], [4.6, 1.5], [3.4, 2.7], [-4.2, 2.7], [-5.4, 1.5]], 0.62, 0.8);
  d.extr(H.negroMate, contorno(encoger(F, 0.3), 0.7), ...z(-0.1, 0.5));
  d.extr(H.negroMate, rect(5.8, 0.75, 0.37, 0.4, -2.2), ...z(1.4, 1.72));
  d.extr(H.cromo, conHuecos(rect(6.4, 1.3, 0.6, 0.4, -2.2), new THREE.Path(rect(5.7, 0.7, 0.35, 0.4, -2.2).getPoints(8).reverse())), ...z(1.4, 1.8), 0.06);
  return d.buje(H.cromo, 0.7, 0.45, ...z(0.9, 1.5), [-4.2, 1.7]).allen([-4.2, 1.7, s * 0.95], frente, 0.4);
}
export function hSoporteTapaAcel(s) { return new Moto().extr(H.zinc, contorno([[-2.6, -0.6], [2.6, -0.6], [2.8, 0.8], [-2.6, 0.8]], 0.4), ...orden(0, s * 0.2)).suave(H.zinc, [0.8, 0.3, 1.8], [-2, 0, -s * 0.9], 0.1).perno([1.6, 0, s * 0.2], s > 0 ? '+z' : '-z', 0.28); }

export function hBancoMotor() {            // el piso queda en y = -22
  const d = new Moto();
  d.suave(H.gris, [44, 1.6, 26], [-5, -21.2, 0], 0.5);
  for (const [x, y] of [[11.2, -7.8], [-22.4, -8.6]]) d.caja(H.gris, [2.6, y + 20.4, 3], [x, (y - 20.4) / 2 - 0.4, 0]).cil(H.zinc, 0.48, 8, [x, y, 0], 'z', 14);
  return d;
}
