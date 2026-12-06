import * as T from './assets/three.module.min.js';
const cv=document.getElementById('cam'),host=cv.parentElement;
try{
const R=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true});
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.5;R.setPixelRatio(Math.min(devicePixelRatio,2));
const S=new T.Scene(),C=new T.PerspectiveCamera(28,1,.1,100);C.position.set(0,.1,13.5);
// coloured softboxes, reflected by the camera body
const E=new T.Scene();E.background=new T.Color(0x05051c);
const box=(c,i,x,y,z,w,h)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};
box(0x0a6cff,10,-7,3,3,5,7);box(0x2ab8ff,5,-3,7,1,6,2);box(0xff0a86,11,7,1,3,4,8);box(0xff5030,6,5,6,-3,6,3);box(0x8a20ff,4,1,-7,3,8,2);box(0xff2060,3,2,-1,8,1,5);
S.environment=new T.PMREMGenerator(R).fromScene(E,.03).texture;
const L=(c,i,x,y,z)=>{const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);S.add(l)};
L(0x1e80ff,3,-5,4,4);L(0xff1a7a,3.4,6,1,3);L(0xff5a3a,2,3,6,-2);
// leather grain
const gc=document.createElement('canvas');gc.width=gc.height=256;const gx=gc.getContext('2d');gx.fillStyle='#888';gx.fillRect(0,0,256,256);
for(let i=0;i<5200;i++){gx.fillStyle=Math.random()>.5?'#ccc':'#333';gx.fillRect(Math.random()*256,Math.random()*256,2,2)}
const gt=new T.CanvasTexture(gc);gt.wrapS=gt.wrapT=T.RepeatWrapping;gt.repeat.set(.8,.8);
const body=new T.MeshStandardMaterial({color:0x16161f,roughness:.42,metalness:.5}),
 skin=new T.MeshStandardMaterial({color:0x111118,roughness:.75,metalness:.2,bumpMap:gt,bumpScale:.6}),
 met=new T.MeshStandardMaterial({color:0x22222c,roughness:.25,metalness:.9}),
 rub=new T.MeshStandardMaterial({color:0x0d0d13,roughness:.6,metalness:.3}),
 chr=new T.MeshStandardMaterial({color:0xd0d0dc,roughness:.15,metalness:1}),
 blk=new T.MeshStandardMaterial({color:0x020206,roughness:.3,metalness:.6,side:T.DoubleSide});
const G=new T.Group();S.add(G);
const add=(g,m,x=0,y=0,z=0,p=G)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);p.add(o);return o};
function poly(pts,d,r=.12){ // rounded polygon extruded
 const s=new T.Shape(),n=pts.length,v=pts.map(p=>new T.Vector2(...p));
 for(let i=0;i<n;i++){const a=v[(i+n-1)%n],b=v[i],c=v[(i+1)%n],q=r;
  const p1=b.clone().add(a.clone().sub(b).setLength(q)),p2=b.clone().add(c.clone().sub(b).setLength(q));
  i?s.lineTo(p1.x,p1.y):s.moveTo(p1.x,p1.y);s.quadraticCurveTo(b.x,b.y,p2.x,p2.y)}
 s.closePath();const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:5,curveSegments:10});g.translate(0,0,-d/2);return g}
