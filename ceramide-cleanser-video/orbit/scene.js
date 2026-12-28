// Botol CHARMS 3D: dewan marmar, pancaran cahaya, 5 buih bahan mengorbit. window.draw(t) melukis satu bingkai.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
const Q = new URLSearchParams(location.search), AIR = Q.has('air'), pick = (a, b) => AIR ? b : a,   // ?air=1 -> versi dalam air
  W = +(Q.get('w') || 1080), H = Math.round(W * 16 / 9);
await Promise.all(['40px Tenor', '40px Pop', '40px PopB'].map(f => document.fonts.load(f)));
let sd = 7; const R = () => (sd = (sd * 16807) % 2147483647) / 2147483647, L = (a, b, t) => a + (b - a) * t;
const sm = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
const rn = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); rn.setSize(W, H); document.body.append(rn.domElement);
rn.toneMapping = THREE.NeutralToneMapping; rn.toneMappingExposure = 1.0;
const V = (x, y, z) => new THREE.Vector3(x, y, z), C = c => new THREE.Color(c);
const canvasTex = (w, h, f, srgb = true) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

// ---------- pantulan persekitaran (kotak lampu studio hangat)
const es = new THREE.Scene(); es.background = C(pick('#17110b', '#0b3f4d'));
const pan = (c, i, w, h, x, y, z) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: C(c).multiplyScalar(i), side: 2 })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); };
pan('#fff1d8', 9, 9, 9, 0, 12, 0); pan('#ffe9c8', 5, 2.4, 14, -10, 1, 5); pan(pick('#ffe2b8', '#c9f6ff'), 4, 2, 14, 10, 1, 4); pan(pick('#ffca86', '#7fe0e6'), 1.6, 12, 4, 0, -2, -12); pan('#fff6e8', 1.3, 14, 5, 0, 5, 14); pan(pick('#c98f4e', '#3fa9b0'), .7, 30, 30, 0, -10, 0);
const env = new THREE.PMREMGenerator(rn).fromScene(es, .02).texture;

// ---------- tekstur marmar
const marble = (base, vein, n) => canvasTex(1024, 1024, (g, w, h) => {
  g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 260; i++) { g.globalAlpha = .05; g.fillStyle = R() > .5 ? '#fff' : vein; g.beginPath(); g.ellipse(R() * w, R() * h, 30 + R() * 150, 10 + R() * 60, R() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < n; i++) { let x = R() * w, y = R() * h, a = R() * 6; g.globalAlpha = .1 + R() * .35; g.strokeStyle = vein; g.lineWidth = .5 + R() * 2.2; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 40; k++) { a += (R() - .5) * .8; x += Math.cos(a) * 16; y += Math.sin(a) * 16; g.lineTo(x, y); } g.stroke(); }
  g.globalAlpha = 1;
});
const mWall = marble('#a08562', '#4b3720', 40), mFloor = marble('#6d5842', '#d8bd92', 46), mPed = marble('#d9c7a8', '#8d7450', 26);
[mWall, mFloor, mPed].forEach(t => t.wrapS = t.wrapT = THREE.RepeatWrapping);

