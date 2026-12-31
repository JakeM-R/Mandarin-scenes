"""python3 workshop/test/play_13_15.py: plays Lessons 13 to 15 from start to finish, right, wrong and in every way that matters.
Add lesson numbers to play only those, and a folder to keep pictures in: play_13_15.py 14 /tmp/shots
They need the player as it will be: lessons-13-15-player.patch. Until it's in lesson.html, this plays them in a scratch copy with it applied.
Stand-in pictures and sound where the real ones are missing. Nothing in the repo is changed."""
import shutil,pathlib,json,re,sys,tempfile,subprocess,random,time
R=pathlib.Path(__file__).resolve().parents[2];T=pathlib.Path(tempfile.mkdtemp())/'app';shutil.copytree(R,T,ignore=shutil.ignore_patterns('.git','art','room','sw.js'))
if 'id="map"' not in (T/'lesson.html').read_text():subprocess.run(['patch','-p1','-i','workshop/lessons-13-15-player.patch'],cwd=T,check=True,capture_output=True)
(T/'sw.js').write_text('');sys.path.insert(0,str(T/'workshop/test'))
for i in '13','14','15':
    s=(T/f'lesson{i}.js').read_text();(T/f'lesson{i}.js').write_text(s.replace("m: ''","m: '0022332200'"))
    names=json.loads(subprocess.run(['node','-e',f"global.window=global;require('{T}/lesson{i}.js');const L=LESSONS['{i}'];console.log(JSON.stringify([...Object.keys(L.clips),...(L.uses||[]),L.noise]))"],capture_output=True,text=True,check=True).stdout)
    for n in names:(T/f'a/{n}.mp3').exists() or shutil.copy(T/'a/t-what.mp3',T/f'a/{n}.mp3')
from PIL import Image
def art(n):
    f=R/f'workshop/art/{n}.webp';return Image.open(f).convert('RGB') if f.exists() else None
for i,n in ('13','l13-street'),('14','l14-hospital-street'),('15','l15-ticket-window'):
    if (T/f'a/bg{i}.jpg').exists():continue
    p=art(n)
    if not p:shutil.copy(T/'a/bg4.jpg',T/f'a/bg{i}.jpg');continue
    h=780*p.height//p.width;p=p.resize((780,h));b=Image.new('RGB',(780,1688));b.paste(p,(0,0));b.paste(p.crop((0,h-(1688-h),780,h)).transpose(Image.FLIP_TOP_BOTTOM),(0,h));b.save(T/f'a/bg{i}.jpg',quality=88)
