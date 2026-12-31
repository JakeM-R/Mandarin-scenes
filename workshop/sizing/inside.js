{// goes inside the player's own script on the sizing page. Straight to the conversation, then hand over: the buttons are real
const wait=(f,ms=60)=>new Promise(r=>{const t=setInterval(()=>{const x=f();if(x){clearInterval(t);r(x)}},ms)}),X=OLD[ID]||{},tell=m=>parent.postMessage(m,'*');
// null is 'as the live app has it', which depends on the phone: the old crop was always 150px wider than the screen
const width=w=>w||(app.clientWidth+150)/app.clientWidth*(RAW.view.q||1);let at=null;
// the dark the live app has below Wang Lan's waist, there at the old crop and gone at the whole picture
if(X.dark){const d=(p,f,b)=>{const i=el(`<img src="a/${f}" alt="" style="position:absolute;left:0;top:0;width:100%;height:100%;opacity:var(--near)">`);p.insertBefore(i,b)};d($('pan'),X.dark[0],$('taxi'));d($('desk'),X.dark[1],$('tray'))}
// Lesson 3: the live picture has two bands of the wall made taller. Take that out as the picture opens up. Everything under the bands moves up with the desk
const B=X.bands;let art=null;if(B){const i=new Image();i.onload=()=>{art=i;const c=document.createElement('canvas');c.id='wall';c.style.cssText='position:absolute;left:0;top:0;width:100%;height:100%';$('bg').after(c);$('bg').style.visibility='hidden';wall();fit(1)};i.src='a/'+RAW.bg}
const wall=()=>{if(!B)return;const W0=app.clientWidth,near=Math.max(0,Math.min(1,(RAW.view.w-1)*W0/150)),cut=Math.round((B.low+B.upw)*(1-near)),F=B.rows-cut;Object.assign(RAW.view,{ar:941/(F*B.ky),up:B.up/F,back:(B.back-cut)/F});
 $('desk').firstChild.style.cssText=`position:absolute;height:${B.rows/F*100}%;transform:translateY(${-cut/B.rows*100}%)`;$('sky').style.transform=`translateY(${-cut/F*100}%)`;
 if(!art)return;const c=$('wall'),g=c.getContext('2d');c.width=941;c.height=F;g.imageSmoothingQuality='high';g.drawImage(art,0,0,941,B.up,0,0,941,B.up);
 for(const[x,w,l]of[[0,B.split,B.L],[B.split,941-B.split,B.R]]){let s=B.up,d=B.up,left=cut;for(const[a,b,m]of l){const h=b-a+m,less=m?left<cut?left:Math.round(cut*m/(B.low+B.upw)):0,to=h-less;left-=less;g.drawImage(art,x,s,w,h,x,d,w,to);s+=h;d+=to}}
 g.drawImage(art,0,B.desk,941,B.rows-B.desk,0,B.desk-cut,941,B.rows-B.desk)};
// planes keep coming, so you can see they stay behind the window frames
let n=0,later=0;const plane=()=>{const k=['land','climb'][n++%2];if(SKY&&SKY[k]&&!document.hidden){$('sky').innerHTML='';jet(SKY[k])}},planes=ms=>{clearTimeout(later);if(ID<'04')later=setTimeout(()=>{plane();planes(12500)},ms)};
const set=()=>{if(!at)return;RAW.view.s=at.s;RAW.view.w=width(at.w);for(const p in at.places||{})RAW.spots[p].view.w=width(at.places[p]);wall()};
const still2=()=>{const s=document.createElement('style');s.textContent='#pan,#desk,.li,#bub{transition:none!important}';document.head.append(s);set();fit(1);requestAnimationFrame(()=>requestAnimationFrame(()=>s.remove()))};
at={s:1,w:RAW.view.w||null};set();
(async()=>{const l=document.querySelectorAll('#list button');(l[l.length-1]||document.querySelector('#go .go')).click();(await wait(()=>document.querySelector('#me .go'))).click();
 await wait(()=>!$('li').classList.contains('off')&&!$('li').classList.contains('walk')&&document.querySelector('#me button'));window.__fast=1;fit(1);tell({ready:ID});planes(1500);
 const seen=()=>tell({now:ID,place,open:!app.classList.contains('shut')});new MutationObserver(seen).observe(app,{attributeFilter:['class']});new MutationObserver(seen).observe($('bg'),{attributeFilter:['src']});seen()})();
addEventListener('message',e=>{const d=e.data;if(!d)return;if(d.view){at=d.view;still2();if($('sky').innerHTML){$('sky').innerHTML='';planes(500)}}if(d.place&&d.place!=place){show(d.place);still2()}if('open'in d)app.classList.toggle('shut',!d.open)});
addEventListener('resize',still2)}
