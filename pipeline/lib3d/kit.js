import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
export {T};
export const W=1080,H=1920;
export const gl=document.createElement('canvas');gl.width=W;gl.height=H;
export const R=new T.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=.78;
const env=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
export const PI=Math.PI,sin=Math.sin,cos=Math.cos;
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const ez=x=>{x=cl(x);return x*x*(3-2*x)};
export const out=x=>1-Math.pow(1-cl(x),3);
export const back=(x,s=1.9)=>{x=cl(x)-1;return x*x*((s+1)*x+s)+1};
export const mix=(a,b,k)=>a+(b-a)*k;
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.55,metalness:0,envMapIntensity:.55,...o});
export const glowm=(c,i=2,o={})=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i,...o});
export function add(p,geo,m,x=0,y=0,z=0,o={}){const k=new T.Mesh(geo,typeof m==='object'?m:mat(m));k.position.set(x,y,z);
 if(o.r)k.rotation.set(...o.r);if(o.s)Array.isArray(o.s)?k.scale.set(...o.s):k.scale.setScalar(o.s);k.castShadow=!o.nc;k.receiveShadow=true;p.add(k);return k}
export const box=(w,h,d,r=.06)=>new RoundedBoxGeometry(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01));
export const sph=(r=1,a=36,b=26)=>new T.SphereGeometry(r,a,b);
export const cyl=(a,b,h,n=36)=>new T.CylinderGeometry(a,b,h,n);
export const cap=(r,l)=>new T.CapsuleGeometry(r,l,8,20);
export const tor=(r,t,a=2*PI)=>new T.TorusGeometry(r,t,14,48,a);
export function grp(p,x=0,y=0,z=0){const g=new T.Group();g.position.set(x,y,z);p&&p.add(g);return g}
export function tex(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');fn(x,w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.cx=x;return t}
export const F='Montserrat';
export function rr(c,x,y,w,h,r){c.beginPath();c.roundRect(x,y,w,h,r)}
export function txt(c,s,x,y,size,col='#fff',o={}){c.font=`${o.w||900} ${size}px ${o.f||F}`;c.textAlign=o.a||'center';c.textBaseline='middle';
 if(o.max){let m=c.measureText(s).width;if(m>o.max){size*=o.max/m;c.font=`${o.w||900} ${size}px ${o.f||F}`}}
 if(o.lw){c.lineJoin='round';c.lineWidth=o.lw;c.strokeStyle=o.st||'#0d0a18';c.strokeText(s,x,y)}c.fillStyle=col;c.fillText(s,x,y)}
export function sign(p,s,w,h,x,y,z,o={}){const t=tex(1024,Math.round(1024*h/w),(c,W,H)=>{c.fillStyle=o.bg||'#111';c.fillRect(0,0,W,H);
  const L=s.split('|');L.forEach((l,i)=>txt(c,l,W/2,H*(i+.5)/L.length+H*.02,o.size||H/L.length*.62,o.fg||'#fff',{max:W*.9}))});
 const m=o.em?new T.MeshStandardMaterial({map:t,emissiveMap:t,emissive:0xffffff,emissiveIntensity:o.em}):mat(0xffffff,{map:t});
 return add(p,new T.PlaneGeometry(w,h),m,x,y,z,{r:o.r,nc:1})}
export function scene(o={}){const s=new T.Scene();s.background=new T.Color(o.bg||0x10131f);s.environment=env;s.environmentIntensity=o.env??.45;
 if(o.fog!==0)s.fog=new T.Fog(o.bg||0x10131f,o.fn||14,o.ff||42);
 const k=new T.DirectionalLight(o.kc||0xfff0dc,(o.k??2.6)*.92);k.position.set(...(o.kp||[5,9,8]));k.castShadow=true;k.shadow.mapSize.set(1536,1536);const q=o.sh||9;
 Object.assign(k.shadow.camera,{left:-q,right:q,top:q,bottom:-q,near:.5,far:40});k.shadow.bias=-.0006;k.shadow.normalBias=.03;k.shadow.radius=5;s.add(k,k.target);
 const r=new T.DirectionalLight(o.rc||0x5fa8ff,o.r??3);r.position.set(...(o.rp||[-6,6,-7]));s.add(r);
 s.add(new T.HemisphereLight(o.h1||0xbfd0ff,o.h2||0x30203a,o.h??.7));s.key=k;s.rim=r;return s}
export function pt(s,c,i,x,y,z,d=0){const l=new T.PointLight(c,i*.38,d,1.6);l.position.set(x,y,z);s.add(l);return l}
// ---------------- people
const Rr=.74;
const onHead=(x,y,off=0)=>new T.Vector3(x,y,Math.sqrt(Math.max(.01,Rr*Rr-x*x-y*y))+off);
function curve(pts,r=.028){return new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>onHead(p[0],p[1],.012))),24,r,8,false)}
const ink=()=>mat(0x2a1518,{roughness:.8});
export function person(p,o={}){const g=grp(p,o.x||0,o.y||0,o.z||0);g.scale.setScalar(o.s||1);g.rotation.y=o.ry||0;
 const skin=mat(o.skin||0xf0b58c,{roughness:.6}),sh=mat(o.shirt||0x2f6fd0,{roughness:.85}),pa=mat(o.pants||0x27304d,{roughness:.9}),hc=mat(o.hc||0x4a2c1a,{roughness:.75});
 const bod=grp(g);
 for(const s of[-1,1]){add(bod,cap(.18,.36),pa,s*.24,.42,0);add(bod,sph(.24),mat(o.shoe||0xf4f4f4),s*.26,.13,.1,{s:[.9,.6,1.35]})}
 const tr=grp(bod,0,.68,0);add(tr,cap(.47,.42),sh,0,.45,0,{s:[1,1,.82]});
 if(o.hood){add(tr,tor(.32,.13),sh,0,.98,-.08,{r:[PI/2-.25,0,0],s:[1.15,1,1]});for(const s of[-1,1])add(tr,cap(.018,.22),0xffffff,s*.12,.72,.41);add(tr,box(.5,.24,.1,.05),sh,0,.22,.36)}
 if(o.tie){add(tr,box(.5,.75,.05,.02),0xffffff,0,.58,.36,{s:[.55,1,1]});add(tr,new T.ConeGeometry(.12,.62,4),o.tie,0,.52,.42,{r:[0,PI/4,0],s:[1,1,.4]});}
 if(o.lan){add(tr,tor(.3,.022),o.lan,0,.72,.18,{r:[-.95,0,0],s:[.95,1.25,1]});const b=grp(tr,.02,.36,.46);add(b,box(.26,.34,.03,.02),0xffffff);add(b,sph(.07),0xf0b58c,0,.05,.02,{s:[1,1,.3]});add(b,box(.16,.03,.01,.004),0x3377cc,0,-.09,.02)}
 if(o.stripes)for(let i=0;i<4;i++)add(tr,tor(.475,.035),0x222222,0,.1+i*.22,0,{r:[PI/2,0,0],s:[1,.83,1]});
 const arm={};for(const s of[-1,1]){const a=grp(tr,s*.48,.78,0);add(a,cap(.14,.3),sh,0,-.2,0);const e=grp(a,0,-.42,0);add(e,cap(.125,.26),sh,0,-.17,0);const hd=grp(e,0,-.42,0);add(hd,sph(.165),skin);add(hd,sph(.06),skin,-s*.12,.04,.08);arm[s]={a,e,hd}}
 const nk=grp(tr,0,1.0,0);const hd=grp(nk,0,.66,0);
 add(hd,sph(Rr,48,36),skin,0,0,0,{s:[1,.96,.95]});for(const s of[-1,1])add(hd,sph(.15),skin,s*.73,-.05,0,{s:[.6,1,.9]});
 add(hd,sph(.095),skin,0,-.1,.74);
 const eyes=[];for(const s of[-1,1]){const e=grp(hd);const q=onHead(s*.26,.08,-.07);e.position.copy(q);e.rotation.y=s*.28;
  add(e,sph(.18),mat(0xffffff,{roughness:.2}),0,0,0,{s:[1,1.12,.62],nc:1});const pu=grp(e,0,0,.09);add(pu,sph(.088),mat(0x120d18,{roughness:.15}),0,0,0,{s:[1,1.1,.45],nc:1});add(pu,sph(.026),glowm(0xffffff,1.2),.035,.04,.035,{nc:1});
  const ld=add(e,new T.SphereGeometry(.2,24,14,0,2*PI,0,PI/2),skin,0,0,0,{s:[1.02,1.14,.72],nc:1});eyes.push({e,pu,ld,s})}
 const br=[];for(const s of[-1,1]){const b=add(hd,cap(.043,.2),hc,...onHead(s*.27,.36,.015).toArray(),{r:[0,0,PI/2],nc:1});br.push({b,s})}
 const m={};const mk=(n,geo,mm)=>{m[n]=add(hd,geo,mm||ink(),0,0,0,{nc:1});m[n].visible=false};
 mk('smirk',curve([[-.16,-.34],[0,-.37],[.16,-.32],[.25,-.23]]));mk('smile',curve([[-.24,-.26],[-.12,-.36],[0,-.39],[.12,-.36],[.24,-.26]]));mk('flat',curve([[-.16,-.34],[0,-.34],[.16,-.34]]));mk('frown',curve([[-.18,-.4],[0,-.32],[.18,-.4]]));mk('wavy',curve([[-.2,-.34],[-.1,-.31],[0,-.36],[.1,-.31],[.2,-.35]]));
 {const q=onHead(0,-.33,-.005);m.o=add(hd,sph(.12),mat(0x5a1420),q.x,q.y,q.z,{s:[.85,1.15,.35],nc:1});
  const gg=grp(hd,0,-.26,.66);gg.rotation.x=.4;const sp=new T.Shape();sp.moveTo(-.27,0);sp.quadraticCurveTo(0,.05,.27,0);sp.quadraticCurveTo(.2,-.27,0,-.27);sp.quadraticCurveTo(-.2,-.27,-.27,0);
  const eg={depth:.03,bevelEnabled:true,bevelSize:.015,bevelThickness:.01,bevelSegments:2,curveSegments:20};
  add(gg,new T.ExtrudeGeometry(sp,eg),mat(0x5a1420),0,0,0,{nc:1});add(gg,box(.42,.085,.03,.02),mat(0xffffff,{roughness:.2}),0,-.035,.04,{nc:1});add(gg,sph(.1),mat(0xe0606a),0,-.2,.025,{s:[1.1,.6,.3],nc:1});m.grin=gg}
 // hair
 const hs=o.hair||'messy';const r=rng(o.seed||3);
 if(o.cap&&hs==='short'){}else if(hs!=='bald'){add(hd,new T.SphereGeometry(.78,40,24,0,2*PI,0,PI*.5),hc,0,.05,-.06,{r:[-.34,0,0],s:[1.01,.98,1]})}
 else{for(const s of[-1,1])add(hd,sph(.24),hc,s*.62,-.02,-.22,{s:[.6,1,1.2]});}
 if(hs==='messy')for(let i=0;i<16;i++){const a=-1.25+2.5*i/15;add(hd,sph(.17+.07*r()),hc,sin(a)*.62,.5+.2*cos(a)+r()*.08,.2+.28*cos(a)-r()*.12,{s:[1,.75,1],r:[r(),r(),r()]})}
 if(hs==='messy'){for(let i=0;i<9;i++)add(hd,sph(.2),hc,(r()-.5)*.8,.72+r()*.08,-.1-r()*.35,{s:[1,.8,1]})}
 if(hs==='side'){add(hd,sph(.36),hc,.16,.62,.32,{s:[1.7,.62,.8],r:[0,0,-.18]});add(hd,sph(.25),hc,-.42,.52,.28,{s:[1,.7,.8]})}
 if(hs==='long'){add(hd,sph(.84),hc,0,-.12,-.22,{s:[1.02,1.15,.8]});add(hd,sph(.36),hc,-.2,.6,.34,{s:[1.6,.6,.7],r:[0,0,.2]})}
 if(hs==='bun'){add(hd,sph(.32),hc,0,.95,-.12);add(hd,sph(.36),hc,0,.6,.3,{s:[1.7,.5,.8]})}
 if(hs==='afro'){for(let i=0;i<26;i++){const a=r()*2*PI,b=r()*1.35;add(hd,sph(.27),hc,sin(b)*cos(a)*.78,.12+cos(b)*.8,-.12+sin(b)*sin(a)*.6*(sin(a)>0?.75:1))}}
 if(o.cap){const cm=mat(o.cap,{roughness:.6});add(hd,new T.SphereGeometry(.83,40,20,0,2*PI,0,PI*.42),cm,0,.1,-.03,{r:[-.12,0,0]});add(hd,cyl(.52,.52,.07),cm,0,.42,.62,{r:[.18,0,0],s:[1.1,1,.75]});if(o.badge)add(hd,cyl(.13,.13,.05),mat(0xffc531,{metalness:.8,roughness:.25}),0,.62,.74,{r:[PI/2-.5,0,0]})}
 if(o.apron){const am=mat(o.apron,{roughness:.8});add(tr,box(.62,.95,.08,.04),am,0,.3,.37);add(tr,box(.4,.3,.05,.03),am,0,.8,.33)}
 if(o.num){const nt=tex(256,256,(c)=>{txt(c,o.num,128,136,170,o.numc||'#fff',{lw:16,st:'#111'})});add(tr,new T.PlaneGeometry(.62,.62),new T.MeshStandardMaterial({map:nt,transparent:true}),0,.55,.45,{nc:1})}
 if(o.beard)add(hd,new T.SphereGeometry(.765,36,20,0,2*PI,PI*.66,PI*.34),mat(o.hc||0x4a2c1a,{roughness:.9,transparent:true,opacity:.17}),0,0,.0,{s:[1,.96,.95],nc:1});
 if(o.stache){add(hd,cap(.075,.16),hc,-.13,-.215,.71,{r:[0,.1,1.25]});add(hd,cap(.075,.16),hc,.13,-.215,.71,{r:[0,-.1,-1.25]})}
 if(o.glasses){const gm=mat(o.glasses,{roughness:.25});for(const s of[-1,1]){add(hd,tor(.225,.026),gm,s*.27,.08,.7,{r:[0,s*.2,0],nc:1});add(hd,cap(.018,.6),gm,s*.62,.1,.38,{r:[PI/2-.0,0,s*.35],nc:1})}add(hd,cap(.022,.08),gm,0,.1,.755,{r:[0,0,PI/2],nc:1})}
 if(o.shades){const gm=mat(0x07070c,{roughness:.06,metalness:.4,envMapIntensity:2.2});for(const s of[-1,1])add(hd,box(.5,.32,.1,.09),gm,s*.28,.08,.7,{r:[0,s*.28,0]});add(hd,box(.2,.06,.06,.02),gm,0,.14,.77)}
 if(o.phones){const pm=mat(0x1b1d2b,{roughness:.3}),ac=mat(0xff5a3c,{roughness:.4});add(hd,tor(.84,.055,PI),pm,0,.02,-.05);for(const s of[-1,1]){add(hd,cyl(.22,.22,.16),pm,s*.82,-.04,-.03,{r:[0,0,PI/2]});add(hd,cyl(.13,.13,.18),ac,s*.84,-.04,-.03,{r:[0,0,PI/2]})}}
 const P={g,bod,tr,nk,hd,arm,eyes,br,m,seed:o.seed||1};
 P.set=(t,q={})=>{const sd=P.seed*1.7;bod.scale.y=1+sin(t*3.4+sd)*.012;nk.rotation.set((q.nod||0)+sin(t*2.1+sd)*.03,q.turn||0,(q.tilt||0)+sin(t*1.7+sd)*.03);tr.rotation.set(q.lean||0,q.tw||0,q.side||0);
  const bl=((t*.45+sd)%2.6)<.11?1:0;const lid=q.lid??0;for(const e of eyes){const k=Math.max(bl,lid);e.ld.rotation.x=mix(-.75,.95,k);e.ld.visible=k>.02;const l=q.look||[0,0];e.pu.position.set(l[0]*.075,l[1]*.075,.09);e.e.scale.setScalar(q.wide?1.18:1)}
  for(const b of br){const z={angry:.32,sly:b.s<0?.12:-.28,up:0,sad:-.3,flat:0}[q.brow||'flat'];b.b.rotation.z=PI/2-b.s*z*-1;b.b.position.y=.36+(q.brow==='up'?.1:q.brow==='angry'?-.05:q.brow==='sly'?(b.s>0?.09:-.05):0)}
  for(const n in m)m[n].visible=n===(q.m||'smile');
  const A=q.arms||{};for(const s of[-1,1]){const a=A[s]||A.b||[.1,.18,.25];arm[s].a.rotation.set(-a[0],0,s*a[1]);arm[s].e.rotation.set(-a[2],0,-s*(a[3]||0))}};
 P.set(0);return P}
