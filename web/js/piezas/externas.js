// Piezas del escritorio: monitor, teclado, mouse, etc. Medidas en centimetros.
import * as THREE from 'three';
import { Dibujo, M, azar, impreso, rejilla, texto } from './taller.js';

const madera = () => impreso('madera', 1400, 700, (c, w, h) => {
  c.fillStyle = '#a9794c'; c.fillRect(0, 0, w, h);
  const r = azar(21);
  for (let t = 0; t < 5; t++) { // tablones con veta
    const y0 = t * h / 5;
    c.fillStyle = `rgba(${r() > 0.5 ? '70,35,10' : '255,210,150'},${0.05 + r() * 0.1})`; c.fillRect(0, y0, w, h / 5);
    for (let i = 0; i < 46; i++) {
      const y = y0 + r() * h / 5, a = r() * 5, f = r() * 6;
      c.strokeStyle = `rgba(74,40,16,${0.05 + r() * 0.2})`; c.lineWidth = 0.6 + r() * 1.8;
      c.beginPath();
      for (let x = 0; x <= w; x += 28) c.lineTo(x, Math.min(y0 + h / 5, Math.max(y0, y + Math.sin(x / 190 + f) * a)));
      c.stroke();
    }
    c.fillStyle = 'rgba(40,20,5,.45)'; c.fillRect(0, y0, w, 1.5);
  }
}, { roughness: 0.5 });

export function escritorio() {
  const d = new Dibujo();
  const m = madera();
  d.suave(m, [140, 3.4, 70], [0, 35.3, 0], 0.5);
  for (const x of [-64, 64]) {
    for (const z of [-29, 29]) { d.suave(M.negro, [5, 69, 4], [x, -0.9, z], 0.4); d.cil(M.gris, 2, 1.6, [x, -36.2, z], 'y', 20); }
    d.suave(M.negro, [5, 4, 56], [x, 31.5, 0], 0.4);
    d.suave(M.negro, [4, 3, 56], [x, -28, 0], 0.4);
  }
  d.suave(M.negro, [124, 6, 2.5], [0, 30, -29], 0.4);
  return d.terminar();
}

export function monitor() {
  const d = new Dibujo();
  d.suave(M.negro, [61.5, 36.5, 2.2], [0, 5.75, 2.9], 0.5);
  d.suave(M.grafito, [44, 24, 2.6], [0, 5, 0.9], 1);
  d.lamina(rejilla('monitor', 600, 120, '#2c2f34', '#0c0d0e', 13), 26, 5, [0, 13, -0.42], '-z');
  d.lamina(impreso('pantalla', 1600, 900, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, w, h);
    g.addColorStop(0, '#0d2b4d'); g.addColorStop(0.55, '#1f6f8f'); g.addColorStop(1, '#e8a05a');
    c.fillStyle = g; c.fillRect(0, 0, w, h);
    const cerro = (y, a, f, color) => { c.fillStyle = color; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w; x += 20) c.lineTo(x, y + Math.sin(x / 210 + f) * a + Math.sin(x / 83 + f * 2) * a * 0.3); c.lineTo(w, h); c.fill(); };
    cerro(620, 70, 0, '#1b4a63'); cerro(700, 60, 2, '#12364a'); cerro(780, 40, 4, '#0b2431');
    c.fillStyle = '#0f1820'; c.fillRect(0, h - 56, w, 56);
    ['#4db2ff', '#f2c14e', '#7ed491', '#ef7b6b', '#c9d3da'].forEach((k, i) => { c.fillStyle = k; c.beginPath(); c.roundRect(w / 2 - 150 + i * 62, h - 46, 36, 36, 8); c.fill(); });
    texto(c, '10:24', w - 34, h - 28, 28, '#fff', { alinear: 'right' });
    c.fillStyle = '#fbfaf6'; c.beginPath(); c.roundRect(180, 130, 760, 460, 14); c.fill();
    c.fillStyle = '#22303c'; c.beginPath(); c.roundRect(180, 130, 760, 54, [14, 14, 0, 0]); c.fill();
    texto(c, 'Things3D', 206, 158, 28, '#fff');
    texto(c, 'Computadora armada', 226, 262, 52, '#22303c', { peso: 700 });
    ['Procesador: 8 núcleos, 4.50 GHz', 'Memoria RAM: 32 GB', 'Video: 12 GB', 'M.2: 1 TB    Disco duro: 2 TB'].forEach((t, i) => texto(c, t, 228, 342 + i * 54, 32, '#4a5a67', { peso: 400 }));
  }, { emite: 0.9, roughness: 0.25 }), 59.4, 33.4, [0, 6.6, 4.03], '+z');
  d.caja(M.luzVerde, [0.9, 0.18, 0.08], [28, -11.4, 4.03]);
  d.lamina(impreso('marca-monitor', 300, 50, (c, w, h) => { c.fillStyle = '#191b1e'; c.fillRect(0, 0, w, h); texto(c, 'THINGS3D', w / 2, h / 2, 34, '#b9bec3', { alinear: 'center' }); }), 6, 1, [0, -11.5, 4.02], '+z');
  // Pie
  d.suave(M.oscuroMetal, [6, 26, 2], [0, -10, -2.6], 0.6);
  d.suave(M.oscuroMetal, [9, 9, 2.4], [0, 3, -1.4], 0.6);
  d.suave(M.oscuroMetal, [25, 1.3, 19], [0, -23.3, 0], 0.6);
  for (const [x, w] of [[-6, 2.4], [5, 1.8], [8, 1.8]]) d.suave(M.negroMate, [w, 1.4, 0.8], [x, 0.2, -0.6], 0.1);
  const g = d.terminar();
  // Con la computadora incompleta la pantalla queda apagada.
  const pantalla = g.children.find((x) => x.material.emissiveMap);
  g.userData.encender = (si) => {
    pantalla.material.color.set(si ? '#ffffff' : '#0a0c0e');
    pantalla.material.emissiveIntensity = si ? 0.9 : 0;
  };
  return g;
}

