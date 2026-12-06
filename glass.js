import * as T from './assets/three.module.min.js';
const cv=document.getElementById('gl3'),card=document.getElementById('gcard'),tag=card.querySelector('.tag'),stat=card.querySelector('.stat');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
try{
const R=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true,premultipliedAlpha:true});
R.setPixelRatio(Math.min(devicePixelRatio,2));R.toneMapping=T.NoToneMapping;R.toneMappingExposure=1;
const S=new T.Scene(),C=new T.PerspectiveCamera(30,1,.1,50);

// bright softboxes: what the glass reflects
const E=new T.Scene();E.background=new T.Color(0x0a0820);
const box=(c,i,x,y,z,w,h)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};
box(0xffffff,10,-5,6,5,8,1.2);box(0x3a8cff,7,-8,0,3,3,9);box(0xff3a9a,8,8,1,3,3,9);box(0xffffff,6,4,-6,6,7,.8);box(0x9a4cff,5,0,8,-4,9,3);box(0xffa050,5,6,5,-5,4,3);box(0xffffff,9,-2,-4,6,.5,8);box(0xffffff,7,7,-2,5,.4,6);
S.environment=new T.PMREMGenerator(R).fromScene(E,.02).texture;

// the B as one solid shape (outline of the logo strokes), with two counters
const s=.092,P=(x,y)=>new T.Vector2((x-24)*s,(24-y)*s),deg=Math.PI/180;
const arc=(o,cx,cy,r,a0,a1,n=36)=>{for(let i=0;i<=n;i++){const a=(a0+(a1-a0)*i/n)*deg;o.push(P(cx+r*Math.cos(a),cy+r*Math.sin(a)))}return o};
const out=[];arc(out,11,8,4,180,270,8);out.push(P(26,4));arc(out,26,15.5,11.5,-90,30.9);arc(out,28.5,31.5,12.5,-53.9,90);out.push(P(11,44));arc(out,11,40,4,90,180,8);
const sh=new T.Shape(out.reverse());
const h1=[P(15,12)];arc(h1,26,15.5,3.5,-90,90,24);h1.push(P(15,19));
const h2=[P(15,27)];arc(h2,28.5,31.5,4.5,-90,90,24);h2.push(P(15,36));
sh.holes.push(new T.Path(h1.reverse()),new T.Path(h2.reverse()));
const D=1.1,bv=.3;
const g=new T.ExtrudeGeometry(sh,{depth:D-2*bv,bevelEnabled:true,bevelThickness:bv,bevelSize:.24,bevelSegments:14,curveSegments:48});
g.computeBoundingBox();const bb=g.boundingBox,cx=(bb.min.x+bb.max.x)/2,cy=(bb.min.y+bb.max.y)/2;g.translate(-cx,-cy,-(D-2*bv)/2);g.computeVertexNormals();
const W=bb.max.x-bb.min.x,H=bb.max.y-bb.min.y;
// logo colours, painted per pixel: blue-violet stem, violet-pink top stroke, red-orange bottom stroke, bright seams between them
const GL=`
uniform vec3 uC[6];uniform vec3 uO;varying vec3 vP;
float sst(float a,float b,float x){return smoothstep(a,b,x);}
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.0;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.0-2.0*f);
 return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 logoCol(out float seam){float lx=(vP.x+uO.x)/uO.z+24.0,ly=24.0-(vP.y+uO.y)/uO.z;
 vec3 stem=mix(uC[0],uC[1],sst(4.0,44.0,ly)),top=mix(uC[2],uC[3],sst(12.0,38.0,lx)),bot=mix(uC[4],uC[5],sst(12.0,40.0,lx));
 float isBot=sst(23.2,23.8,ly),isBowl=sst(14.8,15.4,lx);
 seam=max(1.0-sst(0.0,.45,abs(ly-23.5)),0.0)*isBowl+ (1.0-sst(0.0,.45,abs(lx-15.1)))*(1.0-sst(39.5,41.0,ly))*sst(7.0,8.5,ly);
 return mix(stem,mix(top,bot,isBot),isBowl);}
`;
const U={uC:{value:['#2a8cff','#7a35ff','#7a35ff','#ff3fa4','#ff2a6d','#ff8a3a'].map(c=>new T.Color(c))},uO:{value:new T.Vector3(cx,cy,s)}};
const mat=(side,op,rough)=>{const m=new T.MeshPhysicalMaterial({side,transparent:true,opacity:op,depthWrite:false,roughness:rough,metalness:0,clearcoat:1,clearcoatRoughness:.02,iridescence:.8,iridescenceIOR:1.25,envMapIntensity:2.8,specularIntensity:1,ior:1.5});
 m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,U);
  sh.vertexShader='varying vec3 vP;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvP=position;');
  sh.fragmentShader=GL+sh.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nfloat seam;vec3 lc=logoCol(seam);diffuseColor.rgb*=mix(vec3(1.0),lc,.5);')
   .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\nfloat frost=vn(vP*7.0)*.6+vn(vP*19.0)*.4;float spk=step(.955,h3(floor(vP*110.0)))*sst(.55,.9,vn(vP*3.0+5.0));float crk=0.0;\ntotalEmissiveRadiance+=lc*(.06+frost*.1)+vec3(.7,.85,1.0)*(spk*1.6+crk*.18)+vec3(seam*.9);')
   .replace('#include <opaque_fragment>','float fr=pow(1.0-abs(dot(normalize(normal),normalize(vViewPosition))),3.0);\noutgoingLight=outgoingLight*(.22+.9*fr)+mix(vec3(.85,.95,1.0),lc,.55)*fr*1.8;\ndiffuseColor.a=clamp(diffuseColor.a+frost*.04+spk*.7+fr*.9+seam*.5,0.0,1.0);\n#include <opaque_fragment>')};return m};