// ---------------- cards / coins
const cardTex=(a,b)=>tex(512,322,(c,w,h)=>{const g=c.createLinearGradient(0,0,w,h);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='rgba(255,255,255,.13)';c.beginPath();c.arc(w*.9,h*.1,190,0,7);c.fill();c.beginPath();c.arc(w*.1,h*1.1,170,0,7);c.fill();
 txt(c,'GIFT CARD',28,54,46,'#fff',{a:'left'});txt(c,'$100',w-26,h-62,96,'#fff',{a:'right'});c.fillStyle='#fff';c.fillRect(30,h-112,92,76);c.fillStyle=b;c.fillRect(70,h-112,12,76);c.fillRect(30,h-92,92,10);c.strokeStyle='#fff';c.lineWidth=9;c.beginPath();c.arc(58,h-126,15,0,7);c.stroke();c.beginPath();c.arc(94,h-126,15,0,7);c.stroke();c.strokeStyle='rgba(255,255,255,.5)';c.lineWidth=8;c.strokeRect(4,4,w-8,h-8)});
export const CT=[cardTex('#25d366','#07783c'),cardTex('#2fa0ff','#0b3fb0'),cardTex('#ffb21e','#e0451a')];
const CM=CT.map(t=>mat(0xffffff,{map:t,roughness:.3,envMapIntensity:.8}));
const CG=box(1,.63,.035,.03);
export function card(p,k=0,s=1){return add(p,CG,CM[k],0,0,0,{s})}
const _o=new T.Object3D();
export function cards(p,n,seed=1){const q=[0,1,2].map(k=>{const m=new T.InstancedMesh(CG,CM[k],Math.ceil(n/3));m.castShadow=m.receiveShadow=true;m.frustumCulled=false;const z=new T.Matrix4().makeScale(0,0,0);for(let i=0;i<m.count;i++)m.setMatrixAt(i,z);p.add(m);return m});const r=rng(seed);const d=[...Array(n)].map(()=>[r(),r(),r(),r(),r(),r()]);
 return{n,d,q,each(f){for(let i=0;i<n;i++){const v=f(i,d[i]);if(!v)_o.scale.setScalar(.0001);else{_o.position.set(v[0],v[1],v[2]);_o.rotation.set(v[3],v[4],v[5]);_o.scale.setScalar(v[6]||.5)}_o.updateMatrix();q[i%3].setMatrixAt(Math.floor(i/3),_o.matrix)}q.forEach(m=>m.instanceMatrix.needsUpdate=true)}}}
