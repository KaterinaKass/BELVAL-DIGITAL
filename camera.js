import * as T from './assets/three.module.min.js';
const cv=document.getElementById('cam'),host=cv.parentElement;
try{
const R=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true});
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.1;R.setPixelRatio(Math.min(devicePixelRatio,2));
const S=new T.Scene(),C=new T.PerspectiveCamera(28,1,.1,100);C.position.set(0,.1,13.5);
// coloured softboxes, reflected by the camera body
const E=new T.Scene();E.background=new T.Color(0x000000);
const box=(c,i,x,y,z,w,h)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};
box(0x0a6cff,10,-7,3,3,5,7);box(0x2ab8ff,5,-3,7,1,6,2);box(0xff0a86,11,7,1,3,4,8);box(0xff5030,6,5,6,-3,6,3);box(0x8a20ff,4,1,-7,3,8,2);box(0xff2060,3,2,-1,8,1,5);
S.environment=new T.PMREMGenerator(R).fromScene(E,.03).texture;
const L=(c,i,x,y,z)=>{const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);S.add(l)};
L(0x1e80ff,.9,-5,4,4);L(0xff1a7a,1.3,6,1,3);L(0xff5a3a,1,3,6,-2);L(0xffffff,.5,0,5,6);
// leather grain
const gc=document.createElement('canvas');gc.width=gc.height=256;const gx=gc.getContext('2d');gx.fillStyle='#888';gx.fillRect(0,0,256,256);
for(let i=0;i<5200;i++){gx.fillStyle=Math.random()>.5?'#ccc':'#333';gx.fillRect(Math.random()*256,Math.random()*256,2,2)}
const gt=new T.CanvasTexture(gc);gt.wrapS=gt.wrapT=T.RepeatWrapping;gt.repeat.set(.8,.8);
// black rangefinder in the style of a Leica M (no logo)
const body=new T.MeshPhysicalMaterial({color:0x050506,roughness:.34,metalness:.35,clearcoat:.35,clearcoatRoughness:.3,envMapIntensity:.07}),
 skin=new T.MeshStandardMaterial({color:0x070708,roughness:.88,metalness:.05,bumpMap:gt,bumpScale:.9,envMapIntensity:.06}),
 met=new T.MeshStandardMaterial({color:0x111114,roughness:.25,metalness:.9,envMapIntensity:.25}),
 rub=new T.MeshStandardMaterial({color:0x060607,roughness:.5,metalness:.4,envMapIntensity:.12}),
 chr=new T.MeshStandardMaterial({color:0xcfd0d8,roughness:.14,metalness:1}),
 win=new T.MeshPhysicalMaterial({color:0x05070c,roughness:.04,metalness:.3,clearcoat:1,iridescence:.6,iridescenceThicknessRange:[300,300]}),
 ink=new T.MeshBasicMaterial({color:0xdedede}),
 blk=new T.MeshStandardMaterial({color:0x020206,roughness:.3,metalness:.6,side:T.DoubleSide});
const G=new T.Group();S.add(G);
const add=(g,m,x=0,y=0,z=0,p=G)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);p.add(o);return o};
function poly(pts,d,r=.12,bv=.06){ // rounded polygon extruded
 const s=new T.Shape(),n=pts.length,v=pts.map(p=>new T.Vector2(...p));
 for(let i=0;i<n;i++){const a=v[(i+n-1)%n],b=v[i],c=v[(i+1)%n],q=r;
  const p1=b.clone().add(a.clone().sub(b).setLength(q)),p2=b.clone().add(c.clone().sub(b).setLength(q));
  i?s.lineTo(p1.x,p1.y):s.moveTo(p1.x,p1.y);s.quadraticCurveTo(b.x,b.y,p2.x,p2.y)}
 s.closePath();const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:bv,bevelThickness:bv,bevelSegments:6,curveSegments:16});g.translate(0,0,-d/2);return g}
