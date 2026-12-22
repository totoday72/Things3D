// Controlador (driver) de la bombilla: tarjeta vertical con sus componentes.
import * as THREE from 'three';
import { conHuecos, contorno, hueco } from './../moto/forma.js';
import { impreso, texto } from './../taller.js';
import { F, Foco, P, TARJETA } from './medidas.js';

const { z0, z1, abajo, arriba } = TARJETA;
const BORDE = [[-0.85, abajo], [0.85, abajo], [0.85, 3.2], [1.1, 3.6], [1.1, arriba], [-1.1, arriba], [-1.1, 3.6], [-0.85, 3.2]];

// Todos los agujeros de las piezas con patas.
const AGUJEROS = [[-0.35, 1.62], [0.35, 1.62], [-0.18, 3.02], [0.18, 3.02], [-0.66, 3.16], [-0.66, 3.66], [-0.12, 3.4], [0.62, 3.4],
  [-0.72, 4.02], [-0.42, 4.02], [0.55, 4.0], [0.83, 4.0], [-0.42, 4.5], [0.42, 4.5], [-0.42, 5.3], [0.42, 5.3], [-0.35, 5.52], [0.35, 5.52]];

// Pistas de la cara de atras y letras de la de adelante, en coordenadas de la tarjeta.
const PX = 420;
const cara = (clave, pintar) => impreso(clave, 2.2 * PX, (arriba - abajo) * PX, (c) => {
  c.setTransform(PX, 0, 0, -PX, 1.1 * PX, arriba * PX); // de centimetros a pixeles
  c.lineCap = c.lineJoin = 'round';
  pintar(c);
}, { transparent: true, depthWrite: false, roughness: 0.4 });

const PISTAS = [ // ancho y recorrido
  [0.2, [-0.35, 1.62], [-0.35, 2.3], [-0.6, 2.7], [-0.66, 3.16]],                       // fase
  [0.16, [-0.6, 2.7], [-0.27, 2.74]],
  [0.2, [0.35, 1.62], [0.4, 2.2], [0.27, 2.74]],                                        // neutro
  [0.12, [0.4, 2.2], [0.75, 2.6], [0.75, 3.1], [0.3, 3.62], [-0.66, 3.66]],
  [0.2, [-0.27, 3.06], [-0.18, 3.02]], [0.2, [0.27, 3.06], [0.18, 3.02]],
  [0.16, [-0.18, 3.02], [-0.12, 3.4], [-0.72, 4.02]],                                   // positivo rectificado
  [0.16, [-0.42, 4.02], [-0.9, 4.3], [-0.9, 5.52], [-0.35, 5.52]],
  [0.2, [0.18, 3.02], [0.62, 3.4], [0.83, 4.0], [0.9, 4.3], [0.62, 4.32]],              // referencia
  [0.14, [-0.42, 4.5], [-0.1, 4.62], [0.4, 4.72], [0.8, 5.0]],                          // conmutacion
  [0.14, [0.42, 5.3], [0.35, 5.52], [-0.4, 5.2]],                                       // negativo de los LED
  [0.12, [-0.1, 4.05], [-0.38, 4.15], [-0.38, 4.42]],
];
const pistas = () => cara('foco-pistas', (c) => {
  c.strokeStyle = '#4f9d6b';
  for (const [w, ...pts] of PISTAS) {
    c.lineWidth = w; c.beginPath();
    pts.forEach(([x, y]) => c.lineTo(-x, y)); // se mira desde atras
    c.stroke();
  }
});
const letras = () => cara('foco-letras', (c) => {
  c.strokeStyle = '#f1f5f0'; c.lineWidth = 0.018;
  c.strokeRect(-0.52, 1.72, 1.04, 1.26);
  c.beginPath(); c.arc(-0.57, 4.02, 0.33, 0, 7); c.stroke();
  c.beginPath(); c.arc(0.69, 4.0, 0.34, 0, 7); c.stroke();
  c.strokeRect(-0.62, 4.36, 1.24, 1.06);
  const t = (s, x, y, k = 0.15) => { c.save(); c.translate(x, y); c.scale(0.01, -0.01); texto(c, s, 0, 0, k * 100, '#f1f5f0', { alinear: 'center' }); c.restore(); };
  t('L', -0.6, 1.62); t('N', 0.6, 1.62); t('C1', 0.7, 2.4); t('RV1', -0.86, 3.72, 0.12); t('CX1', 0.68, 3.04, 0.12);
  t('L2', -0.96, 4.35, 0.12); t('C3', 1.0, 4.4, 0.12); t('L1', 0.85, 4.9); t('LED+', -0.75, 5.53, 0.13); t('LED-', 0.75, 5.53, 0.13);
});

