// Ruedas, frenos y transmision final. Centro de la rueda en el origen, eje z.
import * as THREE from 'three';
import { Moto, P, contorno, rect, circulo, hueco, conHuecos, polar, correa, rad, grados, EJE_TRASERO, CIGUENAL } from './forma.js';

const RIN = 21.4;                       // radio del asiento de la llanta, 17 pulgadas

// Rin de aleacion fundida, de diez rayos.
export function rin(delantero) {
  const d = new Moto(); d.redonda = true;
  const a = delantero ? 2 : 2.4;
  d.torno(P.rin, [[19.6, -a], [22.6, -a - 0.2], [22.6, -a + 0.2], [21.4, -a + 0.5], [20.5, -0.8], [20.5, 0.8], [21.4, a - 0.5], [22.6, a - 0.2], [22.6, a + 0.2],
    [19.6, a], [18.8, a - 0.9], [18.8, -a + 0.9], [19.6, -a]], [0, 0, 0], 'z', 96);
  for (let i = 0; i < 10; i++) { // cinco pares de rayos delgados, cada par nace junto en la maza
    const lado = i % 2 ? 1 : -1, eje = Math.floor(i / 2) * 72 + 90;
    const p = polar(7, rad(lado * 9)), q = polar(19.4, rad(lado * 18)), l = Math.hypot(q[0] - p[0], q[1] - p[1]);
    d.en([0, 0, 0], [0, 0, eje], (b) => b.en([...p, 0], [0, 0, grados(Math.atan2(q[1] - p[1], q[0] - p[0]))], (r) => {
      r.extr(P.rin, contorno([[-0.6, -1.15], [3, -0.75], [l - 2, -0.6], [l, -1.3], [l, 1.3], [l - 2, 0.6], [3, 0.75], [-0.6, 1.15]], 0.5), -0.95, 0.95, 0.35);
    }));
  }
  const m = delantero ? 1 : -1;         // tambor de freno a la izquierda adelante, a la derecha atras
  const z = (v) => -m * v;
  const orden = (p) => (m > 0 ? [...p].reverse() : p);
  d.torno(P.rin, orden([[6.5, z(0)], [7.6, z(0)], [7.6, z(4.6)], [6.5, z(4.6)], [6.5, z(0)]]), [0, 0, 0], 'z', 56);  // tambor de 130 mm
  d.buje(P.rin, 7.6, 2.2, -0.6, 0.6).buje(P.acero, 6.55, 6.45, Math.min(z(0.6), z(4.6)), Math.max(z(0.6), z(4.6)));
  d.buje(P.rin, 3.2, 2.1, Math.min(z(0), z(-4.4)), Math.max(z(0), z(-4.4)));
  if (!delantero) { // asientos de los cuatro amortiguadores
    d.buje(P.rin, 6.6, 5.9, -4.2, 0);
    for (let i = 0; i < 4; i++) d.caja(P.rin, [2.6, 0.5, 3.4], [...polar(4.6, rad(45 + i * 90)), -2.1], [0, 0, 45 + i * 90]);
  }
  d.cil(P.negro, 0.35, 2.4, [...polar(18.2, rad(18)), 0], 'z', 10);
  return d;
}

export function camara(r, ancho) { const d = new Moto(); d.redonda = true; d.geo(P.hule, new THREE.TorusGeometry(r, ancho, 14, 72)); return d.en([0, 0, 0], [0, 0, 18], (q) => q.cil(P.zinc, 0.38, 4, [r - ancho - 1.2, 0, 0], 'x', 12).cil(P.negro, 0.48, 0.9, [r - ancho - 3.4, 0, 0], 'x', 12)); }

// Llanta con bloques de dibujo. R: radio exterior; w: ancho.
export function llanta(R, w, trasera) {
  const d = new Moto(); d.redonda = true;
  const perfil = [], n = 22, alto = R - RIN;
  for (let i = 0; i <= n; i++) { // de un talon al otro, por fuera
    const a = rad(-118 + 236 * i / n);
    perfil.push([RIN + alto * 0.44 + Math.cos(a) * alto * (Math.cos(a) > 0 ? 0.53 : 0.9), Math.sin(a) * w / 2]);
  }
  d.tornoSuave(P.hule, perfil, [0, 0, 0], 'z', 96);
  d.tornoSuave(P.hule, perfil.map(([r, z]) => [r - 0.25, z * 0.88]).reverse(), [0, 0, 0], 'z', 72);
  const dientes = trasera ? 56 : 64;
  for (let i = 0; i < dientes; i++) {
    const a = i / dientes * 360;
    d.en([0, 0, 0], [0, 0, a], (q) => {
      const L = 2 * Math.PI * R / dientes;
      if (trasera) for (const s of [-1, 1]) {
        q.caja(P.hule, [0.5, L * 0.72, w * 0.17], [R - 0.12, s * L * 0.1, s * w * 0.1], [s * 18, 0, 0]);
        q.caja(P.hule, [0.5, L * 0.62, w * 0.2], [R - 0.62, 0, s * w * 0.31], [0, -s * 32, 0]);
      } else {
        for (const s of [-1, 1]) q.caja(P.hule, [0.4, L * 0.66, w * 0.17], [R - 0.5, s * L * 0.2, s * w * 0.29], [s * 24, -s * 28, 0]);
      }
    });
  }
  if (!trasera) for (const z of [-0.75, 0, 0.75]) d.buje(P.hule, R + 0.12, R - 0.6, z - 0.27, z + 0.27);
  return d;
}

