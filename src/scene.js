// Isometric 3D background (Three.js, tree-shaken by esbuild into assets/scene.js).
import {
  WebGLRenderer, Scene, OrthographicCamera, Group, Mesh, BoxGeometry,
  MeshLambertMaterial, AmbientLight, DirectionalLight, Color, Vector3, MathUtils,
} from 'three';

const canvas = document.getElementById('scene');
if (canvas) init(canvas);

function init(canvas) {
  let renderer;
  try {
    renderer = new WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'low-power' });
  } catch (e) {
    document.documentElement.classList.add('no-webgl');
    return;
  }
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  renderer.setClearColor(0x000000, 0);

  const scene = new Scene();
  const FRUSTUM = 11;
  const camera = new OrthographicCamera(-1, 1, 1, -1, -50, 100);
  camera.position.set(10, 10, 10);
  camera.lookAt(0, 0, 0);

  scene.add(new AmbientLight(0xffffff, 0.62));
  const key = new DirectionalLight(0xffffff, 1.35); key.position.set(4, 10, 6); scene.add(key);
  const fill = new DirectionalLight(0xa5b4fc, 0.35); fill.position.set(-8, 3, -5); scene.add(fill);

  // Palette taken from the TblFlow reference: indigo, violet, sky, cyan.
  const COLORS = [0x6366f1, 0x7c3aed, 0x0ea5e9, 0x06b6d4, 0x4f46e5];
  const HOME = [
    [0, 0, 0, 2.6], [-3.4, -0.9, 1.6, 2.1], [2.9, -1.2, 2.2, 1.9], [-1.2, -1.3, -3.2, 2.2],
    [3.6, -0.6, -2.6, 1.7], [0.6, 2.9, 1.2, 1.4], [-4.4, 1.6, -1.4, 1.2], [1.6, -2.3, 4.2, 1.1],
  ];
  const group = new Group();
  scene.add(group);
  const cubes = HOME.map(([x, y, z, s], i) => {
    const m = new Mesh(new BoxGeometry(s, s, s), new MeshLambertMaterial({ color: new Color(COLORS[i % COLORS.length]) }));
    m.position.set(x, y, z);
    group.add(m);
    return { m, home: new Vector3(x, y, z), phase: i * 1.7, s };
  });

  const right = new Vector3(1, 0, -1).normalize();
  const up = new Vector3(-1, 2, -1).normalize();
  const state = { sx: 0, ox: 0, oy: 0, rot: 0, spread: 0, scale: 1, px: 0, py: 0, tx: 0, ty: 0 };
  const pointer = { x: 0, y: 0 };

  function resize() {
    const w = innerWidth, h = innerHeight;
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    renderer.setSize(w, h, false);
    const a = w / h;
    camera.left = (-FRUSTUM * a) / 2; camera.right = (FRUSTUM * a) / 2;
    camera.top = FRUSTUM / 2; camera.bottom = -FRUSTUM / 2;
    camera.updateProjectionMatrix();
  }
  resize();
  addEventListener('resize', () => { resize(); draw(0, true); });
  addEventListener('pointermove', (e) => {
    pointer.x = (e.clientX / innerWidth) * 2 - 1;
    pointer.y = (e.clientY / innerHeight) * 2 - 1;
  }, { passive: true });

  const ease = (a, b, k) => a + (b - a) * k;
  const smooth = (x) => x * x * (3 - 2 * x);

  function targets() {
    const h = innerHeight, y = scrollY;
    const total = Math.max(1, document.documentElement.scrollHeight - h);
    const prog = MathUtils.clamp(y / total, 0, 1);
    const hero = MathUtils.clamp(y / (h * 0.9), 0, 1);
    const narrow = innerWidth < 820;
    // Hero: large cluster on the right. Then it docks to alternating edges, smaller and calmer.
    const side = Math.sin(prog * Math.PI * 5) ;
    return {
      ox: narrow ? 0 : ease(5.4, side * 5.2, smooth(hero)),
      oy: narrow ? ease(3.6, 4.2, hero) : ease(-0.2, 0.4, hero),
      rot: prog * Math.PI * 2.5,
      spread: ease(0, 0.55, smooth(hero)) + Math.abs(Math.sin(prog * Math.PI * 7)) * 0.25,
      scale: ease(narrow ? 0.4 : 0.82, narrow ? 0.34 : 0.68, smooth(hero)),
      opacity: ease(narrow ? 0.3 : 1, narrow ? 0.14 : 0.5, smooth(hero)),
    };
  }

  function draw(t, snap) {
    const g = targets();
    const k = snap || reduce ? 1 : 0.07;
    state.ox = ease(state.ox, g.ox, k); state.oy = ease(state.oy, g.oy, k);
    state.rot = ease(state.rot, g.rot, k); state.spread = ease(state.spread, g.spread, k);
    state.scale = ease(state.scale, g.scale, k);
    state.px = ease(state.px, pointer.x, 0.05); state.py = ease(state.py, pointer.y, 0.05);
    group.position.copy(right).multiplyScalar(state.ox).addScaledVector(up, state.oy);
    group.rotation.y = state.rot + state.px * 0.18 + Math.PI / 8 * 0;
    group.rotation.x = state.py * 0.06;
    group.scale.setScalar(state.scale);
    const time = reduce ? 0 : t / 1000;
    for (const c of cubes) {
      const drift = Math.sin(time * 0.8 + c.phase) * 0.28;
      c.m.position.set(c.home.x * (1 + state.spread), c.home.y * (1 + state.spread * 0.4) + drift, c.home.z * (1 + state.spread));
      c.m.rotation.y = reduce ? 0 : Math.sin(time * 0.3 + c.phase) * 0.12;
      c.m.material.transparent = true;
      c.m.material.opacity = g.opacity;
    }
    renderer.render(scene, camera);
  }

  let raf = 0;
  function loop(t) { draw(t, false); raf = requestAnimationFrame(loop); }
  if (reduce) {
    draw(0, true);
    addEventListener('scroll', () => draw(0, true), { passive: true });
  } else {
    raf = requestAnimationFrame(loop);
    document.addEventListener('visibilitychange', () => {
      cancelAnimationFrame(raf);
      if (!document.hidden) raf = requestAnimationFrame(loop);
    });
  }
  document.documentElement.classList.add('webgl');
  window.__sceneReady = true;
}
