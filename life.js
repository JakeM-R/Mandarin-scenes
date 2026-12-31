// Made by workshop/life/put.py from workshop/life/life.src.js. Change that one, not this.
// What moves in the background of Lessons 4 to 12. One canvas inside #pan, over the painted place and under the person and the counter.
// Everything is in the picture's own pixels (780 across). LIFE.start(canvas, '07', base) draws it; build.py puts ART in from art.json.
// Quiet things (q) go on the whole time. The rest play once, between parts: LIFE.play('shoppers').
window.LIFE=(()=>{
const ART={"5": {"curtain": [560, 890, 78, 245, 2, 2]}, "8": {"under": [120, 21, 124, 391, 2, 2], "vine": [122, 23, 120, 387, 130, 2]}, "9": {"under": [169, 0, 530, 322, 2, 2], "a": [175, 0, 127, 316, 536, 2], "b": [565, 0, 128, 315, 667, 2]}, "11": {"under": [344, 57, 119, 352, 2, 2], "bulb": [385, 62, 36, 309, 125, 2], "underc": [4, 660, 776, 246, 2, 358], "ra": [8, 664, 192, 242, 2, 608], "rb": [578, 664, 201, 242, 198, 608], "glow": [356, 301, 94, 95, 403, 608]}, "12": {"under": [0, 0, 780, 406, 2, 2], "l3": [193, 16, 118, 303, 2, 412], "l4": [266, 100, 94, 262, 124, 412], "l2": [101, 0, 143, 253, 222, 412], "r2": [696, 40, 84, 210, 369, 412], "l5": [322, 205, 78, 195, 457, 412], "l1": [0, 0, 157, 171, 539, 412], "r3": [676, 153, 104, 165, 2, 719], "r4": [662, 224, 102, 149, 110, 719]}},INK='#20202f',TAU=Math.PI*2,sin=Math.sin,cos=Math.cos,abs=Math.abs,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),ez=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mix=(a,b,k)=>a+(b-a)*k;
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647,mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
let x,P={},NIGHT='#11131f',sheet,puffs;
// ---------- drawing with the brush x
const poly=(p,close=1)=>{x.beginPath();p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));if(close)x.closePath()};
const only=(p,f)=>{x.save();poly(p);x.clip();f();x.restore()};
const at=(X,Y,s,f,flip)=>{x.save();x.translate(X,Y);x.scale(flip?-s:s,s);f();x.restore()};
const limb=(a,b,c,w0,w1,w2)=>{// a tapered arm or leg: hip, knee, ankle. Each half has its own edges, so a sharp bend doesn't pinch
  const half=(p,q,u,v)=>{const d=Math.hypot(q[0]-p[0],q[1]-p[1])||1,X=(p[1]-q[1])/d,Y=(q[0]-p[0])/d;poly([[p[0]+X*u,p[1]+Y*u],[q[0]+X*v,q[1]+Y*v],[q[0]-X*v,q[1]-Y*v],[p[0]-X*u,p[1]-Y*u]]);x.fill()};half(a,b,w0,w1);half(b,c,w1,w2);x.beginPath();x.arc(b[0],b[1],w1,0,TAU);x.fill()};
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
// ---------- a waiter going left, with a tray at his shoulder or empty-handed. Metres, feet at 0
const waiter=(p,load=0)=>{x.fillStyle=INK;const b=abs(sin(p))*.022;for(const s of[Math.PI,0]){const a=sin(p+s),f=[-.29*a,-.07-Math.max(0,cos(p+s))*.09],k=bend([0,-.86-b],f,.42,.4,1);limb([0,-.86-b],k,f,.09,.062,.042);x.beginPath();x.ellipse(f[0]-.05,f[1]+.03,.11,.04,0,0,TAU);x.fill()}
  x.save();x.translate(0,-b);x.rotate(-.02);
  const w=sin(p)*.13;limb([.03,-1.36],[.07+w*.6,-1.12],[.02+w,-.9],.055,.045,.034);
  x.beginPath();x.moveTo(-.05,-1.47);x.bezierCurveTo(-.17,-1.44,-.17,-1.22,-.125,-1.08);x.lineTo(-.15,-.72);x.lineTo(.135,-.72);x.lineTo(.115,-1.08);x.bezierCurveTo(.17,-1.25,.15,-1.45,.05,-1.47);x.closePath();x.fill();
  poly([[-.045,-1.45],[.045,-1.45],[.035,-1.54],[-.05,-1.54]]);x.fill();x.beginPath();x.ellipse(-.01,-1.62,.09,.112,-.08,0,TAU);x.fill();poly([[-.09,-1.625],[-.13,-1.595],[-.088,-1.575]]);x.fill();x.beginPath();x.ellipse(.018,-1.665,.092,.08,.2,0,TAU);x.fill();
  if(!load){limb([-.02,-1.37],[.0-w*.7,-1.12],[-.07-w*1.25,-.9],.062,.05,.038);x.beginPath();x.arc(-.075-w*1.27,-.875,.04,0,TAU);x.fill();x.restore();return}
  // the arm goes out in front, and the forearm stands up clear of him to hold the tray
  limb([-.03,-1.37],[-.36,-1.14],[-.375,-1.4],.066,.054,.042);x.beginPath();x.ellipse(-.375,-1.43,.05,.04,0,0,TAU);x.fill();x.beginPath();x.ellipse(-.375,-1.468,.085,.024,0,0,TAU);x.fill();
  x.save();x.translate(-.375,-1.497);x.beginPath();x.roundRect(-.3,0,.6,.026,.013);x.fill();LOAD[load-1]();x.restore();x.restore()};
