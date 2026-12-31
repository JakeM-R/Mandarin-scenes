"""python3 workshop/test/play_10_12.py: plays Lessons 10 to 12 from start to finish, right, wrong and in every way that matters.
Add lesson numbers to play only those, and a folder to keep pictures in: play_10_12.py 11 /tmp/shots
They need the player as it will be: lessons-7-9-player.patch, then lessons-10-12-player.patch. Until both are in lesson.html, this plays them
in a scratch copy with the patches applied and Lessons 7 to 9 taken from their branch. Stand-in pictures and sound where the real ones are missing.
Nothing in the repo is changed."""
import shutil,pathlib,json,re,sys,tempfile,subprocess
R=pathlib.Path(__file__).resolve().parents[2]
T=pathlib.Path(tempfile.mkdtemp())/'app';shutil.copytree(R,T,ignore=shutil.ignore_patterns('.git','art','room','sw.js'))
sh=lambda *a,**k:subprocess.run(a,cwd=T,check=True,capture_output=True,**k)
if not (T/'lesson07.js').exists():
    for f in ('lesson07.js','lesson08.js','lesson09.js','workshop/lessons-7-9-player.patch','workshop/test/play.py'):(T/f).write_bytes(subprocess.run(['git','show','origin/lessons-7-9-writing:'+f],cwd=R,check=True,capture_output=True).stdout)
for n,sign in (('7-9','id="tray"'),('10-12','id="slip"')):
    if sign not in (T/'lesson.html').read_text():sh('patch','-p1','-i',f'workshop/lessons-{n}-player.patch')
(T/'sw.js').write_text('');sys.path.insert(0,str(T/'workshop/test'))
for i in '10','11','12':
    names=json.loads(subprocess.run(['node','-e',f"global.window=global;require('{T}/lesson{i}.js');console.log(JSON.stringify([Object.keys(LESSONS['{i}'].clips).concat(LESSONS['{i}'].uses||[]),LESSONS['{i}'].noise]))"],capture_output=True,text=True,check=True).stdout)
    for n in names[0]+[names[1]]:
        if not (T/f'a/{n}.mp3').exists():shutil.copy(T/'a/t-what.mp3',T/f'a/{n}.mp3')
    s=(T/f'lesson{i}.js').read_text();s=s.replace("m: ''","m: '0022332200'");(T/f'lesson{i}.js').write_text(s)
for n in re.findall(r"i\d+-[a-z]+",''.join((T/f'lesson{i}.js').read_text() for i in ('10','11','12'))):
    if not (T/f'a/{n}.png').exists():shutil.copy(T/'a/mouth3.png',T/f'a/{n}.png')
for i,b in ('10','bg4.jpg'),('11','bg4.jpg'),('12','bg5.jpg'):(T/f'a/bg{i}.jpg').exists() or shutil.copy(T/f'a/{b}',T/f'a/bg{i}.jpg')
for i in '11','12':(T/f'a/front{i}.png').exists() or shutil.copy(T/'a/desk3.png',T/f'a/front{i}.png')
for k in 'st','wt':
    for n in ('body','eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5'):(T/f'a/{k}-{n}.png').exists() or shutil.copy(T/f'a/dw-{n}.png',T/f'a/{k}-{n}.png')
