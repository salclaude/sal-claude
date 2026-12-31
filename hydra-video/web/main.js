import * as T from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const W=1080,H=1920,TAU=Math.PI*2;
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;document.body.prepend(R.domElement);
const S=new T.Scene();S.background=new T.Color(0x0b0603);S.fog=new T.Fog(0x1a0e06,9,24);
const pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.06;
const cam=new T.PerspectiveCamera(38,W/H,.1,60);
const L=new T.TextureLoader(),load=async n=>{const t=await L.loadAsync('tex/'+n+'.png');t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const [front,...ing]=await Promise.all(['front','aloe','olive','vite','drop','leaf'].map(load));
const [aloe,olive,vite,drop,leaf]=ing;
// ---------- tekstur prosedural
function cv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t}
const marble=(base,vein,n)=>cv(1024,1024,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);for(let i=0;i<60;i++){g.fillStyle=`rgba(${vein},${.03*rnd()})`;g.beginPath();g.ellipse(rnd()*w,rnd()*h,80+rnd()*200,40+rnd()*120,rnd()*3,0,TAU);g.fill()}
 for(let i=0;i<n;i++){let x=rnd()*w,y=rnd()*h,a=rnd()*TAU;g.strokeStyle=`rgba(${vein},${.08+rnd()*.3})`;g.lineWidth=.5+rnd()*2;g.beginPath();g.moveTo(x,y);for(let k=0;k<60;k++){a+=(rnd()-.5)*.7;x+=Math.cos(a)*14;y+=Math.sin(a)*14;g.lineTo(x,y)}g.stroke()}});
const mWall=marble('#7a5a3c','235,205,160',45),mFloor=marble('#3a281a','225,180,120',60),mPod=marble('#efe2cd','150,110,70',30);
mFloor.repeat.set(5,5);
// ---------- dewan
const wallM=new T.MeshStandardMaterial({map:mWall,roughness:.65});
const gold=new T.MeshStandardMaterial({color:0xd9a441,metalness:1,roughness:.28,envMapIntensity:7});
const hall=new T.Group();S.add(hall);
const colG=new T.CylinderGeometry(.42,.46,8,40,1),pos=colG.attributes.position;
for(let i=0;i<pos.count;i++){const x=pos.getX(i),z=pos.getZ(i),a=Math.atan2(z,x),k=1-.055*Math.pow(Math.abs(Math.sin(a*10)),2);pos.setX(i,x*k);pos.setZ(i,z*k)}colG.computeVertexNormals();
const back=new T.Mesh(new T.CylinderGeometry(9.2,9.2,16,64,1,true),new T.MeshStandardMaterial({map:mWall,roughness:.8,side:T.BackSide}));back.position.y=6;hall.add(back);mWall.repeat.set(1,1);
for(let i=0;i<14;i++){const a=(i+.5)/14*TAU,r=8;const x=Math.sin(a)*r,z=-Math.cos(a)*r;if(z>4)continue;
 const c=new T.Mesh(colG,wallM);c.position.set(x,4,z);hall.add(c);
 for(const [y,s] of [[.12,.62],[8,.62]]){const b=new T.Mesh(new T.CylinderGeometry(s,s*1.06,.26,32),y<1?gold:wallM);b.position.set(x,y,z);hall.add(b)}
 const am=(i+1)/14*TAU,nx=Math.sin(am)*9.05,nz=-Math.cos(am)*9.05;
 // ceruk gerbang bercahaya
 const sh=new T.Shape();sh.moveTo(-1,0);sh.lineTo(-1,4.6);sh.absarc(0,4.6,1,Math.PI,0,true);sh.lineTo(1,0);
 const n=new T.Mesh(new T.ShapeGeometry(sh,24),new T.ShaderMaterial({vertexShader:'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec2 p;void main(){float g=exp(-p.y*.55)*(1.-.45*abs(p.x));vec3 c=mix(vec3(.035,.018,.008),vec3(1.,.52,.18),g*.4);gl_FragColor=vec4(c,1.);}'}));
 n.position.set(nx,.05,nz);n.lookAt(0,.05,0);hall.add(n);
 const tor=new T.Mesh(new T.TorusGeometry(1.06,.05,10,40,Math.PI),gold);tor.position.set(nx*.995,4.65,nz*.995);tor.lookAt(0,4.65,0);hall.add(tor)}
