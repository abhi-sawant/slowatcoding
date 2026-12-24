// Stands in for ../models.js on the share image only: the monogram itself, in glass.
import * as THREE from 'three';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
import { MARK } from './mark.js';

export async function buildModel() {
  const path = new THREE.ShapePath();
  for (const [, cmd, args] of MARK.matchAll(/([MLQZ])([^MLQZ]*)/g)) {
    const n = (args.match(/-?\d*\.?\d+/g) || []).map(Number);
    if (cmd === 'M') path.moveTo(n[0], -n[1]);
    if (cmd === 'L') path.lineTo(n[0], -n[1]);
    if (cmd === 'Q') path.quadraticCurveTo(n[0], -n[1], n[2], -n[3]);
  }
  const g = new THREE.ExtrudeGeometry(path.toShapes(false), { depth: 7, curveSegments: 16, bevelThickness: 4, bevelSize: 2.2, bevelOffset: -1.2, bevelSegments: 10 });
  const group = new THREE.Group();
  group.add(new THREE.Mesh(toCreasedNormals(g, Math.PI / 3)));
  return group;
}