export function espaciador(l) { return new Moto().buje(P.acero, 1.05, 0.75, -l / 2, l / 2); }

export function platoFreno(m) { // m: lado del tambor (+1 derecha)
  const d = new Moto(); d.redonda = true;
  const z = (a, b) => [Math.min(m * a, m * b), Math.max(m * a, m * b)];
  d.extr(P.plata, conHuecos(circulo(7.5), hueco(0.75), hueco(0.7, 0, 5.2)), ...z(4.7, 5.2), 0.1, 40);
  d.buje(P.plata, 7.5, 6.9, ...z(5.2, 5.5)).buje(P.plata, 2, 0.75, ...z(5.2, 6.4)).buje(P.plata, 1.3, 0.7, ...z(3.6, 6.2), [0, 5.2]);
  for (let i = 0; i < 6; i++) d.caja(P.plata, [4.2, 0.35, 0.5], [...polar(4.4, rad(i * 60)), m * 5.3], [0, 0, i * 60]);
  d.cil(P.acero, 0.7, 1.8, [0, -5.2, m * 3.8], 'z', 16);
  return d.suave(P.plata, [3, 1.8, 1.1], [-6.2, -3.4, m * 5.6], 0.3, [0, 0, 30]); // toma del brazo de reaccion
}
export function zapatas(m) {
  const d = new Moto();
  for (const g of [0, 180]) d.en([0, 0, 0], [0, 0, g], (q) => {
    const arco = (r1, r0, a) => { const s = new THREE.Shape(); s.absarc(0, 0, r1, rad(-a), rad(a), false); s.absarc(0, 0, r0, rad(a), rad(-a), true); s.closePath(); return s; };
    const z0 = m > 0 ? 1.3 : -4.1;
    q.extr(P.balata, arco(6.4, 6, 58), z0, z0 + 2.8, 0, 30).extr(P.aluminio, arco(6, 5.6, 66), z0, z0 + 2.8, 0, 30).extr(P.aluminio, arco(5.7, 4.6, 70), z0 + 1.1, z0 + 1.7, 0, 30);
  });
  return d;
}
export function resorteFreno(m) {
  return new Moto().en([-2.4, 0, m * 2.7], [0, 0, -90], (d) => d.resorte(P.oscuroMetal, 0.42, 0.6, 4.2, 9, 0.1).cil(P.oscuroMetal, 0.1, 1.4, [0.35, 0.2, 0], 'y', 8).cil(P.oscuroMetal, 0.1, 1.4, [0.35, 4.6, 0], 'y', 8));
}
export function levaFreno(m) { return new Moto().cil(P.aceroPulido, 0.66, 5.4, [0, 5.2, m * 5], 'z', 20).suave(P.aceroPulido, [2, 1.05, 1.8], [0, 5.2, m * 2.6], 0.3).engrane(P.aceroPulido, 20, 0.62, m * 7.2 - 0.4, m * 7.2 + 0.4, [0, 5.2], 0.2, { alto: 0.12 }); }
export function palancaFreno(m, giro) {
  return new Moto().en([0, 5.2, m * 7.2], [0, 0, giro], (d) => {
    d.extr(P.zinc, conHuecos(contorno([[-1.1, -1.1], [1.1, -1.1], [0.75, 7], [-0.75, 7]], 0.8), hueco(0.62), hueco(0.4, 0, 6)), -0.3, 0.3, 0.05).perno([1.1, 0.9, 0], '+x', 0.32);
  });
}
export function indicadorFreno(m) { return new Moto().en([0, 5.2, m * 6.6], [0, 0, 40], (d) => d.extr(P.acero, conHuecos(contorno([[-1, -1], [1, -1], [0.3, 2.9], [-0.3, 2.9]], 0.6), hueco(0.64)), -0.07, 0.07)); }

export function ejeRueda(largo) {
  const d = new Moto();
  d.cil(P.zinc, 0.6, largo, [0, 0, 0], 'z', 20).cil(P.zinc, 1.15, 0.8, [0, 0, largo / 2], 'z', 6);
  for (let i = 0; i < 8; i++) d.aro(P.zinc, 0.59, 0.05, [0, 0, -largo / 2 + 0.2 + i * 0.25], 'z', 14);
  return d;
}
export function tuerca(r = 1.05) { const d = new Moto(); return d.extr(P.zinc, conHuecos(contorno(Array.from({ length: 6 }, (_, i) => polar(r, i * Math.PI / 3)), 0.12), hueco(0.58)), 0, 0.95).buje(P.zinc, r * 1.15, 0.6, -0.14, 0).buje(P.azul, 0.72, 0.55, 0.9, 1.1); }