const G=new T.Group();S.add(G);
const back=new T.Mesh(g,mat(T.BackSide,.05,.3));back.renderOrder=1;G.add(back);
const front=new T.Mesh(g,mat(T.FrontSide,.05,.02));front.renderOrder=2;G.add(front);
S.add(new T.AmbientLight(0xffffff,.35));const dl=new T.DirectionalLight(0xffffff,2);dl.position.set(-3,4,6);S.add(dl);

// size
let cw=0,ch=0;const size=()=>{cw=cv.clientWidth;ch=cv.clientHeight;if(!cw||!ch)return;R.setSize(cw,ch,false);C.aspect=cw/ch;
 const t=2*Math.tan(C.fov*Math.PI/360),fit=Math.max(H*1.12/t,W*1.12/t/C.aspect);C.position.set(0,0,fit+D);C.updateProjectionMatrix()};
new ResizeObserver(size).observe(cv);size();

// drag to spin (with inertia), cursor tilts it, idle float
let rx=0,ry=0,vx=0,vy=0,tx=0,ty=0,drag=null;
cv.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,id:e.pointerId,t:e.pointerType,lock:0};vx=vy=0});
addEventListener('pointermove',e=>{
 if(drag&&e.pointerId==drag.id){const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
  if(drag.t!='mouse'&&!drag.lock){if(Math.abs(dx)+Math.abs(dy)<6)return;drag.lock=Math.abs(dx)>Math.abs(dy)?1:-1;if(drag.lock>0)cv.setPointerCapture(e.pointerId)}
  if(drag.lock<0)return;drag.x=e.clientX;drag.y=e.clientY;vy=dx*.012;vx=dy*.008;ry+=vy;rx+=vx;cv.classList.add('grab');return}
 if(e.pointerType=='mouse'){tx=e.clientX/innerWidth-.5;ty=e.clientY/innerHeight-.5}});
const up=e=>{if(drag&&e.pointerId==drag.id){drag=null;cv.classList.remove('grab')}};addEventListener('pointerup',up);addEventListener('pointercancel',up);

// labels stay on the letter's corners
const v=new T.Vector3(),I=new T.Matrix4(),proj=(x,y,z,m=G.matrixWorld)=>{v.set(x,y,z).applyMatrix4(m).project(C);return[(v.x+1)/2*cw,(1-v.y)/2*ch]};
const A=[-W/2,H/2,D/2],B=[-W/2,-H/2,D/2];
let on=true,raf=0;
function loop(t){raf=0;
 if(!drag){vx*=.94;vy*=.94;rx+=vx;ry+=vy;rx*=.95;ry*=.97}
 const f=calm?0:t/1000;
 G.rotation.set(rx+ty*.35+(calm?0:Math.sin(f*.8)*.06),ry+tx*.6+(calm?0:Math.sin(f*.55)*.22),calm?0:Math.sin(f*.7)*.03);
 G.position.y=calm?0:Math.sin(f*1.1)*.1;G.updateMatrixWorld();R.render(S,C);
 if(cw){const a=proj(...A),b=proj(...B),a0=proj(...A,I),b0=proj(...B,I);
 tag.style.translate=`${(a[0]-a0[0]).toFixed(1)}px ${(a[1]-a0[1]).toFixed(1)}px`;stat.style.translate=`${(b[0]-b0[0]).toFixed(1)}px ${(b[1]-b0[1]).toFixed(1)}px`}
 if(on)raf=requestAnimationFrame(loop)}
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(cv);
card.classList.add('live');
}catch(err){console.warn(err)}
