// node workshop/test/check_lessons.js: (-v also lists answers that can't be built from the tiles) every accepted answer can be built from its tiles, every clip exists, every word has pinyin.
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'../..');global.window=global;
for(const f of['countries.js',...fs.readdirSync(R).filter(f=>/^lesson\d+\.js$/.test(f)).sort()])eval(fs.readFileSync(path.join(R,f),'utf8'));
let bad=0;const no=(...a)=>{bad++;console.log(...a)};
const solve=(k,T)=>!k||T.some((t,i)=>k.startsWith(t)&&solve(k.slice(t.length),T.filter((_,j)=>j!=i)));
const silent=new Set(),ids=Object.keys(LESSONS).sort(),py={},clips={},en={};
for(const id of ids){const L=LESSONS[id];Object.assign(py,L.py);Object.assign(clips,L.clips);Object.assign(en,L.en);
  const word=w=>/^\{/.test(w)||py[w]||no(id,'no pinyin',w),clip=c=>/[{!]/.test(c)||(clips[c]?fs.existsSync(path.join(R,'a',c+'.mp3'))||silent.add(c):no(id,'no such line',c));
  const norm=s=>s.replace(/[，。！？]/g,'');
  for(const P of L.parts)for(const b of P.beats||[]){[b.c,b.then,b.model].filter(Boolean).forEach(clip);(b.r||[]).forEach(x=>clip(x[0]));(b.tiles||[]).concat(b.line||[],b.k=='fill'?b.ok:[]).forEach(word);
    if(b.k=='free')for(const k of b.ok){solve(k,b.tiles)||no(id,'cannot build',k);en[k]||no(id,'no English',k)}
    if(b.k=='fill'){const T=[...(b.pre||[]),...b.tiles];solve(b.ok.join(''),T)||no(id,'cannot fill',b.ok.join(''));en[b.ok.join('')]||no(id,'no English',b.ok.join(''))}
    if(b.g&&b.c&&clips[b.c]){let t=norm(clips[b.c].t),n=0;while(t){const k=[5,4,3,2,1].map(i=>t.slice(0,i)).find(x=>py[x])||t[0];n++;t=t.slice(k.length)}n==b.g.length||no(id,'meanings do not match words',b.c,n,b.g.length)}}
  for(const t of L.turns){t.tiles.forEach(word);const AT=[t.tiles,...Object.values(t.v||{}).map(v=>v.tiles).filter(Boolean)];const V=t.v?Object.values(t.v):[t];for(const v of V){v.ask.flat().forEach(clip);for(const g of v.good){t.pay&&/块$/.test(norm(g))||solve(norm(g),v.tiles||t.tiles)||no(id,t.id,'cannot build',g);en[norm(g)]||no(id,'no English',g);Object.keys(t.r).some(k=>k.split('|').includes(norm(g)))||no(id,t.id,'not accepted',g)}}
    for(const k in t.r){for(const x of k.split('|')){if(!en[x])no(id,t.id,'no English',x);if(!(t.pay&&/块$/.test(x))&&!AT.some(T=>solve(x,T)))process.argv.includes('-v')&&console.log('note:',id,t.id,'never happens',x)}for(const r of[t.r[k],...Object.values(t.r[k].v||{})])(r.say||[]).forEach(clip)}}
}
for(const c of COUNTRIES)for(const p of'ck')fs.existsSync(path.join(R,'a',`${p}-${c[0]}.mp3`))||no('no clip',p,c[0]);
// Lessons 7 on: what's carried from one turn to the next, what's on the counter, money, and words used before they're taught
const D=['','一','二','三','四','五','六','七','八','九'],zh=n=>(n>19?D[Math.floor(n/10)]:'')+(n>9?'十':'')+D[n%10];
const known=new Set(['好','不']),pic=(id,l)=>(l||[]).forEach(p=>fs.existsSync(path.join(R,'a',p+'.png'))||missing.add(p+'.png')),missing=new Set();
const cut=t=>{const o=[];while(t){const k=[5,4,3,2,1].map(i=>t.slice(0,i)).find(x=>py[x])||t[0];o.push(k);t=t.slice(k.length)}return o};
const OLD={'李明':1,'王兰':1,'杰克':1,'马克':1,'安娜':1,'汤姆':1,'艾玛':1,'丽莎':1};
for(const id of ids){const L=LESSONS[id];for(const w of L.words||[])known.add(w[0]);if(id<'07')continue;
  // a word counts as taught if it's in a words list, or is made only of taught words
  const taught=w=>/^[{}N]+$/.test(w)||OLD[w]||known.has(w)||[...w].every(c=>known.has(c)),chars=(where,t)=>cut(t.replace(/[，。！？]/g,'')).forEach(w=>taught(w)||no(id,where,'not taught yet:',w));
  for(const[k,c]of Object.entries(L.clips))chars(k,c.t);
  for(const P of L.parts)for(const b of P.beats||[]){pic(id,b.tray);pic(id,b.served);(b.tiles||[]).concat(b.line||[]).forEach(w=>chars(P.t,w));if(b.k=='pay'&&L.clips[b.c].t!=zh(b.sum)+'块。'&&!L.clips[b.c].t.startsWith(zh(b.sum)+'块一个'))no(id,'wrong amount',b.c,b.sum);if(P.again&&b.c)no(id,'practice rounds use Li Ming, so no voice in From memory',b.c)}
  const saved={};for(const t of L.turns){const vs=t.v||{};
    for(const w of t.tiles)chars(t.id,w);pic(id,t.tray);
    if(t.pick){const ks=[].concat(t.pick).map(k=>[...(saved[k]||no(id,t.id,'nothing saves',k)||[])]).reduce((a,l)=>a.flatMap(x=>l.map(y=>x===null?''+y:x+'.'+y)),[null]);for(const k of ks)if(!vs[k]&&!t.only)no(id,t.id,'no version for',k)}
    for(const v of Object.values(vs))pic(id,v.tray);
    const mine=new Set();for(const k in t.r)for(const s of k.split('|')){if(mine.has(s))no(id,t.id,'listed twice',s);mine.add(s)}
    for(const k in t.r)for(const[vk,r]of[['',t.r[k]],...Object.entries(t.r[k].v||{})]){if(vk&&!vs[vk])no(id,t.id,'answer for a version that is not there',vk,k.split('|')[0]);if(r.then&&!vs[r.then])no(id,t.id,'goes nowhere',r.then);if(r.quiet&&r.ok)no(id,t.id,'quiet and right',k);for(const f in r.set||{})(saved[f]=saved[f]||new Set()).add(''+r.set[f]);pic(id,r.tray)}
    // every version can be finished, and what the hints suggest is right there
    for(const[vk,v]of t.v?Object.entries(vs):[['',t]])for(const g of v.good){const k=g.replace(/[，。！？]/g,''),x=Object.entries(t.r).find(([p])=>p.split('|').includes(k)),r=x&&(x[1].v?x[1].v[vk]:x[1]);if(!r||!r.ok)no(id,t.id,vk,'good answer not marked right:',g)}
    if(t.keep)saved[t.keep]=new Set(Object.keys(vs).filter(k=>!vs[k].later))}}
if(silent.size)no('not recorded yet:',silent.size,'lines:',[...silent].join(' '));
if(missing.size)no('no picture',[...missing].join(' '));
console.log(bad?bad+' problems':'all good');
