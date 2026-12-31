"""python3 workshop/life/build.py OUT: a private page where Jake looks at what moves in Lessons 4 to 12 and keeps, lessens or cuts each thing.
It runs the real player with the real places and sizes, so it looks like the app. The app's own files aren't changed. No recordings: it's for looking."""
import sys,re,json,pathlib,shutil
H=pathlib.Path(__file__).resolve().parent;R=H.parents[1];O=pathlib.Path(sys.argv[1]);shutil.rmtree(O,ignore_errors=True);(O/'a').mkdir(parents=True)
L=['%02d'%i for i in range(4,13)]
page=(R/'lesson.html').read_text();js=re.findall(r'<script src="([\w/]+\.js)"></script>\n?',page)
life=(H/'life.src.js').read_text().replace('/*ART*/{}',(H/'art.json').read_text());(O/'life.js').write_text(life)
(O/'app.js').write_text('\n;'.join((R/f).read_text() for f in js))
for f in js:page=page.replace(f'<script src="{f}"></script>','')
page=re.sub(r'<link rel="(?:manifest|icon|apple-touch-icon)"[^>]*>','',page)
i=page.index('<script>');page=page[:i]+'''<script src="app.js"></script><script src="life.js"></script><script>window.__fast=14;if(new URLSearchParams(location.search).get('tall')==1){const s=document.documentElement.style;s.setProperty('--st','59px');s.setProperty('--sb','34px')}</script>'''+page[i:]
k='<img id="shut" alt="" hidden>';assert page.count(k)==1;page=page.replace(k,k+'<canvas id="life" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:auto;pointer-events:none"></canvas>')
a=page.index('const read=()=>');b=page.index('\n',a)
page=page[:a]+"const read=()=>({name:'Jake',call:'n-jake',country:'au',hotel:'r245',words:'Both',speed:'Natural',runs:[],L:{},quiet:2,rides:['hello','back','china'],finished:ALL.filter(x=>x<ID)});"+page[b:]
page,n=re.subn(r"const save=\(\)=>\{.*?\n","const save=()=>{};\n",page,count=1);assert n
k="if('serviceWorker'in navigator)";assert page.count(k)==1
page=page.replace(k,'''{// straight to the conversation, then hand over: the buttons are real
const wait=(f,ms=60)=>new Promise(r=>{const t=setInterval(()=>{const x=f();if(x){clearInterval(t);r(x)}},ms)}),nap=ms=>new Promise(r=>setTimeout(r,ms));
let touched=0,only=null,amt={},round=0,go=0;const seen={};const E=LIFE.V[ID].all,here=()=>ID=='04'?place:ID=='06'?(app.classList.contains('shut')?'shut':'open'):'';
// move between places so each thing can be seen. Stops once he starts answering
const take=async p=>{if(p==here())return;if(ID=='04'){show(p);fit(1)}else app.classList.toggle('shut',p=='shut');LIFE.at(here());await nap(900)};
const post=m=>parent.postMessage(m,'*');
const loop=async()=>{const me=++go;for(;;){let any=0;const rest=!only&&!touched&&E.find(i=>i.q&&i.at&&(amt[i.k]??1));if(rest){await take(rest.at[0]);if(me!=go)return;await nap(7000);if(me!=go)return}for(const i of E){if(i.q)continue;const v=amt[i.k]??1;if(only?i.k!=only:v==0||v<1&&/other/.test(i.less)&&round%2)continue;const w=i.at||[''];if(i.at&&!touched)await take(w[round%w.length]);if(me!=go)return;if(i.at&&!w.includes(here()))continue;any=1;post({now:i.k});await LIFE.play(i.k,seen[i.k]=(seen[i.k]??-1)+1);if(me!=go)return;post({now:''});await nap(only?700:1500);if(me!=go)return}round++;if(!any)await nap(600);if(me!=go)return}};
(async()=>{const l=document.querySelectorAll('#list button');(l[l.length-1]||document.querySelector('#go .go')).click();(await wait(()=>document.querySelector('#me .go'))).click();
 await wait(()=>!$('li').classList.contains('off')&&!$('li').classList.contains('walk')&&document.querySelector('#me .go'));window.__fast=1;fit(1);await LIFE.start($('life'),ID,'a/');LIFE.at(here());me.addEventListener('pointerdown',()=>touched=1,true);setInterval(()=>LIFE.at(here()),400);window.__life=1;post({ready:ID,still:LIFE.still.matches});if(!window.__hold)loop()})();
addEventListener('message',async e=>{const d=e.data;if(!d||!d.life)return;amt=d.life.amt;for(const i of E)LIFE.set(i.k,amt[i.k]??1);if('only'in d.life){only=d.life.only;const i=E.find(i=>i.k==only);LIFE.solo(only);LIFE.stop();if(i&&i.q)LIFE.set(only,amt[only]||1);if(i&&i.at&&!i.at.includes(here()))await take(i.at[0]);loop()}});window.__take=take}
if(0)''')
(O/'lesson.html').write_text(page)
code=page+''.join((R/f'lesson{l}.js').read_text() for l in L)+(R/'ride4.js').read_text()
pics=set(re.findall(r"[\w-]+\.(?:png|jpg|webp)",code))|{x+'.png' for x in re.findall(r"'((?:i\d+)-[a-z0-9]+)'",code)}|{f'w-{k}.png' for k in('case','coat','pack')}
for b in {'','lm-',*re.findall(r"img: '([a-z]+-)'",code)}:pics|={f'{b}{x}.png' for x in('body','eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5')}
for p in pics:
    if (R/'a'/p).exists():shutil.copy(R/'a'/p,O/'a'/p)
for p in(H/'a').glob('life*.webp'):shutil.copy(p,O/'a'/p.name)
shutil.copy(R/'ride4.js',O/'ride4.js');(O/'fonts').mkdir()
for f in(R/'fonts').glob('*.woff2'):shutil.copy(f,O/'fonts'/f.name)
(O/'index.html').write_text((H/'shell.html').read_text())
fs=[str(p.relative_to(O)) for p in sorted(O.rglob('*')) if p.is_file()];json.dump([{'as':f,'path':str((O/f).resolve())} for f in fs],open(O.parent/(O.name+'-files.json'),'w'));print(len(fs),'files',round(sum((O/f).stat().st_size for f in fs)/1e6,1),'MB')
