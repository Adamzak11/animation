// Proton Waja (thilath, CC BY 4.0) dan kapcai (Bandit.545, CC BY 4.0), diringkaskan; penunggang dibina sendiri. x = depan, y = atas, tanah y = 0.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
const W = [{}, {}], KP = {}, V = (x, y, z) => new THREE.Vector3(x, y, z);
const ni = g => { const t = g.index ? g.toNonIndexed() : g; for (const k of Object.keys(t.attributes)) if (k !== 'position' && k !== 'normal') t.deleteAttribute(k); return t; }, kb = (w, h, d, x, y, z) => ni(new THREE.BoxGeometry(w, h, d).translate(x, y, z));
const anggota = (a, b, r, s = [1, 1]) => { const d = b.clone().sub(a), g = new THREE.CapsuleGeometry(r, d.length(), 5, 12); g.scale(s[0], 1, s[1]); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize())); const m = a.clone().add(b).multiplyScalar(.5); return ni(g.translate(m.x, m.y, m.z)); };
export async function muatKenderaan() {
  const L = new GLTFLoader(), [w, k] = await Promise.all(['waja', 'kapcai'].map(n => L.loadAsync(`/assets/kenderaan/${n}.glb`)));
  w.scene.traverse(o => { if (o.isMesh) { const [g, t] = o.name.split('_'); W[+t][g] = ni(o.geometry); } });
  for (const g of W) g.dark = mergeGeometries([g.dark, kb(.02, .115, .52, 2.232, .44, 0), kb(.02, .115, .52, -2.236, .8, 0)]);   // plat hitam tanpa nombor
  k.scene.updateMatrixWorld(true); const G = []; k.scene.traverse(o => { if (o.isMesh && o.material.map && o.geometry.index.count > 9000) { const g = o.geometry.clone().applyMatrix4(o.matrixWorld).rotateY(Math.PI / 2); KP.peta = o.material.map; G.push(g); } }); const g = G[0]; g.computeBoundingBox(); let b = g.boundingBox; const s = 1.86 / (b.max.x - b.min.x); g.translate(-(b.min.x + b.max.x) / 2, -b.min.y, -(b.min.z + b.max.z) / 2).scale(s, s, s); KP.motor = g;
  const S = [1, -1]; KP.jaket = mergeGeometries([anggota(V(-.33, .93, 0), V(-.2, 1.3, 0), .15, [.82, 1.25]), ...S.flatMap(z => [anggota(V(-.18, 1.36, z * .19), V(.05, 1.13, z * .27), .055), anggota(V(.05, 1.13, z * .27), V(.33, 1.04, z * .28), .046)])]);
  KP.topi = mergeGeometries([ni(new THREE.SphereGeometry(.145, 20, 14).scale(1.08, 1.05, .95).translate(-.1, 1.63, 0)), kb(.09, .02, .16, .05, 1.69, 0)]);
  KP.gelap = mergeGeometries([anggota(V(-.34, .86, 0), V(-.3, .9, 0), .15, [.95, 1.15]), ...S.flatMap(z => [anggota(V(-.32, .84, z * .1), V(.07, .8, z * .2), .078), anggota(V(.07, .8, z * .2), V(.0, .4, z * .17), .058), ni(new THREE.BoxGeometry(.26, .08, .1).translate(.05, .31, z * .17))]), ni(new THREE.SphereGeometry(.135, 16, 10, -1.1, 2.2, 1.15, .75).rotateY(Math.PI).scale(1.12, 1.05, 1).translate(-.09, 1.63, 0))]);
  KP.kulit = mergeGeometries([...S.map(z => anggota(V(.35, 1.03, z * .28), V(.41, 1.02, z * .28), .042)), anggota(V(-.15, 1.44, 0), V(-.12, 1.54, 0), .055)]);
  KP.lampu = ni(new THREE.SphereGeometry(.07, 12, 8).scale(.4, 1, 1).translate(.5, 1.0, 0)); KP.merah = kb(.03, .07, .13, -.9, .74, 0);
}
export const waja = () => W, kapcai = () => KP;
export const WARNA = ['#d9dadb', '#a4a8ac', '#15171a', '#6e1217', '#1f3a63', '#dfe0de', '#4c5055', '#b9ad93'];
