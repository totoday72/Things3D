// Piezas que van dentro del case. Cada funcion dibuja una pieza acostada, centrada en
// su caja (dim en case.py) y en centimetros.
import * as THREE from 'three';
import { Dibujo, M, azar, codigoBarras, impreso, rejilla, texto } from './taller.js';

// ---------- Case ----------
export function chasis() {
  const d = new Dibujo();
  const p = M.pintura;
  // Piso, techo, pared del fondo y pared trasera con sus aberturas. y va de -24 a 24.
  d.caja(p, [45, 0.4, 20.8], [-0.5, -22.2, 0]);
  d.caja(p, [45, 0.4, 20.8], [-0.5, 23.7, 0]);
  d.caja(p, [45, 46, 0.3], [-0.5, 0.75, -10.4]);
  d.lamina(rejilla('techo', 1024, 420, '#abb0b4', '#26292c', 18), 30, 12.5, [-3, 23.92, 0], '+y');
  d.lamina(rejilla('techo', 1024, 420, '#abb0b4', '#26292c', 18), 30, 12.5, [-3, 23.48, 0], '-y');
  for (const x of [-18, 17]) for (const z of [-7.5, 7.5]) {
    d.suave(M.negro, [5, 1.4, 3], [x, -23.2, z], 0.3);
    d.suave(M.gris, [4.4, 0.25, 2.6], [x, -23.88, z], 0.1);
  }
  const atras = (y0, y1, z0, z1) => d.caja(p, [0.3, y1 - y0, z1 - z0], [-22.85, (y0 + y1) / 2, (z0 + z1) / 2]);
  atras(-13, -10.5, -10.4, 10.4);              // entre fuente y ranuras
  atras(-22, -13, -10.4, -7.7); atras(-22, -13, 7.7, 10.4);
  atras(-10.5, 6.5, -10.4, -7.3); atras(-10.5, 6.5, 5.6, 10.4);
  atras(4.6, 7.6, -7.3, -2.2); atras(4.6, 6.5, -2.2, 5.6);
  atras(6.5, 23.5, -10.4, -7.3); atras(21.6, 23.5, -7.3, 10.4); atras(6.5, 21.6, 9.8, 10.4);
  atras(6.5, 21.6, -2.6, -2.2); atras(6.5, 8.9, -2.2, 9.8); atras(21.2, 21.6, -2.2, 9.8);
  // Tapas de ranuras PCI; las dos que ocupa la tarjeta de video quedan abiertas.
  for (let i = 0; i < 8; i++) {
    const y = 3.93 - i * 2.03;
    if (i !== 1 && i !== 2) {
      d.caja(M.acero, [0.14, 1.7, 12.6], [-22.8, y, -0.9]);
      for (let k = 0; k < 6; k++) d.caja(M.negroMate, [0.18, 0.35, 1.3], [-22.81, y, -5.5 + k * 1.9]);
    }
    d.caja(p, [0.3, 0.28, 12.9], [-22.85, y - 1.0, -0.85]);
    d.tornillo([-22.6, y, 5.9], 'x', 0.28);
  }
  // Rejilla del ventilador trasero
  for (const r of [1.6, 2.9, 4.2, 5.5]) d.aro(M.acero, r, 0.1, [-22.9, 15, 3.7], 'x');
  for (const g of [0, 45, 90, 135]) d.caja(M.acero, [0.14, 11.6, 0.2], [-22.95, 15, 3.7], [g, 0, 0]);

  // Bandeja donde se atornilla la tarjeta madre, con sus separadores de laton
  d.caja(M.aluminio, [27, 32.4, 0.2], [-9.4, 6, -8.1]);
  for (const x of [-21.4, -10.4, 1]) for (const y of [-7.8, 7, 21.4]) d.cil(M.oro, 0.3, 0.6, [x, y, -7.75], 'z', 6);
  for (const x of [4.6]) for (const y of [-6, 4, 14]) d.suave(M.negro, [0.5, 5, 1.2], [x - 0.4, y, -7.9], 0.2);

  // Postes del lado abierto
  for (const y of [-21.8, 23.2]) d.caja(p, [44.4, 0.7, 0.35], [-0.4, y, 10.15]);
  d.caja(p, [0.8, 45.6, 0.35], [-22.5, 0.7, 10.15]);
  d.caja(p, [0.8, 45.6, 0.35], [21.4, 0.7, 10.15]);

  // Bahias de 5.25": pared del fondo y rieles
  d.caja(M.aluminio, [16, 10.6, 0.2], [13.6, 16.8, -7.6]);
  for (const y of [12.05, 16.65, 21.35]) for (const z of [-7.2, 7.5]) {
    d.caja(M.aluminio, [16, 0.18, 0.9], [13.6, y, z]);
  }
  d.caja(M.aluminio, [0.5, 11, 0.2], [21, 16.8, 7.9]);
  // Bahia de 3.5"
  d.caja(M.aluminio, [16.4, 0.25, 12], [13.4, -0.2, 0]);
  d.caja(M.aluminio, [16.4, 4.4, 0.2], [13.4, 1.9, -6]);
  for (const z of [-5.8, 5.8]) d.caja(M.aluminio, [16.4, 0.9, 0.2], [13.4, 0.2, z]);
  for (const x of [6, 13, 20]) d.caja(M.aluminio, [0.9, 2.5, 4.6], [x, 0.4, -8]);

  // Frente
  const frente = (y0, y1, z0, z1, m = M.negro) => d.suave(m, [1.3, y1 - y0, z1 - z0], [22.3, (y0 + y1) / 2, (z0 + z1) / 2], 0.25);
  frente(-22.8, 12.1, -10.5, 10.3);
  frente(21.25, 24, -10.5, 10.3);
  frente(12, 21.4, -10.5, -7.35); frente(12, 21.4, 7.35, 10.3);
  frente(16.5, 16.75, -7.6, 7.6);
  d.lamina(rejilla('frente', 700, 1100, '#22252a', '#060607', 15), 17, 27, [22.97, -7.6, 0], '+x');
  d.cil(M.acero, 0.9, 0.3, [22.9, 9.6, 5.8], 'x', 32);
  d.cil(M.negro, 0.7, 0.32, [22.92, 9.6, 5.8], 'x', 32);
  d.aro(M.luzAzul, 0.35, 0.06, [23.0, 9.6, 5.8], 'x');
  d.cil(M.acero, 0.4, 0.3, [22.9, 9.6, 3.4], 'x', 24);
  for (const z of [0.8, -1.4]) { d.caja(M.acero, [0.12, 0.7, 1.5], [22.93, 9.6, z]); d.caja(M.azul, [0.14, 0.3, 1.2], [22.94, 9.7, z]); }
  for (const z of [-3.8, -5.6]) { d.aro(M.acero, 0.26, 0.07, [22.95, 9.6, z], 'x', 20); d.cil(M.negroMate, 0.2, 0.1, [22.94, 9.6, z], 'x'); }
  return d.terminar();
}

