(()=>{const me=document.currentScript,q=(s,r=document)=>[...r.querySelectorAll(s)],$=i=>document.getElementById(i),set=new Set(),bar=$('bar'),h=document.querySelector('header'),nav=$('nav'),bg=document.querySelector('.burger');let seen=false;
const draw=()=>{q('.add').forEach(b=>{const on=set.has(b.dataset.k);b.setAttribute('aria-pressed',on);b.textContent=on?'Added ✓':b.dataset.label});
$('picked').replaceChildren(...(set.size?[...set].map(k=>{const b=document.createElement('button');b.type='button';b.textContent=k+' ×';b.setAttribute('aria-label','Remove '+k);b.onclick=()=>{set.delete(k);draw()};return b}):[Object.assign(document.createElement('span'),{textContent:'Nothing added yet. You can still write to us.'})]));
$('n').textContent=set.size+(set.size==1?' item':' items');bar.classList.toggle('on',set.size>0&&!seen)};
q('.add').forEach(b=>b.onclick=()=>{set.has(b.dataset.k)?set.delete(b.dataset.k):set.add(b.dataset.k);draw()});
q('[data-pick]').forEach(a=>a.addEventListener('click',()=>{set.add(a.dataset.pick);draw()}));
new IntersectionObserver(([e])=>{seen=e.isIntersecting;draw()}).observe($('order'));
const sc=()=>h.classList.toggle('on',scrollY>30);addEventListener('scroll',sc,{passive:true});sc();
const menu=o=>{nav.classList.toggle('open',o);bg.setAttribute('aria-expanded',o)};bg.onclick=()=>menu(!nav.classList.contains('open'));nav.onclick=()=>menu(false);
$('f').onsubmit=e=>{e.preventDefault();const d=new FormData(e.target);location.href='mailto:'+me.dataset.mail+'?subject='+encodeURIComponent('Project request from '+d.get('name'))+'&body='+encodeURIComponent('Order:\n'+([...set].join('\n')||'-')+'\n\nName: '+d.get('name')+'\nEmail: '+d.get('email')+'\n\n'+d.get('msg'))};draw();
const far=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){$('studio').classList.add('near');import(new URL(me.dataset.cam,location.href));far.disconnect()}}),{rootMargin:'700px 0px'});far.observe($('studio'));
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
// show blocks as they scroll in
const rv=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rv.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
q('.rv,.pack,.bcard,.site,.mini,.ph').forEach(x=>{x.classList.add('rv');const i=[...x.parentNode.children].indexOf(x);x.style.setProperty('--dl',(i%4)*80+'ms');rv.observe(x)});
// visibility: the picture follows the row
const rows=q('.vrow'),panes=q('.pane'),pick=i=>{rows.forEach((r,j)=>r.classList.toggle('on',i==j));panes.forEach((p,j)=>p.classList.toggle('on',i==j))};
rows.forEach((r,i)=>{r.addEventListener('pointerenter',()=>pick(i));r.addEventListener('focusin',()=>pick(i))});
// photo strips: first one open
const st=q('.strip'),open=s=>st.forEach(x=>x.classList.toggle('on',x==s));st.forEach(s=>{s.addEventListener('pointerenter',()=>open(s));s.addEventListener('focusin',()=>open(s));s.addEventListener('click',()=>open(s))});open(st[0]);
// drag the video row
const rl=document.querySelector('.reels');if(fine){let x0=null,l0,mv=0;rl.addEventListener('pointerdown',e=>{if(e.button||e.target.closest('button'))return;x0=e.clientX;l0=rl.scrollLeft;mv=0});addEventListener('pointermove',e=>{if(x0===null)return;mv=e.clientX-x0;rl.classList.add('drag');rl.scrollLeft=l0-mv});addEventListener('pointerup',()=>{x0=null;rl.classList.remove('drag')})}
if(!fine||calm)return;
q('[data-tilt]').forEach(c=>{c.addEventListener('pointermove',e=>{const b=c.getBoundingClientRect(),x=(e.clientX-b.left)/b.width,y=(e.clientY-b.top)/b.height;c.style.setProperty('--rx',(.5-y)*9+'deg');c.style.setProperty('--ry',(x-.5)*11+'deg');c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%')});c.addEventListener('pointerleave',()=>{c.style.setProperty('--rx','0deg');c.style.setProperty('--ry','0deg')})});
const he=$('hero'),fl=q('.float>div'),mesh=document.querySelector('.mesh');he.addEventListener('pointermove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;fl.forEach(f=>f.style.translate=`${x*f.dataset.d}px ${y*f.dataset.d}px`);mesh.style.translate=`${x*60}px ${y*60}px`});
q('.btn').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.translate=`${(e.clientX-r.left-r.width/2)*.18}px ${(e.clientY-r.top-r.height/2)*.28}px`});b.addEventListener('pointerleave',()=>b.style.translate='0px')});
})();
