// Bastidor, suspension, direccion, frenos y ruedas del Jeep Wrangler Sahara 2016.
import * as THREE from 'three';
import { contorno, rect, circulo, hueco, conHuecos, polar } from './../moto/forma.js';
import { J, Moto, par, lados, redonda, curva, EJE } from './medidas.js';

const TAU = Math.PI * 2, H = J.chasis;
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));

// ---------- Bastidor de largueros cerrados ----------
export const LARGUERO = curva([[-192, 59], [-170, 60], [-145, 61], [-115, 61], [-92, 57], [-70, 50.5], [-40, 49.5], [40, 49.5], [66, 51], [90, 56.5], [115, 60], [150, 58.6], [180, 58]]);
const ALTO = curva([[-192, 4.6], [-120, 5], [-60, 6.2], [60, 6.2], [110, 5.2], [180, 5]]);
export function jpChasis() {
  const d = new Moto(), caja = (x0, x1, y, h, w, z = 0) => d.suave(H, [x1 - x0, h, w], [(x0 + x1) / 2, y, z], 0.8);
  lados((s) => {
    d.piel(H, tira(60, (t) => { const x = -192 + 374 * t, y = LARGUERO(x), h = ALTO(x), z = s * 38, w = 3.6; return [[x, y - h, z - w + 0.6], [x, y - h, z + w - 0.6], [x, y - h + 0.6, z + w], [x, y + h - 0.6, z + w], [x, y + h, z + w - 0.6], [x, y + h, z - w + 0.6], [x, y + h - 0.6, z - w], [x, y - h + 0.6, z - w]]; }));
    d.caja(H, [0.8, 13, 12], [182.4, 58, s * 38]);                                       // placa para la defensa
    for (const [x, y0, z] of [[EJE.del, 73, 49], [EJE.tras, 70, 48]]) {                   // torres de los resortes
      d.torno(H, [[7.6, y0], [7.6, y0 + 0.8], [6.6, y0 + 5], [0, y0 + 5]], [x, 0, s * z], 'y', 36);
      const y = LARGUERO(x); d.piel(H, [[[x - 7, y - 3, s * 41], [x + 7, y - 3, s * 41], [x + 7, y + 4, s * 41], [x - 7, y + 4, s * 41]], [[x - 6, y0, s * (z + 4)], [x + 6, y0, s * (z + 4)], [x + 5, y0 + 5, s * (z + 4)], [x - 5, y0 + 5, s * (z + 4)]]]);
    }
    d.suave(H, [5, 22, 5], [103, 72, s * 45], 0.8).suave(H, [7, 1, 12], [104.6, 83, s * 48], 0.3);   // torre del amortiguador
    for (const [x, y, z] of [[60, 42, 40], [-62, 42, 40], [74, 53, 30], [-76, 55, 30]]) for (const k of [-3.2, 3.2]) d.caja(H, [8, z > 35 ? 10 : 8, 0.7], [x, y + (z > 35 ? 1.6 : 0), s * (z + k)]);
    for (const x of [74, -76]) d.caja(H, [8, 8, 0.7], [x, LARGUERO(x) + 1, s * 34]).caja(H, [8, 1, 9], [x, LARGUERO(x) + 4, s * 31]);
    for (const [x, z] of MONTAJES) d.placa(H, contorno([[x - 6, 40], [x + 6, 40], [x + 4, z + 4], [x - 4, z + 4]].map(([a, b]) => [a, -s * b]), 1.4), LARGUERO(x) + ALTO(x) - 4.4, LARGUERO(x) + ALTO(x) - 3.4, 0.1);
    for (const x of [44, 10, -24]) d.caja(H, [6, 5, 6], [x, 49, s * 43]);                    // apoyos de los estribos
  });
  caja(171, 178, 58.6, 8, 72); caja(144, 151, 54.6, 4.6, 72); caja(62, 68, 47.6, 3.4, 72); caja(-68, -62, 55.6, 4.4, 72); caja(-116, -109, 66, 5, 72); caja(-192, -186, 59, 9.4, 78);
  d.tubo(H, [[-112, 68, -32], [-112, 74, -30], [-112, 74, 30], [-112, 68, 32]], 2.2, 40, 16);  // travesaño de los amortiguadores traseros
  d.caja(H, [8, 9, 0.8], [133, 60, -31]).caja(H, [8, 9, 0.8], [133, 60, -36]).caja(H, [8, 9, 0.8], [-127, 57, 31]).caja(H, [8, 9, 0.8], [-127, 57, 36]);
  return d;
}
export const MONTAJES = [[158, 42], [62, 48], [8, 48], [-56, 48], [-172, 44]];   // apoyos de la carroceria: x, z
export const jpBrazo = par((a, b, r, buje = 2.6, bw = 5.4, plano = false) => { // brazo de control: tubo o lamina con un buje en cada punta
  const d = new Moto(), A = new THREE.Vector3(...a), B = new THREE.Vector3(...b);
  if (plano) d.piel(H, tira(12, (t) => { const p = A.clone().lerp(B, t), k = r * (0.8 + 0.5 * Math.sin(Math.PI * t)); return [[p.x, p.y - r, p.z - k], [p.x, p.y - r, p.z + k], [p.x, p.y + r, p.z + k], [p.x, p.y + r, p.z - k]]; }));
  else d.tubo(H, [a, b], r, 16, 18);
  for (const p of [a, b]) d.en(p, [0, 0, 0], (q) => q.buje(H, buje, buje - 0.5, -bw / 2, bw / 2)); return d;
});
export const jpBarraRotulas = (a, b, r) => { const d = new Moto(); d.tubo(H, [a, b], r, 40, 18); for (const p of [a, b]) d.en(p, [0, 90, 0], (q) => q.buje(H, 2.6, 2, -2.2, 2.2)); return d; };
export const jpResorte = (r, l, n, hilo) => { const d = redonda(); return d.resorte(J.cuadro, r, 0, l, n, hilo); };
export const jpMangueta = par(() => { // porta la maza; las rotulas quedan arriba y abajo
  const d = new Moto(), h = J.hierro; d.torno(h, [[4.6, 63], [7, 63], [7.6, 65], [7.6, 67.4], [4.6, 67.4], [4.6, 63]], [0, 0, 0], 'z', 48);
  d.piel(h, [[[-3, 6, 63.4], [3, 6, 63.4], [3, 6, 67], [-3, 6, 67]], [[-2.8, 12, 61], [2.8, 12, 61], [2.8, 12, 65.6], [-2.8, 12, 65.6]], [[-2.4, 13.6, 56], [2.4, 13.6, 56], [2.4, 16.4, 56], [-2.4, 16.4, 56]].map(([x, y, z], i) => [x, y, i < 2 ? 57 : 57])]);
  d.suave(h, [6, 9, 4], [0, -9.6, 64.6], 1).suave(h, [5.6, 2.6, 9], [0, -13.6, 62], 0.8).suave(h, [5.6, 2.6, 8], [0, 14.6, 60.6], 0.8);
  d.piel(h, [[[4, -7, 63], [4, -7, 67], [4, -1, 67], [4, -1, 63]], [[11, -6, 60], [11, -6, 64], [11, -2.4, 64], [11, -2.4, 60]], [[18.4, -5.2, 57.6], [18.4, -5.2, 61.6], [18.4, -2.8, 61.6], [18.4, -2.8, 57.6]]]).cil(h, 2, 3, [17, -4, 59.4], 'y', 22);
  for (const y of [-6, 6]) d.suave(h, [6, 3.4, 3.4], [-8.6, y, 66], 0.8).cil(h, 1.4, 3.8, [-10.4, y, 66], 'z', 18); return d;
});
export const jpMazaDel = () => { // maza y rodamiento en una sola unidad
  const d = redonda(); d.torno(J.hierro, [[1.75, -13.4], [4.5, -13.4], [4.5, -9.4], [6.6, -9.4], [6.6, -8.4], [5.2, -8], [5.2, -3.4], [3.8, -2.4], [8.2, -2.2], [8.2, -0.6], [3.5, -0.6], [3.5, 0.8], [2.6, 0.8], [2.6, -0.6], [1.75, -0.6], [1.75, -13.4]], [0, 0, 0], 'z', 52).aro(J.hule, 5.1, 0.2, [0, 0, -3.2], 'z', 48);
  for (let i = 0; i < 5; i++) d.cil(J.zinc, 0.65, 5.4, [...polar(6.35, i * TAU / 5 + Math.PI / 2), 2], 'z', 14).cil(J.hierro, 0.95, 0.5, [...polar(6.35, i * TAU / 5 + Math.PI / 2), -2.4], 'z', 14); return d; };