export function tapa() {
  const d = new Dibujo();
  d.suave(M.vidrio, [45.4, 0.36, 45.6], [0, 0, 0], 0.1);
  for (const z of [-22.2, 22.2]) d.caja(M.negroMate, [45.4, 0.38, 1.2], [0, 0, z]);
  for (const x of [-22.1, 22.1]) d.caja(M.negroMate, [1.2, 0.38, 45.6], [x, 0, 0]);
  for (const x of [-21.5, 21.5]) for (const z of [-21.5, 21.5]) {
    d.cil(M.oscuroMetal, 0.75, 0.5, [x, 0.3, z], 'y', 18);
    d.cil(M.acero, 0.5, 0.1, [x, 0.56, z], 'y', 18);
  }
  return d.terminar();
}

// ---------- Fuente de poder ----------
export function fuente() {
  const d = new Dibujo();
  d.suave(M.oscuroMetal, [15.8, 8.6, 15], [0, 0, 0], 0.12);
  d.lamina(impreso('fuente-lado', 800, 420, (c, w, h) => {
    c.fillStyle = '#1b1d21'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#d9a514'; c.fillRect(0, h - 46, w, 14);
    texto(c, '750 W', 40, 130, 130, '#f2f2ee', { peso: 800 });
    texto(c, 'FUENTE DE PODER  ·  80 PLUS GOLD', 44, 240, 36, '#d9a514');
    texto(c, '+12V 62A   +5V 20A   +3.3V 20A   100-240V~', 44, 300, 27, '#aeb4ba', { peso: 400 });
  }), 14.6, 7.6, [0, 0, 7.52], '+z');
  // Ventilador bajo una rejilla de alambre
  d.cil(M.negroMate, 6.5, 0.06, [0, 4.3, 0], 'y', 48);
  d.ventilador(12.6, 0.5, [0, 4.1, 0], { aspas: 11, marco: false });
  for (const r of [1.4, 2.6, 3.8, 5, 6.2]) d.aro(M.acero, r, 0.07, [0, 4.42, 0]);
  for (const g of [0, 60, 120]) d.caja(M.acero, [12.6, 0.1, 0.14], [0, 4.38, 0], [0, g, 0]);
  for (const x of [-6.6, 6.6]) for (const z of [-6.2, 6.2]) d.tornillo([x, 4.32, z]);
  // Lado trasero: rejilla, entrada de corriente e interruptor
  d.lamina(rejilla('fuente', 700, 400, '#33373c', '#070708', 17), 14.4, 8, [-7.93, 0, 0], '-x');
  d.suave(M.negro, [0.5, 3.4, 3], [-7.85, 0, 4], 0.15);
  d.caja(M.negroMate, [0.2, 2.2, 2.2], [-8.03, 0, 4]);
  for (const [y, z] of [[0.45, 4], [-0.35, 3.4], [-0.35, 4.6]]) d.caja(M.acero, [0.22, 0.6, 0.18], [-8.0, y, z]);
  d.suave(M.rojo, [0.4, 1.9, 1.2], [-7.95, 0, 1.4], 0.1);
  // Lado de los cables: conectores modulares
  for (const [y, z, a] of [[0.7, -3, 6], [2.1, -5.6, 2.4], [-1.1, 0, 2.4], [-2.7, 3, 2.4], [2.1, 0, 2.4], [2.1, 4, 2.4], [-1.1, -5.6, 2.4], [-2.7, -3, 2.4]]) {
    d.suave(M.negro, [0.5, 1.1, a], [7.85, y, z], 0.08);
    d.caja(M.negroMate, [0.1, 0.7, a - 0.4], [8.0, y, z]);
  }
  return d.terminar();
}

