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
