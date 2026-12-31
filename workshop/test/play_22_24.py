"""python3 workshop/test/play_22_24.py: plays Lessons 22 to 24 from start to finish, right, wrong and in every way that matters.
Add lesson numbers to play only those, and a folder to keep pictures in: play_22_24.py 24 /tmp/shots
Until lessons-22-24-player.patch is in lesson.html, this plays them in a scratch copy with it applied. Jake's pictures from workshop/art, roughly cut out;
stand-ins where there's nothing yet. Nothing in the repo is changed."""
import warnings;warnings.filterwarnings('ignore')
import shutil,pathlib,json,re,sys,tempfile,subprocess,io
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parents[2]
T=pathlib.Path(tempfile.mkdtemp())/'app';shutil.copytree(R,T,ignore=shutil.ignore_patterns('.git','art','room','sw.js'))
if 'id="sign"' not in (T/'lesson.html').read_text():subprocess.run(['patch','-p1','-i','workshop/lessons-22-24-player.patch'],cwd=T,check=True,capture_output=True)
(T/'sw.js').write_text('');sys.path.insert(0,str(T/'workshop/test'))
def art(n):return Image.open(R/'workshop/art'/n).convert('RGB')
# places: cut to the app's shape from the middle, full height
for n,f in ('bg22.jpg','l22-cinema.webp'),('bg23.jpg','l23-hotel-room-grey.webp'):
    if not (T/'a'/n).exists():
        im=art(f);w=round(im.height*780/1688);x=(im.width-w)//2;im.crop((x,0,x+w,im.height)).resize((780,1688)).save(T/'a'/n,quality=88)
