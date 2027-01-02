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
 '06':dict(set=dict(bg='w6.jpg',px=N['06']['px']),who=dict(desk='wf6.webp',shut='w6s.jpg',full=['wl-full.webp',N['wanglan']['h'],N['wanglan']['feet']],head=62,lean=1,fade=0),view=N['06'])}
# what the page's own controls need: the old crop's width, how much closer the live app walks up to the place, places to switch between, a door
UI={'02':dict(q=1,z=.275),'03':dict(q=1),'04':dict(q=1,places=[['w04','rank','Taxi rank'],['w04b','right','China Hotel'],['w04c','wrong','Hello Hotel']]),'05':dict(q=N['05']['q']),'06':dict(q=N['06']['q'],door=1,min=85,max=110)}
# ---------- Lessons 13 to 24, set before anyone is cut out. NEW holds what each needs on top of its lesson file; the files themselves aren't touched. Pictures and numbers: art_13_24.py
M=json.loads((P/'a/numbers-13-24.json').read_text())
def who(pic,cross=None,**k):
    '''one flat picture of someone: where it sits in the player's box, how far down their eyes are (in the open they're level with the horizon), or what meets the counter'''
    n=M.get(pic,{});return dict(img='',pic=pic+('.webp' if n else '.png'),plain=1,under=16,**({'box':n['box'],'head':n['head']} if n else {}),**({'cross':cross or n['eye']} if cross or n else {}),**k)
def view(n,**k):return dict(s=1,w=1,q=1,ar=M[n]['ar'],**k)
def rects(n,m):return {k:[x,round(y*(1688/780)*M[n]['ar'],2),w,round(h*(1688/780)*M[n]['ar'],2)] for k,(x,y,w,h) in m.items()}      # the lesson files measure from a picture 780 x 1688 with the painting at the top
S13={'去超市':[58,27,23,24],'去商店':[81,31,19,27],'去饭店':[0,33,20,23],'去饭店后边':[21,38,14,14]};S14={'去医院':[0,20,37,35],'去书店':[67,23,33,21],'去商店':[61,45,39,16]}
WL=dict(pic='wl-body.png',img='',plain=1,head=60);T3=['lm','wl','dr'];B19=M['w19']['back']
# modes: what the buttons over the sliders switch to: [the turn it starts at, what's already been said, who's at the table]
NEW={'13':dict(set=dict(bg='w13.jpg',map=rects('w13',S13)),view=view('w13'),who=who('p13',back=M['w13']['back']),modes=dict(talk=['hi13'],tap=['wcgo',dict(wc='super')])),
 '14':dict(set=dict(bg='w14.jpg',map=rects('w14',S14)),view=view('w14'),who=who('p14',back=M['w14']['back'],point='p14p.webp'),modes=dict(stand=['tea14'],point=['side',dict(way='left')],tap=['walk',dict(li='left')])),
 '15':dict(set=dict(bg='w15.jpg'),view=view('w15'),who=who('p15',330,back=M['w15']['back'],desk='wf15.webp'),modes=dict(_=['where15'])),
 '16':dict(set=dict(bg='w16.jpg'),view=view('w16'),who=who('p16',back=M['w16']['back']),modes=dict(_=['time']),clock=24.5*M['w16']['part']),
 '17':dict(set=dict(bg='w17.jpg'),view=view('w17'),who=dict(at=[50,M['w17']['back']*100+4]),modes=dict(_=['trip']),screen=dict(pic='pln.webp',x=205/1088,y=915/1952*M['w17']['part'],w=680/1088,h=452/1952*M['w17']['part'],ratio=680/452,nat=[1520/1600,761/1520,323.6/1600,32/1600,546/1600])),
 '18':dict(set=dict(bg='w18.jpg',places=dict(street='w18.jpg',super='w18.jpg',shop='w18.jpg',hosp='w18.jpg')),view=view('w18'),who=who('p18a',back=M['w18']['back']),people=dict(sa=who('p18a',back=M['w18']['back']),sb=who('p18b',back=M['w18']['back'])),modes=dict(sa=['help'],sb=['time18'])),
 '19':dict(set=dict(bg='w19.jpg'),view=view('w19'),who=dict(desk='wf19.webp',back=B19,cross=330),people=dict(lm={k:v for k,v in who('pln').items() if k!='cross'},wl=WL,dr=dict(pic='dr-body.png',img='',plain=1,head=8)),modes=dict(lm=['also19',{},T3],wl=['tease19',{},T3],dr=['taxi19',{},T3])),
 '20':dict(set=dict(bg='w19.jpg'),view=view('w19'),who=dict(WL,desk='wf19.webp',back=B19),modes=dict(_=['howmany20'])),
 '21':dict(set=dict(bg='w19.jpg'),view=view('w19'),who=dict(WL,desk='wf19.webp',back=B19),modes=dict(_=['job21'])),
 '22':dict(set=dict(bg='w22.jpg'),view=view('w22'),who=dict(WL,back=M['w22']['back'],cross=138,fade=0),modes=dict(_=['like']),sign=['电影院',34,round(28*M['w22']['part'],2),33,round(7*M['w22']['part'],2)]),
 '23':dict(set=dict(bg='w23.jpg'),view=view('w23'),who=who('pln',230,back=M['w23']['back'],desk='wf23.webp'),modes=dict(start=['wrong'],open=['wrong']),walk=json.loads((HERE/'walk/walk.json').read_text())),
 '24':dict(hall=1,who=dict(pic='body.png',plain=1,soft='74%,transparent 88%'),people=dict(lm=dict(pic='body.png',plain=1,soft='74%,transparent 88%'),wl=dict(WL,fade=0),nc=who('pnc')),modes=dict(lm=['well'],wl=['study'],nc=['areyou']))}