export function focoTarjeta() {
  const d = new Foco();
  const forma = (r) => conHuecos(contorno(BORDE, 0.06), ...AGUJEROS.map(([x, y]) => hueco(r, x, y)));
  d.extr(F.fr4Canto, forma(0.04), z0 + 0.01, z1 - 0.01);
  d.extr(F.fr4, forma(0.04), z0, z0 + 0.01).extr(F.fr4, forma(0.04), z1 - 0.01, z1);
  for (const [x, y] of AGUJEROS) {
    for (const z of [z0 - 0.002, z1 + 0.002]) d.geo(F.cobre, new THREE.RingGeometry(0.04, 0.085, 20), [x, y, z], [0, z < -0.3 ? 180 : 0, 0]);
  }
  const alto = arriba - abajo, y = (arriba + abajo) / 2;
  d.lamina(pistas(), 2.2, alto, [0, y, z0 - 0.004], '-z').lamina(letras(), 2.2, alto, [0, y, z1 + 0.004], '+z');
  return d;
}

// ---------- Entrada de corriente ----------
export function focoFusible() { // resistencia fusible en serie con la fase
  const d = new Foco();
  const x = -0.35, y = 1.02;
  d.torno(F.ceramica, [[0, -0.32], [0.12, -0.3], [0.13, -0.2], [0.11, -0.15], [0.11, 0.15], [0.13, 0.2], [0.12, 0.3], [0, 0.32]], [x, y, -0.1], 'y', 28);
  for (const [k, m] of [[-0.2, P.laton], [-0.09, P.negro], [0.02, P.negro], [0.12, P.oro]]) d.cil(m, k === -0.2 ? 0.132 : 0.114, 0.05, [x, y + k, -0.1], 'y', 28);
  d.tubo(F.estano, [[x, y + 0.3, -0.1], [x, 1.45, -0.1], [x, 1.6, -0.12], [x, 1.62, -0.2], [x, 1.62, -0.45]], 0.03, 30, 10);
  d.cil(F.estano, 0.035, 0.06, [x, 1.62, z0 - 0.03], 'z', 14, 0.075);
  d.tubo(F.estano, [[x, y - 0.3, -0.1], [x + 0.05, 0.6, -0.08], [0, 0.45, 0], [0, 0.25, 0], [0, 0.0, 0]], 0.03, 30, 10);
  return d;
}

export function focoTermorretractil() {
  const d = new Foco();
  d.tornoSuave(F.termo, [[0.06, -0.42], [0.09, -0.36], [0.155, -0.28], [0.155, 0.28], [0.09, 0.36], [0.06, 0.42]], [-0.35, 1.02, -0.1], 'y', 32);
  return d;
}

export function focoCableNeutro() {
  const d = new Foco();
  d.tubo(F.estano, [[0.35, 1.62, -0.46], [0.35, 1.62, -0.2], [0.35, 1.58, -0.12], [0.36, 1.45, -0.1]], 0.028, 24, 10);
  d.cil(F.estano, 0.035, 0.06, [0.35, 1.62, z0 - 0.03], 'z', 14, 0.075);
  d.tubo(P.azul, [[0.36, 1.48, -0.1], [0.4, 1.1, -0.05], [0.7, 0.82, 0], [1.0, 0.8, 0], [1.13, 0.88, 0]], 0.055, 40, 12);
  // La punta pelada queda prensada entre el cuello y la rosca.
  d.tubo(F.estano, [[1.12, 0.87, 0], [1.19, 0.98, 0], [1.195, 1.3, 0], [1.195, 1.7, 0]], 0.022, 24, 8);
  return d;
}

export function focoVaristor() {
  const d = new Foco();
  const p = [-0.66, 3.41, 0.27];
  d.tornoSuave(F.epoxiAzul, [[0, -0.15], [0.26, -0.15], [0.33, -0.12], [0.36, 0], [0.33, 0.12], [0.26, 0.15], [0, 0.15]], p, 'x', 40);
  d.lamina(impreso('foco-varistor', 200, 120, (c, w) => { texto(c, '7D471K', w / 2, 42, 44, '#e9f0f6', { alinear: 'center' }); texto(c, 'TVR', w / 2, 86, 32, '#e9f0f6', { alinear: 'center' }); }, { transparent: true, depthWrite: false }), 0.48, 0.29, [p[0] - 0.153, p[1], p[2]], '-x');
  return d.patas([[-0.66, 3.16], [-0.66, 3.66]], 0.05);
}

