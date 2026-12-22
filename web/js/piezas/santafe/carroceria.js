// Carroceria del Santa Fe: monocasco, paneles, puertas, vidrios, luces y defensas.
import * as THREE from 'three';
import { impreso, texto } from './../taller.js';
import { contorno, circulo, hueco, conHuecos, rect } from './../moto/forma.js';
import { F, Moto, par, lados, costado, ancho, frente, cola, qDe, cofre, cofreY, bordeCofre, guarda, guardaV, techo, parabrisas, parabrisasW, EJE, LARGO, suave, curva } from './medidas.js';

const arco = (cx, r, a0, a1, n = 14, cy = EJE.y) => Array.from({ length: n + 1 }, (_, i) => {
  const a = (a0 + (a1 - a0) * i / n) * Math.PI / 180; return [cx + Math.cos(a) * r, cy + Math.sin(a) * r]; });
const mezcla = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
const huecoDe = (pts, r = 1) => new THREE.Path(contorno(pts, r).getPoints(10).reverse());
const tira = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
const RASGO = 41;                             // radio de los arcos de las ruedas

// ---------- Monocasco ----------
const TRAMOS = { del: [92, 8, 30, 29], cen: [8, -62, 29, 30], tras: [-62, -214, 46, 48] };
export const pisoY = (tramo, x, z) => { // altura del piso, con el tunel central
  const [x0, x1, y0, y1] = TRAMOS[tramo], a = Math.abs(z), y = y0 + (y1 - y0) * (x - x0) / (x1 - x0);
  return y + (tramo === 'tras' ? 3 * suave((a - 48) / 6) : 15 * suave((17 - a) / 7) + 5 * suave((a - 66) / 5));
};
export function sfPiso(tramo) { // lamina estampada con nervios y tunel central
  const [x0, x1, y0, y1] = TRAMOS[tramo], d = new Moto(), w = tramo === 'tras' ? 57 : 74, n = 24, m = 30;
  const alto = (x, z) => pisoY(tramo, x, z) + 0.7 * (Math.sin(z * 0.62) > 0.55 && Math.abs(z) > 20 && Math.abs(z) < 62 ? 1 : 0);
  const malla = (h) => tira(n, (i) => tira(m * 2, (j) => { const x = x0 + (x1 - x0) * i, z = -w + 2 * w * j; return [x, alto(x, z) - h, z]; }));
  d.piel(F.imprimado, malla(0), { tapas: false, cerrada: false });
  lados((s) => { // largueros por debajo
    d.caja(F.imprimado, [Math.abs(x1 - x0), 6, 7], [(x0 + x1) / 2, y0 + (tramo === 'tras' ? -1.5 : -3.5), s * (tramo === 'tras' ? 50 : 44)]);
    if (tramo === 'cen') d.caja(F.imprimado, [8, 5, 44], [-30, 33, s * 42]).caja(F.imprimado, [8, 5, 44], [2, 33, s * 42]);
  });
  if (tramo === 'tras') d.caja(F.imprimado, [7, 6, 100], [-108, 43, 0]).caja(F.imprimado, [4, 16, 148], [-62, 38, 0]);
  return Object.assign(d, { cajas: [[(x0 + x1) / 2, y0, 0, Math.abs(x1 - x0), 3, w * 2]] });
}
export function sfTablero() { // pared cortafuego
  const d = new Moto();
  const pared = conHuecos(contorno([[-74, 34], [74, 34], [76, 70], [72, 100], [-72, 100], [-76, 70]], 6), hueco(4, -36, 62), hueco(7, 22, 68), hueco(3, -18, 48), hueco(3.4, 48, 76));
  d.lamina(F.imprimado, pared, (z, y) => [97 - 6 * suave((52 - y) / 20) + 2 * suave((y - 88) / 10), y, z], { dentro: [0, 60, 0] });
  for (const y of [54, 80]) d.caja(F.imprimado, [1.6, 2, 130], [97.6, y, 0]);
  return d.suave(F.aislante, [1.4, 26, 90], [98.6, 67, 6], 0.6);
}
export function sfCubretablero() { // panel bajo el parabrisas
  const d = new Moto();
  d.entre(F.imprimado, tira(20, (t) => { const z = -73 + 146 * t; const p = parabrisas(z, 0); return [p[0] - 1, p[1] - 2, z]; }), tira(20, (t) => { const z = -73 + 146 * t; return [98 - 12 * (z / 73) ** 2, 97, z]; }), 1);
  return d.entre(F.imprimado, tira(20, (t) => { const z = -73 + 146 * t; return [98 - 12 * (z / 73) ** 2, 97, z]; }), tira(20, (t) => { const z = -73 + 146 * t; return [106 - 12 * (z / 73) ** 2, 99, z]; }), 0);
}
export const sfFaldon = par(() => { // faldon interior con la torre del amortiguador y el larguero
  const d = new Moto();
  d.caja(F.imprimado, [108, 11, 8], [150, 50, 52]).caja(F.imprimado, [80, 5, 5], [134, 90, 73]);
  const paso = (x) => { const u = (x - EJE.del) / 46; return Math.abs(u) < 1 ? 44 * Math.sqrt(1 - u * u) : 0; };
  d.entre(F.imprimado, tira(26, (t) => { const x = 96 + 84 * t; return [x, 89 - Math.max(0, x - 150) * 0.12, 72]; }), tira(26, (t) => { const x = 96 + 84 * t; return [x, 52 + paso(x) * 0.5, 55]; }), 0);
  d.torno(F.imprimado, [[13, 0], [12, 22], [9.6, 26], [4, 26]], [EJE.del - 1, 70, 58], 'y', 32);
  for (let i = 0; i < 3; i++) { const a = i * 2.094 + 0.5; d.cil(F.imprimado, 1.2, 0.4, [EJE.del - 1 + Math.cos(a) * 7, 96.2, 58 + Math.sin(a) * 7], 'y', 14); }
  return d;
});
export function sfSoporteRadiador() {
  const d = new Moto();
  d.caja(F.imprimado, [5, 5, 92], [196, 82, 0]).caja(F.imprimado, [7, 7, 108], [197, 32, 0]);
  lados((s) => { d.caja(F.imprimado, [4, 46, 6], [198, 57, s * 44]).caja(F.imprimado, [3, 24, 20], [183, 68, s * 56]).caja(F.imprimado, [15, 4, 5], [190, 80, s * 44]); });
  return d.caja(F.imprimado, [4, 46, 4], [202, 57, 0]);
}
// Linea superior de las puertas, sobre el costado.
const LINEA = [[86, 103], [66, 121], [46, 139], [31, 150], [16, 153.6], [-20, 155], [-60, 155], [-104, 153.4], [-140, 151], [-160, 148]];
export const sfLateral = par(() => { // marco de puertas: pilares A y B y larguero del techo
  const d = new Moto();
  const a = LINEA.map(([x, y]) => { const p = costado(x, y); p[2] -= 1.4; return p; });
  const b = [parabrisas(71, 1), parabrisas(parabrisasW(26), 26), parabrisas(parabrisasW(52), 52), parabrisas(parabrisasW(72), 72), techo(16, 59), techo(-20, 59), techo(-60, 59), techo(-104, 59), techo(-140, 58), techo(-166, 56)].map((p) => [...p]);
  const fino = (c) => new THREE.CatmullRomCurve3(c.map((p) => new THREE.Vector3(...p)), false, 'centripetal').getPoints(60).map((v) => v.toArray());
  d.entre(F.pintura, fino(a), fino(b), 1.1);
  d.entre(F.pintura, fino(a.map(([x, y, z]) => [x, y - 3, z - 5])), fino(a), 0); // ceja donde sella la puerta
  const pil = (y) => { const z = ancho(-20, y) - 4.6; return [[-14, y, z], [-25.5, y, z], [-25.5, y, z - 6], [-14, y, z - 6]]; };
  d.piel(F.pintura, tira(16, (t) => pil(34 + 119 * t)));
  const pilA = (y) => { const z = 78; return [[89, y, z], [81, y, z], [81, y, z - 7], [92, y, z - 7]]; };
  d.piel(F.pintura, tira(8, (t) => pilA(34 + 68 * t)));
  for (const [x, y] of [[-19, 84], [-19, 60], [85, 84], [85, 56]]) d.suave(F.galvanizado, [3, 6, 1.2], [x, y, x > 0 ? 78.4 : ancho(-20, y) - 4], 0.3);
  return d;
});
export const sfEstribo = par(() => { const d = new Moto(); return d.lamina(F.pintura, contorno([[88, 24], [-88, 24], [-88, 36], [88, 36]], 2), (x, y) => [x, y, ancho(x, y) - 2.4], { canto: 5 }).caja(F.imprimado, [172, 8, 7], [0, 31, 76]); });
export const sfRefuerzoEstribo = par(() => new Moto().caja(F.imprimado, [168, 7, 5], [0, 31, 71]));
// Costado trasero en coordenadas de la cola: q crece hacia el frente a partir de LARGO.
const qX = (x, y) => { const base = cola(LARGO, y)[0]; return LARGO + x - base; };
const enCola = (pts) => pts.map(([x, y]) => [qX(x, y), y]);
// Medio ancho del porton a cada altura.
const bordePorton = curva([[62, 58], [67, 59.4], [88, 60.4], [106, 59.4], [130, 54], [152, 47]]);
const filo = (y, k = 0.7) => [qDe(cola, bordePorton(y) + k, y), y];
const LAMPARA = [filo(70, 1.6), filo(88, 1.6), filo(104, 1.6), [82, 105.5], [97, 101], [116, 90], [112, 78], [92, 70]];
const VENTANILLA = [[-114, 110.5], [-111.5, 146], [-128, 147.5], [-158, 145], [-173, 130], [-184, 112.5]];
export const sfCostado = par(() => { // guardafango trasero con el hueco de la ventanilla y del farol
  const d = new Moto();
  const ab = arco(EJE.tras, RASGO, -14, 194 - 40, 18).map(([x, y]) => [x, y]);
  const forma = contorno([
    ...enCola([[-100, 152.5], [-108.5, 106], [-106, 82]]), ...enCola(arco(EJE.tras, RASGO + 0.5, 55, 176, 16)), ...enCola([[-174, 40]]),
    [96, 46], [84, 66], filo(66), filo(80), filo(94), filo(106), filo(118), filo(130), filo(142), filo(151.6), [qDe(cola, 58, 152.4), 152.4]], 1.4);
  forma.holes.push(huecoDe(enCola(VENTANILLA), 5), huecoDe(LAMPARA, 5));
  return d.lamina(F.pintura, forma, cola, { paso: 5, canto: 2, dentro: [-100, 70, 0] });
});
export const sfCostadoInterior = par(() => { // paso de rueda interior
  const d = new Moto();
  const r = RASGO + 3;
  const a = tira(24, (t) => { const g = (8 + 164 * t) * Math.PI / 180; return [EJE.tras + Math.cos(g) * r, EJE.y + Math.sin(g) * r, 84]; });
  d.entre(F.imprimado, a, a.map(([x, y]) => [x, y, 57]), 0);
  d.extr(F.imprimado, contorno([[EJE.tras + r, 46], ...arco(EJE.tras, r, 14, 166, 16), [EJE.tras - r, 46]], 2), 56.6, 57.4);
  return d.torno(F.imprimado, [[10, 0], [9, 10], [3, 12]], [EJE.tras - 6, 78, 58], 'y', 28);
});
export function sfPanelTrasero() { const d = new Moto(); d.caja(F.imprimado, [5, 24, 124], [-214, 55, 0]).caja(F.imprimado, [8, 3, 116], [-211, 67, 0]); lados((s) => d.piel(F.imprimado, tira(10, (t) => { const y = 66 + 86 * t, p = cola(qDe(cola, 58 - 9 * t, y), y); return [[p[0] + 4, y, s * p[2]], [p[0] + 10, y, s * (p[2] + 4)], [p[0] + 12, y, s * (p[2] - 1)]]; }))); return d; }
export function sfTecho() {
  const d = new Moto(), w = 59;
  const forma = contorno([[26, -52], [27, 0], [26, 52], [18, w], [-168, 57], [-176, 50], [-179, 0], [-176, -50], [-168, -57], [18, -w]], 5);
  d.lamina(F.pintura, forma, techo, { paso: 9, canto: 1.4, dentro: [-70, 100, 0] });
  lados((s) => d.tubo(F.hule, tira(12, (t) => { const p = techo(18 - 184 * t, 57); return [p[0], p[1] + 0.35, s * 57.6]; }), 0.7, 40, 6)); // canal del techo
  return d;
}
export const sfTravesanoTecho = (x) => new Moto().entre(F.imprimado, tira(12, (t) => { const p = techo(x - 3, -54 + 108 * t); p[1] -= 2.4; return p; }), tira(12, (t) => { const p = techo(x + 3, -54 + 108 * t); p[1] -= 2.4; return p; }), 0);
export function sfTravesano() { const d = new Moto(); d.piel(F.chasis, tira(10, (t) => { const z = -54 + 108 * t; const x = 209 - 10 * (Math.abs(z) / 54) ** 2.4; return [[x, 45, z], [x, 57, z], [x - 6, 57, z], [x - 6, 45, z]]; })); lados((s) => d.caja(F.chasis, [9, 9, 7], [196, 50, s * 50])); return d; }
export function sfAbsorbedor(tras) { const d = new Moto(); const f = tras ? cola : frente; return d.lamina(F.espuma, contorno([[-78, 47], [78, 47], [78, 58], [-78, 58]], 3), (q, y) => { const p = f(q, y); p[0] += tras ? 4.5 : -4.5; return p; }, { canto: 4, paso: 9, dentro: [0, 50, 0] }); }
export function sfTravesanoTras() { const d = new Moto(); return d.piel(F.chasis, tira(10, (t) => { const z = -56 + 112 * t, x = -220 + 7 * (Math.abs(z) / 56) ** 2.4; return [[x, 46, z], [x, 57, z], [x + 5, 57, z], [x + 5, 46, z]]; })); }