SET.update({'13':('The waitress on her day off',125,100),'14':('The teahouse owner',120,100),'15':('The ticket clerk',100,100),'16':('The cook, travelling',110,100),'17':('Li Ming calls you in the library',100,100),'18':('Two strangers at night',0,100),'19':('Dinner for four',0,100),
 '20':('Wang Lan at dinner',115,100),'21':('Wang Lan at dinner',115,100),'22':('Wang Lan at the cinema',115,100),'23':('Li Ming at your door',105,100),'24':('The last night',0,121)})
# pick: [mode, button, its size in the database, what it starts at]. sk, wk: where a size is saved, if it isn't s<lesson> or w<lesson>. see: places that can go off the sides, [name, left %, width %].
# reach: how far a hand, cage or umbrella goes from the middle of the person, in the player's box
see=lambda m,t:[[t[k],v[0],v[2]] for k,v in m.items()]
UI.update({'13':dict(pick=[['talk','Talking'],['tap','Tapping']],see=see(S13,{'去超市':'Supermarket','去商店':'Small shop','去饭店':'Restaurant','去饭店后边':'Park gate'})),
 '14':dict(pick=[['stand','Standing'],['point','Pointing'],['tap','Tapping']],see=see(S14,{'去医院':'Hospital','去书店':'Bookshop','去商店':'Shop'}),reach=dict(stand=['The cage',179],point=['His hand',228],tap=['His hand',228])),
 '18':dict(pick=[['sa','Woman','s18a',115],['sb','Man','s18b',115]],reach=dict(sa=['Her umbrella',179],sb=['His umbrella',178])),
 '19':dict(pick=[['lm','Li Ming','s19l',100],['wl','Wang Lan','s19w',100],['dr','Driver','s19d',100]]),'20':dict(sk='s20',wk='w20',also='Same sizes as Lesson 21'),'21':dict(sk='s20',wk='w20',also='Same sizes as Lesson 20'),
 '23':dict(pick=[['start','The start'],['open','At the door']],still=['start','Tap “Open the door”, then set his size'],sk='s23b',wk='w23b'),'22':dict(see=[['Moon poster',12.5,13],['Boat poster',75.5,13.5]]),'24':dict(pick=[['lm','Li Ming','s24l',125],['wl','Wang Lan','s24w',115],['nc','Newcomer','s24n',115]])})
page=(R/'lesson.html').read_text()
for n in(22,23,24):                     # the player doesn't load these yet
    if f'lesson{n}.js' not in page:page=page.replace(f'<script src="lesson{n-1}.js"></script>',f'<script src="lesson{n-1}.js"></script>\n<script src="lesson{n}.js"></script>')
def swap(a,b):
    global page
    assert page.count(a)==1,(page.count(a),a[:60]);page=page.replace(a,b)
