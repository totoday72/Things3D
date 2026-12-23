// Embrague, caja manual de 6 velocidades, transferencia y ejes rigidos del Jeep Wrangler 2016.
import * as THREE from 'three';
import { contorno, rect, circulo, hueco, conHuecos, polar, rad } from './../moto/forma.js';
import { lazo } from './../santafe/motor.js';
import { J, Moto, par, lados, redonda } from './medidas.js';

const COLOR = J.fundicionClara, TAU = Math.PI * 2;
const vuelta = (n, f) => Array.from({ length: n }, (_, i) => f(i / n * TAU, i));
const vacia = (pts, r, k, [cx, cy] = [0, 0], ...huecos) => { // perfil hueco: el mismo contorno, encogido
  const s = contorno(pts, r); s.holes.push(new THREE.Path(contorno(pts.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k]), r).getPoints(6).reverse()), ...huecos); return s;
};

// ---------- Embrague, en el marco del motor ----------
export function jpDiscoEmbrague() {
  const d = redonda();
  for (const z of [0.25, -0.55]) for (let i = 0; i < 16; i++) { // forro en gajos, con ranuras radiales
    const s = new THREE.Shape(), a = i * TAU / 16 + 0.015, b = (i + 1) * TAU / 16 - 0.015; s.absarc(0, 0, 12.6, a, b, false); s.absarc(0, 0, 8.4, b, a, true); d.extr(J.balata, s, z, z + 0.3, 0, 8);
  }
  d.buje(J.acero, 12.4, 4, -0.25, 0.25).buje(J.acero, 6.8, 2, -0.9, -0.6).buje(J.acero, 6.8, 2, 0.6, 0.9).buje(J.hierro, 2.6, 1.35, -1.8, 1.8);
  for (let i = 0; i < 6; i++) d.en([...polar(5, i * TAU / 6), 0], [0, 0, i * 60], (q) => q.resorte(J.cuadro, 0.72, -1.3, 1.3, 5, 0.2));
  for (let i = 0; i < 16; i++) d.cil(J.laton, 0.3, 1.2, [...polar(10.4, i * TAU / 16), 0], 'z', 8);
  return d;
}
export function jpPlatoEmbrague() { // cubierta, plato de presion y diafragma de dedos
  const d = redonda(); d.torno(J.hierro, [[8.2, 0], [12.8, 0], [12.8, -1.2], [8.2, -1.2], [8.2, 0]], [0, 0, 0], 'z', 64);
  d.torno(J.oscuroMetal, [[14.6, 0.6], [14.6, 0.9], [13.3, 0.9], [13.3, -2.4], [11.6, -3.6], [8.6, -3.8], [8.6, -3.5], [11.4, -3.3], [13, -2.2], [13, 0.6], [14.6, 0.6]], [0, 0, 0], 'z', 64);
  for (let i = 0; i < 18; i++) d.en([0, 0, 0], [0, 0, i * 20], (q) => q.piel(J.acero, [[[2.6, -0.3, -4.6], [2.6, 0.3, -4.6], [2.6, 0.3, -4.3], [2.6, -0.3, -4.3]], [[8.8, -1.2, -3.2], [8.8, 1.2, -3.2], [8.8, 1.2, -2.9], [8.8, -1.2, -2.9]], [[11.4, -1.9, -2.6], [11.4, 1.9, -2.6], [11.4, 1.9, -2.3], [11.4, -1.9, -2.3]]]));
  for (let i = 0; i < 6; i++) d.perno([...polar(14, i * TAU / 6), 0.6], '-z', 0.46); return d;
}
export const jpHorquillaEmbrague = () => { const d = new Moto(); return d.piel(J.hierro, [[-6, 1.3], [-3, 1.8], [3, 2], [9, 1.4], [15, 1]].map(([x, h]) => [[x, -h, -0.5], [x, h, -0.5], [x, h * 0.8, 0.6], [x, -h * 0.8, 0.6]])).cil(J.acero, 1, 1.2, [8, 0, 0.5], 'z', 18); };
export function jpCampana() { // campana del embrague, fundida con la mitad delantera de la caja
  const d = new Moto(), a = (r, z, k = 1) => vuelta(48, (t) => { const [x, y] = polar(r, t); return [x * k, y < 0 ? y * 0.94 : y, z]; });
  d.piel(COLOR, [a(18.6, -19.6), a(18.8, -20.6), a(17.6, -21.4), a(16.8, -26), a(13.4, -32), a(11.4, -35), a(10.8, -35), a(12.6, -31.6), a(16.2, -25.8), a(17, -21.2), a(17.6, -19.6), a(18.6, -19.6)], { tapas: false });
  for (let i = 0; i < 11; i++) { const t = i * TAU / 11 + 0.3; d.cil(COLOR, 1.4, 2.2, [...polar(18, t), -20.8], 'z', 16).perno([...polar(18, t), -21.9], '-z', 0.6); }
  for (let i = 0; i < 9; i++) d.en([0, 0, -27.6], [0, 0, i * 40 + 12], (q) => q.en([14.6, 0, 0], [0, 33, 0], (w) => w.caja(COLOR, [0.9, 0.6, 12], [0.6, 0, 0])));
  return d;
}