for k,n in ('wd','l13-waitress-day-off'),('tc','l14-teahouse-owner-cage'),('tcp','l14-teahouse-owner-pointing'),('tk','l15-ticket-clerk'):
    for e in ('body','eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5') if k!='tcp' else ('body',):
        f=T/('a/tc-point.png' if k=='tcp' else f'a/{k}-{e}.png')
        if f.exists():continue
        p=art(n) if e=='body' else None
        if p is None:Image.new('RGBA',(8,8),(0,0,0,0)).save(f) if e!='body' else shutil.copy(T/'a/dr-body.png',f);continue
        from PIL import ImageDraw
        w=p.width;p=p.crop((0,0,w,min(p.height,w*7//6)));q=p.copy();
        for c in ((2,2),(w-3,2),(2,p.height//2),(w-3,p.height//2)):ImageDraw.floodfill(q,c,(255,0,255),thresh=26)
        o=p.convert('RGBA');n=Image.frombytes('L',q.size,bytes(0 if t==(255,0,255) else 255 for t in zip(*[iter(q.tobytes())]*3)));o.putalpha(n);o=o.resize((780,780*o.height//w));c=Image.new('RGBA',(780,910));c.paste(o,(0,910-o.height));c.save(f)
if not (T/'a/front15.png').exists():Image.new('RGBA',(780,1688),(0,0,0,0)).save(T/'a/front15.png')
import play;play.ROOT=str(T)
from playwright.sync_api import sync_playwright
norm=lambda x:re.sub('[，。！？]','',x);bad=0;OUT=next((a for a in sys.argv[1:] if '/' in a),None);ONLY=[a for a in sys.argv[1:] if '/' not in a] or ['13','14','15'];shot=0
def check(what,ok,extra=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',what,'' if ok else extra,flush=True)
def run(b,les,answers=(),err=0,size=(390,844),whole=0,keep=0,name='Jake',limit=420):
    """answers: [(words in the task, what to say or tap), ...], each used once; otherwise the first good answer. err: how often to get it wrong. whole: from the first part, not only the conversation"""
    global shot;c=b.new_context(viewport=dict(width=size[0],height=size[1]),device_scale_factor=1.5 if OUT else 1);S=dict(name=name,country='au',call=False,finished=['%02d'%i for i in range(1,13)],hotel='r245')
    c.add_init_script("window.__fast=9;window.__heard=[];window.__slips=[];window.__hand=[];addEventListener('DOMContentLoaded',()=>{const s=document.getElementById('slip');new MutationObserver(()=>{if(!s.hidden){const t=[...s.querySelectorAll('b')].map(e=>e.textContent).join(' ');if(__slips.at(-1)!=t)__slips.push(t)}}).observe(s,{childList:true,subtree:true,attributes:true})});if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)))
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));g.on('response',lambda r:r.status>=400 and er.append(r.url))
    g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');n=g.locator('#list button').count()
    if whole:g.click('#go .go')
    else:g.locator('#list button').nth(n-1).click()
    P=g.evaluate("JSON.parse(JSON.stringify(LESSONS['"+les+"'].parts))");notes=[];last='';A=list(answers);tall=0;end=False;t0=time.time();prev='';small=999
    while time.time()-t0<limit:
        g.wait_for_timeout(25);q=g.evaluate(play.J);spots=g.evaluate("[...document.querySelectorAll('#map:not([hidden]) button')].map(e=>{const r=e.getBoundingClientRect();return[e.dataset.p,Math.max(0,r.left),r.top,Math.min(innerWidth,r.right),r.bottom]})")
        if q['note'] and q['note']!=last:last=q['note'];notes.append(last)
        if q['bub'] and (q['bub'][0]<-1 or q['bub'][2]>size[0]+1 or q['bub'][1]<20) and not g.evaluate("document.getElementById('app').classList.contains('eye')"):er.append(f"bubble off screen {q['bub']}")
        if q['wide']>size[0]:er.append('too wide')
        key=q['note']+str(bool(spots))+str(q['go'])+str(q['pair'])
        if OUT and keep and key!=prev and (q['note'] or q['go']):prev=key;g.wait_for_timeout(230);shot+=1;g.screenshot(path=f'{OUT}/{les}-{shot:03d}.png')
        if q['end']:end=True;break
        try:
            talk=next((i for i,(k,w) in enumerate(A) if spots and k in q['note'] and not w.startswith('去')),None)
            if talk is not None:
                w=A.pop(talk)[1];g.locator('#me .sm').first.click(timeout=300);A.append(('What do you say',w))
            elif spots:
                small=min([small]+[min(x[3]-x[1],x[4]-x[2]) for x in spots]);top=size[1]*(1-q['h'])
                for x in spots:
                    if (x[2]+min(x[4],top))/2>top-20:er.append(f'{x[0]} is under the panel')
                i=next((i for i,(k,w) in enumerate(A) if k in q['note'] and w.startswith('去')),None);ps=[x[0] for x in spots]
                beat=next((d['a'] for p in P for d in p.get('beats',[]) if d['k']=='place' and (norm(d['n'])[:12]==norm(q['note'])[:12] or q['note']=='Listen again.' and g.evaluate('__heard.at(-1)')==d['c'])),None)
                w=A.pop(i)[1] if i is not None else beat or norm(g.evaluate('(window.__G||[""])[0]'))
                if i is None and random.random()<err:w=random.choice(ps)
                x=next(x for x in spots if x[0]==w);y=min((x[2]+x[4])/2,top-8);g.mouse.click((x[1]+x[3])/2,y);g.wait_for_timeout(120)
            elif q['pair']:g.locator('#me .pair button').nth(random.randrange(2)).click(timeout=300);g.wait_for_timeout(250)
            elif q['now']:g.locator('#me .now').first.click(timeout=300)
            elif q['tiles']:
                tall=max(tall,q['h']);U=g.evaluate("[...document.querySelectorAll('#me .tile:not(.used)')].map(e=>(e.querySelector('b')||e).textContent)");m=''.join(q['mine'])
                if g.locator('#me button.go').count():
                    i=next((i for i,(k,w) in enumerate(A) if k in q['note'] and play.solve(w,U)),None)
                    beat=next((d for p in P for d in p.get('beats',[]) if d['k']=='free' and sorted(d['tiles'])==sorted(U)),None);G=beat['ok'] if beat else [norm(x) for x in g.evaluate('__G')]
                    if i is not None:w=A.pop(i)[1]
                    elif random.random()<err:w=''.join(random.sample(U,random.randint(1,min(4,len(U)))))
                    else:w=random.choice([x for x in G if play.solve(x,U)] or G) if err or whole else G[0]
                    for x in play.solve(w,U) or []:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x}")')).first.click(timeout=400)
                    g.locator('#me button.go').click(timeout=400);g.wait_for_timeout(100)
                else:
                    f=next((d for p in P for d in p.get('beats',[]) if d['k']=='fill' and set(U)<=set(d['tiles']) and q['mine']==d['ok'][:len(q['mine'])] and len(d['ok'])==len(q['mine'])+q['gaps']),None)
                    z=f['ok'][len(q['mine'])] if f and random.random()>=err else random.choice(U);g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{z}")')).first.click(timeout=400)
            elif q['go']:g.locator('#me .go').first.click(timeout=300)
        except Exception as e:pass
    r=dict(done=end,h1=g.inner_text('h1') if end else 'STUCK '+last,page=g.inner_text('#pg') if end else '',notes=notes,er=sorted(set(er)),heard=g.evaluate('__heard'),slips=g.evaluate('__slips'),S=g.evaluate('JSON.parse(localStorage.scene)'),live=g.evaluate("({v:1})"),tall=round(tall,2),small=round(small),left=A)
    if OUT and keep and end:g.screenshot(path=f'{OUT}/{les}-end-{shot}.png')
    c.close();return r
if __name__=='__main__':
    random.seed(5)
    if OUT:pathlib.Path(OUT).mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        def many(les,n,want,what,ans=(),**k):
            if les not in ONLY:return []
            out=[run(b,les,ans,**k) for _ in range(n)]
            for r in out:check(what,r['done'] and not r['er'] and not r['left'] and r['S'].get('hotel')=='r245' and want(r),{x:r[x] if x!='notes' else r[x][-6:] for x in ('h1','er','left','notes','heard','slips')})
            return out
        for les in '13','14','15':
            for err,size in (0,(390,844)),(.3,(375,667)),(.3,(430,932)):
                got=many(les,1,lambda r:True,f'{les}: all of it, wrong {int(err*100)}% of the time, on {size[0]} x {size[1]}',err=err,size=size,whole=1,keep=not err)
                for r in got:print('     tallest panel',r['tall'],'smallest place',r['small'],'px')
        many('13',5,lambda r:'eggs too' in r['h1'],'13: right all the way')
        def eggs(les,n):
            if les not in ONLY:return
            for k in '三个','四个','八个','九个','十个':
                r=run(b,les,[('How many did she want',k)]);said={'三个':'3','四个':'4','八个':'8','九个':'9','十个':'10'}[k]==next(h for h in r['heard'] if re.match(r'x-13-e\d',h))[6:]
                check(f'13: say {k} eggs, and it matters whether she asked for them',r['done'] and not r['er'] and (('eggs too' in r['h1'])==said) and ('x-13-fine' in r['heard'])==(not said),[r['h1'],r['heard'][-6:],r['er']])
        eggs('13',5)
        many('13',2,lambda r:'eggs too' in r['h1'],'13: ask her to say it again',[('sending you','请再说一遍'),('something too','再说一遍')])
        many('14',4,lambda r:'found Li Ming' in r['h1'],'14: right all the way')
        for w in '去医院','去书店','去商店':
            for r in many('14',2,lambda r:True,f'14: {w}, wherever Li Ming is',[('where’s Li Ming',w)]):
                c=next(h for h in r['heard'][::-1] if h in('o-14-inbook','o-14-notdown','o-14-inshop','o-14-notup','o-14-inhosp','o-14-notright'));to={'inbook':'去书店','notdown':'去书店','inshop':'去商店','notup':'去商店','inhosp':'去医院','notright':'去医院'}[c[5:]];check('14: and the ending fits',('found Li Ming' in r['h1'])==(to==w),[r['h1'],c,w])
        many('14',1,lambda r:r['heard'].count('o-14-know')>=3,'14: ask if he knows, twice, and he knows, twice',[('You need the bookshop','你知道书店怎么去吗'),('That was the question','你知道书店怎么去吗')])
        for r in many('15',6,lambda r:'right ticket' in r['h1'] and r['S']['ticket']=='ok' and r['slips']==['明天上午去上海 明天下午回来'],'15: catch it, or say yes when it’s right, and it’s the right ticket',limit=60):pass
        kinds=set()
        for r in many('15',9,lambda r:(('right ticket' in r['h1'])==(r['S']['ticket']=='ok')) and len(r['slips'])==1,'15: say yes whatever she says, and that’s your ticket',[('what you asked for','是')]):kinds.add(r['S']['ticket'])
        if '15' in ONLY:print('     tickets',kinds);check('15: a different mistake each time',len(kinds)>2)
        many('15',2,lambda r:any(h=='tk-r-half' for h in r['heard']) or 'tk-pmq' not in r['heard'],'15: agree to the afternoon train, and that’s what she reads back',[('want the morning','可以')])
        b.close()
    print(f'{bad} failed' if bad else 'all good')
