{// goes inside the player's own script on the sizing page. Straight to the conversation, then hand over: the buttons are real
const wait=(f,ms=60)=>new Promise(r=>{const t=setInterval(()=>{const x=f();if(x){clearInterval(t);r(x)}},ms)}),X=OLD[ID]||{},Z=NEW[ID],tell=m=>parent.postMessage(m,'*');
// null is 'as the live app has it', which depends on the phone: the old crop was always 150px wider than the screen
const width=w=>w||(app.clientWidth+150)/app.clientWidth*(RAW.view.q||1);let at=null;
// Lesson 3: the live picture has two bands of the wall made taller. Take that out as the picture opens up. Everything under the bands moves up with the desk
const B=X.bands;let art=null;if(B){const i=new Image();i.onload=()=>{art=i;const c=document.createElement('canvas');c.id='wall';c.style.cssText='position:absolute;left:0;top:0;width:100%;height:100%';$('bg').after(c);$('bg').style.visibility='hidden';wall();fit(1)};i.src='a/'+RAW.bg}
const wall=()=>{if(!B)return;const W0=app.clientWidth,near=Math.max(0,Math.min(1,(RAW.view.w-1)*W0/150)),cut=Math.round((B.low+B.upw)*(1-near)),F=B.rows-cut;Object.assign(RAW.view,{ar:941/(F*B.ky),up:B.up/F,back:(B.back-cut)/F});
 $('desk').firstChild.style.cssText=`position:absolute;height:${B.rows/F*100}%;transform:translateY(${-cut/B.rows*100}%)`;$('sky').style.transform=`translateY(${-cut/F*100}%)`;
 if(!art)return;const c=$('wall'),g=c.getContext('2d');c.width=941;c.height=F;g.imageSmoothingQuality='high';g.drawImage(art,0,0,941,B.up,0,0,941,B.up);
 for(const[x,w,l]of[[0,B.split,B.L],[B.split,941-B.split,B.R]]){let s=B.up,d=B.up,left=cut;for(const[a,b,m]of l){const h=b-a+m,less=m?left<cut?left:Math.round(cut*m/(B.low+B.upw)):0,to=h-less;left-=less;g.drawImage(art,x,s,w,h,x,d,w,to);s+=h;d+=to}}
 g.drawImage(art,0,B.desk,941,B.rows-B.desk,0,B.desk-cut,941,B.rows-B.desk)};
// planes keep coming, so you can see they stay behind the window frames
const base={};let n=0,later=0;const plane=()=>{const k=['land','climb'][n++%2];if(SKY&&SKY[k]&&!document.hidden){$('sky').innerHTML='';jet(SKY[k])}},planes=ms=>{clearTimeout(later);if(ID<'04'||Z&&Z.hall)later=setTimeout(()=>{plane();planes(12500)},ms)};
const set=()=>{if(!at)return;if(Z){RAW.view.w=at.w||RAW.view.w;if(CAST)for(const k in at.ps||{}){const s=(base[k]??=RAW.people[k].s||1)*at.ps[k];RAW.people[k].s=s;CAST[k].style.setProperty('--s',s);if(k==man)WHO.s=s}else if(at.ps)window.__ps=at.ps;else RAW.view.s=at.s;return}RAW.view.s=at.s;RAW.view.w=width(at.w);if('shut'in at)RAW.view.shut={w:width(at.shut)};for(const p in at.places||{})RAW.spots[p].view.w=width(at.places[p]);wall()};
const still2=()=>{const s=document.createElement('style');s.textContent='#pan,#desk,.li,#bub{transition:none!important}';document.head.append(s);set();fit(1);requestAnimationFrame(()=>requestAnimationFrame(()=>s.remove()))};
at={s:1,w:RAW.view.w||null};set();
// Lessons 13 to 24: straight to one moment of the conversation. 'left' picks whichever version has him pointing left
const TURNS=RAW.turns,sub=async m=>{const[from,said,table]=Z.modes[m]||Object.values(Z.modes)[0],i=TURNS.findIndex(t=>t.id==from),t=TURNS[i],v={...said};for(const k in v)if(v[k]=='left')v[k]=Object.keys(t.v).find(x=>t.v[x].point=='left'&&!t.v[x].later);
 Object.assign(S,v);RAW.turns=[table?{...t,table}:t,...TURNS.slice(i+1)];window.__fast=14;start(RAW.parts.length-1);(await wait(()=>!$('li').classList.contains('walk')&&document.querySelector('#me .go'),30)).click();
 await wait(()=>!document.querySelector('#me .go')||/said/.test(document.querySelector('#me .go').textContent),30);await wait(()=>(CAST?sat.length&&!MAN.classList.contains('walk'):!$('li').classList.contains('off')&&!$('li').classList.contains('walk'))&&document.querySelector('#me button,#map button'),30);window.__fast=1;still2();tell({ready:ID,mode:m});planes(1500)};
if(Z){if(Z.clock){const s=document.createElement('style');s.textContent=`#ck{top:${Z.clock}%!important}`;document.head.append(s)}
 // the word on the cinema's board: the player can't do this yet
 if(Z.sign){const[t,x,y,w,h]=Z.sign,e=document.createElement('div');e.textContent=t;e.lang='zh';e.style.cssText=`position:absolute;left:${x}%;top:${y}%;width:${w}%;height:${h}%;display:flex;align-items:center;justify-content:center;color:#f0cf8c;font-family:SignKai,serif;line-height:1;white-space:nowrap;text-shadow:0 0 12px rgba(255,190,90,.55);container-type:size`;e.innerHTML=`<span style="font-size:74cqh">${t}</span>`;const f=document.createElement('style');f.textContent="@font-face{font-family:SignKai;src:url(fonts/lxgw-wenkai.woff2) format('woff2')}";document.head.append(f);$('pan').append(e)}
 sub(new URLSearchParams(location.search).get('m'));let w='';setInterval(()=>{const k=CAST?man:person;if(k&&k!=w&&window.__fast==1)tell({now:ID,who:w=k});else if(window.__fast!=1)w=''},250)}
else (async()=>{const l=document.querySelectorAll('#list button');(l[l.length-1]||document.querySelector('#go .go')).click();(await wait(()=>document.querySelector('#me .go'))).click();
 await wait(()=>!$('li').classList.contains('off')&&!$('li').classList.contains('walk')&&document.querySelector('#me button'));window.__fast=1;fit(1);tell({ready:ID});planes(1500);
 const seen=()=>tell({now:ID,place,open:!app.classList.contains('shut')});new MutationObserver(seen).observe(app,{attributeFilter:['class']});new MutationObserver(seen).observe($('bg'),{attributeFilter:['src']});seen()})();
addEventListener('message',e=>{const d=e.data;if(!d)return;if(d.view){at=d.view;still2();if($('sky').innerHTML){$('sky').innerHTML='';planes(500)}}if(d.mode)sub(d.mode);if(d.place&&d.place!=place){show(d.place);still2()}if('open'in d)door(!d.open)});
addEventListener('resize',still2)}
