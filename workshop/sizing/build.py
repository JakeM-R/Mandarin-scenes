"""python3 workshop/sizing/build.py OUT PICS: the sizing check. It's the real player, with sliders over it, so what Jake sees is what ships.
PICS/a holds the new pictures: w7.jpg (the whole place), wf7.webp (its counter), and any new people. SET below says which lesson uses what.
Lessons 2 to 6 were live before this page, with cropped pictures: OLD says how to get from that crop to the whole picture. Their pictures come from workshop/art/whole_1_6.py."""
import sys,re,json,pathlib,shutil
HERE=pathlib.Path(__file__).resolve().parent;R=HERE.parents[1];O=pathlib.Path(sys.argv[1]);P=pathlib.Path(sys.argv[2]);shutil.rmtree(O,ignore_errors=True);(O/'a').mkdir(parents=True)
# name, size to start at, picture width to start at (100 is the whole picture, the width of the screen; 0 is as the live app has it), shape, where the counter's back edge is
SET={'01':('Li Ming at the airport',125,121,.5628,None),'02':('Li Ming on the way out',100,0),'03':('The desk woman',100,0),'04':('The driver',100,0),'05':('The hotel’s owner',100,0),'06':('Wang Lan',100,0),
 '07':('The stallholder',115,100,.5574,.605),'08':('The teahouse owner',120,100,.5574,.5625),'09':('The cook',110,108,.5574,.5389),'10':('Li Ming at breakfast',100,116,.5574,.5419),'11':('The stallholder at night',115,108,.5625,.6538),'12':('The waitress',125,113,.5574,.6081)}
N=json.loads((P/'a/numbers.json').read_text())
E=lambda x,y,n:f"{x}% {round((N[n]['o']+y/100*N[n]['L'])*100,2)}%"      # a point on the old crop, on the whole picture
pl=lambda n:dict(N[n],back=N[n]['o']+.4*N[n]['L'])
OLD={'02':dict(set=dict(bg='w2.jpg',origin=f"75% {round(49*N['02']['end'],2)}%"),view=N['02']),
 '03':dict(set=dict(bg='w3.jpg'),who=dict(desk='wf3.webp'),view=dict(q=1),bands=N['03']),
 '04':dict(set=dict(bg='w4.jpg',places=dict(rank='w4.jpg',right='w4b.jpg',wrong='w4c.jpg'),rides=0,pics=dict(china=['w4b.jpg',75,420+92*780/720,230],hello=['w4c.jpg',410,200+65*780/720,300])),view=pl('w4'),
   spots=dict(rank=dict(view=pl('w4')),right=dict(view=pl('w4b'),taxi=['w-taxi4b.webp',E(51.4,38.4,'w4b')]),wrong=dict(view=pl('w4c'),taxi=['w-taxi4c.webp',E(38.2,37.9,'w4c'),'w-taxi4c-away.webp']))),
 '05':dict(set=dict(bg='w5.jpg'),who=dict(desk='wf5.webp'),view=N['05']),
 '06':dict(set=dict(bg='w6.jpg',px=N['06']['px']),who=dict(desk='wf6.webp',shut='w6s.jpg',legs='wl-legs.webp',fade=0),view=N['06'],dark=['d6.webp','df6.webp'])}
# what the page's own controls need: the old crop's width, how much closer the live app walks up to the place, places to switch between, a door
UI={'02':dict(q=1,z=.275),'03':dict(q=1),'04':dict(q=1,places=[['w04','rank','Taxi rank'],['w04b','right','China Hotel'],['w04c','wrong','Hello Hotel']]),'05':dict(q=N['05']['q']),'06':dict(q=N['06']['q'],door=1,max=125)}
page=(R/'lesson.html').read_text()
js=re.findall(r'<script src="([\w/]+\.js)"></script>\n?',page);(O/'app.js').write_text('\n;'.join((R/f).read_text() for f in js))
for f in js:page=page.replace(f'<script src="{f}"></script>','')
page=re.sub(r'<link rel="(?:manifest|icon|apple-touch-icon)"[^>]*>','',page)
i=page.index('<script>');pre='<script src="app.js"></script><script>const SZ='+json.dumps(SET)+',OLD='+json.dumps(OLD)+''';for(const l in SZ){const L=LESSONS[l],n=+l,z=SZ[l],o=OLD[l];L.scene={arrive:[],meet:[],cut:L.parts.map(()=>[])};L.frames=0;
if(o){Object.assign(L,o.set);if(o.who)Object.assign(L.who,o.who);L.view={...o.view};for(const p in o.spots||{})L.spots[p]={...L.spots[p],...o.spots[p]}}
else{L.bg='w'+n+'.jpg';L.glass=0;L.view={s:z[1]/100,w:z[2]/100,ar:z[3]};if(z[4])Object.assign(L.who,{desk:'wf'+n+'.webp',back:z[4]})}}
// Lesson 1's planes, moved from the old crop to the whole hall, and long enough to cross all of it
{const L=LESSONS['01'];L.glass='g1.webp';for(const k in L.sky){const j=L.sky[k],f=([x,y])=>[x*.8207+44.75,y*.8207+.4],a=f(j.from),b=f(j.to),w=j.w*.8207,at=x=>[x,a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])];L.sky[k]={...j,w,from:at(-w-10),to:at(800),ms:j.ms*(810+w)/(b[0]-a[0])}}}
window.__fast=14;document.documentElement.style.setProperty('--st','59px');document.documentElement.style.setProperty('--sb','0px')</script><style>#me{padding-bottom:8px!important}</style>'''
page=page[:i]+pre+page[i:]
a=page.index('const read=()=>');b=page.index('\n',a)
page=page[:a]+"const read=()=>({name:'Jake',call:'n-jake',country:'au',hotel:'r245',words:'Both',speed:'Natural',runs:[],L:{},quiet:2,finished:ALL.filter(x=>x<ID)});"+page[b:]
page=re.sub(r"const save=\(\)=>\{.*?\n","const save=()=>{};\n",page,count=1)
# inside the player's own script, where it can reach what it needs
k="if('serviceWorker'in navigator)";assert page.count(k)==1
page=page.replace(k,(HERE/'inside.js').read_text()+'if(0)')
(O/'lesson.html').write_text(page)
used={f.name for f in(P/'a').iterdir() if f.suffix in('.jpg','.webp')}
for f in used:shutil.copy(P/'a'/f,O/'a'/f)
for b in('','dw-','dr-','ho-','wl-','st-','to-','ck-','lm-','sn-','wt-'):
    for x in('body','eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5'):shutil.copy(R/'a'/f'{b}{x}.png',O/'a')
for f in('glass2.png','glass3.png'):shutil.copy(R/'a'/f,O/'a')
(O/'fonts').mkdir()
for f in(R/'fonts').glob('*.woff2'):shutil.copy(f,O/'fonts'/f.name)
(O/'index.html').write_text((HERE/'shell.html').read_text().replace('/*SET*/',json.dumps({l:[*z[:3],UI.get(l,{})] for l,z in SET.items()},ensure_ascii=False)))
fs=[str(p.relative_to(O)) for p in sorted(O.rglob('*')) if p.is_file()];print(len(fs),round(sum((O/f).stat().st_size for f in fs)/1e6,1),'MB')