const ringT=new T.Mesh(new T.TorusGeometry(8.1,.35,12,90),wallM);ringT.rotation.x=Math.PI/2;ringT.position.y=8.2;hall.add(ringT);
// podium
const pod=new T.Group();S.add(pod);const podM=new T.MeshStandardMaterial({map:mPod,roughness:.5,envMapIntensity:2});
const cyl=(r,h,y,m)=>{const c=new T.Mesh(new T.CylinderGeometry(r,r,h,96),m);c.position.y=y;c.castShadow=c.receiveShadow=true;pod.add(c);return c};
cyl(1.75,.22,.11,podM);cyl(1.77,.035,.235,gold);cyl(1.32,.3,.39,podM);cyl(1.34,.035,.55,gold);cyl(1.3,.03,.565,podM);
const TOP=.58;
// lantai + pantulan
const floor=new T.Mesh(new T.CircleGeometry(12,64),new T.MeshStandardMaterial({map:mFloor,roughness:.4,transparent:true,opacity:.8,envMapIntensity:1.2}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;S.add(floor);
// ---------- kotak Hydra
const B=1.42,yel=new T.MeshPhysicalMaterial({color:0xffe22c,roughness:.5,clearcoat:.25,clearcoatRoughness:.4,envMapIntensity:3,emissive:0xffdc20,emissiveIntensity:.1});
const box=new T.Group();const body=new T.Mesh(new RoundedBoxGeometry(B,B,B,4,.018),yel);body.castShadow=true;box.add(body);
const fm=new T.MeshPhysicalMaterial({map:front,roughness:.6,envMapIntensity:2,emissive:0xfff6ee,emissiveMap:front,emissiveIntensity:.36});
const f=new T.Mesh(new T.PlaneGeometry(B*.985,B*.985),fm);f.position.z=B/2+.001;box.add(f);S.add(box);
// ---------- buih kaca
const vs='varying vec3 n,v;varying vec2 u;void main(){u=uv;n=normalize(normalMatrix*normal);vec4 m=modelViewMatrix*vec4(position,1.);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}';
const bubM=()=>new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{o:{value:1},t:{value:0}},vertexShader:vs,fragmentShader:`varying vec3 n,v;uniform float o,t;
 float sp(vec3 r,vec3 d,float p){return pow(max(dot(r,normalize(d)),0.),p);}
 void main(){vec3 N=normalize(n);float c=max(dot(N,v),0.),fr=pow(1.-c,3.2);vec3 r=reflect(-v,N);
 vec3 irid=.5+.5*cos(6.283*(vec3(0.,.33,.62)+c*1.4+N.y*.25+t*.05));
 vec3 col=mix(vec3(1.,.86,.62),irid,.28)*fr*.85;
 col+=vec3(1.,.95,.85)*(sp(r,vec3(-.45,.8,.5),70.)*1.5+sp(r,vec3(.5,-.65,.55),45.)*.45);
 float win=smoothstep(.62,.7,dot(r,normalize(vec3(-.7,.55,.4))))*smoothstep(.98,.9,dot(r,normalize(vec3(-.7,.55,.4))));
 col+=vec3(1.,.9,.72)*win*.13; col+=vec3(1.,.8,.5)*pow(max(N.y,0.),3.)*.07;
 float ed=smoothstep(0.,.14,c);gl_FragColor=vec4(col*o,(.06+fr*.35)*o)*ed;}`});