export function jpCajaDireccion() { // caja de bolas recirculantes con asistencia hidraulica
  const d = new Moto(), c = J.fundicion; return d.cil(c, 4.4, 15, [0, 0, 0], 'x', 32).suave(c, [9, 11, 10], [2, -1, 0], 1.6).cil(c, 3.6, 5, [2, -7.6, 0], 'y', 28).cil(J.aceroPulido, 1.7, 5, [2, -11.6, 0], 'y', 24).cil(c, 3, 3, [-8.6, 0, 0], 'x', 28).cil(J.aceroPulido, 1.1, 6, [-12, 0, 0], 'x', 20).cil(J.zinc, 1.2, 2, [-3, 4.6, 1.6], 'y', 6).cil(J.zinc, 1.2, 2, [-3, 4.6, -2], 'y', 6).suave(c, [16, 3, 2.4], [1, 3, 5], 0.6); }
export const jpBrazoPitman = () => { const d = new Moto(); return d.buje(J.hierro, 2.6, 1.6, -1.4, 1.4, [0, 0], 'y').piel(J.hierro, [[[-1, -1.2, -2], [-1, 1.2, -2], [-1, 1.2, 2], [-1, -1.2, 2]], [[-10, -3, -1.4], [-10, -1, -1.4], [-10, -1, 1.4], [-10, -3, 1.4]]]).cil(J.hierro, 1.9, 2.4, [-10.6, -2, 0], 'y', 22).cil(J.zinc, 2, 0.9, [0, -1.8, 0], 'y', 6); };
export const jpRotulaDir = (largo, s = 1) => { // terminal: copa, vastago y rosca hacia -z
  const d = new Moto(); return d.cil(J.hierro, 2, 2.6, [0, 0, 0], 'y', 26).cil(J.aceroPulido, 0.9, 4.4, [0, -2.6 * s, 0], 'y', 18).torno(J.hule, [[2, -1.2 * s], [2.3, -2 * s], [1.1, -3.4 * s]], [0, 0, 0], 'y', 26).cil(J.zinc, 1.2, 0.9, [0, -4.8 * s, 0], 'y', 6).tubo(J.hierro, [[0, 0, -1.4], [0, 0, -largo]], 1.3, 8, 18); };

