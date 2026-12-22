// Sistema de enfriamiento: unidad, evaporador, aire y tablero de control. Compresor por dentro.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { conHuecos, contorno, hueco, polar, rect } from './../moto/forma.js';
import { R, Refri, etiqueta, serpentin, signos, veces } from './medidas.js';

// ---------- Compartimiento de la maquina ----------
export function rfBaseUnidad() {
  const d = new Refri();
  d.placa(R.galvanizado, conHuecos(rect(88, 23, 1), rect(16, 12, 1, -12, 0)), 0, 0.3);
  signos((s) => d.caja(R.galvanizado, [88, 1.4, 0.3], [0, 0.7, s * 11.4]));
  signos((s) => signos((q) => d.cil(R.galvanizado, 1, 0.5, [26 + s * 7, 0.4, q * 6], 'y', 20)));
  return d;
}
export function rfRielUnidad() { const d = new Refri(); d.perfil(R.galvanizado, [[-1.3, 0], [1.3, 0], [1.3, 0.3], [-1, 0.3], [-1, 1.2], [-1.3, 1.2]], -44, 44); for (const x of [-42, 0, 42]) d.perno([x, 0.3, 0.3], '+y', 0.36); return d; }
export function rfAmortiguador() { return new Refri().torno(R.hule, [[0.5, 0], [1.4, 0], [1.4, 0.7], [0.95, 0.9], [0.95, 1.3], [1.4, 1.5], [1.4, 2.1], [0.5, 2.1], [0.5, 0]], [0, 0, 0], 'y', 26).cil(R.aceroPulido, 0.42, 2.8, [0, 1.3, 0], 'y', 14); }
export function rfCondensador() {
  const d = new Refri();
  veces(5, (k) => {
    const y = -6 + k * 3;
    d.tubo(R.negro, serpentin(8, 21, 2.3, (a, b) => [a, y, -8 + b]), 0.32, 190, 6);
    veces(15, (i) => d.caja(R.negro, [0.14, 0.14, 17.4], [-10.5 + i * 1.5, y + 0.4, 0]));
    if (k < 4) { d.tubo(R.negro, [[-10.5, y, 8.1], [-12.6, y + 0.6, 8.1], [-12.6, y + 2.4, -8], [-10.5, y + 3, -8]], 0.32, 26, 6); }
  });
  signos((s) => d.caja(R.galvanizado, [0.2, 14.6, 1.6], [s * 7, 0, 8.9]));
  return d;
}
export function rfSoporteVentilador() { // eje x, mira al condensador
  const d = new Refri();
  d.en([0, 0, 0], [0, 90, 0], (q) => { q.extr(R.galvanizado, conHuecos(rect(21, 17.4, 1), hueco(7.6)), -0.15, 0.15).aro(R.galvanizado, 7.7, 0.3, [0, 0, 0], 'z', 44); });
  veces(3, (i) => { const [y, z] = polar(5, i * 2.094 + 0.5); d.en([1.2, y, z], [(i * 120 + 28), 0, 0], (q) => q.caja(R.galvanizado, [0.2, 0.9, 6], [0, 0, 0])); });
  return d.aro(R.galvanizado, 2.2, 0.25, [1.2, 0, 0], 'x', 30);
}
export function rfMotorVentilador() { // eje x
  return new Refri().cil(R.grafito, 2.1, 3.4, [0, 0, 0], 'x', 30).cil(R.galvanizado, 2.15, 1.2, [0.9, 0, 0], 'x', 30).cil(R.aceroPulido, 0.25, 6, [-1.8, 0, 0], 'x', 12).suave(R.blanco, [1.6, 1.4, 2], [0.4, -2.2, 0], 0.15);
}
export function rfAspa(r, eje = 'x', n = 5) {
  const d = new Refri();
  return d.en([0, 0, 0], eje === 'x' ? [0, 0, 90] : [90, 0, 0], (q) => q.ventilador(r * 2, 3.4, [0, 0, 0], { marco: false, aspas: n }));
}
export function rfDeflector(w, h) { return new Refri().suave(R.grafito, [w, h, 0.3], [0, 0, 0], 0.1).suave(R.grafito, [w, 0.3, 2], [0, h / 2, -0.9], 0.1).perno([w * 0.4, h * 0.3, 0.1], '+z', 0.36).perno([-w * 0.4, h * 0.3, 0.1], '+z', 0.36); }
export function rfCharolaEvap() { return new Refri().bandeja(R.negro, [31, 2, 20], 0.25, { borde: 0.5 }); }
export function rfSecador() { // filtro deshidratador, eje x
  return new Refri().torno(R.cobre, [[0.3, -5.4], [0.3, -4.4], [1.1, -3.4], [1.1, 3.4], [0.2, 4.6], [0.2, 5.6]], [0, 0, 0], 'x', 28).caja(R.zinc, [0.8, 2.6, 0.1], [0, 0.6, -1.1]);
}
export function rfArranque() { // rele PTC y protector termico, sobre los bornes del compresor
  const d = new Refri().suave(R.negro, [2.4, 5.4, 4.8], [0, 0, 0], 0.4).cil(R.negro, 1.4, 1.2, [-1.5, 1, 0], 'x', 24).cil(R.niquel, 0.9, 0.1, [-2.15, 1, 0], 'x', 20);
  return d.caja(R.niquel, [0.8, 0.7, 0.1], [-1.4, -1.6, 1.2]).caja(R.niquel, [0.8, 0.7, 0.1], [-1.4, -1.6, -1.2]);
}
export function rfRetenArranque() { return new Refri().tubo(R.aceroPulido, [[1.6, 2.6, -2.9], [-1.4, 3, -2.7], [-1.6, 3, 0], [-1.4, 3, 2.7], [1.6, 2.6, 2.9]], 0.14, 40, 6); }
export function rfCapacitor() { const d = new Refri().suave(R.blanco, [5.4, 4, 2.4], [0, 0, 0], 0.4).caja(R.niquel, [0.1, 1, 0.6], [-1, 2.4, 0]).caja(R.niquel, [0.1, 1, 0.6], [1, 2.4, 0]); return d.lamina(etiqueta('capacitor', 256, 160, '#eceeec', [['CAPACITOR', 40], ['MARCHA', 40]]), 4.4, 2.6, [0, 0, -1.22], '-z'); }
export function rfCajaControl() { const d = new Refri(); d.en([0, 0, 0], [-90, 0, 0], (q) => q.bandeja(R.negro, [12, 5, 14], 0.25, { borde: 0 })); d.cajas = [[0, 0, -2.5, 12, 14, 5]]; return d; }
export function rfTarjeta() {
  const d = new Refri().caja(R.tarjeta, [10.6, 12.6, 0.18], [0, 0, 0]);
  d.suave(R.negro, [3.2, 3.2, 2], [-3, 3.6, -1], 0.1);                               // transformador
  veces(4, (i) => d.suave(i % 2 ? R.azul : R.negro, [1.6, 2, 1.5], [0.4 + i * 1.3 - 0.4, 4.4, -0.8], 0.08));   // reles
  veces(3, (i) => d.cil(R.negro, 0.55, 1.8, [-4 + i * 1.5, -0.4, -0.9], 'z', 16).cil(R.aluminio, 0.45, 0.05, [-4 + i * 1.5, -0.4, -1.82], 'z', 14));
  d.caja(R.chip, [1.7, 1.7, 0.2], [2, 0, -0.2]).caja(R.chip, [1, 0.7, 0.2], [3.8, -2, -0.2]);
  veces(5, (i) => d.suave(R.blanco, [1.6, 1, 1], [-4 + i * 2, -5.4, -0.6], 0.08));
  veces(14, (i) => d.caja(i % 3 ? R.negroMate : R.naranja, [0.36, 0.18, 0.14], [-1.6 + (i % 7) * 0.8, -2.4 - Math.floor(i / 7) * 0.8, -0.16]));
  return d;
}
export function rfTapaControl() { const d = new Refri().suave(R.negro, [12.6, 14.6, 0.5], [0, 0, 0], 0.2); return d.lamina(impreso('rf-diagrama', 256, 300, (c) => { c.fillStyle = '#eef0ee'; c.fillRect(0, 0, 256, 300); texto(c, 'DIAGRAMA', 128, 28, 26, '#222', { alinear: 'center' }); c.strokeStyle = '#444'; c.lineWidth = 2; for (let i = 0; i < 8; i++) { c.strokeRect(24 + (i % 2) * 110, 54 + i * 28, 60, 16); c.beginPath(); c.moveTo(84, 62 + i * 28); c.lineTo(230, 62 + i * 28); c.stroke(); } }), 8, 9.4, [0, 0.4, -0.26], '-z'); }
export function rfTapaUnidad() {
  const d = new Refri(), h = [];
  veces(9, (i) => signos((s) => h.push(rect(11, 0.9, 0.4, -14 + s * 7, -6.6 + i * 1.7))));
  veces(7, (i) => h.push(rect(16, 0.9, 0.4, 26, -5 + i * 1.7)));
  d.extr(R.galvanizado, conHuecos(rect(88.6, 22.6, 0.8), ...h), -0.15, 0.15);
  for (const x of [-42.6, -21, 6, 42.6]) signos((s) => d.perno([x, s * 10.4, -0.15], '-z', 0.42));
  return d;
}
export function rfTuboProceso() { return new Refri().tubo(R.cobre, [[0, 0, 0], [0, 1.4, -0.6], [0, 3.4, -1], [0, 5.4, -1]], 0.3, 26, 8).caja(R.cobre, [0.75, 0.9, 0.2], [0, 5.7, -1]); }