const rect=(w,h)=>[[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]];
add(poly(rect(4.2,2.5),1.1,.28),body,0,-.15);
add(poly(rect(4.26,1.75),1.14,.2),skin,0,-.35);
add(poly(rect(.95,2.4),.75,.34),skin,-1.66,-.18,.55);            // grip
add(poly([[-1.05,0],[1.05,0],[.78,.4],[.5,.72],[-.5,.72],[-.78,.4]],1.35,.14),body,0,1.1);  // prism
add(poly(rect(.85,.1),.75,.03),chr,0,1.95,-.05);             // hot shoe
add(poly(rect(.95,.5),.3,.2),rub,0,1.48,-.8);                // eyepiece
const cyl=(a,b,h,m,x,y,z,p=G,n=72)=>add(new T.CylinderGeometry(a,b,h,n),m,x,y,z,p);
const ribs=(r,h,n,x,y,z,p=G,ax)=>{const im=new T.InstancedMesh(new T.BoxGeometry(.035,h,.05),rub,n),o=new T.Object3D();for(let i=0;i<n;i++){const t=i/n*6.2832;o.position.set(Math.cos(t)*r,0,Math.sin(t)*r);o.rotation.y=-t;o.updateMatrix();im.setMatrixAt(i,o.matrix)}im.position.set(x,y,z);p.add(im)};
for(const [x,r,h,z] of [[-1.5,.3,.22,0],[1.45,.4,.24,-.05]]){cyl(r,r,h,met,x,1.3,z);ribs(r,h*.8,44,x,1.3,z)}
cyl(.15,.17,.14,chr,-1.7,1.1,.72);const bt=[[1.55,.35],[1.9,-.1],[1.55,-.6]];for(const[x,y]of bt)add(new T.SphereGeometry(.07,16,12),met,x,y,.62);add(poly(rect(.34,.5),.08,.06),met,1.42,-.75,.6);
for(const s of [-1,1]){const t=add(new T.TorusGeometry(.14,.03,12,32),chr,s*2.2,.75,.1);t.rotation.y=1.57}
// lens, built along +Y then turned to face +Z
const N=new T.Group();N.rotation.x=Math.PI/2;N.position.set(.12,-.2,.55);G.add(N);
const lathe=(p,m)=>add(new T.LatheGeometry(p.map(a=>new T.Vector2(...a)),128),m,0,0,0,N);
lathe([[1.18,0],[1.18,.12],[1.12,.16]],chr);
lathe([[1.1,.1],[1.1,.4],[1.15,.45],[1.15,.5],[1.08,.54]],met);
lathe([[1.08,.5],[1.12,.55],[1.12,1.05],[1.08,1.1]],rub);ribs(1.13,.42,130,0,.8,0,N);
add(new T.TorusGeometry(1.1,.022,10,128),new T.MeshStandardMaterial({color:0xff1030,emissive:0xff1030,emissiveIntensity:1.6}),0,1.17,0,N).rotation.x=1.5708;
lathe([[1.06,1.08],[1.12,1.14],[1.16,1.25],[1.16,1.5],[1.2,1.54],[1.2,1.95],[1.16,2]],met);ribs(1.2,.36,150,0,1.74,0,N);
lathe([[1.15,1.98],[1.22,2.05],[1.27,2.2],[1.27,2.42],[1.24,2.46],[1.16,2.46]],met);
const steps=[];for(let i=0;i<14;i++){const r=1.16-i*.032,y=2.46-i*.05;steps.push([r,y],[r,y-.04])}steps.push([.68,1.7],[0,1.6]);lathe(steps,blk);
const glass=(r,y,bulge,c,o,ir)=>{const g=new T.SphereGeometry(r/Math.sin(bulge),64,32,0,6.2832,0,bulge);const m=new T.MeshPhysicalMaterial({color:c,roughness:.02,metalness:.2,transparent:true,opacity:o,clearcoat:1,iridescence:1,iridescenceIOR:1.9,iridescenceThicknessRange:[ir,ir],envMapIntensity:1.5,depthWrite:false});add(g,m,0,y-r/Math.sin(bulge),0,N)};
glass(.6,1.76,.6,0x0a3a38,.75,320);glass(.36,1.92,.7,0x401060,.5,480);glass(.86,2.18,.55,0x08183a,.33,390);
// front element: clear, hard reflections like real glass
{const R=.86/Math.sin(.55),g=new T.SphereGeometry(R,96,48,0,6.2832,0,.55);
add(g,new T.MeshPhysicalMaterial({color:0x000000,roughness:0,metalness:0,transparent:true,opacity:.18,clearcoat:1,clearcoatRoughness:0,specularIntensity:1,ior:1.6,envMap:S.environment,envMapIntensity:3,depthWrite:false}),0,2.181-R,0,N);
const hl=(w,h,round,soft,a)=>{const c=document.createElement('canvas');c.width=256;c.height=Math.round(256*h/w);const x=c.getContext('2d');x.filter=`blur(${soft}px)`;x.fillStyle=`rgba(255,255,255,${a})`;x.beginPath();x.roundRect(12,12,c.width-24,c.height-24,round);x.fill();return new T.CanvasTexture(c)};
const spot=(t,w,h,px,pz,rot)=>{const d=Math.hypot(px,pz),y=2.18-(R-Math.sqrt(R*R-d*d))+.012;const m=add(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:true,blending:T.AdditiveBlending,depthWrite:false}),px,y,pz,N);m.rotation.set(-Math.PI/2,0,rot);m.raycast=()=>{}};
spot(hl(.42,.24,40,3,.9),.42,.24,-.36,-.4,.5);                     // softbox reflection
spot(hl(.12,.12,60,1.5,1),.09,.09,-.12,-.6,0);                     // small sharp glint
spot(hl(.5,.08,20,6,.35),.5,.08,.32,.5,.5);}                       // faint second light

G.rotation.set(.1,-.62,.02);
let zt=1,z=1,tx=0,ty=0,cx=0,cy=0,vis=false,raf=0;const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
function size(){const w=cv.clientWidth,h=cv.clientHeight;R.setSize(w,h,false);C.aspect=w/h;{const k=innerWidth>1000?.95:1.15;C.position.z=(C.aspect<k?14.2*k/C.aspect:13.6)*(innerWidth<761?.87:1)}C.updateProjectionMatrix();if(still)R.render(S,C)}
function loop(t){raf=0;cx+=(tx-cx)*.06;cy+=(ty-cy)*.06;G.rotation.y=-.66+cx*.55;G.rotation.x=.12+cy*.32;G.rotation.z=.02-cx*.04;G.position.set(C.aspect>1?.6:.1,Math.sin(t/1100)*.16,0);z+=(zt-z)*.05;G.scale.setScalar(z);R.render(S,C);if(vis)raf=requestAnimationFrame(loop)}
host.addEventListener('pointermove',e=>{const b=host.getBoundingClientRect(),c=cv.getBoundingClientRect();tx=(e.clientX-(c.left+c.width/2))/(b.width*.6);ty=(e.clientY-(b.top+b.height/2))/(b.height*.6);tx=Math.max(-1,Math.min(1,tx));ty=Math.max(-1,Math.min(1,ty))});
const bgd=host.querySelector('.sbg'),calm=still;
const ray=new T.Raycaster(),mp=new T.Vector2(),hit=e=>{const r=cv.getBoundingClientRect();mp.set((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2);ray.setFromCamera(mp,C);return Math.abs(mp.x)<=1&&Math.abs(mp.y)<=1&&ray.intersectObject(G,true).length>0};
host.addEventListener('pointermove',e=>{if(e.pointerType!='mouse')return;if(!calm)bgd.style.translate=`${-tx*22}px ${-ty*16}px`;zt=hit(e)?1.05:1});
host.addEventListener('pointerleave',()=>{tx=ty=0;zt=1});
new ResizeObserver(size).observe(cv);size();
if(still)R.render(S,C);else new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis&&!raf)raf=requestAnimationFrame(loop)}).observe(cv);
}catch(e){cv.style.display='none';console.warn('3D camera unavailable',e)}
