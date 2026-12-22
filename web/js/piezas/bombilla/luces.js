// Placa de LEDs, por capas, y el interior ampliado de un LED 2835.
import * as THREE from 'three';
import { circulo, conHuecos, contorno, grados, hueco, polar, rad, rect } from './../moto/forma.js';
import { impreso, texto } from './../taller.js';
import { brillo } from './cuerpo.js';
import { CAPAS, F, Foco, LEDS, P, SALIDAS, TORNILLOS } from './medidas.js';

const RADIO = 2.5;
const disco = (r = RADIO, extra = []) => conHuecos(circulo(r), ...TORNILLOS.map(([x, y]) => hueco(0.12, x, y)),
  ...SALIDAS.map(([x, y]) => hueco(0.09, x, y)), ...extra);

export function focoPasta() {
  const d = new Foco();
  // Aplicada con espatula: el borde no es un circulo perfecto.
  const borde = Array.from({ length: 48 }, (_, i) => polar(2.18 + 0.05 * Math.sin(i * 1.9) + 0.04 * Math.sin(i * 0.7), i / 48 * Math.PI * 2));
  return d.placa(F.pasta, conHuecos(contorno(borde, 0.1), hueco(0.8), ...TORNILLOS.map(([x, y]) => hueco(0.16, x, y))), CAPAS.copa, CAPAS.pasta, 0, 8);
}
export const focoBaseAluminio = () => new Foco().placa(F.aluminio, disco(), CAPAS.pasta, CAPAS.aluminio, 0.01, 72);
export const focoDielectrico = () => new Foco().placa(F.dielectrico, disco(RADIO - 0.03), CAPAS.aluminio, CAPAS.dielectrico, 0, 72);

// Sector de corona entre dos angulos en grados.
function sector(r0, r1, a0, a1) {
  const s = new THREE.Shape();
  s.absarc(0, 0, r1, rad(a0), rad(a1), false);
  s.absarc(0, 0, r0, rad(a1), rad(a0), true);
  s.closePath();
  return s;
}
const SEP = { fuera: 1.6, dentro: 2.8 }; // grados que separan una isla de la otra, bajo cada LED
export function focoCobre() {
  const d = new Foco();
  const isla = (forma) => d.placa(F.cobre, forma, CAPAS.dielectrico, CAPAS.cobre, 0, 20);
  const pista = (a, b, w) => d.caja(F.cobre, [Math.hypot(b[0] - a[0], b[1] - a[1]) + w * 0.8, CAPAS.cobre - CAPAS.dielectrico, w],
    [(a[0] + b[0]) / 2, (CAPAS.dielectrico + CAPAS.cobre) / 2, -(a[1] + b[1]) / 2], [0, grados(Math.atan2(b[1] - a[1], b[0] - a[0])), 0]);
  for (let i = 0; i < 11; i++) isla(sector(1.74, 2.36, 15 + 30 * i + SEP.fuera, 45 + 30 * i - SEP.fuera));
  for (let i = 0; i < 5; i++) isla(sector(0.82, 1.4, 30 + 60 * i + SEP.dentro, 90 + 60 * i - SEP.dentro));
  // Entrada: del poste positivo al primer LED de afuera.
  isla(sector(1.74, 2.36, 2, 15 - SEP.fuera));
  pista(polar(1.8, rad(5)), polar(0.5, rad(-4)), 0.12);
  pista(polar(0.5, rad(-4)), [0, -0.16], 0.12); pista([0, -0.16], SALIDAS[0], 0.12);
  // Del ultimo LED de afuera al primero de adentro.
  isla(sector(1.74, 2.36, 345 + SEP.fuera, 358));
  isla(sector(0.82, 1.4, 330 + SEP.dentro, 350));
  pista(polar(1.3, rad(347)), polar(1.85, rad(351)), 0.2);
  // Salida: del ultimo LED de adentro al poste negativo.
  isla(sector(0.82, 1.4, 14, 30 - SEP.dentro));
  pista(polar(0.9, rad(20)), SALIDAS[1], 0.14);
  for (const p of SALIDAS) isla(conHuecos(circulo(0.17, ...p), hueco(0.09, ...p)));
  return d;
}

