// node workshop/test/lessons_13_15.js: what check_lessons.js doesn't check, for Lessons 13 to 15. Run that one too.
// Words against the course plan, no answer with two outcomes, every version playable, every place on the map, his hand, what she reads back, and the number of recordings.
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'../..');global.window=global;
for(const f of['countries.js',...Array.from({length:15},(x,i)=>`lesson${String(i+1).padStart(2,'0')}.js`)])eval(fs.readFileSync(path.join(R,f),'utf8'));
let bad=0;const no=(...a)=>{bad++;console.log(...a)};const norm=s=>s.replace(/[，。！？…]/g,'');
// the word lists from the course plan. 前 and 边 are taught as 前边, 左 as 左边 and so on, because that's how they're said
const PLAN={'13':'请问 在 这儿 前边 超市 洗手间 那儿 里 后边 商店','14':'怎么 这边 那 医院 书店 知道 左边 右边 上边 下边 那边','15':'火车 坐 今天 明天 下午 回 来 回来 车 上午 时候 上海 北京'};
const SAY={'13':'请问 在 这儿 前边 超市 洗手间','14':'怎么 这边 那 医院 书店 知道 左边 右边','15':'火车 坐 今天 明天 下午 回 来'};
const BACK={'13':'房间 号 四 三 天 钱 九 要 八 人 热 饺子 辣 鸡蛋 早上 包子 件','14':'这儿 前边 洗手间 超市 件 一下 便宜 贵 衣服 小 看 买 两 七 多少 六 可以','15':'知道 怎么 左边 医院 右边 那 这边 书店 杯 喝 冷 不要 茶 水 热 和 一下'};
const known=id=>new Set(['好','不','们','李明','王兰',...Object.keys(LESSONS).filter(i=>i<=id).flatMap(i=>LESSONS[i].words.map(w=>w[0]))]);
const spell=(t,K)=>{const m={0:1};for(let i=0;i<t.length;i++)if(m[i])for(let n=1;n<6;n++)if(K.has(t.slice(i,i+n)))m[i+n]=1;return m[t.length]};
const solve=(k,T)=>!k||T.some((t,i)=>k.startsWith(t)&&solve(k.slice(t.length),T.filter((_,j)=>j!=i)));
let total=0;
for(const id of['13','14','15']){const L=LESSONS[id],K=known(id),upto=Object.keys(LESSONS).filter(i=>i<=id),gl=Object.assign({'你':1,'我':1,'叫':1,'是':1,'不是':1,'什么':1,'名字':1,'吗':1},...upto.map(i=>LESSONS[i].gl)),py=Object.assign({},...upto.map(i=>LESSONS[i].py)),clips=Object.assign({},...upto.map(i=>LESSONS[i].clips)),en=Object.assign({},...upto.map(i=>LESSONS[i].en));
  const said=new Set(),ch=(w,t)=>spell(norm(t),K)||no(id,w,'uses a word not taught yet:',t),clip=c=>{said.add(c);clips[c]||no(id,'no line',c)},load=new Set([...Object.keys(L.clips),...(L.uses||[])]);
  const place=(w,p)=>L.map&&L.map[p]||no(id,w,'not on the map',p);
  if(L.words.map(w=>w[0]).join(' ')!=PLAN[id])no(id,'words differ from the plan',L.words.map(w=>w[0]).join(' '));
  for(const[z,p]of L.words)py[z]==p||no(id,'two spellings',z,p,py[z]);
  for(const[k,c]of Object.entries(L.clips)){ch(k,c.t);L.says[k.replace(/-s$/,'')]||no(id,'no English for',k)}
  for(const P of L.parts)for(const b of P.beats||[]){for(const w of[...(b.line||[]),...(b.tiles||[])])ch(P.t,w);if(b.line&&!en[b.line.join('')])no(id,'no English',b.line.join(''));
    if(b.k=='fill')for(const w of b.tiles)gl[w]||no(id,P.t,'no meaning for the tile',w);
    [b.c,b.then,...(b.r||[]).map(x=>x[0])].filter(Boolean).forEach(clip);if(P.again&&b.c)no(id,'no voice in From memory',b.c);
    if(b.k=='place'){place(P.t,b.a);for(const p in b.see)place(P.t,p);if(Object.keys(b.see).sort().join()!=Object.keys(L.map).filter(p=>p!=b.a).sort().join())no(id,P.t,'something to say for every wrong place',b.a)}
    if(b.tg){let t=norm(clips[b.then].t),n=0;while(t){const k=[5,4,3,2].map(i=>t.slice(0,i)).find(x=>py[x])||t[0];n++;t=t.slice(k.length)}n==b.tg.length||no(id,P.t,'meanings do not match words',b.then,n,b.tg.length)}}
  for(const t of L.turns){const seen={},V=t.v?Object.entries(t.v):[['',t]],reach=new Set(V.filter(([,v])=>!v.later).map(x=>x[0])),next={};
    for(const[k,r]of Object.entries(t.r)){for(const x of k.split('|')){if(seen[x])no(id,t.id,'two outcomes for',x);seen[x]=1;en[x]||no(id,t.id,'no English',x);if(V.some(([,v])=>solve(x,v.tiles||t.tiles)))ch(t.id,x)}
      for(const[vk,q]of[['',r],...Object.entries(r.v||{})]){(q.say||[]).forEach(clip);if(vk&&!t.v[vk])no(id,t.id,'no such version',vk);if(q.then){t.v[q.then]||no(id,t.id,'goes nowhere',q.then);(next[vk]=next[vk]||[]).push(q.then)}if(q.quiet&&q.ok)no(id,t.id,'quiet and right',k.slice(0,20))}}
    for(let i=0;i<4;i++)for(const k of[...reach])(next[k]||[]).concat(next['']||[]).forEach(x=>reach.add(x));
    for(const[k,v]of V){if(!reach.has(k))no(id,t.id,'never played',k);v.ask.flat().forEach(clip);if(t.near||v.near)place(t.id,t.near||v.near);if(v.slip)v.slip.forEach(x=>ch(t.id,x[0]));
      if(t.tap){for(const p in L.map){const r=t.r[p]&&(t.r[p].v?t.r[p].v[k]:t.r[p]);if(!r)no(id,t.id,k,'nothing happens at',p);else if(!r.ok&&!r.see)no(id,t.id,k,'wrong place with nothing there',p)}if(Object.keys(L.map).filter(p=>t.r[p].v[k].ok).length!=1)no(id,t.id,k,'needs one right place')}
      for(const g of v.good){const key=Object.keys(t.r).find(q=>q.split('|').includes(norm(g))),r=key&&(t.r[key].v?t.r[key].v[k]:t.r[key]);if(!r||!r.ok)no(id,t.id,k,'a good answer that is not right:',g);solve(norm(g),v.tiles||t.tiles)||no(id,t.id,k,'cannot build',g)}}}
  for(const c of L.fin)clip(c);for(const c of said)if(!load.has(c)&&!/^name/.test(c))no(id,'line used but not loaded',c);
  for(const c in L.clips)if(!said.has(c)&&!/-what$/.test(c))no(id,'line never said',c);for(const c of L.uses||[])if(!said.has(c)&&!/-what$/.test(c))no(id,'reused but never said',c);
  const all=L.turns.flatMap(t=>[t.tiles,...Object.values(t.v||{}).map(v=>v.tiles||[])]).flat(),mem=L.parts.flatMap(P=>P.again?P.beats.flatMap(b=>b.ok):[]).join(' '),conv=L.turns.flatMap(t=>Object.values(t.v||{'':t}).flatMap(v=>v.good)).join(' ');
  for(const w of SAY[id].split(' '))all.includes(w)||w=='回'&&conv.includes('回来')||no(id,'new word not in the conversation',w);
  total+=Object.keys(L.clips).length;
  console.log(id,'recordings:',Object.keys(L.clips).length,'| comes back but not said by you:',BACK[id].split(' ').filter(w=>!mem.includes(w)&&!conv.includes(w)).join(' ')||'none')}
