// Mundo fisico: un cuerpo rigido por bloque, sobre un suelo fijo.
import RAPIER from 'rapier';

export const PASO = 1 / 60;
const HOLGURA = 0.006; // separacion lateral para que los vecinos no se traben

export async function crearMundo() {
  await RAPIER.init();
  const mundo = new RAPIER.World({ x: 0, y: -9.81, z: 0 });
  mundo.timestep = PASO;
  mundo.integrationParameters.numSolverIterations = 8;
  mundo.createCollider(
    RAPIER.ColliderDesc.cuboid(100, 0.5, 100).setTranslation(0, -0.5, 0).setFriction(0.9));
  return mundo;
}

export function crearCuerpo(mundo, datos, pos, quat) {
  const cuerpo = mundo.createRigidBody(
    RAPIER.RigidBodyDesc.dynamic()
      .setTranslation(pos.x, pos.y, pos.z)
      .setRotation(quat)
      .setLinearDamping(0.05)
      .setAngularDamping(0.2));

  const [hx, hy, hz] = datos.dim.map((d) => d / 2);
  const x = hx - HOLGURA, z = hz - HOLGURA;
  const forma = datos.forma === 'cuna'
    ? RAPIER.ColliderDesc.convexHull(new Float32Array([
      -x, -hy, -z, x, -hy, -z, -x, -hy, z, x, -hy, z, -x, hy, -z, x, hy, -z]))
    : RAPIER.ColliderDesc.cuboid(x, hy, z);
  const colision = mundo.createCollider(
    forma.setDensity(datos.densidad).setFriction(0.75).setRestitution(0.02), cuerpo);
  return { cuerpo, colision };
}