// ---------- Ruedas. z = 0 es la cara que apoya en la maza; + hacia afuera ----------
const RA = 22.86, ZC = -4.4;                    // rin de 18 x 7.5 pulgadas
export function jpRin() { // cinco rayos anchos pulidos con cavidades pintadas en Granite Crystal
  const d = redonda(), z = (v) => ZC + v;
  d.torno(J.granito, [[RA + 1.7, 9.6], [RA + 0.1, 9.2], [RA - 0.2, 6.6], [RA - 1.5, 4], [RA - 2.2, -2], [RA - 1.4, -7], [RA, -9.4], [RA + 1.7, -9.6], [RA + 1.7, -10.1], [RA - 0.6, -10], [RA - 2, -7], [RA - 2.9, -2], [RA - 2.2, 4.6], [RA - 1, 7.6]].map(([r, v]) => [r, z(v)]), [0, 0, 0], 'z', 96);
  d.torno(J.rinPulido, [[RA - 1, z(7.6)], [RA - 0.7, z(9)], [RA + 0.4, z(9.9)], [RA + 1.6, z(10.1)], [RA + 1.8, z(9.7)]], [0, 0, 0], 'z', 96);
  const an = (x, w, v, g) => [[x, -w, v - g], [x, -w, v - 0.5], [x, -w + 0.5, v], [x, w - 0.5, v], [x, w, v - 0.5], [x, w, v - g]];
  for (let i = 0; i < 5; i++) d.en([0, 0, 0], [0, 0, i * 72 + 90], (q) => {
    q.piel(J.granito, [an(5, 4, 3.4, 3.4), an(9, 4.2, 3.9, 3.2), an(14, 5, 3.7, 3), an(18.6, 6.4, 3.3, 3), an(RA - 1.3, 7.8, 2.7, 3.2)]);
    // Caras pulidas a los lados de la cavidad central
    lados((s) => q.piel(J.rinPulido, [[6.4, 0.4, 3.8, 3.62], [9, 0.8, 4.1, 4.05], [14, 1.3, 4.9, 3.9], [18.6, 1.9, 6.3, 3.5], [RA - 1, 2.5, 7.9, 2.9]].map(([x, a, b, v]) => [[x, s * a, v - 0.2], [x, s * b, v - 0.2], [x, s * (b - 0.15), v + 0.24], [x, s * (a + 0.15), v + 0.24]])));
    q.piel(J.rinPulido, [[[RA - 3.2, -4, 3], [RA - 3.2, 4, 3], [RA - 3.2, 4, 3.34], [RA - 3.2, -4, 3.34]], [[RA - 0.8, -4.8, 2.6], [RA - 0.8, 4.8, 2.6], [RA - 0.8, 4.8, 3.2], [RA - 0.8, -4.8, 3.2]]]);
  });
  const cubo = conHuecos(circulo(8.4), hueco(3.58), ...Array.from({ length: 5 }, (_, i) => hueco(1.25, ...polar(6.35, i * TAU / 5 + Math.PI / 2 + TAU / 10)))); // los agujeros quedan entre los rayos
  return d.extr(J.granito, cubo, 0, 3, 0.4, 40).cil(J.granito, 1.1, 1.4, [RA - 1.6, 0, 5], 'z', 12); }