import play;play.ROOT=str(T)
from playwright.sync_api import sync_playwright
norm=lambda x:re.sub('[，。！？]','',x);bad=0;OUT=next((a for a in sys.argv[1:] if '/' in a),None);ONLY=[a for a in sys.argv[1:] if '/' not in a] or ['10','11','12']
def check(what,ok,extra=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',what,'' if ok else extra,flush=True)
def run(b,les,answers=(),pick=None,name='Jake',size=(390,844)):
    """the final conversation. answers: [(words in the task, what to say), ...], each used once; otherwise the first good answer. pick(good list) can choose"""
    c=b.new_context(viewport=dict(width=size[0],height=size[1]));S=dict(name=name,country='au',call=False,finished=['01','02','03','04','05','06'],hotel='r245')
    c.add_init_script("window.__fast=9;window.__heard=[];window.__table=[];window.__slips=[];addEventListener('DOMContentLoaded',()=>{const w=(i,f)=>new MutationObserver(f).observe(document.getElementById(i),{childList:true,subtree:true,attributes:true}),add=(a,x)=>a[a.length-1]===x||a.push(x);w('tray',()=>add(__table,[...document.querySelectorAll('#tray img')].map(e=>e.dataset.p).join(' ')));w('slip',()=>document.getElementById('slip').hidden||add(__slips,document.getElementById('slip').innerText.replace(/\\s+/g,' ')))});if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text))
    g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');n=g.locator('#list button').count();g.locator('#list button').nth(n-1).click();notes=[];last='';A=list(answers);tall=0;end=False;tale=[]
    for _ in range(4000):
        g.wait_for_timeout(20);q=g.evaluate(play.J)
        if q['note'] and q['note']!=last:last=q['note'];notes.append(last)
        if q['end']:end=True;break
        try:
            if q['tiles']:
                tall=max(tall,q['h']);U=g.evaluate("[...document.querySelectorAll('#me .tile:not(.used)')].map(e=>(e.querySelector('b')||e).textContent)");G=[norm(x).replace('{N}',name) for x in g.evaluate('__G')]
                d=''.join(q['mine']);i=next((i for i,(k,w) in enumerate(A) if k in q['note'] and play.solve(w[len(d):] if w.startswith(d) else w,U)),None);w=A[i][1] if i is not None else (pick(G) if pick else G[0])
                if OUT:g.screenshot(path=f'{OUT}/{les}-{len(notes):02d}.png')
                for x in play.solve(w[len(d):] if w.startswith(d) else w,U) or []:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x}")')).first.click(timeout=4000)
                g.locator('#me button.go').click(timeout=4000)
                if i is not None:A.pop(i)
                g.wait_for_timeout(100)
            elif q['go']:g.locator('#me .go').first.click(timeout=300)
        except Exception:pass
    r=dict(done=end,h1=g.inner_text('h1') if end else last,page=g.inner_text('#pg'),notes=notes,er=er,heard=g.evaluate('__heard'),table=g.evaluate('window.__table||[]'),slips=g.evaluate('window.__slips||[]'),room=g.evaluate('JSON.parse(localStorage.scene).hotel'),tall=tall,left=A)
    c.close();return r
if __name__=='__main__':
    import random;random.seed(5)
    with sync_playwright() as p:
        for a in [('10',1),('10',2,.3,(375,667)),('11',3),('11',4,.3,(375,667)),('12',5),('12',6,.3,(375,620))]:a[0] in ONLY and play.go(p,*a)
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        def many(les,n,want,ans=(),what='',**k):
            if les not in ONLY:return []
            out=[run(b,les,ans,**k) for _ in range(n)]
            for r in out:check(what,r['done'] and not r['er'] and not r['left'] and r['room']=='r245' and want(r),[r['h1'],r['room'],r['notes'][-6:],r['table'],r['slips'],r['left'],r['er'],r['heard']])
            return out
        rnd=random.choice
        many('10',4,lambda r:'you wanted' in r['h1'] and any(t=='i10-bigbun i10-bigbun' for t in r['table']),what='10: say what you like and you get two big buns')
        got=many('10',4,lambda r:'he wanted' in r['h1'] and not any('believe' in n for n in r['notes']),[('like big buns','是'),('Look at the table','谢谢')],'10: agree, and that’s what you eat, with no warning')
        if got:check('10: and it’s a different dish sometimes',len({t for r in got for t in r['table'] if t in ('i10-eggs','i10-fruit','i9-noodles')})>1,[r['table'] for r in got])
        many('10',2,lambda r:'you wanted' in r['h1'],[('like big buns','是')],'10: agree, then send it back')
        many('11',2,lambda r:'full price' in r['h1'] and 'i11-big i11-jumper' in r['table'],[('bring the price','好我买这件')],'11: pay full price and she’s delighted')
        many('11',3,lambda r:'lowest price' in r['h1'] and re.search('s-good s-11-d',' '.join(r['heard'])),[('bring the price','再见'),('bring the price','好我买这件')],'11: walk away and she calls you back')
        many('11',2,lambda r:'lowest price' in r['h1'] and 's-11-low' in r['heard'],[('bring the price',x) for x in ('便宜一点儿吧','便宜一点儿吧','便宜一点儿吧','太贵了','再见','好我买这件')],'11: she won’t go under her lowest price')
        many('11',2,lambda r:'some money off' in r['h1'],[('bring the price','太贵了'),('bring the price','好我买这件')],'11: one push, some money off')
        many('11',1,lambda r:'elbows' in r['h1'] and 'i11-small i11-jumper' in r['table'] and 'i11-big' not in ' '.join(r['table']).split(),[('sleeves','我买这件'),('bring the price','好我买这件')],'11: buy the small one and it doesn’t fit')
        many('12',6,lambda r:'only paid for' in r['h1'],what='12: catch the dish on the bill',pick=rnd)
        many('12',6,lambda r:'never ordered' in r['h1'] and len(r['slips'])==1 and not any('order' in n and 'never' in n for n in r['notes']),[('Order the','我要面条儿和两个大包子')],'12: pay without noticing',pick=lambda G:'好谢谢' if any('不是我的' in x for x in G) else G[0])
        many('12',2,lambda r:'only paid for' in r['h1'] and r['slips'] and r['heard'].count('x-tasty')==2,[('food’s here','这个不是我的')],'12: send it back early, and it’s still on the bill')
        many('12',2,lambda r:r['done'],[('checking your buns','是')],'12: say yes to whatever buns she says')
        b.close()
    print('FAILED' if bad else 'all good')
