/* studio3d (31 Dec 2026): the 3D renderer behind the Reels. Pietro: "animations needs to be in 3d, not in 2d".
   Python (stage.py) sends a flat list of objects for each frame; this page lights them, casts shadows, mirrors them in the
   floor and returns the picture. World units are frame pixels: x right, y DOWN (as in cairo), z towards the viewer. The
   plane z = 0 lands exactly on the frame's pixels, whatever the eye does. */
import * as THREE from 'three';
let W, H, R, scene, root, cam, mcam, key, rim, hemi, fill, floor, mirror, rt, floorY = 1290, opt = {};
const geos = new Map(), mats = new Map(), pools = new Map(), glyphs = new Map(), tex = {};
const V = (x, y, z = 0) => new THREE.Vector3(x, y, z);

function softboxes() {                       // the room the metal and glass reflect: a big soft key, a cool strip, a warm bounce
  const s = new THREE.Scene(); s.background = new THREE.Color(0x0b0d12);
  const add = (w, h, p, c, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: 2 }));
    m.position.set(...p); m.lookAt(0, 0, 0); s.add(m); };
  add(9, 7, [-7, 8, 6], 0xfff4e4, 5.5); add(2.2, 11, [9, 2, 2], 0xbcd4ff, 4); add(14, 2, [0, 9, -7], 0xcfe0ff, 3.5); add(16, 9, [-1, 3.5, 13], 0xfff6ea, .95); add(5, 3, [4, 6, 11], 0xffffff, 2.2);
  add(24, 24, [0, -9, 0], 0x15161c, 1);
  return s;
}

export function boot(o) {
  opt = o; W = o.w; H = o.h; floorY = o.floor ?? 1290;
  R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  R.setPixelRatio(1); R.setSize(W, H); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.NeutralToneMapping; R.autoClear = false;
  document.body.appendChild(R.domElement);
  scene = new THREE.Scene(); root = new THREE.Group(); scene.add(root);
  scene.environment = new THREE.PMREMGenerator(R).fromScene(softboxes(), .02).texture;
  cam = new THREE.PerspectiveCamera(); cam.matrixAutoUpdate = true; mcam = new THREE.PerspectiveCamera();
  key = new THREE.DirectionalLight(0xfff1de, 1); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 5; key.shadow.bias = -.0006; key.shadow.normalBias = 1.5;
  const sc = key.shadow.camera; sc.left = -1000; sc.right = 1000; sc.top = 1150; sc.bottom = -1150; sc.near = 10; sc.far = 5200;
  rim = new THREE.DirectionalLight(0xa9c8ff, 1); fill = new THREE.DirectionalLight(0xffffff, .3); hemi = new THREE.HemisphereLight(0xdfe8ff, 0x14141c, .5);
  scene.add(key, key.target, rim, rim.target, fill, fill.target, hemi);
  rt = new THREE.WebGLRenderTarget(W >> 1, H >> 1, { type: THREE.HalfFloatType });
  floor = new THREE.Mesh(new THREE.PlaneGeometry(24000, 5200), new THREE.MeshLambertMaterial({ color: 0x15151b }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true;
  floor.material.onBeforeCompile = s => {      // floor = its own lit colour + the mirrored set, softer and weaker with distance
    s.uniforms.mir = { value: rt.texture }; s.uniforms.res = { value: new THREE.Vector2(W, H) }; s.uniforms.amt = floor.userData.amt = { value: .4 }; s.uniforms.y0 = floor.userData.y0 = { value: .33 };
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D mir; uniform vec2 res; uniform float amt; uniform float y0;')
      .replace('#include <opaque_fragment>', `vec2 uvm = gl_FragCoord.xy / res; vec3 acc = vec3(0.); float ws = 0.;
        float jt = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) - .5;
        for (int i = -4; i <= 4; i++) for (int j = -1; j <= 1; j++) { float w = exp(-float(i*i)*.12 - float(j*j)*.5); acc += w * texture2D(mir, uvm + vec2((float(j)+jt)*.0018, (float(i)+jt)*.0016)).rgb; ws += w; }
        outgoingLight += amt * pow(clamp(1. - (y0 - uvm.y) / .24, 0., 1.), 1.5) * acc / ws;
        #include <opaque_fragment>`); };
  scene.add(floor);
  window.ready = true;
}

/* ---------- geometry (cached by its numbers) */
const G = (k, f) => { let g = geos.get(k); if (!g) { g = f(); geos.set(k, g); if (geos.size > 2600) { const [k0, g0] = geos.entries().next().value; if (!g0.keep) g0.dispose(); geos.delete(k0); } } return g; };
const rrShape = (w, h, r) => { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; r = Math.max(.01, Math.min(r, w / 2 - .01, h / 2 - .01));
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2);
  s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, 1.5 * Math.PI); return s; };
