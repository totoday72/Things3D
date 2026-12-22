// Gabinete, interiores, bisagras, rodillos, repisas y cajones.
import { impreso, texto } from './../taller.js';
import { conHuecos, contorno, hueco, rect } from './../moto/forma.js';
import { CONG, FRENTE, PISO, R, REFRI, Refri, TECHO, etiqueta, signos, veces } from './medidas.js';

const ANCHO = [-45.5, 45.5], ALTO = 174.3;
// Contorno interior visto de lado: el escalon del fondo deja sitio al compresor.
const HUECO = [[FRENTE, PISO - 0.4], [-1.5, PISO - 0.4], [-8, 34], [-31.6, 34], [-31.6, TECHO + 0.4], [FRENTE, TECHO + 0.4]];

export function rfGabinete() {
  const d = new Refri(), z = [-35.5, FRENTE];
  signos((s) => {
    d.entre(R.lamina, s < 0 ? [-45.5, -45.1] : [45.1, 45.5], [6, ALTO], z);
    d.entre(R.espumaP, s < 0 ? [-45.1, -41.3] : [41.3, 45.1], [30, ALTO - 0.4], [-35.1, FRENTE - 0.3]);
    d.entre(R.espumaP, s < 0 ? [-45.1, -41.3] : [41.3, 45.1], [8, 30], [-4, FRENTE - 0.3]);
    d.entre(R.lamina, s < 0 ? [-45.5, -41.3] : [41.3, 45.5], [8, ALTO], [FRENTE - 0.3, FRENTE]);
  });
  d.entre(R.lamina, ANCHO, [ALTO - 0.4, ALTO], z);
  d.entre(R.espumaP, [-45.1, 45.1], [TECHO + 0.4, ALTO - 0.4], [-35.1, FRENTE - 0.3]);
  d.entre(R.lamina, ANCHO, [30, ALTO], [-35.5, -35.1]);
  d.entre(R.espumaP, [-41.3, 41.3], [34, TECHO + 0.4], [-35.1, -31.6]);
  d.perfil(R.espumaP, HUECO.map(([z, y]) => [Math.min(z, FRENTE - 0.3), y]), -8.7, -5.3);
  d.entre(R.lamina, [-8.7, -5.3], [8, ALTO], [FRENTE - 0.3, FRENTE]);
  d.entre(R.lamina, [-41.3, 41.3], [TECHO + 0.4, ALTO], [FRENTE - 0.3, FRENTE]).entre(R.lamina, [-41.3, 41.3], [8, PISO - 0.4], [FRENTE - 0.3, FRENTE]);
  d.perfil(R.espumaP, [[FRENTE - 0.3, 8.3], [-4.2, 8.3], [-10.7, 30.3], [-35.1, 30.3], [-35.1, 34], [-8, 34], [-1.5, PISO - 0.4], [FRENTE - 0.3, PISO - 0.4]], -45.1, 45.1);
  d.perfil(R.galvanizado, [[FRENTE - 0.3, 8], [-4.4, 8], [-10.9, 30], [-35.1, 30], [-35.1, 30.3], [-10.7, 30.3], [-4.2, 8.3], [FRENTE - 0.3, 8.3]], -45.1, 45.1);
  d.cajas = [[-43.4, 90, 0, 4.2, 168, 71], [43.4, 90, 0, 4.2, 168, 71], [0, 172.2, 0, 91, 4, 71], [0, 101, -33.5, 91, 146, 4],
    [-7, 102, 2, 3.4, 136, 66], [0, 9.8, 15.5, 91, 3.4, 39], [0, 32, -22, 91, 4, 27]];
  return d;
}