// ---------- dewan (dilukis berasingan & dikaburkan = kesan kamera)
const hall = new THREE.Scene(), fg = new THREE.Scene(); hall.background = C('#0b0704'); hall.fog = new THREE.Fog('#1b1109', 26, 74); hall.environment = env; hall.environmentIntensity = .1; fg.environment = env; fg.environmentIntensity = .4;
const FL = -8.6;
const wallM = new THREE.MeshStandardMaterial({ map: mWall, roughness: .55, color: '#c9a77a' });
const N = 14, RR = 27, bays = [];
for (let i = 0; i < N; i++) {
  const a = i / N * Math.PI * 2, g = new THREE.Group(); g.position.set(Math.sin(a) * RR, FL, Math.cos(a) * RR); g.rotation.y = a + Math.PI; hall.add(g); bays.push([a, g]);
  const col = x => { const p = new THREE.Group(); p.position.x = x; const add = (geo, y) => { const m = new THREE.Mesh(geo, wallM); m.position.y = y; p.add(m); }; add(new THREE.BoxGeometry(2.7, 1.2, 2.7), .6); add(new THREE.CylinderGeometry(.95, 1.08, 15, 28), 8.7); add(new THREE.CylinderGeometry(1.5, 1, .9, 28), 16.6); add(new THREE.BoxGeometry(3.1, .7, 3.1), 17.4); g.add(p); };
  col(-6);
  const s = new THREE.Shape(); s.moveTo(-6, 0); s.lineTo(-6, 14); s.lineTo(6, 14); s.lineTo(6, 0); s.lineTo(4.6, 0); s.absarc(0, 0, 4.6, 0, Math.PI, false); s.lineTo(-6, 0);
  const ar = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 1.6, bevelEnabled: true, bevelSize: .18, bevelThickness: .18, curveSegments: 40 }), wallM.clone()); ar.material.map = mWall.clone(); ar.material.map.repeat.set(.09, .09); ar.position.set(0, 17.6, -.8); g.add(ar);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(13, 34), new THREE.MeshStandardMaterial({ map: mWall, color: '#6e5236', roughness: .8 })); back.position.set(0, 15, -6); g.add(back);
  const niche = new THREE.PointLight('#ffb468', 34, 17, 1.5); niche.position.set(0, 4, -3); g.add(niche);
  const gl = new THREE.Mesh(new THREE.SphereGeometry(.16, 10, 10), new THREE.MeshBasicMaterial({ color: C('#ffc477').multiplyScalar(5) })); for (const [x, y] of [[-3, .5], [3, .5], [-4.4, 11.5], [4.4, 11.5]]) { const q = gl.clone(); q.position.set(x, y, -.6); g.add(q); }
}
const hem = new THREE.HemisphereLight('#ffdfb4', '#3a2616', .5); hall.add(hem);
const hs = new THREE.PointLight('#ffe0b0', 420, 60, 1.6); hs.position.set(0, 14, 0); hall.add(hs);
const checker = (sc, m) => { m.map = mFloor.clone(); m.map.repeat.set(sc, sc); return m; };
const fMat = checker(9, new THREE.MeshStandardMaterial({ roughness: .22, metalness: .1, color: '#a78a66', envMapIntensity: .6 }));
const floor = new THREE.Mesh(new THREE.CircleGeometry(60, 80), fMat); floor.rotation.x = -Math.PI / 2; floor.position.y = FL; hall.add(floor);
// kolam cahaya di lantai
const poolT = canvasTex(512, 512, (g, w) => { const q = g.createRadialGradient(256, 256, 20, 256, 256, 256); q.addColorStop(0, 'rgba(255,222,170,.95)'); q.addColorStop(.45, 'rgba(255,196,120,.32)'); q.addColorStop(1, 'rgba(255,170,80,0)'); g.fillStyle = q; g.fillRect(0, 0, w, w); });
const pool = (sc, r, y, o) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(r * 2, r * 2), new THREE.MeshBasicMaterial({ map: poolT, transparent: true, blending: 2, depthWrite: false, opacity: o })); m.rotation.x = -Math.PI / 2; m.position.y = y; sc.add(m); };
pool(hall, 14, FL + .03, .55);
// pengunjung (siluet)
const person = (long) => canvasTex(256, 640, (g) => { g.fillStyle = '#0d0805'; g.beginPath(); g.ellipse(128, 62, 31, 40, 0, 0, 7); g.fill(); if (long) { g.beginPath(); g.moveTo(94, 60); g.quadraticCurveTo(80, 150, 88, 215); g.lineTo(168, 215); g.quadraticCurveTo(176, 150, 162, 60); g.fill(); }
  g.beginPath(); g.moveTo(112, 92); g.quadraticCurveTo(104, 116, 70, 126); g.quadraticCurveTo(50, 136, 47, 190); g.lineTo(42, 330); g.lineTo(62, 334); g.lineTo(72, 230); g.lineTo(76, 350); g.lineTo(80, 620); g.lineTo(120, 626); g.lineTo(127, 400); g.lineTo(136, 626); g.lineTo(176, 620); g.lineTo(180, 350); g.lineTo(184, 230); g.lineTo(194, 334); g.lineTo(214, 330); g.lineTo(209, 190); g.quadraticCurveTo(206, 136, 186, 126); g.quadraticCurveTo(152, 116, 144, 92); g.fill(); });
const pT = [person(0), person(1)], people = [];
for (const [x, z, h, k] of [[-6.9, -2.5, 5.2, 0], [7.2, -3.5, 5, 1], [-9.5, -11, 5, 1], [9.4, -13, 5.2, 0], [-4.6, -17, 5, 0], [12, 1, 5.2, 0], [-13, 1, 5, 1], [2, -20, 5, 1]]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(h * .4, h), new THREE.MeshBasicMaterial({ map: pT[k], transparent: true, alphaTest: .4, color: '#fff' })); m.position.set(x, FL + h / 2 - .1, z); hall.add(m); people.push(m); }