function extrude(shapes, d, b, seg = 6) {     // front face at z = 0, body behind it, softened edges inside the outline
  const g = new THREE.ExtrudeGeometry(shapes, { depth: Math.max(.01, d - 2 * b), bevelEnabled: b > 0, bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 3, curveSegments: seg });
  g.translate(0, 0, -(d - b)); return g; }
function pathShapes(cmds) {
  const sp = new THREE.ShapePath();
  for (const q of cmds) { if (q[0] === 'M') sp.moveTo(q[1], q[2]); else if (q[0] === 'L') sp.lineTo(q[1], q[2]); else if (q[0] === 'C') sp.bezierCurveTo(...q.slice(1)); else if (q[0] === 'Q') sp.quadraticCurveTo(...q.slice(1)); }
  return nest(sp.subPaths.filter(p => p.curves.length > 1));
}
function nest(subs) {                          // which outlines are holes: counted by nesting, whatever way each font winds them
  const pts = subs.map(p => p.getPoints(6)), box = pts.map(q => new THREE.Box2().setFromPoints(q)), size = box.map(b => (b.max.x - b.min.x) * (b.max.y - b.min.y));
  const inside = (q, poly) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j]; if ((a.y > q.y) !== (b.y > q.y) && q.x < (b.x - a.x) * (q.y - a.y) / (b.y - a.y) + a.x) c = !c; } return c; };
  const up = subs.map((_, i) => subs.map((_, j) => j).filter(j => j !== i && size[j] > size[i] && box[j].containsBox(box[i]) && inside(pts[i][0], pts[j])));
  const out = subs.map((p, i) => { if (up[i].length % 2) return null; const s = new THREE.Shape(); s.curves = p.curves; s.autoClose = true; return s; });
  subs.forEach((p, i) => { if (up[i].length % 2) { const j = up[i].sort((a, b) => size[a] - size[b])[0]; if (out[j]) out[j].holes.push(p); } });
  return out.filter(Boolean);
}
function glyphGeo(id, bevel, d) {
  return G(`g${id}|${bevel}|${d}`, () => {      // outlines come once from Python in font units / 1000
    const sh = pathShapes(glyphs.get(id));
    const g = new THREE.ExtrudeGeometry(sh, { depth: d, bevelEnabled: true, bevelThickness: Math.min(.02, d * .4 + .001), bevelSize: bevel, bevelOffset: 0, bevelSegments: 2, curveSegments: 5 });
    g.keep = 1; return g; });
}
const make = {
  box: o => G(`b${o.s}`, () => { const [w, h, d, r, b] = o.s; return extrude(rrShape(w, h, r), d, Math.min(b, w / 2.2, h / 2.2, d / 2.2), 5); }),
  frame: o => G(`f${o.s}`, () => { const [w, h, d, r, lw] = o.s, s = rrShape(w + lw, h + lw, r + lw / 2), q = rrShape(Math.max(.1, w - lw), Math.max(.1, h - lw), Math.max(.1, r - lw / 2)); s.holes.push(new THREE.Path(q.getPoints(5))); return extrude(s, d, Math.min(lw * .28, d * .3), 5); }),
  cap: o => G(`c${o.s}`, () => { const [l, r] = o.s; const g = new THREE.CapsuleGeometry(r, l, 5, 14); return g; }),
  cone: o => G(`k${o.s}`, () => new THREE.CylinderGeometry(o.s[0], o.s[1], o.s[2], 40, 1)),
  ball: o => G('ball', () => { const g = new THREE.SphereGeometry(1, 36, 24); g.keep = 1; return g; }),
  dome: o => G(`d${o.s}`, () => new THREE.SphereGeometry(1, 32, 16, 0, 6.2832, 0, o.s[0])),
  disc: o => G(`o${o.s}`, () => { const [r, d, b] = o.s, s = new THREE.Shape(); s.absarc(0, 0, r, 0, Math.PI * 2); return extrude(s, d, Math.min(b, r / 3, d / 2.2), 28); }),
  ring: o => G(`r${o.s}`, () => new THREE.TorusGeometry(o.s[0], o.s[1], 12, 48, o.s[2] ?? 6.2832)),
  lathe: o => G(`l${JSON.stringify(o.s)}|${o.ph}`, () => { const q = o.s.map(p => new THREE.Vector2(p[0], p[1])); if (q[0].y > q[q.length - 1].y) q.reverse();   // from low y to high y: outside faces out
    const w = o.ph || Math.PI * 2; return new THREE.LatheGeometry(q, 36, o.ph ? -w / 2 : 0, w); }),
  ext: o => G(`e${JSON.stringify(o.s)}|${o.d}|${o.b}`, () => { const sh = pathShapes(o.s); return extrude(sh, o.d, o.b, 10); }),
  flat: o => G(`p${JSON.stringify(o.s)}|${JSON.stringify(o.vc)}`, () => {   // a sheet of light: polygon with a colour and opacity at each corner
    const n = o.s.length, g = new THREE.BufferGeometry(), pos = [], col = [], idx = [];
    o.s.forEach((p, i) => { pos.push(p[0], p[1], 0); col.push(...o.vc[i]); }); for (let i = 1; i < n - 1; i++) idx.push(0, i, i + 1);
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 4)); g.setIndex(idx); return g; }),
  glow: o => G('glow', () => { const g = new THREE.PlaneGeometry(2, 2); g.keep = 1; return g; }),
};

