// Winter-Season (16.12.2026–17.01.2027, Nick): snowfall around the camera + a big Christmas tree in the park.
// The white ground / frozen fountain are done where those are built (world.js, outskirts.js) with season.winter.
import * as THREE from 'three';
import { season } from './util.js';
import { world, addCirc } from './world.js';

const N = 1800, BOX = 110, HGT = 55;

export function buildWinter(scene) {
  if (!season.winter) return null;
  // ---------- snowfall ----------
  const cv = document.createElement('canvas'); cv.width = cv.height = 32;
  const g = cv.getContext('2d'), gr = g.createRadialGradient(16, 16, 0, 16, 16, 16);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.5, 'rgba(255,255,255,.7)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 32, 32);
  const pos = new Float32Array(N * 3), spd = new Float32Array(N);
  for (let i = 0; i < N; i++) {
    pos[i * 3] = (Math.random() - 0.5) * BOX; pos[i * 3 + 1] = Math.random() * HGT; pos[i * 3 + 2] = (Math.random() - 0.5) * BOX;
    spd[i] = 1.6 + Math.random() * 1.6;
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({ size: 0.5, map: new THREE.CanvasTexture(cv), transparent: true, depthWrite: false, opacity: 0.9, fog: true });
  const pts = new THREE.Points(geo, mat);
  pts.frustumCulled = false;
  scene.add(pts);

  // ---------- Christmas tree in the park ----------
  const lights = [];
  const xp = world.xmasPos;
  if (xp) {
    const tree = new THREE.Group();
    const green = new THREE.MeshStandardMaterial({ color: '#1f5a2c', roughness: 0.9 });
    const snowM = new THREE.MeshStandardMaterial({ color: '#f4f8fb', roughness: 0.8 });
    const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.7, 2, 10), new THREE.MeshStandardMaterial({ color: '#5a3a1e' }));
    trunk.position.y = 1; tree.add(trunk);
    [[4.2, 5, 4], [3.4, 4.4, 7], [2.5, 3.8, 9.8], [1.5, 3, 12.2]].forEach(([r, h, y]) => {
      const c = new THREE.Mesh(new THREE.ConeGeometry(r, h, 14), green); c.position.y = y; c.castShadow = true; tree.add(c);
      const s = new THREE.Mesh(new THREE.ConeGeometry(r * 0.55, h * 0.3, 14), snowM); s.position.y = y + h * 0.36; tree.add(s);
    });
    const star = new THREE.Mesh(new THREE.OctahedronGeometry(0.8), new THREE.MeshBasicMaterial({ color: '#ffd24d', toneMapped: false }));
    star.position.y = 14.3; tree.add(star);
    const COLS = ['#ff3b3b', '#3bff6a', '#ffd24d', '#3bb8ff', '#ff6fe0'];
    const ball = new THREE.SphereGeometry(0.22, 8, 6);
    for (let i = 0; i < 46; i++) {
      const y = 2.6 + (i / 46) * 10.4, r = 4.1 * (1 - (y - 2) / 12.6) + 0.15, a = i * 2.4;
      const m = new THREE.Mesh(ball, new THREE.MeshBasicMaterial({ color: COLS[i % 5], toneMapped: false }));
      m.position.set(Math.cos(a) * r, y, Math.sin(a) * r);
      tree.add(m); lights.push(m);
    }
    // presents under the tree
    [[2.4, 0.4, '#d62f2f'], [-2.2, 1.1, '#2f6fd6'], [0.6, -2.5, '#ffd24d'], [-1.2, 2.3, '#2fa84f']].forEach(([x, z, c]) => {
      const b = new THREE.Mesh(new THREE.BoxGeometry(1, 0.8, 1), new THREE.MeshStandardMaterial({ color: c }));
      b.position.set(x, 0.4, z); b.rotation.y = x; tree.add(b);
    });
    tree.position.set(xp.x, 0.2, xp.z);
    scene.add(tree);
    addCirc(xp.x, xp.z, 3, 14);
  }
  let t = 0;
  return {
    update(dt, cam) {
      t += dt;
      const cx = cam.position.x, cy = cam.position.y, cz = cam.position.z, a = geo.attributes.position.array, H2 = BOX / 2;
      const wx = Math.sin(t * 0.3) * 0.6;
      for (let i = 0; i < N; i++) {
        const k = i * 3;
        a[k] += (wx + Math.sin(t + i) * 0.3) * dt;
        a[k + 1] -= spd[i] * dt;
        if (a[k + 1] < cy - 15) a[k + 1] += HGT;
        else if (a[k + 1] > cy + HGT - 15) a[k + 1] -= HGT;
        if (a[k] < cx - H2) a[k] += BOX; else if (a[k] > cx + H2) a[k] -= BOX;
        if (a[k + 2] < cz - H2) a[k + 2] += BOX; else if (a[k + 2] > cz + H2) a[k + 2] -= BOX;
      }
      geo.attributes.position.needsUpdate = true;
      // twinkling tree lights
      if (lights.length && ((t * 3) | 0) !== ((t * 3 - dt * 3) | 0)) for (const l of lights) l.visible = Math.random() > 0.25;
    },
  };
}
