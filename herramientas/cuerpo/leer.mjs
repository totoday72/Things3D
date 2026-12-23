// Lee los modelos anatomicos abiertos y los deja como numeros sueltos: node leer.mjs TRABAJO
// TRABAJO/node_modules tiene los paquetes instalados con npm (ver LEEME.md). Escribe TRABAJO/{svs,om,of}/ y manifest.json.
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
import { pathToFileURL } from 'url';

const trabajo = path.resolve(process.argv[2]);
const pedir = createRequire(path.join(trabajo, 'package.json'));
const traer = async (n) => import(pathToFileURL(pedir.resolve(n)));
const { NodeIO } = await traer('@gltf-transform/core');
const { ALL_EXTENSIONS } = await traer('@gltf-transform/extensions');
const { MeshoptDecoder } = await traer('meshoptimizer');
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const paquete = (n) => path.join(trabajo, 'node_modules', n);

function guardar(carpeta, piezas) {
  const d = path.join(trabajo, carpeta), meta = [], P = [], I = [];
  fs.mkdirSync(d, { recursive: true });
  let po = 0, ii = 0;
  for (const { name, p, i } of piezas) {
    meta.push({ name, v: p.length / 3, t: i.length / 3, po, io: ii });
    po += p.length; ii += i.length;
    P.push(Buffer.from(Float32Array.from(p).buffer)); I.push(Buffer.from(Uint32Array.from(i).buffer));
  }
  fs.writeFileSync(path.join(d, 'p.bin'), Buffer.concat(P));
  fs.writeFileSync(path.join(d, 'i.bin'), Buffer.concat(I));
  fs.writeFileSync(path.join(d, 'm.json'), JSON.stringify(meta));
  console.log(carpeta, meta.length, 'mallas');
}

const mover = (w, e) => [0, 1, 2].map((k) => w[k] * e[0] + w[4 + k] * e[1] + w[8 + k] * e[2] + w[12 + k]);

// Hombre: cada archivo trae muchas estructuras juntas; el numero de cada vertice dice de cual es.
const raiz = path.join(paquete('@authorod/svitylo-3d-anatomy-data'), 'releases/1.2.0');
const manifiesto = JSON.parse(fs.readFileSync(path.join(raiz, 'manifest.json')));
fs.writeFileSync(path.join(trabajo, 'manifest.json'), JSON.stringify(manifiesto));
const nombre = new Map(manifiesto.structures.flatMap((s) => (s.meshes ?? []).map((k) => [k, s.id])));
const hombre = [];
for (const c of manifiesto.chunks) {
  const nodo = (await io.read(path.join(raiz, c.files.standard.path))).getRoot().listNodes()[0];
  const w = nodo.getWorldMatrix(), pr = nodo.getMesh().listPrimitives()[0];
  const a = pr.getAttribute('POSITION'), id = pr.getAttribute('_ID'), ix = pr.getIndices();
  const grupos = new Map(), lugar = [], dueno = [], e = [], u = [];
  for (let v = 0; v < a.getCount(); v++) {
    const k = id.getElement(v, u)[0];
    if (!grupos.has(k)) grupos.set(k, { p: [], i: [] });
    const g = grupos.get(k);
    dueno[v] = k; lugar[v] = g.p.length / 3;
    g.p.push(...mover(w, a.getElement(v, e)));
  }
  for (let n = 0; n < ix.getCount(); n++) { const v = ix.getScalar(n); grupos.get(dueno[v]).i.push(lugar[v]); }
  for (const [k, g] of grupos) hombre.push({ name: (nombre.has(k) && k >= c.meshStart) ? nombre.get(k) : nombre.get(k + c.meshStart), ...g });
}
guardar('svs', hombre);

// Hombre y mujer de open-anatomy-3d: de comparar los dos sale como se adapta un cuerpo al otro.
for (const [carpeta, archivo] of [['om', 'anatomy-male.glb'], ['of', 'anatomy-female.glb']]) {
  const piezas = [];
  for (const nodo of (await io.read(path.join(paquete('open-anatomy-3d'), 'models', archivo))).getRoot().listNodes()) {
    if (!nodo.getMesh()) continue;
    const w = nodo.getWorldMatrix(), p = [], i = [], e = [];
    for (const pr of nodo.getMesh().listPrimitives()) {
      const a = pr.getAttribute('POSITION'), ix = pr.getIndices(), base = p.length / 3;
      for (let v = 0; v < a.getCount(); v++) p.push(...mover(w, a.getElement(v, e)));
      for (let n = 0; n < ix.getCount(); n++) i.push(ix.getScalar(n) + base);
    }
    piezas.push({ name: nodo.getName() || nodo.getMesh().getName(), p, i });
  }
  guardar(carpeta, piezas);
}
