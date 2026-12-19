// Back to top: no fill, so nothing on the page is covered; the arrow turns dark over light areas and light over dark ones
(()=>{const b=document.querySelector('.totop');if(!b)return;let t=0;
const lum=c=>{const m=c.match(/[\d.]+/g);return !m||(m.length>3&&+m[3]<.5)?null:(m[0]*.299+m[1]*.587+m[2]*.114)/255};
const tone=()=>{t=0;const r=b.getBoundingClientRect();for(const e of document.elementsFromPoint(Math.min(innerWidth-1,r.left+r.width/2),r.top+r.height/2)){if(b.contains(e))continue;
 if(/^(IMG|VIDEO|CANVAS|IFRAME)$/.test(e.tagName))return set(0);const s=getComputedStyle(e),g=s.backgroundImage;if(g.includes('url('))return set(0);
 const l=(g.match(/rgba?\([^)]+\)/g)||[]).map(lum).filter(x=>x!==null),k=l.length?l.reduce((a,x)=>a+x,0)/l.length:lum(s.backgroundColor);if(k!==null)return set(k)}set(1)};
const set=k=>b.classList.toggle('dk',k>.6),ask=()=>{t=t||setTimeout(tone,90)};
addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);tone()})();
