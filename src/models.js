/* Our project icons as solid, rounded 3D objects. Chess uses the pen's own knight, copied from
   the author's repository. Coordinates follow the 48x48 icon grid. */
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';

const KNIGHT = 'assets/models/knight.glb'; // Alessandro Moschetti's model, see glass.js

const P = (x, y, z = 0) => new THREE.Vector3(x - 24, 24 - y, z);
const mesh = (g, pos) => { const m = new THREE.Mesh(g); if (pos) m.position.copy(pos); return m; };
// a rounded rod between two icon points
function rod(x1, y1, x2, y2, r, z = 0) {
  const a = P(x1, y1, z), b = P(x2, y2, z), d = b.clone().sub(a);
  const m = mesh(new THREE.CapsuleGeometry(r, d.length(), 8, 24), a.clone().add(b).multiplyScalar(0.5));
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize());
  return m;
}
const slab = (cx, cy, w, h, d, r, z = 0, turn = 0) => {
  const m = mesh(new RoundedBoxGeometry(w, h, d, 8, r), P(cx, cy, z));
  m.rotation.z = THREE.MathUtils.degToRad(-turn);
  return m;
};
const ball = (x, y, r, z = 0) => mesh(new THREE.SphereGeometry(r, 48, 32), P(x, y, z));
// an outline given in icon coordinates, pushed into a pillow
function pillow(draw, depth, bevel) {
  const s = new THREE.Shape();
  const X = (x) => x - 24, Y = (y) => 24 - y;
  draw({
    move: (x, y) => s.moveTo(X(x), Y(y)),
    line: (x, y) => s.lineTo(X(x), Y(y)),
    curve: (a, b, c, d, x, y) => s.bezierCurveTo(X(a), Y(b), X(c), Y(d), X(x), Y(y)),
  });
  const g = new THREE.ExtrudeGeometry(s, { depth, bevelThickness: bevel, bevelSize: bevel, bevelOffset: -bevel, bevelSegments: 12, curveSegments: 48 });
  g.translate(0, 0, -depth / 2);
  return mesh(toCreasedNormals(g, Math.PI / 3));
}

const build = {
  finio() {
    const lens = ball(24, 24, 17); lens.scale.z = 0.32;
    const z = 6;
    return [mesh(new THREE.TorusGeometry(19, 3.2, 32, 96)), lens,
      rod(16, 15, 32, 15, 1.8, z), rod(16, 22, 32, 22, 1.8, z), rod(18, 15, 23, 15, 1.8, z),
      rod(23, 15, 27.5, 17, 1.8, z), rod(27.5, 17, 29, 21, 1.8, z), rod(29, 21, 27.5, 25, 1.8, z),
      rod(27.5, 25, 23, 27, 1.8, z), rod(23, 27, 18, 27, 1.8, z), rod(18, 27, 30, 37, 1.8, z)];
  },
  combust() {
    const flame = pillow((p) => {
      p.move(24, 3); p.curve(25, 13, 37, 16, 37, 30); p.curve(37, 39, 31, 45, 24, 45);
      p.curve(17, 45, 11, 39, 11, 30); p.curve(11, 23, 14, 20, 17, 16); p.curve(18, 19, 19, 21, 21, 21);
      p.curve(21, 15, 22, 11, 24, 3);
    }, 3, 6);
    const core = ball(24, 34, 6, 6); core.scale.set(0.9, 1.3, 0.8);
    return [flame, core];
  },
  bookmark() {
    return [pillow((p) => { p.move(11, 4); p.line(37, 4); p.line(37, 45); p.line(24, 33); p.line(11, 45); p.line(11, 4); }, 3, 5)];
  },
  tree() {
    return [rod(24, 13, 24, 34, 2.4), rod(10, 23, 38, 23, 2.4), rod(10, 23, 10, 34, 2.4), rod(38, 23, 38, 34, 2.4),
      slab(24, 9, 20, 11, 10, 4.5), slab(10, 37, 12.5, 11, 10, 4.5), slab(24, 37, 12.5, 11, 10, 4.5), slab(38, 37, 12.5, 11, 10, 4.5)];
  },
  squoosh() {
    const r = 2.8;
    return [rod(5, 5, 43, 5, r), rod(43, 5, 43, 43, r), rod(43, 43, 5, 43, r), rod(5, 43, 5, 5, r),
      slab(24, 24, 15, 15, 12, 5),
      rod(5, 5, 14, 14, r), rod(43, 5, 34, 14, r), rod(5, 43, 14, 34, r), rod(43, 43, 34, 34, r)];
  },
  games() {
    const pad = pillow((p) => {
      p.move(13, 12); p.line(35, 12); p.curve(42, 12, 46, 18, 46, 25); p.line(46, 30);
      p.curve(46, 39, 38, 42, 33, 36); p.line(30, 33); p.line(18, 33); p.line(15, 36);
      p.curve(10, 42, 2, 39, 2, 30); p.line(2, 25); p.curve(2, 18, 6, 12, 13, 12);
    }, 2, 6);
    return [pad, rod(14, 19, 14, 29, 2, 7), rod(9, 24, 19, 24, 2, 7), ball(33, 21, 3, 7), ball(38, 27, 3, 7)];
  },
  scrappy() {
    return [slab(21, 24, 30, 30, 6, 3, -5, -6), slab(28, 27, 28, 26, 6, 3, 3, 5), ball(27, 27, 5.5, 8), rod(31, 8, 37, 11, 2.6, 8), rod(37, 11, 34, 17, 2.6, 8)];
  },
};

let knight;
export async function buildModel(name) {
  if (name === 'chess') {
    knight ??= new GLTFLoader().loadAsync(KNIGHT);
    return (await knight).scene.clone(true);
  }
  const group = new THREE.Group();
  group.add(...build[name]());
  return group;
}
