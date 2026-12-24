// Sistema electrico de la Africa Twin. Cada pieza se dibuja en el origen, en su posicion natural.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, hueco, conHuecos } from './../moto/forma.js';
import { Moto, T } from './medidas.js';
import { lados } from './../apache/medidas.js';

const etiqueta = (clave, w, h, fondo, lineas) => impreso(`africa-e-${clave}`, w, h, (c) => {
  c.fillStyle = fondo; c.fillRect(0, 0, w, h);
  lineas.forEach(([t, tam, color = '#17191c'], i) => texto(c, t, w / 2, h * (i + 0.5) / lineas.length, tam, color, { alinear: 'center', peso: 800 }));
}, { roughness: 0.5 });

export function atBateria() { // iones de litio HY110: 12 V y 6 Ah
  const d = new Moto();
  d.suave(T.negro, [7.6, 7.4, 12.4], [0, -0.6, 0], 0.35).suave(T.azulHonda, [7.65, 1.2, 12.45], [0, 3.6, 0], 0.25);
  lados((s) => d.suave(T.hierro, [1.8, 1.2, 1.6], [2.2, 4.3, s * 4.9], 0.15).perno([2.2, 4.9, s * 4.9], '+y', 0.36).caja(s > 0 ? T.rojo : T.negroMate, [0.6, 0.1, 1.6], [0.4, 4.25, s * 4.9]));
  const m = etiqueta('bateria', 512, 300, '#f2f3f1', [['HY110', 100, '#1f4fa3'], ['12 V  6 Ah', 70], ['Li-ion', 66, '#4a4f54']]);
  return d.lamina(m, 9.6, 5.4, [-3.82, -0.6, 0], '-x').lamina(m, 9.6, 5.4, [3.82, -0.6, 0], '+x');
}
export function atCajaBateria(que) {
  const d = new Moto();
  if (que === 'tapa') return d.suave(T.plastico, [9.6, 0.6, 14.6], [0, 0, 0], 0.25).caja(T.plastico, [0.4, 2, 14], [4.4, -1, 0]).caja(T.plastico, [0.4, 2, 14], [-4.4, -1, 0]).perno([0, 0.3, 5.6], '+y', 0.3).perno([0, 0.3, -5.6], '+y', 0.3);
  if (que === 'soporte') return d.suave(T.zinc, [0.4, 8, 3], [0, 0, 0], 0.12).perno([0.2, 2.4, 0], '+x', 0.3).perno([0.2, -2.4, 0], '+x', 0.3);
  d.suave(T.plastico, [9, 0.4, 14], [0, -4.6, 0], 0.15);
  lados((s) => { d.caja(T.plastico, [9, 8, 0.35], [0, -0.7, s * 6.8]).caja(T.plastico, [0.35, 6, 13.6], [s * 4.3, -1.6, 0]); });
  d.cajas = [[0, -4.6, 0, 9, 0.6, 14]];
  return d;
}
export function atRele(n) { // n: cuadritos blancos de la tapa, para distinguirlos
  const d = new Moto();
  d.suave(T.negro, [2.4, 2.8, 2.4], [0, 0, 0], 0.25);
  for (const [x, z] of [[0.6, 0], [-0.6, 0.5], [-0.6, -0.5], [0, 0]]) d.caja(T.zinc, [0.1, 1, 0.5], [x, -1.8, z]);
  return d.lamina(etiqueta(`rele${n}`, 96, 96, '#26282b', [['12V', 34, '#e8eaeb'], [n, 24, '#e8eaeb']]), 1.9, 1.9, [0, 1.42, 0], '+y');
}
export function atComputadora(que) {
  const d = new Moto(), [w, h, l, t] = { ecu: [13, 2.6, 10, 'PGM-FI'], bcu: [9, 2.2, 7, 'BCU'], dct: [11, 2.4, 8.6, 'DCT'], susp: [9.6, 2.2, 7.4, 'EERA'] }[que];
  d.suave(T.negro, [w, h, l], [0, 0, 0], 0.35);
  for (let i = 0; i < 5; i++) d.caja(T.negro, [0.35, 0.35, l * 0.8], [-w * 0.36 + i * 0.95, h / 2 + 0.1, 0]);
  return d.suave(T.gris, [1.8, h * 0.8, l * 0.7], [w / 2 + 0.5, 0, 0], 0.2).lamina(etiqueta(`cpu-${que}`, 320, 140, '#d9dcdc', [['HONDA', 44], [t, 52, '#1f4fa3']]), 3.6, 1.6, [w * 0.26, h / 2 + 0.02, 0], '+y');
}
export function atBobina(larga) { // una para cada bujia
  const d = new Moto();
  return d.suave(T.negro, [larga ? 4.4 : 3.8, 3, 2.6], [0, 0, 0], 0.5).cil(T.negro, 0.7, 1.6, [0, -2.1, 0], 'y', 18).caja(T.hierro, [larga ? 6.4 : 5.6, 1.2, 1], [0, 0.2, 0]).suave(T.negro, [1.4, 1.2, 1.4], [0, 1.9, 0], 0.2);
}
export function atBandejaBobinas() { return new Moto().suave(T.plastico, [9, 0.4, 16], [0, 0, 0], 0.15).caja(T.plastico, [0.4, 1.4, 16], [4.3, 0.7, 0]).caja(T.plastico, [0.4, 1.4, 16], [-4.3, 0.7, 0]); }
export function atImu() { return new Moto().suave(T.negro, [5.4, 2, 5], [0, 0, 0], 0.35).suave(T.gris, [1.6, 1.4, 3], [3.2, 0, 0], 0.2).lamina(etiqueta('imu', 160, 120, '#d9dcdc', [['6 EJES', 34], ['▲ ►', 40]]), 2.4, 1.8, [-0.4, 1.02, 0], '+y'); }
export function atGps() { return new Moto().suave(T.negro, [4.4, 1.2, 4.4], [0, 0, 0], 0.4).tubo(T.negroMate, [[-2, 0, 0], [-4, -1, 0.4], [-6, -3, 1]], 0.16); }
export function atUsb(que) {
  const d = new Moto();
  if (que === 'tapa') return d.suave(T.hule, [2.8, 0.5, 2], [0, 0, 0], 0.2).tubo(T.hule, [[-1.3, 0, 0], [-1.9, -0.4, 0], [-1.9, -1.2, 0]], 0.15);
  if (que === 'cable') return d.tubo(T.negroMate, [[0, 0, 0], [2, -3, 1], [5, -4, 2], [9, -8, 2]], 0.24).suave(T.negro, [1.8, 1, 1.4], [0, 0.4, 0], 0.2);
  return d.suave(T.negro, [4, 3.4, 3.4], [0, 0, 0], 0.5).caja(T.zinc, [1.2, 0.1, 0.5], [0, 1.72, 0]);
}
export function atLuzPlaca() { return new Moto().suave(T.negro, [2.6, 1.3, 4.4], [0, 0, 0], 0.35).suave(T.luzBlanca, [1.5, 0.4, 3], [0, -0.6, 0], 0.15); }
export function atPlaquita(w, h) { return new Moto().extr(T.plastico, conHuecos(rect(w, h, 0.6), hueco(0.4, -w / 4), hueco(0.4, w / 4)), 0, 0.3, 0.05); }
export function atTapaRele() { return new Moto().suave(T.hule, [4.8, 2.4, 4], [0, 0, 0], 0.5); }
export function atSwichePata() { const d = new Moto(); return d.cil(T.negro, 1.7, 1.2, [0, 0, 0], 'z', 28).extr(T.negro, contorno([[-0.8, 0], [0.8, 0], [0.7, 3.4], [-0.7, 3.4]], 0.4), -0.4, 0.4).allen([0, 0, -0.6], '-z', 0.5); }
export function atMotorPrecarga() { return new Moto().cil(T.negro, 2.1, 6, [0, 0, 0], 'x', 30).cil(T.tapaNegra, 1.6, 4, [-4.6, 0, 0], 'x', 26).suave(T.negro, [2.6, 1.8, 1.8], [2, 2.2, 0], 0.3).cil(T.zinc, 0.7, 0.6, [-6.8, 0, 0], 'x', 6); }
const COLOR_FUSIBLE = { 10: '#c8372f', 15: '#3f8fd0', 20: '#e6c62d', 30: '#3aa05a' };  // norma de los fusibles de cuchilla
const plasticoFusible = Object.fromEntries(Object.entries(COLOR_FUSIBLE).map(([a, color]) => [a, new THREE.MeshStandardMaterial({ color, roughness: 0.35, transparent: true, opacity: 0.85 })]));
export function atFusible(a) {
  const d = new Moto();
  d.suave(plasticoFusible[a], [1.9, 1.1, 0.5], [0, 0.5, 0], 0.12);
  lados((s) => d.caja(T.zinc, [0.5, 1.5, 0.08], [s * 0.62, -0.5, 0]));
  return d.lamina(etiqueta(`f${a}`, 128, 64, '#f4f4f0', [[String(a), 50]]), 1, 0.5, [0, 1.06, 0], '+y');
}
