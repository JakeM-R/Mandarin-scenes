// Lesson 4's taxi rides, drawn on a 780 x 1688 canvas. frame(t, route) draws any moment. Made from workshop/cutscene/index.html, which has the notes and a test page;
// the one difference is that the passing lamp post is a gradient, because Safari has no canvas blur
window.RIDE4=c=>{
const x=c.getContext('2d'),W=780,H=1688;let st;const R=s=>()=>(s=(s*16807)%2147483647)/2147483647;
// the window: top, bottom, and a pillar on the right (behind you)
const T=270,B=1130,mk=(w,h)=>{const e=document.createElement('canvas');e.width=w;e.height=h;return e};
const K=1.46,GY=B-672*K+34;                    // street size; its road runs just under the sill
const win=()=>{x.beginPath();x.moveTo(-60,T+70);x.quadraticCurveTo(-50,T+8,40,T+4);x.lineTo(560,T);x.quadraticCurveTo(668,T+2,690,T+110);x.lineTo(742,B-60);x.quadraticCurveTo(748,B,690,B);x.lineTo(-60,B);x.closePath()};
const sky=(()=>{const e=mk(2400,520),g=e.getContext('2d'),r=R(77);for(const[n,col,lit,y0]of[[30,'#17315f','#6f7fa0',60],[22,'#132a54','#d9ab72',150]]){let X=-20;for(let i=0;i<n&&X<2400;i++){const w=54+r()*70,h=(520-y0)*(.45+r()*.55),y=520-h;g.fillStyle=col;g.strokeStyle='#0c1c3c';g.lineWidth=2;g.fillRect(X,y,w,h);g.strokeRect(X,y,w,h);if(r()>.6){g.beginPath();g.moveTo(X+w/2,y);g.lineTo(X+w/2,y-34);g.stroke();g.fillStyle='#e0604c';g.beginPath();g.arc(X+w/2,y-34,2.6,0,7);g.fill()}
  for(let b=y+12;b<510;b+=14)for(let a=X+9;a<X+w-10;a+=12)if(r()>.72){g.fillStyle=lit;g.globalAlpha=.25+r()*.6;g.fillRect(a,b,6,7)}g.globalAlpha=1;X+=w+6+r()*46}}return e})();
const drops=(()=>{const r=R(5),o=[];for(let i=0;i<95;i++)o.push({x:r()*740,y:T+10+r()*(B-T-30),r:2.2+Math.pow(r(),3)*9});return o})();
const runs=(()=>{const r=R(31),o=[];for(let i=0;i<9;i++)o.push({x:r()*700,y:T+r()*500,t:r()*9,v:90+r()*120,r:5+r()*4});return o})();
let light=[];const ready=(async()=>{st=new Image();st.src='a/cs-street.webp';await st.decode();const e=mk(1584,1),g=e.getContext('2d',{willReadFrequently:true});g.drawImage(st,0,400,1584,190,0,0,1584,1);const d=g.getImageData(0,0,1584,1).data;for(let i=0;i<1584;i++)light.push([d[i*4],d[i*4+1],d[i*4+2]]);for(let i=0;i<1584;i++){const o=[0,0,0];let n=0;for(let k=-210;k<=210;k+=3){const m=Math.exp(-((k/85)**2)),q=light[(i+k+1584)%1584];n+=m;for(let c=0;c<3;c++)o[c]+=q[c]*m}soft.push(o.map(v=>v/n))}})();
const scene=mk(W,H),sx=scene.getContext('2d');
const lamp=(t,n)=>{const p=2.9,k=((t+1.1)%p)/p;return -500+k*2300};      // street lamps, close by, quicker than the shops
const outside=t=>{const g=sx.createLinearGradient(0,T,0,B);g.addColorStop(0,'#0c2650');g.addColorStop(.6,'#1c4482');g.addColorStop(1,'#2a4f8c');sx.fillStyle=g;sx.fillRect(0,0,W,H);
  const f=t*26;for(const o of[-2400,0,2400])sx.drawImage(sky,o+f-300,GY+20);
  sx.drawImage(st,X0(t),GY,1584*K,672*K);
  const l=lamp(t);if(l>-120&&l<W+120){const p=sx.createLinearGradient(l-19,0,l+19,0);p.addColorStop(0,'rgba(10,18,38,0)');p.addColorStop(.38,'rgba(10,18,38,.95)');p.addColorStop(.62,'rgba(10,18,38,.95)');p.addColorStop(1,'rgba(10,18,38,0)');sx.fillStyle=p;sx.fillRect(l-19,T-20,38,B-T+40)}};
const LEN=5.4,X0=t=>{const w=1584*K;return 748-w+(w-756)*Math.min(1,t/LEN)};   // one pass: right end first, left end last, nothing twice
const soft=[];const at=(p,t)=>soft[Math.max(0,Math.min(1583,Math.floor((p-X0(t))/K)))];
const draw=t=>{outside(t);x.fillStyle='#080b16';x.fillRect(0,0,W,H);
  // inside of the door, lit by whatever is going past
  const lx=lamp(t),[r,g,b]=at(690,t);
  let q=x.createLinearGradient(0,B,0,H);q.addColorStop(0,'#1a2036');q.addColorStop(.3,'#12172a');q.addColorStop(1,'#080b16');x.fillStyle=q;x.fillRect(0,B-40,W,H-B+40);
  q=x.createLinearGradient(0,0,0,B);q.addColorStop(0,'#080b16');q.addColorStop(.25,'#12172a');q.addColorStop(.8,'#141a2f');q.addColorStop(1,'#1a2036');x.fillStyle=q;x.fillRect(0,0,W,B);
  x.lineWidth=3;x.strokeStyle='#070a14';x.beginPath();x.moveTo(-10,T-92);x.lineTo(610,T-98);x.quadraticCurveTo(742,T-90,762,T+60);x.lineTo(800,B-150);x.stroke();
  x.lineWidth=3;x.strokeStyle='#070a14';x.lineCap='round';
  x.fillStyle='#161c30';x.beginPath();x.moveTo(-20,1290);x.lineTo(520,1282);x.quadraticCurveTo(590,1284,584,1330);x.quadraticCurveTo(578,1372,510,1374);x.lineTo(-20,1384);x.closePath();x.fill();x.stroke();   // armrest
  x.fillStyle='#0e1323';x.beginPath();x.roundRect(120,1302,210,40,18);x.fill();x.stroke();
  x.beginPath();x.moveTo(-20,1190);x.lineTo(W,1180);x.stroke();
  x.fillStyle='#1c233a';x.beginPath();x.roundRect(612,1226,112,34,17);x.fill();x.stroke();                     // handle
  x.save();x.globalCompositeOperation='lighter';for(let p=0;p<W;p+=6){const[r,g,b]=at(p,t),k=Math.max(0,Math.min(1,(Math.max(r,g,b)-58)/90));if(!k)continue;q=x.createLinearGradient(0,B,0,B+330);q.addColorStop(0,`rgba(${r|0},${g|0},${b|0},${.42*k})`);q.addColorStop(.4,`rgba(${r|0},${g|0},${b|0},${.13*k})`);q.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=q;x.fillRect(p,B,6,330)}
  q=x.createRadialGradient(lx,B-60,20,lx,B-60,520);q.addColorStop(0,'rgba(240,170,95,.26)');q.addColorStop(1,'rgba(240,170,95,0)');x.fillStyle=q;x.fillRect(0,T-240,W,H);x.restore();
  // the view, then the glass
  x.save();win();x.clip();x.drawImage(scene,0,0);
  for(const o of drops)bead(o.x,o.y,o.r);
  for(const o of runs){const u=(t+o.t)%9;if(u>3.4)continue;const e=u<.5?0:(u-.5),y=o.y+e*o.v+Math.sin(e*5)*3,X=o.x+e*o.v*.55;x.strokeStyle='rgba(190,212,240,.13)';x.lineWidth=o.r*.9;x.beginPath();x.moveTo(o.x,o.y);x.quadraticCurveTo(o.x+(X-o.x)*.35,o.y+(y-o.y)*.6,X,y);x.stroke();bead(X,y,o.r)}
  q=x.createLinearGradient(0,T,520,B);q.addColorStop(0,'rgba(150,180,225,.10)');q.addColorStop(.35,'rgba(150,180,225,.02)');q.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=q;x.fillRect(0,T,W,B-T);
  q=x.createLinearGradient(0,T,0,T+90);q.addColorStop(0,'rgba(5,8,18,.6)');q.addColorStop(1,'rgba(5,8,18,0)');x.fillStyle=q;x.fillRect(0,T,W,90);x.restore();
  win();x.lineWidth=16;x.strokeStyle='#0a0e1b';x.stroke();x.lineWidth=3;x.strokeStyle=`rgba(${90+r*.5|0},${100+g*.4|0},${130+b*.3|0},.5)`;win();x.stroke()};
const bead=(X,Y,r)=>{x.save();x.beginPath();x.ellipse(X,Y,r,r*1.12,0,0,7);x.clip();const z=r*9;x.translate(X,Y);x.scale(-1,-1);x.globalAlpha=.9;x.drawImage(scene,Math.max(0,X-z),Math.max(T,Y-z),z*2,z*2,-r*1.1,-r*1.2,r*2.2,r*2.4);x.restore();
  x.lineWidth=1;x.strokeStyle='rgba(6,12,28,.55)';x.beginPath();x.ellipse(X,Y,r,r*1.12,0,0,7);x.stroke();x.fillStyle='rgba(225,236,250,.75)';x.beginPath();x.arc(X-r*.35,Y-r*.42,Math.max(.8,r*.17),0,7);x.fill()};

const load=async n=>{const e=new Image();e.src='a/'+n;await e.decode();return e};let P={};const all=(async()=>{await ready;for(const n of['cs-bridge.jpg','bg4b.jpg','bg4c.jpg','taxi4b.png','taxi4c.png'])P[n]=await load(n)})();
const ease=(a,b,t)=>{t=Math.max(0,Math.min(1,(t-a)/(b-a)));return t*t*(3-2*t)};
const cab=mk(150,80),cg=cab.getContext('2d');(()=>{const g=cg;g.lineWidth=2;g.strokeStyle='#07101f';g.lineJoin='round';
  g.fillStyle='#24513f';g.beginPath();g.moveTo(8,62);g.lineTo(8,44);g.quadraticCurveTo(10,38,24,37);g.lineTo(40,35);g.lineTo(112,35);g.lineTo(136,39);g.quadraticCurveTo(142,42,142,62);g.closePath();g.fill();g.stroke();
  g.fillStyle='#d9b98c';g.beginPath();g.moveTo(40,36);g.lineTo(56,18);g.lineTo(100,18);g.lineTo(114,36);g.closePath();g.fill();g.stroke();
  g.fillStyle='#1b2947';g.beginPath();g.moveTo(47,35);g.lineTo(59,22);g.lineTo(75,22);g.lineTo(75,35);g.closePath();g.fill();g.beginPath();g.moveTo(79,35);g.lineTo(79,22);g.lineTo(97,22);g.lineTo(107,35);g.closePath();g.fill();
  g.fillStyle='#ffe3a0';g.fillRect(68,9,20,8);g.strokeRect(68,9,20,8);g.fillStyle='#ffe9b8';g.fillRect(8,45,7,8);g.fillStyle='#ff5a44';g.fillRect(136,44,6,9);
  g.fillStyle='#090d18';for(const X of[33,117]){g.beginPath();g.arc(X,62,10,0,7);g.fill()}})();
const bridge=(t,back)=>{const e=P['cs-bridge.jpg'],z=(1688/1376)*(1.02+.012*t),u=768*z,tx=back?25+138*t:745-138*t;           // tx: the taxi, going left in the far lane
  const cam=Math.max(W-u,Math.min(0,-(u-W)*(back?ease(-.6,4.8,t):1-ease(-.6,4.8,t))));x.save();x.translate(cam,-(1376*z-1688)*.62);x.scale(z,z);x.drawImage(e,0,0);
  // the river moves
  for(let y=975;y<1376;y+=3){const k=Math.min(1,(y-975)/60),a=(Math.sin(y*.19+t*2.3)+.6*Math.sin(y*.47-t*3.1))*k*2.4;x.drawImage(e,0,y,768,3,a-3,y,774,3.4)}
  const glow=(X,Y,r,c,a)=>{const q=x.createRadialGradient(X,Y,0,X,Y,r);q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(1,`rgba(${c},0)`);x.fillStyle=q;x.fillRect(X-r,Y-r,2*r,2*r)};
  // the taxi goes behind the tower and the rail
  x.save();x.beginPath();x.rect(0,0,371,865);x.rect(397,0,400,865);x.clip();const s=.17;if(back){x.translate(tx,0);x.scale(-1,1);x.translate(-tx,0)}
  const q=x.createLinearGradient(tx-26,0,tx-8,0);q.addColorStop(0,'rgba(255,226,160,0)');q.addColorStop(1,'rgba(255,226,160,.5)');x.fillStyle=q;x.beginPath();x.moveTo(tx-8,861);x.lineTo(tx-27,858.5);x.lineTo(tx-27,865);x.closePath();x.fill();
  x.drawImage(cab,tx-75*s,866-72*s,150*s,80*s);x.globalCompositeOperation='lighter';glow(tx+.5,857,6,'255,214,130',.5);glow(tx-9,862,5.5,'255,232,180',.8);glow(tx+9,862,4.5,'255,70,50',.6);x.restore();
  x.globalCompositeOperation='lighter';for(let i=0;i<32;i++){const Y=1000+i*3.6,X=tx+Math.sin(i*.9+t*4)*2.2;x.save();x.translate(X,Y);x.scale(1,.75);glow(0,0,7,'255,205,130',.13*(1-i/32));x.restore()}
  // a few windows and warning lights blink
  const r=R(9);for(let i=0;i<26;i++){const X=415+r()*340,Y=715+r()*130,p=r()*7;if(Math.sin(t*1.1+p)>.55){x.fillStyle='rgba(255,220,150,.5)';x.fillRect(X,Y,2.4,2)}}
  for(const[X,Y]of[[625,587],[678,552],[714,549],[728,556],[84,681],[143,702]])glow(X,Y,9,'255,80,60',.35+.35*Math.sin(t*3+X));x.restore();const v=x.createLinearGradient(0,0,0,H)};
// pulling up, then a turn to the hotel's sign, where the lesson takes over.
// Hello Hotel: it pulls in from beside you. China Hotel: it's already there and only rolls its last bit, very slowly
const STOP={b:2.9,c:2.3},TURN={b:[3.4,5.6],c:[2.2,4.1]},pull=(t,e)=>{const c4=e=='c',bg=P[c4?'bg4c.jpg':'bg4b.jpg'],tx=P[c4?'taxi4c.png':'taxi4b.png'],a=c4?150:-120,b=c4?-150:150,S=1080,Z=S*1688/780;
  const X=(W-S)/2+a+(b-a)*ease(...TURN[e],t),Y=-104,u=Math.min(1,t/STOP[e]),k=c4?1+2.4*Math.pow(1-u,2.2):1-.1*(1-u)*(1-u),d=t-STOP[e],dip=d>0&&d<.9?Math.sin(d*9)*Math.exp(-d*5)*2.2:0;
  const ox=X+S*(c4?.382:.514),oy=Y+Z*(c4?.379:.384);x.drawImage(bg,X,Y,S,Z);x.save();x.translate(ox,oy);x.scale(k,k);x.translate(-ox,-oy);x.drawImage(tx,X,Y+dip,S,Z);x.restore();
  const g=x.createLinearGradient(0,1180,0,H);g.addColorStop(0,'rgba(11,14,26,0)');g.addColorStop(.55,'rgba(11,14,26,.86)');g.addColorStop(1,'#0b0e1a');x.fillStyle=g;x.fillRect(0,1180,W,H-1180)};
// The big hotel is over the river, the little one isn't. Which shots play depends on where you're coming from and going to
const LONG={bridge:4,window:5.4,hello:5,china:6};
const ROUTES={hello:['bridge','hello'],back:['bridge','window','china'],china:['window','china']};   // rank to big hotel; big hotel to little one; rank to little hotel
const long=r=>ROUTES[r].reduce((a,k)=>a+LONG[k],0);
const frame=(t,r)=>{let k,q=t,L;for(k of ROUTES[r]){L=LONG[k];if(q<L)break;q-=L}q=Math.min(q,L);let f=0;x.setTransform(1,0,0,1,0,0);
  if(k=='bridge'){bridge(q,r=='back');f=Math.max(1-q/.6,(q-(L-.35))/.35)}
  else if(k=='window'){draw(q);f=Math.max(1-q/.35,(q-(L-.4))/.4)}
  else{pull(q,k=='hello'?'c':'b');f=1-q/.45}
  if(f>0){x.fillStyle=`rgba(5,7,14,${Math.min(1,f)})`;x.fillRect(0,0,W,H)}};
return{ready:all,frame,long,pull:r=>long(r)-LONG[r=='hello'?'hello':'china']}};
