// What moves in the background of Lessons 4 to 12. One canvas inside #pan, over the painted place and under the person and the counter.
// Everything is in the picture's own pixels (780 across). LIFE.start(canvas, '07', base) draws it; build.py puts ART in from art.json.
// Quiet things (q) go on the whole time. The rest play once, between parts: LIFE.play('shoppers').
window.LIFE=(()=>{
const ART=/*ART*/{},INK='#20202f',TAU=Math.PI*2,sin=Math.sin,cos=Math.cos,abs=Math.abs,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),ez=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mix=(a,b,k)=>a+(b-a)*k;
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647,mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
let x,P={},NIGHT='#11131f',sheet,puffs;
// ---------- drawing with the brush x
const poly=(p,close=1)=>{x.beginPath();p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));if(close)x.closePath()};
const only=(p,f)=>{x.save();poly(p);x.clip();f();x.restore()};
const at=(X,Y,s,f,flip)=>{x.save();x.translate(X,Y);x.scale(flip?-s:s,s);f();x.restore()};
const limb=(a,b,c,w0,w1,w2)=>{// a tapered arm or leg: hip, knee, ankle
  const side=(p,q,w,s)=>{const d=Math.hypot(q[0]-p[0],q[1]-p[1])||1;return[(p[1]-q[1])/d*w*s,(q[0]-p[0])/d*w*s]},A=side(a,b,w0,1),B=side(a,b,w1,1),C=side(b,c,w2,1);
  poly([[a[0]+A[0],a[1]+A[1]],[b[0]+B[0],b[1]+B[1]],[c[0]+C[0],c[1]+C[1]],[c[0]-C[0],c[1]-C[1]],[b[0]-B[0],b[1]-B[1]],[a[0]-A[0],a[1]-A[1]]]);x.fill();x.beginPath();x.arc(b[0],b[1],w1,0,TAU);x.fill()};
const bend=(a,c,l1,l2,s)=>{const dx=c[0]-a[0],dy=c[1]-a[1],d=Math.min(Math.hypot(dx,dy),l1+l2-.001),k=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-k*k));return[a[0]+(dx*k-s*dy*h)/d,a[1]+(dy*k+s*dx*h)/d]};
const glow=(X,Y,r,c,a)=>{const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,`rgba(${c},${a})`);g.addColorStop(.45,`rgba(${c},${a*.34})`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r)};
const piece=(k,X=0,Y=0)=>{const[a,b,w,h,u,v]=A[k];x.drawImage(sheet,u,v,w,h,a+X,b+Y,w,h)};let A={};
const swing=(k,px,py,deg)=>{x.save();x.translate(px,py);x.rotate(deg*Math.PI/180);x.translate(-px,-py);piece(k);x.restore()};
// Lesson 1's travellers. One picture is 2 metres high; m is a metre at their feet
const walk=(kind,t,X,feet,m,flip)=>{const i=P[kind];if(!i)return;const z=2*m,f=Math.floor(t/1.12*12)%12;x.save();x.translate(X,feet-z);if(flip){x.translate(z/2,0);x.scale(-1,1);x.translate(-z/2,0)}x.drawImage(i,f*460,0,460,460,0,0,z,z);x.restore()};
const shade=(X,feet,w)=>{x.save();x.translate(X,feet);x.scale(1,.16);glow(0,0,w,'20,20,40',.42);x.restore()};
// ---------- steam: soft puffs that rise, spread and thin out
const steam=(t,X,Y,o)=>{const n=o.n||7,T=o.T||4.6;for(let i=0;i<n;i++){const u=((t+i*T/n)%T)/T,k=i*2.4,r=mix(o.r0||9,o.r1||34,u),a=(o.a||.3)*ez(0,.18,u)*(1-ez(.45,1,u));x.globalAlpha=a;const px=X+(o.dx||0)*u+sin(u*5+k)*mix(2,o.wob||9,u)+(((i*7)%5)-2)*(o.spread||3),py=Y-(o.up||120)*u;x.drawImage(puffs[i%3],px-r*1.25,py-r*1.25,r*2.5,r*2.5)}x.globalAlpha=1};
const mkPuffs=()=>[3,17,29].map(s=>{const c=mk(96,96),g=c.getContext('2d'),r=rnd(s);for(let i=0;i<9;i++){const X=48+(r()-.5)*36,Y=48+(r()-.5)*36,R=14+r()*16,q=g.createRadialGradient(X,Y,0,X,Y,R);q.addColorStop(0,'rgba(255,246,232,.42)');q.addColorStop(1,'rgba(255,246,232,0)');g.fillStyle=q;g.fillRect(0,0,96,96)}return c});
// ---------- a person from behind, under an umbrella. 1.7 high, feet at 0
const umbrella=(p)=>{const b=abs(sin(p))*.025;x.fillStyle=NIGHT;
  for(const s of[1,-1]){const l=Math.max(0,sin(p+(s>0?0:Math.PI)));limb([s*.075,-.78-b],[s*.085,-.42-l*.06],[s*.075,-.07-l*.15],.085,.055,.04);x.beginPath();x.ellipse(s*.08,-.035-l*.17,.05,.045+l*.03,0,0,TAU);x.fill()}
  x.save();x.translate(0,-b);x.rotate(sin(p)*.018);
  x.beginPath();x.moveTo(-.13,-1.36);x.bezierCurveTo(-.24,-1.34,-.245,-1.1,-.2,-.9);x.lineTo(-.235,-.56);x.quadraticCurveTo(0,-.5,.235,-.56);x.lineTo(.2,-.9);x.bezierCurveTo(.245,-1.1,.24,-1.34,.13,-1.36);x.closePath();x.fill();
  limb([-.2,-1.25],[-.255,-1],[-.235,-.76],.055,.045,.035);limb([.2,-1.27],[.27,-1.07],[.13,-1.18],.055,.045,.035);
  x.beginPath();x.ellipse(0,-1.47,.095,.12,0,0,TAU);x.fill();x.fillRect(-.05,-1.4,.1,.08);
  x.lineWidth=.022;x.strokeStyle=NIGHT;x.beginPath();x.moveTo(.1,-1.1);x.lineTo(.05,-1.86);x.stroke();
  x.translate(.05,-1.5);x.rotate(.05);x.beginPath();x.moveTo(-.54,.02);x.bezierCurveTo(-.5,-.24,-.24,-.36,0,-.36);x.bezierCurveTo(.24,-.36,.5,-.24,.54,.02);for(const q of[.54,.18,-.18])x.quadraticCurveTo(q-.18,-.055,q-.36,.02);x.closePath();x.fill();x.beginPath();x.moveTo(-.012,-.35);x.lineTo(0,-.43);x.lineTo(.012,-.35);x.fill();
  // the ribs, just caught by the street light
  x.strokeStyle='rgba(255,196,130,.2)';x.lineWidth=.012;for(const q of[-.18,.18]){x.beginPath();x.moveTo(0,-.35);x.quadraticCurveTo(q*1.15,-.25,q,.005);x.stroke()}x.restore()};
