const TH=(()=>{try{return JSON.parse(document.getElementById('thumbs').textContent)}catch(e){return{t:{},p:{}}}})();
const thumb=k=>{const v=TH.t[k],s=document.createElement('span');s.className='oth';s.setAttribute('aria-hidden','true');if(!v)return s;if(v.startsWith('pk')){s.classList.add(v);s.innerHTML='<svg viewBox="0 0 '+(v==='pkc'?'24 24':'48 48')+'">'+TH.p[v]+'</svg>'}else{const i=new Image();i.src=v;i.alt='';i.loading='lazy';s.append(i)}return s};
(()=>{const me=document.currentScript,q=(s,r=document)=>[...r.querySelectorAll(s)],$=i=>document.getElementById(i),set=new Set((()=>{try{return JSON.parse(localStorage.getItem('bdOrder')||'[]')}catch(e){return[]}})()),bar=$('bar'),h=document.querySelector('header'),nav=$('nav'),bg=document.querySelector('.burger');let seen=false;
const draw=()=>{q('.add').forEach(b=>{const on=set.has(b.dataset.k);b.setAttribute('aria-pressed',on);b.textContent=on?'Added ✓':b.dataset.label});
$('picked').replaceChildren(...(set.size?[...set].map(k=>{const b=document.createElement('button');b.type='button';{const n=document.createElement('span');n.className='pnm';n.textContent=k;const x=document.createElement('span');x.className='px';x.textContent='×';b.append(thumb(k),n,x)}b.setAttribute('aria-label','Remove '+k);b.onclick=()=>{set.delete(k);draw()};return b}):[Object.assign(document.createElement('span'),{textContent:'Nothing added yet. You can still write to us.'})]));
$('n').textContent=set.size+(set.size==1?' item':' items');try{localStorage.setItem('bdOrder',JSON.stringify([...set]))}catch(e){}{const c=$('cn');c.textContent=set.size;c.hidden=!set.size;$('cart').setAttribute('aria-label','Your order, '+set.size+(set.size==1?' item':' items'));c.classList.remove('pop');void c.offsetWidth;c.classList.add('pop')}bar.classList.toggle('on',set.size>0&&!seen)};
q('.add').forEach(b=>b.onclick=()=>{set.has(b.dataset.k)?set.delete(b.dataset.k):set.add(b.dataset.k);draw()});
q('[data-pick]').forEach(a=>a.addEventListener('click',()=>{set.add(a.dataset.pick);draw()}));
new IntersectionObserver(([e])=>{seen=e.isIntersecting;draw()}).observe($('order'));
const sc=()=>h.classList.toggle('on',scrollY>30);addEventListener('scroll',sc,{passive:true});sc();
const menu=o=>{document.documentElement.classList.toggle('lock',o);h.classList.toggle('mo',o);nav.classList.toggle('open',o);bg.setAttribute('aria-expanded',o)};bg.onclick=()=>menu(!nav.classList.contains('open'));nav.onclick=()=>menu(false);addEventListener('keydown',e=>{if(e.key=='Escape')menu(false)});matchMedia('(min-width:1001px)').addEventListener('change',()=>menu(false));
$('f').onsubmit=e=>{e.preventDefault();const d=new FormData(e.target),sub='Project request from '+d.get('name'),txt='Order:\n'+([...set].join('\n')||'-')+'\n\nPreferred call time: '+(d.get('slot')||'not chosen')+'\n\nName: '+d.get('name')+'\nEmail: '+d.get('email')+(d.get('phone')?'\nPhone: '+phoneFull(d.get('cc'),d.get('phone')):'')+'\n\n'+d.get('msg');if(window.bdSend&&bdSend(e.target,sub,txt,d))return;location.href='mailto:'+me.dataset.mail+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(txt)};draw();
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
// hero: moving silk drawn on the graphics card, about 1 KB instead of a video file
const silk={m:[0,0]};(()=>{const c=$('silk'),g=c.getContext('webgl',{antialias:false,alpha:false});if(!g)return;
const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o},p=g.createProgram();
g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
g.attachShader(p,sh(g.FRAGMENT_SHADER,`precision highp float;uniform vec2 r,m;uniform float t;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 u=gl_FragCoord.xy/r,q=u;float as=r.x/r.y;q.x*=as;q+=m*vec2(-.06,.06);
vec3 c=vec3(.020,.022,.060);
for(int k=0;k<4;k++){float i=float(k);
float w=n(vec2(q.x*.75+i*3.7-t*.05,t*.07+i*2.))-.5;
float y=.50+(i-1.5)*.11+w*(.75+.1*i)+.10*sin(q.x*1.5+t*.16+i*1.4)+(u.x-.5)*.18;
float d=q.y-y;
float th=.10+.16*n(vec2(q.x*.9+i*5.,t*.06));
float body=smoothstep(-th*1.9,0.,d)*smoothstep(.012,-.004,d);
float fold=.5+.5*sin(d*(26.+i*6.)+q.x*3.+n(vec2(q.x*1.6,i+t*.1))*7.);
vec3 a=mix(vec3(.04,.22,1.),vec3(.42,.10,.95),smoothstep(0.,.38,u.x+w*.35));
a=mix(a,vec3(.93,.04,.52),smoothstep(.28,.66,u.x+w*.4));a=mix(a,vec3(1.,.16,.22),smoothstep(.58,.86,u.x));a=mix(a,vec3(1.,.58,.18),smoothstep(.94,1.3,u.x+w*.3));
c+=a*body*(.30+1.05*fold*fold)*(.55+.7*n(vec2(q.x*1.2-t*.05,q.y*2.+i)));
c+=mix(a,vec3(1.),.35)*exp(-abs(d)*170.)*.9*n(vec2(q.x*2.-t*.15,i*9.));}
c*=1.-.35*pow(length(u-.5)*1.15,2.);c=1.-exp(-c*1.5);c+=(h(gl_FragCoord.xy)-.5)/200.;
gl_FragColor=vec4(c,1.);}`));
g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))return;g.useProgram(p);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'a');const la=g.getAttribLocation(p,'a');g.enableVertexAttribArray(la);g.vertexAttribPointer(la,2,g.FLOAT,false,0,0);
const U=n=>g.getUniformLocation(p,n),ur=U('r'),um=U('m'),ut=U('t');let on=false,raf=0,last=0,mx=0,my=0;
const size=()=>{const s=Math.min(1,1100/c.clientWidth);c.width=c.clientWidth*s;c.height=c.clientHeight*s;g.viewport(0,0,c.width,c.height);draw(6e3)};
const draw=t=>{mx+=(silk.m[0]-mx)*.05;my+=(silk.m[1]-my)*.05;g.uniform2f(ur,c.width,c.height);g.uniform2f(um,mx,my);g.uniform1f(ut,t/1000+20);g.drawArrays(g.TRIANGLES,0,3)};
const loop=t=>{raf=0;if(t-last>30){last=t;draw(t)}if(on)raf=requestAnimationFrame(loop)};
new ResizeObserver(size).observe(c);size();c.classList.add('on');
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(c)})();
// second headline line: words roll like a wheel, one gradient flows through the letters
(()=>{const l=document.querySelector('.l2'),P=q('.wph',l),f=()=>{l.style.setProperty('--w',Math.max(320,...P.map(p=>p.scrollWidth))*1.35+'px');q('.wd',l).forEach(w=>q('span',w).forEach(c=>c.style.setProperty('--x',c.offsetLeft+(c.offsetParent==w?w.offsetLeft:0)-l.offsetLeft+'px')))};document.fonts.ready.then(f);addEventListener('resize',f);
if(calm){P[1].classList.add('won');return}
const T=[2400,3600,1100,1100,1100,1100];let n=0;const show=()=>P[n].classList.add('won'),next=()=>{if(!document.hidden){const o=P[n];o.classList.remove('won');o.classList.add('woff');setTimeout(()=>{o.style.display='none';o.classList.remove('woff');o.offsetWidth;o.style.display=''},720);n=(n+1)%P.length;setTimeout(show,180)}setTimeout(next,T[n])};setTimeout(show,450);setTimeout(next,T[0]+900)})();
// glass card video: plays only while it is on screen
// portfolio: cards slide over each other
const pile=(cs,on)=>{if(calm||!cs.length)return;const st=()=>{if(!on()){cs.forEach(p=>{p.style.scale='';p.style.removeProperty('--d')});return}cs.forEach((p,i)=>{const n=cs[i+1];if(!n)return;const h=p.offsetHeight,k=Math.max(0,Math.min(1,1-(n.getBoundingClientRect().top-parseFloat(getComputedStyle(n).top))/h));p.style.scale=1-k*.07;p.style.setProperty('--d',k*.55)})};addEventListener('scroll',st,{passive:true});addEventListener('resize',st);st()};
const pj=q('.pj');pile(pj,()=>innerWidth>860);pile(q('#services .cat'),()=>innerWidth<=760&&innerHeight>520);
// studio: stars that twinkle slowly
const sky=()=>{const c=$('stars'),x=c.getContext('2d');let S=[],on=false,raf=0,last=0;const size=()=>{c.width=c.clientWidth;c.height=c.clientHeight;S=Array.from({length:Math.round(c.width/11)},()=>({x:Math.random()*c.width,y:Math.random()*c.height,r:.5+Math.random()**3*1.5,p:Math.random()*6.3,s:.5+Math.random()*.9}));draw(0)};
const draw=t=>{x.clearRect(0,0,c.width,c.height);for(const s of S){x.globalAlpha=.12+.8*(.5+.5*Math.sin(t/1000*s.s+s.p))**2;x.fillStyle='#fff';x.beginPath();x.arc(s.x,s.y,s.r,0,6.3);x.fill();if(s.r>1.4){x.globalAlpha*=.18;x.beginPath();x.arc(s.x,s.y,s.r*3.2,0,6.3);x.fill()}}};
const loop=t=>{raf=0;if(t-last>45){last=t;draw(t)}if(on)raf=requestAnimationFrame(loop)};new ResizeObserver(size).observe(c);if(!calm)new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(c)};
// numbers count up
const cnt=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cnt.unobserve(e.target);const b=e.target,n=+b.dataset.n;if(calm||n<5)return;const t0=performance.now(),f=t=>{const k=Math.min(1,(t-t0)/1200);b.textContent=Math.round(n*(1-(1-k)**3));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}),{threshold:.5});q('[data-n]').forEach(b=>cnt.observe(b));

