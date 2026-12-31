"""python3 workshop/test/play_19_21.py: plays Lessons 19 to 21 from start to finish, right, wrong and with every kind of family.
Add lesson numbers to play only those, and a folder to keep pictures in: play_19_21.py 19 /tmp/shots
Until lessons-19-21-player.patch is in lesson.html, this plays them in a scratch copy with it applied. Jake's pictures from workshop/art are
roughly cut out for it, without Li Ming's indoor faces, and sound is a stand-in. Nothing in the repo is changed."""
import shutil,pathlib,json,re,sys,tempfile,subprocess,random
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parents[2];ART=R/'workshop/art'
T=pathlib.Path(tempfile.mkdtemp())/'app';shutil.copytree(R,T,ignore=shutil.ignore_patterns('.git','art','room','sw.js'))
if 'const CAST=' not in (T/'lesson.html').read_text():subprocess.run(['patch','-p1','-i','workshop/lessons-19-21-player.patch'],cwd=T,check=True,capture_output=True)
(T/'sw.js').write_text('');sys.path.insert(0,str(T/'workshop/test'))
def clear(im,seeds,thresh=26):
    m=im.copy();key=(255,0,255)
    for p in seeds:ImageDraw.floodfill(m,p,key,thresh=thresh)
    o=im.convert('RGBA');o.putdata([(*a[:3],0) if b==key else a for a,b in zip(im.getdata(),m.getdata())]);return o
if not (T/'a/bg19.jpg').exists():
    im=Image.open(ART/'l19-dinner-table.webp').convert('RGB');W,H=im.size;w=round(H*780/1688);x=(W-w)//2;im=im.crop((x,0,x+w,H)).resize((780,1688));im.save(T/'a/bg19.jpg',quality=88)
    f=im.convert('RGBA');f.paste((0,0,0,0),(0,0,780,round(1688*.572)));f.save(T/'a/front19.png')
if not (T/'a/ln-body.png').exists():
    im=Image.open(ART/'l19-liming-indoors.webp').convert('RGB');W,H=im.size;w=round(H*780/910);x=(W-w)//2;im=im.crop((x,0,x+w,H)).resize((780,910));clear(im,[(2,2),(777,2),(2,500),(777,500)]).save(T/'a/ln-body.png')
blank=Image.new('RGBA',(8,8),(0,0,0,0))
for n in ('eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5'):
    if not (T/f'a/ln-{n}.png').exists():blank.save(T/f'a/ln-{n}.png')
food=Image.open(ART/'l19-sharing-dishes.webp').convert('RGB')
for n,b in {'fish':(20,300,660,640),'duck':(670,300,1220,640),'greens':(1235,300,1790,640),'soup':(60,740,680,1210)}.items():
    p=T/f'a/i19-{n}.png'
    if not p.exists():
        im=food.crop(b);im.thumbnail((360,360));im=clear(im,[(1,1),(im.width-2,1),(1,im.height-2),(im.width-2,im.height-2)],20);im.crop(im.getbbox()).save(p)
for n in ('i12-pot','i8-tea'):
    if not (T/f'a/{n}.png').exists():Image.new('RGBA',(90,80),(240,240,235,255)).save(T/f'a/{n}.png')
for i in '19','20','21':
    names=json.loads(subprocess.run(['node','-e',f"global.window=global;require('{T}/lesson{i}.js');const L=LESSONS['{i}'];console.log(JSON.stringify([...Object.keys(L.clips),...(L.uses||[]),L.noise].filter(Boolean)))"],capture_output=True,text=True,check=True).stdout)
    for n in names:
        if not (T/f'a/{n}.mp3').exists():shutil.copy(T/'a/t-what.mp3',T/f'a/{n}.mp3')
    s=(T/f'lesson{i}.js').read_text();(T/f'lesson{i}.js').write_text(s.replace("m: ''","m: '0022332200'"))