// ---------- dalam air
const CA = `float caus(vec2 p,float t){vec2 q=mod(p*6.2832,6.2832)-250.;vec2 i=q;float c=1.;for(int n=0;n<4;n++){float k=t*(1.-3.5/float(n+1));i=q+vec2(cos(k-i.x)+sin(k+i.y),sin(k-i.y)+cos(k+i.x));c+=1./length(vec2(q.x/(sin(i.x+k)/.005),q.y/(cos(i.y+k)/.005)));}c/=4.;c=1.17-pow(c,1.4);return pow(abs(c),8.);}`;
const ut = { value: 0 }, sea = [];
const caustic = (m, sc, k) => { m.onBeforeCompile = h => { h.uniforms.ut = ut; h.vertexShader = 'varying vec3 wq,wn;\n' + h.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\nwq=(modelMatrix*vec4(transformed,1.)).xyz;wn=mat3(modelMatrix)*objectNormal;');
  h.fragmentShader = 'varying vec3 wq,wn;uniform float ut;\n' + CA + '\n' + h.fragmentShader.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\nfloat cz=caus((wq.xz+wq.y*vec2(.35,.2))*${sc.toFixed(3)},ut*.55+3.);totalEmissiveRadiance+=vec3(.75,1.,.95)*min(cz,1.4)*${k.toFixed(2)}*(.25+.75*max(normalize(wn).y,0.))*diffuseColor.rgb;`); }; return m; };
if (AIR) {
  hall.children.forEach(o => o.visible = false); hall.background = null; hall.fog = new THREE.FogExp2('#0e6f80', .021); hall.environmentIntensity = .5;
  const add = o => { hall.add(o); return o; };
  const sky = add(new THREE.Mesh(new THREE.SphereGeometry(95, 48, 32), new THREE.ShaderMaterial({ side: 1, depthWrite: false, fog: false, uniforms: { ut }, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 p;uniform float ut;void main(){float y=p.y;vec3 c=mix(vec3(.004,.075,.115),vec3(.01,.24,.30),smoothstep(-.3,.02,y));c=mix(c,vec3(.05,.55,.60),smoothstep(0.,.32,y));c=mix(c,vec3(.45,1.05,1.0),smoothstep(.24,.6,y));gl_FragColor=vec4(c,1.);}` })));
  const surf = add(new THREE.Mesh(new THREE.PlaneGeometry(190, 190), new THREE.ShaderMaterial({ side: 2, transparent: true, depthWrite: false, blending: 2, uniforms: { ut }, vertexShader: 'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}', fragmentShader: CA + `varying vec3 w;uniform float ut;void main(){float d=length(w.xz);float c=caus(w.xz*.035,ut*.5)+.6*caus(w.zx*.07+.3,ut*.6);float f=exp(-d*.026)*smoothstep(80.,34.,d);gl_FragColor=vec4(vec3(.62,1.,.96)*(c*1.1+.18)*f,1.);}` }))); surf.rotation.x = Math.PI / 2; surf.position.y = 15;
  // dasar pasir beralun
  const sg = new THREE.PlaneGeometry(150, 150, 260, 260), sp = sg.attributes.position; for (let i = 0; i < sp.count; i++) { const x = sp.getX(i), y = sp.getY(i), d = Math.hypot(x, y), k = sm(5.5, 11, d); sp.setZ(i, k * (.17 * Math.sin(y * 1.5 + Math.sin(x * .35) * 2.2 + x * .3) + .5 * Math.sin(x * .13 + 1) * Math.cos(y * .11) + sm(18, 60, d) * 3.2 * (Math.sin(x * .07) * Math.cos(y * .06 + 2) + .5))); } sg.computeVertexNormals();
  const sandT = canvasTex(1024, 1024, (g, w, h) => { g.fillStyle = '#d9cba6'; g.fillRect(0, 0, w, h); for (let i = 0; i < 26000; i++) { g.globalAlpha = .25; g.fillStyle = ['#fff6d8', '#a9966b', '#c9b88e', '#8f7d58'][i % 4]; g.fillRect(R() * w, R() * h, 1 + R() * 2.4, 1 + R() * 2.4); } g.globalAlpha = 1; }); sandT.wrapS = sandT.wrapT = 1000; sandT.repeat.set(16, 16);
  const sand = add(new THREE.Mesh(sg, caustic(new THREE.MeshStandardMaterial({ map: sandT, roughness: .95, color: '#a8d2c4' }), .085, 1.5))); sand.rotation.x = -Math.PI / 2; sand.position.y = FL;
  // batu & rumpai laut
  const rockM = caustic(new THREE.MeshStandardMaterial({ map: mWall, color: '#5f8f90', roughness: .9 }), .12, .9);
  const rock = (r, x, z, sy, sd2) => { const q = new THREE.IcosahedronGeometry(r, 5), v = q.attributes.position; for (let i = 0; i < v.count; i++) { const a = v.getX(i) / r, b = v.getY(i) / r, c = v.getZ(i) / r, f = 1 + .22 * Math.sin(a * 3.1 + sd2) * Math.cos(b * 2.7 + sd2) + .12 * Math.sin(c * 6.3 + a * 5 + sd2) + .05 * Math.sin(b * 14 + a * 11); v.setXYZ(i, a * r * f, b * r * f * sy, c * r * f); } q.computeVertexNormals(); const m = add(new THREE.Mesh(q, rockM)); m.position.set(x, FL + r * sy * .25, z); };
  [[2.4, -10, -9, .8, 1], [1.4, -7.4, -6.5, .7, 3], [3.2, 12, -13, .95, 5], [1.5, 8.6, -7.5, .7, 8], [5, -19, -24, 1.3, 2], [6, 20, -30, 1.4, 7], [2.2, 15, -3, .8, 11], [2.4, -15, 0, .8, 13], [4.4, 2, -36, 1.2, 17], [1.1, 7.2, 5, .6, 19], [1.1, -8, 4.5, .6, 23]].forEach(a => rock(...a));
  const wm = [caustic(new THREE.MeshStandardMaterial({ color: '#2f8f62', side: 2, roughness: .7 }), .1, .8), caustic(new THREE.MeshStandardMaterial({ color: '#7aa83e', side: 2, roughness: .7 }), .1, .8)];
  for (let c = 0; c < 26; c++) { const a = R() * 6.28, d = 8.5 + R() * 14, cx = Math.sin(a) * d, cz = Math.cos(a) * d; for (let i = 0; i < 6; i++) { const h = 1.6 + R() * 3.6, q = new THREE.PlaneGeometry(.26 + R() * .18, h, 1, 14), v = q.attributes.position, b = v.array.slice(); for (let k = 0; k < v.count; k++) b[k * 3] *= 1 - .85 * Math.pow(b[k * 3 + 1] / h + .5, 2); const m = add(new THREE.Mesh(q, wm[(c + i) % 2])); m.position.set(cx + R() * 1.6 - .8, FL + h / 2 - .15, cz + R() * 1.6 - .8); m.rotation.y = R() * 6; sea.push([q, b, h, R() * 6]); } }
  add(new THREE.HemisphereLight('#a8f4f0', '#0f5560', 1.5)); const sun = add(new THREE.DirectionalLight('#dcfffa', 1.7)); sun.position.set(4, 20, 3);
}
// ---------- pentas batu
const pm = new THREE.MeshPhysicalMaterial({ map: mPed, roughness: .42, clearcoat: .4, clearcoatRoughness: .3, color: pick('#d8cab2', '#e3ece4') }); if (AIR) caustic(pm, .13, .95);
const cyl = (r1, r2, h, y) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, 120), pm); m.position.y = y; m.receiveShadow = m.castShadow = true; fg.add(m); return m; };
cyl(5.2, 5.35, .9, FL + .45); cyl(3.15, 3.2, 2.5, FL + 2.1); 
const PT = FL + 3.35;
const gold = new THREE.MeshStandardMaterial({ color: '#d8a94e', metalness: 1, roughness: .25 });
for (const [r, y] of [[5.22, FL + .9], [3.17, PT], [3.22, FL + .92]]) { const m = new THREE.Mesh(new THREE.TorusGeometry(r, .035, 8, 140), gold); m.rotation.x = Math.PI / 2; m.position.y = y; fg.add(m); }
const plate = new THREE.Mesh(new THREE.CylinderGeometry(3.19, 3.235, 2.3, 80, 1, true, -.95, 1.9), new THREE.MeshStandardMaterial({ transparent: true, roughness: .5, map: canvasTex(2048, 780, (g, w) => { g.textAlign = 'center'; g.fillStyle = '#2c1b08'; g.font = '190px Tenor'; g.letterSpacing = '14px'; g.fillText('CHARMS', w / 2, 245); g.font = '104px Tenor'; g.letterSpacing = '5px'; g.fillText('Ceramide Hybrid Gentle Cleanser', w / 2, 430); g.font = '74px Tenor'; g.letterSpacing = '8px'; g.fillText('5X Ceramide  •  Zinc PCA  •  Betaine', w / 2, 590); }) })); plate.position.y = FL + 2.1; const plateG = new THREE.Group(); plateG.add(plate); fg.add(plateG);
const rim = new THREE.Mesh(new THREE.CircleGeometry(5.3, 90), new THREE.ShadowMaterial({ opacity: .3 })); // bayang lembut
if (!AIR) pool(fg, 5, FL + .915, .16); if (!AIR) pool(fg, 3.1, PT + .02, .42);