const sph=new T.SphereGeometry(1,64,48),bubs=[];
function bubble(tex,r,k,asp=1){const g=new T.Group();const m=new T.Mesh(sph,bubM());m.scale.setScalar(r);
 let p=null;if(tex){p=new T.Mesh(new T.PlaneGeometry(2*r*k,2*r*k*asp),new T.MeshBasicMaterial({map:tex,transparent:true,depthWrite:false,side:T.DoubleSide}));g.add(p)}
 g.add(m);S.add(g);const b={g,m,p,r};bubs.push(b);return b}
const main=[bubble(aloe,.44,.93),bubble(olive,.44,.93),bubble(vite,.44,.97)];
const sub=[bubble(drop,.23,.78),bubble(leaf,.25,.9),bubble(null,.15)];
const tiny=[...Array(12)].map(()=>{const b=bubble(null,.035+rnd()*.05);b.a=rnd()*TAU;b.rr=1.2+rnd()*1.1;b.y=rnd()*3;b.v=.15+rnd()*.25;return b});
// ---------- habuk emas, pancaran cahaya
const N=420,pg=new T.BufferGeometry(),pp=new Float32Array(N*3),ps=new Float32Array(N);const base=[];
for(let i=0;i<N;i++){const r=Math.sqrt(rnd())*3.6;base.push([rnd()*TAU,r,rnd()*6,.05+rnd()*.12,rnd()*TAU]);ps[i]=.4+rnd()*rnd()*2.2}
pg.setAttribute('position',new T.BufferAttribute(pp,3));pg.setAttribute('s',new T.BufferAttribute(ps,1));
const ptM=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{t:{value:0},g:{value:1}},vertexShader:'attribute float s;uniform float t;varying float a;void main(){vec4 m=modelViewMatrix*vec4(position,1.);a=.55+.45*sin(t*2.+position.x*9.+s*20.);gl_PointSize=s*48./-m.z;gl_Position=projectionMatrix*m;}',
 fragmentShader:'varying float a;uniform float g;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(1.,.72,.3)*pow(max(1.-d,0.),2.)*a*g,1.);}'});
const pts=new T.Points(pg,ptM);pts.frustumCulled=false;S.add(pts);
const beamM=(k)=>new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{k:{value:k},b:{value:1}},vertexShader:vs,
 fragmentShader:'varying vec3 n,v;varying vec2 u;uniform float k,b;void main(){float e=pow(abs(dot(normalize(n),v)),2.2);gl_FragColor=vec4(vec3(1.,.8,.52)*e*k*b*(.25+.75*u.y)*smoothstep(0.,.25,u.y),1.);}'});