export function focoPuente() {
  const d = new Foco();
  const y = 2.9;
  d.suave(P.chip, [0.47, 0.38, 0.22], [0, y, z0 - 0.13], 0.03);
  for (const x of [-0.127, 0.127]) for (const s of [-1, 1]) {
    d.caja(F.estano, [0.07, 0.09, 0.02], [x, y + s * 0.23, z0 - 0.09]).caja(F.estano, [0.07, 0.02, 0.09], [x, y + s * 0.27, z0 - 0.05]);
    d.caja(F.estano, [0.09, 0.1, 0.025], [x, y + s * 0.31, z0 - 0.014]);
  }
  d.lamina(impreso('foco-puente', 240, 190, (c, w) => {
    texto(c, 'ABS10', w / 2, 95, 54, '#c9ced2', { alinear: 'center' });
    texto(c, '~', 40, 155, 50, '#c9ced2', { alinear: 'center' }); texto(c, '~', w - 40, 155, 50, '#c9ced2', { alinear: 'center' });
    texto(c, '−', 40, 32, 46, '#c9ced2', { alinear: 'center' }); texto(c, '+', w - 40, 32, 46, '#c9ced2', { alinear: 'center' });
  }, { transparent: true, depthWrite: false }), 0.45, 0.36, [0, y, z0 - 0.243], '-z');
  return d;
}

// Condensador de pelicula del filtro.
export function focoPelicula() {
  const d = new Foco();
  d.suave(F.pelicula, [0.92, 0.42, 0.74], [0.25, 3.4, 0.2], 0.12);
  d.lamina(impreso('foco-pelicula', 300, 150, (c, w) => { texto(c, 'CBB 104J', w / 2, 52, 50, '#f3e6dc', { alinear: 'center' }); texto(c, '400V', w / 2, 108, 46, '#f3e6dc', { alinear: 'center' }); }, { transparent: true, depthWrite: false }), 0.66, 0.33, [0.25, 3.4, 0.573], '+z');
  return d.patas([[-0.12, 3.4], [0.62, 3.4]], -0.1);
}

// Condensador electrolitico, con el eje a lo largo de z local.
function electrolitico(r, alto, funda, clave, lineas) {
  const d = new Foco();
  d.tornoSuave(funda, [[r * 0.8, 0], [r * 0.97, 0.02], [r, 0.07], [r * 0.95, 0.12], [r, 0.17], [r, alto - 0.05], [r * 0.96, alto - 0.01], [r * 0.86, alto]], [0, 0, 0], 'z', 48);
  d.cil(P.hule, r * 0.82, 0.03, [0, 0, 0.015], 'z', 32);
  d.cil(F.tapaCap, r * 0.88, 0.02, [0, 0, alto - 0.012], 'z', 40);
  for (const g of [0, 90]) d.caja(P.gris, [r * 1.2, 0.02, 0.006], [0, 0, alto], [0, 0, g]); // ranuras de alivio
  // Franja del polo negativo y valores.
  const media = impreso(clave, 512, 512, (c, w, h) => {
    c.fillStyle = '#c3cad0'; c.fillRect(0, 0, 104, h);
    for (let i = 0; i < 4; i++) { c.fillStyle = '#28303a'; c.fillRect(42, 50 + i * 120, 20, 60); }
    c.save(); c.translate(300, h / 2); c.rotate(-Math.PI / 2);
    lineas.forEach((t, i) => texto(c, t, 0, (i - (lineas.length - 1) / 2) * 96, 74, '#dfe5ea', { alinear: 'center' }));
    c.restore();
  }, { transparent: true, depthWrite: false, roughness: 0.4 });
  d.geo(media, new THREE.CylinderGeometry(r + 0.003, r + 0.003, alto - 0.3, 40, 1, true, -Math.PI * 0.1, Math.PI * 1.1).rotateX(Math.PI / 2), [0, 0, alto / 2 + 0.05], [0, 0, 180]);
  return d;
}

export function focoCondensadorEntrada() { // acostado sobre la tarjeta, dentro del cuello
  const d = new Foco();
  d.en([0, 2.98, 0.29], [90, 0, 0], (e) => e.unir(electrolitico(0.5, 1.28, F.fundaCap, 'foco-c1', ['8.2 µF', '400 V', '105 °C']), new THREE.Matrix4()));
  for (const x of [-0.18, 0.18]) {
    d.tubo(F.estano, [[x, 2.97, 0.29], [x, 3.05, 0.22], [x, 3.05, 0.0], [x, 3.02, -0.2], [x, 3.02, -0.46]], 0.03, 24, 10);
    d.cil(F.estano, 0.035, 0.06, [x, 3.02, z0 - 0.03], 'z', 14, 0.075);
  }
  return d;
}

