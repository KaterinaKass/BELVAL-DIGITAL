import * as T from './assets/three.module.min.js';
const cv=document.getElementById('cam'),host=cv.parentElement;
try{
const R=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true});
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.35;R.setPixelRatio(Math.min(devicePixelRatio,2));
const S=new T.Scene(),C=new T.PerspectiveCamera(28,1,.1,100);C.position.set(0,.1,13.5);
// coloured softboxes, reflected by the camera body
const E=new T.Scene();E.background=new T.Color(0x000000);
const box=(c,i,x,y,z,w,h)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};
box(0xffffff,2.2,-2,6,5,8,3);box(0xffffff,.9,6,2,6,3,5);box(0x0a6cff,9,-8,1,-2,2,9);box(0x2ab8ff,4,-4,7,-2,5,1.5);box(0xff0a86,9,8,1,-2,2,9);box(0xff5030,4,4,7,-3,5,1.5);box(0x8a20ff,1.5,0,-7,0,10,3);
S.environment=new T.PMREMGenerator(R).fromScene(E,.03).texture;
const L=(c,i,x,y,z)=>{const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);S.add(l)};
L(0x1e80ff,1.6,-7,4,-3);L(0xff1a7a,.9,9,1,-7);L(0xff5a3a,.5,2,7,-3);L(0xffffff,1.7,-4,7,6);L(0xdfe6ff,.6,3,-4,5);
// textures made in code: pebbled leather and fine paint grain
const tex=(f,rep)=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');f(x);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rep,rep);return t};
const gt=tex(x=>{x.fillStyle='#808080';x.fillRect(0,0,512,512);for(let i=0;i<9000;i++){const px=Math.random()*512,py=Math.random()*512,r=1.5+Math.random()*3.5,g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,'#d8d8d8');g.addColorStop(1,'rgba(40,40,40,0)');x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,6.3);x.fill()}},1.6);
const nt=tex(x=>{const d=x.createImageData(512,512);for(let i=0;i<d.data.length;i+=4){const v=118+Math.random()*20;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}x.putImageData(d,0,0)},2);
// all-black pro camera in the style of a Canon EOS R1 (no logo)
const body=new T.MeshPhysicalMaterial({color:0x0b0b0d,roughness:.4,metalness:.3,clearcoat:.5,clearcoatRoughness:.3,bumpMap:nt,bumpScale:.35,envMapIntensity:.7}),
 skin=new T.MeshStandardMaterial({color:0x0b0b0d,roughness:.72,metalness:.1,bumpMap:gt,bumpScale:1.6,envMapIntensity:.5}),
 met=new T.MeshStandardMaterial({color:0x1a1a1f,roughness:.22,metalness:.95,envMapIntensity:.9}),
 rub=new T.MeshStandardMaterial({color:0x0b0b0e,roughness:.48,metalness:.35,envMapIntensity:.75}),
 chr=new T.MeshStandardMaterial({color:0x9a9aa4,roughness:.18,metalness:1}),
 win=new T.MeshPhysicalMaterial({color:0x030407,roughness:.05,metalness:.2,clearcoat:1,envMapIntensity:1}),
 ink=new T.MeshBasicMaterial({color:0xcfcfcf}),
 blk=new T.MeshStandardMaterial({color:0x010103,roughness:.55,metalness:.3,side:T.DoubleSide});
const G=new T.Group();S.add(G);const M=new T.Group();M.scale.setScalar(.74);M.position.set(-.1,-.05,-1.1);G.add(M);
const add=(g,m,x=0,y=0,z=0,p=M)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);p.add(o);return o};
function poly(pts,d,r=.12,bv=.06){ // rounded polygon extruded
 const s=new T.Shape(),n=pts.length,v=pts.map(p=>new T.Vector2(...p));
 for(let i=0;i<n;i++){const a=v[(i+n-1)%n],b=v[i],c=v[(i+1)%n],q=r;
  const p1=b.clone().add(a.clone().sub(b).setLength(q)),p2=b.clone().add(c.clone().sub(b).setLength(q));
  i?s.lineTo(p1.x,p1.y):s.moveTo(p1.x,p1.y);s.quadraticCurveTo(b.x,b.y,p2.x,p2.y)}
 s.closePath();const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:bv,bevelThickness:bv,bevelSegments:6,curveSegments:18});g.translate(0,0,-d/2);return g}
