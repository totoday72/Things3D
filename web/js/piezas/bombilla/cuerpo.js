// Casquillo E27, carcasa, copa de aluminio y difusor de la bombilla.
import * as THREE from 'three';
import { circulo, conHuecos, hueco, polar, rad } from './../moto/forma.js';
import { impreso, texto } from './../taller.js';
import { CAPAS, F, Foco, P, SALIDAS, TORNILLOS, perfilCarcasa, radioCarcasa } from './medidas.js';

export function focoCasquillo() {
  const d = new Foco();
  d.tornoSuave(F.niquel, [[1.02, 0.42], [1.12, 0.46], [1.18, 0.56], [1.21, 0.66]], [0, 0, 0], 'y', 64);
  d.rosca(F.niquel, 1.255, 0.05, 0.66, 2.3);
  d.tornoSuave(F.niquel, [[1.255, 2.3], [1.32, 2.36], [1.335, 2.42], [1.335, 2.66], [1.32, 2.7]], [0, 0, 0], 'y', 64);
  d.torno(F.niquel, [[1.32, 2.7], [1.28, 2.7], [1.28, 2.4]], [0, 0, 0], 'y', 64);
  // Puntos de engaste que lo aprietan contra el cuello de plastico.
  for (let i = 0; i < 12; i++) {
    const [x, z] = polar(1.338, i / 12 * Math.PI * 2);
    d.geo(P.oscuroMetal, new THREE.CylinderGeometry(0.045, 0.045, 0.012, 14).rotateZ(Math.PI / 2), [x, 2.54, z], [0, -i * 30, 0]);
  }
  return d.paredes(1.28, 0.45, 2.7, 0.1);
}

export function focoAislador() {
  const d = new Foco();
  d.torno(F.aislador, [[0.2, 0.06], [0.52, 0.06], [0.62, 0.12], [1.04, 0.42], [1.13, 0.52], [1.1, 0.6], [0.9, 0.6], [0.55, 0.4], [0.2, 0.36], [0.2, 0.06]], [0, 0, 0], 'y', 64);
  return d.paredes(1.0, 0.06, 0.6, 0.3);
}

export function focoContacto() {
  const d = new Foco();
  d.torno(F.niquel, [[0.13, 0.055], [0.13, 0], [0.4, 0], [0.47, 0.03], [0.48, 0.055], [0.13, 0.055]], [0, 0, 0], 'y', 48);
  return d;
}

export function focoRemache() {
  const d = new Foco();
  d.tornoSuave(F.niquel, [[0, -0.07], [0.12, -0.065], [0.22, -0.035], [0.25, 0]], [0, 0, 0], 'y', 40);
  d.torno(F.niquel, [[0.25, 0], [0.12, 0], [0.12, 0.4], [0.07, 0.42], [0.07, 0.1]], [0, 0, 0], 'y', 32);
  return d;
}

const marcado = () => impreso('foco-marcado', 1400, 560, (c, w, h) => {
  const g = '#6a7177';
  texto(c, 'THINGS3D', w / 2, 90, 104, g, { alinear: 'center', peso: 700 });
  texto(c, 'LED A60   9 W   E27', w / 2, 205, 70, g, { alinear: 'center' });
  texto(c, '100-240 V~  50/60 Hz  90 mA', w / 2, 292, 54, g, { alinear: 'center', peso: 400 });
  texto(c, '806 lm   2700 K   IRC 80', w / 2, 365, 54, g, { alinear: 'center', peso: 400 });
  texto(c, 'No apta para regulador de intensidad', w / 2, 438, 44, g, { alinear: 'center', peso: 400 });
}, { transparent: true, depthWrite: false, roughness: 0.6 });

