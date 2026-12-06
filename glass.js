import * as T from './assets/three.module.min.js';
const cv=document.getElementById('gl3'),card=document.getElementById('gcard'),tag=card.querySelector('.tag'),stat=card.querySelector('.stat');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
try{
const R=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true,premultipliedAlpha:true});
R.setPixelRatio(Math.min(devicePixelRatio,2));R.toneMapping=T.NoToneMapping;
const S=new T.Scene(),C=new T.PerspectiveCamera(30,1,.1,50);

// bright softboxes: what the glass reflects
const E=new T.Scene();E.background=new T.Color(0x0a0820);
const box=(c,i,x,y,z,w,h)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);E.add(m)};
box(0xffffff,10,-5,6,5,8,1.2);box(0x3a8cff,7,-8,0,3,3,9);box(0xff3a9a,8,8,1,3,3,9);box(0xffffff,6,4,-6,6,7,.8);box(0x9a4cff,5,0,8,-4,9,3);box(0xffa050,5,6,5,-5,4,3);box(0xffffff,9,-2,-4,6,.5,8);box(0xffffff,7,7,-2,5,.4,6);
S.environment=new T.PMREMGenerator(R).fromScene(E,.02).texture;

// the B built exactly like the logo: three rounded strokes, each with its own gradient
const s=.092,P=(x,y)=>new T.Vector2((x-24)*s,(24-y)*s),deg=Math.PI/180;
const arc=(o,cx,cy,r,a0,a1,n=36)=>{for(let i=0;i<=n;i++){const a=(a0+(a1-a0)*i/n)*deg;o.push(P(cx+r*Math.cos(a),cy+r*Math.sin(a)))}return o};
const bs=.09,hw=4-bs/s; // stroke half-width so that, with the bevel, strokes are 8 units wide like the logo
const stem=[];arc(stem,11,8,hw,180,360,18);arc(stem,11,40,hw,0,180,18);
const top=[P(12,8-hw),P(26,8-hw)];arc(top,26,15.5,7.5+hw,-90,90);top.push(P(20,23+hw));arc(top,20,23,hw,90,270,18);top.push(P(26,23-hw));arc(top,26,15.5,7.5-hw,90,-90,24);top.push(P(12,8+hw));arc(top,12,8,hw,90,270,18);
const bot=[P(14,40+hw),P(28.5,40+hw)];arc(bot,28.5,31.5,8.5+hw,90,-90);bot.push(P(20,23-hw));arc(bot,20,23,hw,-90,-270,18);bot.push(P(28.5,23+hw));arc(bot,28.5,31.5,8.5-hw,-90,90,24);bot.push(P(14,40-hw));arc(bot,14,40,hw,-90,-270,18);
const D=.62,bv=.14,ex={depth:D-2*bv,bevelEnabled:true,bevelThickness:bv,bevelSize:bs,bevelSegments:12,curveSegments:24};
const mk=pts=>{const sh=new T.Shape(T.ShapeUtils.isClockWise(pts)?pts.slice().reverse():pts);return new T.ExtrudeGeometry(sh,ex)};
const parts=[[bot,'#ff2a6d','#ffab4a',[12,40],[42,26],-.07],[top,'#7a35ff','#ff3fa4',[12,8],[40,22],0],[stem,'#2a8cff','#7a35ff',[8,6],[14,42],.07]];
const all=new T.Box3();const geos=parts.map(p=>{const g=mk(p[0]);g.computeBoundingBox();all.union(g.boundingBox);return g});
const cx=(all.min.x+all.max.x)/2,cy=(all.min.y+all.max.y)/2,W=all.max.x-all.min.x,H=all.max.y-all.min.y;
const GL=`
uniform vec3 uA,uB;uniform vec4 uG;uniform vec3 uO;varying vec3 vP;
vec3 strokeCol(){vec2 L=vec2((vP.x+uO.x)/uO.z+24.0,24.0-(vP.y+uO.y)/uO.z),d=uG.zw-uG.xy;float t=clamp(dot(L-uG.xy,d)/dot(d,d),0.0,1.0);return mix(uA,uB,t);}
`;
const G=new T.Group();S.add(G);
parts.forEach((p,i)=>{const g=geos[i];g.translate(-cx,-cy,-(D-2*bv)/2+p[5]);g.computeVertexNormals();
 const U={uA:{value:new T.Color(p[1])},uB:{value:new T.Color(p[2])},uG:{value:new T.Vector4(p[3][0],p[3][1],p[4][0],p[4][1])},uO:{value:new T.Vector3(cx,cy,s)}};
 const m=new T.MeshPhysicalMaterial({transparent:false,opacity:1,roughness:.03,metalness:0,clearcoat:1,clearcoatRoughness:.02,iridescence:.15,iridescenceIOR:1.3,envMapIntensity:1.1,specularIntensity:1});
 m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,U);
  sh.vertexShader='varying vec3 vP;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvP=position;');
  sh.fragmentShader=GL+sh.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nvec3 lc=strokeCol();lc=clamp(mix(vec3(dot(lc,vec3(.333))),lc,1.35),0.0,1.0);diffuseColor.rgb=lc;')
   .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\nfloat fz=abs(dot(normalize(normal),normalize(vViewPosition)));totalEmissiveRadiance+=lc*(.6+.35*fz);')
   .replace('#include <opaque_fragment>','float fr=pow(1.0-abs(dot(normalize(normal),normalize(vViewPosition))),2.5);\noutgoingLight+=mix(lc,vec3(1.0),.3)*fr*.6;\n#include <opaque_fragment>')};
 const me=new T.Mesh(g,m);me.renderOrder=i;G.add(me)});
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
 const cl=v=>Math.max(-28,Math.min(28,v)).toFixed(1);tag.style.translate=`${cl(a[0]-a0[0])}px ${cl(a[1]-a0[1])}px`;stat.style.translate=`${cl(b[0]-b0[0])}px ${cl(b[1]-b0[1])}px`}
 if(on)raf=requestAnimationFrame(loop)}
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(cv);
card.classList.add('live');
}catch(err){console.warn(err)}