const rect=(w,h)=>[[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]];
const cyl=(a,b,h,m,x,y,z,p=M,n=72)=>add(new T.CylinderGeometry(a,b,h,n),m,x,y,z,p);
const ribs=(r,h,n,x,y,z,p=M,m=rub,t=.035)=>{const im=new T.InstancedMesh(new T.BoxGeometry(t,h,.05),m,n),o=new T.Object3D();for(let i=0;i<n;i++){const a=i/n*6.2832;o.position.set(Math.cos(a)*r,0,Math.sin(a)*r);o.rotation.y=-a;o.updateMatrix();im.setMatrixAt(i,o.matrix)}im.position.set(x,y,z);p.add(im);return im};
// body with the viewfinder hump and the built-in vertical grip
add(poly([[-2.1,-2.1],[2.1,-2.1],[2.1,1.45],[1.05,1.45],[.72,2.25],[-.72,2.25],[-1.05,1.45],[-2.1,1.45]],1.5,.34,.1),body);
const F=.86;
add(poly(rect(1.02,2.35),1.15,.48,.12),skin,-1.62,.22,F+.4);           // main hand grip
add(poly(rect(2.2,.95),.45,.4,.08),skin,-.95,-1.56,F+.12);             // vertical grip
add(poly(rect(1.05,2.25),.05,.26,.02),skin,1.45,.12,F);                // leather panel left of the mount
add(poly(rect(1.1,.5),.04,.2,.02),skin,1.45,-1.6,F);
for(const[y,h]of[[.55,1.05],[-.75,1.1]]){const p=add(poly(rect(1.05,h),.05,.14,.02),skin,2.2,y,0);p.rotation.y=Math.PI/2} // port covers
add(new T.BoxGeometry(4.1,.018,.02),blk,0,-.98,F+.06);                  // seam above the vertical grip
// controls
const sb=cyl(.17,.18,.1,met,-1.62,1.62,1.45);sb.rotation.x=.28;cyl(.12,.12,.06,chr,-1.62,1.68,1.47).rotation.x=.28;
add(new T.TorusGeometry(.26,.045,12,40),body,-1.62,1.6,1.45).rotation.x=1.85;
const dw=new T.Group();dw.position.set(-1.62,1.5,.82);dw.rotation.z=Math.PI/2;M.add(dw);cyl(.26,.26,.42,body,0,0,0,dw);ribs(.265,.34,40,0,0,0,dw,rub,.05);  // main dial
cyl(.13,.14,.08,met,-1.9,-.98,1.25);                                    // second shutter button
const dw2=new T.Group();dw2.position.set(-1.65,-1.02,.72);dw2.rotation.z=Math.PI/2;M.add(dw2);cyl(.22,.22,.36,body,0,0,0,dw2);ribs(.225,.28,36,0,0,0,dw2,rub,.05);
const tl=add(poly(rect(.8,.62),.04,.08,.01),win,-1.55,1.56,-.15);tl.rotation.x=-Math.PI/2;   // top screen
cyl(.32,.32,.16,body,1.55,1.63,.0);ribs(.322,.11,48,1.55,1.63,.0);       // power and mode dial
for(const x of[1.2,1.55,1.9])cyl(.08,.08,.06,met,x,1.56,-.5);
const hs=add(poly(rect(.82,.72),.06,.06,.015),met,0,2.37,-.02);hs.rotation.x=-Math.PI/2;      // hot shoe
add(poly(rect(1.35,1.0),.55,.32,.08),rub,0,1.72,-1.05);                 // eyecup
add(poly(rect(3.3,2.3),.03,.12,.01),win,.2,-.05,-.88);                  // rear screen
for(const y of[1.22,-1.85]){const t=add(new T.TorusGeometry(.13,.035,12,32),chr,2.16,y,.4);t.rotation.y=1.57}
cyl(.17,.17,.12,met,1.42,-.42,F+.04).rotation.x=Math.PI/2;              // lens release
for(const y of[-.55,-.85])cyl(.08,.08,.06,met,-.82,y,F+.03).rotation.x=Math.PI/2;
// big black 24-70 mm zoom, built along +Y then turned to face +Z
const N=new T.Group();N.rotation.x=Math.PI/2;N.position.set(.32,.38,F);M.add(N);
add(new T.TorusGeometry(1.0,.05,12,96),met,.32,.38,F+.02);
const lathe=(p,m)=>add(new T.LatheGeometry(p.map(a=>new T.Vector2(...a)),160),m,0,0,0,N);
lathe([[.98,0],[1.03,.03],[1.03,.12],[1.0,.14]],met);
lathe([[1.0,.14],[1.06,.2],[1.1,.5],[1.1,.52]],body);
lathe([[1.1,.52],[1.16,.56],[1.16,1.26],[1.1,1.3]],rub);ribs(1.165,.62,150,0,.91,0,N,rub,.045);   // zoom ring
lathe([[1.1,1.3],[1.12,1.32],[1.12,1.62],[1.1,1.64]],body);
add(new T.BoxGeometry(.12,.24,.4),body,1.13,1.47,0,N);                   // AF/MF switch
lathe([[1.1,1.64],[1.17,1.68],[1.17,2.2],[1.12,2.24]],rub);ribs(1.175,.46,190,0,1.94,0,N,rub,.03); // focus ring
lathe([[1.12,2.24],[1.15,2.3],[1.18,2.9],[1.22,3.0],[1.22,3.18],[1.19,3.22],[1.1,3.22]],body);
lathe([[1.1,3.22],[1.06,3.18],[1.06,3.08],[1.0,3.05],[.98,2.96]],blk);
lathe([[.98,2.96],[.9,2.7],[.72,2.35],[.56,2.05],[0,1.98]],blk);
const o=new T.Object3D(),tk=(n,r,y,da,h)=>{const im=new T.InstancedMesh(new T.BoxGeometry(.014,h,.02),ink,n);for(let i=0;i<n;i++){const a=-Math.PI/2+(i-(n-1)/2)*da;o.position.set(Math.cos(a)*r,y,Math.sin(a)*r);o.rotation.y=-a;o.updateMatrix();im.setMatrixAt(i,o.matrix)}N.add(im)};
tk(5,1.125,1.47,.22,.16);tk(15,1.125,1.36,.07,.04);                     // white scale marks
const ap=add(new T.RingGeometry(.2,.62,9,1),blk,0,2.12,0,N);ap.rotation.x=-Math.PI/2;         // aperture blades
const glass=(r,y,bulge,c,o,ir)=>{const g=new T.SphereGeometry(r/Math.sin(bulge),64,32,0,6.2832,0,bulge);const m=new T.MeshPhysicalMaterial({color:c,roughness:.02,metalness:.2,transparent:true,opacity:o,clearcoat:1,iridescence:1,iridescenceIOR:1.9,iridescenceThicknessRange:[ir,ir],envMapIntensity:1.6,depthWrite:false});add(g,m,0,y-r/Math.sin(bulge),0,N)};
glass(.56,2.3,.6,0x401060,.45,480);glass(.78,2.6,.55,0x0a3a38,.55,320);glass(.98,3.02,.5,0x08183a,.38,390);
M.traverse(o=>{if(o.material&&!o.material.envMap){o.material.envMap=S.environment;o.material.needsUpdate=true}});
G.rotation.set(.1,-.62,.02);
let zt=1,z=1,tx=0,ty=0,cx=0,cy=0,vis=false,raf=0;const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
function size(){const w=cv.clientWidth,h=cv.clientHeight;R.setSize(w,h,false);C.aspect=w/h;C.position.z=C.aspect<1.15?14.2*1.15/C.aspect:13.6;C.updateProjectionMatrix();if(still)R.render(S,C)}
function loop(t){raf=0;cx+=(tx-cx)*.06;cy+=(ty-cy)*.06;G.rotation.y=-.86+cx*.45;G.rotation.x=.12+cy*.32;G.rotation.z=.02-cx*.04;G.position.set(C.aspect>1?.6:.1,Math.sin(t/1100)*.16,0);z+=(zt-z)*.05;G.scale.setScalar(z);R.render(S,C);if(vis)raf=requestAnimationFrame(loop)}
host.addEventListener('pointermove',e=>{const b=host.getBoundingClientRect(),c=cv.getBoundingClientRect();tx=(e.clientX-(c.left+c.width/2))/(b.width*.6);ty=(e.clientY-(b.top+b.height/2))/(b.height*.6);tx=Math.max(-1,Math.min(1,tx));ty=Math.max(-1,Math.min(1,ty))});
const bgd=host.querySelector('.sbg'),calm=still;
const ray=new T.Raycaster(),mp=new T.Vector2(),hit=e=>{const r=cv.getBoundingClientRect();mp.set((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2);ray.setFromCamera(mp,C);return Math.abs(mp.x)<=1&&Math.abs(mp.y)<=1&&ray.intersectObject(G,true).length>0};
host.addEventListener('pointermove',e=>{if(e.pointerType!='mouse')return;if(!calm)bgd.style.translate=`${-tx*22}px ${-ty*16}px`;zt=hit(e)?1.05:1});
host.addEventListener('pointerleave',()=>{tx=ty=0;zt=1});
new ResizeObserver(size).observe(cv);size();
if(still)R.render(S,C);else new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis&&!raf)raf=requestAnimationFrame(loop)}).observe(cv);
}catch(e){cv.style.display='none';console.warn('3D camera unavailable',e)}
