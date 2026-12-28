// CINEMA engine: 3D stickmen with real cameras, shadows, glossy reflections, motion blur, bloom. Deterministic: everything is a function of t.
import * as THREE from './three.module.min.js';
export { THREE };
export const W = 1080, H = 1920, TAU = Math.PI * 2;
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k, ease = (k) => (k = cl(k), k * k * (3 - 2 * k)), e2 = (a, b, t) => ease((t - a) / (b - a)), eo = (k) => 1 - (1 - cl(k)) ** 3, ei = (k) => cl(k) ** 2.4;
export const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }, mod = (a, n) => ((a % n) + n) % n;
export const noise = (t, s = 0) => { const i = Math.floor(t), f = ease(t - i); return lerp(rnd(i + s * 57), rnd(i + 1 + s * 57), f) * 2 - 1; };
export const V = (x, y, z) => new THREE.Vector3(x, y, z), C = (c) => new THREE.Color(c);
export const canvas = document.getElementById('c');
export const R = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.setPixelRatio(1); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.autoClear = true;
export const scene = new THREE.Scene(), world = new THREE.Group(); scene.add(world); scene.fog = new THREE.Fog('#0b0d16', 8, 40); scene.background = C('#05060b');
export const cam = new THREE.PerspectiveCamera(40, W / H, .05, 200);
// one key spotlight with real shadows on the floor
export const sun = new THREE.SpotLight('#ffffff', 3, 0, .7, .6, 0); sun.castShadow = true; sun.shadow.mapSize.set(1536, 1536); sun.shadow.camera.near = 1; sun.shadow.camera.far = 60; sun.shadow.bias = -.0008; sun.shadow.radius = 4; world.add(sun, sun.target);
export const amb = new THREE.AmbientLight('#8090c0', .5); scene.add(amb);
export const fill = new THREE.PointLight('#ff2010', 0, 0, 1.6); world.add(fill); // red aura light on the floor
// shared look of solid things: soft clay white, key + cool ambient + rim
export const LOOK = { uKey: { value: V(-.4, .8, .5) }, uKeyC: { value: C('#ffffff') }, uAmb: { value: C('#5a648c') }, uGnd: { value: C('#20243a') }, uRim: { value: C('#9fb4ff') }, uRimD: { value: V(.5, .4, -.8) }, uMir: { value: 1 }, uFogC: { value: C('#0b0d16') }, uFog: { value: new THREE.Vector2(8, 40) } };
const VS = `varying vec3 vN,vP;varying float vD;
varying vec3 vIC;
void main(){ vec4 p=vec4(position,1.); vec3 n=normal;
#ifdef USE_INSTANCING
 p=instanceMatrix*p; n=mat3(instanceMatrix)*n;
#endif
vIC=vec3(1.);
#ifdef USE_INSTANCING_COLOR
 vIC=instanceColor;
#endif
 vec4 w=modelMatrix*p; vP=w.xyz; vN=normalize(mat3(modelMatrix)*n); vec4 v=viewMatrix*w; vD=-v.z; gl_Position=projectionMatrix*v; }`;
const FS = `varying vec3 vN,vP;varying float vD; uniform vec3 uCol,uEm,uKey,uKeyC,uAmb,uGnd,uRim,uRimD,uFogC;uniform vec2 uFog;uniform float uMir,uRimK,uSpec;
varying vec3 vIC;
void main(){ vec3 n=(normalize(vN)*(gl_FrontFacing?1.:-1.)); vec3 v=normalize(cameraPosition-vP); vec3 L=uKey; L.y*=uMir; L=normalize(L); vec3 Rr=uRimD; Rr.y*=uMir; float up=n.y*uMir*.5+.5;
 float d=smoothstep(-.35,.85,dot(n,L)); vec3 c=uCol;
 c*=vIC;
 vec3 o=c*(uKeyC*d+mix(uGnd,uAmb,up)); float f=pow(1.-max(dot(n,v),0.),2.2); o+=uRim*uRimK*f*smoothstep(-.3,.6,dot(n,normalize(Rr))); vec3 h=normalize(L+v); o+=uKeyC*uSpec*pow(max(dot(n,h),0.),40.); o+=uEm;
 o=mix(o,uFogC,smoothstep(uFog.x,uFog.y,vD)); gl_FragColor=vec4(o,1.); }`;
