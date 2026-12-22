// Sistema electrico de la H'ness. Cada pieza se dibuja en el origen, en su posicion natural.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, rect, circulo, hueco, conHuecos, polar } from './../moto/forma.js';
import { Moto, H, lados } from './medidas.js';

const etiqueta = (clave, w, h, fondo, lineas) => impreso(`hness-e-${clave}`, w, h, (c) => {
  c.fillStyle = fondo; c.fillRect(0, 0, w, h);
  lineas.forEach(([t, tam, color = '#17191c'], i) => texto(c, t, w / 2, h * (i + 0.5) / lineas.length, tam, color, { alinear: 'center', peso: 800 }));
}, { roughness: 0.5 });

export function hBateria() { // YTZ7S: 7 x 10.5 x 11.3 cm, el lado largo en z
  const d = new Moto();
  d.suave(H.negro, [7, 9, 11.3], [0, -0.7, 0], 0.3).suave(H.grafito, [7.05, 1.5, 11.35], [0, 4.4, 0], 0.25);
  lados((s) => d.suave(H.hierro, [1.8, 1.3, 1.6], [2.2, 4.7, s * 4.5], 0.15).perno([2.2, 5.3, s * 4.5], '+y', 0.36).caja(s > 0 ? H.rojo : H.azul, [0.6, 0.1, 1.6], [0.6, 5.2, s * 4.5]));
  const m = etiqueta('bateria', 512, 380, '#f2f3f1', [['YTZ7S', 120, '#b3131d'], ['12 V  6 Ah', 84], ['SELLADA', 52, '#4a4f54']]);
  return d.lamina(m, 9.4, 6.6, [-3.52, -0.6, 0], '-x').lamina(m, 9.4, 6.6, [3.52, -0.6, 0], '+x');
}
export function hCajaBateria() {
  const d = new Moto(), w = 8, h = 11.6, l = 12.4, e = 0.3;
  d.caja(H.plastico, [w, e, l], [0, -h / 2, 0]).caja(H.plastico, [e, h, l], [w / 2, 0, 0]).caja(H.plastico, [e, h, l], [-w / 2, 0, 0]).caja(H.plastico, [w, h, e], [0, 0, l / 2]).caja(H.plastico, [w, 3, e], [0, -h / 2 + 1.5, -l / 2]);
  lados((s) => d.caja(H.plastico, [2.4, 0.4, 2], [s * 4.8, h / 2 - 1, 3]));
  d.cajas = [[0, -h / 2, 0, w, 0.6, l]];
  return d;
}
export function hBandeja() { return new Moto().suave(H.plastico, [10, 0.5, 14], [0, 0, 0], 0.2).caja(H.plastico, [0.4, 2.2, 14], [4.8, 1, 0]).caja(H.plastico, [0.4, 2.2, 14], [-4.8, 1, 0]); }
export function hBanda(h, l) { return new Moto().caja(H.hule, [1.4, 0.35, l], [0, h / 2, 0]).caja(H.hule, [1.4, h, 0.35], [0, 0, l / 2]).caja(H.hule, [1.4, h, 0.35], [0, 0, -l / 2]).caja(H.hule, [2.2, 1.2, 0.5], [0, h * 0.2, -l / 2 - 0.15]); }
export function hBloque(w, h, l, m = 'hule') { return new Moto().suave(H[m], [w, h, l], [0, 0, 0], 0.25); }
export function hReleArranque() {
  const d = new Moto();
  d.suave(H.negro, [4, 4.2, 3.6], [0, 0, 0], 0.4);
  lados((s) => d.cil(H.cobre, 0.34, 1.2, [s * 1.1, 2.5, 0], 'y', 12).cil(H.zinc, 0.6, 0.35, [s * 1.1, 2.6, 0], 'y', 6));
  return d.suave(H.blanco, [2.4, 1.4, 1.6], [0, -2.5, 0.4], 0.15).lamina(etiqueta('rele', 200, 120, '#e9ebea', [['ARRANQUE', 32], ['12V', 40]]), 3, 1.8, [0, 0, -1.82], '-z');
}
const COLOR = { 7.5: 'fusCafe', 10: 'fusRojo', 20: 'fusAmarillo', 30: 'fusVerde' };
const tono = { fusCafe: H.cobre, fusRojo: H.rojo, fusAmarillo: H.amarillo, fusVerde: H.verde };
export function hFusible(a) {
  const d = new Moto(), m = tono[COLOR[a]];
  d.suave(m, [1.9, 1.1, 0.5], [0, 0.5, 0], 0.12);
  lados((s) => d.caja(H.zinc, [0.5, 1.5, 0.08], [s * 0.62, -0.5, 0]));
  return d.lamina(etiqueta(`f${a}`, 128, 64, '#f4f4f0', [[String(a), 50]]), 1, 0.5, [0, 1.06, 0], '+y');
}
export function hEcu() { // computadora PGM-FI
  const d = new Moto();
  d.suave(H.negro, [12, 2.2, 9], [0, 0, 0], 0.4);
  for (let i = 0; i < 7; i++) d.caja(H.negro, [0.4, 0.4, 7.4], [-4.6 + i * 1.1, 1.2, 0]);
  d.suave(H.gris, [2, 1.7, 6.6], [6.6, 0, 0], 0.2);
  return d.lamina(etiqueta('ecu', 384, 160, '#d9dcdc', [['HONDA  PGM-FI', 46], ['12V', 40]]), 4.4, 2, [3, 1.13, 0], '+y');
}
export function hRegulador() {
  const d = new Moto();
  d.suave(H.oscuroMetal, [8.4, 7, 1.2], [0, 0, 0], 0.2);
  for (let i = 0; i < 10; i++) d.caja(H.oscuroMetal, [0.28, 6.8, 1.9], [-3.7 + i * 0.82, 0, 1.4]);
  lados((s) => d.suave(H.oscuroMetal, [1.8, 1.8, 0.6], [s * 4.8, 0, -0.2], 0.2).perno([s * 5, 0, 0.1], '+z', 0.4).suave(H.negro, [3, 1.5, 1.2], [s * 2, -3.9, 0], 0.2));
  return d;
}
export function hBobinaEnc() {
  const d = new Moto();
  d.suave(H.negro, [5.6, 3.8, 3.2], [0, 0, 0], 0.7).caja(H.hierro, [9, 1.6, 1.4], [0, 0, 0]);
  lados((s) => d.perno([s * 3.9, 0, 0.7], '+z', 0.42).caja(H.zinc, [0.7, 1, 0.1], [s * 1.4, 2.3, 0]));
  return d.cil(H.negro, 0.85, 1.8, [0, -2.4, 0.3], 'y', 18);
}
export function hCapuchon() {
  const d = new Moto(); // y desde la bujia hacia afuera
  return d.cil(H.hule, 1.15, 1, [0, 0.5, 0], 'y', 24).cil(H.hule, 0.85, 6, [0, 3.6, 0], 'y', 22).cil(H.hule, 0.95, 1.4, [0, 6.8, 0], 'y', 22).cil(H.hule, 0.7, 2, [0, 7, -1.4], 'z', 18);
}
export function hDiodo() { return new Moto().suave(H.negro, [2.4, 2.2, 1.1], [0, 0, 0], 0.2).caja(H.zinc, [0.4, 1, 0.08], [-0.7, -1.4, 0]).caja(H.zinc, [0.4, 1, 0.08], [0, -1.4, 0]).caja(H.zinc, [0.4, 1, 0.08], [0.7, -1.4, 0]); }
export function hSensorInclinacion() { return new Moto().suave(H.negro, [4.4, 4, 2], [0, 0, 0], 0.4).suave(H.negro, [2.4, 1.6, 1.6], [0, -2.6, 0], 0.2).lamina(etiqueta('caida', 160, 120, '#d9dcdc', [['UP', 44], ['▲', 44]]), 1.8, 1.3, [0, 0.4, 1.02], '+z'); }
export function hReleDir() { return new Moto().suave(H.negro, [2.8, 3.4, 2.2], [0, 0, 0], 0.3).suave(H.negro, [2.2, 1.4, 1.6], [0, -2.3, 0], 0.2).lamina(etiqueta('dir', 160, 160, '#e9ebea', [['◄ ►', 50], ['12V', 44]]), 1.8, 1.8, [0, 0, 1.12], '+z'); }
export function hBocina() { // mira hacia +x
  const d = new Moto();
  d.tornoSuave(H.negro, [[0, -2.6], [2.2, -2.6], [2.8, -1.6], [4.4, -0.6], [4.6, 0]], [0, 0, 0], 'x', 44).aro(H.negro, 4.5, 0.24, [0, 0, 0], 'x').torno(H.negro, [[4.5, 0.1], [1.4, 0.3]], [0, 0, 0], 'x', 44).tornoSuave(H.cromo, [[1.5, 0.2], [1, 0.7], [0, 0.8]], [0, 0, 0], 'x', 30);
  for (let i = 0; i < 24; i++) { const a = i / 24 * 360, [y, z] = polar(3.1, a * Math.PI / 180); d.caja(H.negroMate, [0.12, 2, 0.32], [0.2, y, z], [a, 0, 0]); }
  return d.extr(H.zinc, conHuecos(contorno([[-3.2, 1.6], [-2.7, 1.6], [-2.7, 7], [-3.2, 7]], 0.15), hueco(0.1, -2.95, 6)), -0.9, 0.9);
}
export function hModuloAbs() { // modulador hidraulico con su computadora
  const d = new Moto();
  d.suave(H.aluminio, [5.4, 7, 5], [0, 0, 0], 0.3).suave(H.negro, [6, 7.4, 3], [0, 0, -3.8], 0.4).cil(H.negro, 2, 4, [0, 0, 4.4], 'z', 28).suave(H.negro, [3, 1.8, 2.4], [0, -4.4, -3.6], 0.2);
  for (const [x, z] of [[-1.6, -1.2], [1.6, -1.2], [-1.6, 1.2], [1.6, 1.2]]) d.cil(H.zinc, 0.55, 0.8, [x, 3.8, z], 'y', 6);
  return d;
}
export function hSoporteAbs() { return new Moto().suave(H.zinc, [7, 0.3, 6], [0, -4.6, 0], 0.1).caja(H.zinc, [0.3, 5, 5], [-3.4, -2.2, 0]).perno([1.6, -4.4, 2], '+y', 0.36).perno([-1.6, -4.4, 2], '+y', 0.36); }
export function hCubiertaAbs() { return new Moto().suave(H.plastico, [7, 0.5, 8], [0, 4.8, 0], 0.2).caja(H.plastico, [0.3, 5, 8], [3.5, 2.4, 0]); }
export function hCajaFusibles() { return new Moto().suave(H.negro, [7, 2.6, 4.4], [0, -0.2, 0], 0.3).suave(H.negro, [7.3, 0.8, 4.7], [0, 1.2, 0], 0.25).suave(H.negro, [1.6, 0.6, 1], [0, 1.3, 2.5], 0.1); }
export function hUsb() { return new Moto().cil(H.negro, 1.4, 2.4, [0, 0, 0], 'y', 26).suave(H.negro, [3, 0.5, 2.2], [0, 1.3, 0], 0.2).tubo(H.negroMate, [[0, -1.2, 0], [0.4, -3, 0.2], [1.6, -5, 0.4]], 0.22); }

// ---------- Luces de atras ----------
export function hLuzTrasera() { // mira hacia -x
  const d = new Moto();
  d.tornoSuave(H.tapaNegra, [[0, 1.6], [3, 1.4], [3.7, 0]], [0, 0, 0], 'x', 44).aro(H.cromo, 3.65, 0.2, [0, 0, 0], 'x', 48).aro(H.luzRoja, 2.5, 0.35, [-0.9, 0, 0], 'x', 44).cil(H.luzRoja, 1.2, 0.6, [-0.8, 0, 0], 'x', 28);
  return d.tornoSuave(H.micaRoja, [[0, -1.5], [1.6, -1.4], [3, -0.9], [3.6, 0]], [0, 0, 0], 'x', 44);
}
export function hLuzPlaca() { return new Moto().suave(H.negro, [2.4, 1.2, 4.4], [0, 0, 0], 0.3).suave(H.luzBlanca, [1.4, 0.3, 3], [0, -0.6, 0], 0.1); }
