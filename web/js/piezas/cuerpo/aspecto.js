// Materiales del cuerpo: color, brillo y textura de cada tejido.
import * as THREE from 'three';
import { pintable } from '../pintura.js';

const tela = (color, opciones = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.5, metalness: 0, side: THREE.DoubleSide, ...opciones });
const vidrio = (color, opacity, opciones = {}) => tela(color, { transparent: true, opacity, depthWrite: false, roughness: 0.15, ...opciones });

const HUESO = tela('#e6d8b8', { roughness: 0.68 });
const CARTILAGO = tela('#c9d8d6', { roughness: 0.35 });
const MUSCULO = Object.assign(tela('#a8372f', { roughness: 0.52 }), { userData: { fibras: true } });
const PIEL = pintable('cuerpoPiel', tela('#c68e6a', { roughness: 0.62, userData: { encima: true } }));
const PELO = pintable('cuerpoPelo', tela('#2e201a', { roughness: 0.6, userData: { encima: true } }));
const UNA = pintable('cuerpoUna', tela('#e0b09a', { roughness: 0.28, userData: { encima: true } }));
const ARTERIA = tela('#c22a25', { roughness: 0.38 });
const VENA = tela('#36539c', { roughness: 0.38 });
const NERVIO = tela('#e8c94e', { roughness: 0.5 });
const LIGAMENTO = tela('#ddd3bd', { roughness: 0.45 });

// Tonos para que las piezas vecinas de un mismo organo se distingan.
const variar = (base, claros) => claros.map((l) => { const m = base.clone(); m.color.offsetHSL(l * 0.12, 0, l); return m; });
const CORTEZA = variar(tela('#d6a094', { roughness: 0.45 }), [0, 0.05, -0.05, 0.025, -0.025, 0.075, -0.07]);
const HIGADOS = variar(tela('#7d2f27', { roughness: 0.32 }), [0, 0.07, -0.05, 0.11, 0.03, -0.02, 0.09, 0.05]);
const LOBULOS = variar(tela('#e2a48f', { roughness: 0.4 }), [0, 0.05, -0.05, 0.03, -0.03]);
const elegir = (lista, clave) => lista[[...clave.replace(/_[lr]$/, '')].reduce((s, c) => (s * 31 + c.charCodeAt(0)) % 9973, 7) % lista.length];