export function focoCarcasa() {
  const d = new Foco();
  const fuera = perfilCarcasa();
  d.tornoSuave(F.carcasa, fuera, [0, 0, 0], 'y', 96);
  const dentro = fuera.filter(([, y]) => y <= 6.12).map(([r, y]) => [r - 0.12, y]);
  d.tornoSuave(F.carcasa, dentro, [0, 0, 0], 'y', 96);
  const [rd] = dentro.at(-1);
  d.torno(F.carcasa, [[2.94, 6.38], [2.83, 6.38], [2.83, 6.12], [rd, 6.12]], [0, 0, 0], 'y', 96);
  // Cuello que entra en el casquillo.
  d.torno(F.carcasa, [[1.42, 2.74], [1.18, 2.74], [1.18, 2.4]], [0, 0, 0], 'y', 64);
  d.rosca(F.carcasa, 1.15, 0.03, 0.95, 2.4);
  d.torno(F.carcasa, [[1.15, 0.95], [1.06, 0.95], [1.06, 2.74], [1.3, 2.74]], [0, 0, 0], 'y', 64);
  // Rieles donde corre la tarjeta.
  for (const s of [-1, 1]) for (const z of [-0.45, -0.15]) d.caja(F.carcasa, [0.12, 1.2, 0.07], [s * 0.96, 2.1, z]);
  // Datos impresos, pegados a la curva.
  const tramo = Array.from({ length: 24 }, (_, i) => { const y = 3.75 + i / 23 * 2; return new THREE.Vector2(radioCarcasa(y) + 0.006, y); });
  d.geo(marcado(), new THREE.LatheGeometry(tramo, 40, rad(-42), rad(110)));
  return d.paredes(1.9, 2.75, 6.3, 0.3);
}

export function focoFunda() {
  const d = new Foco();
  const fuera = [[1.17, 2.86], [1.25, 3.4], [1.46, 4.0], [1.8, 4.9], [2.06, 5.6]];
  d.tornoSuave(F.funda, fuera, [0, 0, 0], 'y', 64);
  d.tornoSuave(F.funda, fuera.map(([r, y]) => [r - 0.07, y]), [0, 0, 0], 'y', 64);
  d.torno(F.funda, [[1.1, 2.86], [1.17, 2.86]], [0, 0, 0], 'y', 64);
  d.torno(F.funda, [[1.99, 5.6], [2.12, 5.6], [2.12, 5.65], [1.99, 5.65], [1.99, 5.6]], [0, 0, 0], 'y', 64);
  return d.paredes(1.5, 2.9, 5.6, 0.12);
}

export function focoCopa() {
  const d = new Foco();
  const lado = [];
  for (let i = 0; i <= 24; i++) { const y = 3.5 + i / 24 * 2.36; lado.push([radioCarcasa(y) - 0.14, y]); }
  const [r] = lado.at(-1);
  d.tornoSuave(F.aluminio, [...lado, [r + 0.02, 5.94], [r - 0.06, CAPAS.copa]], [0, 0, 0], 'y', 96);
  d.tornoSuave(F.aluminio, lado.map(([q, y]) => [q - 0.08, y]), [0, 0, 0], 'y', 96);
  d.torno(F.aluminio, [[lado[0][0], 3.5], [lado[0][0] - 0.08, 3.5]], [0, 0, 0], 'y', 96);
  d.placa(F.aluminio, conHuecos(circulo(r - 0.05), hueco(0.72), ...TORNILLOS.map(([x, y]) => hueco(0.1, x, y))), CAPAS.copa - 0.08, CAPAS.copa, 0, 48);
  // Cuellos roscados para los tornillos.
  for (const [x, y] of TORNILLOS) d.torno(F.aluminio, [[0.1, 5.92], [0.1, 5.7], [0.16, 5.7], [0.16, 5.92]], [x, 0, -y], 'y', 24);
  return d.paredes(2.1, 3.5, 5.9, 0.15, 5.95);
}

export function focoSilicona() {
  const d = new Foco();
  d.aro(F.silicona, 2.77, 0.045, [0, 6.17, 0], 'y', 96);
  return d.paredes(2.77, 6.13, 6.21, 0.09);
}

export function focoDifusor() {
  const d = new Foco();
  const domo = [];
  for (let i = 0; i < 16; i++) { const t = 1 - i / 16; domo.push([3 - 0.07 * t * t, 8 - 1.61 * t]); }
  for (let i = 0; i <= 48; i++) { const a = rad(90 * i / 48); domo.push([Math.max(0, Math.cos(a) * 3), 8 + Math.sin(a) * 3.2]); }
  const [r, y] = domo[0];
  d.tornoSuave(F.difusor, domo, [0, 0, 0], 'y', 96);
  d.torno(F.difusor, [[r, y], [2.78, y], [2.78, 6.2], [2.68, 6.2], [2.68, y]], [0, 0, 0], 'y', 96);
  d.paredes(2.7, 6.3, 9.6, 0.2, 10.9);
  d.encender = (grupo) => {
    const [malla] = grupo.children;
    const luz = new THREE.PointLight('#ffd49a', 0, 40, 1.4);
    luz.position.y = 0.5;
    grupo.add(luz);
    return (si) => {
      brillo(malla.material, si, '#ffcf8f', 0.95);
      luz.intensity = si ? 45 : 0;
    };
  };
  return d;
}

