// Sistema electrico. Cada pieza se dibuja en el origen, en su posicion natural.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { Moto, P, contorno, rect, circulo, hueco, conHuecos, polar, anillo, rad } from './forma.js';

const etiqueta = (clave, w, h, pintar) => impreso(`moto-e-${clave}`, w, h, pintar, { roughness: 0.5 });
const conector = (d, x, y, z, m = P.blanco) => d.suave(m, [2.4, 1.6, 1.6], [x, y, z], 0.15);

export function bateria() {
  const d = new Moto();
  d.suave(P.negro, [12, 10.4, 6.4], [0, -0.8, 0], 0.4).suave(P.grafito, [12.1, 2.2, 6.5], [0, 5.3, 0], 0.3);
  for (let i = 0; i < 6; i++) d.cil(P.negro, 0.55, 0.3, [-4 + i * 1.6, 6.5, 0.8], 'y', 16);
  d.suave(P.hierro, [1.4, 1.5, 1.5], [-4.8, 6.6, -1.8], 0.15).suave(P.hierro, [1.4, 1.5, 1.5], [4.8, 6.6, -1.8], 0.15).perno([-4.8, 7.35, -1.8], '+y', 0.36).perno([4.8, 7.35, -1.8], '+y', 0.36);
  d.caja(P.rojo, [1.8, 0.1, 0.6], [-4.8, 6.42, -0.4]).caja(P.azul, [1.8, 0.1, 0.6], [4.8, 6.42, -0.4]);
  const m = etiqueta('bateria', 640, 420, (c, w, h) => {
    c.fillStyle = '#f2f3f1'; c.fillRect(0, 0, w, h); c.fillStyle = '#b3131d'; c.fillRect(0, 0, w, 120);
    texto(c, '12MX5L-B', w / 2, 62, 78, '#fff', { alinear: 'center', peso: 800 }); texto(c, '12 V   5 Ah', w / 2, 210, 88, '#17191c', { alinear: 'center', peso: 800 });
    texto(c, '+', 60, 340, 110, '#b3131d', { alinear: 'center' }); texto(c, '−', w - 60, 340, 110, '#1f5fae', { alinear: 'center' }); texto(c, 'PLOMO-ÁCIDO', w / 2, 340, 48, '#4a4f54', { alinear: 'center' });
  });
  return d.lamina(m, 10, 6.6, [0, -0.6, -3.22], '-z').lamina(m, 10, 6.6, [0, -0.6, 3.22], '+z');
}
export function bandaBateria() {
  const d = new Moto();
  d.tubo(P.hule, [[0, -6.4, -3.6], [0, 0, -3.8], [0, 6.2, -3.6], [0, 7, -2], [0, 7.05, 2], [0, 6.2, 3.6]], 0.28, 40, 8).caja(P.hule, [1.3, 0.3, 5.4], [0, 6.95, 0]).caja(P.hule, [1.3, 11.6, 0.3], [0, 0, -3.65]);
  return d;
}
export function regulador() {
  const d = new Moto();
  d.suave(P.aluminio, [6.4, 5.4, 1], [0, 0, 0], 0.2);
  for (let i = 0; i < 8; i++) d.caja(P.aluminio, [0.26, 5.2, 1.7], [-2.8 + i * 0.8, 0, 1.2]);
  doble((s) => d.caja(P.aluminio, [1.6, 1.6, 0.4], [s * 3.8, 0, -0.2])); d.perno([3.9, 0, 0], '+z', 0.4);
  d.suave(P.blanco, [3, 1.5, 1], [0, -3.2, 0], 0.15);
  return d.lamina(etiqueta('regulador', 256, 90, (c, w, h) => { c.fillStyle = '#d3d6d8'; c.fillRect(0, 0, w, h); texto(c, 'REG/RECT 12V', w / 2, h / 2, 32, '#1b1e21', { alinear: 'center' }); }), 4.6, 1.6, [0, 1, -0.52], '-z');
}
const doble = (f) => { for (const s of [-1, 1]) f(s); };
export function releArranque() {
  const d = new Moto();
  d.suave(P.negro, [4.6, 4, 3.4], [0, 0, 0], 0.4);
  doble((s) => d.cil(P.cobre, 0.34, 1.2, [s * 1.3, 2.4, 0], 'y', 12).cil(P.zinc, 0.6, 0.35, [s * 1.3, 2.5, 0], 'y', 6));
  conector(d, 0, -2.4, 0.4);
  return d.lamina(etiqueta('rele', 200, 120, (c, w, h) => { c.fillStyle = '#e9ebea'; c.fillRect(0, 0, w, h); texto(c, 'STARTER', w / 2, 38, 34, '#111', { alinear: 'center' }); texto(c, 'RELAY 12V', w / 2, 84, 32, '#111', { alinear: 'center' }); }), 3.4, 2, [0, 0, -1.72], '-z');
}
export function portafusible() {
  const d = new Moto();
  d.suave(P.negro, [4.4, 1.9, 1.9], [0, 0, 0], 0.3).suave(P.plastico, [2.2, 2.1, 2.1], [-1.2, 0, 0], 0.3);
  return d.tubo(P.rojo, [[2, 0.3, 0], [3.6, 0.6, 0.3], [5, -0.6, 0.6]], 0.2).tubo(P.rojo, [[2, -0.3, 0], [3.4, -0.6, 0.2], [4.6, -1.8, 0.4]], 0.2);
}
export function fusible() {
  const d = new Moto();
  d.suave(P.mica, [1.9, 1, 0.5], [0, 0.5, 0], 0.12).suave(P.rojo, [1.9, 0.35, 0.52], [0, 1.02, 0], 0.1);
  doble((s) => d.caja(P.zinc, [0.52, 1.6, 0.08], [s * 0.62, -0.2, 0]));
  return d.tubo(P.zinc, [[-0.6, 0.4, 0], [-0.2, 0.75, 0], [0.2, 0.35, 0], [0.6, 0.4, 0]], 0.05);
}
export function encendedor() { // unidad TCI
  const d = new Moto();
  d.suave(P.negro, [7, 2.4, 5.4], [0, 0, 0], 0.4).suave(P.blanco, [1.2, 1.8, 3.8], [3.9, 0, 0], 0.15);
  return d.lamina(etiqueta('tci', 384, 256, (c, w, h) => { c.fillStyle = '#d9dcdc'; c.fillRect(0, 0, w, h); texto(c, 'IGNITOR UNIT', w / 2, 70, 44, '#111', { alinear: 'center' }); texto(c, 'TCI 12V', w / 2, 160, 70, '#111', { alinear: 'center', peso: 800 }); }), 4.6, 3, [-0.5, 1.22, 0], '+y');
}
export function bandaHule(l = 7, w = 5.6) { const d = new Moto(); return d.geo(P.hule, new THREE.ExtrudeGeometry(conHuecos(rect(l + 1, w, 0.8), new THREE.Path(rect(l, w - 1, 0.6).getPoints(6).reverse())), { depth: 1.2, bevelEnabled: false }), [0, 0, -0.6]); }
export function bobina() {
  const d = new Moto();
  d.suave(P.negro, [5.4, 3.6, 3.2], [0, 0, 0], 0.7).caja(P.hierro, [8.6, 1.5, 1.5], [0, 0, 0]);
  for (let i = -3; i <= 3; i++) d.caja(P.oscuroMetal, [8.4, 0.05, 1.54], [0, i * 0.2, 0]);
  doble((s) => d.perno([s * 3.7, 0, 0.75], '+z', 0.42));
  return d.cil(P.negro, 0.8, 1.6, [0, -2.2, 0.4], 'y', 18).caja(P.zinc, [0.7, 1, 0.1], [1.6, 2.2, 0]).caja(P.zinc, [0.7, 1, 0.1], [-1.6, 2.2, 0]);
}
export function bujia() {
  const d = new Moto(); // y de la punta al borne
  d.cil(P.acero, 0.5, 1.6, [0, 0.8, 0], 'y', 24);
  for (let i = 0; i < 9; i++) d.aro(P.zinc, 0.48, 0.05, [0, 0.12 + i * 0.17, 0], 'y', 24);
  d.aro(P.cobre, 0.62, 0.1, [0, 1.75, 0], 'y', 28).cil(P.zinc, 0.72, 0.4, [0, 2, 0], 'y', 28).cil(P.zinc, 0.95, 0.9, [0, 2.65, 0], 'y', 6).cil(P.zinc, 0.72, 0.4, [0, 3.25, 0], 'y', 28);
  d.tornoSuave(P.porcelana, [[0.55, 3.4], [0.52, 4.6], [0.46, 5.4], [0.36, 5.6]], [0, 0, 0], 'y', 28);
  for (let i = 0; i < 4; i++) d.aro(P.porcelana, 0.5, 0.06, [0, 3.9 + i * 0.36, 0], 'y', 24);
  d.cil(P.acero, 0.22, 0.8, [0, 5.9, 0], 'y', 14).cil(P.porcelana, 0.22, 0.3, [0, -0.05, 0], 'y', 14).cil(P.aceroPulido, 0.1, 0.3, [0, -0.2, 0], 'y', 10);
  return d.caja(P.acero, [0.12, 0.55, 0.24], [0.42, -0.2, 0]).caja(P.acero, [0.55, 0.12, 0.24], [0.2, -0.46, 0]);
}
export function capuchon() {
  const d = new Moto();
  d.tornoSuave(P.hule, [[0.7, 3.4], [1.05, 3.4], [1, 5], [0.95, 7.4], [0.7, 8], [0, 8.1]], [0, 0, 0], 'y', 24);
  return d.cil(P.hule, 0.75, 3.4, [-1.6, 7.2, 0], 'x', 18).aro(P.hule, 1, 0.12, [0, 3.8, 0], 'y');
}
export function releDireccionales() {
  const d = new Moto();
  d.cil(P.negro, 1.5, 3.4, [0, 0, 0], 'y', 28).aro(P.negro, 1.5, 0.1, [0, -1.5, 0], 'y');
  doble((s) => d.caja(P.zinc, [0.1, 1.1, 0.7], [s * 0.6, -2.2, 0])); conector(d, 0, -2.8, 0, P.negro);
  return d.caja(P.hule, [1, 3, 0.7], [0, 0, 1.6]);
}
export function bocina() {
  const d = new Moto(); // mira hacia +x
  d.tornoSuave(P.negro, [[0, -2.2], [2, -2.2], [2.6, -1.4], [4.2, -0.6], [4.4, 0]], [0, 0, 0], 'x', 44).aro(P.cromo, 4.35, 0.22, [0, 0, 0], 'x').torno(P.negro, [[1.4, 0.2], [4.3, 0.1]].reverse(), [0, 0, 0], 'x', 44);
  for (let i = 0; i < 24; i++) { const [y, z] = polar(3, i / 24 * Math.PI * 2); d.caja(P.negroMate, [0.12, 0.35, 2], [0.18, y, z], [-(i / 24 * 360) + 90 + 90, 0, 0]); }
  d.tornoSuave(P.cromo, [[0, 0.7], [0.9, 0.6], [1.4, 0.2]].reverse(), [0, 0, 0], 'x', 28).extr(P.zinc, conHuecos(contorno([[-3, 1.4], [-2.4, 1.4], [-2.4, 7], [-3, 7]], 0.2), hueco(0.1, -2.7, 6)), -0.9, 0.9);
  return d.caja(P.zinc, [0.8, 0.12, 0.6], [-2.6, -1.4, 0.8]).caja(P.zinc, [0.8, 0.12, 0.6], [-2.6, -1.4, -0.8]);
}
export function interruptorPrincipal() {
  const d = new Moto(); // llave arriba
  d.cil(P.fundicion, 1.7, 5, [0, -2, 0], 'y', 28).torno(P.plastico, [[2.1, -0.6], [2.4, -0.4], [2.4, 1.3], [2.1, 1.6], [0, 1.6]], [0, 0, 0], 'y', 44);
  d.geo(impreso('moto-chapa', 512, 512, (c, w) => { // se lee desde el asiento
    const o = w / 2;
    c.fillStyle = '#1d1f22'; c.fillRect(0, 0, w, w);
    const g = c.createRadialGradient(o, o, 10, o, o, 150); g.addColorStop(0, '#d9dde0'); g.addColorStop(1, '#a9afb3');
    c.fillStyle = g; c.beginPath(); c.arc(o, o, 150, 0, 7); c.fill();
    c.fillStyle = '#17191b'; c.fillRect(o - 16, o - 62, 32, 124);
    for (const [t, a] of [['LOCK', -58], ['OFF', 0], ['ON', 50]]) { c.save(); c.translate(o, o); c.rotate(rad(a)); texto(c, t, 0, -198, 62, '#f1f3f3', { alinear: 'center', peso: 700 }); c.restore(); }
  }, { roughness: 0.45 }), new THREE.CircleGeometry(2.05, 44), [0, 1.62, 0], [-90, 0, -90]);
  d.caja(P.aceroPulido, [0.8, 3, 0.16], [0, 3, 0]).suave(P.negro, [2.4, 2.4, 0.6], [0, 5.4, 0], 0.5);
  d.extr(P.fundicion, conHuecos(rect(6, 1.8, 0.8, 0, -1.4), hueco(0.4, -2.4, -1.4), hueco(0.4, 2.4, -1.4)), -2.2, -1.4);
  return d.tubo(P.rojo, [[0.4, -4.4, 0], [0.8, -6, 0.4], [2, -8, 0.6]], 0.18).tubo(P.naranja, [[-0.4, -4.4, 0], [0, -6, 0.4], [1.4, -8.2, 0.6]], 0.18);
}
export function interruptorFreno(tipo) {
  const d = new Moto();
  if (tipo === 'delantero') return d.suave(P.negro, [1.4, 1, 2.6], [0, 0, 0], 0.2).cil(P.zinc, 0.22, 0.9, [0.9, 0, 0.6], 'x', 10).tubo(P.verde, [[-0.6, 0, -1], [-1.4, -1, -2.4], [-1.6, -3, -3.4]], 0.13).tubo(P.amarillo, [[-0.6, 0, -0.6], [-1.8, -1, -2], [-2, -3, -3.2]], 0.13);
  d.cil(P.negro, 0.95, 3.6, [0, 2, 0], 'y', 20).cil(P.blanco, 1.25, 0.6, [0, 1.2, 0], 'y', 6).cil(P.blanco, 0.7, 1.6, [0, -0.4, 0], 'y', 18).cil(P.zinc, 0.14, 2.2, [0, -2, 0], 'y', 8);
  return d.resorte(P.oscuroMetal, 0.42, -7.4, -3, 9, 0.08).tubo(P.verde, [[0.3, 3.7, 0], [0.8, 5, 0.3], [2, 6, 0.6]], 0.13).tubo(P.amarillo, [[-0.3, 3.7, 0], [0.4, 5.2, 0.3], [1.8, 6.3, 0.6]], 0.13);
}
export function cintaCables() { const d = new Moto(); return d.buje(P.hule, 1.35, 1.15, -0.4, 0.4).suave(P.hule, [0.8, 0.7, 0.9], [0, 1.5, 0], 0.15); }

