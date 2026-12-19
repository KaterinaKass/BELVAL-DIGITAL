// Phone: country code list (Luxembourg first) plus the local number, checked only when filled in
const phoneFull=(cc,v)=>{v=v.trim();if(cc!='+39'&&cc!='+352')v=v.replace(/^0+/,'');return cc+' '+v};
(()=>{const p=document.getElementById('ph');if(!p)return;const s=p.form.elements.cc,show=p.form.querySelector('.pshow');
 const sync=()=>{show.textContent=s.selectedOptions[0].dataset.f+' '+s.value;p.placeholder=s.value=='+352'?'621 000 000':'Your number'};
 // digits each country uses after the code; Luxembourg mobiles start with 6 and have 9 digits
 const LEN={'+352':[5,11],'+32':[8,9],'+33':[9,9],'+49':[6,12],'+31':[9,9],'+41':[9,9],'+43':[6,13],'+44':[9,10],'+39':[6,11],'+34':[9,9],'+351':[9,9],'+48':[9,9],'+1':[10,10]};
 const check=()=>{const v=p.value.trim(),cc=s.value;let n=v.replace(/\D/g,''),m='';if(cc!='+39'&&cc!='+352')n=n.replace(/^0+/,'');
  if(v){const [lo,hi]=cc=='+352'&&n[0]=='6'?[9,9]:LEN[cc]||[6,13];
   if(!/^[\d\s().\/-]+$/.test(v))m='Please use digits only. Choose the country code on the left.';
   else if(n.length<lo)m='This number is too short for '+cc+'. Please check it.';
   else if(n.length>hi)m='This number is too long for '+cc+'. Please check it.'}
  p.setCustomValidity(m)};
 // a pasted or autofilled number such as +33 6 12… picks the country by itself
 const split=()=>{const v=p.value.trim().replace(/^00/,'+');if(v[0]!='+')return;const c='+'+v.replace(/\D/g,''),o=[...s.options].filter(x=>c.startsWith(x.value)).sort((a,b)=>b.value.length-a.value.length)[0];
  if(!o||c.length-o.value.length<6)return;let k=o.value.length-1,i=1;while(k&&i<v.length){if(/\d/.test(v[i]))k--;i++}s.value=o.value;p.value=v.slice(i).replace(/^[\s().\/-]+/,'');sync()};
 s.onchange=()=>{sync();check();if(window.bdErr)bdErr(p)};p.addEventListener('input',()=>{check()});p.addEventListener('change',()=>{split();check()});
 p.form.addEventListener('reset',()=>setTimeout(()=>{sync();check()}));sync();check()})();
const TH=(()=>{try{return JSON.parse(document.getElementById('thumbs').textContent)}catch(e){return{t:{},p:{}}}})();
const thumb=k=>{const v=TH.t[k],s=document.createElement('span');s.className='oth';s.setAttribute('aria-hidden','true');if(!v)return s;if(v.startsWith('pk')){s.classList.add(v);s.innerHTML='<svg viewBox="0 0 24 24">'+TH.p[v]+'</svg>'}else{const i=new Image();i.src=v;i.alt='';i.loading='lazy';s.append(i)}return s};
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