// ---------- Evaporador y aire ----------
export function rfEvaporador() {
  const d = new Refri();
  signos((s) => d.tubo(R.aluminio, serpentin(9, 25, 4, (a, b) => [a, -16 + b, s * 1.5]), 0.42, 190, 7));
  veces(34, (i) => d.caja(R.aluminio, [0.06, 33, 5.2], [-12 + i * 24 / 33, 0, 0]));
  signos((s) => d.caja(R.aluminio, [0.2, 35, 5.4], [s * 12.7, 0, 0]));
  d.tubo(R.aluminio, [[-13.9, 16, -1.5], [-14.4, 17, 0], [-13.9, 16, 1.5]], 0.42, 14, 7).cil(R.aluminio, 1.2, 6, [9.4, 18.6, 0], 'x', 22);
  return d;
}
export function rfResistencia() { // calentador de deshielo: tubo en forma de U alrededor del evaporador
  const d = new Refri();
  d.tubo(R.oscuroMetal, [[-13.4, 18, 0], [-13.4, 4, 0], [-13.4, -16, 0], [-12.4, -18.4, 0], [-9, -18.8, 0], [0, -18.8, 0.6], [9, -18.8, 0], [12.4, -18.4, 0], [13.4, -16, 0], [13.4, 4, 0], [13.4, 18, 0]], 0.36, 120, 9);
  signos((s) => d.cil(R.hule, 0.6, 2, [s * 13.4, 18.8, 0], 'y', 16).tubo(R.rojo, [[s * 13.4, 19.6, 0], [s * 12.6, 21.4, 0.4], [s * 10, 22, 0.8]], 0.13));
  return d;
}
export function rfFusible() { return new Refri().cil(R.blancoP, 0.7, 3.2, [0, 0, 0], 'x', 18).tubo(R.naranja, [[-1.5, 0, 0], [-3, 0.4, 0], [-4, 1.4, 0]], 0.12).tubo(R.naranja, [[1.5, 0, 0], [3, 0.4, 0], [4, 1.4, 0]], 0.12); }
export function rfSonda() { return new Refri().tubo(R.aluminio, [[-3, 0, 0], [-1, 0.2, 0], [0, 0, 0], [0.2, -1.6, 0], [0.2, -6, 0]], 0.3, 40, 8).extr(R.aluminio, contorno([[-4.4, -0.5], [-2.6, -0.5], [-2.6, 0.5], [-4.4, 0.5]], 0.2), -0.6, 0.6); }
export function rfCharolaDeshielo() { // escudo termico y charola con caida hacia el desague
  const d = new Refri();
  d.perfil(R.aluminio, [[-3.6, 1.4], [-3.4, 1.4], [-0.9, -0.6], [0.9, -0.6], [3.4, 1.4], [3.6, 1.4], [1, -0.8], [-1, -0.8]], -15.4, 15.4);
  signos((s) => d.perfil(R.aluminio, [[-3.6, 1.4], [3.6, 1.4], [1, -0.8], [-1, -0.8]], s * 15.4 - 0.1, s * 15.4 + 0.1));
  return d.cil(R.negroMate, 0.9, 0.1, [-4.5, -0.56, 0], 'y', 20);
}
export function rfVoluta() { // placa que guia el aire del ventilador
  const d = new Refri();
  d.extr(R.espuma, conHuecos(rect(29, 17, 1), hueco(6.6)), -0.5, 0.5).aro(R.blancoP, 6.8, 0.45, [0, 0, 0.5], 'z', 44);
  return d.caja(R.espuma, [29, 1, 3], [0, -8, -1.8]);
}
export function rfSoporteVoluta() { const d = new Refri(); d.extr(R.blancoP, conHuecos(rect(20, 2.4, 0.6), hueco(0.3, -8.6), hueco(0.3, 8.6)), -0.2, 0.2); signos((s) => d.caja(R.blancoP, [0.4, 2.2, 3], [s * 5, 0, -1.4])); return d; }
export function rfMotorEvap() { // eje z
  return new Refri().cil(R.grafito, 1.9, 2.8, [0, 0, 0], 'z', 30).cil(R.galvanizado, 1.95, 0.9, [0, 0, -0.7], 'z', 30).cil(R.aceroPulido, 0.22, 4.6, [0, 0, 2], 'z', 12).suave(R.blanco, [1.6, 1.2, 1.4], [0, -2.1, 0], 0.15);
}
export function rfRetenMotor() { const d = new Refri().aro(R.aceroPulido, 2.1, 0.16, [0, 0, 0], 'z', 34); veces(3, (i) => { const a = 30 + i * 120; d.en([0, 0, 0], [0, 0, a], (q) => q.caja(R.aceroPulido, [4, 0.7, 0.14], [4, 0, 0])); }); return d; }
export function rfGoma() { return new Refri().torno(R.hule, [[0.3, -0.6], [0.9, -0.6], [0.9, -0.2], [0.6, -0.1], [0.6, 0.1], [0.9, 0.2], [0.9, 0.6], [0.3, 0.6], [0.3, -0.6]], [0, 0, 0], 'z', 22); }
export function rfTapaEvap() {
  const d = new Refri(), h = [];
  veces(4, (i) => h.push(rect(17, 1, 0.45, 0, 24 + i * 1.9)));
  veces(3, (i) => h.push(rect(24, 0.9, 0.4, 0, -29.4 + i * 1.7)));
  d.extr(R.blancoP, conHuecos(rect(31, 63, 0.8), ...h), -0.4, 0.4, 0.15);
  veces(5, (i) => d.suave(R.blancoP, [0.8, 40, 0.5], [-12 + i * 6, -2, 0.4], 0.2));
  for (const y of [-22, 0, 20.6]) signos((s) => d.perno([s * 14.2, y, 0.4], '+z', 0.34));
  return d;
}
export function rfDucto() {
  const d = new Refri().suave(R.blancoP, [8.8, 66, 4.6], [0, 0, 0], 0.6);
  veces(4, (i) => veces(3, (k) => d.caja(R.grafito, [6, 0.5, 0.08], [0, 26 - i * 16 - k * 1.1, 2.32])));
  return d.suave(R.espuma, [5, 6, 4], [0, -30.6, -0.4], 0.3);
}
export function rfEmpaque(w, h) { return new Refri().extr(R.espuma, conHuecos(rect(w, h, 0.6), rect(w - 1.6, h - 1.6, 0.4)), -0.25, 0.25); }