const far=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){$('studio').classList.add('near');q('.pn').forEach(p=>p.src=p.dataset.src);sky();import(new URL(me.dataset.cam,location.href));far.disconnect()}}),{rootMargin:'700px 0px'});far.observe($('studio'));
// show blocks as they scroll in
const rv=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rv.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
q('.rv,.ph').forEach(x=>{x.classList.add('rv');const i=[...x.parentNode.children].indexOf(x);x.style.setProperty('--dl',(i%4)*80+'ms');rv.observe(x)});
// visibility: the picture follows the row
{const m=$('minis'),b=$('mmore');if(m&&b)b.addEventListener('click',()=>{const n=+m.dataset.n+4,all=m.children.length;const first=m.children[n-4];if(n>=all){m.removeAttribute('data-n');b.parentNode.remove()}else m.dataset.n=n;if(first){first.querySelector('a,button')?.focus({preventScroll:true})}})}
{const b=$('vmore');if(b)b.addEventListener('click',()=>{$('vcards').classList.add('all');b.parentNode.remove();const f=document.querySelector('.vmore');if(f)f.querySelector('button').focus({preventScroll:true})})}
// photo strips: first one open
const st=q('.strip'),open=s=>st.forEach(x=>x.classList.toggle('on',x==s));st.forEach(s=>{s.addEventListener('pointerenter',()=>{if(innerWidth>760)open(s)});s.addEventListener('focusin',()=>open(s));s.addEventListener('click',()=>open(s))});open(st[0]);
// photo packages: click a card to open its gallery below
const pg=$('pgal'),gals=q('.gal'),gcap=$('gcap');let cg=null;
const showGal=(k,go=1)=>{gals.forEach(g=>g.hidden=g.dataset.g!=k);cg=gals.find(g=>!g.hidden);q('img[data-src]',cg).forEach(i=>{i.src=i.dataset.src;i.removeAttribute('data-src')});gcap.textContent=cg.dataset.t;gcap.dataset.n=cg.children.length+' photos';cg.scrollLeft=0;st.forEach(x=>x.classList.toggle('sel',x.dataset.g==k));if(pg.hidden){pg.hidden=false;pg.classList.remove('show');void pg.offsetWidth;pg.classList.add('show')}if(go&&!fine)setTimeout(()=>pg.scrollIntoView({behavior:calm?'auto':'smooth',block:'nearest'}),60)};
st.forEach(s=>{s.addEventListener('click',e=>{showGal(s.dataset.g,innerWidth>760)});s.addEventListener('keydown',e=>{if((e.key=='Enter'||e.key==' ')&&e.target==s){e.preventDefault();showGal(s.dataset.g)}})});
// phones: the photos of the open category are there from the start
if(innerWidth<=760)new IntersectionObserver((es,o)=>{if(es.some(e=>e.isIntersecting)){o.disconnect();if(pg.hidden)showGal(st.find(x=>x.classList.contains('on')).dataset.g,0)}},{rootMargin:'600px 0px'}).observe($('photo'));
q('.gnav button').forEach(b=>b.onclick=()=>cg&&cg.scrollBy({left:(b.classList.contains('gp')?-1:1)*cg.clientWidth*.8,behavior:calm?'auto':'smooth'}));
const lb=$('lb'),li=lb.querySelector('img');let its=[],ix=0;const lshow=i=>{ix=(i+its.length)%its.length;const b=its[ix];li.src=b.dataset.l;li.width=b.dataset.w;li.height=b.dataset.h;li.alt=b.querySelector('img').alt;const lc=$('lcap');if(lc)lc.textContent=b.dataset.c||''};
q('.gi').forEach(b=>b.onclick=()=>{its=q('.gi',b.parentNode);lshow(its.indexOf(b));lb.showModal();lb.focus()});
lb.querySelector('.lx').onclick=()=>lb.close();lb.querySelector('.lp').onclick=()=>lshow(ix-1);lb.querySelector('.ln2').onclick=()=>lshow(ix+1);
lb.addEventListener('click',e=>{if(e.target==lb)lb.close()});lb.addEventListener('keydown',e=>{if(e.key=='ArrowLeft')lshow(ix-1);if(e.key=='ArrowRight')lshow(ix+1)});
{let tx=null,ty;lb.addEventListener('touchstart',e=>{tx=e.touches.length==1?e.touches[0].clientX:null;ty=e.touches[0].clientY},{passive:true});lb.addEventListener('touchend',e=>{if(tx===null)return;const t=e.changedTouches[0],d=t.clientX-tx;tx=null;if(Math.abs(d)>45&&Math.abs(d)>Math.abs(t.clientY-ty)*1.5)lshow(ix+(d<0?1:-1))},{passive:true})}
// studio videos and photos: loaded and started about two screens ahead, paused once far away
new IntersectionObserver((es,o)=>{if(es.some(e=>e.isIntersecting)){o.disconnect();q('.photos img').forEach(i=>i.loading='eager')}},{rootMargin:'1400px 0px'}).observe(document.querySelector('.photos'));
if(!calm&&!(navigator.connection&&navigator.connection.saveData)){const V=q('.ph video');let near=false;
 // the first frame is a normal picture under each video; the video shows only once it really plays
 V.forEach(v=>{v.muted=true;v.addEventListener('playing',()=>v.classList.add('go'),{once:true})});
 const go=()=>V.forEach(v=>{if(near&&v.paused)v.play().catch(()=>{})});
 new IntersectionObserver(([e])=>{near=e.isIntersecting;near?go():V.forEach(v=>v.pause())},{rootMargin:'3000px 0px'}).observe(document.querySelector('.photos'));
 addEventListener('touchend',go,{passive:true})}
