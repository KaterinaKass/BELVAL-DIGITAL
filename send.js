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

// Field checks with a short note under the field, on both forms. Phone rules are in order.js.
window.bdErr=(el,force)=>{const bad=!el.validity.valid&&(force||el.value.trim()!==''),box=el.closest('.phone')||el,id='err-'+(el.form.id||'f')+'-'+el.name;let n=document.getElementById(id);
 if(!bad){if(n)n.remove();el.removeAttribute('aria-invalid');el.removeAttribute('aria-describedby');return}
 if(!n){n=document.createElement('span');n.className='ferr';n.id=id;n.setAttribute('role','alert');box.after(n)}
 n.textContent=el.validity.valueMissing?(el.name=='email'?'Please enter your email.':'Please enter your name.'):el.validationMessage;
 el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',id)};
document.querySelectorAll('#f,#of').forEach(form=>{const em=form.elements.email;
 const mail=()=>{const v=em.value.trim(),at=v.indexOf('@'),dom=v.slice(at+1);em.setCustomValidity(!v?'':at<0?'The @ is missing. Example: marie@company.lu':!at?'The part before the @ is missing. Example: marie@company.lu':!dom.includes('.')?'The dot after the @ is missing. Example: marie@company.lu':
  /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[^\s@.]{2,}$/.test(v)?'':'Please check the email. Example: marie@company.lu')};
 const on=e=>{if(e.target==em)mail();if(e.target.hasAttribute('aria-invalid'))bdErr(e.target,e.target.required)};
 form.addEventListener('input',on);form.addEventListener('change',on);
 form.addEventListener('focusout',e=>{if(e.target.matches('input[name]:not(.hp)'))bdErr(e.target)});
 let first=null;form.addEventListener('invalid',e=>{e.preventDefault();bdErr(e.target,true);if(!first){first=e.target;setTimeout(()=>{first.focus({preventScroll:true});first.scrollIntoView({block:'center',behavior:'smooth'});first=null})}},true);
 form.addEventListener('reset',()=>setTimeout(()=>{mail();form.querySelectorAll('[aria-invalid]').forEach(x=>bdErr(x))}));
 addEventListener('pageshow',mail);mail()});