// ---------- someone on a bicycle, going right. Metres, tyres at 0
const cyclist=(p,roll)=>{x.strokeStyle=x.fillStyle=INK;x.lineCap='round';x.lineJoin='round';const R=.33,B=[-.03,-.29],H=[.42,-.93],S=[-.17,-.93];
  for(const w of[-.53,.53]){x.lineWidth=.042;x.beginPath();x.arc(w,-R-.02,R,0,TAU);x.stroke();x.lineWidth=.008;for(let i=0;i<7;i++){const a=roll+i*TAU/7;x.beginPath();x.moveTo(w,-R-.02);x.lineTo(w+cos(a)*R,-R-.02+sin(a)*R);x.stroke()}
    x.lineWidth=.022;x.beginPath();x.arc(w,-R-.02,R+.045,w<0?3.2:3.6,w<0?5.9:5.2);x.stroke()}
  x.lineWidth=.036;for(const l of[[[-.53,-R-.02],B,[.39,-.72]],[[-.53,-R-.02],[-.14,-.76],[.37,-.8]],[[.53,-R-.02],[.4,-.78],H,[.33,-1.0],[.2,-.99]],[B,S]]){poly(l,0);x.stroke()}
  x.beginPath();x.ellipse(-.18,-.95,.14,.035,-.08,0,TAU);x.fill();x.lineWidth=.02;poly([[-.78,-.71],[-.3,-.71],[-.53,-.36]],0);x.stroke();x.beginPath();x.roundRect(-.77,-.89,.36,.18,.03);x.fill();x.beginPath();x.arc(...B,.085,0,TAU);x.fill();
  const hip=[-.17,-1.03],ft=a=>[B[0]+cos(a)*.17,B[1]+sin(a)*.17];
  for(const a of[p+Math.PI,p]){const f=ft(a),an=[f[0]-.05,f[1]-.09],k=bend(hip,an,.43,.42,-1);limb(hip,k,an,.092,.066,.042);x.lineWidth=.02;x.beginPath();x.moveTo(...B);x.lineTo(...f);x.stroke();x.beginPath();x.ellipse(f[0]+.03,f[1]-.045,.115,.038,.12+sin(a)*.12,0,TAU);x.fill()}
  // leaning a little into the bars
  x.beginPath();x.moveTo(-.29,-1.0);x.bezierCurveTo(-.33,-1.2,-.17,-1.46,.0,-1.56);x.bezierCurveTo(.1,-1.6,.17,-1.53,.145,-1.42);x.bezierCurveTo(.12,-1.26,.03,-1.12,-.03,-.97);x.closePath();x.fill();
  limb([.07,-1.47],[.2,-1.23],[.245,-1.01],.066,.052,.038);x.beginPath();x.arc(.245,-1,.036,0,TAU);x.fill();
  poly([[.02,-1.55],[.11,-1.55],[.14,-1.66],[.06,-1.68]]);x.fill();x.beginPath();x.ellipse(.125,-1.74,.092,.112,.12,0,TAU);x.fill();poly([[.2,-1.745],[.242,-1.715],[.2,-1.69]]);x.fill();
  x.beginPath();x.ellipse(.112,-1.785,.108,.085,.1,Math.PI,TAU);x.fill();poly([[.19,-1.8],[.29,-1.775],[.2,-1.765]]);x.fill()};
