// Sends a form request by email through Web3Forms. The recipient address is not in the site:
// Web3Forms knows it from the access key. Without a key, returns false and the caller falls back to mailto.
window.bdSend=(form,subject,text,d)=>{
 const key=document.currentScript?.dataset.key||window.bdSendKey;
 if(!key)return false;
 const btn=form.querySelector('button.btn,button:not([type])'),label=btn&&btn.innerHTML;
 let st=form.querySelector('.fstat');if(!st){st=document.createElement('p');st.className='fstat';st.setAttribute('role','status');(btn?btn.after(st):form.append(st))}
 if(btn){btn.disabled=true;btn.textContent='Sending…'}st.textContent='';st.classList.remove('err');
 fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
  body:JSON.stringify({access_key:key,subject,from_name:'Belval Digital website',name:d.get('name'),email:d.get('email'),replyto:d.get('email'),message:text,botcheck:d.get('botcheck')?true:''})})
 .then(r=>r.json()).then(j=>{if(!j.success)throw 0;form.reset();st.textContent='Thank you! Your request is sent. We reply within 48 hours.'})
 .catch(()=>{st.classList.add('err');st.textContent='Sorry, it did not send. Please try again in a minute.'})
 .finally(()=>{if(btn){btn.disabled=false;btn.innerHTML=label}});
 return true;
};
window.bdSendKey=document.currentScript?.dataset.key||'';