// ---------- Paneles exteriores ----------
export const sfGuardabarros = par(() => {
  const d = new Moto(), v = (x) => guardaV(x) - 0.4;
  const forma = contorno([[84, 27], [81, 60], [82, 90], [86, 102], [94, v(94)], [115, v(115)], [140, v(140)], [165, v(165)], [184, v(184) - 1], [184, 90], [180, 81], [177, 68], [175, 60],
    ...arco(EJE.del, RASGO + 0.5, 30, 176, 18), [90, 27]], 1.6);
  d.lamina(F.pintura, forma, guarda, { paso: 5, canto: 1.6, dentro: [130, 60, 0] });
  return d;
});
export function sfCofre() {
  const pts = [];
  for (const x of [97, 112, 130, 150, 170, 185]) pts.push([x, bordeCofre(x)]);
  const borde = (z) => { const y = 88, q = qDe(frente, z, y); return frente(q, y)[0] - 1.2; };
  for (const z of [62, 54, 40, 22, 0]) pts.push([borde(z) - (z > 55 ? 2 : 0), z]);
  const otro = pts.slice(0, -1).reverse().map(([x, z]) => [x, -z]);
  const forma = contorno([...pts, ...otro, [96, -60], [102, -35], [104.5, 0], [102, 35], [96, 60]], 1.5);
  const d = new Moto();
  d.lamina(F.pintura, forma, cofre, { paso: 6, canto: 1.4, dentro: [150, 50, 0] });
  return Object.assign(d, { cajas: [[150, 102, 0, 105, 4, 134]] });
}
export function sfAislanteCofre() { const d = new Moto(); return d.lamina(F.aislante, contorno([[112, -52], [180, -46], [186, 0], [180, 46], [112, 52], [116, 0]], 6), (x, z) => [x, cofreY(x, z) - 2.6, z], { canto: 0.8, paso: 12 }); }
export function sfDefensaDel() { // cubierta superior, del color de la carroceria
  const b = 104, pts = [[-b, 46], [-60, 45], [0, 45], [60, 45], [b, 46], [b - 1, 60], [101, 69.6], [82, 71.2], [60, 70.8], [48, 69.6], [0, 69.4], [-48, 69.6], [-60, 70.8], [-82, 71.2], [-101, 69.6], [-b + 1, 60]];
  const d = new Moto();
  d.lamina(F.pintura, contorno(pts, 2.4), frente, { paso: 6, canto: 2.4, dentro: [120, 50, 0] });
  return d.suave(F.pintura, [1.2, 11, 34], [221.3, 51.5, 0], 0.5).lamina(PLACA(), rect(30, 10, 0.6, 0, 51.5), (z, y) => [222.1, y, -z], { canto: 0.2, paso: 40, dentro: [120, 50, 0] });
}
const PLACA = () => impreso('sf-placa', 512, 171, (c, w, h) => {
  c.fillStyle = '#eef0ec'; c.fillRect(0, 0, w, h); c.strokeStyle = '#23395d'; c.lineWidth = 8; c.strokeRect(10, 10, w - 20, h - 20);
  texto(c, 'THINGS3D', w / 2, h * 0.56, 84, '#23395d', { peso: 800, alinear: 'center' });
}, { side: THREE.DoubleSide });
export function sfFaldonDel() { // parte baja con la toma de aire y los huecos de los antinieblas
  const b = 103, d = new Moto();
  const forma = contorno([[-b, 45.6], [-b - 1, 34], [-88, 25], [-50, 21.5], [0, 21], [50, 21.5], [88, 25], [b + 1, 34], [b, 45.6], [60, 44.6], [0, 44.6], [-60, 44.6]], 2.4);
  forma.holes.push(huecoDe([[-45, 28.5], [45, 28.5], [49, 40], [-49, 40]], 3), ...[-1, 1].map((s) => huecoDe(arco(s * 71, 7.4, 0, 340, 17, 35), 1)));
  return d.lamina(F.moldura, forma, frente, { paso: 6, canto: 3, dentro: [120, 40, 0], alza: 0.5 });
}
const MALLA = (n) => impreso(`sf-malla-${n}`, 512, 160, (c, w, h) => {
  c.fillStyle = '#0b0c0d'; c.fillRect(0, 0, w, h); c.strokeStyle = '#5b5f63'; c.lineWidth = 3.4;
  for (let x = -h; x < w + h; x += 17) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x + h * 0.7, h); c.moveTo(x, 0); c.lineTo(x - h * 0.7, h); c.stroke(); }
}, { metalness: 0.4, roughness: 0.5, side: THREE.DoubleSide });
export function sfTomaInferior() { const d = new Moto(); return d.lamina(MALLA(2), contorno([[-47, 27.5], [47, 27.5], [51, 41], [-51, 41]], 2), (q, y) => { const p = frente(q, y); p[0] -= 2.6; return p; }, { canto: 0, paso: 8, dentro: [120, 40, 0] }); }
const PARRILLA = [[-45, 70.4], [0, 69.8], [45, 70.4], [50, 78.8], [47, 85.4], [26, 87.2], [0, 87.8], [-26, 87.2], [-47, 85.4], [-50, 78.8]];
export function sfParrilla() { const s = contorno(PARRILLA, 3), d = new Moto(); s.holes.push(huecoDe([[-41.5, 73.4], [0, 72.8], [41.5, 73.4], [45.5, 78.8], [43, 82.8], [24, 84.4], [0, 85.0], [-24, 84.4], [-43, 82.8], [-45.5, 78.8]], 2.4)); return d.lamina(F.pintura, s, frente, { paso: 6, canto: 4, dentro: [120, 60, 0], alza: 0.6 }); }
export function sfMallaParrilla() { return new Moto().lamina(MALLA(1), contorno(PARRILLA.map(([q, y]) => [q * 0.97, 78.8 + (y - 78.8) * 0.94]), 3), (q, y) => { const p = frente(q, y); p[0] -= 2.6; return p; }, { canto: 0, paso: 7, dentro: [120, 60, 0] }); }
export function sfBarraParrilla() { return new Moto().lamina(F.cromo, contorno([[-44, 77.4], [44, 77.4], [44, 80.4], [-44, 80.4]], 1.2), frente, { paso: 5, canto: 2, dentro: [120, 60, 0], alza: -0.4 }); }
export function sfRefuerzoMalla(y) { return new Moto().lamina(F.plastico, contorno([[-42, y - 0.8], [42, y - 0.8], [42, y + 0.8], [-42, y + 0.8]], 0.5), frente, { paso: 6, canto: 1.4, dentro: [120, 60, 0], alza: -3.4 }); }
// Emblema: una H inclinada dentro de un ovalo.
export function sfEmblema(r) {
  const d = new Moto();
  d.en([0, 0, 0], [0, 90, 0], (q) => {
    const ov = (a, b) => { const s = new THREE.Shape(); s.absellipse(0, 0, a, b, 0, Math.PI * 2); return s; };
    const s = ov(r, r * 0.62); s.holes.push(new THREE.Path(ov(r * 0.87, r * 0.49).getPoints(30).reverse()));
    q.extr(F.cromo, s, 0, 0.5, 0.12, 30).extr(F.negroBrillante, ov(r * 0.88, r * 0.5), 0, 0.12, 0, 30);
    const k = r * 0.1;
    for (const m of [-1, 1]) q.extr(F.cromo, contorno([[m * 3.4 * k - k - 0.9 * k, -4.2 * k], [m * 3.4 * k + k - 0.9 * k, -4.2 * k], [m * 3.4 * k + k + 0.9 * k, 4.2 * k], [m * 3.4 * k - k + 0.9 * k, 4.2 * k]], 0.1), 0.1, 0.5, 0.08);
    q.extr(F.cromo, contorno([[-3.2 * k, -1.5 * k], [3.2 * k, -0.2 * k], [3.2 * k, 1.5 * k], [-3.2 * k, 0.2 * k]], 0.1), 0.1, 0.5, 0.08);
  });
  return d;
}