export const mat = (col = '#ffffff', o = {}) => new THREE.ShaderMaterial({ uniforms: { ...LOOK, uCol: { value: C(col) }, uEm: { value: C(o.em || '#000000') }, uRimK: { value: o.rim ?? 1 }, uSpec: { value: o.spec ?? .15 } }, vertexShader: VS, fragmentShader: FS, side: o.side ?? THREE.FrontSide });
export const basic = (col, o = {}) => new THREE.MeshBasicMaterial({ color: col, ...o });
export const add = (map, col = '#ffffff', o = {}) => new THREE.MeshBasicMaterial({ map, color: col, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, side: THREE.DoubleSide, ...o });
export const mesh = (g, m, p, sh = 0) => { const o = new THREE.Mesh(g, m); if (p) o.position.set(...p); o.castShadow = !!sh; return o; };
export const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
export function tex(w, h, f, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; }
export const GLOW = tex(128, 128, (x) => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, '#fff'); g.addColorStop(.12, 'rgba(255,255,255,.75)'); g.addColorStop(.4, 'rgba(255,255,255,.18)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = '#000'; x.fillRect(0, 0, 128, 128); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
export const sprite = (col, s, p) => { const o = new THREE.Sprite(new THREE.SpriteMaterial({ map: GLOW, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false })); o.scale.set(s, s, 1); if (p) o.position.set(...p); return o; };
// ---------- limbs ----------
const UP = V(0, 1, 0), OUT = .016; const blk = basic('#05060a', { side: THREE.BackSide });
export function rod(r, L, m, line = 1) { const g = new THREE.Group(), a = mesh(new THREE.CapsuleGeometry(r, L, 5, 14), m, null, 1); g.add(a); if (line) g.add(mesh(new THREE.CapsuleGeometry(r + OUT, L, 4, 12), blk)); return g; }
export function span(o, a, b) { o.position.copy(a).add(b).multiplyScalar(.5); const d = b.clone().sub(a).normalize(); o.quaternion.setFromUnitVectors(UP, d); }
function ik(a, b, l1, l2, pole) { const d = b.clone().sub(a); let L = d.length(); const mx = (l1 + l2) * .998; if (L > mx) { d.multiplyScalar(mx / L); L = mx; } const e = a.clone().add(d), u = d.clone().divideScalar(L || 1), k = (l1 * l1 - l2 * l2 + L * L) / (2 * L), h = Math.sqrt(Math.max(0, l1 * l1 - k * k)), p = pole.clone().addScaledVector(u, -pole.dot(u)).normalize(); return [a.clone().addScaledVector(u, k).addScaledVector(p, h), e]; }
export const DIM = { hr: .2, tr: .088, lr: .062, ul: .43, ll: .43, ua: .31, la: .3, to: .52 };
export const P0 = { x: 0, y: .86, z: 0, lean: 0, side: 0, head: 0, hR: [.1, .82, .2], hL: [.1, .82, -.2], fR: [.06, 0, .09, 0], fL: [-.04, 0, -.09, 0], elb: 1 };
export const mixP = (a, b, k) => { const o = {}; for (const q in P0) { const u = a[q] ?? P0[q], v = b[q] ?? P0[q]; o[q] = Array.isArray(u) ? u.map((x, i) => lerp(x, v[i], k)) : lerp(u, v, k); } return o; };
export const seq = (t, keys) => { let i = 0; while (i < keys.length - 2 && t >= keys[i + 1][0]) i++; const [a, A] = keys[i], [b, B, f] = keys[i + 1]; return mixP(A, B, (f || ease)(cl((t - a) / (b - a)))); };
export class Man { // faces +x, y up, right hand on +z. pose numbers are in metres, in his own space
  constructor(col = '#ffffff', o = {}) { const D = DIM, m = this.m = mat(col, { rim: 1, spec: .12 }), m2 = this.m2 = mat(o.far || col, { rim: 1, spec: .05 }); this.g = new THREE.Group(); this.s = o.s || 1; this.g.scale.setScalar(this.s); const A = (x) => (this.g.add(x), x);
    this.head = A(new THREE.Group()); this.head.add(mesh(new THREE.SphereGeometry(D.hr, 28, 20), m, null, 1), mesh(new THREE.SphereGeometry(D.hr + OUT, 24, 16), blk)); this.torso = A(rod(D.tr, D.to, m)); this.neck = A(rod(.045, .1, m)); this.L = {};
    for (const s of ['R', 'L']) { const q = m; this.L[s] = { ua: A(rod(D.lr, D.ua, q)), la: A(rod(D.lr * .94, D.la, q)), h: A(mesh(new THREE.SphereGeometry(.078, 14, 10), q, null, 1)), ul: A(rod(D.lr * 1.12, D.ul, q)), ll: A(rod(D.lr * 1.02, D.ll, q)), ft: A(rod(D.lr, .15, q)) }; }
    if (o.band) { const bm = this.bm = mat(o.band, { rim: .4 }); const b = mesh(new THREE.TorusGeometry(D.hr * .985, .03, 8, 28), bm); b.rotation.x = Math.PI / 2; b.position.y = .06; this.head.add(b); }
    if (o.sleeve) { const bm = mat(o.sleeve, { rim: .5 }); this.sl = A(mesh(new THREE.CapsuleGeometry(D.lr + .012, D.la * .82, 4, 12), bm)); const vest = this.vest = A(mesh(new THREE.CapsuleGeometry(D.tr + .014, D.to * .62, 4, 14), bm)); }
    if (o.suit) this.dress(o);
    world.add(this.g); }
  wear(o) { const D = DIM, re = (r, mm) => r.traverse((x) => { if (x.material === this.m) x.material = mm; }), top = mat(o.top, { rim: .6, spec: .05 }), leg = mat(o.legs || '#2b3350', { rim: .6, spec: .05 }), sh = mat(o.shoe || '#3a2d2a', { rim: .5 }), Tq = this.torso, at = (p, m, x, y, z) => { m.position.set(x, y, z); p.add(m); return m; };
    re(Tq, top); for (const s of ['R', 'L']) { const q = this.L[s]; re(q.ua, top); if (!o.short) re(q.la, top); if (!o.bare) { re(q.ul, leg); re(q.ll, leg); } re(q.ft, sh); }
    const L = D.to, blob = (m, r, sx = 1, sy = 1, sz = 1) => { const g = new THREE.Group(), a = mesh(new THREE.SphereGeometry(r, 22, 16), m, null, 1), b = mesh(new THREE.SphereGeometry(r + OUT * .8, 20, 14), blk); g.add(a, b); g.scale.set(sx, sy, sz); return g; };
    if (o.belly) at(Tq, blob(top, .165, 1, 1.05, 1), .085, -.1, 0);
    if (o.skirt) at(Tq, mesh(new THREE.CylinderGeometry(D.tr * 1.05, D.tr * (o.belly ? 2.5 : 2.1), .42, 20, 1, true), mat(o.top, { rim: .6, side: THREE.DoubleSide }), null, 1), .01, -L / 2 - .1, 0);
    if (o.apron) at(Tq, mesh(box(.02, .62, .2), mat(o.apron, { rim: .4 })), D.tr + .012, -.16, 0);
    if (o.shawl) { const w = at(Tq, blob(mat(o.shawl, { rim: .7 }), .16, 1, .85, 1.12), 0, L / 2 - .06, 0); }
    if (o.hair) { const hm = mat(o.hair, { rim: .7, spec: .1 }), r = D.hr, H = this.head, c = mesh(new THREE.SphereGeometry(r * 1.07, 24, 14, 0, TAU, 0, Math.PI * .52), hm, null, 1); c.rotation.z = .55; H.add(c); if (o.bun) at(H, blob(hm, .085), -.19, .13, 0); if (o.long) { const l = at(H, blob(hm, .16, .62, 1.35, 1.1), -.14, -.1, 0); } if (o.pony) at(H, blob(hm, .07, 1, 1.9, .9), -.25, -.02, 0); }
    if (o.beanie) { const hm = mat(o.beanie, { rim: .6 }), r = D.hr, c = mesh(new THREE.SphereGeometry(r * 1.09, 24, 14, 0, TAU, 0, Math.PI * .47), hm, null, 1); c.rotation.z = .16; this.head.add(c); if (o.peak) { const p = mesh(new THREE.CylinderGeometry(.13, .13, .02, 20, 1), hm, [.2, .07, 0], 1); p.scale.set(1, 1, 1.05); this.head.add(p); } }
    if (o.pack) at(Tq, blob(mat(o.pack, { rim: .6 }), .15, .75, 1.2, 1), -.16, .04, 0); return this; }
  dress(o) { const D = DIM, sm = this.sm = mat('#14161f', { rim: 1.5, spec: .32 }), wh = mat('#f4f6ff', { rim: .4 }), ac = this.ac = mat(o.suit, { rim: .7, em: '#2a1400' }), re = (r, mm = sm) => r.traverse((x) => { if (x.material === this.m) x.material = mm; }), bm = o.shirt ? mat('#d4dbf0', { rim: .6 }) : sm;
    re(this.torso, bm); for (const s of ['R', 'L']) { const q = this.L[s]; [q.ua, q.la].forEach((x) => re(x, bm)); [q.ul, q.ll, q.ft].forEach((x) => re(x)); const c = mesh(new THREE.CylinderGeometry(D.lr * 1.0, D.lr * 1.0, .035, 14), wh); c.position.y = D.la / 2 + .0; q.la.add(c); }
    const T = D.tr, L = D.to, put = (m, x, y, z, rz = 0, rx = 0) => { m.position.set(x, y, z); m.rotation.set(rx, 0, rz); this.torso.add(m); return m; };
    if (!o.shirt) put(mesh(new THREE.CylinderGeometry(T * 1.05, T * 1.42, .24, 20, 1, true), Object.assign(sm.clone(), { uniforms: sm.uniforms, side: THREE.DoubleSide }), null, 1), 0, -L / 2 - .03, 0); // jacket hem
    const tri = (pts, m, off) => { const sh = new THREE.Shape(pts.map(([z, y]) => new THREE.Vector2(z, y))), g = new THREE.ShapeGeometry(sh, 6), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const z = p.getX(i), y = p.getY(i); p.setXYZ(i, Math.sqrt(Math.max(0, (T + off) ** 2 - z * z)), y, z); } const nn = g.attributes.normal; for (let i = 0; i < nn.count; i++) nn.setXYZ(i, .95, .1, p.getZ(i) * 3); const mm = m.clone(); mm.uniforms = m.uniforms; const ix = g.index.array; for (let i = 0; i < ix.length; i += 3) { const k = ix[i]; ix[i] = ix[i + 1]; ix[i + 1] = k; } mm.side = THREE.FrontSide; const o2 = new THREE.Mesh(g, mm); this.torso.add(o2); return o2; };
    const Y = L / 2 + .05; tri([[-.062, Y], [.062, Y], [.045, Y - .12], [0, Y - .27], [-.045, Y - .12]], wh, .006);
    if (o.tie !== false) { tri([[-.018, Y], [.018, Y], [.012, Y - .035], [.024, Y - .2], [0, Y - .24], [-.024, Y - .2], [-.012, Y - .035]], ac, .014); tri([[-.075, Y - .11], [-.045, Y - .11], [-.045, Y - .08], [-.075, Y - .08]], ac, .012); }
    put(mesh(new THREE.TorusGeometry(.062, .02, 8, 20), wh), 0, Y + .035, 0, 0, Math.PI / 2);
    if (o.hat) { const h = new THREE.Group(), r = D.hr; const br = mesh(new THREE.CylinderGeometry(r * 1.62, r * 1.62, .022, 36), sm, null, 1), cr = mesh(new THREE.CylinderGeometry(r * .84, r * 1.0, .2, 30), sm, [0, .1, 0], 1), tp = mesh(new THREE.SphereGeometry(r * .84, 24, 10, 0, TAU, 0, Math.PI / 2), sm, [0, .2, 0]); tp.scale.y = .28; h.add(br, cr, tp, mesh(new THREE.CylinderGeometry(r * .99, r * 1.02, .06, 30), ac, [0, .045, 0])); h.position.set(-.012, r * .5, 0); h.rotation.z = -.07; this.head.add(h); this.hat = h; }
    if (o.scarf) { const t = mesh(new THREE.TorusGeometry(.1, .05, 10, 24), ac, null, 1); put(t, 0, Y + .04, 0, 0, Math.PI / 2); t.scale.z = 1.3; for (let k = 0; k < 2; k++) { const g = new THREE.PlaneGeometry(1, 1, 16, 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const u = p.getX(i) + .5, v = p.getY(i); p.setXYZ(i, -.08 - u * (k ? .5 : .66), Y + .03 - u * (k ? .3 : .1) + Math.sin(u * 7 + k * 1.5) * .05 * (u + .2) + v * (.1 + .05 * u), (k ? -.05 : .04) + Math.sin(u * 6 + k * 2) * .05 * u); } g.computeVertexNormals(); const r = mat(o.suit, { rim: .5, side: THREE.DoubleSide }), me = mesh(g, r, null, 1); this.torso.add(me); } } }
  set(p, x = 0, y = 0, z = 0, yaw = 0) { p = { ...P0, ...p }; p.y += .055 * ease((p.y - .7) / .12); const D = DIM, g = this.g; g.position.set(x, y, z); g.rotation.set(0, yaw, 0); const hip = V(p.x, p.y, p.z), up = V(Math.sin(p.lean), Math.cos(p.lean) * Math.cos(p.side), Math.sin(p.side)).normalize(), ch = hip.clone().addScaledVector(up, D.to + .06); span(this.torso, hip, ch); if (this.vest) { span(this.vest, hip.clone().addScaledVector(up, .06), ch.clone().addScaledVector(up, .02)); }
    const hl = p.lean + p.head, hu = V(Math.sin(hl), Math.cos(hl), Math.sin(p.side) * .6).normalize(), nk = ch.clone().addScaledVector(up, .06), hd = nk.clone().addScaledVector(hu, .06 + D.hr); span(this.neck, ch, hd); this.head.position.copy(hd); this.head.rotation.z = -hl; this.headLocal = hd;
    const fw = V(Math.cos(p.lean), -Math.sin(p.lean), 0); for (const s of ['R', 'L']) { const q = this.L[s], sg = s === 'R' ? 1 : -1, sh = ch.clone().add(V(0, -.04, sg * .1)), hp = hip.clone().add(V(0, 0, sg * .07)), hT = V(...p['h' + s]), f = p['f' + s]; const [el, hh] = ik(sh, hT, D.ua, D.la, V(-1 * p.elb, -.55, sg * .35)); span(q.ua, sh, el); span(q.la, el, hh); q.h.position.copy(hh); if (s === 'R' && this.sl) span(this.sl, el, hh);
      const pit = f[3] || 0, an = V(f[0], f[1] + .075 + Math.max(0, Math.sin(pit)) * .15, f[2]); const [kn, ak] = ik(hp, an, D.ul, D.ll, V(1, .05, sg * .12)); span(q.ul, hp, kn); span(q.ll, kn, ak); span(q.ft, ak, ak.clone().add(V(Math.cos(pit) * .15, -Math.sin(pit) * .15, 0))); this['h' + s] = hh; }
    return this; }
  wp(v) { return v.clone().multiplyScalar(this.s).applyAxisAngle(UP, this.g.rotation.y).add(this.g.position); }
  top() { return this.wp(this.headLocal.clone().add(V(0, DIM.hr + .1, 0))); }
  tint(col, em, rim) { this.m.uniforms.uCol.value.set(col); this.m.uniforms.uEm.value.set(em || '#000'); if (rim !== undefined) this.m.uniforms.uRimK.value = rim; } }
