// Piezas sencillas descritas desde Python con una lista de figuras: [figura, material, medidas...].
import { contorno, conHuecos, hueco } from './../moto/forma.js';
import { F, Moto, par } from './medidas.js';

const FIGURAS = {
  caja: (d, m, medidas, pos = [0, 0, 0], r = 0.3, giro) => (r ? d.suave(m, medidas, pos, r, giro) : d.caja(m, medidas, pos, giro)),
  x: (d, m, r, l, pos = [0, 0, 0], r2 = r, n = 24) => d.cil(m, r, l, pos, 'x', n, r2),
  y: (d, m, r, l, pos = [0, 0, 0], r2 = r, n = 24) => d.cil(m, r, l, pos, 'y', n, r2),
  z: (d, m, r, l, pos = [0, 0, 0], r2 = r, n = 24) => d.cil(m, r, l, pos, 'z', n, r2),
  tubo: (d, m, puntos, r) => d.tubo(m, puntos, r, puntos.length * 8, 12),
  aro: (d, m, r, g, pos = [0, 0, 0], eje = 'z') => d.aro(m, r, g, pos, eje, 48),
  torno: (d, m, perfil, pos = [0, 0, 0], eje = 'z') => d.torno(m, perfil, pos, eje, 40),
  perno: (d, m, pos, eje = '+z', r = 0.6) => d.perno(pos, eje, r, m),
  perfil: (d, m, pts, z0, z1, r = 0.8, huecos = [], b = 0.1) => d.extr(m, conHuecos(contorno(pts, r), ...huecos.map(([x, y, q]) => hueco(q, x, y))), z0, z1, b),
  placa: (d, m, pts, y0, y1, r = 0.8, huecos = [], b = 0.1) => d.placa(m, conHuecos(contorno(pts.map(([x, z]) => [x, -z]), r), ...huecos.map(([x, z, q]) => hueco(q, x, -z))), y0, y1, b),
  resorte: (d, m, r, y0, y1, vueltas, hilo) => d.resorte(m, r, y0, y1, vueltas, hilo),
  fuelle: (d, m, r1, r2, l, n = 6, eje = 'z') => {
    const p = [];
    for (let i = 0; i <= n * 2; i++) { const r = r1 + (r2 - r1) * i / (n * 2); p.push([i % 2 ? r * 0.76 : r, l * (i / (n * 2) - 0.5)]); }
    return d.tornoSuave(m, p, [0, 0, 0], eje, 32);
  },
  engrane: (d, m, n, r, z0, z1, ri, alto = 0.4) => d.engrane(m, n, r, z0, z1, [0, 0], ri, { alto }),
  rodamiento: (d, m, r, ri, z0, z1) => d.rodamiento(r, ri, z0, z1),
  pernos: (d, m, n, radio, z, eje = '+z', r = 0.5) => {
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; d.perno([Math.cos(a) * radio, Math.sin(a) * radio, z], eje, r, m); }
    return d;
  },
};
// materiales: la paleta del vehiculo. Cada uno tiene la suya, para que sus colores no se mezclen.
export const formaCon = (materiales) => par((figuras, opciones = {}) => {
  const d = new Moto();
  for (const [figura, material, ...resto] of figuras) FIGURAS[figura](d, materiales[material], ...resto);
  return Object.assign(d, opciones);
});
export const sfForma = formaCon(F);