// ---------- Tarjeta madre ----------
const pcb = () => impreso('pcb', 1220, 1525, (c, w, h) => {
  c.fillStyle = '#12201f'; c.fillRect(0, 0, w, h);
  const r = azar(77);
  // Pistas: grupos de lineas paralelas con quiebres a 45 grados
  for (let g = 0; g < 95; g++) {
    let x = r() * w, y = r() * h;
    const n = 3 + Math.floor(r() * 9), vertical = r() > 0.5;
    c.strokeStyle = `rgba(${60 + r() * 30},${125 + r() * 30},${112 + r() * 20},${0.35 + r() * 0.3})`;
    c.lineWidth = 2;
    const a = 60 + r() * 260, b = (r() - 0.5) * 160, e = 40 + r() * 200;
    for (let i = 0; i < n; i++) {
      const o = i * 6;
      c.beginPath();
      if (vertical) { c.moveTo(x + o, y); c.lineTo(x + o, y + a); c.lineTo(x + o + b, y + a + Math.abs(b)); c.lineTo(x + o + b, y + a + Math.abs(b) + e); }
      else { c.moveTo(x, y + o); c.lineTo(x + a, y + o); c.lineTo(x + a + Math.abs(b), y + o + b); c.lineTo(x + a + Math.abs(b) + e, y + o + b); }
      c.stroke();
    }
  }
  for (let i = 0; i < 900; i++) {
    const x = r() * w, y = r() * h;
    c.fillStyle = '#8a7a45'; c.beginPath(); c.arc(x, y, 3.2, 0, 7); c.fill();
    c.fillStyle = '#0a0f10'; c.beginPath(); c.arc(x, y, 1.5, 0, 7); c.fill();
  }
  // Rotulos. x, y en cm desde el centro de la placa
  const rot = (t, x, y, s = 20) => texto(c, t, (x + 12.2) * 50, (15.25 - y) * 50, s, '#dfe6e2', { alinear: 'center' });
  rot('CPU_FAN', 1.4, 13.2); rot('ATX_PWR', 9.4, 7); rot('CPU_PWR', -4.6, 14.4); rot('M.2_1  PCIe 4.0 x4', -2, -2.2);
  rot('PCIEX16_1', 4, -4); rot('PCIEX1', -3, -8.9); rot('PCIEX16_2', 4, -11); rot('SATA 6G', 9, -8); rot('F_PANEL', 9, -13.4);
  rot('DIMM A1  A2  B1  B2', 5, 0.2, 18); rot('THINGS3D  ATX', -5.5, -14.2, 30);
}, { metalness: 0.2, roughness: 0.45 });

