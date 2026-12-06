import * as T from './assets/three.module.min.js';
const cv=document.getElementById('gl3'),card=document.getElementById('gcard'),tag=card.querySelector('.tag'),stat=card.querySelector('.stat');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
try{
const R=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true,powerPreference:'high-performance'});
R.setPixelRatio(Math.min(devicePixelRatio,2));R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
const S=new T.Scene(),C=new T.PerspectiveCamera(30,1,.1,50);C.position.set(0,0,11);

// coloured softboxes: what the glass reflects
const E=new T.Scene();E.background=new T.Color(0x07061a);
const box=(c,i,x,y,z,w,h)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};
box(0xffffff,9,-5,6,5,7,1.4);box(0x2a7cff,8,-8,0,3,3,9);box(0xff2a8a,9,8,1,3,3,9);box(0xffffff,5,4,-6,6,6,1);box(0x8a3cff,5,0,8,-4,9,3);box(0xff8a4a,4,6,5,-5,4,3);
S.environment=new T.PMREMGenerator(R).fromScene(E,.02).texture;

const G=new T.Group();S.add(G);
const W=3.3,H=4.05,D=.95,rr=.42,bv=.16;
// glass slab: rounded rectangle, bevelled
const sh=new T.Shape(),x0=-W/2+bv,y0=-H/2+bv,x1=W/2-bv,y1=H/2-bv,r=rr-bv;
sh.moveTo(x0+r,y0);sh.lineTo(x1-r,y0);sh.quadraticCurveTo(x1,y0,x1,y0+r);sh.lineTo(x1,y1-r);sh.quadraticCurveTo(x1,y1,x1-r,y1);sh.lineTo(x0+r,y1);sh.quadraticCurveTo(x0,y1,x0,y1-r);sh.lineTo(x0,y0+r);sh.quadraticCurveTo(x0,y0,x0+r,y0);
const sg=new T.ExtrudeGeometry(sh,{depth:D-2*bv,bevelEnabled:true,bevelThickness:bv,bevelSize:bv,bevelSegments:8,curveSegments:20});sg.translate(0,0,-(D-2*bv)/2);sg.computeVertexNormals();
const gm=o=>new T.MeshPhysicalMaterial(Object.assign({color:0x2a2350,metalness:0,roughness:.03,clearcoat:1,clearcoatRoughness:.04,envMapIntensity:3,transparent:true,depthWrite:false,iridescence:.5,iridescenceIOR:1.35,specularIntensity:1},o));
const back=new T.Mesh(sg,gm({side:T.BackSide,opacity:.3}));back.renderOrder=2;G.add(back);
const front=new T.Mesh(sg,gm({side:T.FrontSide,opacity:.32}));front.renderOrder=3;G.add(front);

// soft colour inside the glass, so it reads as a solid block
const pc=document.createElement('canvas');pc.width=256;pc.height=320;const px=pc.getContext('2d');
let g=px.createLinearGradient(0,0,256,320);g.addColorStop(0,'rgba(40,90,255,.7)');g.addColorStop(.5,'rgba(110,40,255,.5)');g.addColorStop(1,'rgba(255,40,140,.65)');px.fillStyle=g;px.fillRect(0,0,256,320);
g=px.createRadialGradient(128,150,10,128,150,170);g.addColorStop(0,'rgba(255,255,255,.12)');g.addColorStop(1,'rgba(255,255,255,0)');px.fillStyle=g;px.fillRect(0,0,256,320);
const pt=new T.CanvasTexture(pc);pt.colorSpace=T.SRGBColorSpace;
const panel=new T.Mesh(new T.PlaneGeometry(W-.5,H-.5),new T.MeshBasicMaterial({map:pt,transparent:true,depthWrite:false,toneMapped:false}));panel.position.z=-D/2+.2;panel.renderOrder=1;G.add(panel);

// the B, as three glowing tubes (same paths as the logo)
const s=2.3/48,P=(x,y)=>new T.Vector3((x-24.5)*s,(24-y)*s,0);
const arc=(cx,cy,rad,a0,a1,n=40)=>{const o=[];for(let i=1;i<=n;i++){const a=a0+(a1-a0)*i/n;o.push(P(cx+rad*Math.cos(a),cy+rad*Math.sin(a)))}return o};
const line=(ax,ay,bx,by,n=12)=>{const o=[];for(let i=0;i<=n;i++)o.push(P(ax+(bx-ax)*i/n,ay+(by-ay)*i/n));return o};
const strokes=[
 [line(11,8,11,40,30),'#2a8cff','#7a35ff'],
 [[...line(12,8,26,8),...arc(26,15.5,7.5,-Math.PI/2,Math.PI/2),...line(26,23,20,23,8).slice(1)],'#7a35ff','#ff3fa4'],
 [[...line(14,40,28.5,40),...arc(28.5,31.5,8.5,Math.PI/2,-Math.PI/2),...line(28.5,23,20,23,8).slice(1)],'#ff2a6d','#ffab4a']];