// ---------- Faros ----------
const FARO = [[46.4, 70.8], [50.4, 78.8], [47.6, 86.2], [50, 88.8], [70, 91.4], [88, 91.6], [104, 87.4], [106, 79.8], [101, 71.4], [78, 71.6], [62, 71.2]];
const escalado = (pts, k, [cx, cy]) => pts.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k]);
export const sfFaro = par(() => {
  const d = new Moto(), op = { paso: 5, dentro: [120, 60, 0] };
const borde = contorno(FARO, 3), atras = (q, y) => { const p = frente(q, y); return [p[0] - 13, y, p[2] * 0.93]; };
  const boca = borde.getPoints(6).map((p) => { const o = frente(p.x, p.y); return [o[0] - 0.8, o[1], o[2] - 0.6]; });
  d.lamina(F.negroBrillante, borde, atras, { ...op, canto: 0 }).piel(F.negroBrillante, [boca, borde.getPoints(6).map((p) => atras(p.x, p.y))], { tapas: false });
  // Reflectores: alta hacia adentro, baja al centro y direccional en la esquina
  for (const [q, y, r, m, k] of [[63, 80.6, 6.4, 'reflector', 14], [80, 81.4, 6.6, 'reflector', 30], [95, 80.8, 4.6, 'ambarLente', 48]]) {
    const p = frente(q, y);
    d.en([p[0] - 5.4, y, p[2] - 2.2], [0, -k, 0], (e) => {
      e.torno(F[m], [[0.8, -4.6], [r * 0.55, -3.6], [r * 0.85, -1.6], [r, 0.8]], [0, 0, 0], 'x', 36).aro(F.cromo, r, 0.35, [0.8, 0, 0], 'x', 40);
    });
  }
  return d;
});
export const sfMicaFaro = par(() => new Moto().lamina(F.lente, contorno(FARO, 3), frente, { paso: 5, canto: 1.6, dentro: [120, 60, 0], alza: 0.35 }));
export const sfAntiniebla = par(() => { const d = new Moto(), p = frente(71, 35); return d.en([p[0] - 5.6, 35, p[2] - 1.6], [0, -24, 0], (e) => e.torno(F.reflector, [[1, -5], [4.4, -3.4], [6, 0]], [0, 0, 0], 'x', 32).aro(F.cromo, 6.1, 0.45, [0, 0, 0], 'x', 40).tornoSuave(F.lente, [[0, 1.2], [3.6, 0.9], [6, 0]], [0, 0, 0], 'x', 32).cil(F.plastico, 2.2, 4, [-6, 0, 0], 'x', 20)); });
export const sfFarolTrasero = par(() => {
  const d = new Moto(), c = [90, 88];
  d.lamina(F.plastico, contorno(LAMPARA, 5), cola, { paso: 5, canto: 6, dentro: [-120, 70, 0], alza: -1.6 });
  d.lamina(F.rojoLente, contorno(escalado(LAMPARA, 0.97, c), 5), cola, { paso: 4, canto: 1.6, dentro: [-120, 70, 0], alza: 0.5 });
  for (const [q, y, r, m] of [[79, 95, 6, 'ambarLente'], [80, 80.5, 5.4, 'blancoLente'], [98, 87, 6.4, 'rojoLente']]) {
    const s = new THREE.Shape(arco(q, r, 0, 350, 35, y).map((p) => new THREE.Vector2(...p)));
    d.lamina(F[m], s, cola, { paso: 2.5, canto: 0.8, dentro: [-120, 70, 0], alza: 1 });
    const a = new THREE.Shape(arco(q, r + 0.6, 0, 350, 35, y).map((p) => new THREE.Vector2(...p))); a.holes.push(new THREE.Path(arco(q, r, 0, 350, 35, y).reverse().map((p) => new THREE.Vector2(...p))));
    d.lamina(F.cromo, a, cola, { paso: 3, canto: 0.6, dentro: [-120, 70, 0], alza: 1.15 });
  }
  return d;
});