const cup=(X,w=.045,h=.068)=>{x.beginPath();x.moveTo(X-w,-h);x.lineTo(X+w,-h);x.lineTo(X+w*.6,0);x.lineTo(X-w*.6,0);x.fill()},bowl=(X,w=.1)=>{x.beginPath();x.moveTo(X-w,-w*.95);x.lineTo(X+w,-w*.95);x.quadraticCurveTo(X+w*.85,-w*.15,X+w*.4,-w*.12);x.lineTo(X+w*.4,0);x.lineTo(X-w*.4,0);x.lineTo(X-w*.4,-w*.12);x.quadraticCurveTo(X-w*.85,-w*.15,X-w,-w*.95);x.fill()},hill=(X,Y,a,b)=>{x.beginPath();x.ellipse(X,Y,a,b,0,Math.PI,TAU);x.fill()};
const LOAD=[
  ()=>{// teapot and two cups
    x.beginPath();x.ellipse(-.12,-.073,.085,.072,0,0,TAU);x.fill();x.fillRect(-.17,-.013,.1,.02);x.beginPath();x.arc(-.12,-.155,.018,0,TAU);x.fill();poly([[-.19,-.053],[-.255,-.113],[-.235,-.123],[-.18,-.093]]);x.fill();x.lineWidth=.016;x.strokeStyle=INK;x.beginPath();x.arc(-.035,-.075,.036,-1.4,1.5);x.stroke();cup(.06);cup(.17)},
  ()=>{// bamboo steamers, one on another
    for(const y of[0,.085,.17]){x.beginPath();x.roundRect(-.15,-y-.078,.3,.078,.012);x.fill()}hill(0,-.255,.155,.05);x.beginPath();x.roundRect(-.03,-.325,.06,.024,.01);x.fill()},
  ()=>{// two bowls of noodles, chopsticks across one
    bowl(-.14,.115);hill(-.14,-.105,.09,.04);bowl(.13,.115);hill(.13,-.105,.09,.035);x.lineWidth=.012;x.strokeStyle=INK;x.lineCap='round';x.beginPath();x.moveTo(-.02,-.17);x.lineTo(.27,-.115);x.moveTo(-.01,-.185);x.lineTo(.275,-.13);x.stroke()},
  ()=>{// a bottle, a glass and a heaped plate
    x.beginPath();x.moveTo(-.235,0);x.lineTo(-.235,-.15);x.quadraticCurveTo(-.235,-.19,-.205,-.2);x.lineTo(-.205,-.275);x.lineTo(-.165,-.275);x.lineTo(-.165,-.2);x.quadraticCurveTo(-.135,-.19,-.135,-.15);x.lineTo(-.135,0);x.fill();cup(-.07,.036,.085);x.beginPath();x.ellipse(.14,-.022,.15,.02,0,0,TAU);x.fill();for(const[X,Y]of[[.06,-.03],[.14,-.03],[.22,-.03],[.1,-.075],[.18,-.075]])hill(X,Y,.05,.048)}];
// ---------- cats, going right. 1 is the height at the shoulder, paws at 0. Every pose has the same points, so one melts into the next
const smooth=p=>{const n=p.length;x.beginPath();x.moveTo((p[n-1][0]+p[0][0])/2,(p[n-1][1]+p[0][1])/2);for(let i=0;i<n;i++){const q=p[(i+1)%n];x.quadraticCurveTo(p[i][0],p[i][1],(p[i][0]+q[0])/2,(p[i][1]+q[1])/2)}x.closePath()};
const tube=(p,w)=>{// a soft tapering limb or tail through the points
  const P=[],n=p.length-1,g=i=>p[Math.max(0,Math.min(n,i))];for(let i=0;i<n;i++)for(let k=0;k<6;k++){const t=k/6,f=a=>{const[A,B,C,D]=[g(i-1)[a],g(i)[a],g(i+1)[a],g(i+2)[a]];return .5*(2*B+(C-A)*t+(2*A-5*B+4*C-D)*t*t+(3*B-A-3*C+D)*t*t*t)};P.push([f(0),f(1),mix(w[i],w[i+1],t)])}P.push([...p[n],w[n]]);
  const L=[],R=[];P.forEach((q,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,X=(a[1]-b[1])/d*q[2],Y=(b[0]-a[0])/d*q[2];L.push([q[0]+X,q[1]+Y]);R.unshift([q[0]-X,q[1]-Y])});poly([...L,...R]);x.fill();for(const q of[P[0],P[P.length-1]]){x.beginPath();x.arc(q[0],q[1],q[2],0,TAU);x.fill()}};