export function focoCondensadorSalida() {
  const d = new Foco();
  d.en([0.69, 4.0, z1 + 0.02], [0, 0, 0], (e) => e.unir(electrolitico(0.315, 0.92, F.fundaCap2, 'foco-c3', ['4.7 µF', '100 V']), new THREE.Matrix4()));
  return d.patas([[0.55, 4.0], [0.83, 4.0]], z1 + 0.03, 0.025);
}

export function focoFiltro() { // inductor de tambor con alambre a la vista
  const d = new Foco();
  const p = [-0.57, 4.02], z = z1 + 0.02;
  d.cil(F.ferrita, 0.31, 0.1, [...p, z + 0.05], 'z', 36).cil(F.ferrita, 0.31, 0.1, [...p, z + 0.67], 'z', 36);
  d.cil(F.ferrita, 0.16, 0.6, [...p, z + 0.36], 'z', 24);
  for (let i = 0; i < 12; i++) d.aro(F.esmalte, 0.255, 0.024, [...p, z + 0.125 + i * 0.043], 'z', 36);
  d.cil(F.esmalte, 0.25, 0.5, [...p, z + 0.36], 'z', 32);
  d.lamina(impreso('foco-l2', 128, 128, (c, w) => texto(c, '821', w / 2, 66, 56, '#e8eaec', { alinear: 'center' }), { transparent: true, depthWrite: false }), 0.4, 0.4, [...p, z + 0.723], '+z');
  return d.patas([[-0.72, 4.02], [-0.42, 4.02]], z + 0.06);
}

// ---------- Bobina principal, desarmable ----------
const L = [0, 4.9];
export function focoCarrete() {
  const d = new Foco();
  const z = z1 + 0.02;
  d.suave(F.carrete, [1.06, 1.0, 0.12], [...L, z + 0.06], 0.03);
  d.suave(F.carrete, [0.86, 0.82, 0.05], [...L, z + 0.72], 0.02);
  // Nucleo hueco del carrete, por donde entra la ferrita.
  for (const s of [-1, 1]) d.caja(F.carrete, [0.04, 0.4, 0.62], [s * 0.2, L[1], z + 0.4]).caja(F.carrete, [0.4, 0.04, 0.62], [0, L[1] + s * 0.18, z + 0.4]);
  return d.patas([[-0.42, 4.5], [0.42, 4.5], [-0.42, 5.3], [0.42, 5.3]], z + 0.1, 0.032);
}
const aroRect = (w, h, w2, h2) => conHuecos(contorno([[-w, -h], [w, -h], [w, h], [-w, h]], 0.12),
  new THREE.Path(contorno([[-w2, -h2], [w2, -h2], [w2, h2], [-w2, h2]], 0.05).getPoints().reverse()));
export function focoDevanado() {
  const d = new Foco();
  const z = z1 + 0.02;
  d.en([...L, 0], [0, 0, 0], (e) => {
    for (let i = 0; i < 13; i++) e.extr(F.esmalte, aroRect(0.35, 0.345, 0.225, 0.205), z + 0.13 + i * 0.043, z + 0.17 + i * 0.043, 0.018, 6);
  });
  // Puntas enrolladas en los terminales.
  for (const s of [-1, 1]) {
    d.tubo(F.esmalte, [[s * 0.3, L[1] - 0.3, z + 0.16], [s * 0.4, 4.52, z + 0.16], [s * 0.42, 4.5, z + 0.14]], 0.018, 16, 8);
  }
  return d;
}
export function focoCintaBobina() {
  const d = new Foco();
  const z = z1 + 0.02;
  return d.en([...L, 0], [0, 0, 0], (e) => e.extr(F.cinta, aroRect(0.37, 0.365, 0.353, 0.348), z + 0.13, z + 0.69, 0, 8));
}
// Mitad en E: dos se enfrentan y cierran el camino del campo magnetico.
export function focoNucleo(lado) {
  const d = new Foco();
  const z = z1 + 0.43; // plano donde se juntan
  const e = (x, w, h) => d.suave(F.ferrita, [w, h, 0.37], [x, L[1], z + lado * 0.187], 0.02);
  e(0, 0.34, 0.3); e(-0.47, 0.14, 0.32); e(0.47, 0.14, 0.32);
  d.suave(F.ferrita, [1.08, 0.32, 0.16], [0, L[1], z + lado * 0.45], 0.02);
  return d;
}
export function focoCintaNucleo() {
  const d = new Foco();
  const z = z1 + 0.43;
  return d.en([0, L[1], z], [-90, 0, 0], (e) => e.extr(F.cinta, aroRect(0.56, 0.55, 0.545, 0.534), -0.1, 0.1, 0, 8));
}