// ---------- Luz trasera (mira hacia atras) ----------
const cola = (x, k) => anillo(x, 0, 13.4 * k, 3.4 * k, 3.6 * k, 3, 40);
export function baseTrasera() { const d = new Moto(); return d.piel(P.plastico, [cola(-0.6, 1.02), cola(1.2, 1.02), cola(4, 0.86), cola(6, 0.6)]).piel(P.cromoDoble, [cola(-0.7, 0.96), cola(1, 0.8), cola(2.4, 0.4)].reverse(), { tapas: false }); }
export function micaTrasera() { const d = new Moto(); d.piel(P.micaRoja, [cola(-4.4, 0.5), cola(-4, 0.78), cola(-2.6, 0.95), cola(-0.7, 1)]); for (const s of [-1, 1]) d.cil(P.zinc, 0.35, 0.2, [-3.5, -0.4, s * 4.8], 'x', 12); return d.suave(P.mica, [2, 0.5, 6], [-1.8, -3.4, 0], 0.2); }
export function juntaTrasera() { return new Moto().piel(P.hule, [cola(-0.12, 0.97), cola(-0.12, 1.02), cola(0.12, 1.02), cola(0.12, 0.97)], { tapas: false }); }
export function cubiertaTrasera() { const d = new Moto(); return d.piel(P.plastico, [[-88.6, 73.6, 13.4, 2.8, 3], [-84, 73.8, 17, 3, 4], [-74, 73, 21, 2.2, 4.6], [-62, 71.6, 22.8, 1.8, 4.6], [-54, 70.8, 22.6, 1, 2.6]].map(([x, y, w, a, b]) => anillo(x, y, w, a, b, 3.6, 44)), { tapas: true }); }
export function cableLuz(puntos) { const d = new Moto(); [P.azul, P.negro, P.amarillo].forEach((m, i) => d.tubo(m, puntos.map(([x, y, z]) => [x, y + i * 0.2, z + i * 0.25]), 0.13)); const p = puntos.at(-1); return conector(d, ...p).cil(P.zinc, 0.9, 1.2, puntos[0], 'x', 18); }
