// node workshop/test/lessons_10_12.js: what check_lessons.js doesn't check, for Lessons 10 to 12. Run that one too.
// No word before it's taught, no answer with two different outcomes, every version reachable, bills that add up, and the number of recordings.
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'../..');global.window=global;
// Lessons 7 to 9 come from their branch until they're merged
const get=f=>fs.existsSync(path.join(R,f))?fs.readFileSync(path.join(R,f),'utf8'):require('child_process').execSync('git show origin/lessons-7-9-writing:'+f,{cwd:R,maxBuffer:1e7}).toString();
for(const f of['countries.js',...Array.from({length:12},(x,i)=>`lesson${String(i+1).padStart(2,'0')}.js`)])eval(get(f));
let bad=0;const no=(...a)=>{bad++;console.log(...a)};const norm=s=>s.replace(/[，。！？…]/g,'');
// the word lists from the course plan
const PLAN={'07':'六 七 八 九 十 多少 钱 个 两 要 块','08':'喝 茶 水 想 热 冷 不要 和 杯 牛奶','09':'吃 面条儿 饺子 好吃 太 辣 没有 米饭 菜 有点儿 非常','10':'早上 包子 鸡蛋 喜欢 大 早饭 水果 我们 都 吧','11':'买 贵 便宜 衣服 件 小 看 一下 可以 好看 百','12':''};
const known=id=>new Set(['好','不','们','李明','王兰','{N}','{C}',...Object.keys(LESSONS).filter(i=>i<=id&&i<'07').flatMap(i=>LESSONS[i].words.map(w=>w[0])),...Object.keys(PLAN).filter(i=>i<=id).flatMap(i=>PLAN[i].split(' ').filter(Boolean))]);
const spell=(t,K)=>{const m={0:1};for(let i=0;i<t.length;i++)if(m[i])for(let n=1;n<6;n++)if(K.has(t.slice(i,i+n)))m[i+n]=1;return m[t.length]};
const solve=(k,T)=>!k||T.some((t,i)=>k.startsWith(t)&&solve(k.slice(t.length),T.filter((_,j)=>j!=i)));
const BASE=['你','我','叫','是','不是','什么','名字','吗','{N}'],THINGS=new Set();
for(const id of['10','11','12']){const L=LESSONS[id],K=known(id),gl=Object.assign({},...Object.keys(LESSONS).filter(i=>i<=id).map(i=>LESSONS[i].gl)),clips=Object.assign({},...Object.values(LESSONS).map(l=>l.clips));
  const ch=(w,t)=>spell(norm(t),K)||no(id,w,'uses a word not taught yet:',t),clip=c=>c=='name!'||clips[c]||no(id,'no line',c),put=l=>(l||[]).forEach(x=>THINGS.add(x)),said=new Set();
  if(L.words.map(w=>w[0]).join(' ')!=PLAN[id])no(id,'word list differs from the plan',L.words.map(w=>w[0]).join(' '));
  for(const[k,c]of Object.entries(L.clips)){ch(k,c.t);L.says[k.replace(/-s$/,'')]||no(id,'no English for',k)}
  for(const P of L.parts)for(const b of P.beats||[]){put(b.tray);put(b.served);for(const w of[...(b.line||[]),...(b.tiles||[])])ch(P.t,w);if(b.k=='free')b.ok.forEach(x=>ch(P.t,x));
    if(b.k=='fill')for(const w of b.tiles)gl[w]||BASE.includes(w)||no(id,P.t,'no meaning for the tile',w);
    for(const c of[b.c,b.then,...(b.r||[]).map(x=>x[0])].filter(Boolean)){clip(c);said.add(c)}
    if(P.again&&b.c)no(id,'no voice in From memory',b.c);
    if(b.tg&&b.then){const py=Object.assign({},...Object.keys(LESSONS).filter(i=>i<=id).map(i=>LESSONS[i].py));let t=clips[b.then].t,n=0;while(t){if(/[，。！？…]/.test(t[0])){t=t.slice(1);continue}const k=[5,4,3,2].map(i=>t.slice(0,i)).find(x=>py[x])||t[0];n++;t=t.slice(k.length)}n==b.tg.length||no(id,P.t,'meanings do not match words',b.then,n,b.tg.length)}}
  for(const t of L.turns){put(t.tray);const seen={},saves={},V=t.v?Object.entries(t.v):[['',t]],used=new Set(V.filter(([,v])=>!v.later).map(x=>x[0]));
    for(const[k,r]of Object.entries(t.r)){for(const x of k.split('|')){if(seen[x])no(id,t.id,'two outcomes for',x);seen[x]=1;const could=V.some(([,v])=>solve(x,v.tiles||t.tiles));if(could)ch(t.id,x)}
      for(const[vk,q]of[['',r],...Object.entries(r.v||{})]){[...(q.say||[]),...(q.any||[]).flat()].forEach(c=>{clip(c);said.add(c)});put(q.tray);if(q.then){t.v&&t.v[q.then]||no(id,t.id,'no version',q.then);used.add(q.then)}if(vk&&!t.v[vk])no(id,t.id,'answer for a version that is not there',vk);if(q.quiet&&q.ok)no(id,t.id,'quiet and right',k.slice(0,20));Object.assign(saves,q.set)}}
    if(t.pick)V.forEach(([k,v])=>v.later||used.add(k));if(['check','bill'].includes(t.id))V.forEach(([k])=>used.add(k));
    for(const[k,v]of V){put(v.tray);if(k&&!used.has(k))no(id,t.id,'never played',k);for(const c of v.ask.flat()){clip(c);said.add(c)}
      for(const g of v.good){const key=Object.keys(t.r).find(q=>q.split('|').includes(norm(g))),r=key&&(t.r[key].v?t.r[key].v[k]:t.r[key]);if(!r||!r.ok)no(id,t.id,k,'a good answer that is not right:',g);solve(norm(g),v.tiles||t.tiles)||no(id,t.id,k,'cannot build',g)}
      if(v.slip){const sum=v.slip.reduce((a,x)=>a+x[1],0),less=sum-v.slip.find(x=>!['包子','茶',k.startsWith('noodle')?'面条儿':'饺子'].includes(x[0]))[1],p='p'+k.split('-')[2],num=n=>LESSONS['12'].says[n].match(/\d+/)[0];if(num(v.ask[0][0])!=sum||num(t.v[p].ask[0][0])!=less)no(id,'bill does not add up',k,sum,less)}}}
  L.fin.forEach(c=>{clip(c);said.add(c)});for(const c in L.clips)if(!said.has(c)&&!/what$/.test(c))no(id,'line never said',c);
  // every new word you say has to be sayable in the final conversation, and so do the words that come back
  const all=L.turns.flatMap(t=>[t.tiles,...Object.values(t.v||{}).map(v=>v.tiles||[])]).flat(),mem=L.parts.flatMap(P=>P.again?P.beats.flatMap(b=>b.tiles):[]);
  const NEW={'10':'早上 包子 鸡蛋 喜欢 大','11':'买 贵 便宜 衣服 件 小 看 一下 可以','12':''}[id].split(' ').filter(Boolean),BACK={'10':'面条儿 饺子 好吃 辣 两 七 多少 六 钱 八 个 慢 说 一遍 请 再','11':'鸡蛋 早上 包子 喜欢 会 再见 那个 饭店 一杯 不要 水 面条儿 好吃','12':'七 九 冷 早上 件 衣服 小 买'}[id].split(' ');
  for(const w of NEW)all.includes(w)||no(id,'new word not in the conversation',w);console.log(id,'recordings:',Object.keys(L.clips).length,'| comes back, said by you:',BACK.filter(w=>all.includes(w)||mem.includes(w)).join(' '),'| only heard:',BACK.filter(w=>!all.includes(w)&&!mem.includes(w)).map(w=>w+(Object.values(L.clips).some(c=>c.t.includes(w))?'':' (missing)')).join(' ')||'none')}
console.log('pictures of things:',[...THINGS].sort().join(' '));
console.log(bad?bad+' problems':'all good');