export function placaMadre() {
  const d = new Dibujo();
  const s = -2.14; // superficie de la placa
  // x hacia el frente del case; "arriba" de la placa es -z
  const en = (x, arriba, y) => [x, s + y, -arriba];
  d.caja(M.pcbNegra, [24.4, 0.16, 30.5], [0, -2.22, 0]);
  d.lamina(pcb(), 24.4, 30.5, [0, s + 0.005, 0], '+y');
  for (const x of [-11.2, -0.2, 11.2]) for (const a of [14.6, 0.4, -14.4]) {
    if (x === -11.2 && a === 14.6) continue;
    d.cil(M.niquel, 0.42, 0.03, en(x, a, 0.02), 'y', 20); d.tornillo(en(x, a, 0.1), 'y', 0.3);
  }

  // Zocalo del CPU
  d.suave(M.negro, [5.6, 0.3, 6], en(-3, 7.5, 0.15), 0.08);
  d.caja(M.oro, [3.5, 0.02, 3.5], en(-3, 7.5, 0.31));
  const marco = (w, h, x, a) => d.suave(M.acero, [w, 0.25, h], en(x, a, 0.42), 0.06);
  marco(5.4, 0.75, -3, 10); marco(5.4, 0.75, -3, 5); marco(0.7, 5.6, -5.4, 7.5); marco(0.7, 5.6, -0.6, 7.5);
  d.tubo(M.acero, [en(-0.05, 10.2, 0.4), en(-0.05, 5, 0.4), en(0.25, 4.6, 0.55)], 0.09);
  for (const x of [-6.6, 0.6]) for (const a of [3.9, 11.1]) d.cil(M.acero, 0.35, 0.4, en(x, a, 0.2), 'y', 16);

  // Reguladores de voltaje: disipadores aletados, bobinas y condensadores
  const aletas = (x, a, w, h, n, eje) => {
    d.suave(M.aluminio, [w, 1.0, h], en(x, a, 0.6), 0.1);
    for (let i = 0; i < n; i++) {
      const t = (i + 0.5) / n - 0.5;
      if (eje === 'a') d.caja(M.aluminio, [w, 1.0, h / n * 0.5], en(x, a + t * h, 1.5));
      else d.caja(M.aluminio, [w / n * 0.5, 1.0, h], en(x + t * w, a, 1.5));
    }
  };
  aletas(-8, 7.4, 1.6, 8.6, 13, 'a');
  aletas(-3, 13.4, 5, 1.4, 11, 'x');
  for (let i = 0; i < 6; i++) d.suave(M.oscuroMetal, [0.8, 0.6, 0.95], en(-6.6, 4.9 + i * 1.05, 0.3), 0.08);
  for (let i = 0; i < 4; i++) d.suave(M.oscuroMetal, [0.95, 0.6, 0.8], en(-4.6 + i * 1.15, 12.0, 0.3), 0.08);
  const cond = (x, a, r = 0.32, h = 0.85) => {
    d.cil(M.negro, r, h, en(x, a, h / 2), 'y', 18); d.cil(M.aluminio, r * 0.92, 0.04, en(x, a, h + 0.01), 'y', 18);
  };
  for (let i = 0; i < 6; i++) cond(1.6, 4 + i * 0.95);
  for (let i = 0; i < 5; i++) cond(9.4, 8.6 + i * 1);
  for (const [x, a] of [[-10.5, -1.4], [-9.4, -1.4], [9.6, -1.5], [10.6, -1.5], [-11, -11.6], [-11, -12.7], [-11, -13.7], [2, -12.8], [3, -12.8]]) cond(x, a, 0.27, 0.6);

  // Ranuras de RAM
  for (let i = 0; i < 4; i++) {
    const x = 3.6 + i;
    d.suave(i % 2 ? M.gris : M.negro, [0.62, 0.8, 14], en(x, 7.5, 0.4), 0.08);
    d.caja(M.negroMate, [0.18, 0.05, 13.2], en(x, 7.5, 0.8));
    for (const a of [0.45, 14.55]) d.suave(M.blanco, [0.5, 1.5, 0.55], en(x, a, 0.85), 0.1);
  }

  // Ranuras PCI Express
  const pci = (a, largo, m) => {
    d.suave(m, [largo, 1.05, 0.75], en(-7.5 + largo / 2, a, 0.52), 0.08);
    d.caja(M.negroMate, [largo - 0.5, 0.05, 0.2], en(-7.5 + largo / 2, a, 1.05));
    d.suave(M.negro, [0.7, 1.2, 0.6], en(-7.3 + largo, a, 0.6), 0.1);
  };
  pci(-4, 8.9, M.acero); pci(-8, 2.5, M.negro); pci(-11, 8.9, M.negro);

  // Ranura M.2 y su poste
  d.suave(M.negro, [0.7, 0.45, 2.3], en(-6.2, -0.8, 0.22), 0.06);
  d.cil(M.oro, 0.28, 0.25, en(2.2, -0.8, 0.12), 'y', 6);

  // Chipset, pila y chips
  d.suave(M.oscuroMetal, [5.4, 0.7, 5.4], en(6.2, -7.6, 0.35), 0.2);
  d.lamina(impreso('chipset', 300, 300, (c, w, h) => {
    c.fillStyle = '#3a3f45'; c.fillRect(0, 0, w, h);
    c.strokeStyle = '#555c64'; c.lineWidth = 6;
    for (let i = -h; i < w; i += 28) { c.beginPath(); c.moveTo(i, h); c.lineTo(i + h, 0); c.stroke(); }
    texto(c, 'T3D', w / 2, h / 2, 92, '#e9ecee', { alinear: 'center', peso: 800 });
  }, { metalness: 0.7, roughness: 0.4 }), 4.8, 4.8, en(6.2, -7.6, 0.71), '+y');
  d.cil(M.negro, 1.15, 0.3, en(-1.4, -9.5, 0.15), 'y', 28); d.cil(M.niquel, 1.0, 0.32, en(-1.4, -9.5, 0.2), 'y', 32);
  for (const [x, a, w, h] of [[-9.6, -3.4, 0.9, 0.9], [-9.6, -9, 1.2, 1.2], [3, -9.2, 0.8, 0.5], [9.3, -3.6, 0.7, 0.7], [-8.6, -13, 1, 1], [5.6, -13.4, 0.9, 0.6], [0.4, 1.4, 0.6, 0.6]]) d.caja(M.chip, [w, 0.14, h], en(x, a, 0.07));
  const r = azar(5);
  for (let i = 0; i < 260; i++) { // componentes diminutos
    const x = (r() - 0.5) * 23, a = (r() - 0.5) * 29;
    const giro = r() > 0.5;
    d.caja(i % 3 ? M.beige : M.chip, [giro ? 0.2 : 0.1, 0.07, giro ? 0.1 : 0.2], en(x, a, 0.03));
  }

  // Conectores: energia, SATA, ventilador y panel frontal
  const conector = (x, a, w, h, cols, filas, alto = 1.1, m = M.negro) => {
    d.suave(m, [w, alto, h], en(x, a, alto / 2), 0.06);
    for (let i = 0; i < cols; i++) for (let j = 0; j < filas; j++) {
      d.caja(M.negroMate, [w / cols * 0.6, 0.03, h / filas * 0.6], en(x + ((i + 0.5) / cols - 0.5) * w, a + ((j + 0.5) / filas - 0.5) * h, alto + 0.01));
    }
  };
  conector(11.4, 3, 1.1, 5.4, 2, 12);
  conector(-7.5, 14.3, 2.2, 1.1, 4, 2);
  conector(1.4, 14.2, 1.1, 0.6, 4, 1, 0.8, M.blanco);
  conector(-10, -14.4, 1.1, 0.6, 4, 1, 0.8, M.blanco);
  for (let i = 0; i < 4; i++) {
    d.suave(M.negro, [1.5, 0.75, 1.2], en(11.5, -7.5 - i * 1.5, 0.4), 0.06);
    d.caja(M.rojo, [0.05, 0.2, 0.9], en(12.26, -7.5 - i * 1.5, 0.4));
  }
  for (const [x, n, m] of [[9, 5, M.negro], [6, 5, M.azul], [2.5, 5, M.negro], [-1, 5, M.negro]]) {
    d.caja(m, [n * 0.26, 0.25, 0.52], en(x, -14.4, 0.12));
    for (let i = 0; i < n; i++) for (const k of [-0.13, 0.13]) d.caja(M.oro, [0.06, 0.6, 0.06], en(x + (i - (n - 1) / 2) * 0.25, -14.4 + k, 0.4));
  }

  // Puertos traseros, bajo una cubierta
  d.suave(M.grafito, [2.6, 4.2, 13], en(-10.0, 7.7, 2.15), 0.3);
  d.lamina(impreso('cubierta', 160, 780, (c, w, h) => {
    c.fillStyle = '#2c2f34'; c.fillRect(0, 0, w, h);
    c.save(); c.translate(w / 2, h / 2); c.rotate(-Math.PI / 2);
    texto(c, 'THINGS3D', 0, 0, 74, '#dfe3e6', { alinear: 'center', peso: 800 });
    c.restore();
  }), 2.2, 11, en(-10.0, 7.7, 4.27), '+y');
  d.caja(M.acero, [1.2, 4.0, 13.4], en(-11.7, 7.7, 2.1));
  const puerto = (a, y, w, h, m) => { d.caja(M.negroMate, [0.1, h, w], en(-12.3, a, y)); d.caja(m, [0.12, h * 0.35, w * 0.8], en(-12.31, a, y)); };
  for (const a of [13.2, 11.6]) for (const y of [0.9, 1.9, 3.1]) puerto(a, y, 1.3, 0.6, M.azul);
  puerto(9.4, 0.9, 1.3, 0.6, M.rojo); puerto(9.4, 1.8, 1.3, 0.6, M.rojo); puerto(9.4, 3.1, 1.5, 1.3, M.oro);
  puerto(7.2, 1.2, 1.6, 0.6, M.gris);
  for (const [a, y, m] of [[2.9, 0.9, M.verde], [2.9, 2.1, M.azul], [2.9, 3.3, M.rojo], [4.5, 0.9, M.naranja], [4.5, 2.1, M.negro], [4.5, 3.3, M.gris]]) {
    d.cil(m, 0.45, 0.14, en(-12.3, a, y), 'x', 18); d.cil(M.negroMate, 0.2, 0.18, en(-12.3, a, y), 'x', 12);
  }
  return d.terminar();
}