// ---------- botol
const bot = new THREE.Group(); fg.add(bot);
const white = new THREE.MeshPhysicalMaterial({ color: '#f4f2f4', roughness: .3, clearcoat: .7, clearcoatRoughness: .18 }); if (AIR) caustic(white, .1, .35);
const lathe = (p, m, s = 128) => new THREE.Mesh(new THREE.LatheGeometry(p.map(q => new THREE.Vector2(...q)), s), m);
const body = lathe([[0, 0], [.8, 0], [.9, .03], [.97, .1], [1, .22], [1, 5.02], [.985, 5.1], [.93, 5.16], [.6, 5.2], [0, 5.2]], white); bot.add(body);
const lt = await new THREE.TextureLoader().loadAsync('label.jpg'); lt.colorSpace = THREE.SRGBColorSpace; lt.anisotropy = 16;
const TH = 62 * Math.PI / 180 * 2, lab = new THREE.Mesh(new THREE.CylinderGeometry(1.004, 1.004, 4.0, 96, 1, true, -TH / 2, TH), new THREE.MeshPhysicalMaterial({ map: lt, emissive: '#ffffff', emissiveMap: lt, emissiveIntensity: .16, roughness: .36, clearcoat: .45, clearcoatRoughness: .25 })); lab.position.y = .6 + 2; bot.add(lab);
bot.add(lathe([[.0, 5.2], [.74, 5.2], [.74, 5.72], [.7, 5.8], [.45, 5.86], [.4, 6.35], [.34, 6.4], [0, 6.4]], white));     // kolar pam
const head = lathe([[0, 6.38], [.4, 6.38], [.42, 6.45], [.42, 6.8], [.36, 6.9], [0, 6.92]], white); bot.add(head);
const noz = new THREE.Mesh(new THREE.CapsuleGeometry(.15, .5, 8, 20), white); noz.rotation.z = Math.PI / 2; noz.position.set(-.42, 6.74, 0); bot.add(noz);
const glass = (tint, base, pow, rimI) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: 0, uniforms: { tint: { value: C(tint) }, base: { value: base }, pw: { value: pow }, ri: { value: rimI }, op: { value: 1 } },
  vertexShader: 'varying vec3 n,v,p;varying float vy;void main(){vec4 m=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-m.xyz);p=normalize(mat3(modelMatrix)*normal);vy=position.y;gl_Position=projectionMatrix*m;}',
  fragmentShader: `varying vec3 n,v,p;varying float vy;uniform vec3 tint;uniform float base,pw,ri,op;
  float sp(vec3 l,float s){vec3 r=reflect(-v,normalize(n));return smoothstep(1.-s,1.-s*.35,dot(r,normalize(l)));}
  void main(){vec3 N=normalize(n);float f=pow(1.-abs(dot(N,normalize(v))),pw);
  vec3 iri=.5+.5*cos(6.283*(f*1.3+vec3(0.,.33,.67)));vec3 c=mix(tint,tint*(.65+.7*iri),.35);
  float s=sp(vec3(-.55,.75,.5),.022)*.9+sp(vec3(.7,.35,.55),.006)*.7+sp(vec3(.35,-.8,.4),.014)*.22;
  float a=clamp(base+f*ri+s,0.,1.);gl_FragColor=vec4(c*(.55+f*.9)+s*vec3(1.6,1.5,1.35),a*op);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  }` });
const capP = [[1.0, 5.12], [1.015, 5.3], [1.0, 7.0], [.98, 7.2], [.92, 7.36], [.8, 7.46], [.6, 7.5], [0, 7.52]];
const cap = lathe(capP, new THREE.MeshPhysicalMaterial({ color: '#e9f0f4', transparent: true, opacity: .34, roughness: .25, clearcoat: 1, clearcoatRoughness: .08, side: 2, depthWrite: false })); cap.renderOrder = 2; bot.add(cap);
const capR = lathe(capP, glass('#fff5e4', .02, 2.6, .75)); capR.renderOrder = 3; bot.add(capR);
bot.children.forEach(m => { if (m !== cap && m !== capR) m.castShadow = true; });