const BODY=[[.68,-1.13],[.47,-1.07],[.12,-.99],[-.28,-1.01],[-.6,-1.0],[-.8,-.85],[-.77,-.62],[-.52,-.5],[-.18,-.53],[.18,-.48],[.48,-.44],[.7,-.55],[.84,-.8],[.87,-1.0]];
// sitting, seen from the front. It's the same both ways round, so this is where a cat turns
const FRONT={f:1,b:[[-.11,-1.2],[-.19,-1.06],[-.26,-.82],[-.33,-.54],[-.38,-.3],[-.37,-.1],[-.24,.02],[.24,.02],[.37,-.1],[.38,-.3],[.33,-.54],[.26,-.82],[.19,-1.06],[.11,-1.2]].map(([X,Y])=>[X+.3,Y]),h:[.3,-1.36,0],H:[-1,1].map(s=>[[.3+s*.2,-.3],[.3+s*.25,-.2],[.3+s*.24,-.1],[.3+s*.23,-.03]]),F:[-1,1].map(s=>[[.3+s*.1,-.7],[.3+s*.095,-.44],[.3+s*.09,-.16],[.3+s*.09,-.03]]),t:[[.3,-.2],[.3,-.18],[.3,-.16],[.3,-.14],[.3,-.12]]};
const aside=(k,w)=>({...FRONT,t:[[.3,-.12],[.3-.36*k,-.05],[.3-.62*k,-.03],[.3-.84*k,-.05-w*.4],[.3-1.0*k,-.12-w]]});
const foot=(u,far)=>{u=((u%1)+1)%1;const D=.62;return u<D?[.27-.54*u/D,0]:[-.27+.54*ez(0,1,(u-D)/(1-D)),-.15*sin((u-D)/(1-D)*Math.PI)]};
const walkCat=(c,k)=>{const F=(X,o)=>{const[a,b]=foot(c+o);return[X+a*k,b*k]},hind=o=>{const p=F(-.56,o);return[[-.56,-.7],[-.43+(p[0]+.56)*.35,-.43],[p[0]-.13,-.2+p[1]*.8],[p[0]+.03,-.03+p[1]]]},fore=o=>{const p=F(.56,o);return[[.55,-.68],[.51+(p[0]-.56)*.3,-.42],[p[0]-.01,-.2+p[1]*1.1],[p[0]+.05,-.03+p[1]]]};
  const b=sin(c*4*Math.PI)*.012*k;return{f:0,b:BODY.map(([X,Y],i)=>[X,Y+b*(i<7?1:.4)]),h:[1.0,-1.14+b*1.5,0],H:[hind(.5),hind(0)],F:[fore(.75),fore(.25)],t:[[-.72,-.9],[-1.0,-.82],[-1.27,-.86],[-1.5,-1.06],[-1.55,-1.3]]}};
const runCat=p=>{const e=cos(p),B=BODY.map(([X,Y],i)=>{const a=1-Math.pow((X-.05)/.9,2);return[X*(1+.13*e),Y-.07*e*.5-.16*Math.max(0,-e)*a*(i<7?1:.75)+.03]}),y=-.06-.05*e;
  const hind=o=>{const q=p-.55+o,X=-.42-.72*cos(q),Y=-.05-.26*Math.max(0,sin(q));return[[-.6*(1+.13*e),-.72],[-.5+(X+.45)*.42,-.42+Y*.3],[X-.13+(X<-.6?.1:0),-.19+Y],[X+.02,Y]]},fore=o=>{const q=p+o,X=.62+.66*cos(q),Y=-.05-.3*Math.max(0,-sin(q));return[[.58*(1+.13*e),-.68],[.52+(X-.6)*.4,-.42+Y*.3],[X-.04,-.2+Y],[X+.03,Y]]};
  return{f:0,b:B.map(q=>[q[0],q[1]+y]),h:[1.05*(1+.1*e),-1.03+y-.03*e,.1],H:[hind(-.4),hind(0)].map(l=>l.map(q=>[q[0],q[1]+y*.3])),F:[fore(-.45),fore(0)].map(l=>l.map(q=>[q[0],q[1]+y*.3])),t:[[-.8*(1+.1*e),-.9+y],[-1.1,-.96-.05*e],[-1.4,-.98+.1*e],[-1.7,-.93+.13*e],[-1.95,-.98+.1*e]]}};
const blend=(A,B,k)=>{const m=(a,b)=>Array.isArray(a)?a.map((q,i)=>m(q,b[i])):mix(a,b,k);return{f:m(A.f,B.f),b:m(A.b,B.b),h:m(A.h,B.h),H:m(A.H,B.H),F:m(A.F,B.F),t:m(A.t,B.t)}};
// o: fluffy, the tail's tip, where it looks (-1 back over its shoulder), its colour
const cat=(P,o={})=>{x.fillStyle=o.c||INK;const f=o.fluff||0;const hw=[.17,.13,.058,.056],fw=[.13,.085,.055,.056];tube(P.H[0],hw);tube(P.F[0],fw);
  const T=P.t.map((q,i)=>[q[0],q[1]+(o.tip||0)*i*i*.012]);tube(T,f?[.08,.13,.16,.15,.06]:[.062,.055,.05,.046,.036]);
  smooth(f?P.b.map(([X,Y],i)=>[X,Y+(i<6?-.03:.05)]):P.b);x.fill();tube(P.H[1],hw);tube(P.F[1],fw);for(const l of[...P.H,...P.F]){const q=l[3];x.beginPath();x.ellipse(q[0]+.035*(1-P.f),q[1]-.002,.078,.042,0,0,TAU);x.fill()}
  const[X,Y,r]=P.h;tube([[mix(P.b[0][0]-.06,X,P.f),(P.b[0][1]+P.b[13][1])/2+.1],[X-.05*(1-P.f),Y+.06]],[.21+f*.05,.15]);
  x.save();x.translate(X,Y);x.rotate(r+(o.nod||0));// F: how far the head faces us, 1 straight on. look turns it, -1 to 1
  const T1=o.look||0,F=P.f>0?P.f*(1-abs(T1)*.8):1-abs(2*abs(T1)-1),L=T1<(P.f>0?0:-.5)?-1:1;x.scale(L*(1+.14*P.f),1+.08*P.f);x.beginPath();x.ellipse(0,0,.195,.17,0,0,TAU);x.fill();x.beginPath();x.ellipse(.135*(1-F),.05,.092,.072,.12*(1-F),0,TAU);x.fill();
  for(const[a,b]of[[[-.15,-.07,-.135,-.27,.01,-.15],[-.18,-.05,-.15,-.275,-.02,-.15]],[[.015,-.13,.09,-.265,.14,-.08],[.02,-.15,.15,-.275,.18,-.05]]]){const e=a.map((v,i)=>mix(v,b[i],F));x.beginPath();x.moveTo(e[0],e[1]);x.quadraticCurveTo((e[0]+e[2])/2-.02,(e[1]+e[3])/2-.02,e[2],e[3]);x.quadraticCurveTo((e[4]+e[2])/2+.02,(e[5]+e[3])/2-.01,e[4],e[5]);x.fill()}x.restore()};