// Recubrimiento plastico de un compartimiento. guias: alturas de las costillas laterales.
export function rfInterior(lado, guias) {
  const d = new Refri(), [x0, x1] = lado === 'cong' ? CONG : REFRI, e = 0.4;
  signos((s) => {
    const x = s < 0 ? x0 - e : x1;
    d.perfil(R.blancoP, HUECO, x, x + e);
    for (const y of guias) d.suave(R.blancoP, [0.7, 1.1, 40], [s < 0 ? x0 + 0.3 : x1 - 0.3, y, 2], 0.3);
  });
  const x = [x0 - e, x1 + e];
  d.entre(R.blancoP, x, [TECHO, TECHO + e], [-31.6, FRENTE]).entre(R.blancoP, x, [34, TECHO], [-31.6, -31.2]);
  d.entre(R.blancoP, x, [PISO - e, PISO], [-1.5, FRENTE]).entre(R.blancoP, x, [34, 34.4], [-31.6, -8]);
  d.perfil(R.blancoP, [[-1.5, PISO - e], [-8, 34], [-7.6, 34.3], [-1.1, PISO]], ...x);
  // Reborde que tapa la union con la lamina del gabinete
  d.entre(R.blancoP, [x0 - 0.9, x0], [PISO - 0.8, TECHO + 0.8], [FRENTE, FRENTE + 0.25]).entre(R.blancoP, [x1, x1 + 0.9], [PISO - 0.8, TECHO + 0.8], [FRENTE, FRENTE + 0.25]);
  d.entre(R.blancoP, [x0, x1], [TECHO, TECHO + 0.8], [FRENTE, FRENTE + 0.25]).entre(R.blancoP, [x0, x1], [PISO - 0.8, PISO], [FRENTE, FRENTE + 0.25]);
  const c = (x0 + x1) / 2, w = x1 - x0;
  d.cajas = [[x0 - 0.2, 100, 2, 0.4, 138, 66], [x1 + 0.2, 100, 2, 0.4, 138, 66], [c, 170, 2, w, 0.4, 66], [c, 100, -31.4, w, 138, 0.4], [c, 11.8, 17, w, 0.4, 36], [c, 34.2, -20, w, 0.4, 23]];
  return d;
}