// ---------- Vidrios ----------
export function sfParabrisas() {
  const w = parabrisasW, f = contorno([[-w(1), 1], [0, 0], [w(1), 1], [w(40), 40], [w(79), 79], [0, 81], [-w(79), 79], [-w(40), 40]], 4);
  return new Moto().lamina(F.vidrioA, f, parabrisas, { paso: 9, canto: 0.6, dentro: [0, 60, 0] });
}
export function sfMolduraParabrisas() { const w = (v) => parabrisasW(v) + 0.8, pts = [...tira(12, (t) => parabrisas(-w(82 * t), 82 * t)), ...tira(10, (t) => parabrisas(-59 + 118 * t, 82)), ...tira(12, (t) => parabrisas(w(82 - 82 * t), 82 - 82 * t))]; return new Moto().tubo(F.hule, pts, 0.7, 120, 6); }
export function sfToldilla() { // rejilla plastica al pie del parabrisas
  const d = new Moto(), a = tira(24, (t) => { const z = -72 + 144 * t; const p = parabrisas(z, 0); return [p[0] + 0.5, p[1] + 0.6, z]; });
  return d.entre(F.plastico, a, a.map(([x, y, z]) => [x + 9 - 2 * (z / 72) ** 2, y - 1.2 - 1.6 * (z / 72) ** 2, z]), 0.8).tubo(F.hule, a.map(([x, y, z]) => [x + 9.4 - 2 * (z / 72) ** 2, y - 0.8 - 1.6 * (z / 72) ** 2, z]), 0.6, 60, 6);
}
const VD = [[78.5, 106.4], [64, 119.5], [46, 135.8], [32, 146.2], [18, 149.8], [-15, 151], [-15, 105.8]];
const VT = [[-25, 105.8], [-25, 151], [-60, 151], [-99, 149.6], [-105.4, 109]];
export const sfVidrioPuerta = par((cual) => new Moto().lamina(F.vidrioA, contorno(cual ? VT : VD, 3), costado, { paso: 8, canto: 0.5, alza: -1.2, dentro: [0, 60, 0] }));
export const sfVentanilla = par(() => new Moto().lamina(F.vidrioOsc, contorno(enCola(VENTANILLA), 5), cola, { paso: 6, canto: 0.8, dentro: [-100, 70, 0], alza: 0.2 }).tubo(F.hule, [...contorno(enCola(VENTANILLA), 5).getPoints(4)].map((p) => cola(p.x, p.y)), 0.6, 110, 6));
const enPorton = (pts) => pts.map(([z, y]) => [qDe(cola, z || 0.001, y), y]);
const simetrico = (pts) => [...pts, ...[...pts].reverse().map(([z, y]) => [-z, y])];
const LUNETA = simetrico([[49, 109.5], [46, 130], [40, 149]]);
export function sfLuneta() { const d = new Moto(); d.lamina(F.vidrioOsc, contorno(enPorton(LUNETA), 5), cola, { paso: 8, canto: 0.8, dentro: [-100, 70, 0], alza: 0.5 });
  for (let i = 0; i < 9; i++) { const y = 114 + i * 3.8; d.tubo(F.naranja, tira(12, (t) => { const p = cola(-58 + 116 * t, y); p[0] -= 0.2; return p; }).filter((p) => Math.abs(p[2]) < 47 - (y - 109) * 0.17), 0.07, 24, 4); } return d; }