// ---------- lampu
const key = new THREE.SpotLight(pick('#fff0dc', '#eafffb'), 520, 60, .42, .7, 1.7); key.position.set(0, 21, 2.2); key.target.position.set(0, -4, 0); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.radius = 6; key.shadow.bias = -.0005; fg.add(key, key.target); rn.shadowMap.enabled = true;
const front = new THREE.DirectionalLight('#fffaf4', 2.2), side = new THREE.DirectionalLight(pick('#ffc98a', '#7fe9f0'), 1.0); fg.add(front, front.target, side);
// ---------- pancaran cahaya
const beam = new THREE.Mesh(new THREE.CylinderGeometry(2.0, 4.6, 34, 160, 1, true), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: 2, side: 1, uniforms: { t: { value: 0 } }, vertexShader: 'varying vec3 n,v;varying vec2 u;void main(){u=uv;vec4 m=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}', fragmentShader: `varying vec3 n,v;varying vec2 u;uniform float t;void main(){float f=pow(abs(dot(normalize(n),normalize(v))),2.6);float s=.9+.1*sin(u.x*62.832+t*.6)*sin(u.x*25.133-t*.4);float y=smoothstep(0.,.18,u.y)*mix(.28,1.,u.y*u.y);gl_FragColor=vec4(${pick('vec3(1.,.8,.52)*.7', 'vec3(.55,1.,.95)*.42')}*f*s*y,1.);}` })); beam.position.y = 9; beam.renderOrder = -1; fg.add(beam);
// ---------- debu emas
const dn = 420, dp = new Float32Array(dn * 3), ds = []; for (let i = 0; i < dn; i++) ds.push([R() * 6.28, Math.sqrt(R()) * 9, R() * 24 - 9, .15 + R() * .5, R() * 6]);
const dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.BufferAttribute(dp, 3));
const dust = new THREE.Points(dg, new THREE.PointsMaterial({ size: .13, map: poolT, transparent: true, blending: 2, depthWrite: false, color: C(pick('#ffd48a', '#9fe8e6')).multiplyScalar(pick(1.5, .7)) })); fg.add(dust);

const rays = [], air = []; let ag;
if (AIR) {
  const rt2 = canvasTex(64, 512, (g, w, h) => { const a = g.createLinearGradient(0, 0, w, 0); a.addColorStop(0, 'rgba(255,255,255,0)'); a.addColorStop(.5, 'rgba(255,255,255,1)'); a.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = a; g.fillRect(0, 0, w, h); g.globalCompositeOperation = 'destination-in'; const b = g.createLinearGradient(0, 0, 0, h); b.addColorStop(0, 'rgba(0,0,0,1)'); b.addColorStop(.55, 'rgba(0,0,0,.4)'); b.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = b; g.fillRect(0, 0, w, h); });
  for (let i = 0; i < 16; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.2 + R() * 3.4, 34), new THREE.MeshBasicMaterial({ map: rt2, transparent: true, blending: 2, depthWrite: false, fog: false, color: '#9ffaf0' })); const x = (i - 7.5) * 2.1 + R(); m.position.set(x, 2.5, -9 - R() * 9); m.rotation.z = x * .018 + .06; hall.add(m); rays.push([m, R() * 6, .1 + R() * .16, m.position.clone()]); }
  const bt = canvasTex(128, 128, g => { const a = g.createRadialGradient(64, 64, 30, 64, 64, 60); a.addColorStop(0, 'rgba(255,255,255,.05)'); a.addColorStop(.72, 'rgba(225,255,255,.22)'); a.addColorStop(.93, 'rgba(240,255,255,.95)'); a.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = a; g.beginPath(); g.arc(64, 64, 61, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(44, 42, 11, 7, -.7, 0, 7); g.fill(); g.globalAlpha = .5; g.beginPath(); g.arc(84, 88, 5, 0, 7); g.fill(); });
  for (const [size, n] of [[.17, 150], [.34, 80], [.6, 24]]) { const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); const d = []; for (let i = 0; i < n; i++) { const c = i % 3; d.push([R() * 6.28, c ? 1.5 + R() * 1.6 : 4.5 + R() * 6, R() * 24, 1.5 + size * 3 + R() * .9, R() * 6]); } const p = new THREE.Points(q, new THREE.PointsMaterial({ size, map: bt, transparent: true, depthWrite: false })); p.renderOrder = 6; p.frustumCulled = false; fg.add(p); air.push([q, d]); }
}
// ---------- bahan dalam buih
const std = (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: .45, ...o }), ball = (r, m, x, y, z, s = 24) => { const q = new THREE.Mesh(new THREE.SphereGeometry(r, s, s), m); q.position.set(x, y, z); return q; };
const stick = (a, b, r, m) => { const d = b.clone().sub(a), q = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), 12), m); q.position.copy(a).addScaledVector(d, .5); q.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); return q; };
function ceramide() { // molekul lipid: kepala + dua ekor
  const g = new THREE.Group(), A = std('#f0b429', { metalness: .55, roughness: .2, clearcoat: 1 }), B = std('#fff4d6', { roughness: .2, clearcoat: 1 }), O = std('#e2603a', { roughness: .25, clearcoat: 1 }), rod = std('#e8d6a8', { metalness: .6, roughness: .3 });
  const chain = (x, z, n, s) => { let pr = V(0, .42, 0); for (let i = 0; i < n; i++) { const p = V(x * (1 + i * .05) + (i % 2 ? .1 : -.1) * s, .2 - i * .17, z + (i % 2 ? .06 : -.06)); g.add(stick(pr, p, .035, rod), ball(.105, i % 2 ? A : B, p.x, p.y, p.z)); pr = p; } };
  chain(-.24, .05, 6, 1); chain(.24, -.05, 6, -1); const h = V(0, .42, 0); g.add(ball(.16, A, 0, .42, 0));
  for (const [x, y, z, m] of [[-.26, .6, .1, O], [.27, .58, -.08, O], [.02, .72, .06, B]]) g.add(stick(h, V(x, y, z), .035, rod), ball(.12, m, x, y, z)); return g; }
