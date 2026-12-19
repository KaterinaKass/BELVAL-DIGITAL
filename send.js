// Sends a form request by email through Formspree. The recipient address is not in the site:
// Formspree knows it from the form id (the last part of https://formspree.io/f/…). Without an id, returns false and the caller falls back to mailto.
window.bdSend=(form,subject,text,d)=>{
 const key=document.currentScript?.dataset.key||window.bdSendKey;
 if(!key)return false;
 const btn=form.querySelector('button.btn,button:not([type])'),label=btn&&btn.innerHTML;
 let st=form.querySelector('.fstat');if(!st){st=document.createElement('p');st.className='fstat';st.setAttribute('role','status');(btn?btn.after(st):form.append(st))}
 if(btn){btn.disabled=true;btn.textContent='Sending…'}st.textContent='';st.classList.remove('err');
 fetch('https://formspree.io/f/'+key,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
  body:JSON.stringify({_subject:subject,name:d.get('name'),email:d.get('email'),message:text,_gotcha:d.get('botcheck')?'bot':''})})
 .then(r=>r.json()).then(j=>{if(!j.ok)throw 0;form.reset();st.textContent='Thank you! Your request is sent. We reply within 48 hours.'})
 .catch(()=>{st.classList.add('err');st.textContent='Sorry, it did not send. Please try again in a minute.'})
 .finally(()=>{if(btn){btn.disabled=false;btn.innerHTML=label}});
 return true;
};
window.bdSendKey=document.currentScript?.dataset.key||'';

// Field checks with a short note under the field, on both forms. Phone rules are below.
window.bdErr=(el,force)=>{const bad=!el.validity.valid&&(force||el.value.trim()!==''),box=el.closest('.phone')||el,id='err-'+(el.form.id||'f')+'-'+el.name;let n=document.getElementById(id);
 if(!bad){if(n)n.remove();el.removeAttribute('aria-invalid');el.name=='phone'?el.setAttribute('aria-describedby','phn'):el.removeAttribute('aria-describedby');return}
 if(!n){n=document.createElement('span');n.className='ferr';n.id=id;n.setAttribute('role','alert');box.after(n)}
 n.textContent=el.validity.valueMissing?(el.name=='email'?'Please enter your email.':'Please enter your name.'):el.validationMessage;
 el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',el.name=='phone'?id+' phn':id)};
document.querySelectorAll('#f,#of').forEach(form=>{const em=form.elements.email;
 const mail=()=>{const v=em.value.trim(),at=v.indexOf('@'),dom=v.slice(at+1);em.setCustomValidity(!v?'':at<0?'The @ is missing. Example: marie@company.lu':!at?'The part before the @ is missing. Example: marie@company.lu':!dom.includes('.')?'The dot after the @ is missing. Example: marie@company.lu':
  /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[^\s@.]{2,}$/.test(v)?'':'Please check the email. Example: marie@company.lu')};
 const on=e=>{if(e.target==em)mail();if(e.target.hasAttribute('aria-invalid'))bdErr(e.target,e.target.required)};
 form.addEventListener('input',on);form.addEventListener('change',on);
 form.addEventListener('focusout',e=>{if(e.target.matches('input[name]:not(.hp)'))bdErr(e.target)});
 let first=null;form.addEventListener('invalid',e=>{e.preventDefault();bdErr(e.target,true);if(!first){first=e.target;setTimeout(()=>{first.focus({preventScroll:true});first.scrollIntoView({block:'center',behavior:'smooth'});first=null})}},true);
 form.addEventListener('reset',()=>setTimeout(()=>{mail();form.querySelectorAll('[aria-invalid]').forEach(x=>bdErr(x))}));
 addEventListener('pageshow',mail);mail()});

// Phone: country code list (Luxembourg first) plus the local number, checked only when filled in
const phoneFull=(cc,v)=>{v=v.trim();if(cc!='+39'&&cc!='+352')v=v.replace(/^0+/,'');return cc+' '+v};
(()=>{const p=document.getElementById('ph');if(!p)return;const s=p.form.elements.cc,show=p.form.querySelector('.pshow');
 const sync=()=>{show.textContent=s.selectedOptions[0].dataset.f+'\u2002'+s.value;p.placeholder=s.value=='+352'?'621 000 000':'Your number'};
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