// ---------- Puertas ----------
const PD = [[83, 37], [80.5, 66], [81, 92], [84.5, 103], [66, 119.8], [46, 137.6], [32, 148.2], [17, 152.2], [-18.6, 153.6], [-19.6, 100], [-19, 37]];
const PT = [[-21.8, 37], [-21.6, 100], [-22, 153.6], [-60, 153.8], [-101.5, 152.2], [-109, 106], [-106.6, 84], ...arco(EJE.tras, RASGO + 1.6, 52, 6, 9)];
const BAJO = (cual) => (cual ? PT : PD);
export const sfPanelPuerta = par((cual) => {
  const d = new Moto(), s = contorno(BAJO(cual), 1.6);
  s.holes.push(huecoDe(cual ? VT : VD, 3));
  d.lamina(F.pintura, s, costado, { paso: 5, canto: 3.2, dentro: [0, 60, 0] });
  // Marco negro de la ventana y pilar central oscuro
  const borde = contorno(cual ? VT : VD, 3).getPoints(5).map((p) => costado(p.x, p.y));
  d.tubo(F.hule, [...borde, borde[0]], 0.75, 150, 6);
  const x0 = cual ? -25 : -19.2, x1 = cual ? -22 : -15;
  d.lamina(F.negroBrillante, contorno([[x0, 106.4], [x1, 106.4], [x1, 151], [x0, 151]], 0.4), costado, { paso: 8, canto: 0, alza: 0.12, dentro: [0, 60, 0] });
  // Plancha interior
  const inf = (cual ? [[-24, 40], [-24, 103], [-105, 103], [-103, 84], ...arco(EJE.tras, RASGO + 5, 52, 12, 6), [-86, 40]] : [[80, 40], [78, 92], [82, 102.5], [-17, 103], [-17, 40]]);
  const c = conHuecos(contorno(inf, 3), hueco(8.2, cual ? -52 : 58, 55), hueco(6, cual ? -68 : 8, 76), hueco(6, cual ? -46 : 34, 82));
  return d.lamina(F.imprimado, c, (x, y) => [x, y, ancho(x, y) - 7.5], { canto: 0, paso: 12, dentro: [0, 60, 0] });
});
export const sfEmpaquePuerta = par((cual) => { const c = contorno(BAJO(cual).map(([x, y]) => [x, y]), 4).getPoints(5).map((p) => { const q = costado(p.x, p.y); q[2] -= 5; return q; }); return new Moto().tubo(F.hule, [...c, c[0]], 0.8, 170, 6); });
export const sfVarillaVidrio = par((cual) => { const a = cual ? [-24, -106] : [80, -17]; return new Moto().tubo(F.hule, tira(10, (t) => { const x = a[0] + (a[1] - a[0]) * t, p = costado(x, 105.4 + (cual ? 1.6 * t : 0)); p[2] += 0.2; return p; }), 0.85, 30, 6); });
export const sfMolduraPuerta = par((cual) => { // revestimiento inferior acanalado
  const d = new Moto(), s = cual ? [[-22, 34.5], [-22, 57], [-93.5, 57], ...arco(EJE.tras, RASGO + 2.4, 25, 1, 5)] : [[81.4, 34.5], [80, 57], [-19, 57], [-19, 34.5]];
  d.lamina(F.moldura, contorno(s, 1.4), costado, { paso: 5, canto: 1.8, alza: 1.5, dentro: [0, 50, 0] });
  for (const y of [40, 51]) d.tubo(F.moldura, tira(10, (t) => { const p = costado((cual ? -25 : 77) - (cual ? 62 - (y > 45 ? 0 : 0) : 93) * t, y); p[2] += 1.5; return p; }), 0.7, 40, 6);
  return d;
});
export const sfMolduraGuarda = par(() => new Moto().lamina(F.moldura, contorno([[83.4, 26], [82.6, 57], [91.5, 57], ...arco(EJE.del, RASGO + 1.6, 152, 180, 5).map(([x, y]) => [x, y]), [89, 26]], 1), costado, { paso: 4, canto: 1.6, alza: 1.5, dentro: [100, 50, 0] }));
export const sfMolduraEstribo = par(() => { const d = new Moto(); return d.lamina(F.moldura, contorno([[87, 22.5], [-87, 22.5], [-88, 34], [88, 34]], 2), costado, { paso: 7, canto: 3, alza: 1.2, dentro: [0, 45, 0] }); });
export const sfManijaPuerta = par((cual) => { const x = cual ? -91 : -7, z = ancho(x, 91), d = new Moto(); d.suave(F.plastico, [15, 5.4, 1], [x, 91, z - 0.1], 0.5); return d.piel(F.pintura, tira(12, (t) => { const u = -8 + 16 * t, k = Math.sin(Math.PI * t); return Array.from({ length: 10 }, (_, i) => { const a = i / 10 * Math.PI * 2; return [x + u, 91.6 + Math.sin(a) * (1 + 0.5 * k), z + 0.4 + 2 * k ** 0.6 + Math.cos(a) * 0.6]; }); })); });
export const sfEspejo = par(() => {
  const d = new Moto(), c = [74, 111, 96];
  const an = (z, w, h, dx = 0) => Array.from({ length: 24 }, (_, i) => { const a = i / 24 * Math.PI * 2, f = (v) => Math.sign(v) * Math.abs(v) ** 0.72; return [c[0] + dx + f(Math.cos(a)) * w, c[1] + f(Math.sin(a)) * h, z]; });
  d.piel(F.pintura, [an(86.5, 3, 5.4), an(88, 4.6, 7.2), an(92, 5.6, 8.4), an(99, 5.7, 8.5), an(104.5, 5, 7.4), an(107, 3.4, 5)]);
  d.piel(F.plastico, tira(4, (t) => an(80 + 7.4 * t, 3.4 - 0.8 * t, 4.4 - 1.4 * t, 1).map(([x, y, z]) => [x, y - 2.5 + t, z])));
  return d;
});
export const sfLunaEspejo = par(() => { const d = new Moto(); return d.en([68.2, 111, 97], [0, 0, 0], (q) => q.en([0, 0, 0], [0, -90, 0], (e) => e.extr(F.plastico, rect(18.4, 14.4, 4), -0.2, 0.4, 0.1).extr(F.espejo, rect(17.2, 13.2, 3.6), 0.4, 0.55))); });