// ---------- Caja de 6 velocidades ----------
const CAJA = [[8.4, 6], [5, 9], [-5, 9], [-8.4, 6], [-8.6, -10], [-5, -14.4], [5, -14.4], [8.6, -10]], EC = -8.2;
const mitad = (z0, z1, tapa, ri) => { const d = new Moto(), c = [0, -2.7]; d.extr(COLOR, vacia(CAJA, 3, 0.92, c), z0, z1, 0.15);
  const p = conHuecos(contorno(CAJA, 3), hueco(ri), hueco(2.6, 0, EC)); d.extr(COLOR, p, tapa, tapa + 1, 0.2);
  for (const z of [z0 + 0.6, z1 - 0.6]) d.extr(COLOR, vacia(CAJA.map(([x, y]) => [x * 1.09, c[1] + (y - c[1]) * 1.06]), 3, 0.9, c), z - 0.6, z + 0.6, 0.1);
  for (const x of [-8.7, 8.7]) for (const y of [-8, -3, 2]) d.caja(COLOR, [0.7, 0.6, z1 - z0 - 2], [x * 1.01, y, (z0 + z1) / 2]);
  for (let i = 1; i < 5; i++) d.caja(COLOR, [15, 0.6, 0.6], [0, 9.1, z0 + (z1 - z0) * i / 5]); return d; };
export const jpCajaDel = () => mitad(-57, -35.2, -36.4, 3.6);
export const jpCajaTras = () => { const d = mitad(-79, -57.2, -79, 3.4), s = conHuecos(circulo(10.4), hueco(5)); return d.extr(COLOR, s, -80.4, -79, 0.2, 40).cil(COLOR, 2, 6, [8.6, 3, -70], 'x', 20); };
export const jpEje = (tramos, z0, estrias = []) => { // tramos [radio, largo] hacia atras; estrias [z, largo, radio]
  const d = new Moto(); let z = z0; for (const [r, l] of tramos) { d.cil(J.aceroPulido, r, l, [0, 0, z - l / 2], 'z', 32); z -= l; } for (const [a, l, r] of estrias) d.engrane(J.aceroPulido, 26, r, a - l, a, [0, 0], r * 0.5, { alto: 0.18 }); return d; };