export const jpTapaRin = () => { const d = redonda(); d.torno(J.granito, [[0, 4.4], [2.9, 4.2], [3.6, 3.4], [3.6, 0.6], [3.2, 0.6]], [0, 0, 0], 'z', 40).aro(J.rinPulido, 3.1, 0.14, [0, 0, 4.05], 'z', 40); for (let i = 0; i < 7; i++) d.caja(J.rinPulido, [0.24, 1.5, 0.1], [-1.5 + i * 0.5, 0, 4.42]); return d; };
export function jpLlanta() { // 255/70 R18 con dibujo de todo terreno
  const d = redonda(), R = 40.7, w = 25.5, h = R - RA, p = [];
  for (const [u, v] of [[-0.38, 0.02], [-0.44, 0.1], [-0.5, 0.42], [-0.5, 0.6], [-0.475, 0.8], [-0.43, 0.92], [-0.3, 0.95], [0, 0.96], [0.3, 0.95], [0.43, 0.92], [0.475, 0.8], [0.5, 0.6], [0.5, 0.42], [0.44, 0.1], [0.38, 0.02]]) p.push([RA + h * v, u * w + ZC]);
  d.tornoSuave(J.hule, p, [0, 0, 0], 'z', 96);
  const n = 46, L = TAU * R / n;
  for (let i = 0; i < n; i++) d.en([0, 0, ZC], [0, 0, i * 360 / n], (q) => {
    lados((s) => { q.caja(J.hule, [1.4, L * 0.76, w * 0.2], [R - 0.85, s * L * 0.14, s * w * 0.35], [s * 5, -s * 9, 0]).caja(J.hule, [1.2, L * 0.7, w * 0.15], [R - 0.62, -s * L * 0.12, s * w * 0.155], [s * 18, -s * 2, 0]);
      if (i % 2) q.caja(J.hule, [3.6, L * 0.62, 0.7], [R - 3.4, s * L * 0.14, s * w * 0.475], [0, -s * 12, 0]); });
    q.caja(J.hule, [1.2, L * 0.66, w * 0.12], [R - 0.56, i % 2 ? L * 0.12 : 0, 0], [-16, 0, 0]);
  });
  lados((s) => { d.aro(J.hule, RA + h * 0.3, 0.16, [0, 0, ZC + s * w * 0.475], 'z', 80); }); return d;
}