// ---------- CPU y disipador ----------
export function cpu() {
  const d = new Dibujo();
  d.caja(M.sustrato, [3.75, 0.13, 3.75], [0, -0.15, 0]);
  d.suave(M.niquel, [3.35, 0.1, 3.0], [0, -0.04, 0], 0.04);
  d.suave(M.niquel, [2.85, 0.3, 2.75], [0, 0.07, 0], 0.09);
  d.lamina(impreso('cpu', 512, 512, (c, w, h) => {
    c.fillStyle = '#cfcec8'; c.fillRect(0, 0, w, h);
    texto(c, 'CPU', w / 2, 120, 118, '#4a4b4c', { alinear: 'center', peso: 800 });
    texto(c, '8 NÚCLEOS · 16 HILOS', w / 2, 230, 38, '#55575a', { alinear: 'center' });
    texto(c, '4.50 GHz', w / 2, 290, 52, '#55575a', { alinear: 'center' });
    texto(c, 'X2612T3D-A0', w / 2, 360, 32, '#66686a', { alinear: 'center', peso: 400 });
    for (let i = 0; i < 12; i++) for (let j = 0; j < 12; j++) if ((i * 7 + j * 13 + i * j) % 3) { c.fillStyle = '#5a5c5e'; c.fillRect(226 + i * 5, 402 + j * 5, 5, 5); }
  }, { metalness: 0.75, roughness: 0.34 }), 2.55, 2.45, [0, 0.222, 0], '+y');
  const g = new THREE.CylinderGeometry(0.17, 0.17, 0.02, 3);
  d.geo(M.oro, g, [-1.68, -0.07, 1.68], [0, 15, 0]);
  const r = azar(9);
  for (let i = 0; i < 22; i++) d.caja(M.beige, [0.1, 0.05, 0.06], [(r() > 0.5 ? 1 : -1) * 1.78, -0.07, (r() - 0.5) * 2.7]);
  for (let i = 0; i < 24; i++) for (let j = 0; j < 24; j++) {
    if (i > 7 && i < 16 && j > 7 && j < 16) continue;
    d.lamina(M.oro, 0.09, 0.09, [(i - 11.5) * 0.147, -0.217, (j - 11.5) * 0.147], '-y');
  }
  return d.terminar();
}

export function disipador() {
  const d = new Dibujo();
  const cx = -1.25; // centro de la torre; el ventilador va en +x
  d.suave(M.cobre, [3.8, 0.5, 3.8], [0, -7.25, 0], 0.08);
  d.suave(M.aluminio, [4.2, 1.1, 4.2], [0, -6.45, 0], 0.15);
  d.suave(M.acero, [1.2, 0.25, 8.6], [0, -6.0, 0], 0.08);
  for (const z of [-3.9, 3.9]) { d.cil(M.acero, 0.4, 1.2, [0, -6.2, z], 'y', 16); d.tornillo([0, -5.6, z], 'y', 0.36); }
  // Tubos de calor en U, de la base a la torre
  for (const [i, x] of [-1.5, -0.5, 0.5, 1.5].entries()) {
    const lejos = i % 2 ? 4.3 : 3.1;
    const xt = cx + x * 1.05;
    d.tubo(M.cobre, [[xt, 7.35, -lejos], [xt, 0, -lejos], [xt, -4.6, -lejos], [x * 0.9, -6.5, -lejos * 0.6], [x * 0.9, -6.6, 0],
      [x * 0.9, -6.5, lejos * 0.6], [xt, -4.6, lejos], [xt, 0, lejos], [xt, 7.35, lejos]], 0.3, 60, 10);
  }
  for (let i = 0; i < 38; i++) d.caja(M.aluminio, [4.9, 0.07, 11.8], [cx, -3.9 + i * 0.285, 0]);
  d.suave(M.negro, [5, 0.3, 12], [cx, 7.0, 0], 0.12);
  d.lamina(impreso('disipador', 256, 600, (c, w, h) => {
    c.fillStyle = '#1b1d20'; c.fillRect(0, 0, w, h);
    c.save(); c.translate(w / 2, h / 2); c.rotate(-Math.PI / 2);
    texto(c, 'COOL 120', 0, 0, 84, '#cfd4d8', { alinear: 'center', peso: 800 }); c.restore();
  }), 4.6, 11, [cx, 7.16, 0], '+y');
  // Ventilador de 120 mm, girado para soplar hacia la torre
  const v = new Dibujo().ventilador(12, 2.4, [0, 0, 0]);
  for (const [m, lista] of v.partes) for (const g of lista) d.geo(m, g, [2.5, 1.4, 0], [0, 0, -90]);
  for (const z of [-5.6, 5.6]) d.tubo(M.acero, [[3.6, 6.2, z], [1, 5.6, z * 1.05], [-2, 5.2, z * 1.05], [-2, -2.4, z * 1.05], [1, -2.8, z * 1.05], [3.6, -3.4, z]], 0.07);
  return d.terminar();
}