// ---------- Compresor por dentro. y = 0 es el fondo de la carcasa. ----------
// Perfil con mas puntos, para que la chapa embutida se vea redonda.
const curvo = (pts) => new THREE.SplineCurve(pts.map((p) => new THREE.Vector2(...p))).getPoints(30).map((p) => [Math.max(0, p.x), p.y]);
export function rfCarcasaInf() {
  const d = new Refri();
  d.tornoSuave(R.carcasa, curvo([[0, 0.3], [4, 0.3], [7, 0.9], [8.5, 2.6], [8.8, 4.6], [8.8, 8.6]]), [0, 0, 0], 'y', 60).torno(R.carcasa, [[8.8, 8.6], [9.1, 8.6], [9.1, 9.1], [8.6, 9.1], [8.6, 5]], [0, 0, 0], 'y', 60);
  signos((s) => d.placa(R.carcasa, conHuecos(contorno([[-8, 5], [8, 5], [8, 8], [-8, 8]].map(([x, z]) => [x, z * s]), 0.8), hueco(0.7, -7, 6.4 * s), hueco(0.7, 7, 6.4 * s)), 0, 0.35));
  d.cil(R.cobre, 0.45, 2.4, [-2.4, 6.6, -9.4], 'z', 18).cil(R.cobre, 0.32, 2.4, [2.4, 6.6, -9.4], 'z', 18).cil(R.cobre, 0.32, 2.2, [5.6, 6.6, -7.8], 'z', 18);
  d.caja(R.carcasa, [0.8, 5, 5], [-8.6, 6, 0]);
  d.cajas = [[0, 0.6, 0, 16, 1, 16], [0, 5, 8.4, 12, 8, 0.8], [0, 5, -8.4, 12, 8, 0.8], [8.4, 5, 0, 0.8, 8, 12], [-8.4, 5, 0, 0.8, 8, 12]];
  return d;
}
export function rfCarcasaSup() {
  const d = new Refri().tornoSuave(R.carcasa, curvo([[8.8, 9.1], [8.7, 12.4], [7.8, 14.9], [5, 16.6], [2, 17], [0, 17.05]]), [0, 0, 0], 'y', 60).torno(R.carcasa, [[8.8, 9.1], [9.1, 9.1], [9.1, 9.5], [8.8, 9.5]], [0, 0, 0], 'y', 60);
  d.lamina(etiqueta('compresor', 512, 300, '#eef0ef', [['COMPRESOR HERMÉTICO', 38], ['115-127 V  60 Hz', 38], ['R600a', 60, '#a3131c']]), 5.4, 3.2, [0, 17.09, 0], '+y');
  d.cajas = [[0, 16, 0, 11, 1.6, 11], [0, 12, 8.4, 12, 6, 0.8], [0, 12, -8.4, 12, 6, 0.8], [8.4, 12, 0, 0.8, 6, 12], [-8.4, 12, 0, 0.8, 6, 12]];
  return d;
}
export function rfBornes() { const d = new Refri().cil(R.acero, 1.5, 0.3, [0, 0, 0], 'x', 26); for (const [y, z] of [[0.6, 0], [-0.4, 0.6], [-0.4, -0.6]]) d.cil(R.porcelana, 0.32, 0.5, [0, y, z], 'x', 14).cil(R.niquel, 0.14, 2.4, [0, y, z], 'x', 10); return d; }
export function rfAceite() { return new Refri().tornoSuave(R.aceite, [[0, 0.5], [5, 0.6], [7.6, 1.5], [8.1, 2.4], [0, 2.4]], [0, 0, 0], 'y', 48); }
export function rfResorteComp() { return new Refri().resorte(R.aceroPulido, 0.75, 0, 2.6, 5, 0.14).cil(R.blancoP, 0.55, 0.9, [0, 2.4, 0], 'y', 16).cil(R.acero, 0.5, 0.8, [0, 0.3, 0], 'y', 16); }
export function rfEstator() {
  const d = new Refri();
  const forma = conHuecos(contorno([[-6, -5], [-5, -6], [5, -6], [6, -5], [6, 5], [5, 6], [-5, 6], [-6, 5]], 0.6), hueco(3.45));
  veces(9, (i) => d.placa(i % 2 ? R.hierro : R.galvanizado, forma, i * 0.4, i * 0.4 + 0.4));
  veces(24, (i) => { const [x, z] = polar(3.75, i / 24 * Math.PI * 2); d.caja(R.hule, [0.24, 3.7, 0.24], [x, 1.8, z]); });
  for (const y of [-0.55, 4.15]) { d.aro(R.bobinado, 4.5, 0.62, [0, y, 0], 'y', 44); veces(4, (i) => { const [x, z] = polar(4.5, i * Math.PI / 2 + 0.4); d.en([x, y, z], [0, -i * 90 - 23, 0], (q) => q.caja(R.blancoP, [1.4, 1.36, 0.3], [0, 0, 0])); }); }
  return d;
}
export function rfRotor() { return new Refri().buje(R.hierro, 3.3, 1.02, 0, 3.6, [0, 0], 'y').buje(R.aluminio, 3.2, 1.7, -0.45, 0, [0, 0], 'y').buje(R.aluminio, 3.2, 1.7, 3.6, 4.05, [0, 0], 'y'); }
export function rfCiguenalComp() { // la excentrica mueve la biela
  const d = new Refri().torno(R.aceroPulido, [[0, 0], [1, 0], [1, 7.6], [2.1, 7.6], [2.1, 8.2], [0, 8.2]], [0, 0, 0], 'y', 32);
  d.extr(R.hierro, contorno([[-2.2, 8.2], [1, 8.2], [1, 9], [-2.2, 9]], 0.2), -1.7, 1.7).cil(R.aceroPulido, 0.85, 2.2, [1.05, 9.6, 0], 'y', 24);
  veces(18, (i) => { const a = i * 0.5; d.caja(R.oscuroMetal, [0.12, 0.2, 0.12], [Math.cos(a) * 1, 1 + i * 0.32, Math.sin(a) * 1]); });
  return d;
}
export function rfBombaAceite() { return new Refri().torno(R.acero, [[0.3, -2.4], [0.7, -1.6], [1, 0], [0.85, 0], [0.55, -1.5], [0.2, -2.3]], [0, 0, 0], 'y', 24); }
export function rfBloque() {
  const d = new Refri();
  d.placa(R.fundicion, conHuecos(contorno([[-6.2, -5.4], [3, -5.4], [6.2, -3], [6.2, 3], [3, 5.4], [-6.2, 5.4]], 1.2), hueco(1.08)), 0, 1.1, 0.2);
  d.buje(R.fundicion, 1.9, 1.05, -2.6, 0, [0, 0], 'y');
  d.torno(R.fundicion, [[1.3, 3.1], [2.3, 3.1], [2.3, 6.2], [1.3, 6.2], [1.3, 3.1]], [0, 2.6, 0], 'x', 36).caja(R.fundicion, [3, 1.6, 4], [4.7, 0.9, 0]);
  signos((s) => signos((q) => d.buje(R.fundicion, 0.8, 0.35, -2.2, 0, [-4.6 * s, -4.4 * q], 'y')));
  return d;
}
export function rfPiston() { return new Refri().torno(R.fundicionClara, [[0.95, -1.3], [1.27, -1.3], [1.27, 1.3], [0, 1.3], [0, 0.9], [0.95, 0.9], [0.95, -1.3]], [0, 0, 0], 'x', 32).aro(R.oscuroMetal, 1.25, 0.05, [0.7, 0, 0], 'x', 32); }
export function rfBiela() { return new Refri().buje(R.aluminio, 1.35, 0.87, -0.7, 0.7, [0, 0], 'y').buje(R.aluminio, 0.75, 0.42, -0.6, 0.6, [2.9, 0], 'y').caja(R.aluminio, [1.4, 0.7, 0.75], [1.75, 0, 0]); }
export function rfPernoPiston() { return new Refri().buje(R.aceroPulido, 0.41, 0.2, -1.15, 1.15, [0, 0], 'y'); }
const placaCil = (...h) => conHuecos(rect(4.8, 4.6, 0.6), ...[[1.9, 1.8], [-1.9, 1.8], [1.9, -1.8], [-1.9, -1.8]].map(([x, y]) => hueco(0.28, x, y)), ...h);
const enX = (f) => new Refri().en([0, 0, 0], [0, 90, 0], f);  // el perfil mira hacia +x
export function rfJunta(b) { return enX((q) => q.extr(R.junta, placaCil(b ? rect(2.6, 1.3, 0.3, 0, 0.8) : hueco(1.32)), -0.06, 0.06)); }
export function rfLengueta(escape) { return enX((q) => q.extr(R.aceroPulido, escape ? contorno([[-0.4, -0.7], [0.4, -0.7], [0.3, 1.2], [-0.3, 1.2]], 0.25) : placaCil(contorno([[-1.1, -1], [-0.7, -1], [-0.7, 1.1], [0.7, 1.1], [0.7, -1], [1.1, -1], [1.1, 1.3], [-1.1, 1.3]], 0.1)), -0.03, 0.03)); }
export function rfPlacaValvulas() { return enX((q) => q.extr(R.acero, placaCil(hueco(0.35, 0, 0.7), hueco(0.28, 0, -0.7)), -0.17, 0.17)); }
export function rfCulataComp() { return enX((q) => { q.extr(R.aluminio, placaCil(), 0, 0.5).extr(R.aluminio, rect(3.4, 3.2, 0.6), 0.5, 1.2, 0.2); }); }
export function rfPernoCulata() { return new Refri().cil(R.acero, 0.24, 2.6, [-1.3, 0, 0], 'x', 12).perno([0, 0, 0], '+x', 0.36, R.acero); }
export function rfSilenciadorSuccion() { return new Refri().suave(R.blancoP, [2, 4.4, 3.4], [0, 0, 0], 0.6).suave(R.blancoP, [1.6, 1.2, 1.2], [-0.2, 2.4, 0.4], 0.3).cil(R.blancoP, 0.55, 1.4, [0, -0.6, -2.2], 'z', 18).caja(R.blancoP, [2.06, 0.14, 3.46], [0, 0.8, 0]); }
export function rfSilenciadorEscape() { return new Refri().tornoSuave(R.acero, [[0, 1.3], [1.1, 1.1], [1.5, 0], [1.5, -0.6]], [0, 0, 0], 'y', 32).cil(R.acero, 1.7, 0.2, [0, -0.7, 0], 'y', 32).perno([0, 1.3, 0], '+y', 0.36, R.acero); }
export function rfTuboEscape() { // da vueltas para no romperse con la vibracion
  const pts = [[1, 12.6, -4], [0.6, 13.3, -5.4]];
  veces(13, (i) => { const [x, z] = polar(7.6, -1.7 - i * 0.24); pts.push([x, 13, z]); });
  pts.push([0.4, 10.8, 8]);
  veces(13, (i) => { const [x, z] = polar(7.8, -4.58 + i * 0.24); pts.push([x, 8.7, z]); });
  pts.push([2.4, 7.4, -7.9], [2.4, 6.6, -8.2]);
  return new Refri().tubo(R.acero, pts.map((p) => new THREE.Vector3(...p)), 0.18, 170, 7);
}
export function rfTopeComp() { return new Refri().cil(R.hule, 0.5, 1.2, [0, 0, 0], 'y', 16).cil(R.acero, 0.28, 1.6, [0, 0, 0], 'y', 12); }