// ---------- a waiter going left with a tray at his shoulder. Metres, feet at 0
const waiter=(p)=>{x.fillStyle=INK;const b=abs(sin(p))*.022;for(const s of[Math.PI,0]){const a=sin(p+s),f=[-.29*a,-.07-Math.max(0,cos(p+s))*.09],k=bend([0,-.86-b],f,.42,.4,1);limb([0,-.86-b],k,f,.09,.062,.042);x.beginPath();x.ellipse(f[0]-.05,f[1]+.03,.11,.04,0,0,TAU);x.fill()}
  x.save();x.translate(0,-b);x.rotate(-.02);
  const w=sin(p)*.13;limb([.03,-1.36],[.07+w*.6,-1.12],[.02+w,-.9],.055,.045,.034);
  x.beginPath();x.moveTo(-.05,-1.47);x.bezierCurveTo(-.17,-1.44,-.17,-1.22,-.125,-1.08);x.lineTo(-.15,-.72);x.lineTo(.135,-.72);x.lineTo(.115,-1.08);x.bezierCurveTo(.17,-1.25,.15,-1.45,.05,-1.47);x.closePath();x.fill();
  poly([[-.045,-1.45],[.045,-1.45],[.035,-1.54],[-.05,-1.54]]);x.fill();x.beginPath();x.ellipse(-.01,-1.62,.09,.112,-.08,0,TAU);x.fill();poly([[-.09,-1.625],[-.13,-1.595],[-.088,-1.575]]);x.fill();x.beginPath();x.ellipse(.018,-1.665,.092,.08,.2,0,TAU);x.fill();
  // the arm goes up in front, the tray sits flat on the hand
  limb([-.04,-1.38],[-.235,-1.2],[-.3,-1.43],.055,.043,.032);x.beginPath();x.ellipse(-.31,-1.455,.055,.022,-.1,0,TAU);x.fill();
  x.beginPath();x.roundRect(-.58,-1.497,.56,.026,.013);x.fill();
  x.beginPath();x.ellipse(-.42,-1.57,.085,.072,0,0,TAU);x.fill();x.fillRect(-.47,-1.51,.1,.02);x.beginPath();x.arc(-.42,-1.652,.018,0,TAU);x.fill();poly([[-.49,-1.55],[-.555,-1.61],[-.535,-1.62],[-.48,-1.59]]);x.fill();x.lineWidth=.016;x.strokeStyle=INK;x.beginPath();x.arc(-.335,-1.572,.036,-1.4,1.5);x.stroke();
  for(const X of[-.245,-.14]){x.beginPath();x.moveTo(X-.045,-1.565);x.lineTo(X+.045,-1.565);x.lineTo(X+.028,-1.497);x.lineTo(X-.028,-1.497);x.fill()}x.restore()};
// ---------- a cat, going right. 1 is its height at the shoulder, paws at 0. st: standing still; crouch: ready to jump
const cat=(p,st,t,crouch=0)=>{x.fillStyle=x.strokeStyle=INK;x.lineCap='round';const y=crouch*.22+abs(sin(p))*.015*(1-st),sh=[.46,-.82+y],hp=[-.42,-.8+y+crouch*.03];
  const leg=(o,ph,s,far)=>{const a=sin(p+ph)*(1-st),l=Math.max(0,cos(p+ph))*(1-st),f=[o[0]+(s>0?.03:-.04)+a*.24+(far?.05:0)*st,-.04-l*.1],k=bend([o[0],o[1]+.18],f,.36,.34,s);limb([o[0],o[1]+.16],k,f,s>0?.1:.14,.058,.04);x.beginPath();x.ellipse(f[0]+.04,f[1]+.005,.07,.036,0,0,TAU);x.fill()};
  leg(sh,Math.PI,-1,1);leg(hp,Math.PI*1.5,1,1);leg(sh,0,-1);leg(hp,Math.PI/2,1);
  x.beginPath();x.moveTo(.6,-.93+y);x.bezierCurveTo(.4,-1.04+y,.15,-.94+y,-.05,-.96+y);x.bezierCurveTo(-.3,-1.0+y,-.62,-1.0+y,-.62,-.72+y);x.bezierCurveTo(-.6,-.5+y,-.4,-.5+y,-.25,-.54+y);x.bezierCurveTo(0,-.46+y,.3,-.48+y,.48,-.52+y);x.bezierCurveTo(.66,-.56+y,.7,-.8+y,.6,-.93+y);x.fill();
  const tl=sin(t*1.7)*.09;x.lineWidth=.092;x.beginPath();x.moveTo(-.56,-.86+y);x.bezierCurveTo(-.86,-.84+y,-.92,-1.1,-.94+tl*.4,-1.3);x.stroke();x.lineWidth=.078;x.beginPath();x.moveTo(-.94+tl*.4,-1.3);x.quadraticCurveTo(-.96+tl,-1.5,-.8+tl*1.4,-1.56);x.stroke();
  x.save();x.translate(.78,-1.05+y+sin(p*2)*.012*(1-st)+crouch*.05);x.rotate(crouch*.2);x.beginPath();x.moveTo(-.32,.24);x.quadraticCurveTo(-.24,-.02,-.12,-.1);x.lineTo(.08,.15);x.quadraticCurveTo(-.04,.28,-.12,.34);x.fill();
  x.beginPath();x.ellipse(0,0,.185,.165,0,0,TAU);x.fill();x.beginPath();x.ellipse(.13,.055,.095,.075,.1,0,TAU);x.fill();for(const e of[[-.13,-.08,-.155,-.3,.01,-.15],[.0,-.14,.045,-.315,.135,-.1]]){x.beginPath();x.moveTo(e[0],e[1]);x.lineTo(e[2],e[3]);x.lineTo(e[4],e[5]);x.fill()}x.restore()};