export function ventiladorCase() {
  const d = new Dibujo().ventilador(12, 2.5, [0, 0, 0], { aspas: 7 });
  for (const x of [-5.2, 5.2]) for (const z of [-5.2, 5.2]) d.tornillo([x, 1.2, z], 'y', 0.35);
  return d.terminar();
}

// ---------- Memorias ----------
export function ram() {
  const d = new Dibujo();
  d.caja(M.pcbNegra, [13.3, 0.13, 3.0], [0, 0, 0.3]);
  for (let i = 0; i < 72; i++) {
    const x = -6.2 + i * 0.172;
    if (Math.abs(x - 0.55) < 0.2) continue; // muesca
    for (const y of [-0.07, 0.07]) d.caja(M.oro, [0.11, 0.012, 0.36], [x, y, 1.6]);
  }
  for (const y of [-0.21, 0.21]) d.suave(M.oscuroMetal, [13, 0.26, 2.7], [0, y, -0.2], 0.08);
  d.suave(M.rojo, [13, 0.7, 0.45], [0, 0, -1.55], 0.1);
  for (let i = 0; i < 9; i++) d.caja(M.negroMate, [0.8, 0.72, 0.16], [-5.2 + i * 1.3, 0, -1.72]);
  const etiqueta = impreso('ram', 700, 150, (c, w, h) => {
    c.fillStyle = '#e9eaea'; c.fillRect(0, 0, w, h);
    texto(c, 'DDR5', 24, 54, 62, '#b3261e', { peso: 800 });
    texto(c, '16 GB  6000 MT/s', 220, 50, 42, '#22262a');
    texto(c, 'MEMORIA RAM  CL36  1.35 V', 24, 116, 27, '#555b60', { peso: 400 });
    codigoBarras(c, 500, 92, 176, 44);
  });
  d.lamina(etiqueta, 7.4, 1.6, [0, 0.345, -0.1], '+y');
  d.lamina(etiqueta, 7.4, 1.6, [0, -0.345, -0.1], '-y');
  for (const x of [-5.4, 5.4]) for (let i = 0; i < 3; i++) d.caja(M.negroMate, [1.3, 0.03, 0.12], [x, 0.34, -0.8 + i * 0.5], [0, 25, 0]);
  return d.terminar();
}

export function m2() {
  const d = new Dibujo();
  d.caja(M.pcbNegra, [8, 0.1, 2.2], [0, -0.06, 0]);
  for (let i = 0; i < 32; i++) if (i < 24 || i > 27) d.caja(M.oro, [0.32, 0.11, 0.04], [-3.84, -0.06, -0.93 + i * 0.06]);
  d.caja(M.chip, [1.5, 0.12, 1.5], [-2.3, 0.05, 0]);
  for (const x of [0.2, 2.2]) d.caja(M.chip, [1.6, 0.12, 1.9], [x, 0.05, 0]);
  d.lamina(impreso('m2', 640, 210, (c, w, h) => {
    c.fillStyle = '#17324f'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#4db2ff'; c.fillRect(0, 0, 14, h);
    texto(c, 'SSD M.2', 40, 58, 66, '#fff', { peso: 800 });
    texto(c, '1 TB  NVMe', 350, 58, 44, '#bfe0ff');
    texto(c, 'PCIe 4.0 x4   7 000 MB/s', 40, 128, 30, '#dfe9f2', { peso: 400 });
    c.fillStyle = '#fff'; c.fillRect(38, 156, 250, 40); codigoBarras(c, 46, 160, 234, 32, 11);
  }), 5.6, 1.85, [0.35, 0.115, 0], '+y');
  d.cil(M.oro, 0.3, 0.12, [3.98, -0.06, 0], 'y', 20);
  d.tornillo([3.9, 0.06, 0], 'y', 0.26);
  const r = azar(3);
  for (let i = 0; i < 16; i++) d.caja(M.beige, [0.12, 0.08, 0.07], [-3.4 + r() * 0.3, 0.02, (r() - 0.5) * 1.9]);
  return d.terminar();
}

