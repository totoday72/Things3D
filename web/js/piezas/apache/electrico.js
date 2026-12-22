// Sistema electrico de la Apache con carburador: encendido TCI, luces y pitos. Cada pieza se
// dibuja en el origen, en su posicion natural.
import { impreso, texto } from './../taller.js';
import { contorno, hueco, conHuecos } from './../moto/forma.js';
import { Moto, A, lados } from './medidas.js';

const etiqueta = (clave, w, h, fondo, lineas) => impreso(`apache-e-${clave}`, w, h, (c) => {
  c.fillStyle = fondo; c.fillRect(0, 0, w, h);
  lineas.forEach(([t, tam, color = '#17191c'], i) => texto(c, t, w / 2, h * (i + 0.5) / lineas.length, tam, color, { alinear: 'center', peso: 800 }));
}, { roughness: 0.5 });

export function aBateria() { // 12 V 9 Ah: 7.5 x 13.8 cm de base, el lado largo en z
  const d = new Moto();
  d.suave(A.negro, [7.5, 8.6, 13.4], [0, -0.7, 0], 0.3).suave(A.grafito, [7.55, 1.3, 13.45], [0, 4.1, 0], 0.25);
  lados((s) => d.suave(A.hierro, [1.7, 1.2, 1.5], [2.4, 4.6, s * 5.4], 0.15).perno([2.4, 5.2, s * 5.4], '+y', 0.36).caja(s > 0 ? A.rojo : A.azul, [0.6, 0.1, 1.6], [0.6, 4.8, s * 5.4]));
  const m = etiqueta('bateria', 512, 300, '#f2f3f1', [['12 V  9 Ah', 104, '#b3131d'], ['SELLADA', 60, '#4a4f54']]);
  return d.lamina(m, 10.6, 5.6, [-3.78, -0.7, 0], '-x').lamina(m, 10.6, 5.6, [3.78, -0.7, 0], '+x');
}
export function aSoporteBateria() {
  const d = new Moto();
  d.suave(A.plastico, [8.8, 0.4, 14.8], [0, -5.3, 0], 0.15);
  lados((s) => { d.caja(A.plastico, [8.8, 6, 0.3], [0, -2.3, s * 7.2]).caja(A.plastico, [0.3, 3.4, 14.4], [s * 4.3, -3.6, 0]); });
  d.cajas = [[0, -5.3, 0, 8.8, 0.6, 14.8]];
  return d;
}
export function aPlatinaBateria() { return new Moto().suave(A.zinc, [1.6, 0.25, 15.6], [-1, 5.1, 0], 0.08).caja(A.zinc, [1.6, 3, 0.25], [-1, 3.7, 7.7]).caja(A.zinc, [1.6, 3, 0.25], [-1, 3.7, -7.7]).perno([-1, 5.25, 0], '+y', 0.36); }
export function aTci() { // unidad de encendido
  const d = new Moto();
  d.suave(A.negro, [8, 2.4, 6.4], [0, 0, 0], 0.4).suave(A.negro, [1.8, 1.8, 5], [4.6, 0, 0], 0.2);
  for (let i = 0; i < 4; i++) d.caja(A.negro, [6, 0.3, 0.4], [-0.4, 1.3, -2 + i * 1.3]);
  return d.lamina(etiqueta('tci', 320, 128, '#d9dcdc', [['TCI  12V', 54], ['4V CARB', 40]]), 3.6, 1.5, [-0.4, -1.22, 0], '-y');
}
export function aBobina() {
  const d = new Moto();
  d.suave(A.negro, [4.8, 3.6, 3], [0, 0, 0], 0.6).caja(A.hierro, [8, 1.5, 1.2], [0, 0, 0]);
  lados((s) => d.perno([s * 3.4, 0, 0.6], '+z', 0.4).caja(A.zinc, [0.6, 0.9, 0.1], [s * 1.2, 2.1, 0]));
  return d.cil(A.negro, 0.75, 1.6, [0, -2.2, 0.2], 'y', 18);
}
export function aPito(s) { // mira hacia +x. s cambia el tono: grave y agudo
  const d = new Moto();
  d.tornoSuave(A.negro, [[0, -2.2], [2, -2.2], [2.4, -1.4], [3.9, -0.5], [4.1, 0]], [0, 0, 0], 'x', 44).aro(A.rojoP, 4, 0.22, [0, 0, 0], 'x').tornoSuave(A.cromo, [[4, 0.1], [2.4, 0.5], [1, 0.8], [0, 0.9]], [0, 0, 0], 'x', 40);
  for (let i = 0; i < 6; i++) d.aro(A.oscuroMetal, 1.2 + i * 0.44, 0.08, [0.74 - i * 0.09, 0, 0], 'x', 40);
  return d.extr(A.zinc, conHuecos(contorno([[-2.6, 1.4], [-2.2, 1.4], [-2.2, 6], [-2.6, 6]], 0.15), hueco(0.1, -2.4, 5)), -0.9, 0.9).caja(A.zinc, [0.8, 0.5, 0.1], [-2.6, -1, s * 0.6]);
}
export function aPortaFusible(a) {
  const d = new Moto();
  d.suave(A.negro, [2.2, 2.6, 1.4], [0, 0, 0], 0.25).suave(A.negro, [2.4, 1, 1.6], [0, 1.4, 0], 0.2);
  lados((s) => d.tubo(s > 0 ? A.rojo : A.negro, [[s * 0.5, -1.2, 0], [s * 0.8, -2.4, 0], [s * 1.6, -3.4, 0.2]], 0.16));
  return d.lamina(etiqueta(`pf${a}`, 96, 64, a === 10 ? '#d2322a' : '#3f8fd6', [[`${a} A`, 40, '#ffffff']]), 1.4, 0.9, [0, 1.92, 0], '+y');
}
export function aBombilloH4() {
  const d = new Moto(); // luz hacia +x
  d.cil(A.zinc, 1.9, 0.2, [0, 0, 0], 'x', 30).cil(A.zinc, 1, 1.6, [-0.8, 0, 0], 'x', 24).cil(A.mica, 0.85, 3.6, [2, 0, 0], 'x', 24).cil(A.gris, 0.86, 0.6, [3.9, 0, 0], 'x', 24).cil(A.filamento, 0.12, 0.7, [1.6, 0, 0], 'x', 8).cil(A.filamento, 0.12, 0.7, [2.8, 0, 0], 'x', 8);
  for (const [y, z] of [[0.8, 0], [-0.3, 0.8], [-0.3, -0.8]]) d.caja(A.zinc, [1.3, 0.6, 0.1], [-2.1, y, z], [y > 0.5 ? 90 : 0, 0, 0]);
  return d;
}
export function aBombilloAmbar() { return new Moto().cil(A.zinc, 0.7, 1.4, [0, 0, 0], 'z', 20).cil(A.micaAmbar, 0.62, 1.4, [0, 0, 1.3], 'z', 20).cil(A.filamento, 0.08, 0.7, [0, 0, 1.2], 'x', 8); }
export function aBombilloPlaca() { return new Moto().cil(A.zinc, 0.45, 0.9, [0, 0, 0], 'y', 16).cil(A.mica, 0.42, 1, [0, -0.9, 0], 'y', 16).cil(A.filamento, 0.06, 0.5, [0, -0.9, 0], 'x', 8); }
// Direccional: brazo hacia +z o -z; la luz mira hacia +x.
export function aDireccional(s) {
  const d = new Moto();
  d.cil(A.hule, 1, 0.8, [0, 0, 0], 'z', 20).cil(A.hule, 0.7, 5, [0, 0, s * 2.4], 'z', 18);
  return d.en([0, 0.3, s * 6.6], [0, 0, 0], (q) => q.piel(A.plastico, [[-2.6, 1.6, 0.8], [-1.6, 4.2, 1.6], [0, 5.4, 2.1], [0.8, 5.6, 2.2]].map(([x, w, h]) => Array.from({ length: 28 }, (_, i) => { const t = i / 28 * Math.PI * 2; return [x, Math.sin(t) * h, Math.cos(t) * w / 2]; }))));
}
export function aLenteDir(s, atras) {
  const d = new Moto();
  return d.en([0, 0.3, s * 6.6], [0, 0, 0], (q) => q.piel(atras ? A.micaAmbar : A.mica, [[0.8, 5.4, 2.1], [1.6, 4.9, 1.9], [2.2, 3.4, 1.3], [2.4, 0.8, 0.3]].map(([x, w, h]) => Array.from({ length: 28 }, (_, i) => { const t = i / 28 * Math.PI * 2; return [x, Math.sin(t) * h, Math.cos(t) * w / 2]; }))));
}
export function aStop() { // luz de freno LED; mira hacia -x
  const d = new Moto();
  d.suave(A.negro, [3, 3.4, 10.6], [0.6, 0, 0], 0.8);
  lados((s) => { d.suave(A.luzRoja, [0.8, 0.8, 4.6], [-1.2, 0.7, s * 2.6], 0.25, [s * -14, 0, 0]).suave(A.luzRoja, [0.8, 0.7, 3.4], [-1.2, -0.7, s * 2.2], 0.25, [s * 14, 0, 0]); });
  return d.suave(A.micaRoja, [1, 2.9, 10], [-0.9, 0, 0], 0.7);
}
export function aLuzPlaca() { return new Moto().suave(A.negro, [2.4, 1.4, 4.2], [0, 0.2, 0], 0.35).suave(A.mica, [1.8, 0.9, 3.2], [0, -0.7, 0], 0.3); }