// ---------- a sparrow. 1 is beak to tail, facing left, feet at 0
const sparrow=(fold,flap,peck=0,turn=0)=>{x.fillStyle=x.strokeStyle=INK;x.save();x.rotate(-peck*.5);if(fold>.5){x.lineWidth=.028;for(const l of[-.02,.07]){x.beginPath();x.moveTo(l,-.13);x.lineTo(l-.015,0);x.stroke()}}
  x.beginPath();x.moveTo(-.2,-.44);x.bezierCurveTo(-.34,-.3,-.2,-.1,.04,-.1);x.bezierCurveTo(.2,-.1,.29,-.2,.33,-.24);x.lineTo(.66,-.19);x.lineTo(.67,-.265);x.lineTo(.33,-.36);x.bezierCurveTo(.2,-.5,-.02,-.55,-.2,-.44);x.fill();
  x.beginPath();x.arc(-.2+turn*.05,-.47,.137,0,TAU);x.fill();const s=turn>.5?-1:1;x.beginPath();x.moveTo(-.2+turn*.05-s*.11,-.515);x.lineTo(-.2+turn*.05-s*.235,-.455);x.lineTo(-.2+turn*.05-s*.11,-.425);x.fill();
  if(fold<=.5){const u=sin(flap);for(const k of[.8,1]){x.beginPath();x.moveTo(-.12,-.42);x.quadraticCurveTo(-.05,-.42-.42*u*k,.2,-.4-.72*u*k);x.quadraticCurveTo(.3,-.4-.4*u*k,.22,-.32);x.closePath();x.fill()}}x.restore()};
const gull=(X,Y,s,f)=>{const u=sin(f)*.5+.12;x.beginPath();x.moveTo(X-s,Y-u*s*.8);x.quadraticCurveTo(X-s*.45,Y-u*s*.95-s*.08,X,Y-s*.05);x.quadraticCurveTo(X+s*.45,Y-u*s*.95-s*.08,X+s,Y-u*s*.8);x.quadraticCurveTo(X+s*.42,Y-u*s*.6+s*.02,X+s*.1,Y+s*.13);x.lineTo(X,Y+s*.2);x.lineTo(X-s*.1,Y+s*.13);x.quadraticCurveTo(X-s*.42,Y-u*s*.6+s*.02,X-s,Y-u*s*.8);x.fill()};
// ---------- cloth on a rail: thin upright strips, each leaning by its own amount, so the breeze runs along it
const cloth=(k,top,f)=>{const[a,b,w,h,u,v]=A[k],W=7;for(let i=0;i<w;i+=W){const s=f(i/w),n=Math.min(W+1.5,w-i);x.save();x.transform(1,0,s,1,a+i-s*(top-b),b);x.drawImage(sheet,u+i,v,n,h,0,0,n,h);x.restore()}};
// ---------- rain
const drops=(()=>{const r=rnd(9),o=[];for(let i=0;i<120;i++)o.push([r(),r(),.55+r()*.45,r()]);return o})();
const RAIN={rank:[[548,0],[780,0],[780,1070],[655,870],[470,640],[398,640],[398,504],[455,505]]};
const rain=(t,a,place,H)=>{const go=()=>{x.lineCap='round';x.strokeStyle='#c4d3f2';const n=Math.round(120*a);for(let b=0;b<3;b++){x.beginPath();x.globalAlpha=[.13,.2,.27][b];x.lineWidth=[1,1.3,1.7][b];for(let i=b;i<n;i+=3){const[u,v,z]=drops[i],s=(900+b*330)*z,T=(H+80)/s,k=((t/T+v)%1),y=k*(H+80)-40,X=((u*900+floor(t/T+v)*313)%900)-20-y*.09,L=(17+b*9)*z;x.moveTo(X,y);x.lineTo(X-L*.09,y+L)}x.stroke()}
    // where it lands
    x.lineWidth=1;const g=place=='rank'?[660,960]:[700,1050];for(let i=0;i<26*a;i++){const[u,v,z,w]=drops[i+40],T=.75+w*.5,q=t/T+v,k=q%1,j=(i*37+floor(q)*61)%120,Y=mix(g[0],g[1],drops[j][1]),X=mix(place=='rank'?480:0,780,drops[j][0]),r=(Y-560)/85*k;x.globalAlpha=.3*(1-k);x.beginPath();x.ellipse(X,Y,r*2,r*.6,0,0,TAU);x.stroke()}x.globalAlpha=1};if(RAIN[place])only(RAIN[place],go);else go()};
const floor=Math.floor;
// ---------- a car's lights on wet road: s is a metre
const car=(X,Y,s,a)=>{x.save();x.globalAlpha=a;x.fillStyle='#141a30';x.beginPath();x.moveTo(X-.85*s,Y-.12*s);x.lineTo(X-.88*s,Y-.78*s);x.lineTo(X-.62*s,Y-.92*s);x.lineTo(X-.5*s,Y-1.42*s);x.quadraticCurveTo(X,Y-1.52*s,X+.5*s,Y-1.42*s);x.lineTo(X+.62*s,Y-.92*s);x.lineTo(X+.88*s,Y-.78*s);x.lineTo(X+.85*s,Y-.12*s);x.fill();x.fillStyle='rgba(120,140,190,.28)';x.beginPath();x.moveTo(X-.5*s,Y-.95*s);x.lineTo(X-.42*s,Y-1.36*s);x.lineTo(X+.42*s,Y-1.36*s);x.lineTo(X+.5*s,Y-.95*s);x.fill();
  x.globalCompositeOperation='lighter';for(const d of[-.62,.62]){const g=x.createLinearGradient(0,Y,0,Y+3.4*s);g.addColorStop(0,'rgba(255,214,150,.3)');g.addColorStop(1,'rgba(255,226,170,0)');x.fillStyle=g;x.fillRect(X+d*s-.17*s,Y,.34*s,3.4*s);glow(X+d*s,Y-.6*s,1.05*s,'255,220,160',.7);x.fillStyle='#fff3d6';x.beginPath();x.ellipse(X+d*s,Y-.6*s,.15*s,.11*s,0,0,TAU);x.fill()}x.restore()};
