// How it works: drag the orb (or tap a step); every step has a small scene to play with
(()=>{const h=document.getElementById('hw');if(!h)return;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,$=(s,r=h)=>r.querySelector(s),A=(s,r=h)=>[...r.querySelectorAll(s)];
const tr=$('.hwr'),tb=A('.hwr button'),tx=A('.hwx'),sc=A('.hwz');let cur=0,pos=0,to=0,raf=0,auto=0,drag=null,seen=false,used=false,chat;
const draw=()=>tr.style.setProperty('--p',pos.toFixed(4));
let last=0;const spin=t=>{const dt=last?Math.min(200,t-last):16;last=t;pos+=(to-pos)*(1-Math.exp(-dt/(drag?40:120)));if(Math.abs(to-pos)<.001)pos=to;draw();if(pos===to){raf=last=0}else raf=requestAnimationFrame(spin)};
const move=v=>{to=v;if(calm){pos=v;draw()}else raf=raf||requestAnimationFrame(spin)};
const show=i=>{if(i===cur)return;cur=i;h.dataset.s=i;[tx,sc].forEach(l=>l.forEach((e,k)=>{e.classList.toggle('on',k===i);e.inert=k!==i}));tb.forEach((b,k)=>{b.setAttribute('aria-selected',k===i);b.tabIndex=k===i?0:-1;b.classList.toggle('past',k<=i)});if(!i)chat()};
const go=i=>{show(i);move(i)},stop=()=>{used=true;clearInterval(auto)},touch=()=>{stop();h.classList.add('used')};
tb.forEach((b,i)=>{b.addEventListener('click',()=>{touch();go(i)});b.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(!d)return;e.preventDefault();touch();const n=(i+d+5)%5;go(n);tb[n].focus()})});
// dragging: the orb follows the pointer, the nearest step opens
const at=e=>{const a=tb[0].getBoundingClientRect(),z=tb[4].getBoundingClientRect(),x0=a.left+a.width/2,x1=z.left+z.width/2;return Math.max(0,Math.min(4,(e.clientX-x0)/(x1-x0)*4))};
tr.addEventListener('pointerdown',e=>{if(e.button)return;drag={x:e.clientX,on:false};stop()});
addEventListener('pointermove',e=>{if(!drag)return;if(!drag.on&&Math.abs(e.clientX-drag.x)<5)return;drag.on=true;touch();tr.classList.add('drag');const v=at(e);move(v);show(Math.round(v))});
const end=()=>{if(!drag)return;const d=drag;drag=null;tr.classList.remove('drag');if(d.on)move(cur)};addEventListener('pointerup',end);addEventListener('pointercancel',end);
tr.addEventListener('dragstart',e=>e.preventDefault());
// it plays by itself until somebody touches it
new IntersectionObserver(([e])=>{clearInterval(auto);if(e.isIntersecting&&!seen){seen=true;if(!cur)chat()}if(e.isIntersecting&&!used&&!calm)auto=setInterval(()=>go((cur+1)%5),5400)},{threshold:.6}).observe($('.hwp'));
$('.hwp').addEventListener('pointerdown',stop);$('.hwp').addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')clearInterval(auto)});$('.hwp').addEventListener('pointerleave',()=>{if(!used&&!calm){clearInterval(auto);auto=setInterval(()=>go((cur+1)%5),5400)}});
// 1 call: the messages come one by one, with a typing sign; a tap plays it again
{const b=$('.z1'),[m1,m2,m3,ty]=A('.ms',b);let T=[];const set=(...on)=>[m1,m2,m3,ty].forEach(x=>x.classList.toggle('hid',!on.includes(x)));
chat=()=>{T.forEach(clearTimeout);T=[];if(calm)return;set();[[250,m1],[950,m1,ty],[1900,m1,m2],[2900,m1,m2,m3]].forEach(([t,...on])=>T.push(setTimeout(()=>set(...on),t)))};b.addEventListener('click',chat);if(!calm)set()}
// 2 plan: tick the list
A('.z2 button').forEach(b=>b.addEventListener('click',()=>b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true')));
// 3 build: change the look of the page
{const b=$('.z3');let k=0;b.addEventListener('click',()=>{k=(k+1)%3;b.dataset.k=k})}
// 4 launch: go live, with confetti
{const b=$('.z4 button'),z=$('.z4');b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);z.classList.toggle('live',on);$('em',z).textContent=on?'Online':'Offline';if(on&&!calm)for(let i=0;i<22;i++){const c=document.createElement('i'),a=Math.random()*Math.PI*2,r=28+Math.random()*62;c.className='cf';c.style.background=['#fff','#ffd23d','#ff3fa4','#7a35ff','#2ad6ff'][i%5];z.append(c);c.animate([{transform:'translate(0,0) rotate(0)',opacity:1},{transform:`translate(${Math.cos(a)*r}px,${Math.sin(a)*r-16}px) rotate(${r*3}deg)`,opacity:1,offset:.6},{transform:`translate(${Math.cos(a)*r*1.15}px,${Math.sin(a)*r+26}px) rotate(${r*5}deg)`,opacity:0}],{duration:1300+Math.random()*500,easing:'cubic-bezier(.15,.7,.3,1)'}).onfinish=()=>c.remove()}})}
// 5 grow: the bars rise towards the pointer
{const z=$('.z5'),b=A('.bars i',z),base=[.26,.4,.5,.68,.88],set=v=>b.forEach((x,i)=>x.style.setProperty('--h',v[i]));z.addEventListener('pointermove',e=>{const r=$('.bars',z).getBoundingClientRect(),x=(e.clientX-r.left)/r.width*5-.5,y=Math.max(.1,Math.min(1,1-(e.clientY-r.top)/r.height));set(base.map((v,i)=>{const w=Math.exp(-((i-x)**2)/1.4);return (v*(1-w)+y*w).toFixed(3)}))});z.addEventListener('pointerleave',()=>set(base))}
sc.forEach((e,k)=>e.inert=k!==0);tx.forEach((e,k)=>e.inert=k!==0);draw();
})();