function beet() { // bit gula (sumber betaine)
  const g = new THREE.Group(), t = canvasTex(512, 512, (c, w, h) => { const q = c.createLinearGradient(0, 0, 0, h); q.addColorStop(0, '#8f2349'); q.addColorStop(.35, '#a92b56'); q.addColorStop(1, '#c98a78'); c.fillStyle = q; c.fillRect(0, 0, w, h); for (let i = 0; i < 70; i++) { c.globalAlpha = .1 + R() * .22; c.strokeStyle = R() > .5 ? '#5a1230' : '#d98a96'; c.lineWidth = 1 + R() * 3; const y = R() * h; c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(w / 3, y + R() * 14 - 7, w * .66, y + R() * 14 - 7, w, y); c.stroke(); } });
  const m = lathe([[0, -.85], [.03, -.8], [.07, -.62], [.2, -.4], [.4, -.18], [.48, .02], [.44, .2], [.28, .33], [.1, .38], [0, .38]].map(p => p), std('#fff', { map: t, roughness: .5, clearcoat: .35 }), 48); g.add(m);
  const lf = canvasTex(256, 512, (c) => { c.fillStyle = '#3f8a34'; c.beginPath(); c.moveTo(128, 505); c.bezierCurveTo(10, 330, 20, 100, 128, 6); c.bezierCurveTo(236, 100, 246, 330, 128, 505); c.fill(); c.strokeStyle = '#b8386a'; c.lineWidth = 10; c.beginPath(); c.moveTo(128, 505); c.lineTo(128, 60); c.stroke(); c.lineWidth = 3; c.strokeStyle = '#9fc77a'; for (let i = 0; i < 7; i++) { const y = 430 - i * 52; c.beginPath(); c.moveTo(128, y); c.lineTo(52, y - 60); c.moveTo(128, y); c.lineTo(204, y - 60); c.stroke(); } });
  for (let i = 0; i < 7; i++) { const q = new THREE.PlaneGeometry(.34, .72, 6, 14), p = q.attributes.position; for (let k = 0; k < p.count; k++) { const y = p.getY(k) + .36, x = p.getX(k); p.setXYZ(k, x, y, y * y * .55 - x * x * 1.6 + Math.sin(y * 16) * .015); } q.computeVertexNormals(); const l = new THREE.Mesh(q, std('#fff', { map: lf, alphaTest: .5, side: 2, roughness: .5 })), h = new THREE.Group(); l.position.y = .34; h.rotation.y = i / 7 * 6.28 + .3; h.add(l); h.children[0].rotation.x = .12 + (i % 2) * .22; g.add(h); } g.scale.setScalar(.95); g.position.y = -.02; g.rotation.z = -.22; const o = new THREE.Group(); o.add(g); return o; }
function zinc() { // mineral zink
  const g = new THREE.Group(), m = std('#b9c3cf', { metalness: .92, roughness: .24, flatShading: true });
  const rock = (r, x, y, z, k) => { let q = new THREE.IcosahedronGeometry(r, 2); const p = q.attributes.position, h = (a, b, c) => { const s = Math.sin(a * 12.9 + b * 78.2 + c * 37.7 + k) * 43758.5; return s - Math.floor(s); }; for (let i = 0; i < p.count; i++) { const a = p.getX(i), b = p.getY(i), c = p.getZ(i), f = .74 + .42 * h(Math.round(a * 50) / 50, Math.round(b * 50) / 50, Math.round(c * 50) / 50); p.setXYZ(i, a * f * 1.1, b * f * .85, c * f); } q.computeVertexNormals(); const o = new THREE.Mesh(q, m); o.position.set(x, y, z); return o; };
  g.add(rock(.52, 0, 0, 0, 1), rock(.3, .42, -.16, .15, 4), rock(.27, -.4, -.18, .12, 9), rock(.2, .08, .42, .05, 5)); return g; }
function drops() { // titisan gliserin
  const g = new THREE.Group(), prof = s => { const a = []; for (let i = 0; i <= 40; i++) { const t = i / 40 * Math.PI, r = Math.sin(t) * Math.pow(Math.sin(t / 2), 1.5); a.push([Math.max(0, r) * .62 * s, Math.cos(t) * .72 * s]); } return a.reverse(); };
  for (const [s, x, y, z] of [[1, 0, .02, 0], [.45, -.5, -.3, .15], [.36, .5, -.36, .1], [.3, .42, .36, -.1]]) { const o = new THREE.Group(), b = lathe(prof(s), new THREE.MeshPhysicalMaterial({ color: '#cfe8f2', transparent: true, opacity: .42, roughness: .03, metalness: .1, clearcoat: 1, envMapIntensity: 1.6 }), 64), c = lathe(prof(s), glass('#e6f6ff', .06, 1.9, .95), 64); b.renderOrder = 4; c.renderOrder = 5; o.add(b, c); o.position.set(x, y, z); g.add(o); } return g; }
