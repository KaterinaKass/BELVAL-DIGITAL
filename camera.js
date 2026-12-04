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
const nc=document.createElement('canvas');nc.width=nc.height=256;const nx=nc.getContext('2d'),nd=nx.createImageData(256,256);for(let i=0;i<nd.data.length;i+=4){const v=112+Math.random()*32;nd.data[i]=nd.data[i+1]=nd.data[i+2]=v;nd.data[i+3]=255}nx.putImageData(nd,0,0);
const nt=new T.CanvasTexture(nc);nt.wrapS=nt.wrapT=T.RepeatWrapping;nt.repeat.set(3,3);
const body=new T.MeshPhysicalMaterial({color:0x16161f,roughness:.46,metalness:.5,clearcoat:.35,clearcoatRoughness:.3,bumpMap:nt,bumpScale:.18}),
 skin=new T.MeshStandardMaterial({color:0x111118,roughness:.75,metalness:.2,bumpMap:gt,bumpScale:.6}),
 met=new T.MeshStandardMaterial({color:0x22222c,roughness:.28,metalness:.9,bumpMap:nt,bumpScale:.08}),
 rub=new T.MeshStandardMaterial({color:0x0d0d13,roughness:.66,metalness:.25,bumpMap:nt,bumpScale:.3}),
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
// front of the lens: engraved name ring, then a deep black barrel
lathe([[1.16,2.46],[1.1,2.47],[.99,2.45],[.97,2.4]],new T.MeshStandardMaterial({color:0x0a0a10,roughness:.35,metalness:.4}));
const o3=new T.Object3D(),ti=new T.InstancedMesh(new T.BoxGeometry(.008,.003,.05),new T.MeshBasicMaterial({color:0xbfc3d0}),70);
for(let i=0;i<70;i++){const a=-2.3+i*.034;if(i%9>6)continue;o3.position.set(Math.cos(a)*1.06,2.469,Math.sin(a)*1.06);o3.rotation.y=-a;o3.updateMatrix();ti.setMatrixAt(i,o3.matrix)}N.add(ti);
const matte=new T.MeshStandardMaterial({color:0x020204,roughness:.9,metalness:0,side:T.DoubleSide});
lathe([[.97,2.4],[.95,2.32],[.9,2.1],[.78,1.95],[.62,1.8],[.5,1.68],[0,1.62]],matte);
for(const[rr,y]of[[.92,2.2],[.84,2.04],[.7,1.88],[.56,1.74]]){const b=add(new T.TorusGeometry(rr,.012,6,96),new T.MeshStandardMaterial({color:0x0c0c12,roughness:.5,metalness:.6}),0,y,0,N);b.rotation.x=1.5708}
// aperture blades
const bl=new T.MeshStandardMaterial({color:0x101016,roughness:.38,metalness:.8,side:T.DoubleSide});
for(let i=0;i<9;i++){const sh=new T.Shape();sh.moveTo(.2,0);sh.lineTo(.62,-.05);sh.lineTo(.62,.32);sh.lineTo(.2,.08);const m=add(new T.ShapeGeometry(sh),bl,0,1.84+i*.002,0,N);m.rotation.set(-1.5708,0,i*.6981)}
// glass: real refraction for the front element, coated inner elements that throw coloured reflections
const glass=(r,y,bulge,o)=>{const g=new T.SphereGeometry(r/Math.sin(bulge),96,48,0,6.2832,0,bulge);const m=new T.MeshPhysicalMaterial({...o,envMap:S.environment});const x=add(g,m,0,y-r/Math.sin(bulge),0,N);return x};
glass(.95,2.36,.5,{color:0xffffff,transmission:1,ior:1.52,thickness:.35,roughness:0,metalness:0,attenuationColor:new T.Color(0x9fb8d8),attenuationDistance:1.5,specularIntensity:1,clearcoat:1,clearcoatRoughness:0,iridescence:.55,iridescenceIOR:1.6,iridescenceThicknessRange:[260,430],envMapIntensity:.9});
glass(.74,2.02,.55,{color:0x0a2a30,roughness:0,metalness:.1,transparent:true,opacity:.42,clearcoat:1,iridescence:1,iridescenceIOR:1.9,iridescenceThicknessRange:[330,330],envMapIntensity:1.6,depthWrite:false});
glass(.52,1.82,.6,{color:0x3a0c50,roughness:0,metalness:.1,transparent:true,opacity:.45,clearcoat:1,iridescence:1,iridescenceIOR:1.9,iridescenceThicknessRange:[480,480],envMapIntensity:1.6,depthWrite:false});
const hc=document.createElement('canvas');hc.width=hc.height=128;const hx=hc.getContext('2d'),hg=hx.createRadialGradient(64,64,0,64,64,64);hg.addColorStop(0,'rgba(120,90,255,.55)');hg.addColorStop(.5,'rgba(255,40,140,.16)');hg.addColorStop(1,'rgba(0,0,0,0)');hx.fillStyle=hg;hx.fillRect(0,0,128,128);
const halo=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(hc),blending:T.AdditiveBlending,depthWrite:false,transparent:true}));halo.scale.set(11,9,1);halo.position.set(0,0,-3);halo.raycast=()=>{};G.add(halo);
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
