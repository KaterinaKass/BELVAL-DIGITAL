// Back to top: no fill, so nothing on the page is covered; the arrow turns dark over light areas and light over dark ones.
// Over a button, link or field it gets a dark fill (.ov), so the two never mix
(()=>{const b=document.querySelector('.totop');if(!b)return;let t=0;
const lum=c=>{const m=c.match(/[\d.]+/g);return !m||(m.length>3&&+m[3]<.5)?null:(m[0]*.299+m[1]*.587+m[2]*.114)/255};
const over=r=>{const x=r.left+r.width/2,y=r.top+r.height/2,d=r.width/2;for(let i=0;i<9;i++){const a=i*Math.PI/4,k=i<8?d:0,e=document.elementsFromPoint(x+Math.cos(a)*k,y+Math.sin(a)*k).find(e=>!b.contains(e));if(e&&e.closest('a,button,summary,input,select,textarea,label,[role=button]'))return true}return false};
const tone=()=>{t=0;const r=b.getBoundingClientRect();b.classList.toggle('ov',over(r));for(const e of document.elementsFromPoint(Math.min(innerWidth-1,r.left+r.width/2),r.top+r.height/2)){if(b.contains(e))continue;
 if(/^(IMG|VIDEO|CANVAS|IFRAME)$/.test(e.tagName))return set(0);const s=getComputedStyle(e),g=s.backgroundImage;if(g.includes('url('))return set(0);
 const l=(g.match(/rgba?\([^)]+\)/g)||[]).map(lum).filter(x=>x!==null),k=l.length?l.reduce((a,x)=>a+x,0)/l.length:lum(s.backgroundColor);if(k!==null)return set(k)}set(1)};
const set=k=>b.classList.toggle('dk',k>.6),ask=()=>{t=t||setTimeout(tone,90)};
addEventListener('scroll',ask,{passive:true,capture:true});addEventListener('click',()=>setTimeout(ask,450));b.addEventListener('transitionend',e=>{if(e.target===b&&/^(bottom|translate)$/.test(e.propertyName))ask()});addEventListener('resize',ask);tone()})();