function soy() { // kacang soya (sumber lecithin)
  const g = new THREE.Group(), m = std('#e3bd6a', { roughness: .38, clearcoat: .35 }), hi = std('#8a5a24'); let k = 0;
  for (const [x, y, z] of [[0, -.28, .1], [-.36, -.25, .05], [.36, -.26, .02], [.17, -.3, .4], [-.2, -.3, .4], [0, -.28, -.32], [-.18, .02, .1], [.2, .03, .12], [.02, .02, -.18], [.02, .3, .06]]) { const b = new THREE.Group(), q = ball(.21, m, 0, 0, 0, 32); q.scale.set(1.18, .95, 1); const e = ball(.05, hi, 0, 0, .2, 12); e.scale.set(1.7, .6, .35); b.add(q, e); b.position.set(x, y, z); b.rotation.set(R() * 1.2 - .6, R() * 2 - 1, R() * 3); g.add(b); }
  const pg = std('#7fa63c', { roughness: .55 }); const pod = new THREE.Group(); for (let i = 0; i < 3; i++) { const q = ball(.17, pg, (i - 1) * .27, Math.sin(i * 1.57) * .05, 0); q.scale.set(1.15, .85, .75); pod.add(q); } pod.position.set(-.1, .52, -.02); pod.rotation.z = .35; g.add(pod); g.scale.setScalar(.98); return g; }
const ING = [[ceramide, '5X Ceramides', 1.45, 4.2], [zinc, 'Zinc PCA', 1.35, 1.3], [beet, 'Betaine', 1.35, -1.8]];
const bub = ING.map(([f, name, r, y], i) => { const g = new THREE.Group(), inn = f(); inn.scale.multiplyScalar(r * .82); g.add(inn);
  const b = new THREE.Mesh(new THREE.SphereGeometry(r, 72, 72), glass(pick('#ffe9c6', '#dffaff'), .035, 2.7, .85)); b.renderOrder = 8; g.add(b);
  const l = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false, depthTest: false, map: canvasTex(1024, 270, (c, w) => { c.font = '76px Pop'; c.textAlign = 'center'; const ln = name.split('|'), q = Math.max(...ln.map(x => c.measureText(x).width)) / 2 + 48, h = 34 + ln.length * 84; c.fillStyle = pick('rgba(28,17,7,.66)', 'rgba(3,42,54,.7)'); c.beginPath(); c.roundRect(w / 2 - q, 8, q * 2, h, 56); c.fill(); c.strokeStyle = pick('rgba(226,184,103,.8)', 'rgba(170,240,240,.8)'); c.lineWidth = 3; c.stroke(); c.fillStyle = pick('#fff3d6', '#f2fffd'); ln.forEach((x, k) => c.fillText(x, w / 2, 93 + k * 84)); }) })); l.scale.set(3.9, 1.03, 1); l.position.y = -r - .4; l.renderOrder = 20; g.add(l); fg.add(g); return { g, inn, l, b, r, y, ph: i / ING.length * Math.PI * 2 }; });

