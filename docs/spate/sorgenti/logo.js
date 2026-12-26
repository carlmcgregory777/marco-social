// marchio SPATE: lettere a tratto costante, altezze libere. a = 0 (fiume basso) .. 1 (in piena)
const BASSO=[.62,.62,.62,.62,.62],PIENA=[.60,.70,.86,1.09,1.40];
function lettere(hs,o={}){const w=o.w||.292,g=o.g||.04,t=o.t||.108,H=o.H||1.40,i=t/2;let d='',x=0;
 hs.forEach((h,n)=>{const L=x+i,R=x+w-i,T=H-h+i,B=H-i,M=(T+B)/2,W=x+w,f=v=>v.toFixed(4);
  const p=[
   ()=>`M${f(R)} ${f(T+.105)}V${f(T)}H${f(L)}V${f(M)}H${f(R)}V${f(B)}H${f(L)}V${f(B-.105)}`,
   ()=>`M${f(L)} ${f(H)}V${f(T)}H${f(R)}V${f(T+(B-T)*.56)}H${f(L)}`,
   ()=>`M${f(L)} ${f(H)}V${f(T)}H${f(R)}V${f(H)}M${f(L)} ${f(T+(B-T)*.60)}H${f(R)}`,
   ()=>`M${f(x)} ${f(T)}H${f(W)}M${f(x+w/2)} ${f(T)}V${f(H)}`,
   ()=>`M${f(W)} ${f(T)}H${f(L)}V${f(B)}H${f(W)}M${f(L)} ${f(M)}H${f(W-.02)}`][n]();d+=p;x+=w+g});
 return{d,W:x-g,H,t}}
function svg(hs,col,st='',o){const l=lettere(hs,o);return`<svg viewBox="0 0 ${l.W} ${l.H}" style="display:block;${st}"><path d="${l.d}" fill="none" stroke="${col}" stroke-width="${l.t}" stroke-linejoin="round"/></svg>`}
if(typeof module!=='undefined')module.exports={lettere,svg,BASSO,PIENA}