// Las ventanas dejan a la vista los dos contactos de cada LED.
const ventana = ({ r, a }, s) => {
  const [cx, cy] = polar(r, rad(a)), [tx, ty] = [-Math.sin(rad(a)), Math.cos(rad(a))], [nx, ny] = [Math.cos(rad(a)), Math.sin(rad(a))];
  const en = (t, n) => new THREE.Vector2(cx + tx * t + nx * n, cy + ty * t + ny * n);
  return new THREE.Path([en(s * 0.09, -0.11), en(s * 0.21, -0.11), en(s * 0.21, 0.11), en(s * 0.09, 0.11)]);
};
export function focoMascara() {
  const d = new Foco();
  const huecos = LEDS.flatMap((l) => [ventana(l, -1), ventana(l, 1)]);
  d.placa(F.mascara, disco(RADIO - 0.03, huecos), CAPAS.cobre, CAPAS.mascara, 0, 72);
  d.lamina(impreso('foco-serigrafia', 1024, 1024, (c, w) => {
    const k = w / 5, en = (x, y) => [w / 2 + x * k, w / 2 - y * k], g = '#33383c';
    const t = (s, x, y, tam) => texto(c, s, ...en(x, y), tam * k, g, { alinear: 'center' });
    t('+', -0.68, 0.17, 0.26); t('−', 0.68, 0.17, 0.26);
    t('LED A60 9W', 0, -0.36, 0.15); t('18 × 2835  2700K', 0, -0.55, 0.12);
    LEDS.forEach(({ r, a }, i) => { const [x, y] = polar(r + (r > 1.5 ? 0.33 : -0.24), rad(a)); if (r > 1.5) t(`${i + 1}`, x, y, 0.12); });
  }, { transparent: true, depthWrite: false }), 5, 5, [0, CAPAS.mascara + 0.002, 0], '+y');
  return d;
}

// Un LED 2835: 3.5 × 2.8 × 0.7 mm.
export function focoLed(i) {
  const d = new Foco();
  const { r, a } = LEDS[i], [x, z] = polar(r, rad(a));
  d.en([x, CAPAS.mascara, -z], [0, a + 90, 0], (e) => {
    for (const s of [-1, 1]) e.caja(P.niquel, [0.13, 0.016, 0.2], [s * 0.125, 0.001, 0]);
    e.placa(F.encapsuladoLed, conHuecos(rect(0.35, 0.28, 0.02), new THREE.Path(rect(0.29, 0.22, 0.05).getPoints().reverse())), 0.008, 0.075, 0.006, 6);
    e.placa(F.encapsuladoLed, rect(0.3, 0.23, 0.02), 0.01, 0.03, 0, 4);
    e.placa(F.fosforo, rect(0.292, 0.222, 0.05), 0.03, 0.068, 0, 6);
    e.caja(P.gris, [0.02, 0.004, 0.02], [0.162, 0.0755, 0.128]); // marca del catodo
  });
  d.encender = (grupo) => {
    const luz = grupo.children[2].material;
    return (si) => brillo(luz, si, '#ffe2a8', 1.6);
  };
  return d;
}

export function focoConector(x) {
  const d = new Foco();
  const z = -0.17, y = CAPAS.mascara;
  d.suave(P.blanco, [0.34, 0.26, 0.3], [x, y + 0.13, z], 0.03);
  d.caja(P.negroMate, [0.11, 0.01, 0.11], [x, y + 0.258, z]);
  for (const s of [-1, 1]) d.caja(P.niquel, [0.03, 0.02, 0.07], [x + s * 0.05, y + 0.262, z]);
  for (const s of [-1, 1]) d.caja(F.estano, [0.12, 0.03, 0.1], [x, y + 0.015, z + s * 0.18]);
  return d;
}