// ---------- Refrigeracion y combustible ----------
export function jpElectroventilador() { // tolva con un solo ventilador; el aire va hacia -x
  const d = new Moto(), R = 19.4; d.en([0, 0, 0], [0, -90, 0], (q) => q.extr(J.plastico, conHuecos(rect(66, 42, 3), hueco(R)), 0, 1, 0.2, 48).buje(J.plastico, R + 0.8, R, 0, 5));
  for (let i = 0; i < 5; i++) d.en([-5.4, 0, 0], [i * 72, 0, 0], (q) => q.caja(J.plastico, [0.8, R, 1.2], [0, R / 2, 0])); return d.cil(J.negro, 5, 4, [-5.8, 0, 0], 'x', 30); }
export const jpAspas = () => { const d = redonda(); for (let i = 0; i < 7; i++) d.en([0, 0, 0], [i * 360 / 7, 0, 0], (q) => q.piel(J.plastico, [[4, 2.4, 40], [11, 3, 30], [18.6, 3.4, 22]].map(([r, c, g]) => { const k = g * Math.PI / 180, x = Math.sin(k) * c, z = Math.cos(k) * c; return [[-x, r, -z], [x, r, z], [x + 0.3, r, z], [-x + 0.3, r, -z]]; }))); return d.cil(J.plastico, 4.6, 3, [0, 0, 0], 'x', 32).aro(J.plastico, 18.7, 0.4, [0, 0, 0], 'x', 60); };
export function jpTanque() { const d = new Moto(), s = contorno([[-14, -8], [-14, -33], [-82, -33], [-84, -30], [-84, -10], [-80, -8]].map(([x, z]) => [x, -z]), 4); return d.placa(J.plastico, s, 28, 51, 2.4).placa(J.plastico, contorno([[-18, 12], [-18, 29], [-78, 29], [-78, 12]], 4), 27.4, 51.6, 1).torno(J.plastico, [[7.6, 51], [7.6, 52.4], [6, 52.4]], [-40, 0, -20.5], 'y', 40); }
export function jpProtectorTanque() { const d = new Moto(), c = (y, k) => contorno([[-12, -6.4], [-12, -34], [-86, -34], [-86, -6.4]].map(([x, z]) => [-49 + (x + 49) * (1 + k), -20 + (z + 20) * (1 + k * 1.4)]), 3).getPoints(5).map((p) => [p.x, y, p.y]);
  d.piel(H, [c(40, 0), c(27, 0), c(25.8, -0.03), c(25.8, -0.9)], { tapas: false }); for (let i = 0; i < 5; i++) d.suave(H, [2, 0.6, 20], [-22 - i * 13, 25.6, -20], 0.3); return d; }

// ---------- Soportes de taller ----------
export function jpCaballetes() { // torres que sostienen el bastidor mientras no tiene ruedas
  const d = new Moto();
  for (const [x, y] of [[152, 53.4], [-158, 55.6]]) lados((s) => { const p = (h, w) => [[x + w, h, s * 38 + w], [x - w, h, s * 38 + w], [x - w, h, s * 38 - w], [x + w, h, s * 38 - w]]; d.piel(J.amarillo, [p(0, 13), p(30, 4.4)]).cil(J.acero, 1.9, y - 26, [x, (y + 26) / 2, s * 38], 'y', 18).suave(J.acero, [6, 1.6, 9], [x, y - 0.8, s * 38], 0.4); });
  return d;
}
export function jpBancoMotor() { // el piso queda en y = 32
  const d = new Moto(), x = 108; lados((s) => { d.suave(J.rojo, [4, 22, 4], [x, 45, s * 19], 0.4).suave(J.rojo, [56, 4, 4.4], [x, 34, s * 19], 0.4).suave(J.rojo, [9, 1.6, 8], [x, 55, s * 17], 0.4); lados((k) => d.cil(J.negroMate, 2.2, 2.4, [x + k * 27, 34.2, s * 19], 'z', 20)); }); return d.suave(J.rojo, [4, 4, 38], [x, 38, 0], 0.4);
}