// ---------- a sparrow. 1 is beak to tail, facing left, feet at 0
const sparrow=(fold,flap,peck=0,turn=0)=>{x.fillStyle=x.strokeStyle=INK;x.save();x.rotate(-peck*.5);if(fold>.5){x.lineWidth=.028;for(const l of[-.02,.07]){x.beginPath();x.moveTo(l,-.13);x.lineTo(l-.015,0);x.stroke()}}
  x.beginPath();x.moveTo(-.2,-.44);x.bezierCurveTo(-.34,-.3,-.2,-.1,.04,-.1);x.bezierCurveTo(.2,-.1,.29,-.2,.33,-.24);x.lineTo(.66,-.19);x.lineTo(.67,-.265);x.lineTo(.33,-.36);x.bezierCurveTo(.2,-.5,-.02,-.55,-.2,-.44);x.fill();
  x.beginPath();x.arc(-.2+turn*.05,-.47,.137,0,TAU);x.fill();const s=turn>.5?-1:1;x.beginPath();x.moveTo(-.2+turn*.05-s*.11,-.515);x.lineTo(-.2+turn*.05-s*.235,-.455);x.lineTo(-.2+turn*.05-s*.11,-.425);x.fill();
  if(fold<=.5){const u=sin(flap);for(const k of[.8,1]){x.beginPath();x.moveTo(-.12,-.42);x.quadraticCurveTo(-.05,-.42-.42*u*k,.2,-.4-.72*u*k);x.quadraticCurveTo(.3,-.4-.4*u*k,.22,-.32);x.closePath();x.fill()}}x.restore()};
// a small bird from the side, flying right. f is the beat of its wings, 0 to 1 how far they're folded
const bird=(X,Y,s,f,fold,tilt)=>{x.save();x.translate(X,Y);x.scale(s,s);x.rotate(tilt);const u=mix(sin(f),-.12,fold),wing=(ox,k,a)=>{x.globalAlpha=a;const y=-u*1.02*k;x.beginPath();x.moveTo(ox+.3,-.1);x.bezierCurveTo(ox+.3,y*.55-.06,ox+.06,y*.9,ox-.3-abs(u)*.12,y);x.bezierCurveTo(ox-.3,y*.62,ox-.28,y*.3-.02,ox-.26,-.02);x.closePath();x.fill()};
  wing(.16,.86,.75);x.globalAlpha=1;x.beginPath();x.moveTo(1.02,-.045);x.lineTo(.84,-.13);x.bezierCurveTo(.7,-.25,.52,-.2,.42,-.16);x.bezierCurveTo(.1,-.22,-.3,-.14,-.58,-.05);x.lineTo(-1.08,-.13);x.lineTo(-.98,-.01);x.lineTo(-1.08,.08);x.lineTo(-.55,.06);x.bezierCurveTo(-.2,.2,.3,.22,.55,.1);x.bezierCurveTo(.7,.06,.8,.02,.84,-.02);x.closePath();x.fill();wing(0,1,1);x.restore()};
// ---------- cloth on a rail: thin upright strips, each leaning by its own amount, so the breeze runs along it
const cloth=(k,top,f)=>{const[a,b,w,h,u,v]=A[k],W=7;for(let i=0;i<w;i+=W){const s=f(i/w),n=Math.min(W+1.5,w-i);x.save();x.transform(1,0,s,1,a+i-s*(top-b),b);x.drawImage(sheet,u+i,v,n,h,0,0,n,h);x.restore()}};
// ---------- rain
const drops=(()=>{const r=rnd(9),o=[];for(let i=0;i<120;i++)o.push([r(),r(),.55+r()*.45,r()]);return o})();
const RAIN={rank:[[548,0],[780,0],[780,1070],[655,870],[470,640],[398,640],[398,504],[455,505]]};
const rain=(t,a,place,H)=>{const go=()=>{x.lineCap='round';x.strokeStyle='#c4d3f2';const n=Math.round(120*a);for(let b=0;b<3;b++){x.beginPath();x.globalAlpha=[.13,.2,.27][b];x.lineWidth=[1,1.3,1.7][b];for(let i=b;i<n;i+=3){const[u,v,z]=drops[i],s=(900+b*330)*z,T=(H+80)/s,k=((t/T+v)%1),y=k*(H+80)-40,X=((u*900+floor(t/T+v)*313)%900)-20-y*.09,L=(17+b*9)*z;x.moveTo(X,y);x.lineTo(X-L*.09,y+L)}x.stroke()}
    // where it lands
    x.lineWidth=1;const g=place=='rank'?[660,960]:[700,1050];for(let i=0;i<26*a;i++){const[u,v,z,w]=drops[i+40],T=.75+w*.5,q=t/T+v,k=q%1,j=(i*37+floor(q)*61)%120,Y=mix(g[0],g[1],drops[j][1]),X=mix(place=='rank'?480:0,780,drops[j][0]),r=(Y-560)/85*k;x.globalAlpha=.3*(1-k);x.beginPath();x.ellipse(X,Y,r*2,r*.6,0,0,TAU);x.stroke()}x.globalAlpha=1};if(RAIN[place])only(RAIN[place],go);else go()};