export function brillo(material, si, color, fuerza) {
  material.userData.luz = si;
  material.emissive.set(si ? color : '#000000');
  material.emissiveIntensity = si ? fuerza : 1;
}

// ---------- Lo que sostiene cada modelo ----------
// Portalamparas de porcelana en corte, para que se vea el casquillo.
export function focoPortalamparas() {
  const d = new Foco();
  const desde = rad(112), largo = rad(200);
  const corte = (material, perfil) => {
    for (let i = 0; i < perfil.length; i++) {
      const par = [perfil[i], perfil[(i + 1) % perfil.length]].map(([r, y]) => new THREE.Vector2(r, y));
      d.geo(material, new THREE.LatheGeometry(par, 56, desde, largo));
    }
    const cara = new THREE.Shape(perfil.map(([r, y]) => new THREE.Vector2(r, y)));
    for (const a of [desde, desde + largo]) d.geo(material, new THREE.ShapeGeometry(cara), [0, 0, 0], [0, a * 180 / Math.PI - 90, 0]);
  };
  corte(F.porcelana, [[0.7, -1.2], [2.3, -1.2], [2.2, 1.7], [2.05, 1.95], [1.62, 1.95], [1.5, 1.7], [1.5, -0.35], [0.7, -0.35]]);
  corte(P.laton, [[1.4, 0.1], [1.49, 0.1], [1.49, 1.75], [1.4, 1.75]]);
  d.torno(F.porcelana, [[0, -1.2], [2.9, -1.2], [3.1, -1.35], [3.2, -1.9], [3.1, -2.05], [0, -2.05]], [0, 0, 0], 'y', 72);
  // Lengueta que toca el contacto central, y sus bornes.
  d.tubo(P.laton, [[0, -0.09, 0], [-0.25, -0.12, -0.1], [-0.7, -0.3, -0.3], [-1.2, -0.5, -0.5], [-1.3, -1.1, -0.55]], 0.06, 40, 8);
  d.cil(P.laton, 0.3, 0.05, [0, -0.095, 0], 'y', 24);
  for (const x of [-1.3, 1.3]) d.tornillo([x, -1.17, 0.9], 'y', 0.26);
  d.caja(P.laton, [0.5, 0.08, 1.0], [-1.3, -1.2, 0.5]).caja(P.laton, [0.5, 0.08, 1.0], [1.3, -1.2, 0.5]);
  // Cable de alimentacion
  d.tubo(P.negroMate, [[0, -1.7, -3.1], [0.3, -1.75, -4], [1.4, -1.83, -5.2], [3.4, -1.85, -6]], 0.2, 50, 12);
  return d;
}

// Prensa que sostiene la tarjeta por el borde de abajo.
export function focoPrensa() {
  const d = new Foco();
  d.suave(P.oscuroMetal, [3.6, 0.3, 2.4], [0, 0.15, -0.3], 0.1);
  for (const x of [-1.15, 1.15]) {
    d.suave(P.gris, [0.35, 2.4, 0.5], [x, 1.45, -0.3], 0.05);
    d.suave(P.negroMate, [0.34, 0.6, 0.4], [x * 0.84, 2.3, -0.3], 0.04);
    d.cil(P.aceroPulido, 0.08, 0.7, [x * 1.35, 2.3, -0.3], 'x', 16);
    d.cil(P.aceroPulido, 0.2, 0.16, [x * 1.66, 2.3, -0.3], 'x', 20);
  }
  return d;
}

// Aro con patas para trabajar la placa de LEDs a la altura de la vista.
export function focoAro() {
  const d = new Foco();
  d.torno(P.oscuroMetal, [[1.72, 3.7], [1.95, 3.7], [1.95, 3.9], [1.72, 3.9], [1.72, 3.7]], [0, 0, 0], 'y', 64);
  for (const a of [30, 150, 270]) {
    const [x, z] = polar(1.84, rad(a)), [x2, z2] = polar(2.5, rad(a));
    d.tubo(P.oscuroMetal, [[x, 3.75, z], [x2, 2.6, z2]], 0.1, 12, 12);
    d.cil(P.negroMate, 0.2, 0.12, [x2, 2.56, z2], 'y', 20);
  }
  return d;
}
