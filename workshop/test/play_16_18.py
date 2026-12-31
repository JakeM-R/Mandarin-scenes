"""python3 workshop/test/play_16_18.py: plays Lessons 16 to 18 from start to finish, right, wrong and in every way that matters.
Add lesson numbers to play only those, and a folder to keep pictures in: play_16_18.py 16 /tmp/shots
Until lessons-16-18-player.patch is in lesson.html, this plays them in a scratch copy with it applied. Real pictures from the art-7-24 branch
if it's been fetched (git fetch origin art-7-24:refs/remotes/origin/art-7-24), roughly cut out; stand-ins where they're missing. Nothing in the repo is changed."""
import shutil,pathlib,json,re,sys,tempfile,subprocess,io
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parents[2]
T=pathlib.Path(tempfile.mkdtemp())/'app';shutil.copytree(R,T,ignore=shutil.ignore_patterns('.git','art','room','sw.js'))
if 'id="ck"' not in (T/'lesson.html').read_text():subprocess.run(['patch','-p1','-i','workshop/lessons-16-18-player.patch'],cwd=T,check=True,capture_output=True)
(T/'sw.js').write_text('');sys.path.insert(0,str(T/'workshop/test'))
def art(n):
    r=subprocess.run(['git','show','origin/art-7-24:workshop/art/'+n],cwd=R,capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert('RGB') if r.returncode==0 else None
def save(im,n):
    if im and not (T/'a'/n).exists():im.resize((780,1688)).save(T/'a'/n,quality=88)
for n,f in ('bg16.jpg','l16-platform.webp'),('bg17.jpg','l17-hotel-room.webp'),('bg18.jpg','l18-street-night.webp'):
    save(art(f),n)
    if not (T/'a'/n).exists():shutil.copy(T/'a/bg4.jpg',T/'a'/n)
night=art('l18-street-night.webp')
for n,(x,y,z) in {'super':(.46,.33,2.95),'shop':(.66,.36,2.95),'hosp':(.2,.27,2.9)}.items():
    if night:
        W,H=night.size;w=W/z;h=w*1688/780;save(night.crop((int(x*W),int(y*H),int(x*W+w),int(y*H+h))),f'bg18-{n}.jpg')
    elif not (T/f'a/bg18-{n}.jpg').exists():shutil.copy(T/'a/bg4.jpg',T/f'a/bg18-{n}.jpg')
def cut(f,out,box):
    im=art(f)
    if (T/'a'/out).exists():return
    if not im:return shutil.copy(T/'a/dr-body.png',T/'a'/out)
    im=im.crop(box).resize((780,910));m=im.copy();key=(255,0,255)
    for p in ((2,2),(777,2),(2,420),(777,420),(390,2)):ImageDraw.floodfill(m,p,key,thresh=26)
    im=im.convert('RGBA');im.putdata([(*a[:3],0) if b==key else a for a,b in zip(im.getdata(),m.getdata())]);im.save(T/'a'/out)
cut('l16-cook-travelling.webp','ct-body.png',(120,60,1160,1273));cut('l18-stranger-1.webp','sa-body.png',(0,60,1280,1553));cut('l18-stranger-2.webp','sb-body.png',(0,20,1280,1513))
blank=Image.new('RGBA',(8,8),(0,0,0,0))
for n in ('eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5'):
    if not (T/f'a/ct-{n}.png').exists():blank.save(T/f'a/ct-{n}.png')
for i in '16','17','18':
    names=json.loads(subprocess.run(['node','-e',f"global.window=global;require('{T}/lesson{i}.js');const L=LESSONS['{i}'];console.log(JSON.stringify([...Object.keys(L.clips),...(L.uses||[]),L.noise,L.ring].filter(Boolean)))"],capture_output=True,text=True,check=True).stdout)
    for n in names:
        if not (T/f'a/{n}.mp3').exists():shutil.copy(T/'a/t-what.mp3',T/f'a/{n}.mp3')
    s=(T/f'lesson{i}.js').read_text();(T/f'lesson{i}.js').write_text(s.replace("m: ''","m: '0022332200'"))
import play;play.ROOT=str(T)
from playwright.sync_api import sync_playwright
norm=lambda x:re.sub('[，。！？]','',x);bad=0;OUT=next((a for a in sys.argv[1:] if '/' in a),None);ONLY=[a for a in sys.argv[1:] if '/' not in a] or ['16','17','18']
def check(what,ok,extra=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',what,'' if ok else extra,flush=True)
def run(b,les,answers=(),pick=None,name='Jake',size=(390,844),shots=None,fast=9):
    """the final conversation. answers: [(words in the task, what to say), ...], each used once. What to say can be a function of the page's saved data. Otherwise the first good answer"""
    c=b.new_context(viewport=dict(width=size[0],height=size[1]),device_scale_factor=2 if shots else 1);S=dict(name=name,country='au',call=False,finished=[f'{i:02d}' for i in range(1,13)],hotel='r245')
    c.add_init_script(f"window.__fast={fast};window.__heard=[];if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));g.on('response',lambda r:er.append(r.url) if r.status>=400 else None)
    g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');n=g.locator('#list button').count();g.locator('#list button').nth(n-1).click();notes=[];last='';A=list(answers);end=False;tall=0
    for _ in range(4500):
        g.wait_for_timeout(20);q=g.evaluate(play.J)
        if q['note'] and q['note']!=last:last=q['note'];notes.append(last)
        if q['end']:end=True;break
        try:
            if q['tiles']:
                tall=max(tall,q['h']);U=g.evaluate("[...document.querySelectorAll('#me .tile:not(.used)')].map(e=>(e.querySelector('b')||e).textContent)");G=[norm(x).replace('{N}',name) for x in g.evaluate('__G')]
                if shots:g.wait_for_timeout(700);g.screenshot(path=f'{shots}/{les}-{len(notes):02d}.png')
                w=None
                for i,(k,x) in enumerate(A):
                    if k==q['note'] or k in q['note'] and k!='Answer him.':
                        x=x(G) if callable(x) else x
                        if play.solve(x,U) is not None:w=x;A.pop(i);break
                w=w or (pick(G) if pick else G[0]);d=''.join(q['mine'])
                for x in play.solve(w[len(d):] if w.startswith(d) else w,U) or []:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x}")')).first.click(timeout=400)
                g.locator('#me button.go').click(timeout=400);g.wait_for_timeout(100)
            elif q['go']:g.locator('#me .go').first.click(timeout=300)
        except Exception:pass
    r=dict(done=end,h1=g.inner_text('h1') if end else last,page=g.inner_text('#pg'),notes=notes,er=er,heard=g.evaluate('__heard'),room=g.evaluate('JSON.parse(localStorage.scene).hotel'),left=A,tall=tall)
    if shots:g.screenshot(path=f'{shots}/{les}-end.png')
    c.close();return r
if __name__=='__main__':
    import random;random.seed(7);rnd=random.choice;AGREE=lambda G:'好'
    with sync_playwright() as p:
        for a in [('16',1),('16',2,.3,(375,667)),('17',3),('17',4,.3,(375,667)),('18',5),('18',6,.3,(375,620))]:
            if a[0] in ONLY:play.go(p,*a)
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        if OUT:
            for l in ONLY:run(b,l,shots=OUT,fast=4)
        def many(les,n,want,ans=(),what='',**k):
            if les not in ONLY:return []
            out=[run(b,les,ans,**k) for _ in range(n)]
            for r in out:check(what,r['done'] and not r['er'] and r['room']=='r245' and want(r),[r['h1'],r['room'],r['notes'][-7:],r['left'],r['er'],r['heard'][-9:]])
            return out
        many('16',6,lambda r:'both on the train' in r['h1'] and r['heard'][-1]=='z-bye',what='16: read the clock and you both catch it',pick=rnd)
        got=many('16',8,lambda r:('without you' in r['h1'])==(r['heard'][-1]=='z-16-gone') and not any('watch was slow' in n for n in r['notes']),[('Look at the clock','好')],'16: always say yes, and it depends on his watch')
        if got:check('16: his watch is right sometimes and wrong sometimes',len({r['h1'] for r in got})==2,[r['h1'] for r in got])
        many('17',6,lambda r:'He’s got it' in r['h1'] and 'l17-see' in r['heard'],what='17: put him right every time',pick=rnd)
        many('17',3,lambda r:'different plans' in r['h1'] and 'l17-see' not in r['heard'] and 'l17-when' not in r['heard'],[('busy then','好')],'17: agree to the wrong day and the call is short')
        got=many('17',10,lambda r:('different plans' in r['h1'])==bool({'l17-ten','l17-one','l17-book','l17-shop'}&set(r['heard'])),[('Answer him.',AGREE)]*4,'17: say yes to whatever he heard',pick=lambda G:'好' if '好' in G or any(x.startswith('不是') and '我' not in x for x in G) else G[0])
        if got:check('17: he mishears different things',len({x for r in got for x in r['heard'] if x in('l17-ten','l17-one','l17-book','l17-shop','l17-hotel')})>2)
        many('18',6,lambda r:r['h1'].startswith('Found. ') and not any(x.startswith('l18-at') for x in r['heard']),what='18: right place, found straight away',pick=rnd)
        got=many('18',6,lambda r:('in the end' in r['h1'])==any(x.startswith('l18-at') for x in r['heard']) and not any('You said' in n for n in r['notes']),[('Answer him.','我在书店前边' )],'18: tell him the bookshop, and he goes there')
        many('18',5,lambda r:('in the end' in r['h1'])==('l18-at-super' in r['heard']),[('Answer him.','我在超市前边')],'18: say the supermarket wherever you are')
        many('18',3,lambda r:r['h1'].startswith('Found') and 'sa-thanks' in r['heard'] and 'Better' in r['page'],[('lost too','在医院左边')],'18: send her the wrong way and nobody says so')
        b.close()
    print('FAILED' if bad else 'all good')
