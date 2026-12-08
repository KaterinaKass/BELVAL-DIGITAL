// Call time picker: the visitor taps a day, then a time; the choice goes into the form as "slot".
// Days: the next 10 working days (Mon–Fri), from tomorrow. Times are Luxembourg time.
(()=>{
const TIMES=['10:00','11:00','12:00','14:00','15:00','16:00','17:00'];
const fmt=(d,o)=>d.toLocaleDateString('en-GB',o);
const days=[];for(const d=new Date();days.length<10;){d.setDate(d.getDate()+1);const w=d.getDay();if(w&&w<6)days.push(new Date(d))}
document.querySelectorAll('[data-slots]').forEach(box=>{
 const dl=box.querySelector('.sdays'),tl=box.querySelector('.stimes'),inp=box.querySelector('input[name=slot]'),note=box.querySelector('.snote'),base=note.textContent;
 let day=null,time=null;
 const btn=(cls,html,label)=>{const b=document.createElement('button');b.type='button';b.className=cls;b.innerHTML=html;b.setAttribute('aria-pressed','false');b.setAttribute('aria-label',label);return b};
 const sync=()=>{dl.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',days[i]===day));tl.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',TIMES[i]===time));tl.hidden=!day;
  inp.value=day&&time?fmt(day,{weekday:'long',day:'numeric',month:'long',year:'numeric'})+', '+time+' (Luxembourg time)':'';
  note.textContent=inp.value?'Your call: '+fmt(day,{weekday:'short',day:'numeric',month:'short'})+', '+time+'. We confirm by email with a video call link.':base};
 days.forEach(d=>{const b=btn('sday','<small>'+fmt(d,{weekday:'short'})+'</small><b>'+d.getDate()+'</b><small>'+fmt(d,{month:'short'})+'</small>',fmt(d,{weekday:'long',day:'numeric',month:'long'}));b.onclick=()=>{day=day===d?null:d;if(!day)time=null;sync()};dl.append(b)});
 TIMES.forEach(t=>{const b=btn('stime',t,t);b.onclick=()=>{time=time===t?null:t;sync()};tl.append(b)});
 box.closest('form').addEventListener('reset',()=>{day=time=null;sync()});
 sync();
});
})();