// Lesson 14: his hand is wrong three times in four, on both the lines that send you somewhere
for(const[t,f]of[['side',()=>'right'],['walk',(v)=>/医院/.test(v.good[0])?'left':'right']]){const v=Object.entries(LESSONS['14'].turns.find(x=>x.id==t).v).filter(([k])=>!/s$/.test(k)),ok=v.filter(([,x])=>x.point==f(x)).length;ok/v.length==.25||no('14',t,'his hand is right',ok,'times in',v.length)}
// Lesson 15: every mistake she can make differs from the plan, putting it right always gets the right booking, and agreeing gets the ticket she said
{const L=LESSONS['15'],t=L.turns.find(x=>x.id=='read'),RIGHT='明天上午去上海明天下午回来';for(const[k,v]of Object.entries(t.v)){const heard=norm(L.clips[v.ask[0][0]].t).replace('是吗',''),yes=t.r['是|是谢谢|是是'].v[k];if((heard==RIGHT)!=!!yes.ok)no('15','right and wrong are mixed up',k);const slip=L.turns.find(x=>x.id=='dream').v[yes.set.ticket].slip.map(x=>x[0]).join('');if(slip!=heard.replace('不回来',''))no('15','the ticket differs from what she said',k,slip,heard)}
  for(const[x,r]of Object.entries(t.r))if(r.v)for(const[k,q]of Object.entries(r.v))if(q.then=='fixed'&&norm(L.clips[t.v[k].ask[0][0]].t).startsWith(RIGHT))no('15','puts right what was right',x,k)}
console.log('recordings in all:',total);console.log(bad?bad+' problems':'all good');