# flat pictures: who.pic in who.box, and a pointing one
swap("if(e.className&&WHO.plain)continue;","if(!e.className&&WHO.pic){e.src='a/'+WHO.pic;if(WHO.box)px(e,WHO.box);if(!WHO.desk)e.style.maskImage=e.style.webkitMaskImage=`linear-gradient(#000 ${WHO.soft||'86%,transparent 98%'})`;continue}if(e.className&&WHO.plain)continue;")
swap("i.src=i.getAttribute('src').replace('a/','a/'+P.img);","if(P.pic){if(i.className)i.removeAttribute('src');else{i.src='a/'+P.pic;if(P.box)px(i,P.box)}}else i.src=i.getAttribute('src').replace('a/','a/'+P.img);")
swap("br.querySelector('img').src=`a/${WHO.img}${d?'point':'body'}.png`","br.querySelector('img').src=WHO.pic?'a/'+(d?WHO.point:WHO.pic):`a/${WHO.img}${d?'point':'body'}.png`")
# each person's own size
swap("...((RAW.spots||{})[place]||{}).view}","...((RAW.spots||{})[place]||{}).view,...(window.__ps&&person&&window.__ps[person]?{s:window.__ps[person]}:{})}")
# tapping places, and a voice with no face, worked out from the whole picture instead of the old crop
swap("bw=W0+150,bh=bw*1688/780;","V=NEW[ID]?RAW.view:0,bw=V?W0*V.w:W0+150,bh=V?bw/V.ar:bw*1688/780;")
swap("if(WHO.none)root('--px',-pw*(WHO.at[0]/100-.5)+'px');","if(WHO.none){const d=pw*(WHO.at[0]/100-.5),c=NEW[ID]?Math.max((W0-pw)/2,Math.min((pw-W0)/2,-d)):-d;root('--px',c+'px');if(NEW[ID])PX=c+d}")
# a tall bubble mustn't cover a face on a laptop
swap("WHO.none?Math.min(0,Math.max(H-bh,(H-tilt)*.55-bh*WHO.at[1]/100))","WHO.none?Math.min(0,Math.max(H-bh,(H-tilt)*.55-bh*WHO.at[1]/100,NEW[ID]&&NEW[ID].screen?sa()+62+bub.offsetHeight-bh*(WHO.at[1]-4)/100:-1e4))")
swap("else if(V.q){const Y=","else if(WHO.none&&NEW[ID])by=Math.min(0,Math.max(H-bh,by));else if(V.q){const Y=")
js=re.findall(r'<script src="([\w/]+\.js)"></script>\n?',page);(O/'app.js').write_text('\n;'.join((R/f).read_text() for f in js))
for f in js:page=page.replace(f'<script src="{f}"></script>','')
page=re.sub(r'<link rel="(?:manifest|icon|apple-touch-icon)"[^>]*>','',page)
i=page.index('<script>');pre='<script src="app.js"></script><script>const SZ='+json.dumps(SET)+',NEW='+json.dumps(NEW,ensure_ascii=False)+',OLD='+json.dumps(OLD)+''';for(const l in SZ){const L=LESSONS[l],n=+l,z=SZ[l],o=OLD[l];L.scene={arrive:[],meet:[],cut:L.parts.map(()=>[])};L.frames=0;
if(NEW[l]){const N=NEW[l];Object.assign(L,N.set);L.view={...N.view};Object.assign(L.who,N.who);for(const k in N.people||{})Object.assign(L.people[k],N.people[k]);if(N.hall){const H=LESSONS['01'];L.bg=H.bg;L.glass=H.glass;L.sky=H.sky;L.view={...H.view}}
for(const t of L.turns)for(const v of[t,...Object.values(t.v||{})])if(v.tray)v.tray=v.tray.filter(p=>!/^i(19|23)-/.test(p));continue}
if(o){Object.assign(L,o.set);if(o.who)Object.assign(L.who,o.who);L.view={...o.view};for(const p in o.spots||{})L.spots[p]={...L.spots[p],...o.spots[p]}}
else{if(l!='01'){L.bg='w'+n+'.jpg';L.glass=0}L.view={...L.view,s:z[1]/100,w:z[2]/100};if(l!='01')L.view.ar=z[3];if(z[4])Object.assign(L.who,{desk:'wf'+n+'.webp',back:z[4]})}}
window.__fast=14;window.__noLife=1;document.documentElement.style.setProperty('--st','59px');document.documentElement.style.setProperty('--sb','0px')</script><style>#me{padding-bottom:8px!important}</style>'''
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
for f in('glass2.png','glass3.png','glass1.webp','bg1.jpg'):shutil.copy(R/'a'/f,O/'a')
(O/'walk').mkdir()
for f in(HERE/'walk').glob('*.webp'):shutil.copy(f,O/'walk')      # Lesson 23's walk to the door
(O/'fonts').mkdir()
for f in(R/'fonts').glob('*.woff2'):shutil.copy(f,O/'fonts'/f.name)
(O/'index.html').write_text((HERE/'shell.html').read_text().replace('/*SET*/',json.dumps({l:[*z[:3],UI.get(l,{})] for l,z in SET.items()},ensure_ascii=False)))
fs=[str(p.relative_to(O)) for p in sorted(O.rglob('*')) if p.is_file()];print(len(fs),round(sum((O/f).stat().st_size for f in fs)/1e6,1),'MB')