const floor=Math.floor;
const flame=(X,Y,h,w,t,k,c,a)=>{const g=x.createLinearGradient(0,Y,0,Y-h);g.addColorStop(0,`rgba(${c},${a})`);g.addColorStop(.55,`rgba(${c},${a*.8})`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;const s=sin(t*17+k)*.16+sin(t*29+k*2)*.08;for(const q of[1,.8,.6]){x.globalAlpha=.42;x.beginPath();x.moveTo(X-w*q,Y);x.bezierCurveTo(X-w*1.35*q,Y-h*.42,X-w*.35*q+s*w,Y-h*.5,X+s*w*1.8,Y-h*(.8+.2*q));x.bezierCurveTo(X+w*.5*q+s*w,Y-h*.55,X+w*1.4*q,Y-h*.38,X+w*q,Y);x.closePath();x.fill()}x.globalAlpha=1};
// what's in front of the back room door, so someone can pass behind it
const ROOM=[[632,991],[697,991],[697,1180],[580,1180],[580,1137],[592,1115],[608,1080],[620,1040],[628,1012]];
const pot=()=>{x.save();x.globalCompositeOperation='destination-out';x.fillStyle='#000';x.beginPath();x.roundRect(645,1158,42,30,4);x.fill();for(const[X,Y,a,b]of[[650,1150,12,9],[666,1128,13,9],[653,1135,12,9],[682,1133,13,8],[676,1148,17,14],[645,1142,9,7],[690,1151,8,7],[662,1147,18,16]]){x.beginPath();x.ellipse(X,Y,a,b,0,0,TAU);x.fill()}x.restore()};

// ---------- the lessons. cue: when the bigger things happen. arrive: the opening lines. 1, 2, 3: the break before that part. meet: before the last conversation, while you're alone with a button.
// ok: after that many right answers in it. open: before the door opens. end: the goodbye. ['cat',.5] is a chance of a half. d: seconds. a: how much of it, 1 or less. S: seconds since the page opened. H: how far down the picture is drawn
const V={
'04':{cue:{3:[['cat',.5]],end:[['cat',.5]]},H:1100,art:0,all:[
  {k:'rain',n:'Rain at the taxi rank',q:1,at:['rank'],less:'Half as much rain',draw:(t,a,p)=>rain(t,a<1?.5:1,p,1100)},
  {k:'bridge',n:'Lights crossing the bridge',q:1,at:['rank'],less:'Half as many',draw:(t,a)=>{x.save();x.globalCompositeOperation='lighter';// white towards you, red away
    for(const[o,T,v]of[[0,11,1],[.31,13,-1],[.42,11,1],[.58,11,1],[.74,13,-1],[.86,11,1]].slice(0,a<1?3:6)){const k=(t/T+o)%1,X=v>0?mix(700,404,k):mix(404,700,k),f=ez(0,.08,k)*(1-ez(.92,1,k)),c=v>0?'255,236,200':'255,104,78';glow(X,586,11,c,.8*f);glow(X,586,3.2,c,f)}x.restore()}},
  {k:'cat',n:'A cat runs behind the driver',d:3.6,at:['right'],less:'Once, not twice',draw:(t,a,p,n)=>{const path=u=>[mix(140,425,u),mix(902,806,Math.pow(u,.85)),mix(33,24,u)];
    if(n%2==0){// the first bounds straight across
      const u=t/1.75;if(u>1)return;const[X,Y,s]=path(u);shade(X,Y+1,s*1.3);at(X,Y,s,()=>cat(runCat(t*13.5),{c:NIGHT}))}
    else{// the second is fluffy: it trots in, stops to look back, then dashes
      const A=.4,u=t<1.15?t/1.15*A:t<2.35?A:A+(t-2.35)*.62;if(u>1)return;const[X,Y,s]=path(u),z=s*.9,d=u*285/z,S=ez(1,1.2,t)*(1-ez(2.25,2.4,t)),w=walkCat(d/.87,1-S),k=ez(2.3,2.55,t);shade(X,Y+1,z*1.3);at(X,Y,z,()=>cat(k?blend(w,runCat(t*14.5),k):w,{c:NIGHT,fluff:1,look:-ez(1.25,1.55,t)*(1-ez(2,2.25,t)),tip:sin(t*4)}))}}}]},
'05':{cue:{arrive:['guest'],2:['guest'],meet:['guest']},H:1185,art:1,all:[
  {k:'guest',n:'A guest passes the back room',d:4.4,less:'Every other time',draw:t=>{const m=126,X=mix(540,735,t/4.4);only(ROOM,()=>{walk('case',t,X-m*.95,1240,m);pot()})}},
  {k:'curtain',n:'The curtain stirs',q:1,less:'Half as far',over:1,draw:(t,a)=>{const[X,Y,w,h,u,v]=A.curtain;for(let i=0;i<h;i+=2){const k=i/h,e=a*6.5*Math.pow(sin(Math.PI*cl(k*1.02)),1.5)*(.5+.5*sin(t*1.05-k*1.6))*(.75+.25*sin(t*.37));x.drawImage(sheet,u,v+i,w,Math.min(2,h-i),X,Y+i,w*(1+e/w*1.35),Math.min(2,h-i))}}},
  {k:'clock',n:'The clock ticks',q:1,less:'Fainter',draw:(t,a)=>{const s=floor(t),f=t-s,o=f<.12?sin(f/.12*Math.PI)*1.6*(f<.06?-1:.4):0;x.save();x.translate(486,888.5);x.rotate((s*6+o+100)*Math.PI/180);x.strokeStyle='#8a4236';x.globalAlpha=.9*a;x.lineWidth=1.3;x.lineCap='round';x.beginPath();x.moveTo(0,6);x.lineTo(0,-22);x.stroke();x.restore()}}]},
'06':{cue:{ok:{1:['flicker']},open:['peep']},H:1688,art:0,all:[
  {k:'flicker',n:'The wall light flickers',d:1.7,at:['shut','open'],less:'Half as dark',draw:(t,a,p)=>{const K=[[0,0],[.1,.8],[.17,.12],[.3,.12],[.36,.95],[.52,.9],[.58,.05],[.8,.05],[.85,.5],[.93,0],[1.7,0]];let i=0;while(K[i+1][0]<t&&i<K.length-2)i++;const v=mix(K[i][1],K[i+1][1],cl((t-K[i][0])/(K[i+1][0]-K[i][0])))*a;if(v<.01)return;
    x.save();x.beginPath();x.rect(0,0,780,1688);if(p=='open')x.rect(252,776,257,712);x.clip('evenodd');let g=x.createRadialGradient(105,900,20,105,900,900);g.addColorStop(0,`rgba(34,17,10,${.62*v})`);g.addColorStop(.4,`rgba(26,14,12,${.52*v})`);g.addColorStop(1,`rgba(16,12,20,${.3*v})`);x.fillStyle=g;x.fillRect(0,0,780,1688);x.restore()}},
  {k:'peep',n:'Someone looks through the peephole',d:4.2,at:['shut'],less:'Fainter',draw:(t,a)=>{const f=ez(0,.5,t)*(1-ez(3.7,4.2,t)),eye=ez(1.15,1.35,t)*(1-ez(2.65,2.85,t)),v=f*(1-eye)*a;x.save();x.globalCompositeOperation='lighter';glow(380,1001.5,14,'255,196,120',.6*v);x.restore();x.fillStyle=`rgba(255,226,170,${v})`;x.beginPath();x.arc(380,1001.5,3.4,0,TAU);x.fill();x.fillStyle=`rgba(8,5,8,${.95*f*eye})`;x.beginPath();x.arc(380,1001.5,3.6,0,TAU);x.fill()}}]},
'07':{cue:{arrive:['sparrow'],1:['shoppers'],3:['shoppers'],meet:['sparrow','shoppers']},H:850,art:0,all:[
  {k:'shoppers',n:'Shoppers walk past',d:9.4,less:'One shopper, not two',draw:(t,a)=>{const post=[[17,185],[32,185],[32,740],[17,740]],m=96,go=(k,f,o,right,s)=>{const u=t-o;if(u<0)return;const X=right?-2*s+u*1.16*s:780-u*1.16*s;if(X>790||X<-2*s-9)return;shade(X+s,f,s*.55);walk(k,u,X,f,s,k=='coat'==right)};
    x.save();x.beginPath();x.rect(0,0,780,850);for(const p of[17,757])x.rect(p,185,15,560);x.clip('evenodd');go('coat',800,0,false,m);if(a==1)go('pack',818,1.1,true,107);x.restore()}},
  {k:'sparrow',n:'A sparrow lands on an awning',d:7.8,less:'Every other time',draw:t=>{const s=46,X=165,Y=549,T=t-.7;// in from the right, behind her, down to the edge of the awning, and off to the left
    if(T<1){const u=t/1.7;at(mix(830,X,1-Math.pow(1-u,1.5)),mix(400,Y,ez(.1,1,u))-sin(u*Math.PI)*22,s,()=>sparrow(0,t*46))}
    else if(T<5.6){const h=T>2.4&&T<2.62?sin((T-2.4)/.22*Math.PI):T>3.9&&T<4.12?sin((T-3.9)/.22*Math.PI):0,d=ez(2.4,2.62,T)*13+ez(3.9,4.12,T)*12,pk=T>3&&T<3.5?abs(sin((T-3)/.5*TAU)):0;at(X-d,Y-d*.2-h*9,s,()=>sparrow(1,0,pk,(T>1.7&&T<2.2)||(T>4.5&&T<5.1)?1:0))}
    else{const u=(T-5.6)/1.5,e=u*u*.6+u*.4;at(mix(X-25,-60,e),mix(Y-5,430,ez(0,1,u)),s,()=>sparrow(0,t*46))}}}]},
'08':{cue:{arrive:['cat'],meet:['cat']},H:800,art:1,all:[
  {k:'vine',n:'The hanging leaves sway',q:1,less:'Half as far',draw:(t,a)=>{piece('under');const[X,Y,w,h,u,v]=A.vine;for(let i=0;i<h;i+=2){const k=i/h,d=a*7.5*Math.pow(k,1.35)*(sin(t*1.15-k*1.5)*.7+sin(t*.71-k*2.2+1)*.45);x.drawImage(sheet,u,v+i,w,Math.min(2,h-i),X+d,Y+i,w,Math.min(2,h-i))}}},
  {k:'steam',n:'Steam from the kettle',q:1,less:'Half as much',draw:(t,a)=>steam(t,602,800,{n:9,T:6,a:.36*(a<1?.5:1),up:230,r0:10,r1:40,wob:14,dx:14})},
  {k:'cat',n:'A cat outside the door',d:12,less:'Every other time',draw:t=>{// out from behind the door, turns to face us and sits, then gets up the other way and goes back
    const z=30,Y=764,v=33,In=2.1,up=7.8,X0=676,X1=X0+In*v,X2=X1+.6*z,left=t>=up-.6,X=left?X2-Math.max(0,t-up)*v:X0+Math.min(t,In)*v,d=(left?Math.max(0,t-up):Math.min(t,In))*v/z;// d only ever grows, so the legs always step forwards
    const go=left?ez(up-.2,up+.55,t):1-ez(In-.15,In+.65,t),side=left?-ez(up-.6,up-.1,t):1-ez(up-1.2,up-.6,t),sit=aside(abs(left?-side:side),.1*(1+sin(t*1.9))),P=go>0?blend(sit,walkCat(d/.87,left?ez(0,.4,t-up):1-ez(In-.4,In,t)),go):sit;
    const look=go>0?0:(ez(3.5,3.9,t)*(1-ez(4.9,5.2,t))-ez(5.3,5.7,t)*(1-ez(6.6,7,t)))*.9;
    only([[714,600],[780,600],[780,800],[714,800]],()=>{shade(X+(left?-9:9),Y,z*1.1);at(X,Y,z,()=>cat(P,{look,tip:go>.5?sin(t*2):0}),left)})}}]},
'09':{cue:{2:['flare'],meet:['flare']},H:760,art:1,all:[
  {k:'lamps',n:'The lamps swing slightly',q:1,less:'Half as far',draw:(t,a)=>{piece('under');swing('a',239.5,-70,a*.62*sin(t*1.35));swing('b',628.5,-70,a*.5*sin(t*1.28+1.9))}},
  {k:'steam',n:'Steam from the pots',q:1,less:'Half as much',draw:(t,a)=>{a=a<1?.5:1;steam(t,520,655,{n:10,T:5.2,a:.52*a,up:185,dx:-150,r0:13,r1:42,wob:12,spread:5});steam(t+1.7,160,642,{n:7,T:4.8,a:.44*a,up:130,dx:16,r0:9,r1:30,wob:9,spread:9})}},
  {k:'flare',n:'A flame flares up behind the pot',d:1.9,less:'Half as high',draw:(t,a)=>{const v=ez(0,.22,t)*(1-ez(.75,1.75,t)),j=v*(.9+.1*sin(t*31));if(v<.01)return;x.save();x.globalCompositeOperation='lighter';glow(545,615,210*mix(.6,1,a),'255,150,60',.5*j);
    only([[400,380],[612,380],[612,690],[597,690],[597,667],[570,656],[545,645],[534,641],[505,645],[491,652],[487,665],[400,665]],()=>{const h=(a<1?.5:1)*j;for(const[X,H,w,k,c,q]of[[535,112,30,0,'255,104,34',.85],[562,128,25,2,'255,104,34',.85],[507,70,19,4,'255,110,40',.75],[556,92,19,1,'255,176,70',.95],[534,80,20,3,'255,176,70',.9],[546,56,17,5,'255,238,176',1]])flame(X,672,(H+30)*h,w*mix(.6,1,h),t,k,c,q);for(let i=0;i<7;i++){const u=cl((t-.2-i*.05)/1.1);if(u<=0||u>=1)continue;x.fillStyle=`rgba(255,190,90,${1-u})`;x.beginPath();x.arc(512+i*10+sin(t*9+i)*7,600-u*(90+i*17)*(a<1?.6:1),1.8,0,TAU);x.fill()}});x.restore()}}]},
'10':{cue:{arrive:['birds'],1:['bicycle'],3:['bicycle'],meet:['birds','bicycle']},H:770,art:0,all:[
  {k:'bicycle',n:'A bicycle goes past',d:4.2,less:'Every other time',draw:t=>{const s=112,X=mix(-130,910,t/4.2),d=(X+130)/s;shade(X,794,s*.9);at(X,794,s,()=>cyclist(d*1.25,d/.35))}},
  {k:'birds',n:'Birds overhead',d:9.5,less:'Two birds, not five',draw:(t,a)=>{x.fillStyle='#2c3350';const u=t/9.5;[[0,0,17],[-56,22,15],[-50,-28,15],[-112,42,14],[-106,-46,14]].slice(0,a<1?2:5).forEach(([dx,dy,s],i)=>{const g=ez(.25,.7,sin(t*1.1+i*2));bird(mix(-30,900,u)+dx,mix(262,118,u)+dy*(1-u*.3)+sin(t*1.6+i*1.7)*5,s*mix(1.1,.86,u),t*15+i*1.9,g,-.16+cos(t*1.6+i*1.7)*.05)})}}]},
'11':{cue:{},H:912,art:1,all:[
  {k:'bulb',n:'The bulb sways',q:1,less:'Half as far',draw:(t,a)=>{piece('under');const d=a*1.5*(sin(t*1.5)*.8+sin(t*.93)*.35);x.save();x.globalCompositeOperation='lighter';swing('glow',403,64,d);x.restore();swing('bulb',403,64,d)}},
  {k:'clothes',n:'The clothes move on the rails',q:1,less:'Half as far',draw:(t,a)=>{piece('underc');for(const[k,o]of[['ra',0],['rb',2.1]])cloth(k,664,u=>a*.021*(sin(t*1.05-u*3.4-o)*.75+sin(t*.63-u*2.1-o)*.45))}},
  {k:'moths',n:'Moths circle the bulb',q:1,less:'One moth, not three',draw:(t,a)=>{for(let i=0;i<(a<1?1:3);i++){const w=[1.9,-1.55,2.3][i],p=t*w+i*2.1,r=[46,64,34][i]*(1+.28*sin(t*1.3+i*4)),X=403+cos(p)*r+sin(t*5.1+i)*5,Y=346+sin(p*1.13)*r*.62+sin(t*6.7+i*2)*5,f=abs(sin(t*21+i)),s=[5.2,4.4,4][i],n=1-cl((Math.hypot(X-403,Y-346)-26)/75);x.save();x.translate(X,Y);x.rotate(sin(p)*.7);x.fillStyle=`rgb(${mix(120,250,n)|0},${mix(112,214,n)|0},${mix(120,160,n)|0})`;for(const q of[-1,1]){x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(q*s*1.3*mix(.35,1,f),-s*1.2,q*s*1.35*mix(.35,1,f),-s*.1);x.quadraticCurveTo(q*s*.8*mix(.35,1,f),s*.8,0,s*.45);x.fill()}x.fillStyle='#3b2c33';x.beginPath();x.ellipse(0,.4,s*.16,s*.55,0,0,TAU);x.fill();x.restore()}}}]},
'12':{cue:{meet:['waiter'],ok:{3:['waiter']}},H:860,art:1,all:[
  {k:'lanterns',n:'The lanterns sway',q:1,less:'Half as far',draw:(t,a)=>{piece('under');const L=[['r4',712,120,2.4],['r3',735,50,1.7],['r2',768,-60,1],['l5',357,205,4.4],['l4',311,100,3.4],['l3',252,16,2.5],['l2',171,-30,1.5],['l1',69,-150,.4]];for(const[k,X,Y,o]of L)swing(k,X,Y,a*(k<'m'?.95:.7)*(sin(t*1.2-o)*.8+sin(t*.77-o*1.3)*.35))}},
  {k:'waiter',n:'A waiter crosses',d:5.6,less:'Only now and then',draw:(t,a,p,n)=>{const m=101,X=mix(860,310,t/5.6);// behind the booths, the lamps on them and the wall on the left
    only([[357,420],[780,420],[780,664],[597,664],[597,672],[581,672],[581,683],[563,683],[563,699],[521,699],[521,760],[510,760],[510,662],[414,662],[402,668],[357,668]],()=>at(X,726,m,()=>waiter(t*6.6,[1,0,2,0,3,0,4,0][n%8])))}}]}};

let up=false,turn=0,where=null,line=[],oks=0,nth={},wt=0,C,L0,id='',B='',place='',on={},amt={},solo=null,ev=null,raf=0,last=0,t0=0,still=matchMedia('(prefers-reduced-motion:reduce)'),ready=Promise.resolve();
const pic=n=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=B+n});
const here=i=>!i.at||i.at.includes(place);
const paint=(S,f)=>{if(where)place=where();x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,C.width,C.height);const list=[];
  for(const i of L0.all){if(!here(i))continue;if(i.q){if(solo?solo==i.k:on[i.k]!==false)list.push([i,S])}else if(ev&&ev.i==i)list.push([i,f])}
  // what's cut out goes on first, people next, then what hangs in front of them
  list.sort((a,b)=>(a[0].over?2:a[0].q&&a[0].k!='rain'&&a[0].k!='steam'?0:1)-(b[0].over?2:b[0].q&&b[0].k!='rain'&&b[0].k!='steam'?0:1));for(const[i,t]of list){x.save();i.draw(t,amt[i.k]||1,place,turn);x.restore()}return list.length};