// ---------- Base ----------
export function rfSoporteRodillo() {
  const d = new Refri();
  signos((s) => d.perfil(R.zinc, [[-5, 3], [-2, -3.8], [2, -3.8], [5, 3]], s * 1.75 - 0.12, s * 1.75 + 0.12, 0.8));
  d.caja(R.zinc, [3.7, 0.25, 12], [0, 3, 0]);
  signos((s) => d.perno([0, 3.1, s * 5.2], '+y', 0.4));
  d.cajas = [[0, 3, 0, 3.7, 0.5, 12]];
  return d;
}
export function rfRodillo() { return new Refri().torno(R.grafito, [[0.42, -1.2], [2, -1.2], [2.2, -0.9], [2.2, 0.9], [2, 1.2], [0.42, 1.2]], [0, 0, 0], 'x', 32).aro(R.gris, 1.4, 0.12, [1.2, 0, 0], 'x'); }
export function rfEje(r, l) { const d = new Refri().cil(R.aceroPulido, r, l, [0, 0, 0], 'x', 18); return d.cil(R.aceroPulido, r * 1.6, 0.25, [l / 2, 0, 0], 'x', 18); }
export function rfRodilloTrasero() {
  const d = new Refri();
  signos((s) => d.perfil(R.zinc, [[-2.6, 5], [-1.6, -1], [1.6, -1], [2.6, 5]], s * 1.7 - 0.12, s * 1.7 + 0.12, 0.6));
  d.caja(R.zinc, [3.6, 0.25, 5.6], [0, 5, 0]).cil(R.aceroPulido, 0.4, 4, [0, 0, 0], 'x').cil(R.grafito, 2.2, 2.4, [0, 0, 0], 'x', 32);
  return d.perno([0, 5.1, 1.9], '+y', 0.4);
}
export function rfBisagraSup(s) { // placa sobre el gabinete; el pasador baja a la puerta
  const d = new Refri();
  d.placa(R.galvanizado, conHuecos(contorno([[-6, 7], [2.2, 7], [2.2, -1.6], [-1.8, -1.6], [-2.4, 2], [-6, 2]].map(([x, y]) => [x * s, y]), 0.8), hueco(0.3, -4.4 * s, 4.6)), 0, 0.4);
  d.cil(R.aceroPulido, 0.55, 3.4, [0, -1.5, 0], 'y', 20);
  for (const [x, z] of [[-4.6, -6], [-4.6, -3], [0.4, -5.6]]) d.perno([x * s, 0.4, z], '+y', 0.4);
  return d;
}
export function rfBisagraInf(s) {
  const d = new Refri();
  d.caja(R.galvanizado, [7, 4.6, 0.4], [-1.6 * s, -1.6, -3.2]).placa(R.galvanizado, contorno([[-5 * s, 3.2], [1.8 * s, 3.2], [1.8 * s, -1.6], [-1.8 * s, -1.6]], 0.7), 0, 0.45);
  d.cil(R.aceroPulido, 0.6, 3, [0, 1.6, 0], 'y', 20);
  for (const x of [-4, -1.6, 0.8]) d.perno([x * s, -2, -3], '+z', 0.4);
  return d;
}
export function rfLeva() { // al abrir, la puerta sube por la rampa y su peso la cierra
  return new Refri().buje(R.blancoP, 1.3, 0.65, 0, 0.45, [0, 0], 'y').en([0, 0.45, 0], [0, 0, 0], (q) => veces(8, (i) => {
    const a = i * 45, h = 0.15 + 0.35 * Math.abs(Math.sin(a * Math.PI / 180));
    q.en([0, 0, 0], [0, a, 0], (k) => k.caja(R.blancoP, [0.5, h, 0.72], [0.98, h / 2, 0]));
  }));
}
export function rfRejilla() {
  const d = new Refri();
  d.suave(R.grafito, [89, 6.6, 1.2], [0, 0, 0], 0.5);
  veces(4, (f) => veces(26, (i) => d.caja(R.negroMate, [2.3, 0.6, 0.1], [-39.4 + i * 3.15, 1.9 - f * 1.25, 0.61])));
  signos((s) => d.suave(R.grafito, [1.4, 3, 2.6], [s * 40, 0, -1.6], 0.2));
  return d;
}
export function rfRelleno() { return new Refri().suave(R.gris, [4.4, 2.2, 0.8], [0, 0, 0], 0.25).caja(R.gris, [2, 0.8, 1.6], [0, 0, -1]); }
export function rfDesague() { return new Refri().torno(R.blancoP, [[0.7, -2], [1, -2], [1, 1], [2, 2], [1.7, 2], [0.7, 1]], [0, 0, 0], 'y', 28); }
export function rfTuboDesague(l) { return new Refri().buje(R.gris, 1.25, 1.02, -l / 2, l / 2, [0, 0], 'y').aro(R.gris, 1.3, 0.14, [0, l / 2 - 0.3, 0]).aro(R.gris, 1.3, 0.14, [0, -l / 2 + 0.3, 0]); }