export function run(ph, o = {}) { const a = o.amp ?? 1, f = (p) => { const s = Math.sin(p), c = Math.cos(p); return [-c * .46 * a + .02, Math.max(0, s) * .34 * a, 0, s > 0 ? -.3 + 1.5 * Math.max(0, c) : Math.max(0, -.9 * -c * 0 + (c > .3 ? 0 : 0)) + Math.max(0, c) * .9]; }; const r = f(ph), l = f(ph + Math.PI); r[2] = .08; l[2] = -.08; const sw = Math.cos(ph); return { y: .8 + Math.abs(Math.sin(ph)) * .05 * a, lean: o.lean ?? .24, fR: r, fL: l, hR: [.2 + sw * .34 * a, 1.05 + Math.max(0, sw) * .22, .2], hL: [.2 - sw * .34 * a, 1.05 + Math.max(0, -sw) * .22, -.2], head: -.1 }; }
// ---------- glossy floor ----------
export const REF = { tR: { value: null }, uK: { value: .4 }, uBl: { value: 1 }, uPud: { value: 0 }, uRes: { value: new THREE.Vector2(W, H) } };
export function floor(map, col = '#ffffff', size = [60, 60]) { const m = new THREE.MeshLambertMaterial({ map, color: col }); m.onBeforeCompile = (s) => { Object.assign(s.uniforms, REF); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <fog_vertex>', '#include <fog_vertex>\nvWp=(modelMatrix*vec4(position,1.)).xyz;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vWp; uniform sampler2D tR; uniform float uK,uBl,uPud; uniform vec2 uRes; float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float nn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}`).replace('#include <opaque_fragment>', `#include <opaque_fragment>
{ vec2 u=gl_FragCoord.xy/uRes; vec3 r=vec3(0.); float pd=smoothstep(.42,.58,nn(vWp.xz*.75)*.7+nn(vWp.xz*2.3)*.3); float w=mix(1.,.25,pd*uPud)*uBl; for(int i=0;i<7;i++){ float k=float(i)-3.; r+=texture2D(tR,u+vec2(k*.0012*(hh(vWp.xz*90.)-.5)*w,k*.0042*w)).rgb; } r/=7.; vec3 vv=normalize(cameraPosition-vWp); float fr=mix(.45,1.,pow(1.-abs(vv.y),2.)); float k=uK*fr*mix(1.,mix(.25,1.9,pd),uPud); gl_FragColor.rgb=mix(gl_FragColor.rgb,gl_FragColor.rgb*mix(1.,.45,pd),uPud)+r*k; }`); }; const o = new THREE.Mesh(new THREE.PlaneGeometry(...size), m); o.rotation.x = -Math.PI / 2; o.receiveShadow = true; return o; }
// ---------- picture pipeline ----------
const HF = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false }, rt = (w, h, d = false) => new THREE.WebGLRenderTarget(w, h, { ...HF, depthBuffer: d });
const rA = rt(W, H, true), rAcc = rt(W, H), rR = rt(W / 4, H / 4, true), b1 = rt(270, 480), b1t = rt(270, 480), b2 = rt(90, 160), b2t = rt(90, 160); REF.tR.value = rR.texture;
const qs = new THREE.Scene(), qc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), qm = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); qs.add(qm); qm.frustumCulled = false; const QV = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const sm = (f, un, o = {}) => new THREE.ShaderMaterial({ uniforms: un, vertexShader: QV, fragmentShader: 'varying vec2 u;' + f, depthTest: false, depthWrite: false, ...o });
const mAcc = sm('uniform sampler2D a;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(a,u).rgb,vec3(12.))*k,1.);}', { a: { value: rA.texture }, k: { value: 1 } }, { blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, transparent: true });
const mBr = sm('uniform sampler2D a;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++)c+=texture2D(a,u+(vec2(float(i-2*(i/2)),float(i/2))-.5)*vec2(.0019,.00104)).rgb;c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.75,1.5,l),1.);}', { a: { value: null } });
const mBl = sm('uniform sampler2D a;uniform vec2 d;void main(){vec3 c=vec3(0.);float s=0.;for(int i=-7;i<=7;i++){float w=exp(-float(i*i)/18.);c+=texture2D(a,u+d*float(i)).rgb*w;s+=w;}gl_FragColor=vec4(c/s,1.);}', { a: { value: null }, d: { value: new THREE.Vector2() } });
export const POST = { a: { value: rAcc.texture }, b: { value: b1.texture }, c: { value: b2.texture }, ex: { value: 1 }, fl: { value: 0 }, flC: { value: C('#ffffff') }, sat: { value: 1 }, tint: { value: C('#ffffff') }, vig: { value: 1 }, sd: { value: 0 }, bl: { value: 1 }, fade: { value: 1 }, ab: { value: 0 } };
const mFin = sm(`uniform sampler2D a,b,c;uniform float ex,fl,sat,vig,sd,bl,fade,ab;uniform vec3 flC,tint;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+sd)*43758.5453);}
void main(){vec2 q=u-.5;vec3 x=texture2D(a,u).rgb;if(ab>0.){x.r=texture2D(a,u+q*ab).r;x.b=texture2D(a,u-q*ab).b;}x+=(texture2D(b,u).rgb*.55+texture2D(c,u).rgb*.5)*bl;x*=ex*tint;x+=flC*fl;float l=dot(x,vec3(.3,.59,.11));x=mix(vec3(l),x,sat);x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x*=mix(1.,1.-dot(q*vec2(1.1,.85),q*vec2(1.1,.85))*1.5,vig);x=pow(clamp(x,0.,1.),vec3(1./2.2));x+=(h(u*vec2(1080.,1920.))-.5)*.028;gl_FragColor=vec4(x*fade,1.);}`, POST);
const quad = (m, t, clr) => { qm.material = m; R.setRenderTarget(t); if (clr) { R.setClearColor(0, 1); R.clear(); } const ac = R.autoClear; R.autoClear = false; R.render(qs, qc); R.autoClear = ac; };
const HAL = [[.5, .33], [.25, .67], [.75, .11], [.12, .44], [.62, .78], [.37, .22], [.87, .55], [.06, .89]];
export function frame(t, sub, update, mirror) { // sub: samples per frame, used for both smooth edges and motion blur
  R.setRenderTarget(rAcc); R.setClearColor(0, 1); R.clear(); R.shadowMap.autoUpdate = false; const n = sub;
  for (let i = 0; i < n; i++) { const tt = t + ((i + .5) / n - .5) * .6 / 30; update(tt); LOOK.uFogC.value.copy(scene.fog.color); LOOK.uFog.value.set(scene.fog.near, scene.fog.far); const [jx, jy] = HAL[i % 8]; cam.setViewOffset(W, H, jx - .5, jy - .5, W, H); cam.updateMatrixWorld();
    if (i === 0 || n > 3) { FLOORS.forEach((f) => (f._v = f.visible, f.visible = false)); mirror?.(true); world.scale.y = -1; LOOK.uMir.value = -1; world.updateMatrixWorld(true); R.shadowMap.needsUpdate = false; R.setRenderTarget(rR); R.render(scene, cam); world.scale.y = 1; LOOK.uMir.value = 1; mirror?.(false); FLOORS.forEach((f) => (f.visible = f._v)); world.updateMatrixWorld(true); }
    R.shadowMap.needsUpdate = true; R.setRenderTarget(rA); R.render(scene, cam); mAcc.uniforms.k.value = 1 / n; quad(mAcc, rAcc); }
  update(t); cam.clearViewOffset(); cam.updateMatrixWorld(); mBr.uniforms.a.value = rAcc.texture; quad(mBr, b1, 1); const bl = (s, d, x, y) => { mBl.uniforms.a.value = s.texture; mBl.uniforms.d.value.set(x, y); quad(mBl, d, 1); }; bl(b1, b1t, 1 / 270, 0); bl(b1t, b1, 0, 1 / 480); bl(b1, b2, 1 / 90, 0); bl(b2, b2t, 0, 1 / 160); bl(b2t, b2, 1.6 / 90, 0); bl(b2, b2t, 0, 1.6 / 160); bl(b2t, b2, .01 / 90, 0); POST.sd.value = t * 7.3 % 10; quad(mFin, null); R.setRenderTarget(null); }
export const FLOORS = [];
export const project = (v) => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z < 1]; };