// Velocimetro: engranes dentro del plato delantero
export function engraneVel() { const d = new Moto(); d.redonda = true; return d.engrane(P.plastico, 28, 1.9, 0, 0.7, [0, 0], 0.8, { alto: 0.2 }); }
export function sinfinVel() { const d = new Moto(); d.cil(P.aceroPulido, 0.3, 3, [0, 0, 0], 'y', 12); for (let i = 0; i < 6; i++) d.aro(P.aceroPulido, 0.38, 0.09, [0, -1.2 + i * 0.26, 0], 'y', 16); return d; }
export function guardapolvoMaza() { const d = new Moto(); d.redonda = true; return d.torno(P.plastico, [[1.1, 0], [3.3, 0], [3.3, 0.8], [2.2, 1.3], [1.1, 1.3], [1.1, 0]], [0, 0, 0], 'z', 36); }

// ---------- Transmision final ----------
export function amortiguadorMaza() { return new Moto().en([0, 0, 0], [0, 0, 0], (d) => { const s = new THREE.Shape(); s.absarc(0, 0, 5.7, rad(-33), rad(33), false); s.absarc(0, 0, 3.3, rad(33), rad(-33), true); s.closePath(); d.extr(P.hule, s, -4, -0.8, 0.3); }); }
export function portaCorona() {
  const d = new Moto(); d.redonda = true;
  d.extr(P.fundicion, conHuecos(circulo(6.4), hueco(2.1)), -5.2, -4.5, 0.1, 36).buje(P.fundicion, 2.9, 2.1, -6.6, -5.2);
  for (let i = 0; i < 4; i++) { const a = i * 90; d.caja(P.fundicion, [2.3, 0.8, 3.2], [...polar(4.5, rad(a)), -3], [0, 0, a]).cil(P.fundicion, 0.95, 0.6, [...polar(4.9, rad(a + 45)), -5.3], 'z', 16); }
  return d;
}
export function corona() {
  const d = new Moto(); d.redonda = true;
  d.engrane(P.acero, 42, 8.5, -6.95, -6.4, [0, 0], 7.4, { alto: 0.75, recto: false });
  d.extr(P.acero, conHuecos(circulo(7.6), hueco(3.2), ...[0, 1, 2, 3].flatMap((i) => [hueco(0.45, ...polar(4.9, rad(45 + i * 90))), hueco(1.15, ...polar(5.6, rad(i * 90)))])), -6.95, -6.4, 0, 36);
  for (let i = 0; i < 4; i++) d.perno([...polar(4.9, rad(45 + i * 90)), -6.95], '-z', 0.55);
  return d;
}
export function cadenaFinal() {
  const a = EJE_TRASERO, b = [CIGUENAL[0] - 12.6, CIGUENAL[1] + 0.1];
  return new Moto().cadena(P.acero, correa(a, 8.5, b, 2.85), 114, -6.68, 0.95, 0.98, 0.39);
}
export function eslabon() {
  const d = new Moto(), s = () => conHuecos(contorno([[-1.1, -0.49], [1.1, -0.49], [1.1, 0.49], [-1.1, 0.49]], 0.48));
  d.extr(P.oro, s(), -0.75, -0.64).extr(P.oro, s(), 0.64, 0.75);
  return d.cil(P.aceroPulido, 0.2, 1.6, [-0.635, 0, 0], 'z', 12).cil(P.aceroPulido, 0.2, 1.6, [0.635, 0, 0], 'z', 12);
}
export function tensorCadena(s) {
  const d = new Moto();
  d.extr(P.zinc, conHuecos(rect(3, 3.4, 0.4), hueco(0.62)), Math.min(s * 11.4, s * 11.7), Math.max(s * 11.4, s * 11.7));
  return d.cil(P.zinc, 0.32, 5.4, [-3.6, 0, s * 10.6], 'x', 12).cil(P.zinc, 0.6, 0.5, [-3.2, 0, s * 10.6], 'x', 6).cil(P.zinc, 0.6, 0.5, [-3.9, 0, s * 10.6], 'x', 6).caja(P.zinc, [0.6, 1.2, 1.2], [-0.9, 0, s * 11]);
}
export function brazoReaccion() { const d = new Moto(), L = 17.9; d.extr(P.cuadro, conHuecos(contorno([[-L - 1, -1.1], [1, -1.1], [1, 1.1], [-L - 1, 1.1]], 1), hueco(0.45), hueco(0.45, -L, 0)), -0.25, 0.25, 0.05); return d.perno([0, 0, 0.25], '+z', 0.45).perno([-L, 0, 0.25], '+z', 0.45); }