export function jpEngraneCaja(n, r, l, ri, dientes) { // helicoidal, con el conico dentado del sincronizador
  const d = redonda(), k = 6; for (let i = 0; i < k; i++) d.en([0, 0, -l * (i + 1) / k], [0, 0, i * 260 / n / k], (q) => q.engrane(J.hierro, n, r, 0, l / k + 0.01, [0, 0], ri, { alto: 0.42 }));
  if (dientes) { const z = dientes > 0 ? 0 : -l, s = Math.sign(dientes); d.engrane(J.acero, 42, 3.5, Math.min(z, z + s * 0.4), Math.max(z, z + s * 0.4), [0, 0], ri, { alto: 0.3, recto: false }).torno(J.aceroPulido, [[ri, z], [3, z + s * 0.4], [2.7, z + s * 1], [ri, z + s * 1]], [0, 0, 0], 'z', 40); } return d;
}
export const jpContraeje = (ruedas, z0, z1) => { const d = redonda(); d.cil(J.aceroPulido, 1.5, z0 - z1, [0, 0, (z0 + z1) / 2], 'z', 28); for (const [n, r, z, l] of ruedas) d.unir(jpEngraneCaja(n, r, l, 1), new THREE.Matrix4().makeTranslation(0, 0, z)); return d; };
export const jpCubo = () => { const d = redonda(); d.engrane(J.acero, 42, 3.5, -0.8, 0.8, [0, 0], 1.7, { alto: 0.3 }); return d; };
export const jpManguito = () => { const d = redonda(); return d.torno(J.aceroPulido, [[3.75, -1.3], [4.7, -1.3], [4.7, -0.5], [4.2, -0.5], [4.2, 0.5], [4.7, 0.5], [4.7, 1.3], [3.75, 1.3], [3.75, -1.3]], [0, 0, 0], 'z', 52); };
export const jpAnilloSincro = () => { const d = redonda(); d.torno(J.laton, [[3.1, -0.35], [3.65, -0.35], [3.65, 0.1], [3.4, 0.35], [2.9, 0.35], [3.1, -0.35]], [0, 0, 0], 'z', 48); for (let i = 0; i < 36; i++) d.caja(J.laton, [0.3, 0.22, 0.34], [...polar(3.72, i * TAU / 36), -0.16], [0, 0, i * 10]); return d; };
export const jpHorquilla = (lado = 1) => { // abraza el manguito; el vastago sube hasta la barra
  const d = new Moto(), s = new THREE.Shape(); s.absarc(0, 0, 5.7, rad(-8), rad(188), false); s.absarc(0, 0, 4.4, rad(188), rad(-8), true); d.extr(J.hierro, s, -0.42, 0.42, 0.1, 26);
  lados((k) => d.caja(J.laton, [1.1, 1.8, 0.8], [k * 4.8, -0.6, 0])); return d.suave(J.hierro, [3, 3, 1], [lado * 2, 6, 0], 0.3).buje(J.hierro, 1.6, 0.8, -1.5, 1.5, [lado * 3, 7]); };
export const jpPalanca = () => new Moto().tubo(J.cuadro, [[0, 0, 0], [0.4, 5, 0], [-2, 13, 0.4], [-5, 22, 1], [-5.4, 27, 1.2]], 0.75, 40, 14).geo(J.aceroPulido, new THREE.SphereGeometry(1.6, 24, 16), [0, 1, 0]);

// ---------- Transferencia de dos velocidades ----------
export const SALIDA = [17, -8.6];                 // eje de la salida delantera, a la izquierda
const TRANSF = [[-9.6, 4], [-6, 9.4], [6, 9.4], [11, 5], [21.4, -1], [24, -8], [21, -14.4], [13, -15], [3, -10], [-6, -9.4], [-9.6, -4]];
const cajaT = (z0, z1, tapa, r1, r2) => { const d = new Moto(), c = [6, -2]; d.extr(COLOR, vacia(TRANSF, 3.4, 0.93, c), z0, z1, 0.15).extr(COLOR, conHuecos(contorno(TRANSF, 3.4), hueco(r1), hueco(r2, ...SALIDA)), tapa, tapa + 1, 0.2);
  const borde = z0 < -92 ? z1 - 0.7 : z0 + 0.7; d.extr(COLOR, vacia(TRANSF.map(([x, y]) => [c[0] + (x - c[0]) * 1.07, c[1] + (y - c[1]) * 1.09]), 3.6, 0.88, c), borde - 0.7, borde + 0.7, 0.1);
  for (const [x, y] of TRANSF) d.cil(COLOR, 1.1, 2.4, [c[0] + (x - c[0]) * 1.03, c[1] + (y - c[1]) * 1.05, borde], 'z', 14).perno([c[0] + (x - c[0]) * 1.03, c[1] + (y - c[1]) * 1.05, borde - 1.2], '-z', 0.42);
  for (const x of [-4, 0, 4, 8, 12, 16]) d.caja(COLOR, [0.6, 0.7, z1 - z0], [x, x > 6 ? 9.3 - (x - 6) * 0.56 : 9.5, (z0 + z1) / 2]); return d; };
