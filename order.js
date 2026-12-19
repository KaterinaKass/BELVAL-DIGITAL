const TH=(()=>{try{return JSON.parse(document.getElementById('thumbs').textContent)}catch(e){return{t:{},p:{}}}})();
const thumb=k=>{const v=TH.t[k],s=document.createElement('span');s.className='oth';s.setAttribute('aria-hidden','true');if(!v)return s;if(v.startsWith('pk')){s.classList.add(v);s.innerHTML='<svg viewBox="0 0 '+(v==='pkc'?'24 24':'48 48')+'">'+TH.p[v]+'</svg>'}else{const i=new Image();i.src=v;i.alt='';i.loading='lazy';s.append(i)}return s};
(()=>{const me=document.currentScript,$=i=>document.getElementById(i),K='bdOrder';
let set=new Set();try{set=new Set(JSON.parse(localStorage.getItem(K)||'[]'))}catch(e){}
const save=()=>{try{localStorage.setItem(K,JSON.stringify([...set]))}catch(e){}};
const badge=()=>{const c=$('cn');c.textContent=set.size;c.hidden=!set.size;$('cart').setAttribute('aria-label','Your order, '+set.size+(set.size==1?' item':' items'))};
const draw=()=>{const l=$('olist');l.replaceChildren(...[...set].map(k=>{const i=k.indexOf(': '),cat=i>0?k.slice(0,i):'Service',name=i>0?k.slice(i+2):k;
  const CN={Web:'Website add-on',Website:'Website',Package:'Package',Visibility:'Visibility',Branding:'Branding'};const li=document.createElement('li');li.innerHTML='<span class="oc"></span><span class="on"></span><button type="button" class="orm">Remove</button>';li.prepend(thumb(k));
  li.querySelector('.oc').textContent=CN[cat]||cat;li.querySelector('.on').textContent=name;const b=li.querySelector('button');b.setAttribute('aria-label','Remove '+name);b.onclick=()=>{set.delete(k);save();draw()};return li}));
 $('ocount').textContent=set.size+(set.size==1?' service':' services');$('oempty').hidden=set.size>0;l.hidden=!set.size;$('osend').disabled=false;badge()};
$('of').onsubmit=e=>{e.preventDefault();const d=new FormData(e.target);
 const sub='Order from '+d.get('name'),txt='Order:\n'+([...set].map(x=>'- '+x).join('\n')||'- (nothing selected)')+'\n\nPreferred call time: '+(d.get('slot')||'not chosen')+'\n\nName: '+d.get('name')+'\nEmail: '+d.get('email')+(d.get('company')?'\nCompany: '+d.get('company'):'')+(d.get('phone')?'\nPhone: '+phoneFull(d.get('cc'),d.get('phone')):'')+'\n\n'+d.get('msg');if(window.bdSend&&bdSend(e.target,sub,txt,d))return;location.href='mailto:'+me.dataset.mail+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(txt)};
const h=document.querySelector('header'),sc=()=>h.classList.toggle('on',scrollY>30);addEventListener('scroll',sc,{passive:true});sc();
const bg=document.querySelector('.burger'),nav=$('nav');if(bg)bg.onclick=()=>{const o=bg.getAttribute('aria-expanded')!='true';bg.setAttribute('aria-expanded',o);nav.classList.toggle('open',o);h.classList.toggle('mo',o)};
addEventListener('storage',e=>{if(e.key==K){try{set=new Set(JSON.parse(e.newValue||'[]'))}catch(_){}draw()}});
draw()})();
document.querySelectorAll('form textarea').forEach(t=>{if(CSS.supports('field-sizing','content'))return;const f=()=>{t.style.height='auto';t.style.height=Math.min(320,t.scrollHeight+2)+'px'};t.addEventListener('input',f)});