// ---------- Montaje superficial, en la cara de atras ----------
const chipSmd = (x, y, [w, h, alto], material, marca) => {
  const d = new Foco();
  d.suave(material, [w * 0.72, h, alto], [x, y, z0 - alto / 2 - 0.01], 0.01);
  for (const s of [-1, 1]) {
    d.suave(F.estano, [w * 0.16, h * 1.02, alto * 1.04], [x + s * w * 0.42, y, z0 - alto / 2 - 0.01], 0.01);
    d.caja(F.estano, [w * 0.24, h * 1.15, 0.02], [x + s * w * 0.5, y, z0 - 0.011]);
  }
  if (marca) d.lamina(impreso(`foco-smd-${marca}`, 160, 80, (c, a, b) => texto(c, marca, a / 2, b / 2, 54, '#f0f2f3', { alinear: 'center' }), { transparent: true, depthWrite: false }), w * 0.62, w * 0.31, [x, y, z0 - alto - 0.013], '-z');
  return d;
};
export const focoResistencia = (x, y, tam, marca) => chipSmd(x, y, tam === 1206 ? [0.32, 0.16, 0.06] : [0.2, 0.125, 0.055], P.negro, marca);
export const focoCeramico = (x, y) => chipSmd(x, y, [0.2, 0.125, 0.1], F.condensador);

export function focoIntegrado() {
  const d = new Foco();
  const [x, y] = [0.08, 4.3], z = z0 - 0.02;
  d.suave(P.chip, [0.49, 0.39, 0.14], [x, y, z - 0.08], 0.02);
  for (let i = 0; i < 4; i++) for (const s of [-1, 1]) {
    const px = x + (i - 1.5) * 0.127;
    d.caja(F.estano, [0.042, 0.06, 0.02], [px, y + s * 0.22, z - 0.07]);
    d.caja(F.estano, [0.042, 0.02, 0.08], [px, y + s * 0.25, z - 0.035]);
    d.caja(F.estano, [0.05, 0.09, 0.02], [px, y + s * 0.29, z + 0.008]);
  }
  d.cil(P.gris, 0.022, 0.004, [x + 0.19, y - 0.14, z - 0.151], 'z', 16);
  d.lamina(impreso('foco-u1', 300, 220, (c, w) => { texto(c, 'BP2832A', w / 2, 84, 56, '#cfd4d8', { alinear: 'center' }); texto(c, 'SOP-8', w / 2, 150, 36, '#9aa1a7', { alinear: 'center' }); }, { transparent: true, depthWrite: false }), 0.46, 0.34, [x, y, z - 0.153], '-z');
  return d;
}

export function focoDiodo() {
  const d = new Foco();
  const [x, y] = [0.72, 4.98];
  d.suave(P.chip, [0.43, 0.26, 0.2], [x, y, z0 - 0.12], 0.025);
  d.caja(P.blanco, [0.05, 0.255, 0.004], [x + 0.14, y, z0 - 0.221]);
  for (const s of [-1, 1]) d.caja(F.estano, [0.03, 0.14, 0.1], [x + s * 0.225, y, z0 - 0.06]).caja(F.estano, [0.12, 0.15, 0.02], [x + s * 0.22, y, z0 - 0.011]);
  d.lamina(impreso('foco-d1', 160, 80, (c, w, h) => texto(c, 'ES1J', w / 2, h / 2, 50, '#d5dade', { alinear: 'center' }), { transparent: true, depthWrite: false }), 0.26, 0.13, [x - 0.03, y, z0 - 0.223], '-z');
  return d;
}

export function focoPoste(x) { // sube por el centro de la copa hasta la placa de LEDs
  const d = new Foco();
  d.suave(P.negro, [0.22, 0.14, 0.12], [x, 5.56, z1 + 0.06], 0.02);
  d.caja(P.laton, [0.07, 0.9, 0.07], [x, 5.97, z1 + 0.05]);
  d.geo(P.laton, new THREE.ConeGeometry(0.05, 0.08, 4).rotateY(Math.PI / 4), [x, 6.46, z1 + 0.05]);
  return d.patas([[x, 5.52]], z1 + 0.05);
}