export const jpTransfDel = () => cajaT(-92, -80.6, -81.6, 4.4, 3.6).buje(COLOR, 4.6, 3.6, -80.6, -77.4, SALIDA).buje(COLOR, 10, 9.2, -80.8, -80.4);
export const jpTransfTras = () => cajaT(-104, -92.2, -104, 3.8, 3).buje(COLOR, 4.8, 3.8, -110, -104).torno(COLOR, [[3.8, -106], [0, -106]], [...SALIDA, 0], 'z', 32);
export const jpCadenaTransf = () => new Moto().cadena(J.acero, lazo([[0, 0, 5, 1], [...SALIDA, 5, 1]].reverse()), 64, 0, 2.8, 0.8, 0.26);
export const jpCorona = (r, l, n = 48) => { const d = redonda(); d.buje(J.hierro, r + 0.8, r, -l, 0); for (let i = 0; i < n; i++) d.caja(J.hierro, [0.4, 0.34, l], [...polar(r - 0.12, i * TAU / n), -l / 2], [0, 0, i * 360 / n]); return d; };
export const jpPortaSatelites = (rs, rp, l, n = 6) => { const d = redonda(), rm = rs + rp; for (const z of [0.4, -l - 0.4]) d.extr(J.oscuroMetal, conHuecos(circulo(rm + rp * 0.5), hueco(rs * 0.8)), z - 0.35, z + 0.35, 0, 40); for (let i = 0; i < n; i++) { const p = polar(rm, i * TAU / n); d.engrane(J.aceroPulido, 15, rp, -l, 0, p, rp * 0.4, { alto: 0.26 }).cil(J.acero, rp * 0.4, l + 1.8, [...p, -l / 2], 'z', 14); } return d; };
export const jpBridaYugo = (r = 4.6) => { const d = new Moto(); d.cil(J.hierro, r, 1, [0, 0, 0], 'z', 36).cil(J.hierro, 2.5, 4.6, [0, 0, -2.4], 'z', 30).cil(J.zinc, 1.6, 1.2, [0, 0, 1], 'z', 6); for (let i = 0; i < 4; i++) d.perno([...polar(r * 0.78, i * TAU / 4 + 0.78), 0.5], '+z', 0.5); return d; };