export function heap(p,n,seed,rx,h,rz,y=0,s=.55){const c=cards(p,n,seed);c.each((i,d)=>{const a=d[0]*2*PI,r=Math.sqrt(d[1]);const top=h*(1-r*r);return[cos(a)*r*rx,y+top*(.55+.45*d[2])+.03,sin(a)*r*rz,-PI/2+(d[3]-.5)*.9,(d[4]-.5)*.7,d[5]*6.3,s]});return c}
const coinT=(s,c1,c2)=>tex(256,256,(c)=>{c.fillStyle=c1;c.fillRect(0,0,256,256);c.strokeStyle=c2;c.lineWidth=14;c.beginPath();c.arc(128,128,104,0,7);c.stroke();txt(c,s,128,136,s.length>2?74:150,c2)});
export function coin(p,s,c1,c2,r=.5,o={}){const m=mat(0xffffff,{map:coinT(s,c1,c2),roughness:.25,metalness:.55,envMapIntensity:1.4}),e=mat(c1,{roughness:.25,metalness:.7,envMapIntensity:1.4});const g=grp(p);const k=add(g,cyl(r,r,r*.16,48),[e,m,m]);k.rotation.set(PI/2,PI/2,0);const kk=grp(p);p.remove(kk);g.remove(k);const inn=grp(g);inn.rotation.z=PI;inn.add(k);return g}
let btcM;export function coins(p,n,seed=1,r=.28){if(!btcM){const m=mat(0xffffff,{map:coinT('₿','#ffb01f','#8a4b00'),roughness:.25,metalness:.5,envMapIntensity:1.5});btcM=[mat(0xffa91f,{roughness:.25,metalness:.7,envMapIntensity:1.5}),m,m]}
 const q=new T.InstancedMesh(cyl(r,r,r*.2,28),btcM,n);q.castShadow=q.receiveShadow=true;q.frustumCulled=false;p.add(q);const R=rng(seed);const d=[...Array(n)].map(()=>[R(),R(),R(),R(),R(),R()]);
 return{each(f){for(let i=0;i<n;i++){const v=f(i,d[i]);if(!v)_o.scale.setScalar(.0001);else{_o.position.set(v[0],v[1],v[2]);_o.rotation.set(v[3],v[4],v[5]);_o.scale.setScalar(v[6]||1)}_o.updateMatrix();q.setMatrixAt(i,_o.matrix)}q.instanceMatrix.needsUpdate=true}}}
export function rays(p,x,y,z,col,n=12,len=14,op=.12){const g=grp(p,x,y,z);const m=new T.MeshBasicMaterial({color:col,transparent:true,opacity:op,side:2,depthWrite:false,blending:T.AdditiveBlending,fog:false});for(let i=0;i<n;i++){const a=i/n*2*PI;const s=new T.Shape();s.moveTo(0,0);s.lineTo(cos(a)*len,sin(a)*len);s.lineTo(cos(a+PI/n)*len,sin(a+PI/n)*len);const k=new T.Mesh(new T.ShapeGeometry(s),m);g.add(k)}g.m=m;return g}