const tick=now=>{raf=0;if(!up||!L0||still.matches||document.hidden)return;const S=now/1000;if(ev&&!ev.t0)ev.t0=S;const f=ev?S-ev.t0:0;
  if(ev&&f>=ev.i.d){const e=ev;ev=null;e.ok(1)}
  // 60 a second only while something crosses; 30 is plenty for a slow sway
  if(ev||now-last>30){last=now;const n=paint(S,f);if(!n&&!ev){clearTimeout(wt);wt=setTimeout(wake,300);return}}raf=requestAnimationFrame(tick)};
const wake=()=>{if(!raf)raf=requestAnimationFrame(tick)};document.addEventListener('visibilitychange',wake);still.addEventListener&&still.addEventListener('change',()=>{if(still.matches&&x){x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,C.width,C.height)}wake()});
return{V,still,
  start:(canvas,lesson,base='a/',w=null)=>{C=canvas;where=w;oks=0;line=[];canvas.hidden=false;up=false;for(const k in V[lesson]?.cue||{})for(const i of[].concat(V[lesson].cue[k]).flat())if(typeof i=='string')nth[i]??=floor(Math.random()*8);id=lesson;L0=V[id];B=base;ev=null;if(!L0){C.hidden=true;return Promise.resolve()}C.width=780;C.height=L0.H;x=C.getContext('2d');A=ART[+id]||{};puffs=puffs||mkPuffs();
    const W={'05':['case'],'07':['coat','pack']}[id]||[];ready=Promise.all([L0.art?pic(`life${+id}.webp`).then(i=>sheet=i):0,...W.map(k=>pic(`w-${k}.png`).then(i=>P[k]=i))]).then(()=>{if(id==lesson){up=true;wake()}});return ready},
  at:p=>{if(p!=place){place=p;if(ev&&!here(ev.i)){const e=ev;ev=null;e.ok(0)}}wake()},
  play:(k,n=0)=>{turn=n;const i=L0.all.find(i=>i.k==k);if(ev){const e=ev;ev=null;e.ok(0)}if(still.matches||!i||i.q||!here(i))return Promise.resolve(0);return new Promise(ok=>{ev={i,ok};wake()})},
  // the app says what moment it is; this plays what belongs there and answers how long it takes, in milliseconds
  cue:m=>{if(!L0||still.matches)return 0;let l=L0.cue[m]||[];if(m=='ok')l=(L0.cue.ok||{})[++oks]||[];l=l.map(i=>[].concat(i)).filter(([k,p=1])=>Math.random()<p).map(i=>i[0]);if(!l.length||line.length&&m!='open')return 0;line.push(...l);const run=line;
    if(!ev&&run.length==l.length)(async()=>{while(run.length&&run==line){const k=run[0];await LIFE.play(k,nth[k]=(nth[k]??-1)+1);if(run!=line)return;run.shift();if(run.length)await new Promise(r=>setTimeout(r,900))}})();return l.reduce((a,k)=>a+L0.all.find(i=>i.k==k).d*1000,0)},
  // you've walked out to meet them: what's moving finishes, nothing new starts
  hold:()=>{line.length=Math.min(1,line.length)},
  end:()=>{line=[];if(ev){const e=ev;ev=null;e.ok(0)}},
  stop:()=>{if(ev){const e=ev;ev=null;e.ok(0)}wake()},
  solo:k=>{solo=k;wake()},set:(k,v)=>{on[k]=v>0;amt[k]=v||1;wake()},
  // any moment, for photographs
  frame:(k,t,S=0,n=0)=>{turn=n;const i=L0.all.find(i=>i.k==k);cancelAnimationFrame(raf);raf=-1;const o=solo;ev=i&&!i.q?{i,ok(){}}:null;if(i&&i.q)solo=k;paint(i&&i.q?t:S,t);solo=o;ev=null}}
})();