// ---------- Ejes rigidos. z a lo largo del eje, + a la derecha; x + adelante ----------
export function jpCarcasaEje(zc, dir, R, rt, largo, frontal) { // la nariz del piñon mira hacia dir
  const d = new Moto(), H = J.chasis;
  d.torno(H, [[R + 0.6, -5.6], [R + 0.6, -4.8], [R, -4.8], [R, 0], [R * 0.82, 4], [R * 0.52, 8], [4.6, 15], [4.6, 18.4], [3.6, 18.4], [3.6, 14], [R * 0.44, 7.4], [R * 0.74, 3.4], [R * 0.92, 0], [R * 0.92, -5.6], [R + 0.6, -5.6]].map(([r, h]) => [r, h * dir]), [0, 0, zc], 'x', 48);
  lados((s) => { const a = zc + s * R * 0.8, b = s * largo; d.torno(H, [[6, a], [4.6, a + s * 5], [rt + 0.3, a + s * 7]], [0, 0, 0], 'z', 36).torno(H, [[rt, a], [rt, b]], [0, 0, 0], 'z', 36).torno(H, [[rt - 0.6, a], [rt - 0.6, b], [rt, b]], [0, 0, 0], 'z', 36); });
  for (let i = 0; i < 5; i++) d.en([0, 0, zc], [i * 72 + 18, 0, 0], (q) => q.en([8.4 * dir, 6.4, 0], [0, 0, -32 * dir], (w) => w.caja(H, [11, 0.8, 0.7], [0, 0.6, 0])));
  lados((s) => {
    if (frontal) { // horquilla para las rotulas
      const c = (y, x0, x1, z0, z1) => [[x0, y, s * z0], [x1, y, s * z0], [x1, y, s * z1], [x0, y, s * z1]];
      d.piel(H, [c(-14.4, -3.4, 3.4, 57, 65), c(-11, -3.6, 3.6, 55.5, 63), c(-5, -4.4, 4.4, 54, 58), c(5, -4.4, 4.4, 54, 58), c(11, -3.4, 3.4, 54.5, 61.6), c(13.4, -3, 3, 55.4, 63.4)]);
      d.torno(H, [[rt + 0.2, 52], [5, 55]].map(([r, z]) => [r, s * z]), [0, 0, 0], 'z', 36);
    } else d.extr(H, conHuecos(rect(12, 11, 2), hueco(rt - 0.4)), Math.min(s * largo, s * (largo - 1.4)), Math.max(s * largo, s * (largo - 1.4)), 0.1);
    // Asiento del resorte y soportes de los brazos
    const zr = s * (frontal ? 49 : 48); d.cil(H, 7.2, 0.8, [0, rt + 3.4, zr], 'y', 36).torno(H, [[3.4, rt + 3.4], [3.2, rt + 6.6], [0, rt + 6.8]], [0, 0, zr], 'y', 28).caja(H, [6, rt + 3, 6], [0, rt * 0.5 + 1.6, zr]);
    for (const k of [-3.4, 3.4]) d.caja(H, [9, 9, 0.7], [-2 * (frontal ? 1 : -1), -5.4, s * 40 + k]);
    if (!(frontal && s < 0)) for (const k of [-3, 3]) d.caja(H, [7, 9, 0.7], [-1.6 * (frontal ? 1 : -1), 6.6, s * 30 + k]);
    for (const k of [-2.6, 2.6]) d.caja(H, [frontal ? 22 : 12, 6, 0.6], [frontal ? -13 : -8.4, -3, s * 51 + k]);
  });
  if (frontal) d.suave(H, [6, 6, 5], [-1.6, R * 0.92, zc - 4], 1).caja(H, [15, 9, 0.7], [7, 4.6, 34]).caja(H, [15, 9, 0.7], [7, 4.6, 39.6]);
  else d.caja(H, [5, 16, 0.7], [-5.4, 7, -33]).caja(H, [5, 16, 0.7], [-5.4, 7, -38.6]);
  return d;
}
export function jpTapaEje(R, dir) { // tapa de lamina estampada con diez pernos
  const d = new Moto(), c = (x, k) => vuelta(44, (a) => [x * dir, Math.sin(a) * (R + 0.6) * k, Math.cos(a) * (R + 0.6) * k]);
  d.piel(J.cuadro, [c(-5.7, 1), c(-6.4, 1), c(-6.7, 0.84), c(-9, 0.8), c(-11.4, 0.6), c(-12.2, 0.3), c(-12.2, 0.02)]);
  for (let i = 0; i < 10; i++) d.perno([-6.5 * dir, ...polar(R * 0.96, i * TAU / 10 + 0.16)], dir > 0 ? '-x' : '+x', 0.5); return d.perno([-11.9 * dir, 1.2, 4], dir > 0 ? '-x' : '+x', 0.9);
}
export function jpCajaDif(r) { const d = redonda(), s = conHuecos(contorno([[-r, -r], [r, -r], [r, r], [-r, r]], r * 0.5), hueco(r * 0.7)); d.extr(J.hierro, s, -r * 0.7, r * 0.7, 0.4); d.extr(J.hierro, conHuecos(circulo(r * 1.36), hueco(2)), -r * 0.92, -r * 0.7, 0.1, 40); return d.buje(J.hierro, 3, 2, -r * 1.75, -r * 0.9).buje(J.hierro, r * 0.9, 2, r * 0.7, r * 0.95).buje(J.hierro, 3, 2, r * 0.95, r * 1.75); }
export function jpPinon(n, r, l) { // piñon conico con su eje; la cabeza en 0 y el eje hacia +z
  const d = redonda(), an = (k, z) => vuelta(n * 4, (a, i) => [...polar(r * k + (i % 4 < 2 ? 0.34 : -0.34) * k, a + z * 0.09), z]); d.piel(J.aceroPulido, [an(0.62, 0), an(0.8, 1.9), an(1, 3.8)]);
  return d.cil(J.aceroPulido, 2, 4, [0, 0, 5.6], 'z', 28).cil(J.aceroPulido, 1.6, l - 7, [0, 0, 7 + (l - 7) / 2], 'z', 28).engrane(J.aceroPulido, 24, 1.62, l - 4, l, [0, 0], 0.8, { alto: 0.16 });
}
export const jpSemieje = (z0, z1, punta) => { // semieje frontal: estrias adentro y horquilla afuera
  const d = new Moto(), s = Math.sign(z1 - z0), l = Math.abs(z1 - z0); d.cil(J.aceroPulido, 1.5, l, [0, 0, (z0 + z1) / 2], 'z', 28).engrane(J.aceroPulido, 27, 1.62, Math.min(z0, z0 + s * 5), Math.max(z0, z0 + s * 5), [0, 0], 0.7, { alto: 0.16 });
  if (punta) d.unir(horquillaCruz(0), new THREE.Matrix4().makeScale(1, 1, s).setPosition(0, 0, z1)); return d; };