def cut(f,out,box,size=(780,910),t=26):
    if (T/'a'/out).exists():return
    im=art(f).crop(box).resize(size);m=im.copy();key=(255,0,255);W,H=size
    for p in ((2,2),(W-3,2),(2,H*46//100),(W-3,H*46//100),(W//2,2)):ImageDraw.floodfill(m,p,key,thresh=t)
    im=im.convert('RGBA');im.putdata([(*a[:3],0) if b==key else a for a,b in zip(im.getdata(),m.getdata())]);im.save(T/'a'/out)
cut('l24-newcomer.webp','nc-body.png',(0,44,1280,1537));cut('l19-liming-indoors.webp','ln-body.png',(157,0,1357,1400))
# the flask is bottom right on its sheet. The dumplings come with Lesson 12's pictures
f=art('l19-sharing-dishes.webp');W,H=f.size;cut('l19-sharing-dishes.webp','i23-flask.png',(W*2//3+60,H//2,W-60,H),(240,300),18)
if not (T/'a/i12-dumplings.png').exists():im=Image.new('RGBA',(300,150),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((0,60,299,149),fill=(240,238,230),outline=(40,40,60),width=5);[d.ellipse((40+i*50,30,110+i*50,95),fill=(250,240,215),outline=(40,40,60),width=5) for i in range(4)];im.save(T/'a/i12-dumplings.png')
# your blanket: a stand-in for front23.png, in the colours of the painted bed
if not (T/'a/front23.png').exists():
    im=Image.new('RGBA',(780,1688),(0,0,0,0));d=ImageDraw.Draw(im);e=[(x,1206-round(26*(1-((x-390)/390)**2))) for x in range(0,781,10)]
    d.polygon(e+[(780,1688),(0,1688)],fill=(226,222,216));d.polygon([(x,y+74) for x,y in e]+[(780,1688),(0,1688)],fill=(122,38,36));d.line(e,fill=(40,32,40),width=5);d.line([(x,y+74) for x,y in e],fill=(40,32,40),width=4);d.line([(x,y+92) for x,y in e],fill=(176,124,70),width=4);im.save(T/'a/front23.png')
blank=Image.new('RGBA',(8,8),(0,0,0,0))
for w in ('nc','ln'):
    for n in ('eyes1','eyes4','eyes5','mouth2','mouth3','mouth4','mouth5'):
        if not (T/f'a/{w}-{n}.png').exists():blank.save(T/f'a/{w}-{n}.png')
for i in '22','23','24':
    names=json.loads(subprocess.run(['node','-e',f"global.window=global;require('{T}/lesson{i}.js');const L=LESSONS['{i}'];console.log(JSON.stringify([...Object.keys(L.clips),...(L.uses||[]),L.noise,L.ring,'rain'].filter(Boolean)))"],capture_output=True,text=True,check=True).stdout)
    for n in names:
        if not (T/f'a/{n}.mp3').exists():shutil.copy(T/'a/t-what.mp3',T/f'a/{n}.mp3')
    s=(T/f'lesson{i}.js').read_text();(T/f'lesson{i}.js').write_text(s.replace("m: ''","m: '0022332200'"))
q=T/'workshop/test/play.py';q.write_text(q.read_text().replace('PORT=8170',f'PORT={8170+__import__("os").getpid()%800}'))  # so two can run at once
import play;play.ROOT=str(T)
from playwright.sync_api import sync_playwright
norm=lambda x:re.sub('[，。！？]','',x);bad=0;OUT=next((a for a in sys.argv[1:] if '/' in a),None);ONLY=[a for a in sys.argv[1:] if '/' not in a] or ['22','23','24']
def check(what,ok,extra=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',what,'' if ok else extra,flush=True)
def run(b,les,answers=(),pick=None,name='Jake',size=(390,844),shots=None,fast=9,extra={}):
    """the final conversation. answers: [(words in the task, what to say), ...], each used once. What to say can be a function of the page's saved data. Otherwise the first good answer"""
    c=b.new_context(viewport=dict(width=size[0],height=size[1]),device_scale_factor=2 if shots else 1);S=dict(name=name,country='au',call=False,finished=[f'{i:02d}' for i in range(1,22)],hotel='r245',**extra)
    c.add_init_script(f"window.__fast={fast};window.__heard=[];if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));g.on('response',lambda r:er.append(r.url) if r.status>=400 else None)
    g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');n=g.locator('#list button').count();g.locator('#list button').nth(n-1).click();notes=[];ch={};last='';A=list(answers);end=False;tall=0
    for _ in range(4500):
        g.wait_for_timeout(20);q=g.evaluate(play.J)
        if q['note'] and q['note']!=last:last=q['note'];notes.append(last)
        if q['end']:end=True;break
        try:
            if q['tiles']:
                tall=max(tall,q['h']);U=g.evaluate("[...document.querySelectorAll('#me .tile:not(.used)')].map(e=>(e.querySelector('b')||e).textContent)");G=[norm(x).replace('{N}',name) for x in g.evaluate('__G')]
                if shots:g.wait_for_timeout(500);g.screenshot(path=f'{shots}/{les}-{len(notes):02d}.png')
                w=None
                for i,(k,x) in enumerate(A):
                    if k==q['note'] or k in q['note'] and k not in('Answer him.','Answer her.'):
                        x=x(G) if callable(x) else x
                        if play.solve(x,U) is not None:w=x;A.pop(i);break
                key=(q['note'],G[0]);ch[key]=w=w or (ch.get(key) if q['mine'] else None) or (pick(G) if pick else G[0]);d=''.join(q['mine'])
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
        for a in [('22',1),('22',2,.3,(375,667)),('23',3),('23',4,.3,(375,667)),('24',5),('24',6,.3,(375,620)),('24',7,.4)]:
            if a[0] in ONLY:play.go(p,*a,limit=420)
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        if OUT:
            for l in ONLY:run(b,l,shots=OUT,fast=4)
        def many(les,n,want,ans=(),what='',**k):
            if les not in ONLY:return []
            out=[run(b,les,ans,**k) for _ in range(n)]
            for r in out:check(what,r['done'] and not r['er'] and r['room']=='r245' and want(r),[r['h1'],r['room'],r['notes'][-7:],r['left'],r['er'],r['heard'][-9:]])
            return out
        many('22',5,lambda r:'the film you came for' in r['h1'] and r['heard'][-1]=='w-22-fin',what='22: say which one you want, and you see it',pick=rnd)
        got=many('22',10,lambda r:('her film' in r['h1'])==(r['heard'][-1]=='w-22-mine'),[('You want to see','好')],'22: always say yes, and it depends what she wants')
        if got:check('22: sometimes she wants what you want',len({r['h1'] for r in got})==2,[r['h1'] for r in got])
        many('22',5,lambda r:('w-22-encore' in r['heard'])==('w-22-songbad' in r['heard']),[('She’s waiting','真好听')],'22: praise her when she’s bad and she sings again')
        many('23',6,lambda r:r['h1'].startswith('He let you sleep') and r['heard'][-1]=='l23-fin',what='23: turn him down kindly',pick=rnd)
        many('23',5,lambda r:'an afternoon at the hospital' in r['h1'] and 'twenty dumplings' in r['h1'],[('doctor','好'),('manage','能'),('eat a thing','好'),('thirsty','好'),('two cups','好')],'23: say yes to everything, and you get it')
        many('23',3,lambda r:r['h1'].startswith('He let you sleep') and 'l23-hurt' in r['heard'],[('doctor','不去')],'23: a blunt no hurts, and he asks again')
        many('24',6,lambda r:'exactly who you are' in r['h1'] and r['heard'][-1]=='l24-fin' and 'w-24-none' in r['heard'],what='24: nothing saved about your family, and nothing sounds missing',pick=rnd)
        for k in ('gege','haizi','mama'):many('24',2,lambda r:'w-24-'+k in r['heard'] and 'w-24-none' not in r['heard'] and 'exactly who you are' in r['h1'],what='24: she asks about '+k,extra=dict(fam=[k],famask=k),pick=rnd)
        many('24',2,lambda r:'w-24-none' in r['heard'],what='24: you said there’s nobody to ask about',extra=dict(fam=[],famask=None))
        many('24',4,lambda r:'her name wrong' in r['h1'] and r['heard'][-1]=='l10-bye' and 'hiwang' in r['heard'],[('doing it again','是')],'24: say she’s Wang Lan, and he believes you')
        got=many('24',8,lambda r:('her name wrong' in r['h1'])==(('l24-hi-mali' not in r['heard']) or 'nc-iam-mali' not in r['heard']),[('doing it again','她叫玛丽')],'24: always say Marie, and it depends on her name')
        many('24',4,lambda r:'younot' in r['heard'] and 'nc-slow' not in r['heard'] and 'yes2' in r['heard'] and 'exactly who you are' in r['h1'],[('tapped you','我是李明')],'24: say you’re Li Ming, and he hears')
        many('24',3,lambda r:'nc-again' in r['heard'] and 'exactly who you are' in r['h1'],[('Make it easy','不是我不是李明')],'24: too long for her, so she asks again')
        b.close()
    print('FAILED' if bad else 'all good')
