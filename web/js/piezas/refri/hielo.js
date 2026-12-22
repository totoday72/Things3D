// Fabrica de hielo, recipiente con triturador, dispensador de la puerta y puertas.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { conHuecos, contorno, hueco, polar, rect } from './../moto/forma.js';
import { PUERTA, R, Refri, VENTANA, etiqueta, signos, veces } from './medidas.js';

// ---------- Fabrica de hielo. Eje z a lo largo del molde; el modulo queda al frente. ----------
const L = 20, CELDAS = 8;
export function rfMolde() { // aluminio con ocho cavidades de media luna y calentador en U por debajo
  const d = new Refri(), paso = L / CELDAS;
  const media = (r, e) => { const s = new THREE.Shape(); s.moveTo(-r, 0); s.absarc(0, 0, r, Math.PI, 0, false); s.lineTo(r - e, 0); s.absarc(0, 0, r - e, 0, Math.PI, true); s.lineTo(-r, 0); return s; };
  const llena = new THREE.Shape(); llena.moveTo(-3.6, 0); llena.absarc(0, 0, 3.6, Math.PI, 0, false); llena.closePath();
  d.extr(R.aluminio, media(4, 0.45), -L / 2, L / 2, 0, 24);
  veces(CELDAS + 1, (i) => d.extr(R.aluminio, llena, -L / 2 + i * paso - 0.12, -L / 2 + i * paso + 0.12, 0, 20));
  signos((s) => d.caja(R.aluminio, [0.4, 1.6, L], [s * 4.1, 0.4, 0]));
  veces(9, (i) => d.caja(R.aluminio, [5.4, 0.7, 0.16], [0, -4.1, -8 + i * 2]));
  d.tubo(R.oscuroMetal, [[-1.6, -4.2, 10.8], [-1.6, -4.2, 4], [-1.6, -4.2, -7.4], [-1, -4.2, -8.8], [0, -4.2, -9.2], [1, -4.2, -8.8], [1.6, -4.2, -7.4], [1.6, -4.2, 4], [1.6, -4.2, 10.8]], 0.3, 90, 8);
  d.cajas = [[0, -2, 0, 8, 4, L]];
  return d;
}
export function rfExpulsor() { // eje con dedos que empujan los cubos
  const d = new Refri().cil(R.blancoP, 0.55, L + 3.4, [0, 0, 0], 'z', 20);
  veces(CELDAS, (i) => d.suave(R.blancoP, [3, 0.6, 0.8], [1.7, 0.1, -L / 2 + (i + 0.5) * L / CELDAS], 0.2));
  return d.caja(R.blancoP, [0.5, 0.7, 1], [0, 0, L / 2 + 2]);
}
export function rfPeine() { // cubierta que evita que los cubos vuelvan al molde
  const d = new Refri().suave(R.blancoP, [0.9, 1.4, L], [1.7, 0, 0], 0.25);
  veces(CELDAS + 1, (i) => d.suave(R.blancoP, [3, 0.4, 0.7], [0, 0.3, -L / 2 + 0.35 + i * (L - 0.7) / CELDAS], 0.15));
  return d;
}
export function rfVaso() { return new Refri().bandeja(R.blancoP, [8.6, 3.2, 3.4], 0.3, { borde: 0 }).buje(R.blancoP, 0.9, 0.58, 1.7, 2.6, [0, 0.8]).suave(R.blancoP, [3, 0.5, 2.6], [0, 0.5, 2], 0.15); }
export function rfSoporteFabrica() {
  const d = new Refri();
  d.extr(R.grafito, conHuecos(rect(10.4, 12, 1), hueco(0.65, 0, 2.2)), -0.4, 0.4, 0.1);
  signos((s) => d.caja(R.grafito, [0.4, 11.4, 5.4], [s * 5, 0, 2.8]));
  d.caja(R.grafito, [10, 0.4, 5.4], [0, 5.8, 2.8]).caja(R.grafito, [10, 0.4, 5.4], [0, -5.8, 2.8]);
  return d.suave(R.grafito, [0.5, 4, 24], [-5, 4.6, -11], 0.2).perno([-4.7, 5.4, -20], '+x', 0.36).perno([-4.7, 5.4, -4], '+x', 0.36);
}
export function rfModulo() { // motor, engranes y contactos de la fabrica
  const d = new Refri().suave(R.blancoP, [8.8, 10.4, 3], [0, 0, 0], 0.4).cil(R.niquel, 2.2, 1.4, [-1.4, -1.8, 1.9], 'z', 30).cil(R.blancoP, 1.1, 1.8, [0, 2.2, -1.9], 'z', 22);
  d.engrane(R.blancoP, 26, 1.7, 1.5, 1.9, [1.6, 2.4], 0.3);
  veces(6, (i) => d.cil(R.negroMate, 0.2, 0.06, [2.6, -0.4 - i * 0.7, 1.5], 'z', 10));
  return d.lamina(etiqueta('modulo', 256, 128, '#f4f4f1', [['N  M  H', 44], ['T  V  L', 44]]), 2.6, 1.4, [-2.4, 4, 1.52], '+z');
}
export function rfTapaFabrica() {
  const d = new Refri().suave(R.blancoP, [10.8, 12.4, 1.4], [0, 0, 0], 0.7);
  return d.lamina(etiqueta('fabrica', 400, 128, '#eef0ee', [['FÁBRICA DE HIELO', 40, '#3c6f94']]), 6.6, 2, [0, 2.6, 0.72], '+z').suave(R.gris, [0.8, 2, 0.5], [3.6, -3.4, 0.7], 0.2);
}
export function rfTermostato() { return new Refri().cil(R.aluminio, 1, 0.3, [0, 0, -0.5], 'z', 26).cil(R.negro, 0.95, 0.8, [0, 0, 0], 'z', 26).caja(R.niquel, [0.14, 0.7, 0.8], [-0.4, 0, 0.7]).caja(R.niquel, [0.14, 0.7, 0.8], [0.4, 0, 0.7]); }
export function rfRetenTermostato() { return new Refri().extr(R.aceroPulido, contorno([[-0.4, -0.3], [1.2, -0.3], [1.2, 0.3], [-0.4, 0.3]], 0.12), -0.06, 0.06).perno([0.8, 0, 0.06], '+z', 0.22); }
export function rfBrazoCorte() { // alambre que detiene la fabrica cuando el recipiente esta lleno
  return new Refri().tubo(R.aceroPulido, [[0, 0, 11.4], [1.6, 0, 11.4], [2.2, -0.4, 10.8], [2.8, -3.6, 9.6], [3, -4.2, 8.8], [3, -4.2, 0], [3, -4.2, -8.8], [2.8, -3.6, -9.6], [2.2, -0.4, -10.4], [1.4, 0, -10.6], [0, 0, -10.6]], 0.17, 110, 7);
}
export function rfCubos() { // hielo de media luna, como sale del molde
  const d = new Refri(), s = new THREE.Shape(); s.moveTo(-2.4, 0); s.absarc(0, 0, 2.4, Math.PI, 0, false); s.closePath();
  let k = 7; const azar = () => { k = (k * 16807) % 2147483647; return k / 2147483647; };
  veces(4, (c) => veces(c === 3 ? 14 : 24, () => {
    const g = new THREE.ExtrudeGeometry(s, { depth: 1.3, bevelEnabled: true, bevelSize: 0.25, bevelThickness: 0.25, bevelSegments: 2, curveSegments: 8 });
    d.geo(R.hielo, g, [-9.4 + azar() * 18.8, 1.8 + c * 2.4 + azar() * 0.8, -12 + azar() * 24], [azar() * 360, azar() * 360, azar() * 360]);
  }));
  return d;
}