const horquillaCruz = (g) => { const d = new Moto(); return d.en([0, 0, 0], [0, 0, g], (q) => { q.cil(J.hierro, 2.6, 2, [0, 0, 0.4], 'z', 28); lados((k) => q.suave(J.hierro, [2.6, 1.7, 5.6], [0, k * 3, 3.4], 0.5).en([0, 0, 5.5], [0, 0, 0], (w) => w.buje(J.hierro, 1.6, 1.1, k > 0 ? 2.2 : -3.8, k > 0 ? 3.8 : -2.2, [0, 0], 'y'))); }); };
export const jpPuntaEje = par(() => { const d = new Moto(); d.unir(horquillaCruz(90), new THREE.Matrix4().makeRotationY(Math.PI).setPosition(0, 0, 66)); return d.cil(J.aceroPulido, 2.1, 6, [0, 0, 69], 'z', 28).cil(J.aceroPulido, 1.6, 13, [0, 0, 77], 'z', 28).engrane(J.aceroPulido, 32, 1.7, 72, 80, [0, 0], 0.8, { alto: 0.16 }); });
export const jpCruceta = () => { const d = new Moto(); for (const e of ['x', 'y']) { d.cil(J.aceroPulido, 0.8, 7.4, [0, 0, 0], e, 18); lados((k) => d.cil(J.zinc, 1.12, 1.5, e === 'x' ? [k * 3, 0, 0] : [0, k * 3, 0], e, 20)); } return d; };
export const jpSemiejeTras = par(() => { const d = new Moto(); d.cil(J.aceroPulido, 1.75, 66, [0, 0, 43], 'z', 30).engrane(J.aceroPulido, 30, 1.85, 9, 15, [0, 0], 0.8, { alto: 0.18 }).torno(J.hierro, [[1.7, 73], [3.6, 75], [3.6, 79], [8.2, 80.4], [8.2, 82.2], [3.5, 82.2], [3.5, 83.6], [0, 83.6]], [0, 0, 0], 'z', 44); for (let i = 0; i < 5; i++) d.cil(J.zinc, 0.65, 4.6, [...polar(6.35, i * TAU / 5 + Math.PI / 2), 84.4], 'z', 12); return d; });