// drag the video row
// section 5 tabs; links to #video open the second one
{const t=$('vtabs'),b=q('button',t),show=i=>{t.style.setProperty('--t',i);b.forEach((x,k)=>{const on=k===i;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on})};
b.forEach((x,i)=>{x.onclick=()=>show(i);x.onkeydown=e=>{if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;e.preventDefault();show(1-i);b[1-i].focus()}});
q('a[href="#video"],a[href="#visibility"]').forEach(a=>a.addEventListener('click',e=>{const v=a.hash==='#video';show(v?1:0);if(v){e.preventDefault();history.pushState(null,'','#video');$('visibility').scrollIntoView()}}));
if(location.hash==='#video'){show(1);$('visibility').scrollIntoView()}}
// packages: the colour light glides after the cursor on number tiles
if(fine)q('.num').forEach(c=>{let x=0,y=0,tx=0,ty=0,on=0;
const at=e=>{const r=c.getBoundingClientRect();tx=e.clientX-r.left;ty=e.clientY-r.top},set=()=>{c.style.setProperty('--mx',x.toFixed(1)+'px');c.style.setProperty('--my',y.toFixed(1)+'px')};
const step=()=>{const k=calm?1:.14;x+=(tx-x)*k;y+=(ty-y)*k;on=Math.abs(tx-x)+Math.abs(ty-y)>.3;set();if(on)requestAnimationFrame(step)};
c.addEventListener('pointerenter',e=>{at(e);x=tx;y=ty;set()});c.addEventListener('pointermove',e=>{at(e);if(!on){on=1;requestAnimationFrame(step)}})});
if(!fine||calm)return;
$('hero').addEventListener('pointermove',e=>{silk.m=[e.clientX/innerWidth-.5,e.clientY/innerHeight-.5]});
})();
{const st=document.querySelector('#work .stack');if(st){const cs=[...st.children],d=document.createElement('div');d.className='wdots';d.setAttribute('aria-label','Projects');
cs.forEach((c,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Project '+(i+1));b.onclick=()=>st.scrollTo({left:c.offsetLeft-20,behavior:'smooth'});d.append(b)});st.after(d);
const upd=()=>{const x=st.scrollLeft+st.clientWidth/2;let k=0;cs.forEach((c,i)=>{if(c.offsetLeft<=x)k=i});[...d.children].forEach((b,i)=>b.setAttribute('aria-current',i==k))};st.addEventListener('scroll',upd,{passive:true});upd()}}
{const c=document.querySelector('#compare details');if(c){const op=()=>{if(location.hash=='#compare')c.open=true};document.querySelectorAll('a[href="#compare"]').forEach(a=>a.addEventListener('click',()=>c.open=true));addEventListener('hashchange',op);op()}}
document.querySelectorAll('form textarea').forEach(t=>{if(CSS.supports('field-sizing','content'))return;const f=()=>{t.style.height='auto';t.style.height=Math.min(320,t.scrollHeight+2)+'px'};t.addEventListener('input',f)});

// GTA VII Belval: Press start shows a loading bar, then the game opens below the banner (not on phones: the section is hidden there).
{const slot=document.getElementById('gtaslot'),sec=slot&&slot.closest('section');if(sec&&(sec.hidden=false,getComputedStyle(sec).display!='none'))fetch(slot.dataset.src).then(r=>r.ok?r.text():Promise.reject()).then(h=>{slot.innerHTML=h.replace(/^[\s\S]*?<meta name="robots"[^>]*>/,'');gta()}).catch(()=>{sec.hidden=true});else if(sec)sec.hidden=true;
function gta(){const sb=document.getElementById('xsb'),sp=document.getElementById('xsp'),game=document.getElementById('xgame');if(sb&&sp&&game){const GAME='/game/?embed=1',pc=document.getElementById('xpc'),lb=document.getElementById('xlb'),tip=document.getElementById('xtip'),
tips=["Tip: no Google profile? Even the cops can't find you.",'Tip: five buttons on a homepage is a getaway car with five steering wheels.','Tip: a site that loads in 6 seconds just drove your client to a rival.',"Tip: reviews are respect. Earn them, don't buy them."];let busy=false;
const open=()=>{sp.classList.add('open');setTimeout(()=>sp.scrollIntoView({behavior:'smooth',block:'start'}),350)};
const start=()=>{if(busy)return;if(sp.classList.contains('open')){sp.scrollIntoView({behavior:'smooth',block:'start'});return}busy=true;sb.classList.add('loading');if(game.getAttribute('src')!==GAME)game.src=GAME;let p=0,t=0;
const tm=setInterval(()=>{p=Math.min(100,p+Math.random()*9+3);pc.textContent=Math.round(p)+'%';lb.style.width=p+'%';if(++t%8==0)tip.textContent=tips[(t/8)%tips.length];if(p>=100){clearInterval(tm);setTimeout(()=>{sb.classList.remove('loading');lb.style.width='0';pc.textContent='0%';busy=false;open()},250)}},90)};
document.getElementById('xgo').addEventListener('click',start);sb.querySelectorAll('.xcast button').forEach(b=>b.addEventListener('click',start));
// unload the game when it is closed, so its music and sounds stop
const stop=()=>{game.src='about:blank'};
const close=()=>{sp.classList.remove('open');stop();sb.scrollIntoView({behavior:'smooth',block:'center'})};
addEventListener('keydown',e=>{if(e.key=='Escape'&&sp.classList.contains('open')&&!document.fullscreenElement)close()});
// the game's own Close button sends {type:'belval-game:close'}
// the game's Close button sends 'belval-game:close'; its final "Book a Discovery Call" sends 'belval-game:book' (close the game, add the call to the order, go to the form)
addEventListener('message',e=>{if(e.origin!==location.origin||e.source!==game.contentWindow||!e.data)return;if(e.data.type==='belval-game:close')close();
else if(e.data.type==='belval-game:book'){sp.style.transition='none';sp.classList.remove('open');stop();void sp.offsetHeight;sp.style.transition='';const a=document.querySelector('a[data-pick="Discovery call"][href="#order"]');if(a)a.click();else location.hash='#order'}})}}}