// ---------- Recipiente y triturador. El eje del sinfin es z. ----------
export function rfRecipiente() {
  const d = new Refri().bandeja(R.claro, [27, 17, 33], 0.4, { borde: 0.6 });
  signos((s) => d.suave(R.claro, [1.2, 0.8, 33], [s * 13.9, 4, 0], 0.25));
  d.cil(R.blancoP, 2, 1, [0, 6.4, -16.4], 'z', 26);
  return d;
}
export function rfSinfin() {
  const d = new Refri(), pts = [];
  veces(4.5 * 16 + 1, (i) => { const a = i / 16 * Math.PI * 2; pts.push([Math.cos(a) * 4.4, Math.sin(a) * 4.4, -13 + i / 72 * 26]); });
  d.tubo(R.aceroPulido, [[0, 0, -16], [0, 0, -14.4], [2, 0.4, -13.6], ...pts], 0.42, 230, 8);
  return d.cil(R.aceroPulido, 0.42, 3.4, [0, 0, 13.4], 'z', 14).caja(R.aceroPulido, [4.4, 0.7, 0.7], [2.2, 0, 13]);
}
export function rfEjeTriturador() { return new Refri().cil(R.aceroPulido, 0.5, 14, [0, 0, 0], 'z', 6).cil(R.aceroPulido, 0.75, 0.6, [0, 0, -6.8], 'z', 18); }
export function rfTambor() { // reparte los cubos hacia las cuchillas
  const d = new Refri().buje(R.blancoP, 6.4, 5.9, 0, 2.2).buje(R.blancoP, 1.2, 0.52, 0, 2.2);
  veces(3, (i) => d.en([0, 0, 0], [0, 0, i * 120], (q) => q.suave(R.blancoP, [5, 0.6, 2.2], [3.5, 0, 1.1], 0.2)));
  return d;
}
const dientes = (r, lado) => { const p = [[0.9, -0.75 * lado]]; veces(4, (i) => { const x = 1.6 + i * (r - 1.8) / 4; p.push([x, -0.75 * lado], [x + (r - 1.8) / 8, -1.15 * lado]); }); p.push([r, -0.6 * lado], [r, 0.7 * lado], [0.9, 0.8 * lado]); return p; };
export function rfCuchilla() { // giratoria: dos brazos dentados
  const d = new Refri().buje(R.aceroPulido, 1.25, 0.5, -0.12, 0.12);
  signos((s) => d.extr(R.aceroPulido, new THREE.Shape(dientes(6, 1).map(([x, y]) => new THREE.Vector2(x * s, y * s))), -0.12, 0.12));
  return d;
}
export function rfCuchillaFija() { return new Refri().buje(R.acero, 1.3, 0.62, -0.12, 0.12).extr(R.acero, new THREE.Shape(dientes(7.2, 1).map(([x, y]) => new THREE.Vector2(-x, y))), -0.12, 0.12); }
export function rfSeparador(alto) { return new Refri().buje(R.blancoP, 1.1, 0.52, -alto / 2, alto / 2); }
export function rfArandela(r, ri) { return new Refri().buje(R.niquel, r, ri, -0.08, 0.08); }
export function rfTuerca() { return new Refri().extr(R.laton, conHuecos(contorno(Array.from({ length: 6 }, (_, i) => polar(1.1, i * Math.PI / 3)), 0.12), hueco(0.5)), -0.45, 0.45, 0.1); }
export function rfAnilloReten() { return new Refri().extr(R.aceroPulido, conHuecos(contorno([[-0.9, -0.5], [-0.5, -0.95], [0.5, -0.95], [0.9, -0.5], [0.9, 0.9], [0.4, 0.9], [0.4, 0], [-0.4, 0], [-0.4, 0.9], [-0.9, 0.9]], 0.2)), -0.06, 0.06); }
export function rfBloqueCuchillas() { return new Refri().suave(R.blancoP, [1.6, 3.4, 6.4], [0, 0, 0], 0.3).caja(R.grafito, [0.1, 1.2, 0.35], [0.82, 0, 0]).caja(R.grafito, [0.1, 1.2, 0.35], [0.82, 0, 1.8]).caja(R.grafito, [0.1, 1.2, 0.35], [0.82, 0, -1.8]); }
export function rfPasador(l) { return new Refri().cil(R.aceroPulido, 0.2, l, [0, 0, 0], 'x', 12); }
export function rfCajaTriturador() {
  const d = new Refri();
  // Abierta por abajo: por ahi cae el hielo.
  const s = new THREE.Shape(); const r = 7.6;
  s.moveTo(-r, -7.4); s.lineTo(-r, 0); s.absarc(0, 0, r, Math.PI, 0, true); s.lineTo(r, -7.4); s.lineTo(r - 0.45, -7.4); s.lineTo(r - 0.45, 0); s.absarc(0, 0, r - 0.45, 0, Math.PI, false); s.lineTo(-r + 0.45, -7.4); s.closePath();
  d.extr(R.claro, s, -5, 5, 0, 26);
  signos((q) => d.suave(R.claro, [3, 1, 10], [q * 8.6, -6.9, 0], 0.2));
  d.cajas = [[-7.4, -1, 0, 0.5, 13, 10], [7.4, -1, 0, 0.5, 13, 10], [0, 7.4, 0, 12, 0.5, 10]];
  return d;
}
export function rfDeflectorHielo() { return new Refri().perfil(R.blancoP, [[-4.6, 0.6], [-4.3, 0.8], [4.6, -1.4], [4.6, -1.8]], -6.8, 0).caja(R.blancoP, [0.3, 2, 9], [-0.15, -0.4, 0]).caja(R.blancoP, [0.3, 2, 9], [-6.7, -0.4, 0]); }
export function rfTapaRecipiente() { // frente: lo que se ve al abrir el congelador
  const d = new Refri().suave(R.blancoP, [28.4, 19.4, 1.4], [0, 0, 0], 0.7).suave(R.blancoP, [28, 1.2, 3], [0, 9.2, -1.6], 0.4).caja(R.grafito, [9, 1.6, 0.1], [0, 5.6, 0.7]).suave(R.blancoP, [10, 0.7, 1.6], [0, 6.6, 1], 0.25);
  return d.lamina(etiqueta('recipiente', 512, 128, '#eef0ee', [['RECIPIENTE DE HIELO', 44, '#3c6f94']]), 10, 2.4, [0, 0.6, 0.72], '+z');
}
export function rfPuertaHielo() { return new Refri().suave(R.grafito, [12.4, 0.5, 5.4], [0, 0, 0], 0.2).cil(R.grafito, 0.4, 13.4, [0, 0.2, -2.7], 'x', 14); }
export function rfFlotante() { return new Refri().perfil(R.blancoP, [[-3, 0], [3, -1.6], [3.1, -1.2], [-2.9, 0.5]], -3, 3).cil(R.blancoP, 0.45, 6.6, [0, 0.4, -2.9], 'x', 14); }
export function rfBrazoControl() { return new Refri().tubo(R.aceroPulido, [[0, 2.4, -19], [0, 0.8, -18.6], [0, 0, -17.4], [0, 0, 0], [0, 0, 15.6], [1, 0, 17], [3, 0, 17.4]], 0.24, 90, 8); }
export function rfResorteRetorno() { return new Refri().resorte(R.aceroPulido, 0.55, -1.6, 1.6, 9, 0.1).aro(R.aceroPulido, 0.45, 0.1, [0, 2, 0], 'z', 18).aro(R.aceroPulido, 0.45, 0.1, [0, -2, 0], 'z', 18); }
export function rfGrapaVarilla() { return new Refri().suave(R.blancoP, [1.4, 1, 1], [0, 0, 0], 0.25).cil(R.grafito, 0.26, 1.1, [0, 0, 0], 'z', 12); }
export function rfAcople(grande) { // dos aspas que encajan con las del recipiente
  const d = new Refri().cil(R.grafito, grande ? 3 : 2.6, 0.7, [0, 0, 0], 'z', 32).cil(R.grafito, 1, 1.4, [0, 0, 0], 'z', 22);
  signos((s) => d.suave(R.grafito, [1.6, 0.8, 1.2], [s * 1.9, 0, grande ? 0.8 : -0.8], 0.15));
  return d;
}
export function rfSoporteMotor() {
  const d = new Refri().extr(R.galvanizado, conHuecos(rect(12.6, 15, 1), hueco(1.6)), -0.15, 0.15);
  signos((s) => d.caja(R.galvanizado, [0.3, 15, 2.4], [s * 6.2, 0, -1.2]));
  signos((s) => signos((q) => d.perno([s * 5, q * 6.4, 0.15], '+z', 0.4)));
  return d;
}
export function rfMotorHielo() { // motor con caja reductora; eje de salida hacia +z
  const d = new Refri().suave(R.galvanizado, [11, 9, 4], [0, 0, 0], 0.5).cil(R.grafito, 3.1, 4.4, [2, 0.4, -3.4], 'z', 34).cil(R.cobre, 2.5, 0.2, [2, 0.4, -5.6], 'z', 30);
  d.cil(R.aceroPulido, 0.55, 5, [-0, 0, 3.4], 'z', 18);
  signos((s) => signos((q) => d.allen([s * 4.7, q * 3.7, 2], '+z', 0.32)));
  return d.suave(R.blanco, [2, 1.4, 1.2], [-3.4, 2, -2.4], 0.15);
}
export function rfSolenoide() { const d = new Refri().suave(R.galvanizado, [3.6, 5, 3], [0, 0, 0], 0.25).cil(R.bobinado, 1.7, 3.2, [0, 0, 0], 'z', 26); return d.cil(R.aceroPulido, 0.5, 5, [0, 3, 0], 'y', 16).aro(R.aceroPulido, 0.5, 0.14, [0, 5.8, 0], 'z', 18).caja(R.niquel, [0.9, 0.1, 0.6], [0, -2.6, 0.8]); }
export function rfCorrederaHielo() { return new Refri().suave(R.blancoP, [1.4, 0.6, 36], [0, 0, 0], 0.2).suave(R.blancoP, [0.5, 2, 36], [0.5, 0.6, 0], 0.15).perno([0.2, 0.9, 14], '-x', 0.3).perno([0.2, 0.9, -14], '-x', 0.3); }