export function focoTornillo(i) {
  const d = new Foco();
  const [x, z] = TORNILLOS[i], y = CAPAS.mascara;
  d.tornoSuave(P.aceroPulido, [[0.19, 0], [0.185, 0.05], [0.13, 0.1], [0, 0.12]], [x, y, -z], 'y', 32);
  d.torno(P.aceroPulido, [[0.19, 0], [0.08, 0]], [x, y, -z], 'y', 32);
  for (const g of [0, 90]) d.caja(P.negroMate, [0.17, 0.03, 0.035], [x, y + 0.108, -z], [0, g, 0]);
  d.cil(P.aceroPulido, 0.075, 0.5, [x, y - 0.25, -z], 'y', 20);
  for (let k = 0; k < 8; k++) d.aro(P.aceroPulido, 0.08, 0.014, [x, y - 0.12 - k * 0.05, -z], 'y', 24);
  return d;
}

// ---------- Un LED 2835 por dentro. Aqui 1 cm equivale a 1 mm del LED real. ----------
const caja = (m, w, h, f, x, y0, z = 0, r = 0.02) => new Foco().suave(m, [w, h, f], [x, y0 + h / 2, z], r);
const CHIP = -0.55;                       // centro del chip en x
export const ledContactoChico = () => caja(F.marcoLed, 1.15, 0.2, 2.1, 1.32, 0);
export const ledContactoGrande = () => caja(F.marcoLed, 2.35, 0.2, 2.1, -0.72, 0);

