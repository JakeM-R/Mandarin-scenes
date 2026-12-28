// node workshop/test/check_lessons.js: every accepted answer can be built from its tiles, every clip exists, every word has pinyin.
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'../..');global.window=global;
for(const f of['countries.js',...fs.readdirSync(R).filter(f=>/^lesson\d+\.js$/.test(f)).sort()])eval(fs.readFileSync(path.join(R,f),'utf8'));
let bad=0;const no=(...a)=>{bad++;console.log(...a)};
const solve=(k,T)=>!k||T.some((t,i)=>k.startsWith(t)&&solve(k.slice(t.length),T.filter((_,j)=>j!=i)));
const ids=Object.keys(LESSONS).sort(),py={},clips={},en={};
for(const id of ids){const L=LESSONS[id];Object.assign(py,L.py);Object.assign(clips,L.clips);Object.assign(en,L.en);
  const word=w=>/^\{/.test(w)||py[w]||no(id,'no pinyin',w),clip=c=>/[{!]/.test(c)||(clips[c]&&fs.existsSync(path.join(R,'a',c+'.mp3')))||no(id,'no clip',c);
  const norm=s=>s.replace(/[，。！？]/g,'');
  for(const P of L.parts)for(const b of P.beats||[]){[b.c,b.then,b.model].filter(Boolean).forEach(clip);(b.r||[]).forEach(x=>clip(x[0]));(b.tiles||[]).concat(b.line||[],b.k=='fill'?b.ok:[]).forEach(word);
    if(b.k=='free')for(const k of b.ok){solve(k,b.tiles)||no(id,'cannot build',k);en[k]||no(id,'no English',k)}
    if(b.k=='fill'){const T=[...(b.pre||[]),...b.tiles];solve(b.ok.join(''),T)||no(id,'cannot fill',b.ok.join(''));en[b.ok.join('')]||no(id,'no English',b.ok.join(''))}
    if(b.g&&b.c&&clips[b.c]){let t=norm(clips[b.c].t),n=0;while(t){const k=[5,4,3,2,1].map(i=>t.slice(0,i)).find(x=>py[x])||t[0];n++;t=t.slice(k.length)}n==b.g.length||no(id,'meanings do not match words',b.c,n,b.g.length)}}
  for(const t of L.turns){t.tiles.forEach(word);const AT=[t.tiles,...Object.values(t.v||{}).map(v=>v.tiles).filter(Boolean)];const V=t.v?Object.values(t.v):[t];for(const v of V){v.ask.flat().forEach(clip);for(const g of v.good){solve(norm(g),v.tiles||t.tiles)||no(id,t.id,'cannot build',g);en[norm(g)]||no(id,'no English',g);Object.keys(t.r).some(k=>k.split('|').includes(norm(g)))||no(id,t.id,'not accepted',g)}}
    for(const k in t.r){for(const x of k.split('|')){if(!en[x])no(id,t.id,'no English',x);if(!AT.some(T=>solve(x,T)))console.log('note:',id,t.id,'never happens',x)}for(const r of[t.r[k],...Object.values(t.r[k].v||{})])(r.say||[]).forEach(clip)}}
}
for(const c of COUNTRIES)for(const p of'ck')fs.existsSync(path.join(R,'a',`${p}-${c[0]}.mp3`))||no('no clip',p,c[0]);
console.log(bad?bad+' problems':'all good');