// ---------- Dispensador ----------
const { w: W, h: H } = VENTANA;
export function rfCarcasaDisp() { // nicho donde se pone el vaso. z = 0 es el plano de la puerta
  const d = new Refri(), h = 29, y0 = -H / 2;
  d.entre(R.negro, [-W / 2, W / 2], [y0, y0 + h], [-12, -11.6]).entre(R.negro, [-W / 2, W / 2], [y0, y0 + 0.5], [-12, -0.4]);
  signos((s) => d.entre(R.negro, s < 0 ? [-W / 2, -W / 2 + 0.4] : [W / 2 - 0.4, W / 2], [y0, H / 2], [-12, -0.4]));
  d.entre(R.negro, [-W / 2, W / 2], [y0 + h, y0 + h + 0.4], [-3.4, -0.4]).entre(R.negro, [-W / 2, W / 2], [H / 2 - 0.4, H / 2], [-12, -0.4]);
  signos((s) => d.entre(R.negro, s < 0 ? [-W / 2, -5.4] : [5.4, W / 2], [y0 + h, y0 + h + 0.4], [-12, -3.4]));
  d.cajas = [[0, y0 + 14, -11.8, W, 28, 0.4], [0, y0 + 0.2, -6, W, 0.4, 11], [-W / 2 + 0.2, 0, -6, 0.4, H, 11], [W / 2 - 0.2, 0, -6, 0.4, H, 11]];
  return d;
}
export function rfConductoHielo() { // tolva: recibe el hielo del recipiente y lo lleva al vaso
  const anillo = (y, z, w, f) => [[-w, y, z - f], [w, y, z - f], [w, y, z + f], [-w, y, z + f]];
  const fino = (r) => r.flatMap((p, i) => { const q = r[(i + 1) % 4]; return [0, 0.25, 0.5, 0.75].map((t) => p.map((v, k) => v + (q[k] - v) * t)); });
  const d = new Refri().piel(R.blancoP, [anillo(8, -8, 7, 4.2), anillo(5, -7, 6.4, 4), anillo(-1, -1.4, 4.8, 2.6), anillo(-5, 0.6, 4.4, 2.2)].map(fino), { tapas: false });
  d.cajas = [[0, 1, -8, 12, 12, 1], [0, 1, 0, 10, 10, 1]];
  return d;
}
export function rfCompuerta() { return new Refri().suave(R.grafito, [10, 0.5, 5.4], [0, 0, 0], 0.2).suave(R.hule, [9.4, 0.3, 4.8], [0, 0.35, 0], 0.12).cil(R.aceroPulido, 0.25, 11.4, [0, 0.3, -2.7], 'x', 12); }
export function rfPaleta(clave, t) { const d = new Refri(); d.en([0, 0, 0], [-10, 0, 0], (q) => q.suave(R.grafito, [7.4, 10.6, 0.8], [0, 0, 0], 0.35).lamina(etiqueta(`paleta-${clave}`, 160, 80, '#2c2f34', [[t, 40, '#d7dde1']]), 3.8, 1.9, [0, -2.8, 0.42], '+z')); return d.cil(R.grafito, 0.45, 7.8, [0, 5.2, -0.9], 'x', 14); }
export function rfPanelDisp() {
  const m = impreso('rf-panel', 1024, 512, (c) => {
    c.fillStyle = '#0a0b0c'; c.fillRect(0, 0, 1024, 512);
    [['Agua', 150], ['Cubos', 392], ['Triturado', 634], ['Luz', 876]].forEach(([t, x], i) => {
      c.strokeStyle = i === 1 ? '#8fd4ff' : '#8b9297'; c.lineWidth = 7; c.fillStyle = c.strokeStyle;
      if (i === 0) { c.beginPath(); c.moveTo(x, 96); c.quadraticCurveTo(x + 54, 170, x, 190); c.quadraticCurveTo(x - 54, 170, x, 96); c.stroke(); }
      if (i === 1) for (const [a, b] of [[-46, 140], [6, 140], [-20, 92]]) c.strokeRect(x + a, b, 42, 42);
      if (i === 2) for (const [a, b] of [[-40, 170], [-8, 160], [26, 172], [-22, 128], [14, 124], [-4, 96]]) c.strokeRect(x + a, b, 18, 18);
      if (i === 3) { c.beginPath(); c.arc(x, 142, 24, 0, 7); c.stroke(); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; c.beginPath(); c.moveTo(x + Math.cos(a) * 36, 142 + Math.sin(a) * 36); c.lineTo(x + Math.cos(a) * 50, 142 + Math.sin(a) * 50); c.stroke(); } }
      texto(c, t, x, 246, 42, i === 1 ? '#bfe6ff' : '#c3c9cd', { alinear: 'center' });
    });
    texto(c, 'Filtro', 150, 390, 38, '#8b9297', { alinear: 'center' }); texto(c, 'Bloqueo', 392, 390, 38, '#8b9297', { alinear: 'center' });
    texto(c, 'Temp.', 634, 390, 38, '#8b9297', { alinear: 'center' }); texto(c, '3°C', 876, 384, 64, '#bfe6ff', { alinear: 'center' });
    c.fillStyle = '#4bd07a'; c.beginPath(); c.arc(150, 338, 10, 0, 7); c.fill();
  }, { roughness: 0.2, emite: 0.75 });
  const d = new Refri().suave(R.brillo, [W - 0.9, 11.6, 0.8], [0, 0, 0], 0.25).lamina(m, W - 2, 10.6, [0, 0, 0.42], '+z');
  d.caja(R.tarjeta, [18, 8, 0.2], [0, 0, -1.2]).suave(R.blanco, [3, 1.2, 1], [-5, -2, -1.8], 0.12).caja(R.chip, [1.6, 1.6, 0.2], [3, 0, -1.4]);
  return d;
}
export function rfMarcoDisp() { return new Refri().extr(R.brillo, conHuecos(rect(W + 3, H + 3, 1.6), rect(W - 0.6, H - 0.6, 1)), 0, 0.7, 0.25); }
export function rfRejillaGoteo() { const d = new Refri().bandeja(R.negro, [W - 1.4, 1, 10], 0.25, { borde: 0 }); veces(12, (i) => d.suave(R.manija, [0.5, 0.4, 9.6], [-9.4 + i * 1.71, 1, 0], 0.15)); return d.caja(R.manija, [W - 1.8, 0.3, 0.6], [0, 0.95, 4.4]).caja(R.manija, [W - 1.8, 0.3, 0.6], [0, 0.95, -4.4]); }
export function rfBoquilla() { return new Refri().cil(R.blancoP, 0.75, 2.8, [0, 0, 0], 'y', 20, 0.95).cil(R.blancoP, 0.55, 3, [0, 1.4, -1.6], 'z', 18).suave(R.blancoP, [3, 0.5, 2.4], [0, 1.6, 0], 0.15); }
export function rfSeparadorAgua() { return new Refri().suave(R.blancoP, [11.4, 0.6, 3.2], [0, 0, 0], 0.2).caja(R.blancoP, [0.3, 3, 3.2], [2, -1.4, 0]).caja(R.blancoP, [0.3, 3, 3.2], [-2, -1.4, 0]); }
export function rfLedDisp() { return new Refri().suave(R.blanco, [4.6, 0.5, 1.4], [0, 0, 0], 0.15).caja(R.luz, [0.6, 0.18, 0.6], [-1.2, -0.3, 0]).caja(R.luz, [0.6, 0.18, 0.6], [1.2, -0.3, 0]); }