const aroPuntos = (w, f, y, r = 0.2) => contorno([[-w / 2, -f / 2], [w / 2, -f / 2], [w / 2, f / 2], [-w / 2, f / 2]], r).getPoints(6).slice(0, -1).map((p) => [p.x, y, p.y]);
export function ledEncapsulado() {
  const d = new Foco();
  const m = F.porcelana;
  const tramos = [aroPuntos(3.5, 2.8, 0.2, 0.12), aroPuntos(3.42, 2.72, 1.0, 0.12), aroPuntos(2.95, 2.25, 1.0, 0.45), aroPuntos(2.5, 1.8, 0.21, 0.35), aroPuntos(3.5, 2.8, 0.2, 0.12)];
  for (let i = 0; i < 4; i++) d.piel(m, [tramos[i], tramos[i + 1]], { tapas: false });
  d.caja(m, [0.24, 0.2, 2.1], [0.6, 0.1, 0]);           // separa los dos contactos
  for (const s of [-1, 1]) d.caja(m, [3.5, 0.2, 0.33], [0, 0.1, s * 1.235]);
  d.cajas = [[0, 0.6, 1.25, 3.4, 0.7, 0.25], [0, 0.6, -1.25, 3.4, 0.7, 0.25], [1.6, 0.6, 0, 0.25, 0.7, 2.4], [-1.6, 0.6, 0, 0.25, 0.7, 2.4]];
  return d;
}
export const ledAdhesivo = () => caja(F.adhesivo, 1.24, 0.02, 0.76, CHIP, 0.2, 0, 0.008);
export const ledEspejo = () => caja(F.espejoLed, 1.2, 0.03, 0.7, CHIP, 0.22, 0, 0.004);
export const ledZafiro = () => caja(F.zafiro, 1.2, 0.16, 0.7, CHIP, 0.25, 0, 0.006);
export const ledCapaN = () => caja(F.ganN, 1.18, 0.05, 0.68, CHIP, 0.41, 0, 0.004);
// Las capas de arriba tienen una esquina recortada para llegar a la capa N.
const mesa = (m, y0, y1, k = 0) => new Foco().placa(m, contorno([[CHIP - 0.57 + k, -0.32 + k], [CHIP + 0.3 - k, -0.32 + k], [CHIP + 0.3 - k, -0.12], [CHIP + 0.57 - k, -0.12], [CHIP + 0.57 - k, 0.32 - k], [CHIP - 0.57 + k, 0.32 - k]], 0.05), y0, y1);
export const ledPozos = () => mesa(F.pozo, 0.46, 0.485);
export const ledCapaP = () => mesa(F.ganP, 0.485, 0.525);
export const ledTransparente = () => mesa(F.ito, 0.525, 0.545, 0.03);
const PUNTO_P = [CHIP - 0.38, 0.545, 0], PUNTO_N = [CHIP + 0.45, 0.46, 0.22];
export function ledElectrodoP() {
  const d = new Foco();
  d.cil(P.oro, 0.1, 0.03, [PUNTO_P[0], 0.56, 0], 'y', 32);
  return d.suave(P.oro, [0.72, 0.016, 0.03], [CHIP + 0.02, 0.553, 0], 0.005); // brazo que reparte la corriente
}
export const ledElectrodoN = () => new Foco().cil(P.oro, 0.085, 0.03, [PUNTO_N[0], 0.475, PUNTO_N[2]], 'y', 32);
export function ledHilo(positivo) {
  const d = new Foco();
  const [a, b] = positivo ? [[PUNTO_P[0], 0.575, 0], [-1.42 + 0.35, 0.2, -0.62]] : [[PUNTO_N[0], 0.49, PUNTO_N[2]], [0.98, 0.2, 0.3]];
  const m = [0, 1, 2].map((k) => (a[k] + b[k]) / 2);
  d.tubo(P.oro, [a, [a[0], 0.72, a[2]], [m[0], 0.86, m[2]], [b[0] + (a[0] - b[0]) * 0.2, 0.66, b[2] + (a[2] - b[2]) * 0.2], b], 0.02, 60, 10);
  d.geo(P.oro, new THREE.SphereGeometry(0.05, 16, 12).scale(1, 0.55, 1), a);
  return d.suave(P.oro, [0.1, 0.02, 0.06], [b[0], 0.21, b[2]], 0.008);
}
export function ledFosforo() {
  const d = new Foco();
  d.piel(F.silicona2, [aroPuntos(2.48, 1.78, 0.22, 0.34), aroPuntos(2.92, 2.22, 0.985, 0.44)], { tapas: true });
  d.encender = (grupo) => {
    const [malla] = grupo.children;
    const luz = new THREE.PointLight('#ffd49a', 0, 16, 1.4);
    luz.position.y = 1.6;
    grupo.add(luz);
    return (si) => { brillo(malla.material, si, '#ffc861', 0.3); luz.intensity = si ? 3 : 0; };
  };
  return d;
}

// Trozo de la placa de LEDs, con las soldaduras que esperan al LED.
export function ledBanco() {
  const d = new Foco();
  d.suave(F.aluminio, [5.2, 0.7, 4], [0, -0.75, 0], 0.04);
  d.caja(F.dielectrico, [5.2, 0.08, 4], [0, -0.36, 0]);
  for (const [x, w] of [[-1.6, 1.8], [1.6, 1.8]]) d.suave(F.cobre, [w, 0.12, 3], [x, -0.26, 0], 0.02);
  const ventana = (x, w) => new THREE.Path(rect(w, 2.3, 0.1, x, 0).getPoints().reverse());
  d.placa(F.mascara, conHuecos(rect(5.2, 4, 0.04), ventana(-0.9, 2.5), ventana(1.45, 1.4)), -0.2, -0.12, 0, 6);
  d.suave(F.cobre, [1.8, 0.12, 2.2], [-0.6, -0.26, 0], 0.02);
  d.suave(F.estano, [2.3, 0.2, 2.1], [-0.85, -0.1, 0], 0.08).suave(F.estano, [1.2, 0.2, 2.1], [1.42, -0.1, 0], 0.08);
  return d;
}