/* ---------- materials */
function glowTex() { if (tex.g) return tex.g; const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), q = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  for (let i = 0; i <= 8; i++) q.addColorStop(i / 8, `rgba(255,255,255,${Math.pow(1 - i / 8, 1.7)})`); g.fillStyle = q; g.fillRect(0, 0, 256, 256); return tex.g = new THREE.CanvasTexture(c); }
const KIND = { satin: [0, .42, .55], matte: [0, .8, .3], gloss: [0, .16, .9], metal: [.86, .27, 1.25], brushed: [1, .42, .9], skin: [0, .5, .45] };
function mat(kind, col, a, em) {
  const k = `${kind}|${col}|${a}|${em}`; let m = mats.get(k); if (m) return m;
  const c = new THREE.Color(col), tr = a < .995;
  if (kind === 'light') m = new THREE.MeshBasicMaterial({ color: c, transparent: tr, opacity: a, depthWrite: !tr, toneMapped: false });
  else if (kind === 'sheet') m = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: 2, toneMapped: false });
  else if (kind === 'add') m = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: 2, blending: THREE.AdditiveBlending, toneMapped: false, fog: false });
  else if (kind === 'glow') m = new THREE.MeshBasicMaterial({ map: glowTex(), color: c, transparent: true, opacity: a, depthWrite: false, blending: em ? THREE.NormalBlending : THREE.AdditiveBlending, toneMapped: false, fog: false });
  else if (kind === 'glass') m = new THREE.MeshStandardMaterial({ color: c, metalness: 0, roughness: .06, envMapIntensity: 1.6, transparent: true, opacity: a, depthWrite: false, side: 2 });
  else { const [me, ro, en] = KIND[kind] || KIND.satin; m = new THREE.MeshStandardMaterial({ color: c, metalness: me, roughness: ro, envMapIntensity: en, transparent: tr, opacity: a, side: kind === 'metal' || a < 1 ? 2 : 0 });
    if (kind === 'metal' && !em) em = .14;                  // gold never goes black when it faces the dark
    if (em) { m.emissive = c.clone(); m.emissiveIntensity = em; } }
  if (mats.size > 1500) { const [k0, m0] = mats.entries().next().value; m0.dispose(); mats.delete(k0); }
  mats.set(k, m); return m;
}

/* ---------- one frame */
let used = [];
function take() { let m = used.pool.pop(); if (!m) { m = new THREE.Mesh(); m.matrixAutoUpdate = false; m.frustumCulled = false; root.add(m); } m.visible = true; used.list.push(m); return m; }
used = { pool: [], list: [] };
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = V(0, 1, 0);
function setM(m, o) { const a = o.m;            // world: X = x, Y = -y, Z = z
  m.matrix.set(a[0], a[1], a[2], a[3], -a[4], -a[5], -a[6], -a[7], a[8], a[9], a[10], a[11], 0, 0, 0, 1); }
function put(geo, material, o, i, local) { const m = take(); m.geometry = geo; m.material = material; setM(m, o); if (local) m.matrix.multiply(local);
  const lit = material.isMeshStandardMaterial; m.castShadow = lit && !o.ns && !(material.transparent && material.opacity < .6); m.receiveShadow = lit; m.renderOrder = material.transparent ? 10 + i * .001 : 0; m.userData.nr = !!o.nr; return m; }

