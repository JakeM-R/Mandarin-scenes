"""python3 workshop/sizing/build.py OUT PICS: the sizing check. It's the real player, with sliders over it, so what Jake sees is what ships.
PICS/a holds the new pictures: w7.jpg (the whole place), wf7.webp (its counter), and any new people. SET below says which lesson uses what."""
import sys,re,json,pathlib,shutil
R=pathlib.Path(__file__).resolve().parents[2];O=pathlib.Path(sys.argv[1]);P=pathlib.Path(sys.argv[2]);shutil.rmtree(O,ignore_errors=True);(O/'a').mkdir(parents=True)
# name, size to start at, picture width to start at (100 is the whole picture, the width of the screen), shape, where the counter's back edge is
SET={'01':('Li Ming at the airport',100,168,.5628,None),'07':('The stallholder',105,100,.5574,.605),'08':('The teahouse owner',120,115,.5574,.5625),'09':('The cook',110,115,.5574,.5389),'10':('Li Ming at breakfast',105,115,.5574,.5419),'11':('The stallholder at night',105,100,.5625,.6538),'12':('The waitress',105,110,.5574,.6081)}
HEAD={'07':80,'08':171,'09':172,'11':80};MATCH={'01':168}
page=(R/'lesson.html').read_text()
js=re.findall(r'<script src="([\w/]+\.js)"></script>\n?',page);(O/'app.js').write_text('\n;'.join((R/f).read_text() for f in js))
for f in js:page=page.replace(f'<script src="{f}"></script>','')
page=re.sub(r'<link rel="(?:manifest|icon|apple-touch-icon)"[^>]*>','',page)
i=page.index('<script>');pre='<script src="app.js"></script><script>const SZ='+json.dumps(SET)+''',HD='''+json.dumps(HEAD)+''';for(const l in SZ){const L=LESSONS[l],n=+l,z=SZ[l];L.bg='w'+n+'.jpg';L.frames=0;L.glass=0;L.scene={arrive:[],meet:[],cut:L.parts.map(()=>[])};L.view={s:z[1]/100,w:z[2]/100,ar:z[3]};if(z[4])Object.assign(L.who,{desk:'wf'+n+'.webp',back:z[4]});if(HD[l]){L.who.head=HD[l]/2;L.who.mute=1}}
window.__fast=14;document.documentElement.style.setProperty('--st','59px');document.documentElement.style.setProperty('--sb','0px')</script><style>#me{padding-bottom:8px!important}</style>'''
page=page[:i]+pre+page[i:]
a=page.index('const read=()=>');b=page.index('\n',a)
page=page[:a]+"const read=()=>({name:'Jake',call:'n-jake',country:'au',hotel:'r245',words:'Both',speed:'Natural',runs:[],L:{},quiet:2,finished:ALL.filter(x=>x<ID)});"+page[b:]
page=re.sub(r"const save=\(\)=>\{.*?\n","const save=()=>{};\n",page,count=1)
# inside the player's own script, where it can reach what it needs
k="if('serviceWorker'in navigator)";assert page.count(k)==1
page=page.replace(k,'''{// straight to the conversation, then hand over: the buttons are real
if(WHO.mute)document.head.append(Object.assign(document.createElement('style'),{textContent:'.e,.m{display:none}'}));
const wait=(f,ms=60)=>new Promise(r=>{const t=setInterval(()=>{const x=f();if(x){clearInterval(t);r(x)}},ms)});
(async()=>{const l=document.querySelectorAll('#list button');(l[l.length-1]||document.querySelector('#go .go')).click();(await wait(()=>document.querySelector('#me .go'))).click();
 await wait(()=>!$('li').classList.contains('off')&&!$('li').classList.contains('walk')&&document.querySelector('#me button'));window.__fast=1;fit(1);parent.postMessage({ready:ID},'*')})();
addEventListener('message',e=>{const d=e.data;if(d&&d.view){Object.assign(RAW.view,d.view);if(d.now){const s=document.createElement('style');s.textContent='#pan,#desk,.li,#bub{transition:none!important}';document.head.append(s);fit(1);requestAnimationFrame(()=>requestAnimationFrame(()=>s.remove()))}else fit(1)}})}
if(0)''')
(O/'lesson.html').write_text(page)
used=page+(O/'app.js').read_text()
for n in SET:
    for f in(f'w{int(n)}.jpg',f'wf{int(n)}.webp'):
        if (P/'a'/f).exists():shutil.copy(P/'a'/f,O/'a'/f)
for b in('','st-','to-','ck-','lm-','sn-','wt-'):
    for x in('body','eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5'):
        f=f'{b}{x}.png';q=P/'a'/f
        if x=='body' or b in('','lm-','wt-'):shutil.copy(q if q.exists() else R/'a'/f,O/'a'/f)
(O/'fonts').mkdir()
for f in(R/'fonts').glob('*.woff2'):shutil.copy(f,O/'fonts'/f.name)
(O/'index.html').write_text((pathlib.Path(__file__).parent/'shell.html').read_text().replace('/*SET*/',json.dumps(SET,ensure_ascii=False)))
fs=[str(p.relative_to(O)) for p in sorted(O.rglob('*')) if p.is_file()];print(len(fs),round(sum((O/f).stat().st_size for f in fs)/1e6,1),'MB')