const FILAS = [ // rotulos y ancho de cada tecla, en unidades de tecla
  ['Esc', , 'F1', 'F2', 'F3', 'F4', , 'F5', 'F6', 'F7', 'F8', , 'F9', 'F10', 'F11', 'F12'],
  ['|', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', "'", '¿', ['←', 2]],
  [['Tab', 1.5], 'Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', '´', '+', ['}', 1.5]],
  [['Mayús', 1.75], 'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Ñ', '{', ['Enter', 2.25]],
  [['Shift', 2.25], 'Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '-', ['Shift', 2.75]],
  [['Ctrl', 1.25], ['Win', 1.25], ['Alt', 1.25], ['', 6.25], ['AltGr', 1.25], ['Fn', 1.25], ['Menú', 1.25], ['Ctrl', 1.25]],
];

export function teclado() {
  const d = new Dibujo();
  d.suave(M.negro, [44, 1.5, 14], [0, -0.7, 0], 0.4);
  d.suave(M.grafito, [43, 0.2, 13], [0, 0.05, 0], 0.1);
  const u = 1.86, teclas = [];
  const y0 = 0.55;
  const poner = (t, x, z, w = 1, h = 1) => {
    // Tronco de piramide: mas angosto arriba, como una tecla real
    const g = new THREE.CylinderGeometry(0.62, 0.72, 0.8, 4, 1).rotateY(Math.PI / 4);
    g.scale((w * u - 0.1) / 1.02, 1, (h * u - 0.1) / 1.02);
    d.geo(M.grafito, g.toNonIndexed(), [x, y0, z]);
    teclas.push([t, x, z]);
  };
  FILAS.forEach((fila, j) => {
    let x = -20.8;
    const z = -5 + j * u + (j ? 0.35 : 0);
    for (let i = 0; i < fila.length; i++) {
      const k = fila[i];
      const [t, w] = Array.isArray(k) ? k : [k, j === 0 && k === undefined ? 0.66 : 1];
      if (t !== undefined) poner(t, x + w * u / 2, z, w);
      x += w * u;
    }
  });
  const bloque = (x0, filas) => filas.forEach(([j, ts]) => ts.forEach((t, i) => t !== null && poner(t, x0 + (i + 0.5) * u, -5 + j * u + (j ? 0.35 : 0))));
  bloque(7.6, [[0, ['Imp', 'Bloq', 'Pausa']], [1, ['Ins', 'Ini', 'RePg']], [2, ['Sup', 'Fin', 'AvPg']], [4, [null, '↑', null]], [5, ['←', '↓', '→']]]);
  bloque(13.7, [[1, ['Num', '/', '*', '-']], [2, ['7', '8', '9']], [3, ['4', '5', '6']], [4, ['1', '2', '3']]]);
  poner('0', 13.7 + u, -5 + 5 * u + 0.35, 2); poner('.', 13.7 + 2.5 * u, -5 + 5 * u + 0.35);
  poner('+', 13.7 + 3.5 * u, -5 + 2.5 * u + 0.35, 1, 2); poner('↵', 13.7 + 3.5 * u, -5 + 4.5 * u + 0.35, 1, 2);
  d.lamina(impreso('teclas', 2200, 700, (c) => {
    for (const [t, x, z] of teclas) texto(c, t, (x + 22) * 50, (z + 7) * 50, t.length > 2 ? 21 : t.length > 1 ? 28 : 38, '#e4e7ea', { alinear: 'center' });
  }, { transparent: true, depthWrite: false }), 44, 14, [0, y0 + 0.415, 0], '+y');
  for (const x of [15, 16.8, 18.6]) d.caja(M.luzVerde, [0.5, 0.06, 0.2], [x, 0.18, -5]);
  return d.terminar();
}

export function alfombrilla() {
  const d = new Dibujo();
  d.suave(M.negroMate, [22, 0.3, 20], [0, 0, 0], 0.14);
  d.lamina(impreso('alfombrilla', 440, 400, (c, w, h) => {
    c.fillStyle = '#23323e'; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,.03)'; for (let y = 0; y < h; y += 3) for (let x = y % 2; x < w; x += 4) c.fillRect(x, y, 2, 1);
    c.strokeStyle = '#46606f'; c.lineWidth = 3; c.setLineDash([7, 5]); c.strokeRect(8, 8, w - 16, h - 16);
    texto(c, 'Things3D', w - 26, h - 30, 24, '#9db4c1', { alinear: 'right' });
  }, { roughness: 0.95 }), 21.6, 19.6, [0, 0.152, 0], '+y');
  return d.terminar();
}

export function raton() {
  const d = new Dibujo();
  // Domo aplanado por abajo, mas alto hacia atras
  const g = new THREE.SphereGeometry(1, 40, 24);
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    let [x, y, z] = [p.getX(i), p.getY(i), p.getZ(i)];
    const cintura = 1 - 0.13 * Math.exp(-((z * 2.4) ** 2));
    x = Math.sign(x) * Math.abs(x) ** 0.8 * 3.15 * cintura;
    y = y > 0 ? y ** 0.85 * 3.3 * (0.82 + 0.18 * z) : y * 0.4;
    p.setXYZ(i, x, y - 1.45, Math.sign(z) * Math.abs(z) ** 0.86 * 5.6);
  }
  g.computeVertexNormals();
  d.geo(M.negro, g);
  // Division de botones, rueda y luz, siguiendo la curva
  const alto = (z) => { const n = Math.abs(z / 5.6) ** (1 / 0.86) * Math.sign(z); return Math.sqrt(Math.max(0, 1 - n * n)) ** 0.85 * 3.3 * (0.82 + 0.18 * n) - 1.45; };
  const linea = (x, a, b) => Array.from({ length: 9 }, (_, i) => { const z = a + (b - a) * i / 8; return [x, alto(z) + 0.0, z]; });
  d.tubo(M.gris, linea(0, -5.3, 0.4), 0.06, 40, 6);
  d.cil(M.grafito, 0.95, 0.8, [0, alto(-2.6) - 0.35, -2.6], 'x', 28);
  for (let i = 0; i < 20; i++) { const t = i * Math.PI / 10; d.caja(M.gris, [0.82, 0.06, 0.12], [0, alto(-2.6) - 0.35 + Math.sin(t) * 0.95, -2.6 + Math.cos(t) * 0.95], [-i * 18, 0, 0]); }
  d.suave(M.luzAzul, [0.3, 0.12, 0.9], [0, alto(0.9) - 0.01, 0.9], 0.05);
  return d.terminar();
}