const beams=[[.55,1.75,.15],[.3,1.0,.13]].map(([a,b,k])=>{const m=new T.Mesh(new T.CylinderGeometry(a,b,9,64,1,true),beamM(k));m.position.y=5.0;S.add(m);return m});
const glow=new T.Mesh(new T.PlaneGeometry(6,6),new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{k:{value:.3}},vertexShader:vs,fragmentShader:'varying vec2 u;uniform float k;void main(){float d=length(u-.5)*2.;gl_FragColor=vec4(vec3(1.,.66,.3)*pow(max(1.-d,0.),2.5)*k,1.);}'}));S.add(glow);
// ---------- lampu
const key=new T.SpotLight(0xffe2b4,85,20,.32,.6,1.7);key.position.set(0,9,1.6);key.target.position.set(0,.5,0);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0006;key.shadow.radius=5;S.add(key,key.target);
const fr=new T.SpotLight(0xfff0dc,34,20,.4,.8,1.7);fr.position.set(-1.6,3.2,7);fr.target.position.set(0,1.8,0);S.add(fr,fr.target);
const rim=new T.PointLight(0xffa94d,9,9,1.6);rim.position.set(3.4,3.4,-3);S.add(rim);const rim2=rim.clone();rim2.position.x=-3.4;S.add(rim2);
S.add(new T.HemisphereLight(0xffd9a8,0x2a1608,.12));
for(const [x,z] of [[-6,-5.5],[6,-5.5],[-7,0],[7,0]]){const p=new T.PointLight(0xff9a45,9,8,1.5);p.position.set(x,.5,z);S.add(p)}
// ---------- adegan cermin utk pantulan lantai: render dari kamera terbalik
const rt=new T.WebGLRenderTarget(W/4,H/4,{type:T.HalfFloatType});const mcam=new T.PerspectiveCamera();
const mir=new T.Mesh(new T.CircleGeometry(12,64),new T.ShaderMaterial({uniforms:{m:{value:rt.texture},px:{value:new T.Vector2(1/W,1/H)}},vertexShader:'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform sampler2D m;uniform vec2 px;varying vec3 w;void main(){vec2 u=gl_FragCoord.xy*px;vec3 c=vec3(0.);for(int i=-10;i<=10;i++)for(int j=-1;j<=1;j++)c+=texture2D(m,vec2(u.x+float(j)*.004,1.-u.y+float(i)*.0026)).rgb;gl_FragColor=vec4(c/63.*.6,1.);}`}));
mir.rotation.x=-Math.PI/2;mir.position.y=-.01;S.add(mir);
floor.material.blending=T.CustomBlending;floor.material.blendSrc=T.OneFactor;floor.material.blendDst=T.OneFactor;floor.material.opacity=1;
const comp=new EffectComposer(R,new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4}));
comp.addPass(new RenderPass(S,cam));comp.addPass(new UnrealBloomPass(new T.Vector2(W/2,H/2),.28,.5,1.0));comp.addPass(new OutputPass());
// ---------- garis masa
// ?v=jualan : versi 17 s dengan teks jualan (masalah > penyelesaian > bahan > cuba 5g > CTA)
const JUAL=new URLSearchParams(location.search).get('v')=='jualan';window.DUR=JUAL?17:12.5;
const scene=t=>JUAL?(t<5.2?t*3.2/5.2:t-2):t;const A=TAU/3;
function phase(t){ // bahan mana di depan (0 aloe,1 olive,2 vit E)
 const st=JUAL?4.6:2.6;let p=-st+st*(1-Math.pow(1-cl(t/3.1),1.8)); p+=ss(4.75,5.55,t)+ss(6.95,7.75,t)+ss(9.2,11.4,t)*1.6;
 return p+(t>3.1?.03*Math.sin((t-3.1)*1.4):0)}
const show=(id,a,b,t)=>{const e=document.getElementById(id),k=ss(a,a+.35,t)*(1-ss(b-.3,b,t));e.style.opacity=k;e.style.transform=`translateY(${(1-ss(a,a+.45,t))*36}px)`};
window.seek=t=>{const s=scene(t);
 const land=ss(9.4,11,s),bob=Math.sin(t*1.5)*.045*(1-land),by=mix(2.12,TOP+B/2+.002,land)+bob;
 box.position.set(0,by,0);box.rotation.y=mix(-.42+.75*ss(0,3.1,s)+.1*Math.sin(t*.9)*(1-land),-.3,land);box.rotation.x=.05*(1-land);
 const push=ss(0,3.3,s);
 const d=mix(mix(10.6,8.3,push),JUAL?8.5:7.5,land),ca=.1*Math.sin(t*.45-.5)*(1-land*.6);
 cam.position.set(Math.sin(ca)*d,mix(mix(2.6,2.35,push),1.95,land),Math.cos(ca)*d);cam.lookAt(0,mix(mix(2.2,1.78,push),JUAL?1.6:1.72,land),0);cam.updateMatrixWorld();
 const p=phase(s),out=ss(9.5,11.6,s);
 const place=(b,ang,r,cy,tilt,sc)=>{const x=Math.sin(ang)*r,z=Math.cos(ang)*r;b.g.position.set(x,cy-z*tilt,z*1.0);b.g.scale.setScalar(sc);b.g.quaternion.copy(cam.quaternion);
  b.m.material.uniforms.t.value=t;if(b.p){b.p.rotation.z=.1*Math.sin(t*1.1+ang);b.p.rotation.y=.28*Math.sin(t*.8+ang*2)}};
 main.forEach((b,i)=>{let a=(p-i)*A+ca;let q=Math.cos(a);place(b,a,1.3+out*.12,by+.08+out*.75+Math.sin(t*1.3+i*2)*.04,.62-out*.42,(.8+.32*ss(.75,1,q)*(1-out))*ss(-.9+i*.1,.3+i*.1,t));
  const e=ss(9.4+i*.12,11+i*.12,s);b.g.position.lerp(new T.Vector3((i-1)*.93,by+(i==1?1.34:1.12)+.035*Math.sin(t*1.6+i*2),.1),e)});
 sub.forEach((b,i)=>{let a=(p-i-.5)*A;place(b,a,1.36+out*.1,by+.38+out*.5+Math.sin(t*1.6+i*3)*.07,JUAL?.55:.78,ss(-.7+i*.15,.6+i*.15,t)*(1-ss(9.4,10.4,s)))});
 tiny.forEach(b=>place(b,b.a+t*b.v,b.rr,.7+((b.y+t*b.v)%3.2),0,ss(0,.4,((b.y+t*b.v)%3.2))*(1-ss(2.8,3.2,(b.y+t*b.v)%3.2))));
 for(let i=0;i<N;i++){const [a,r,y,v,q]=base[i];pp[i*3]=Math.sin(a+t*v)*r+.05*Math.sin(t+q);pp[i*3+1]=(y+t*v*1.5)%6;pp[i*3+2]=Math.cos(a+t*v)*r}pg.attributes.position.needsUpdate=true;ptM.uniforms.t.value=t;ptM.uniforms.g.value=1+land*.6;
 glow.position.set(0,by,-1.2);glow.quaternion.copy(cam.quaternion);glow.material.uniforms.k.value=.13+.08*land;beams.forEach(b=>b.material.uniforms.b.value=.9+.35*land+.05*Math.sin(t*2));
 mcam.copy(cam);mcam.projectionMatrix.copy(cam.projectionMatrix);
 mcam.position.y*=-1;const e=new T.Vector3(0,0,-1).applyQuaternion(cam.quaternion);mcam.up.set(0,1,0);mcam.lookAt(mcam.position.x+e.x,mcam.position.y-e.y,mcam.position.z+e.z);mcam.updateMatrixWorld();
 floor.visible=mir.visible=pts.visible=false;R.setRenderTarget(rt);R.clear();R.render(S,mcam);R.setRenderTarget(null);floor.visible=mir.visible=pts.visible=true;
 comp.render();
if(JUAL){show('j0',-.6,2.7,t);show('j1',2.7,5.2,t);show('b0',5.2,7.0,t);show('b1',7.4,9.2,t);show('b2',9.6,11.4,t);show('j2',11.5,13.7,t);show('end',13.8,99,t);show('cta',14.2,99,t);
  document.getElementById('btn').style.transform=`scale(${1+.045*Math.sin((t-14.2)*5.2)})`}
 else{show('hook',-.6,3.3,t);show('b0',3.2,4.95,t);show('b1',5.4,7.15,t);show('b2',7.6,9.35,t);show('end',10.1,99,t);}
 return true};
await document.fonts.load('800 80px P');await document.fonts.load('700 80px P');await document.fonts.load('600 80px P');await document.fonts.load('500 80px P');// ?h=2..4 : tukar hook babak pertama (lalai: muka berminyak)
const HOOK={2:['Kenapa makeup<br><span class=g>cepat pecah?</span>','Cuba semak hidrasi kulit dulu'],3:['Sehari suntuk<br><span class=g>dalam aircond?</span>','Kulit pun boleh rasa dahaga'],4:['Malas pakai<br><span class=g>banyak lapis?</span>','Pagi kelam-kabut, nak cepat siap']}[new URLSearchParams(location.search).get('h')];
if(HOOK){const e=document.getElementById('j0').children;e[0].innerHTML=HOOK[0];e[1].textContent=HOOK[1]}
window.ready=true;