// Primera regla que coincide con «grupo/clave».
const REGLAS = [
  // Piel
  [/^piel\/hairs|eyelashes/, PELO], [/^piel\/unas/, UNA], [/^piel\//, PIEL], [/\/oreja$/, PIEL],
  // Ojo
  [/ojo_(vitreo)/, vidrio('#dfeef2', 0.22)], [/ojo_humor/, vidrio('#cfe8f2', 0.25)], [/ojo_(epitelio|estroma|endotelio)/, vidrio('#d6ecf2', 0.2)],
  [/ojo_conjuntiva/, vidrio('#f2d5d0', 0.28)], [/ojo_capsula/, vidrio('#f4efd8', 0.28)], [/ojo_(corteza|nucleo)/, vidrio('#efe3b4', 0.55)],
  [/ojo_retina/, tela('#d8683c', { roughness: 0.55 })], [/ojo_macula/, tela('#c9903a')], [/ojo_fovea/, tela('#8a3b20')], [/ojo_papila/, tela('#f2d9a0')],
  [/ojo_coroides/, tela('#5c2219')], [/ojo_iris/, tela('#5b7f4a', { roughness: 0.35 })], [/ojo_(esfinter|dilatador)/, MUSCULO], [/ojo_ora/, tela('#8f4a2a')],
  [/ojo_cuerpo_ciliar/, tela('#7a3a30')], [/ojo_procesos/, tela('#a0584a')], [/ojo_zonula/, tela('#e8e4d6')], [/ojo_esclera/, tela('#f1ece2', { roughness: 0.25 })],
  [/ojo_limbo/, tela('#b9c4bd')], [/ojo_canal/, tela('#4f7fa8')], [/ojo_arterias/, ARTERIA], [/ojo_venas/, VENA],
  [/iris_entero/, tela('#6b4a2c', { roughness: 0.3 })], [/pupila_entera/, tela('#0b0a0a', { roughness: 0.08 })],
  [/ojo_entero/, tela('#efe6dc', { roughness: 0.22 })],
  // Vasos y nervios dentro de cualquier organo
  [/pericardio|pleura|peritone/, vidrio('#e8c7b8', 0.3, { roughness: 0.35 })],
  [/purkinje|nodo_|haz_his|rama_(derecha|izquierda)|internodales/, tela('#f0c93a', { roughness: 0.4 })],
  [/pulmonary_vein|venas_pulmon/, ARTERIA], [/pulmonary_(artery|trunk)|arterias_pulmon/, VENA],
  [/^corazon\/.*(leaflet|valva_|cuerdas)/, tela('#ead9c2', { roughness: 0.4 })], [/^corazon\/.*(papillary)/, MUSCULO],
  [/^corazon\/.*(atrium)/, tela('#a8473c', { roughness: 0.4 })], [/^corazon\/.*(ventricle$)|corazon_entero/, tela('#a23a31', { roughness: 0.4 })],
  [/^venas\/|vein|vena_|venas_|vena_cava|sinus$|venous/, VENA], [/^arterias\/|arter|aort|trunk$/, ARTERIA],
  [/nerve|nervio|^nervios\/|cauda|filum|radicul|_root|ganglion/, NERVIO],
  // Soporte
  [/cartilage|nucleus_pulposus|epiglottis|disc_|meniscus|tarsus|troch?lea/, CARTILAGO], [/ligament|membrane|capsule|septum|fascia|retinac|aponeuro|raphe|tendin|tract_of/, LIGAMENTO],
  [/dentadura|incisor|canine|molar/, tela('#f3ecd9', { roughness: 0.2 })], [/^huesos\/.*(sinus|cells)/, vidrio('#a7c7d8', 0.5)], [/^huesos\/|malleus|incus|stapes/, HUESO],
  [/muscle|^musculos\/|diaphragm|crico_?arytenoid|arytenoid$|cricothyroid|levator|constrictor|oblique_aryt|thyro_aryt/, MUSCULO], [/^uniones\//, LIGAMENTO],
  // Encefalo y medula
  [/ventricle|aqueduct|choroid/, tela('#6d9fc4', { roughness: 0.3 })], [/dura|arachnoid|pia|falx|tentorium/, vidrio('#d9cbb8', 0.35)],
  [/callosum|fornix|commissure|capsula|peduncle|tract|lemnisc|radiat|white|funicul|column|decuss/, tela('#eee3d0', { roughness: 0.45 })],
  [/^encefalo\/.*(nucleus|nuclei|nucleos|putamen|pallid|caudate|amygdal|thalam|nigra|hippocamp|dentate|colliculus|geniculate|mamillary|claustrum|accumbens)/, tela('#a97a86', { roughness: 0.45 })],
  [/cerebro_entero/, CORTEZA[0]], [/cerebelo_entero/, tela('#c08d80', { roughness: 0.45 })], [/tronco_entero|medula_entera/, tela('#e3cdb4', { roughness: 0.45 })], [/^(encefalo|medula)\//, CORTEZA],
  // Organos
  [/oido_entero|vestibule|semicircular|scala|common_bony|organo_corti/, tela('#b9a3c9', { roughness: 0.35 })], [/tympanic/, tela('#e6d8c8', { roughness: 0.25 })], [/conducto_auditivo|auditory_tube/, tela('#d8a289', { roughness: 0.5 })],
  [/lobe_of_(right|left)_lung|pulmon_entero/, LOBULOS], [/bronch|bronquio|trachea|laringe/, tela('#d9c3b0', { roughness: 0.4 })], [/pharynx|faringe|mucosa_of_nasal|soft_palate|uvula_of_palate|cuerda_vocal/, tela('#cf7e74', { roughness: 0.32 })],
  [/gingiva|tongue/, tela('#c96d6d', { roughness: 0.35 })], [/parotid_gland|submandibular_gland|sublingual/, tela('#d8a878')], [/duct|canalicul|lacrimal_sac/, tela('#c9b37a', { roughness: 0.4 })],
  [/gallbladder/, tela('#4f8a4a', { roughness: 0.25 })], [/bile/, tela('#6f9a4c', { roughness: 0.3 })], [/segment_of_liver/, HIGADOS], [/liver/, HIGADOS[0]],
  [/pancrea/, tela('#dba862', { roughness: 0.45 })], [/spleen/, tela('#6b2a3a', { roughness: 0.32 })],
  [/estomago_(oblicua|circular|longitudinal)/, MUSCULO], [/mucosa_of_stomach/, tela('#d9776a', { roughness: 0.3 })], [/estomago_submucosa/, tela('#ecc7a8')], [/stomach|estomago/, tela('#d99a88', { roughness: 0.3 })],
  [/oesophagus/, tela('#c98878', { roughness: 0.35 })], [/duodenum/, tela('#d98d70', { roughness: 0.32 })], [/yeyuno/, tela('#dc9a86', { roughness: 0.32 })], [/ileon/, tela('#d08677', { roughness: 0.32 })],
  [/taenia/, tela('#ead2b4')], [/colon|ciego|appendix/, tela('#c98a6c', { roughness: 0.36 })], [/omentum|mesocolon/, vidrio('#e6c56a', 0.6, { roughness: 0.4 })],
  [/renal_pyramids/, tela('#9c3b34')], [/renal_papillae/, tela('#c96a5a')], [/renal_columns|renal_cortex/, tela('#8d4634', { roughness: 0.4 })], [/calices|renal_pelvis|ureter|urethra/, tela('#e2c489', { roughness: 0.38 })],
  [/kidney/, tela('#7c3027', { roughness: 0.32 })], [/suprarrenal_medula/, tela('#8a4a3c')], [/suprarenal/, tela('#dba23f', { roughness: 0.45 })],
  [/vejiga_trigono/, tela('#e59a86')], [/vejiga_mucosa/, tela('#dd8d80', { roughness: 0.3 })], [/bladder/, tela('#d3907c', { roughness: 0.36 })],
  [/utero_endometrio/, tela('#b8323a', { roughness: 0.35 })], [/utero_miometrio/, MUSCULO], [/uterus|utero/, tela('#d98a86', { roughness: 0.32 })], [/trompa/, tela('#df9d92', { roughness: 0.35 })], [/fimbrias/, tela('#cf6f74')],
  [/ovary/, tela('#ecd9c8', { roughness: 0.42 })], [/vagina/, tela('#cf8585', { roughness: 0.35 })],
  [/testis/, tela('#e8d6c6', { roughness: 0.35 })], [/epididymis/, tela('#d3a58e')], [/prostate|seminal|bulbo/, tela('#cf9a80', { roughness: 0.4 })], [/^reproductor\//, tela('#c97d74', { roughness: 0.42 })],
  [/mama_lobulo/, variar(tela('#e39a8c', { roughness: 0.4 }), [0, 0.05, -0.04])], [/mama_grasa/, vidrio('#f0cf6a', 0.32, { roughness: 0.45 })], [/mama_(conductos|senos)/, tela('#f2e2b8')], [/mama_ligamentos/, LIGAMENTO],
  [/hypothalamus/, tela('#a97a86')], [/hypophysis/, tela('#d08a6a')], [/pineal/, tela('#b5705a')], [/parathyroid/, tela('#dcae5a')], [/thyroid_gland/, tela('#a83c34', { roughness: 0.35 })], [/timo/, tela('#e0a890')],
  [/^ganglios\/|node|tonsil/, tela('#74a86a', { roughness: 0.4 })],
];

// Modelos ampliados: cada pieza con su color.
const AMPLIADO = {
  piel: { hipodermis: '#e9c65f', grasa: '#f4d97e', corpusculo_pacini: '#cbb6dc', dermis_reticular: '#e3a392', arteria: '#c22a25', vena: '#36539c', nervio: '#e2b93b', glandula_sudoripara: '#6fa7c9', conducto_sudoriparo: '#8bbcd8', dermis_papilar: '#eeb3a2', corpusculo_meissner: '#a98fc4', papila_pilosa: '#a83a3a', foliculo: '#b9785a', pelo: '#2e201a', glandula_sebacea: '#f0dc9a', musculo_erector: '#a8372f', estrato_basal: '#a5617a', melanocitos: '#4a2d1e', estrato_espinoso: '#d08c9a', estrato_granuloso: '#c0708a', estrato_lucido: '#f3dfd2', estrato_corneo: '#e8c3a2' },
  diente: { hueso_alveolar: '#dcc89c', encia: '#d9797a', ligamento: '#c9826a', cemento: '#d6b878', nervio: '#e8c94e', arteria: '#c22a25', vena: '#36539c', pulpa: '#c9545a', dentina: '#ecd69a', esmalte: '#f7f5ee' },
  hueso: { medula_amarilla: '#eac14f', arteria_nutricia: '#c22a25', endostio: '#d98d7a', hueso_compacto: '#e9dcbd', osteonas: '#d9c08a', periostio: '#c98b76', esponjoso: '#e0cda0', medula_roja: '#a8242c', linea: '#8fb7bf', corteza: '#e4d5b2', cartilago: '#bcd6d8' },
  nefrona: { arteriola_aferente: '#c22a25', glomerulo: '#d13a34', arteriola_eferente: '#d8604a', capsula_bowman: '#ecd2a0', tubulo_proximal: '#d9a441', asa_descendente: '#7fb08a', asa_ascendente: '#4f8f7a', macula_densa: '#7a4a9c', tubulo_distal: '#c9785a', conducto_colector: '#e0c25a', capilares_peritubulares: '#8a4a8c' },
  alveolos: { bronquiolo_terminal: '#dcc4b0', musculo_liso: '#a8372f', bronquiolo_respiratorio: '#e2b9a4', conductos_alveolares: '#e6b5a2', alveolos: '#eaa796', alveolos_abiertos: '#f0b9aa', neumocitos_2: '#6f9ac4', macrofago: '#7fa85a', arteriola_pulmonar: '#36539c', red_capilar: '#a03a5c', venula_pulmonar: '#c22a25' },
  vellosidad: { serosa: '#e8d8c8', musculo_longitudinal: '#a03a30', musculo_circular: '#b5483c', submucosa: '#e8bfa2', muscular_mucosa: '#a8504a', vaso_quilifero: '#7ab08a', arteriola: '#c22a25', venula: '#36539c', red_capilar: '#a84a6a', epitelio: '#e29a8c', celulas_caliciformes: '#8fc0d8', microvellosidades: '#f0b8a6', criptas: '#c97a74', celulas_paneth: '#d8443c' },
  neurona: { nucleolo: '#4a2a6a', nucleo: '#8a5fb0', reticulo: '#5a8ac0', mitocondrias: '#d8723a', soma: '#e5b56a', dendritas: '#dba95c', espinas: '#e8c98a', cono_axonico: '#d9a050', axon: '#e8c26a', mielina: '#f1e9d2', celulas_schwann: '#7a9ab8', nodos_ranvier: '#c96a4a', ramas_terminales: '#e0b562', botones: '#d08a4a', neurotransmisores: '#4aa88a', neurona_siguiente: '#b88ab0' },
  ovario: { medula: '#c9756c', arteria: '#c22a25', vena: '#36539c', corteza: '#e8c2b0', foliculos_primordiales: '#b8708a', foliculos_primarios: '#c9809a', foliculo_secundario: '#d890a8', antro: '#a8d0e0', ovulo: '#f2e2a0', zona_pelucida: '#d8b8e0', celulas_granulosas: '#c06a8a', foliculo_graaf: '#e0a0a8', cuerpo_luteo: '#eab93a', cuerpo_blanco: '#f1ece0', tunica_albuginea: '#f0e6da', epitelio_superficial: '#dca898' },
  testiculo: { tabiques: '#efe3d2', tubulos_seminiferos: '#e0aa80', leydig: '#8a5fb0', red_testicular: '#c97a6a', conductillos_eferentes: '#d9925a', cabeza_epididimo: '#d8a05a', cuerpo_epididimo: '#cf8f4e', cola_epididimo: '#c27f42', conducto_deferente: '#b8786a', arteria_testicular: '#c22a25', plexo_venoso: '#36539c', tunica_albuginea: '#f0e9de', tunica_vaginal: '#dcb0a0' },
};
const ampliados = new Map();

// Material de una pieza. archivo: carpeta y grupo, como «hombre/huesos».
export function aspectoDe(archivo, clave) {
  const [carpeta, grupo] = archivo.split('/');
  if (carpeta === 'ampliado') {
    if (!ampliados.has(clave)) {
      const nombre = clave.slice(grupo.length + 1), colores = AMPLIADO[grupo];
      const color = colores[nombre] ?? colores[nombre.replace(/_(superior|inferior)$/, '')] ?? '#d9a088';
      ampliados.set(clave, tela(color, { roughness: 0.42, ...(nombre === 'antro' ? { transparent: true, opacity: 0.6 } : {}) }));
    }
    return ampliados.get(clave);
  }
  const m = REGLAS.find(([x]) => x.test(`${grupo}/${clave}`))?.[1] ?? MUSCULO;
  return Array.isArray(m) ? elegir(m, clave) : m;
}

const RUIDO = `
float cuAzar(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float cuRuido(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(cuAzar(i),cuAzar(i+vec3(1,0,0)),f.x),mix(cuAzar(i+vec3(0,1,0)),cuAzar(i+vec3(1,1,0)),f.x),f.y),
 mix(mix(cuAzar(i+vec3(0,0,1)),cuAzar(i+vec3(1,0,1)),f.x),mix(cuAzar(i+vec3(0,1,1)),cuAzar(i+vec3(1,1,1)),f.x),f.y),f.z);}`;

// Manchas suaves en todos los tejidos; en los musculos, fibras a lo largo y tendones claros en las puntas.
// La piel, el pelo y las uñas se dibujan un centimetro mas cerca, para que tapen lo que roza la piel desde adentro.
export function texturar(material, fibras) {
  const { encima } = material.userData;
  material.customProgramCacheKey = () => (fibras ? 'cuerpo-fibras' : encima ? 'cuerpo-encima' : 'cuerpo');
  material.onBeforeCompile = (s) => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 tejido;varying vec4 vTejido;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvTejido=tejido;');
    if (encima) s.vertexShader = s.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>
      vec4 cerca=projectionMatrix*(mvPosition+vec4(0.,0.,.07,0.));gl_Position.z=cerca.z/cerca.w*gl_Position.w;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec4 vTejido;${RUIDO}`).replace('#include <color_fragment>', `#include <color_fragment>
      ${fibras ? `float h=cuRuido(vec3(vTejido.x*.35,vTejido.yz*9.))*.6+cuRuido(vec3(vTejido.x*.2,vTejido.yz*22.))*.4;
      diffuseColor.rgb*=.72+.5*h; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.8,.74,.64)*(.85+.25*h),smoothstep(.38,.49,abs(vTejido.w)));`
    : 'diffuseColor.rgb*=.88+.16*cuRuido(vTejido.xyz*1.3)+.08*cuRuido(vTejido.xyz*6.);'}`);
  };
  return material;
}