// ---------- Tarjeta de video: ventiladores hacia arriba, contactos hacia +z ----------
export function tarjetaVideo() {
  const d = new Dibujo();
  d.caja(M.pcbNegra, [23, 0.16, 10.4], [0.3, -1.7, -0.7]);
  d.suave(M.oscuroMetal, [23, 0.18, 10.4], [0.3, -1.9, -0.7], 0.06);
  for (let i = 0; i < 9; i++) d.caja(M.negroMate, [0.5, 0.03, 5], [4.5 + i * 0.85, -2.0, -0.7], [0, 20, 0]);
  d.lamina(impreso('gpu-dorso', 640, 200, (c, w, h) => {
    c.fillStyle = '#3b3f45'; c.fillRect(0, 0, w, h);
    texto(c, 'TARJETA DE VIDEO', 20, 70, 58, '#eef1f3', { peso: 800 });
    texto(c, 'GPU  ·  12 GB GDDR6X', 20, 140, 40, '#9aa2a9');
  }, { metalness: 0.6, roughness: 0.45 }), 9.6, 3, [-4.6, -1.998, -0.7], '-y');
  // Contactos PCI Express
  for (const [x, w] of [[-6.5, 1.2], [-1.9, 7]]) d.caja(M.pcbNegra, [w, 0.16, 1.5], [x, -1.7, 5.2]);
  for (let i = 0; i < 82; i++) {
    const x = -7.05 + i * 0.105;
    if (x > -5.95 && x < -5.4) continue;
    for (const y of [-1.79, -1.61]) d.caja(M.oro, [0.07, 0.012, 0.75], [x, y, 5.5]);
  }
  // Aletas y tubos entre la placa y la cubierta
  for (let i = 0; i < 62; i++) d.caja(M.aluminio, [0.09, 2.4, 9.6], [-10 + i * 0.345, -0.4, -0.7]);
  for (const z of [-4.2, -2.4, 1, 2.8]) d.cil(M.cobre, 0.3, 21, [0.6, -0.9, z], 'x', 12);
  // Cubierta con tres aberturas
  const s = new THREE.Shape();
  const [a, b, q] = [11.5, 5.2, 0.9];
  s.moveTo(-a + q, -b); s.lineTo(a - q, -b); s.lineTo(a, -b + q); s.lineTo(a, b - q); s.lineTo(a - q, b); s.lineTo(-a + q, b); s.lineTo(-a, b - q); s.lineTo(-a, -b + q); s.closePath();
  for (const x of [-7.5, 0, 7.5]) s.holes.push(new THREE.Path().absarc(x, 0, 3.55, 0, Math.PI * 2, true));
  d.geo(M.negro, new THREE.ExtrudeGeometry(s, { depth: 0.9, bevelEnabled: true, bevelThickness: 0.15, bevelSize: 0.12, bevelSegments: 2, curveSegments: 28 }), [0.3, 1.75, -0.7], [90, 0, 0]);
  for (const x of [-7.2, 0.3, 7.8]) {
    d.ventilador(7.2, 1.1, [x, 1.3, -0.7], { aspas: 11, marco: false });
    d.aro(M.acero, 3.6, 0.07, [x, 1.9, -0.7]);
  }
  for (const x of [-3.45, 4.05]) for (const z of [-4.6, 3.2]) d.caja(M.acero, [1.6, 0.1, 0.25], [x, 1.9, z], [0, z > 0 ? 35 : -35, 0]);
  // Canto visible: rotulo y conector de energia
  d.suave(M.negro, [22.6, 1.5, 0.3], [0.3, 0.9, -5.9], 0.1);
  d.lamina(impreso('gpu-canto', 900, 90, (c, w, h) => {
    c.fillStyle = '#17181b'; c.fillRect(0, 0, w, h);
    texto(c, 'GRAPHICS  3D', 24, h / 2 + 4, 62, '#e8ecef', { peso: 800 });
    c.fillStyle = '#4db2ff'; c.fillRect(500, 38, 380, 12);
  }), 11.5, 1.15, [-4.6, 0.9, -6.06], '-z', 180);
  d.suave(M.negro, [2.2, 1.1, 1], [8.5, -1.0, -5.7], 0.08);
  for (let i = 0; i < 4; i++) for (const y of [-1.25, -0.75]) d.caja(M.oro, [0.25, 0.25, 0.05], [7.7 + i * 0.53, y, -6.21]);
  // Soporte metalico con las salidas de video
  d.caja(M.acero, [0.14, 3.9, 11.6], [-11.9, 0, -0.1]);
  for (const [z, w] of [[-3.6, 1.6], [-1.2, 1.6], [1.2, 1.6], [3.4, 1.5]]) { d.caja(M.negroMate, [0.1, 0.6, w], [-11.96, -1.2, z]); d.caja(M.oro, [0.12, 0.12, w * 0.7], [-11.97, -1.2, z]); }
  for (let i = 0; i < 7; i++) d.caja(M.negroMate, [0.06, 1.3, 0.7], [-11.97, 0.6, -4 + i * 1.3]);
  return d.terminar();
}

// ---------- Unidades de almacenamiento ----------
export function discoDuro() {
  const d = new Dibujo();
  d.suave(M.oscuroMetal, [14.7, 1.7, 10.2], [0, -0.35, 0], 0.15);
  // Tapa estampada: contorno del plato y del brazo
  d.suave(M.aluminio, [14.3, 0.7, 9.8], [0, 0.75, 0], 0.25);
  d.cil(M.aluminio, 4.5, 0.12, [2.3, 1.13, 0], 'y', 56);
  d.aro(M.acero, 4.5, 0.07, [2.3, 1.18, 0], 'y', 56);
  d.cil(M.acero, 0.9, 0.14, [2.3, 1.2, 0], 'y', 28);
  d.cil(M.aluminio, 1.4, 0.12, [-4.6, 1.13, 2.4], 'y', 32); d.tornillo([-4.6, 1.2, 2.4]);
  for (const x of [-6.7, 0, 6.7]) for (const z of [-4.5, 4.5]) d.tornillo([x, 1.13, z], 'y', 0.28);
  d.lamina(impreso('hdd', 720, 560, (c, w, h) => {
    c.fillStyle = '#f1f1ee'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#1f5fae'; c.fillRect(0, 0, w, 120);
    texto(c, 'DISCO DURO', 28, 62, 66, '#fff', { peso: 800 });
    texto(c, '2 TB', 28, 205, 104, '#1b1f23', { peso: 800 });
    texto(c, '7200 RPM', 330, 180, 44, '#1b1f23'); texto(c, 'SATA 6 Gb/s · 256 MB', 330, 235, 34, '#444a50', { peso: 400 });
    texto(c, '5V 0.60A   12V 0.45A', 28, 320, 30, '#444a50', { peso: 400 });
    texto(c, 'S/N T3D-2026-12220', 28, 365, 30, '#444a50', { peso: 400 });
    codigoBarras(c, 28, 410, 460, 96);
    c.strokeStyle = '#999'; c.lineWidth = 3; c.strokeRect(530, 405, 150, 105); texto(c, 'CE  FC', 605, 458, 34, '#444', { alinear: 'center' });
  }), 7.4, 5.8, [2.0, 1.225, 0], '+y');
  // Placa electronica por debajo y conectores SATA en -x
  d.caja(M.sustrato, [10, 0.12, 9.4], [-2, -1.24, 0]);
  for (const [x, z, w] of [[-3, 1, 1.8], [0.4, -2, 1.2], [-4, -2.6, 1]]) d.caja(M.chip, [w, 0.1, w], [x, -1.27, z]);
  sata(d, -7.2, -0.7, 0);
  for (const z of [-5.12, 5.12]) for (const x of [-4.5, 0, 5.5]) d.cil(M.negroMate, 0.18, 0.05, [x, -0.6, z], 'z', 12);
  return d.terminar();
}

