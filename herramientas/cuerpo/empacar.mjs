// Reduce, cuantiza y comprime las mallas: node empacar.mjs TRABAJO DESTINO
// Un archivo por grupo: largo del encabezado (u32), encabezado JSON y los datos de meshoptimizer.
import fs from 'fs';
import path from 'path';
import { pathToFileURL } from 'url';

const [trabajo, destino] = process.argv.slice(2);
const { MeshoptEncoder, MeshoptSimplifier } = await import(pathToFileURL(path.join(trabajo, 'node_modules/meshoptimizer/index.js')));
await MeshoptEncoder.ready;
await MeshoptSimplifier.ready;

// Parte de los triangulos que se conserva y minimo por pieza. Lo que no esta queda completo.
const REDUCIR = { musculos: [0.26, 320], arterias: [0.55, 120], venas: [0.75, 120], ganglios: [0.4, 60], organos: [0.36, 1500], nervios: [0.85, 120] };
const CM = 100;
const alinear = (n) => (n + 3) & ~3;

for (const sexo of ['hombre', 'mujer', 'ampliado']) {
  const d = path.join(trabajo, 'salida', sexo);
  const meta = JSON.parse(fs.readFileSync(path.join(d, 'm.json')));
  const abrir = (n, T) => { const b = fs.readFileSync(path.join(d, n)); return new T(b.buffer, b.byteOffset, b.length / 4); };
  const P = abrir('p.bin', Float32Array);
  const I = abrir('i.bin', Uint32Array);
  fs.mkdirSync(path.join(destino, sexo), { recursive: true });
  for (const grupo of new Set(meta.map((m) => m.grupo))) {
    const piezas = meta.filter((m) => m.grupo === grupo).map((m) => {
      let i = I.slice(m.io * 3, (m.io + m.t) * 3);
      const p = P.slice(m.po * 3, (m.po + m.v) * 3).map((x) => x * CM);
      const [parte, minimo] = REDUCIR[grupo] ?? [];
      if (parte && m.t > minimo) {
        const fijos = new Uint8Array(m.v);
        for (const v of m.fijos ?? []) fijos[v] = 1;        // los pliegues, donde un triangulo largo se saldria de la piel
        i = MeshoptSimplifier.simplifyWithAttributes(i, p, 3, new Float32Array(m.v), 1, [0], fijos, Math.max(minimo, Math.round(m.t * parte)) * 3, 0.05, ['ErrorAbsolute'])[0];
      }
      const [orden, unicos] = MeshoptEncoder.reorderMesh(i, true, true);
      const q = new Float32Array(unicos * 3);
      orden.forEach((n, v) => { if (n !== 0xffffffff) q.set(p.subarray(v * 3, v * 3 + 3), n * 3); });
      return { clave: m.clave, p: q, i };
    });
    const min = [Infinity, Infinity, Infinity], max = [-Infinity, -Infinity, -Infinity];
    for (const { p } of piezas) p.forEach((x, k) => { min[k % 3] = Math.min(min[k % 3], x); max[k % 3] = Math.max(max[k % 3], x); });
    const paso = Math.max(...max.map((x, k) => x - min[k])) / 65535;
    const datos = [];
    let lugar = 0;
    const guardar = (b) => { const r = [lugar, b.length]; datos.push(b, Buffer.alloc(alinear(b.length) - b.length)); lugar += alinear(b.length); return r; };
    const lista = piezas.map(({ clave, p, i }) => {
      const v = p.length / 3;
      const q = new Uint16Array(v * 4);
      for (let n = 0; n < v; n++) for (let k = 0; k < 3; k++) q[n * 4 + k] = Math.round((p[n * 3 + k] - min[k]) / paso);
      return [clave, v, i.length, ...guardar(MeshoptEncoder.encodeVertexBuffer(new Uint8Array(q.buffer), v, 8)),
        ...guardar(MeshoptEncoder.encodeIndexBuffer(new Uint8Array(i.buffer, i.byteOffset, i.byteLength), i.length, 4))];
    });
    let cabeza = Buffer.from(JSON.stringify({ min, paso, piezas: lista }));
    cabeza = Buffer.concat([cabeza, Buffer.alloc(alinear(cabeza.length) - cabeza.length, 32)]);
    const largo = Buffer.alloc(4);
    largo.writeUInt32LE(cabeza.length);
    const archivo = Buffer.concat([largo, cabeza, ...datos]);
    fs.writeFileSync(path.join(destino, sexo, `${grupo}.bin`), archivo);
    console.log(sexo, grupo, piezas.length, piezas.reduce((s, x) => s + x.i.length / 3, 0), (archivo.length / 1024).toFixed(0) + ' KB');
  }
}
