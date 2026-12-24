// Rotulos de la H'ness dibujados a mano, para no depender de las fuentes de cada computadora.

// Letras de HONDA con remates rectos. Cada una mide 1 de alto; se dan sus contornos y su ancho.
const caja = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
const R = 0.17;                                 // alto de los remates
const ovalo = (cx, rx, ry) => Array.from({ length: 40 }, (_, i) => {
  const a = i / 40 * Math.PI * 2, f = (v) => Math.sign(v) * Math.abs(v) ** 0.84;
  return [cx + f(Math.cos(a)) * rx, 0.5 + f(Math.sin(a)) * ry];
});
const panza = (x0, x1, y0, y1) => [[x0, y0], ...Array.from({ length: 15 }, (_, i) => {
  const a = -Math.PI / 2 + Math.PI * i / 14, m = (x0 + x1) / 2;
  return [m + Math.cos(a) * (x1 - m), (y0 + y1) / 2 + Math.sin(a) * (y1 - y0) / 2];
}), [x0, y1]];
const LETRAS = {
  H: [1.36, [caja(0.12, 0, 0.44, 1), caja(0.92, 0, 1.24, 1), caja(0, 0, 0.56, R), caja(0, 1 - R, 0.56, 1), caja(0.8, 0, 1.36, R), caja(0.8, 1 - R, 1.36, 1), caja(0.4, 0.41, 0.96, 0.59)]],
  O: [1.24, [ovalo(0.62, 0.62, 0.52)], [ovalo(0.62, 0.29, 0.34)]],
  N: [1.4, [caja(0.12, 0, 0.33, 1), caja(1.06, 0, 1.27, 1), caja(0, 0, 0.4, R), caja(0, 1 - R, 0.48, 1), caja(0.91, 0, 1.4, R), [[0.14, 0], [0.54, 0], [1.27, 1], [0.87, 1]]]],
  D: [1.26, [panza(0, 1.26, 0, 1)], [panza(0.44, 0.93, R, 1 - R), caja(-0.1, R, 0.12, 1 - R)]],
  A: [1.44, [[[0.54, 0], [0.9, 0], [1.34, 1], [0.98, 1], [0.66, 0.24], [0.33, 1], [0.12, 1]], caja(0, 1 - R, 0.5, 1), caja(0.84, 1 - R, 1.44, 1), caja(0.36, 0.55, 1.02, 0.7)]],
};
const SEPARA = 0.13;

// Escribe HONDA centrado en (x, y), dentro de un ancho y un alto en pixeles.
export function escribirHonda(c, x, y, ancho, alto, color, borde = null) {
  const total = [...'HONDA'].reduce((a, l) => a + LETRAS[l][0] + SEPARA, -SEPARA), k = ancho / total;
  let cx = x - ancho / 2;
  for (const letra of 'HONDA') {
    if (letra === 'A') cx -= 0.1 * k;            // la A se arrima porque su punta deja aire
    const [w, llenos, vacios = []] = LETRAS[letra];
    const lienzo = document.createElement('canvas'), m = 12;
    lienzo.width = Math.ceil(w * k) + 2 * m; lienzo.height = Math.ceil(alto) + 2 * m;
    const q = lienzo.getContext('2d');
    const trazar = (pts) => { q.beginPath(); pts.forEach(([a, b], i) => (i ? q.lineTo(m + a * k, m + b * alto) : q.moveTo(m + a * k, m + b * alto))); q.closePath(); };
    q.fillStyle = color;
    for (const p of llenos) { trazar(p); q.fill(); }
    q.globalCompositeOperation = 'destination-out';
    for (const p of vacios) { trazar(p); q.fill(); }
    if (borde) { c.shadowColor = borde; c.shadowBlur = alto * 0.05; c.shadowOffsetX = alto * 0.02; c.shadowOffsetY = alto * 0.03; }
    c.drawImage(lienzo, cx - m, y - alto / 2 - m);
    c.shadowColor = 'transparent';
    cx += (w + SEPARA) * k;
  }
}