const flame=(X,Y,h,w,t,k,c,a)=>{const g=x.createLinearGradient(0,Y,0,Y-h);g.addColorStop(0,`rgba(${c},${a})`);g.addColorStop(.55,`rgba(${c},${a*.8})`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;const s=sin(t*17+k)*.16+sin(t*29+k*2)*.08;for(const q of[1,.8,.6]){x.globalAlpha=.42;x.beginPath();x.moveTo(X-w*q,Y);x.bezierCurveTo(X-w*1.35*q,Y-h*.42,X-w*.35*q+s*w,Y-h*.5,X+s*w*1.8,Y-h*(.8+.2*q));x.bezierCurveTo(X+w*.5*q+s*w,Y-h*.55,X+w*1.4*q,Y-h*.38,X+w*q,Y);x.closePath();x.fill()}x.globalAlpha=1};
// what's in front of the back room door, so someone can pass behind it
const ROOM=[[632,991],[697,991],[697,1180],[580,1180],[580,1137],[592,1115],[608,1080],[620,1040],[628,1012]];
const pot=()=>{x.save();x.globalCompositeOperation='destination-out';x.fillStyle='#000';x.beginPath();x.roundRect(645,1158,42,30,4);x.fill();for(const[X,Y,a,b]of[[650,1150,12,9],[666,1128,13,9],[653,1135,12,9],[682,1133,13,8],[676,1148,17,14],[645,1142,9,7],[690,1151,8,7],[662,1147,18,16]]){x.beginPath();x.ellipse(X,Y,a,b,0,0,TAU);x.fill()}x.restore()};

// ---------- the lessons. d: seconds. a: how much of it, 1 or less. S: seconds since the page opened. H: how far down the picture is drawn
const V={
'04':{H:1100,art:0,all:[
  {k:'rain',n:'Rain',q:1,at:['rank','right','wrong'],less:'Half as much rain',draw:(t,a,p)=>rain(t,a<1?.5:1,p,1100)},
  {k:'glass',n:'Headlights on the airport windows',d:3.6,at:['rank'],less:'Fainter',draw:(t,a)=>{const u=t/3.6,g=(k,w,s)=>{const X=mix(430,-140,Math.pow(k,1.9)),W=mix(16,120,cl(k))*w,q=x.createLinearGradient(X-W,0,X+W,0);q.addColorStop(0,'rgba(255,214,160,0)');q.addColorStop(.5,`rgba(255,214,160,${s*ez(0,.12,k)*(1-ez(.92,1,k))})`);q.addColorStop(1,'rgba(255,214,160,0)');x.fillStyle=q;x.fillRect(X-W,60,2*W,700)};
    x.save();x.globalCompositeOperation='lighter';for(const w of[[[98,80],[250,305],[250,680],[98,730]],[[0,20],[26,40],[26,745],[0,750]],[[284,322],[336,424],[336,588],[284,588]],[[356,440],[393,492],[393,588],[356,588]]])only(w,()=>{g(cl(u*1.12),1,.27*a);g(cl(u*1.12-.12),.6,.18*a)});
    // the same cars, far off on the flyover
    for(const[o,v]of[[0,1],[.3,1],[.55,-1]]){const k=cl(u*1.5-o),X=v>0?mix(690,408,k):mix(408,690,k),f=ez(0,.12,k)*(1-ez(.88,1,k));glow(X,586,9,v>0?'255,236,200':'255,110,84',.95*f*a);}x.restore()}},
  {k:'umbrella',n:'Someone with an umbrella',d:7,at:['right'],less:'Every other time',draw:t=>{const u=t/7,y=mix(878,704,Math.pow(u,.62)),h=(y-630)*.62,k=mix(300,394,Math.pow(u,.8));x.globalAlpha=ez(0,.05,u)*(1-ez(.93,1,u));shade(k,y,h*.42);at(k,y,h,()=>umbrella(t*7.4));x.globalAlpha=1}},
  {k:'car',n:'A car passing the wrong hotel',d:4.6,at:['wrong'],less:'Every other time',draw:t=>{const u=t/4.6,z=Math.pow(u,2.4),X=mix(284,-70,z),Y=mix(643,712,z);only([[0,560],[300,560],[300,800],[160,800],[158,765],[152,738],[130,730],[105,722],[62,676],[44,668],[0,666]],()=>car(X,Y,mix(2.2,33,z),ez(0,.1,u)))}}]},
'05':{H:1185,art:1,all:[
  {k:'guest',n:'A guest passes the back room',d:4.4,less:'Every other time',draw:t=>{const m=126,X=mix(540,735,t/4.4);only(ROOM,()=>{walk('case',t,X-m*.95,1240,m);pot()})}},
  {k:'curtain',n:'The curtain stirs',q:1,less:'Half as far',over:1,draw:(t,a)=>{const[X,Y,w,h,u,v]=A.curtain;for(let i=0;i<h;i+=2){const k=i/h,e=a*6.5*Math.pow(sin(Math.PI*cl(k*1.02)),1.5)*(.5+.5*sin(t*1.05-k*1.6))*(.75+.25*sin(t*.37));x.drawImage(sheet,u,v+i,w,Math.min(2,h-i),X,Y+i,w*(1+e/w*1.35),Math.min(2,h-i))}}},
  {k:'clock',n:'The clock ticks',q:1,less:'Fainter',draw:(t,a)=>{const s=floor(t),f=t-s,o=f<.12?sin(f/.12*Math.PI)*1.6*(f<.06?-1:.4):0;x.save();x.translate(486,888.5);x.rotate((s*6+o+100)*Math.PI/180);x.strokeStyle='#8a4236';x.globalAlpha=.9*a;x.lineWidth=1.3;x.lineCap='round';x.beginPath();x.moveTo(0,6);x.lineTo(0,-22);x.stroke();x.restore()}}]},
'06':{H:1688,art:0,all:[
  {k:'flicker',n:'The wall light flickers',d:1.7,at:['shut','open'],less:'Half as dark',draw:(t,a,p)=>{const K=[[0,0],[.1,.8],[.17,.12],[.3,.12],[.36,.95],[.52,.9],[.58,.05],[.8,.05],[.85,.5],[.93,0],[1.7,0]];let i=0;while(K[i+1][0]<t&&i<K.length-2)i++;const v=mix(K[i][1],K[i+1][1],cl((t-K[i][0])/(K[i+1][0]-K[i][0])))*a;if(v<.01)return;
    x.save();x.beginPath();x.rect(0,0,780,1688);if(p=='open')x.rect(252,776,257,712);x.clip('evenodd');let g=x.createRadialGradient(105,900,20,105,900,900);g.addColorStop(0,`rgba(34,17,10,${.62*v})`);g.addColorStop(.4,`rgba(26,14,12,${.52*v})`);g.addColorStop(1,`rgba(16,12,20,${.3*v})`);x.fillStyle=g;x.fillRect(0,0,780,1688);x.restore()}},
  {k:'peep',n:'Someone looks through the peephole',d:4.2,at:['shut'],less:'Fainter',draw:(t,a)=>{const f=ez(0,.5,t)*(1-ez(3.7,4.2,t)),eye=ez(1.15,1.35,t)*(1-ez(2.65,2.85,t)),v=f*(1-eye)*a;x.save();x.globalCompositeOperation='lighter';glow(380,1001.5,14,'255,196,120',.6*v);x.restore();x.fillStyle=`rgba(255,226,170,${v})`;x.beginPath();x.arc(380,1001.5,3.4,0,TAU);x.fill();x.fillStyle=`rgba(8,5,8,${.95*f*eye})`;x.beginPath();x.arc(380,1001.5,3.6,0,TAU);x.fill()}}]},
'07':{H:850,art:0,all:[
  {k:'shoppers',n:'Shoppers walk past',d:9.4,less:'One shopper, not two',draw:(t,a)=>{const post=[[17,185],[32,185],[32,740],[17,740]],m=96,go=(k,f,o,right,s)=>{const u=t-o;if(u<0)return;const X=right?-2*s+u*1.16*s:780-u*1.16*s;if(X>790||X<-2*s-9)return;shade(X+s,f,s*.55);walk(k,u,X,f,s,k=='coat'==right)};
    x.save();x.beginPath();x.rect(0,0,780,850);for(const p of[17,757])x.rect(p,185,15,560);x.clip('evenodd');go('coat',800,0,false,m);if(a==1)go('pack',818,1.1,true,107);x.restore()}},
  {k:'sparrow',n:'A sparrow lands on an awning',d:7.8,less:'Every other time',draw:t=>{const s=46,X=165,Y=549,T=t-.7;// in from the right, behind her, down to the edge of the awning, and off to the left
    if(T<1){const u=t/1.7;at(mix(830,X,1-Math.pow(1-u,1.5)),mix(400,Y,ez(.1,1,u))-sin(u*Math.PI)*22,s,()=>sparrow(0,t*46))}
    else if(T<5.6){const h=T>2.4&&T<2.62?sin((T-2.4)/.22*Math.PI):T>3.9&&T<4.12?sin((T-3.9)/.22*Math.PI):0,d=ez(2.4,2.62,T)*13+ez(3.9,4.12,T)*12,pk=T>3&&T<3.5?abs(sin((T-3)/.5*TAU)):0;at(X-d,Y-d*.2-h*9,s,()=>sparrow(1,0,pk,(T>1.7&&T<2.2)||(T>4.5&&T<5.1)?1:0))}
    else{const u=(T-5.6)/1.5,e=u*u*.6+u*.4;at(mix(X-25,-60,e),mix(Y-5,430,ez(0,1,u)),s,()=>sparrow(0,t*46))}}}]},
'08':{H:800,art:1,all:[
  {k:'vine',n:'The hanging leaves sway',q:1,less:'Half as far',draw:(t,a)=>{piece('under');const[X,Y,w,h,u,v]=A.vine;for(let i=0;i<h;i+=2){const k=i/h,d=a*7.5*Math.pow(k,1.35)*(sin(t*1.15-k*1.5)*.7+sin(t*.71-k*2.2+1)*.45);x.drawImage(sheet,u,v+i,w,Math.min(2,h-i),X+d,Y+i,w,Math.min(2,h-i))}}},
  {k:'steam',n:'Steam from the kettle',q:1,less:'Half as much',draw:(t,a)=>steam(t,602,800,{n:9,T:6,a:.36*(a<1?.5:1),up:230,r0:10,r1:40,wob:14,dx:14})},
  {k:'cat',n:'A cat on the window ledge',d:9,less:'Every other time',draw:t=>{const W=t<2.6?t:t<4.3?2.6:t<6.7?t-1.7:5,st=t<2.6||t>4.5&&t<6.6?0:1,X=-80+W*50,sill=X=>763-X*.125,cr=ez(6.8,7.4,t)*(1-ez(7.5,7.65,t));if(t<7.5)at(X,sill(X),56,()=>cat(st?0:W*8.2,st,t,cr));
    else{const u=(t-7.5)/.8,jx=X+u*42,jy=sill(X)-sin(cl(u*1.1)*Math.PI*.5)*15+u*u*200;if(u<1.4){x.save();x.translate(jx,jy);x.rotate(mix(-.12,.75,cl(u)));x.scale(56,56);cat(.8,.35,t);x.restore()}}}}]},
'09':{H:760,art:1,all:[
  {k:'lamps',n:'The lamps swing slightly',q:1,less:'Half as far',draw:(t,a)=>{piece('under');swing('a',239.5,-70,a*.62*sin(t*1.35));swing('b',628.5,-70,a*.5*sin(t*1.28+1.9))}},
  {k:'steam',n:'Steam from the pots',q:1,less:'Half as much',draw:(t,a)=>{a=a<1?.5:1;steam(t,520,655,{n:10,T:5.2,a:.52*a,up:185,dx:-150,r0:13,r1:42,wob:12,spread:5});steam(t+1.7,160,642,{n:7,T:4.8,a:.44*a,up:130,dx:16,r0:9,r1:30,wob:9,spread:9})}},
  {k:'flare',n:'A flame flares up behind the pot',d:1.9,less:'Half as high',draw:(t,a)=>{const v=ez(0,.22,t)*(1-ez(.75,1.75,t)),j=v*(.9+.1*sin(t*31));if(v<.01)return;x.save();x.globalCompositeOperation='lighter';glow(545,615,210*mix(.6,1,a),'255,150,60',.5*j);
    only([[400,380],[612,380],[612,690],[597,690],[597,667],[570,656],[545,645],[534,641],[505,645],[491,652],[487,665],[400,665]],()=>{const h=(a<1?.5:1)*j;for(const[X,H,w,k,c,q]of[[535,112,30,0,'255,104,34',.85],[562,128,25,2,'255,104,34',.85],[507,70,19,4,'255,110,40',.75],[556,92,19,1,'255,176,70',.95],[534,80,20,3,'255,176,70',.9],[546,56,17,5,'255,238,176',1]])flame(X,672,(H+30)*h,w*mix(.6,1,h),t,k,c,q);for(let i=0;i<7;i++){const u=cl((t-.2-i*.05)/1.1);if(u<=0||u>=1)continue;x.fillStyle=`rgba(255,190,90,${1-u})`;x.beginPath();x.arc(512+i*10+sin(t*9+i)*7,600-u*(90+i*17)*(a<1?.6:1),1.8,0,TAU);x.fill()}});x.restore()}}]},
'10':{H:770,art:0,all:[
  {k:'bicycle',n:'A bicycle goes past',d:4.2,less:'Every other time',draw:t=>{const s=112,X=mix(-130,910,t/4.2),d=(X+130)/s;shade(X,794,s*.9);at(X,794,s,()=>cyclist(d*1.25,d/.35))}},
  {k:'birds',n:'Birds overhead',d:9.5,less:'Two birds, not five',draw:(t,a)=>{x.fillStyle='#2c3350';const u=t/9.5;[[0,0,18],[-54,20,15],[-46,-28,15],[-108,40,14],[-104,-46,14]].slice(0,a<1?2:5).forEach(([dx,dy,s],i)=>{const g=sin(t*.9+i*2)>.35?.25:1;gull(mix(-30,900,u)+dx,mix(262,118,u)+dy*(1-u*.3)+sin(t*1.6+i*1.7)*5,s*mix(1.1,.86,u),t*8.5*g+i*1.3)})}}]},
'11':{H:912,art:1,all:[
  {k:'bulb',n:'The bulb sways',q:1,less:'Half as far',draw:(t,a)=>{piece('under');const d=a*1.5*(sin(t*1.5)*.8+sin(t*.93)*.35);x.save();x.globalCompositeOperation='lighter';swing('glow',403,64,d);x.restore();swing('bulb',403,64,d)}},
  {k:'clothes',n:'The clothes move on the rails',q:1,less:'Half as far',draw:(t,a)=>{piece('underc');for(const[k,o]of[['ra',0],['rb',2.1]])cloth(k,664,u=>a*.021*(sin(t*1.05-u*3.4-o)*.75+sin(t*.63-u*2.1-o)*.45))}},
  {k:'moths',n:'Moths circle the bulb',q:1,less:'One moth, not three',draw:(t,a)=>{for(let i=0;i<(a<1?1:3);i++){const w=[1.9,-1.55,2.3][i],p=t*w+i*2.1,r=[46,64,34][i]*(1+.28*sin(t*1.3+i*4)),X=403+cos(p)*r+sin(t*5.1+i)*5,Y=346+sin(p*1.13)*r*.62+sin(t*6.7+i*2)*5,f=abs(sin(t*21+i)),s=[5.2,4.4,4][i],n=1-cl((Math.hypot(X-403,Y-346)-26)/75);x.save();x.translate(X,Y);x.rotate(sin(p)*.7);x.fillStyle=`rgb(${mix(120,250,n)|0},${mix(112,214,n)|0},${mix(120,160,n)|0})`;for(const q of[-1,1]){x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(q*s*1.3*mix(.35,1,f),-s*1.2,q*s*1.35*mix(.35,1,f),-s*.1);x.quadraticCurveTo(q*s*.8*mix(.35,1,f),s*.8,0,s*.45);x.fill()}x.fillStyle='#3b2c33';x.beginPath();x.ellipse(0,.4,s*.16,s*.55,0,0,TAU);x.fill();x.restore()}}}]},
'12':{H:860,art:1,all:[
  {k:'lanterns',n:'The lanterns sway',q:1,less:'Half as far',draw:(t,a)=>{piece('under');const L=[['r4',712,120,2.4],['r3',735,50,1.7],['r2',768,-60,1],['l5',357,205,4.4],['l4',311,100,3.4],['l3',252,16,2.5],['l2',171,-30,1.5],['l1',69,-150,.4]];for(const[k,X,Y,o]of L)swing(k,X,Y,a*(k<'m'?.95:.7)*(sin(t*1.2-o)*.8+sin(t*.77-o*1.3)*.35))}},
  {k:'waiter',n:'A waiter crosses with a tray',d:5.6,less:'Every other time',draw:t=>{const m=101,X=mix(860,310,t/5.6);// behind the booths, the lamps on them and the wall on the left
    only([[357,420],[780,420],[780,664],[597,664],[597,672],[581,672],[581,683],[563,683],[563,699],[521,699],[521,760],[510,760],[510,662],[414,662],[402,668],[357,668]],()=>at(X,726,m,()=>waiter(t*6.6)))}}]}};

let C,L0,id='',B='',place='',on={},amt={},solo=null,ev=null,raf=0,last=0,t0=0,still=matchMedia('(prefers-reduced-motion:reduce)'),ready=Promise.resolve();
const pic=n=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=B+n});
const here=i=>!i.at||i.at.includes(place);
const paint=(S,f)=>{x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,C.width,C.height);const list=[];
  for(const i of L0.all){if(!here(i))continue;if(i.q){if(solo?solo==i.k:on[i.k]!==false)list.push([i,S])}else if(ev&&ev.i==i)list.push([i,f])}
  // what's cut out goes on first, people next, then what hangs in front of them
  list.sort((a,b)=>(a[0].over?2:a[0].q&&a[0].k!='rain'&&a[0].k!='steam'?0:1)-(b[0].over?2:b[0].q&&b[0].k!='rain'&&b[0].k!='steam'?0:1));for(const[i,t]of list){x.save();i.draw(t,amt[i.k]||1,place);x.restore()}return list.length};