export function bocina() {
  const d = new Dibujo();
  d.suave(M.negro, [9, 18, 9.6], [0, 0, -0.2], 0.6);
  d.suave(M.grafito, [8.2, 17.2, 0.4], [0, 0, 4.6], 0.18);
  for (const [y, r] of [[-3, 3.4], [5, 1.7]]) {
    d.aro(M.aluminio, r, 0.18, [0, y, 4.82], 'z', 48);
    d.geo(M.negroMate, new THREE.ConeGeometry(r, r * 0.35, 40, 1, true).scale(1, -1, 1).toNonIndexed(), [0, y, 4.85], [90, 0, 0]);
    d.cil(M.negroMate, r * 0.96, 0.06, [0, y, 4.82], 'z', 40);
    d.aro(M.grafito, r * 0.78, 0.22, [0, y, 4.86], 'z', 40);
    d.geo(M.oscuroMetal, new THREE.SphereGeometry(r * 0.36, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), [0, y, 4.8], [90, 0, 0]);
  }
  d.caja(M.luzVerde, [0.4, 0.15, 0.08], [0, -8, 4.82]);
  for (const x of [-3, 3]) for (const z of [-3, 3]) d.cil(M.gris, 0.5, 0.1, [x, -8.97, z]);
  return d.terminar();
}

export function regleta() {
  const d = new Dibujo();
  d.suave(M.blanco, [34, 3.6, 6], [0, -0.1, 0], 0.5);
  for (let i = 0; i < 6; i++) {
    const x = -9.5 + i * 4.7;
    d.suave(M.beige, [3.8, 0.2, 4], [x, 1.72, 0], 0.08);
    for (const z of [-0.65, 0.65]) d.caja(M.negroMate, [0.9, 0.05, 0.22], [x - 0.4, 1.83, z]);
    d.cil(M.negroMate, 0.28, 0.05, [x + 0.9, 1.83, 0]);
  }
  d.suave(M.rojo, [2, 0.7, 2.6], [-14.3, 1.8, 0], 0.15);
  d.caja(M.luzVerde, [0.7, 0.1, 0.4], [-14.3, 2.16, -0.6]);
  return d.terminar();
}