// ---------- Puertas, dibujadas cerradas en su sitio ----------
const vent = (e = 0) => rect(VENTANA.w + e, VENTANA.h + e, 1.4, VENTANA.x, VENTANA.y);
export function rfPuerta(lado) {
  const d = new Refri(), [x0, x1] = PUERTA[lado], { y0, y1, z0, z1 } = PUERTA, c = (x0 + x1) / 2, w = x1 - x0, h = y1 - y0, m = (y0 + y1) / 2, ice = lado === 'cong';
  const hoja = rect(w, h, 2, c, m), dentro = rect(w - 1.4, h - 1.4, 1, c, m);
  if (ice) { hoja.holes.push(vent()); dentro.holes.push(vent()); }
  d.extr(R.puerta, hoja, z0 + 0.4, z1, 0.9, 8).extr(R.blancoP, dentro, z0 - 0.2, z0 + 0.5);
  // Contrapuerta: dos pilares que sostienen los anaqueles
  const [a, b] = ice ? [-38.6, -11.4] : [-2.6, 38.6];
  for (const [x, s] of [[a, 1], [b, -1]]) {
    d.suave(R.blancoP, [2.4, 153, 7], [x - s * 0.2, 92.5, 33.4], 0.7);
    for (const y of ice ? [16, 42, 68, 158] : [15.6, 45, 73, 101, 130, 147]) d.suave(R.blancoP, [0.9, 5, 1.1], [x + s * 1.2, y + 4, 32], 0.3);
  }
  for (const y of [15, 169]) d.suave(R.blancoP, [b - a + 3.6, 2.4, 7], [(a + b) / 2, y, 33.4], 0.7);
  if (ice) { // cuerpo aislado detras del dispensador
    d.extr(R.blancoP, conHuecos(rect(26.4, 46, 1.4, VENTANA.x, VENTANA.y), vent(0.2)), 31.6, 36.8, 0.4);
    d.extr(R.blancoP, conHuecos(rect(26.4, 46, 1.4, VENTANA.x, VENTANA.y), rect(13.4, 10, 1, VENTANA.x, 131.6)), 31.2, 31.8);
  }
  d.cajas = ice ? [[c, 53, 41, w, 84, 8], [c, 156, 41, w, 35, 8], [-41.6, 117, 41, 7, 42, 8], [-11.2, 117, 41, 7, 42, 8]] : [[c, m, 41, w, h, 8]];
  return d;
}
export function rfEmpaquePuerta(lado) { // iman flexible en todo el borde
  const [x0, x1] = PUERTA[lado], c = (x0 + x1) / 2, w = x1 - x0 - 2.4, h = 159, d = new Refri();
  d.extr(R.empaque, conHuecos(rect(w, h, 1, c, 92.5), rect(w - 3, h - 3, 0.6, c, 92.5)), 35.85, 36.75, 0.25);
  d.extr(R.gris, conHuecos(rect(w - 0.8, h - 0.8, 1, c, 92.5), rect(w - 2, h - 2, 0.6, c, 92.5)), 35.75, 35.9);
  d.cajas = [[x0 + 2.4, 92.5, 36.3, 1.8, h, 0.8], [x1 - 2.4, 92.5, 36.3, 1.8, h, 0.8]];
  return d;
}
export function rfManija() {
  const d = new Refri();
  d.perfil(R.manija, [[3.6, -45], [5, -44], [5.4, -20], [5.5, 0], [5.4, 20], [5, 44], [3.6, 45], [3.5, 44], [4, 20], [4.1, 0], [4, -20], [3.5, -44]], -1.1, 1.1, 0.5);
  signos((s) => d.suave(R.manija, [2, 2.8, 4.4], [0, s * 43, 2.2], 0.4));
  return d;
}
export function rfBalcon(w, h, f, dibujo = 'bin') {
  const d = new Refri().bandeja(R.claro, [w, h, f], 0.4, { borde: 0.4, frente: h });
  d.suave(R.blancoP, [w + 0.2, 1, 0.7], [0, h - 0.4, -f / 2 + 0.2], 0.25); // borde hacia el interior
  signos((s) => d.suave(R.blancoP, [0.7, h * 0.6, 2.2], [s * (w / 2), h * 0.45, f / 2 - 1.4], 0.25));
  if (dibujo === 'latas') veces(3, (i) => d.caja(R.claro, [0.3, h - 1, f - 1], [-w / 2 + (i + 1) * w / 4, h / 2, 0]));
  return d;
}
export function rfMoldura(w) { return new Refri().suave(R.blancoP, [w, 7, 0.8], [0, 0, 0], 0.35).suave(R.blancoP, [w, 0.8, 2.4], [0, -3.2, 0.9], 0.3).suave(R.manija, [w - 2, 0.5, 0.2], [0, 2.4, -0.42], 0.1); }
export function rfPuertaLacteos() { return new Refri().perfil(R.claro, [[-5.6, -6], [-5.2, -6], [-4.6, 2.4], [4.4, 6], [4.4, 6.4], [-5, 2.8]], -19, 19).cil(R.blancoP, 0.4, 39, [0, 6, 4.4], 'x', 14).suave(R.blancoP, [10, 0.7, 0.8], [0, -5.6, -5.8], 0.25); }
export function rfBujePuerta() { return new Refri().torno(R.blancoP, [[0.7, 0], [1.5, 0], [1.5, 0.35], [1.05, 0.5], [1.05, 2.2], [0.7, 2.2], [0.7, 0]], [0, 0, 0], 'y', 26); }
export function rfTope() { return new Refri().placa(R.galvanizado, conHuecos(contorno([[-1.4, -1.4], [5, -1.4], [5, 1.2], [1.4, 1.2], [1, 2.8], [-1.4, 2.8]], 0.4), hueco(0.75)), 0, 0.3).perno([3, -0.02, 0.1], '-y', 0.34).perno([4.4, -0.02, 0.4], '-y', 0.34); }
export function rfAmortiguaPuerta() { return new Refri().cil(R.hule, 0.7, 0.6, [0, 0, 0], 'z', 20).cil(R.hule, 0.35, 1.2, [0, 0, 0.5], 'z', 14); }
export function rfEmblema() { return new Refri().suave(R.cromo, [9.4, 1.7, 0.25], [0, 0, 0], 0.12).lamina(etiqueta('emblema', 512, 96, '#c9cdd0', [['THINGS3D', 66, '#2c3034']], { metalness: 0.5, roughness: 0.3 }), 9, 1.5, [0, 0, 0.14], '+z'); }