const tick=now=>{raf=0;if(!L0||still.matches||document.hidden)return;const S=now/1000;if(ev&&!ev.t0)ev.t0=S;const f=ev?S-ev.t0:0;
  if(ev&&f>=ev.i.d){const e=ev;ev=null;e.ok(1)}
  // 60 a second only while something crosses; 30 is plenty for a slow sway
  if(ev||now-last>30){last=now;const n=paint(S,f);if(!n&&!ev)return}raf=requestAnimationFrame(tick)};
const wake=()=>{if(!raf)raf=requestAnimationFrame(tick)};document.addEventListener('visibilitychange',wake);still.addEventListener&&still.addEventListener('change',()=>{if(still.matches&&x){x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,C.width,C.height)}wake()});
return{V,still,
  start:(canvas,lesson,base='a/')=>{C=canvas;id=lesson;L0=V[id];B=base;ev=null;if(!L0){C.hidden=true;return Promise.resolve()}C.width=780;C.height=L0.H;x=C.getContext('2d');A=ART[+id]||{};puffs=puffs||mkPuffs();
    const w={'05':['case'],'07':['coat','pack']}[id]||[];ready=Promise.all([L0.art?pic(`life${+id}.webp`).then(i=>sheet=i):0,...w.map(k=>pic(`w-${k}.png`).then(i=>P[k]=i))]).then(()=>{wake()});return ready},
  at:p=>{if(p!=place){place=p;if(ev&&!here(ev.i)){const e=ev;ev=null;e.ok(0)}}wake()},
  play:k=>{const i=L0.all.find(i=>i.k==k);if(ev){const e=ev;ev=null;e.ok(0)}if(still.matches||!i||i.q||!here(i))return Promise.resolve(0);return new Promise(ok=>{ev={i,ok};wake()})},
  stop:()=>{if(ev){const e=ev;ev=null;e.ok(0)}wake()},
  solo:k=>{solo=k;wake()},set:(k,v)=>{on[k]=v>0;amt[k]=v||1;wake()},
  // any moment, for photographs
  frame:(k,t,S=0)=>{const i=L0.all.find(i=>i.k==k);cancelAnimationFrame(raf);raf=-1;const o=solo;ev=i&&!i.q?{i,ok(){}}:null;if(i&&i.q)solo=k;paint(i&&i.q?t:S,t);solo=o;ev=null}}
})();