// ---------- Repisas y cajones ----------
export function rfRepisa(w, f, borde = 'blanco') {
  const d = new Refri(), m = borde === 'blanco' ? R.blancoP : R.canto;
  d.caja(R.vidrioR, [w, 0.42, f - 1.4], [0, 0, 0]);
  d.suave(m, [w, 1, 0.9], [0, 0, f / 2 - 0.45], 0.3).suave(m, [w, 1.4, 0.7], [0, 0.3, -f / 2 + 0.35], 0.25);
  signos((s) => d.caja(R.canto, [0.12, 0.44, f - 1.6], [s * w / 2, 0, 0]));
  return d;
}
export function rfPerno() { return new Refri().cil(R.blancoP, 0.5, 1.2, [0, 0, 0], 'x', 16).cil(R.blancoP, 0.85, 0.25, [-0.35, 0, 0], 'x', 18).cil(R.niquel, 0.22, 0.12, [0.62, 0, 0], 'x', 12); }
export function rfCajon(w, h, f, tono = 'claro') {
  const m = tono === 'claro' ? R.claro : R.blancoP;
  const d = new Refri().bandeja(m, [w, h, f], 0.35, { borde: 0.6 });
  d.suave(m, [w + 0.6, h, 0.9], [0, h / 2, f / 2 + 0.3], 0.35);
  return d.suave(R.blancoP, [w * 0.55, 1.1, 1.5], [0, h - 0.9, f / 2 + 1], 0.4);  // tirador
}
export function rfTapaCajon(w, f) {
  const d = new Refri();
  d.caja(R.vidrioR, [w - 3, 0.4, f - 4], [0, 0.1, -0.5]);
  signos((s) => d.suave(R.blancoP, [1.7, 1.2, f], [s * (w / 2 - 0.85), 0, 0], 0.3));
  return d.suave(R.blancoP, [w, 1.2, 1.5], [0, 0, -f / 2 + 0.75], 0.3).suave(R.blancoP, [w, 2.6, 2.4], [0, -0.4, f / 2 - 1.2], 0.4);
}
export function rfCajaHumedad() {
  const d = new Refri().suave(R.blancoP, [15, 2, 0.8], [0, 0, 0], 0.3);
  veces(7, (i) => d.caja(R.negroMate, [0.9, 0.7, 0.05], [-5.4 + i * 1.8, 0.4, 0.42]));
  return d;
}
export function rfCorredera() {
  const d = new Refri().suave(R.gris, [5.6, 0.7, 0.4], [0, 0, 0], 0.15).suave(R.gris, [1.1, 0.9, 0.9], [0, 0, 0.4], 0.2);
  return d;
}
export function rfRiel(l) { const d = new Refri(); d.perfil(R.blancoP, [[-l / 2, -0.9], [l / 2, -0.9], [l / 2, 0.9], [-l / 2, 0.9]], -0.15, 0.15, 0.3); return d.caja(R.blancoP, [1.1, 0.3, l], [0.5, -0.75, 0]).perno([0.15, 0.2, l * 0.35], '+x', 0.3).perno([0.15, 0.2, -l * 0.35], '+x', 0.3); }

// ---------- Aire y luz del compartimiento de alimentos ----------
export function rfDifusor() {
  const d = new Refri();
  d.suave(R.espuma, [5.4, 13, 11], [0, 0, 0], 0.5).caja(R.negroMate, [0.1, 7, 7], [-2.7, 0.5, 0]);
  return d.caja(R.negroMate, [3.6, 0.1, 7], [0, -6.5, 0]);
}
export function rfDamper() { // compuerta con motor de pasos
  const d = new Refri();
  d.extr(R.blancoP, conHuecos(rect(8.4, 8.4, 0.5), hueco(3.2)), -0.5, 0.5).suave(R.blancoP, [3, 3.4, 1.8], [5.4, 0, 0], 0.3).cil(R.niquel, 0.9, 1.9, [5.4, 0, 0], 'z', 20);
  d.en([0, 3.2, 0.3], [-28, 0, 0], (q) => q.caja(R.grafito, [7, 6.8, 0.3], [0, -3.4, 0]).cil(R.blancoP, 0.3, 8.2, [0, 0, 0], 'x', 12));
  return d;
}
export function rfTapaDifusor() {
  const d = new Refri().suave(R.blancoP, [7, 15, 13], [0, 0, 0], 0.9);
  veces(6, (i) => d.caja(R.grafito, [0.08, 0.55, 9.4], [3.5, 4 - i * 1.6, 0]));
  veces(5, (i) => d.caja(R.grafito, [4.6, 0.55, 0.08], [0, 3.4 - i * 1.6, 6.5]));
  return d;
}
export function rfModuloLed(n = 6) {
  const d = new Refri().suave(R.blanco, [11, 0.5, 3.2], [0, 0, 0], 0.15).caja(R.blancoP, [10, 0.12, 2.4], [0, -0.3, 0]);
  veces(n, (i) => d.caja(R.luz, [0.6, 0.16, 0.6], [-4.4 + i * 8.8 / (n - 1), -0.4, 0]));
  return d.suave(R.blanco, [1.6, 0.9, 1.4], [4.6, 0.6, 0], 0.15);
}
export function rfLente() { const d = new Refri().suave(R.claro, [14.5, 1.5, 5.4], [0, 0, 0], 0.6); veces(9, (i) => d.caja(R.claro, [0.2, 0.15, 4.4], [-5.6 + i * 1.4, -0.76, 0])); return d; }
export function rfInterruptor() { // de balancin: la puerta lo presiona al cerrar
  return new Refri().suave(R.blancoP, [2.4, 1.6, 4.4], [0, 0, 0], 0.25).suave(R.gris, [1.1, 0.9, 2.6], [0, -0.9, 0.5], 0.3).caja(R.niquel, [0.12, 0.9, 0.5], [-0.6, 1.1, -1]).caja(R.niquel, [0.12, 0.9, 0.5], [0.6, 1.1, -1]);
}
export function rfTermistor() {
  const d = new Refri().suave(R.blancoP, [1.2, 2.6, 1.2], [0, 0, 0], 0.5);
  signos((s) => d.tubo(R.gris, [[s * 0.2, 1.2, 0], [s * 0.3, 2.6, 0.1], [s * 0.5, 3.8, 0]], 0.1));
  return d.suave(R.blancoP, [1.2, 0.9, 0.8], [0, 4.1, 0], 0.12);
}
export function rfGrapa(w = 1.8) { return new Refri().extr(R.blancoP, contorno([[-w / 2, 0], [w / 2, 0], [w / 2, 1.8], [w / 2 - 0.3, 1.8], [w / 2 - 0.3, 0.35], [-w / 2 + 0.3, 0.35], [-w / 2 + 0.3, 1.8], [-w / 2, 1.8]], 0.12), -0.6, 0.6).cil(R.blancoP, 0.3, 0.9, [0, -0.4, 0], 'y', 14); }