// ---------- Parte trasera ----------
const PORTON = simetrico([67, 78, 88, 97, 106, 118, 130, 142, 151.6].map((y) => [bordePorton(y), y]));
export function sfPorton() {
  const d = new Moto(), s = contorno(enPorton(PORTON), 3);
  s.holes.push(huecoDe(enPorton(simetrico([[50, 108.5], [47, 130], [41, 149.6]])), 5));
  d.lamina(F.pintura, s, cola, { paso: 5.5, canto: 3, dentro: [-100, 70, 0] });
  d.lamina(F.imprimado, contorno(enPorton(simetrico([[54, 70], [55, 104]])), 4), (q, y) => { const p = cola(q, y); p[0] += 7; return p; }, { canto: 0, paso: 14, dentro: [-100, 70, 0] });
  const pl = cola(0, 80)[0];
  return d.lamina(PLACA(), rect(30, 14, 0.6, 0, 80), (z, y) => [pl - 1.1, y, z], { canto: 0.3, paso: 40, dentro: [-100, 70, 0] });
}
export function sfMolduraPorton() { const x = cola(0, 90)[0]; return new Moto().suave(F.pintura, [4.6, 4.6, 64], [x - 1.4, 91, 0], 1.6).suave(F.plastico, [2.4, 1.6, 26], [x - 2, 88.6, 0], 0.5); }
export function sfManijaPorton() { const x = cola(0, 98)[0]; return new Moto().suave(F.plastico, [2, 5, 20], [x + 0.2, 98, 0], 0.8).suave(F.pintura, [1.8, 2.4, 17], [x - 1.6, 98.6, 0], 0.8).cil(F.cromo, 1, 0.8, [x - 0.8, 95.6, 12.4], 'x', 20); }
export function sfDefensaTras() {
  const b = 112, d = new Moto();
  const pts = [[-b, 46], [0, 45], [b, 46], [b + 1.6, 56], [100, 65.6], [70, 65.6], [58, 66], [0, 66], [-58, 66], [-70, 65.6], [-100, 65.6], [-b - 1.6, 56]];
  d.lamina(F.pintura, contorno(pts, 2.4), cola, { paso: 6, canto: 2.6, dentro: [-120, 50, 0] });
  return d.lamina(F.pintura, contorno([[-62, -227], [62, -227], [62, -213], [-62, -213]].map(([z, x]) => [z, x]), 3), (z, x) => [x + 9 * (Math.abs(z) / 74) ** 3, 66.2, z], { paso: 9, canto: 1, dentro: [-220, 30, 0] });
}
export function sfFaldonTras() { const b = 112, d = new Moto(); d.lamina(F.moldura, contorno([[-b, 45.6], [-b - 1, 36], [-94, 28], [-50, 25.5], [0, 25], [50, 25.5], [94, 28], [b + 1, 36], [b, 45.6], [0, 44.6]], 2.4), cola, { paso: 6, canto: 3, dentro: [-120, 40, 0], alza: 0.5 }); return d; }
export const sfReflectivo = par(() => new Moto().lamina(F.rojoLente, contorno([[60, 34.5], [82, 35], [82, 38.6], [60, 38.2]], 1), cola, { paso: 4, canto: 0.8, dentro: [-120, 40, 0], alza: 1.3 }));
export function sfTercerStop() { const p = cola(0, 151.5); return new Moto().suave(F.plastico, [3, 3.4, 30], [p[0] + 0.6, 152.4, 0], 0.8).suave(F.rojoLente, [1.4, 2, 27], [p[0] - 1, 152.2, 0], 0.5); }
export const sfRielTecho = par(() => { // barra longitudinal con sus patas
  const d = new Moto();
  d.tubo(F.negroBrillante, tira(14, (t) => { const x = 6 - 166 * t, p = techo(x, 53.5); return [x, p[1] + 5.4 * Math.min(1, Math.sin(Math.PI * t) * 5), 53.5]; }), 1.35, 70, 10);
  for (const x of [2, -78, -154]) d.suave(F.plastico, [13, 5, 3.4], [x, techo(x, 53.5)[1] + 2, 53.5], 1.2);
  return d;
});
export function sfTravesanoPortaequipaje(x) { return new Moto().tubo(F.negroBrillante, tira(10, (t) => { const z = -52 + 104 * t; return [x, techo(x, 53)[1] + 6.4 + 1.4 * Math.sin(Math.PI * t), z]; }), 1.2, 40, 10); }
export const sfSalpicadera = par((tras) => { // guardapolvo plastico dentro del arco de la rueda
  const c = tras ? EJE.tras : EJE.del, d = new Moto(), r = RASGO + 1;
  const a = tira(26, (t) => { const g = (-4 + (tras ? 178 : 204) * t) * Math.PI / 180; return [c + Math.cos(g) * r, EJE.y + Math.sin(g) * r, tras ? 84 : 83]; });
  return d.entre(F.plastico, a, a.map(([x, y]) => [x, y, tras ? 60 : 61]), 0);
});
export const sfGuardafango = par((x) => new Moto().en([x, 16, 79], [0, 90, 0], (d) => d.extr(F.hule, contorno([[-10, 0], [10, 0], [9.4, 18], [-9.4, 18]], 2), -0.3, 0.3)));
export const sfTapaCombustible = par(() => { const s = new THREE.Shape(arco(-152, 8.2, 0, 350, 35, 92).map((p) => new THREE.Vector2(...p))); return new Moto().lamina(F.pintura, s, costado, { paso: 3, canto: 1, alza: 0.35, dentro: [-130, 70, 0] }); });
export const sfEmblemaTexto = (clave, dato, ancho, alto, tono = '#d9dde0') => new Moto().lamina(impreso(`sf-${clave}`, 512, Math.round(512 * alto / ancho), (c, w, h) => texto(c, dato, w / 2, h * 0.55, h * 0.8, tono, { peso: 800, alinear: 'center' }), { transparent: true, metalness: 0.2, roughness: 0.3, side: THREE.DoubleSide }), rect(ancho, alto, 0.1), (z, y) => [0, y, -z], { canto: 0, paso: 50, dentro: [40, 0, 0] });
export const sfLimpiador = par((atras) => {
  const d = new Moto();
  if (atras) { const p = cola(0, 106), q = cola(26, 112); return d.cil(F.plastico, 1.6, 3, [p[0] - 1, 106, 0], 'x', 20).tubo(F.negroMate, [[p[0] - 2, 106, 0], [p[0] - 2.6, 108.5, 10], [q[0] - 2.6, 111, 20]], 0.6, 20, 8).tubo(F.hule, tira(8, (t) => { const u = cola(6 + 34 * t, 110 + 2 * t); return [u[0] - 1.4, u[1], u[2]]; }), 0.5, 24, 6); }
  return d;
});
export function sfPlumilla(z0) { // brazo y hule sobre el parabrisas
  const d = new Moto(), e = (z, v, h) => { const p = parabrisas(z, v); return [p[0] + h * 0.6, p[1] + h * 0.8, p[2]]; };
  d.cil(F.plastico, 1.5, 3, e(z0, -3, 1.4), 'y', 20).tubo(F.negroMate, [e(z0, -3, 3), e(z0 + 8, 3, 3.4), e(z0 + 26, 12, 2.6)], 0.65, 24, 8);
  return d.tubo(F.hule, tira(10, (t) => e(z0 + 1 + 50 * t, 7 + 9 * t, 1.1)), 0.55, 40, 6).tubo(F.negroMate, tira(8, (t) => e(z0 + 8 + 36 * t, 8.3 + 6.4 * t, 2)), 0.35, 30, 6);
}
export const sfBisagra = par((x, y, z, vertical) => { const d = new Moto(); return vertical ? d.suave(F.chasis, [5, 5, 1], [x + 1.6, y, z], 0.3).suave(F.chasis, [4, 5, 1], [x - 2.6, y, z + 0.8], 0.3).cil(F.galvanizado, 0.8, 6, [x - 0.6, y, z + 0.8], 'y', 16) : d.suave(F.chasis, [11, 1, 3], [x, y, z], 0.4).suave(F.chasis, [1.6, 5, 3], [x - 5, y - 2.4, z], 0.4).cil(F.galvanizado, 0.7, 4, [x - 5, y, z], 'z', 14); });
export function sfAmortiguadorGas(a, b) { const d = new Moto(), m = mezcla(a, b, 0.58); return d.tubo(F.negroBrillante, [a, mezcla(a, m, 0.5), m], 1, 8, 14).tubo(F.aceroPulido, [m, mezcla(m, b, 0.5), b], 0.45, 8, 12).geo(F.plastico, new THREE.SphereGeometry(1.2, 14, 10), a).geo(F.plastico, new THREE.SphereGeometry(1.2, 14, 10), b); }
export function sfCaballetes() { // torres que sostienen el vehiculo mientras no tiene ruedas
  const d = new Moto();
  for (const x of [84, -88]) lados((s) => { const p = (y, w) => [[x + w, y, s * 44 + w], [x - w, y, s * 44 + w], [x - w, y, s * 44 - w], [x + w, y, s * 44 - w]]; d.piel(F.amarillo, [p(0, 11), p(16, 4)]).cil(F.acero, 1.8, 14, [x, 19, s * 44], 'y', 18).suave(F.acero, [10, 1.6, 5], [x, 25.4, s * 44], 0.4); });
  return d;
}