// ---------- pemprosesan akhir
const cam = new THREE.PerspectiveCamera(34, W / H, .5, 200), rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 }), cp = new EffectComposer(rn, rt);
const blur = d => new ShaderPass({ uniforms: { tDiffuse: { value: null }, d: { value: d.multiplyScalar(1 / 1080) } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 u;uniform vec2 d;uniform sampler2D tDiffuse;void main(){vec4 s=vec4(0.);float w=0.;for(int i=-6;i<=6;i++){float k=exp(-float(i*i)/16.);s+=k*texture2D(tDiffuse,u+d*float(i));w+=k;}gl_FragColor=s/w;}' });
const fr = new RenderPass(fg, cam); fr.clear = false; fr.clearDepth = true;
cp.addPass(new RenderPass(hall, cam)); cp.addPass(blur(new THREE.Vector2(.85, 0))); cp.addPass(blur(new THREE.Vector2(0, .48))); cp.addPass(fr);
cp.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .2, .6, .93));
const fin = new ShaderPass({ uniforms: { ut: { value: 0 }, tDiffuse: { value: null } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 u;uniform float ut;uniform sampler2D tDiffuse;void main(){vec2 o=${pick('vec2(0.)', 'vec2(sin(u.y*17.+ut*1.5)+.5*sin(u.y*41.-ut*2.1),cos(u.x*13.+ut*1.2))*vec2(.0016,.0008)')};vec4 c=texture2D(tDiffuse,u+o);float v=smoothstep(1.05,.35,length((u-.5)*vec2(1.,1.15)));gl_FragColor=vec4(c.rgb*mix(.42,1.,v),1.);}` }); cp.addPass(fin);
cp.addPass(new OutputPass());

// ---------- gerakan: babak 1 (0-7s) masuk + mengelilingi; babak 2 (7-13s) dari depan, berakhir pada pentas
// ?masuk=1: bahan masuk satu demi satu (berpusing masuk -> berhenti di depan -> mengelilingi botol)
const MASUK = Q.has('masuk'), TM = [2.7, 6.5, 10.0], TK = [6.0, 9.5, 13.0];   // masa masuk & masa ke orbit
window.DUR = MASUK ? 17 : 13; const CUT = MASUK ? 99 : 7;
window.draw = t => {
  const two = t >= CUT, k = two ? sm(CUT - .6, 12.4, t) : sm(-.8, CUT + .4, t);
  let D = two ? L(33, 27.5, k) : L(36, 28, k), az = two ? L(-.1, .0, k) : L(-.42, .62, k), cy = two ? L(3.2, .4, k) : L(4, 1.6, k), ty = two ? L(-.3, -1.3, k) : L(-.8, -.3, k);
  if (MASUK) { const q = t / DUR; D = L(35, 30.5, sm(0, 1, q)); az = -.3 * Math.cos(q * Math.PI * 1.6); cy = L(3.4, 1.4, q); ty = L(.2, .5, q); }
  cam.position.set(Math.sin(az) * D, cy, Math.cos(az) * D); cam.lookAt(0, ty, 0); cam.updateMatrixWorld();
  const by = L(-3.9, two ? -4.35 : -3.9, two ? k : 0) + Math.sin(t * 1.3) * .12; bot.position.y = by; bot.rotation.y = az * .72 + Math.sin(t * .7) * .1; plateG.rotation.y = az * .8;
  front.position.set(Math.sin(az + .35) * 10, 5, Math.cos(az + .35) * 10); side.position.set(Math.sin(az - 1.9) * 10, 4, Math.cos(az - 1.9) * 10);
  const spin = two ? .8 * (DUR - t) : -t * .8, OR = 3.2;
  for (const [i, b] of bub.entries()) { const a = b.ph + spin; b.g.position.set(Math.sin(a) * OR, b.y + Math.sin(t * 1.1 + i * 1.7) * .22 - (two ? .3 * k : 0), Math.cos(a) * OR * .95); b.inn.rotation.y = t * .55 + i; b.b.rotation.y = -b.inn.rotation.y;
    const dz = Math.sin(a) * Math.sin(az) + Math.cos(a) * Math.cos(az); b.l.material.opacity = sm(-.75, .1, dz); b.b.renderOrder = 8 + Math.round((dz + 1) * 4); b.l.renderOrder = 30; }
  if (MASUK) bub.forEach((b, i) => {
    const R = V(Math.cos(az), 0, -Math.sin(az)), Fw = V(Math.sin(az), 0, Math.cos(az)), sx = i % 2 ? -1 : 1, u = (t - TM[i]) / 1.5, e = 1 - Math.pow(1 - Math.min(Math.max(u, 0), 1), 3), o = sm(TK[i], TK[i] + 1.2, t);
    b.g.visible = u > 0; if (u <= 0) return;
    const at = (x, y, z) => V(0, y, 0).addScaledVector(R, x).addScaledVector(Fw, z), sp = (1 - e) * 3.2, an = e * Math.PI * 3;
    const front = at(sx * L(9.5, 2.25, e) + Math.sin(an) * sp, L(3.5, -.6, e) + Math.cos(an) * sp + Math.sin(t * 1.4) * .12, 6.5 + Math.cos(an) * sp * .8);
    const orb = b.g.position.clone(); orb.y -= .8; b.g.position.lerpVectors(front, orb, o); b.g.scale.setScalar(L(1.32, 1, o));
    b.inn.rotation.y = t * .8 + i + (1 - e) * 9; b.b.rotation.y = -b.inn.rotation.y; b.l.material.opacity *= o; if (o < 1) b.b.renderOrder = 13; });
  for (let i = 0; i < dn; i++) { const [a, r, y, s, p] = ds[i], yy = ((y + t * s + 9) % 24) - 9; dp.set([Math.sin(a + t * .05) * r, yy, Math.cos(a + t * .05) * r], i * 3); } dg.attributes.position.needsUpdate = true;
  bays.forEach(([a, g]) => { g.visible = Math.cos(a - az) < .3; }); people.forEach((p, i) => { p.rotation.y = az; }); beam.material.uniforms.t.value = t; ut.value = t; fin.uniforms.ut.value = t;
  if (AIR) { bays.forEach(([, g]) => { g.visible = false; }); bot.rotation.z = Math.sin(t * .9) * .035; bot.rotation.x = Math.sin(t * .75 + 1) * .025;
    for (const [m, p, o, q] of rays) { m.material.opacity = o * (.65 + .35 * Math.sin(t * .8 + p)); m.position.copy(q).applyAxisAngle(V(0, 1, 0), az); m.rotation.y = az; }
    for (const [q, d] of air) { d.forEach(([a, r, y, v, p], i) => { const yy = (y + t * v) % 24 - 8, w = Math.sin(t * 2.2 + p) * .16; q.attributes.position.setXYZ(i, Math.sin(a + t * .12) * r + w, yy, Math.cos(a + t * .12) * r); }); q.attributes.position.needsUpdate = true; }
    for (const [q, b, h, p] of sea) { const v = q.attributes.position; for (let k = 0; k < v.count; k++) { const y = b[k * 3 + 1] / h + .5; v.setX(k, b[k * 3] + Math.sin(t * 1.1 + p + y * 2.6) * .42 * y * y); v.setZ(k, Math.cos(t * .8 + p + y * 2) * .3 * y * y); } v.needsUpdate = true; }
    bub.forEach((b, i) => { const k = .018 * Math.sin(t * 2.6 + i * 2); b.b.scale.set(1 + k, 1 - k, 1 + k); }); }
  cp.render(); return true; };
// ?sprite=1: satu bahan dalam buih sahaja, latar hitam/putih (alpha dikira di masuk_muka.py)
window.sprite = (i, ang, white, px) => { fg.children.forEach(o => { o.visible = o === bub[i].g || !!o.isLight; }); const b = bub[i], c = new THREE.OrthographicCamera(-b.r * 1.06, b.r * 1.06, b.r * 1.06 * H / W, -b.r * 1.06 * H / W, .1, 60);
  b.g.position.set(0, 0, 0); b.g.scale.setScalar(1); b.l.visible = false; b.inn.rotation.y = ang; b.b.rotation.y = -ang; c.position.set(0, 0, 20); front.position.set(2, 4, 10); side.position.set(-8, 4, -4);
  rn.setRenderTarget(null); rn.setClearColor(white ? 0xffffff : 0, 1); rn.clear(); rn.render(fg, c); const k = document.createElement('canvas'); k.width = k.height = px; k.getContext('2d').drawImage(rn.domElement, 0, (H - W) / 2, W, W, 0, 0, px, px); return k.toDataURL('image/png'); };
window.ready = true;