// ---------- Agua ----------
export function rfFiltro() { // EDR1: cartucho cilindrico que entra de frente; eje z
  const d = new Refri();
  d.torno(R.blanco, [[0, -12], [1.5, -12], [1.5, -10], [2.9, -9.4], [2.9, 9.6], [3.1, 10], [3.1, 11.6], [0, 12]], [0, 0, 0], 'z', 40);
  signos((s) => d.cil(R.azul, 0.45, 1.6, [s * 0.75, 0, -12.6], 'z', 16).aro(R.negro, 0.45, 0.1, [s * 0.75, 0, -12.9], 'z', 18));
  const m = impreso('rf-filtro', 512, 256, (c) => { c.fillStyle = '#f4f7f8'; c.fillRect(0, 0, 512, 256); c.fillStyle = '#1b78b8'; c.fillRect(0, 0, 512, 78); texto(c, 'FILTRO 1', 256, 42, 52, '#fff', { alinear: 'center', peso: 800 }); texto(c, 'AGUA Y HIELO', 256, 128, 46, '#1b5f90', { alinear: 'center' }); texto(c, '757 L · 6 MESES', 256, 200, 38, '#59646b', { alinear: 'center' }); });
  return d.lamina(m, 9, 4.2, [0, -2.94, 1], '-y', 90).suave(R.azul, [2.6, 0.5, 0.8], [0, 0, 12.1], 0.2);
}
export function rfCajaFiltro() {
  const d = new Refri();
  d.torno(R.blancoP, [[3.3, 11], [3.8, 11], [3.8, -13], [0, -13], [0, -12.6], [3.3, -12.6], [3.3, 11]], [0, 0, 0], 'z', 36);
  d.suave(R.blancoP, [9, 1, 24], [0, 3.9, -1], 0.3);
  signos((s) => d.cil(R.gris, 0.6, 1.8, [s * 1.4, 0, -13.8], 'z', 16));
  d.cajas = [[0, 3.8, -1, 9, 1, 24], [-3.6, 0, -1, 0.5, 7, 24], [3.6, 0, -1, 0.5, 7, 24], [0, 0, -12.9, 7, 7, 0.5]];
  return d;
}
export function rfTapaFiltro() { return new Refri().suave(R.blancoP, [9.4, 9.4, 0.8], [0, 0, 0], 0.35).suave(R.gris, [3.4, 0.8, 0.5], [0, -3.4, 0.5], 0.2).cil(R.blancoP, 0.4, 9, [0, 4.6, -0.2], 'x', 14); }
export function rfCabezaFiltro() { // valvula que se abre al insertar el filtro
  const d = new Refri().suave(R.gris, [6, 4.6, 2.8], [0, 0, 0], 0.5);
  signos((s) => d.cil(R.gris, 0.7, 2.4, [s * 1.4, 0, -2.2], 'z', 18).aro(R.blanco, 0.75, 0.14, [s * 1.4, 0, -3.2], 'z', 18));
  return d.cil(R.niquel, 0.6, 1, [0, 1.4, 1.6], 'z', 14);
}
export function rfDeposito() { // manguera enrollada que enfria el agua
  const d = new Refri(), pts = [];
  veces(8 * 14 + 1, (i) => { const a = i / 14 * Math.PI * 2; pts.push([Math.cos(a) * 15, Math.sin(a) * 6, -2.6 + i / 14 * 0.74]); });
  d.tubo(R.azulClaro, pts, 0.4, 260, 7);
  signos((s) => d.suave(R.blancoP, [1.2, 2, 6.6], [s * 6, 5.9, 0], 0.2).suave(R.blancoP, [1.2, 2, 6.6], [s * 6, -5.9, 0], 0.2));
  return d;
}
export function rfValvula() { // electrovalvula doble: fabrica de hielo y dispensador
  const d = new Refri().suave(R.blancoP, [7.4, 2.6, 3], [0, 0, 0], 0.4).caja(R.zinc, [8.6, 4.6, 0.2], [0, 0.6, -1.7]);
  signos((s) => {
    d.cil(R.verde, 1.5, 3, [s * 1.9, 2.8, 0], 'y', 26).cil(R.niquel, 0.6, 3.3, [s * 1.9, 2.8, 0], 'y', 16).caja(R.niquel, [0.1, 0.6, 1.1], [s * 1.9 - 0.3, 3.6, 1.8]).caja(R.niquel, [0.1, 0.6, 1.1], [s * 1.9 + 0.3, 3.6, 1.8]);
    d.cil(R.blancoP, 0.6, 1.8, [s * 1.9, -2, 0], 'y', 18).perno([s * 3.8, 2.2, -1.6], '+z', 0.35);
  });
  return d.cil(R.laton, 1.2, 2.2, [-4.6, 0, 0], 'x', 24).aro(R.laton, 1.1, 0.12, [-5.4, 0, 0], 'x').aro(R.laton, 1.1, 0.12, [-5, 0, 0], 'x');
}
export function rfUnion() { return new Refri().cil(R.blancoP, 0.62, 3, [0, 0, 0], 'x', 20).cil(R.gris, 0.85, 0.5, [-1.4, 0, 0], 'x', 20).cil(R.gris, 0.85, 0.5, [1.4, 0, 0], 'x', 20); }
export function rfAro(r, g) { return new Refri().buje(R.azul, r, r - g, -0.2, 0.2, [0, 0], 'x'); }
export function rfAbrazadera() { const d = new Refri().aro(R.negro, 0.65, 0.17, [0, 0, 0], 'x', 24); return d.suave(R.negro, [0.7, 0.3, 1.5], [0, -0.75, -0.5], 0.1).perno([0, -0.6, -0.9], '+y', 0.24); }
export function rfAccesorio() { return new Refri().cil(R.blancoP, 0.6, 2.6, [0, 0, 0], 'y', 18).cil(R.blancoP, 0.5, 2, [0, 1, -1], 'z', 18).aro(R.negro, 0.6, 0.12, [0, -1, 0]); }

// ---------- Placas ----------
export function rfPlacaDatos() { return new Refri().caja(R.blanco, [9, 5.4, 0.05], [0, 0, 0]).lamina(etiqueta('datos', 512, 300, '#f3f4f3', [['REFRIGERADOR 24.6 pies³', 34], ['115 V ~ 60 Hz', 34], ['R600a  68 g', 40, '#a3131c'], ['INFLAMABLE', 34, '#a3131c']]), 8.8, 5.2, [0, 0, 0.04], '+z'); }
export function rfAislanteSonido() { const d = new Refri().suave(R.espuma, [27, 1.2, 20], [0, 0, 0], 0.4); return d; }