const L=new T.Group();G.add(L);const tr=4*s,TS=160,RS=24;
for(const [pts,c0,c1] of strokes){
 const cu=new T.CatmullRomCurve3(pts,false,'catmullrom',.1),tg=new T.TubeGeometry(cu,TS,tr,RS,false);
 const a=new T.Color(c0),b=new T.Color(c1),col=[],n=tg.attributes.position.count;
 for(let i=0;i<n;i++){const t=Math.floor(i/(RS+1))/TS,c=a.clone().lerp(b,t);col.push(c.r,c.g,c.b)}
 tg.setAttribute('color',new T.Float32BufferAttribute(col,3));
 const m=new T.MeshPhysicalMaterial({vertexColors:true,roughness:.22,clearcoat:1,clearcoatRoughness:.08,emissive:0xffffff,emissiveIntensity:0,envMapIntensity:1.2});
 m.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=vColor.rgb*vColor.rgb*1.4;')};
 L.add(new T.Mesh(tg,m));
 for(const [p,c] of [[pts[0],a],[pts[pts.length-1],b]]){const sp=new T.Mesh(new T.SphereGeometry(tr,RS,16),new T.MeshPhysicalMaterial({color:c,roughness:.22,clearcoat:1,emissive:c.clone().multiply(c),emissiveIntensity:1.4}));sp.position.copy(p);L.add(sp)}
}
L.position.z=.02;
// glow behind the letter
const gc=document.createElement('canvas');gc.width=gc.height=128;const gx=gc.getContext('2d');g=gx.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,120,200,.75)');g.addColorStop(.45,'rgba(120,90,255,.3)');g.addColorStop(1,'rgba(0,0,0,0)');gx.fillStyle=g;gx.fillRect(0,0,128,128);
const glow=new T.Mesh(new T.PlaneGeometry(3.6,3.6),new T.MeshBasicMaterial({map:new T.CanvasTexture(gc),transparent:true,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false}));glow.position.z=-.25;glow.renderOrder=1;G.add(glow);

S.add(new T.AmbientLight(0xffffff,.4));const dl=new T.DirectionalLight(0xffffff,2.2);dl.position.set(-3,4,6);S.add(dl);

// size
let cw=1,ch=1;const size=()=>{cw=cv.clientWidth;ch=cv.clientHeight;if(!cw||!ch)return;R.setSize(cw,ch,false);C.aspect=cw/ch;
 const fit=Math.max(H*1.08/(2*Math.tan(C.fov*Math.PI/360)),W*1.08/(2*Math.tan(C.fov*Math.PI/360))/C.aspect);C.position.z=fit+D;C.updateProjectionMatrix()};
new ResizeObserver(size).observe(cv);size();

// interaction: drag to spin (with inertia), cursor tilts it, idle float
let rx=0,ry=0,vx=0,vy=0,tx=0,ty=0,drag=null,last=0;
cv.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,id:e.pointerId,t:e.pointerType,lock:0};vx=vy=0});
addEventListener('pointermove',e=>{
 if(drag&&e.pointerId==drag.id){const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
  if(drag.t!='mouse'&&!drag.lock){if(Math.abs(dx)+Math.abs(dy)<6)return;drag.lock=Math.abs(dx)>Math.abs(dy)?1:-1;if(drag.lock>0)cv.setPointerCapture(e.pointerId)}
  if(drag.lock<0)return;drag.x=e.clientX;drag.y=e.clientY;vy=dx*.012;vx=dy*.008;ry+=vy;rx+=vx;cv.classList.add('grab');return}
 if(e.pointerType=='mouse'){tx=(e.clientX/innerWidth-.5);ty=(e.clientY/innerHeight-.5)}});
const up=e=>{if(drag&&e.pointerId==drag.id){drag=null;cv.classList.remove('grab')}};addEventListener('pointerup',up);addEventListener('pointercancel',up);

// labels follow the block's corners
const v=new T.Vector3(),proj=(x,y,z)=>{v.set(x,y,z).applyMatrix4(G.matrixWorld).project(C);return[(v.x+1)/2*cw,(1-v.y)/2*ch]};
let r0=null;
let on=true,raf=0;
function loop(t){raf=0;
 if(!drag){vx*=.94;vy*=.94;rx+=vx;ry+=vy;rx*=.95;ry=ry*.97}
 const fl=calm?0:t/1000;
 G.rotation.set(rx+ty*.35+(calm?0:Math.sin(fl*.8)*.05),ry+tx*.6+(calm?0:Math.sin(fl*.55)*.18),calm?0:Math.sin(fl*.7)*.03);
 G.position.y=calm?0:Math.sin(fl*1.1)*.09;
 G.updateMatrixWorld();R.render(S,C);
 const a=proj(-W/2,H/2,D/2),b=proj(-W/2,-H/2,D/2);
 if(!r0){const k=[G.rotation.clone(),G.position.y];G.rotation.set(0,0,0);G.position.y=0;G.updateMatrixWorld();r0=[proj(-W/2,H/2,D/2),proj(-W/2,-H/2,D/2)];G.rotation.copy(k[0]);G.position.y=k[1];G.updateMatrixWorld()}
 tag.style.translate=`${a[0]-r0[0][0]}px ${a[1]-r0[0][1]}px`;stat.style.translate=`${b[0]-r0[1][0]}px ${b[1]-r0[1][1]}px`;
 if(on)raf=requestAnimationFrame(loop)}
addEventListener('resize',()=>{r0=null});
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(cv);
card.classList.add('live');
}catch(err){console.warn(err)}