const rect=(w,h)=>[[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]];
// body: rounded ends seen from above, like the real thing
const W=4.6,H=2.5,D=1.2;
const slab=(w,d,h,m,y)=>{const g=poly(rect(w,d),h,d*.48,.07);g.rotateX(-Math.PI/2);return add(g,m,0,y,0)};
slab(W,D,H,body,0);
slab(W+.04,D+.04,1.5,skin,-.4);                                         // leather band
add(poly(rect(.82,.48),.06,.07,.02),win,1.42,.82,D/2+.08);             // viewfinder window
add(poly(rect(.4,.3),.06,.06,.02),win,-1.55,.82,D/2+.08);             // rangefinder window
add(poly(rect(.36,.26),.05,.05,.02),new T.MeshStandardMaterial({color:0x2a2a30,roughness:.9}),-.75,.86,D/2+.08); // frame-line sensor
const cyl=(a,b,h,m,x,y,z,p=G,n=72)=>add(new T.CylinderGeometry(a,b,h,n),m,x,y,z,p);
const ribs=(r,h,n,x,y,z,p=G,m=rub,t=.035)=>{const im=new T.InstancedMesh(new T.BoxGeometry(t,h,.05),m,n),o=new T.Object3D();for(let i=0;i<n;i++){const a=i/n*6.2832;o.position.set(Math.cos(a)*r,0,Math.sin(a)*r);o.rotation.y=-a;o.updateMatrix();im.setMatrixAt(i,o.matrix)}im.position.set(x,y,z);p.add(im)};
const top=H/2+.07;
cyl(.4,.4,.2,body,-1.2,top+.1,-.12);ribs(.4,.14,64,-1.2,top+.1,-.12);   // shutter speed dial
cyl(.36,.36,.012,ink,-1.2,top+.205,-.12,G,48).scale.set(.06,1,.06);
cyl(.24,.26,.1,met,-1.86,top+.05,.18);add(new T.TorusGeometry(.27,.045,12,40),body,-1.86,top+.06,.18).rotation.x=1.5708; // release collar + on/off ring
cyl(.13,.13,.08,chr,-1.86,top+.13,.18);                                 // shutter button
cyl(.32,.32,.16,body,1.6,top+.08,-.05);ribs(.32,.1,52,1.6,top+.08,-.05); // ISO dial
add(poly(rect(.72,.56),.05,.06,.02),met,.35,top+.02,-.02).rotation.x=-1.5708; // hot shoe
for(const s of [-1,1]){const t=add(new T.TorusGeometry(.12,.03,12,32),chr,s*(W/2+.02),.72,0);t.rotation.y=1.57}
cyl(.1,.1,.08,met,.92,-.42,D/2+.06).rotation.x=1.5708;                // lens release
add(poly(rect(.8,.45),.1,.12,.03),rub,1.42,.82,-D/2-.08);              // eyepiece
// lens: a compact black 50 mm, built along +Y then turned to face +Z
const N=new T.Group();N.rotation.x=Math.PI/2;N.scale.setScalar(.88);N.position.set(-.1,-.22,D/2+.04);G.add(N);
const lathe=(p,m)=>add(new T.LatheGeometry(p.map(a=>new T.Vector2(...a)),128),m,0,0,0,N);
lathe([[.95,0],[.95,.08],[.9,.1]],met);
lathe([[.88,.08],[.92,.11],[.92,.38],[.88,.41]],body);ribs(.92,.2,40,0,.245,0,N,body,.09);      // aperture ring
lathe([[.86,.41],[.86,.62]],body);
lathe([[.86,.62],[.93,.66],[.93,1.06],[.88,1.1]],body);ribs(.935,.34,120,0,.86,0,N);            // focus ring
add(new T.SphereGeometry(.16,24,16),body,0,.86,.95,N).scale.set(1.2,.9,.55);                    // focus tab
lathe([[.88,1.1],[.88,1.56],[.91,1.6],[.91,1.74],[.84,1.76]],body);
// white scale marks on top of the lens
const tm=new T.InstancedMesh(new T.BoxGeometry(.012,.06,.02),ink,13),o=new T.Object3D();
for(let i=0;i<13;i++){const a=-Math.PI/2+(i-6)*.07;o.position.set(Math.cos(a)*.865,.5+(i%2?.02:0),Math.sin(a)*.865);o.rotation.y=-a;o.updateMatrix();tm.setMatrixAt(i,o.matrix)}N.add(tm);
const tm2=new T.InstancedMesh(new T.BoxGeometry(.01,.035,.02),ink,9);for(let i=0;i<9;i++){const a=-Math.PI/2+(i-4)*.13;o.position.set(Math.cos(a)*.93,.25,Math.sin(a)*.93);o.rotation.y=-a;o.updateMatrix();tm2.setMatrixAt(i,o.matrix)}N.add(tm2);
const steps=[];for(let i=0;i<8;i++){const r=.84-i*.03,y=1.76-i*.04;steps.push([r,y],[r,y-.03])}steps.push([.5,1.3],[0,1.25]);lathe(steps,blk);
const glass=(r,y,bulge,c,o,ir)=>{const g=new T.SphereGeometry(r/Math.sin(bulge),64,32,0,6.2832,0,bulge);const m=new T.MeshPhysicalMaterial({color:c,roughness:.02,metalness:.2,transparent:true,opacity:o,clearcoat:1,iridescence:1,iridescenceIOR:1.9,iridescenceThicknessRange:[ir,ir],envMapIntensity:1.5,depthWrite:false});add(g,m,0,y-r/Math.sin(bulge),0,N)};
glass(.45,1.48,.6,0x0a3a38,.75,320);glass(.62,1.6,.55,0x08183a,.4,390);
G.rotation.set(.1,-.62,.02);
let zt=1,z=1,tx=0,ty=0,cx=0,cy=0,vis=false,raf=0;const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
function size(){const w=cv.clientWidth,h=cv.clientHeight;R.setSize(w,h,false);C.aspect=w/h;C.position.z=C.aspect<1.15?14.2*1.15/C.aspect:13.6;C.updateProjectionMatrix();if(still)R.render(S,C)}
function loop(t){raf=0;cx+=(tx-cx)*.06;cy+=(ty-cy)*.06;G.rotation.y=-.66+cx*.55;G.rotation.x=.12+cy*.32;G.rotation.z=.02-cx*.04;G.position.set(C.aspect>1?.6:.1,Math.sin(t/1100)*.16,0);z+=(zt-z)*.05;G.scale.setScalar(z);R.render(S,C);if(vis)raf=requestAnimationFrame(loop)}
host.addEventListener('pointermove',e=>{const b=host.getBoundingClientRect(),c=cv.getBoundingClientRect();tx=(e.clientX-(c.left+c.width/2))/(b.width*.6);ty=(e.clientY-(b.top+b.height/2))/(b.height*.6);tx=Math.max(-1,Math.min(1,tx));ty=Math.max(-1,Math.min(1,ty))});
const bgd=host.querySelector('.sbg'),calm=still;
const ray=new T.Raycaster(),mp=new T.Vector2(),hit=e=>{const r=cv.getBoundingClientRect();mp.set((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2);ray.setFromCamera(mp,C);return Math.abs(mp.x)<=1&&Math.abs(mp.y)<=1&&ray.intersectObject(G,true).length>0};
host.addEventListener('pointermove',e=>{if(e.pointerType!='mouse')return;if(!calm)bgd.style.translate=`${-tx*22}px ${-ty*16}px`;zt=hit(e)?1.05:1});
host.addEventListener('pointerleave',()=>{tx=ty=0;zt=1});
new ResizeObserver(size).observe(cv);size();
if(still)R.render(S,C);else new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis&&!raf)raf=requestAnimationFrame(loop)}).observe(cv);
}catch(e){cv.style.display='none';console.warn('3D camera unavailable',e)}