export function frame(f) {
  for (const m of used.list) { m.visible = false; used.pool.push(m); } used.list = [];
  if (f.glyphs) for (const k in f.glyphs) glyphs.set(k, f.glyphs[k]);
  const L = f.light || {}, cx = f.view[0], cy = f.view[1], z = f.view[2];             // view: centre of the picture and zoom
  floorY = f.floorY ?? floorY;
  f.ops.forEach((o, i) => {
    if (o.k === 'txt') { const d = o.d, me = mat(o.mt || 'satin', o.c, o.a ?? 1, o.em || 0); let x = o.x;
      for (const [id, adv] of o.g) { if (glyphs.get(id).length) put(glyphGeo(id, o.b, d), me, o, i, M4.makeScale(o.z, -o.z, o.z).setPosition(x, o.y, 0)); x += adv; } return; }
    const me = mat(o.mt || 'satin', o.c || '#fff', o.a ?? 1, o.em || 0), g = make[o.k](o); let l = null;
    if (o.k === 'cap' || (o.k === 'cone' && o.p)) { const a = V(...o.p[0]), b = V(...o.p[1]), d = b.clone().sub(a), n = d.length() || 1e-6; Q.setFromUnitVectors(UP, d.multiplyScalar(1 / n)); l = M4.compose(a.add(b).multiplyScalar(.5), Q, V(1, 1, 1)); }
    else if (o.at || o.sc) { l = M4.makeScale(...(o.sc || [1, 1, 1])); l.setPosition(...(o.at || [0, 0, 0])); }
    put(g, me, o, i, l);
  });
  // the eye: z = 0 is the picture plane, so nothing on it ever slides off its pixel
  const e = f.eye, D = e[2] / z, x0 = cx - W / 2 / z, x1 = cx + W / 2 / z, y0 = cy - H / 2 / z, y1 = cy + H / 2 / z, ex = cx + (e[0] - W / 2), ey = cy + (e[1] - H / 2), n = D * .2, fz = D + 5200, k = n / D;
  cam.position.set(ex, -ey, D); cam.updateMatrixWorld();
  cam.projectionMatrix.makePerspective((x0 - ex) * k, (x1 - ex) * k, (ey - y0) * k, (ey - y1) * k, n, fz); cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  const lx = cx, ly = -(floorY - 480);
  key.color.set(L.keyc || '#fff1de'); key.intensity = L.key ?? 2.6; key.position.set(lx - 900, ly + 1500, 1900); key.target.position.set(lx, ly, 0); key.target.updateMatrixWorld();
  rim.color.set(L.rimc || '#a9c8ff'); rim.intensity = L.rim ?? 2.2; rim.position.set(lx + 900, ly + 900, -1100); rim.target.position.set(lx, ly, 0); rim.target.updateMatrixWorld();
  fill.intensity = L.fill ?? .35; fill.position.set(lx + 600, ly + 100, 2200); fill.target.position.set(lx, ly, 0); fill.target.updateMatrixWorld();
  hemi.intensity = L.hemi ?? .45; scene.environmentIntensity = L.env ?? .75;
  const bg = new THREE.Color(f.bg || '#0a0a0c'); scene.background = bg; scene.fog = f.fog === 0 ? null : new THREE.Fog(bg, D + 500, D + (f.fog || 3200));
  floor.visible = f.floor !== null && f.floor !== false; floor.position.set(cx, -floorY, 300);
  if (floor.visible) {
    floor.material.color.set(f.floor || '#15151b');
    root.scale.y = -1; root.position.y = -2 * floorY; root.updateMatrixWorld(true); floor.visible = false; R.shadowMap.enabled = false;   // the mirrored set, half size
    const clip = R.clippingPlanes; R.clippingPlanes = [new THREE.Plane(V(0, -1, 0), -floorY)]; scene.background = new THREE.Color(0); const fg = scene.fog; scene.fog = null;
    R.setRenderTarget(rt); R.clear(); R.render(scene, cam); R.setRenderTarget(null); R.clippingPlanes = clip; scene.background = bg; scene.fog = fg;
    root.scale.y = 1; root.position.y = 0; root.updateMatrixWorld(true); floor.visible = true; R.shadowMap.enabled = true;
    if (floor.userData.amt) { floor.userData.amt.value = f.mirror ?? .4; floor.userData.y0.value = 1 - (floorY - y0) / (y1 - y0); }
  }
  R.toneMappingExposure = L.exp ?? 1; R.clear(); R.render(scene, cam);
}
window.boot = boot;
window.shot = (f, q) => { frame(f); if (f.first) frame(f); return R.domElement.toDataURL('image/jpeg', q || .96); };