import play;play.ROOT=str(T)
from playwright.sync_api import sync_playwright
norm=lambda x:re.sub('[，。！？]','',x);bad=0;OUT=next((a for a in sys.argv[1:] if '/' in a),None);ONLY=[a for a in sys.argv[1:] if '/' not in a] or ['19','20','21']
def check(what,ok,extra=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',what,'' if ok else extra,flush=True)
MANY=['十','口','人','是','一个','个','和','有','没有','我','一','两','二','三','四','五','六','七','八','九']
def build(r,U,many):
    if not r:return []
    for i,x in enumerate(U):
        if r.startswith(x):
            q=build(r[len(x):],U if x in many else U[:i]+U[i+1:],many)
            if q is not None:return [x]+q
def run(b,les,answers=(),pick=None,name='Jake',call=False,size=(390,844),shots=None,fast=9,first=False):
    """the final conversation, or the whole lesson with first. answers: [(words in the task, what to say)], each used once. Otherwise the first good answer"""
    c=b.new_context(viewport=dict(width=size[0],height=size[1]),device_scale_factor=2 if shots else 1);S=dict(name=name,country='au',call=call,finished=[f'{i:02d}' for i in range(1,19)],hotel='r245')
    c.add_init_script(f"window.__fast={fast};window.__heard=[];if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));g.on('response',lambda r:er.append(r.url) if r.status>=400 else None)
    g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');n=g.locator('#list button').count();g.locator('#list button').nth(n-1).click();notes=[];last='';A=list(answers);end=False;tall=0;same=0
    for _ in range(4500):
        g.wait_for_timeout(20);q=g.evaluate(play.J)
        if q['note'] and q['note']!=last:last=q['note'];notes.append(last)
        if q['end']:end=True;break
        if q['bub'] and (q['bub'][0]<-1 or q['bub'][2]>size[0]+1):er.append('bubble off screen')
        try:
            if q['tiles']:
                tall=max(tall,q['h']);U=g.evaluate("[...document.querySelectorAll('#me .tile:not(.used)')].map(e=>(e.querySelector('b')||e).textContent)");G=[norm(x).replace('{N}',name) for x in g.evaluate('__G')]
                if shots:g.wait_for_timeout(500);g.screenshot(path=f'{shots}/{les}-{len(notes):02d}.png')
                w=None;many=MANY if les=='20' else []
                for i,(k,x) in enumerate(A):
                    if k in q['note']:
                        x=x(G,g) if callable(x) else x
                        if build(x,U,many) is not None:w=x;A.pop(i);break
                w=w or (pick(G) if pick else G[0]);d=''.join(q['mine'])
                for x in build(w[len(d):] if w.startswith(d) else w,U,many) or []:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x}")')).first.click(timeout=400)
                g.locator('#me button.go').click(timeout=400);g.wait_for_timeout(100)
            elif q['go']:
                if shots:g.wait_for_timeout(900);g.screenshot(path=f'{shots}/{les}-{len(notes):02d}a.png')
                g.locator('#me .go').first.click(timeout=300)
        except Exception:pass
    r=dict(done=end,h1=g.inner_text('h1') if end else last,page=g.inner_text('#pg'),notes=notes,er=er,heard=g.evaluate('__heard'),S=g.evaluate('JSON.parse(localStorage.scene)'),left=A,tall=tall)
    if shots:g.screenshot(path=f'{shots}/{les}-end.png')
    c.close();return r
if __name__=='__main__':
    random.seed(7);rnd=random.choice
    with sync_playwright() as p:
        for a in [('19',1),('19',2,.3,(375,667)),('20',3),('20',4,.2,(375,667)),('21',5),('21',6,.3,(375,620))]:
            if a[0] in ONLY and not OUT:play.go(p,*a)
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        if OUT:
            pathlib.Path(OUT).mkdir(exist_ok=True)
            for l in ONLY:run(b,l,shots=OUT,fast=4,call='n-jake')
            sys.exit()
        def many(les,n,want,ans=(),what='',**k):
            if les not in ONLY:return []
            out=[run(b,les,ans,**k) for _ in range(n)]
            for r in out:check(what,r['done'] and not r['er'] and r['S']['hotel']=='r245' and want(r),[r['h1'],r['notes'][-7:],r['left'],r['er'],r['heard'][-9:]])
            return out
        # 19
        many('19',6,lambda r:r['h1'].startswith('You know everyone') and 't-19-wow' not in r['heard'] and 'l19-hi2' in r['heard'],what='19: who’s who, all right',pick=rnd)
        many('19',1,lambda r:'l19-n-jake' in r['heard'] and 'said' in r['page'] and 'Wang Lan said' in r['page'] and 'The driver said' in r['page'],what='19: he says your name, and the results say who spoke',call='n-jake')
        got=many('19',8,lambda r:('You told him so' in r['h1'])==('t-19-gfq' in r['heard'])==('t-19-wow' in r['heard']) and not any('You said' in n for n in r['notes']),[('never met Wang Lan','是')],'19: always say yes, and it depends what he asked')
        if got:check('19: it’s the trap sometimes and not others',len({'You told him so' in r['h1'] for r in got})==2)
        many('19',5,lambda r:('She’s ' in r['h1'])==('w-19-at-bj' not in r['heard']) and 't-19-gfwhere' in r['heard'],[('Wang Lan told you','她在北京')],'19: send the girlfriend to Beijing whatever Wang Lan said',pick=lambda G:'不是她是王兰' if '不是她是王兰' in G else G[0])
        many('19',2,lambda r:'t-helloq' in r['heard'] and r['done'],[('know that jacket','你好')],'19: say hello and he hears the hotel')
        many('19',1,lambda r:not any('?' in n and 'You said' in n for n in r['notes']) and 'w-19-dunno' not in r['heard'] and 'Better' not in r['page'],[('where his girlfriend is','他在哪儿')],'19: 他 for 她 counts, because they sound the same')
        # 20
        def fam(ans,want,what,n=2):many('20',n,lambda r:want(r) and r['h1'].startswith('She’s got it'),ans,what)
        fam([('however many','我家有五口人'),('Tell her who','爸爸妈妈姐姐弟弟和我')],lambda r:r['S']['fam']==['jiejie','didi','baba','mama'] and r['S']['famask'] in('jiejie','didi') and 'w-20-a-'+r['S']['famask'] in r['heard'],'20: five of them',3)
        fam([('however many','一口人'),('Tell her who','我')],lambda r:r['S']['fam']==[] and not r['S'].get('famask') and not any(x.startswith('w-20-a-') for x in r['heard']),'20: just me, and nobody’s asked about',3)
        fam([('however many','三口人'),('Tell her who','没有')],lambda r:r['S']['fam']==[] and not any(x.startswith('w-20-a-') for x in r['heard']),'20: says there’s nobody')
        fam([('however many','两口人'),('Tell her who','妈妈和我')],lambda r:r['S']['famask']=='mama' and 'w-20-a-mama' in r['heard'],'20: only Mum, and her age isn’t asked')
        fam([('however many','十二口人'),('Tell her who','两个孩子和我'),('your child','五岁')],lambda r:r['S']['fam']==['haizi'],'20: twelve of them, two children')
        got=many('20',10,lambda r:('Wang Lan thinks' in r['h1'])==('Better' in r['page']) and not {'fn','recap','recapok'}&set(r['S']) and not any('You said' in n for n in r['notes']),[('however many','我家有四口人'),('Tell her who','爸爸妈妈哥哥和我'),('showing off','是')],'20: say yes to whatever she remembers')
        if got:check('20: she’s right sometimes, and wrong in different ways',len({r['h1'] for r in got})>2,[r['h1'] for r in got])
        many('20',2,lambda r:any('For example' in n for n in r['notes']),[('however many','我口'),('Say it again','我口')],'20: hints are examples, not answers')
        # 21
        many('21',6,lambda r:r['h1'].startswith('She never told you') and 'w-21-yes' in r['heard'],what='21: worked it all out',pick=rnd)
        many('21',3,lambda r:'teacher' in r['h1'] and 'w-20-oh' in r['heard'] and 'w-21-yes' not in r['heard'],[('what does she do','你是医生')],'21: guess doctor, and all she says is 是吗')
        many('21',3,lambda r:'by yourself' in r['h1'] and 'w-21-see' in r['heard'],[('Pick a time','三点见')],'21: pick a time before she finishes')
        many('21',4,lambda r:('Her brother' in r['h1'])==('w-21-b-doc' not in r['heard']),[('her brother','他是医生')],'21: say her brother’s a doctor whatever she said')
        for w,want in ('我不工作','w-ok'),('我是学生','w-21-stu'),('我在医院工作','w-21-busyq'),('我是老师','w-21-teach'):many('21',1,lambda r:want in r['heard'] and ('w-21-busyq' in r['heard'])==(want in('w-21-busyq','w-21-teach')),[('Any answer’s right',w)],'21: your job, '+w)
        b.close()
    print('FAILED' if bad else 'all good')