function sata(d, x, y, z) {
  d.suave(M.negro, [0.7, 0.75, 5.4], [x, y, z], 0.08);
  for (const [dz, w] of [[-2.2, 0.9], [1.2, 2.6]]) { // datos y energia
    d.caja(M.negroMate, [0.1, 0.5, w + 0.3], [x - 0.33, y, z + dz]);
    d.caja(M.oro, [0.14, 0.12, w], [x - 0.34, y, z + dz]);
  }
}

function unidadOptica(tipo) {
  const d = new Dibujo();
  d.suave(M.acero, [15.8, 4.0, 14.5], [-0.6, 0, 0], 0.1);
  d.suave(M.aluminio, [14.2, 0.1, 13], [-0.8, 2.0, 0], 0.04);
  const esDvd = tipo === 'dvd';
  d.lamina(impreso(`etiqueta-${tipo}`, 640, 420, (c, w, h) => {
    c.fillStyle = '#f3f2ec'; c.fillRect(0, 0, w, h);
    texto(c, esDvd ? 'DVD-ROM' : 'CD-ROM', 26, 66, 84, esDvd ? '#1f5fae' : '#b3261e', { peso: 800 });
    texto(c, esDvd ? 'DVD 16x / CD 48x · SATA' : 'CD 52x · SATA', 28, 150, 38, '#33383d');
    texto(c, '5V 1.5A   12V 1.5A', 28, 205, 30, '#555', { peso: 400 });
    c.fillStyle = '#f5d423'; c.beginPath(); c.moveTo(560, 40); c.lineTo(612, 130); c.lineTo(508, 130); c.fill();
    texto(c, 'LÁSER', 560, 158, 28, '#333', { alinear: 'center' });
    texto(c, 'CLASS 1 LASER PRODUCT', 28, 260, 28, '#555', { peso: 400 });
    codigoBarras(c, 28, 300, 430, 84, esDvd ? 7 : 13);
  }), 8.6, 5.6, [-1, 2.06, 0], '+y');
  for (const z of [-7.27, 7.27]) for (const x of [-5, 3]) for (const y of [-1, 0.6]) d.cil(M.negroMate, 0.17, 0.05, [x, y, z], 'z', 12);
  // Frente
  const cuerpo = esDvd ? M.negro : M.beige, detalle = esDvd ? M.grafito : M.blanco;
  d.suave(cuerpo, [1.0, 4.1, 14.6], [8.0, 0, 0], 0.15);
  d.suave(detalle, [0.3, 1.6, 13.4], [8.42, 0.85, 0], 0.12);
  d.caja(M.negroMate, [0.05, 0.05, 13.5], [8.52, 0.02, 0]);
  const claro = esDvd ? '#e6e9ec' : '#3b3f45';
  d.lamina(impreso(`logo-${tipo}`, 420, 130, (c, w, h) => {
    c.fillStyle = esDvd ? '#2c2f34' : '#ecebe6'; c.fillRect(0, 0, w, h);
    texto(c, esDvd ? 'DVD' : 'CD', 14, 56, 86, claro, { peso: 900 });
    texto(c, 'ROM', esDvd ? 230 : 160, 58, 56, claro, { peso: 400 });
    texto(c, esDvd ? '16x' : '52x', w - 14, 104, 34, claro, { alinear: 'right' });
  }), 4, 1.24, [8.58, 0.85, 4.2], '+x');
  d.suave(detalle, [0.3, 0.5, 1.5], [8.5, -1.0, -5.6], 0.1);
  d.caja(M.luzVerde, [0.1, 0.16, 0.5], [8.5, -1.0, -3.9]);
  d.cil(M.negroMate, 0.12, 0.1, [8.5, -1.0, -2.9], 'x', 12);
  if (!esDvd) { // los CD-ROM clasicos traian audifonos y volumen
    d.aro(M.gris, 0.32, 0.08, [8.5, -1.0, 5.8], 'x', 20); d.cil(M.negroMate, 0.26, 0.1, [8.5, -1.0, 5.8], 'x');
    d.cil(M.gris, 0.55, 0.3, [8.35, -1.0, 4.2], 'y', 24);
  }
  sata(d, -8.15, -0.8, -1.2);
  return d.terminar();
}
export const unidadDvd = () => unidadOptica('dvd');
export const unidadCd = () => unidadOptica('cd');
