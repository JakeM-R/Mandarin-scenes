"""python3 workshop/test/papers.py [folder for pictures] [lessons, such as 07 08]: the notebook's papers from Lesson 7 on, and the lantern, umbrella and photo.
Each lesson is finished, on two sizes of phone: the notebook opens at its paper, the paper fits, and its recording is the right one and plays. Lessons after COURSE.live are opened up for the test only."""
import sys,json,pathlib,datetime,re
sys.path.insert(0,str(pathlib.Path(__file__).parent));import play
from playwright.sync_api import sync_playwright
R=pathlib.Path(play.ROOT);OUT=sys.argv[1] if len(sys.argv)>1 else None;bad=0
if OUT:pathlib.Path(OUT).mkdir(parents=True,exist_ok=True)
# what each should play, from the 'For the notebook' tables in workshop/lessons-*-needs.md
TABLE={m[1]:m[2] for f in sorted((R/'workshop').glob('lessons-*-needs.md')) for m in re.finditer(r'^\| (\d\d) \|.*?`([\w-]+)` \|$',f.read_text(),re.M)}
LIVE=int(re.search(r'live: (\d+)',(R/'course.js').read_text())[1]);HAVE=re.findall(r"^  '(\d\d)': \{ n:",(R/'papers.js').read_text(),re.M);DO=sys.argv[2:] or HAVE
def check(n,ok,x=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',n,'' if ok else x,flush=True)
OB={'12':('lantern','Chapter 2: Eating and paying',['x-hi']),'18':('umbrella','Chapter 3: Getting around',['l18-arrived']),'24':('photo','Chapter 4: People',['l24-fin','w-24-wetoo'])}
F=lambda n:['%02d'%i for i in range(1,n+1)]
HEAR="const P=HTMLMediaElement.prototype.play;window.__p=[];HTMLMediaElement.prototype.play=function(){const a=this,r=P.call(a);__p.push(a.src);r.then(()=>__p.push('ok'),e=>__p.push('no '+e));return r};"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    def room(S,q='',size=(393,852),live=None):
        c=b.new_context(viewport=dict(width=size[0],height=size[1]),device_scale_factor=2,reduced_motion='reduce');c.add_init_script(HEAR+"if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(dict(dict(name='Jake',country='au',call=False,hotel='r245'),**S))));g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.on('response',lambda r:r.status>=400 and 'favicon' not in r.url and g.er.append(r.url));g.set_default_timeout(60000)
        if live:c.route('**/course.js',lambda r:r.fulfill(content_type='text/javascript; charset=utf-8',body=(R/'course.js').read_text().replace(f'live: {LIVE}',f'live: {live}')))
        g.goto(f'http://127.0.0.1:{play.PORT}/index.html{q}');g.wait_for_function('window.__room');g.wait_for_timeout(1100);return g
    V=lambda g:json.loads(g.evaluate('localStorage.scene'));H=lambda g:g.inner_text('#h') if g.evaluate("document.querySelector('#panel').classList.contains('on')") else ''
    def pic(g,n):
        if OUT:g.screenshot(path=f'{OUT}/{n}.png')
    check('every paper is in the tables, and plays what its table says',all(k in TABLE for k in HAVE),[k for k in HAVE if k not in TABLE])
    def opened(g,id,w,extra=''):
        n=int(id);g.wait_for_selector('#nb.on');g.wait_for_timeout(500);t=g.inner_text('#nb .page');m=g.evaluate("""()=>{const c=document.querySelector('#nb .keep canvas'),r=c.getBoundingClientRect(),p=document.querySelector('#nb .page').getBoundingClientRect(),l=document.querySelector('#nb .keep').parentNode.querySelector('.link').getBoundingClientRect();return{n:c.getAttribute('aria-label'),in:r.left>=p.left&&r.right<=p.right&&r.top>=p.top&&r.bottom<=p.bottom,link:l.bottom-10<=p.bottom,h:r.height,w:r.width}}""")
        check(f'{w} {id}{extra}: opens at its paper, all of it in view',m['in'] and (m['link'] or w<380) and 'You brought back' in t,m);check(f'{w} {id}{extra}: {n} papers stuck in',g.locator('#nb .keep canvas').count()==n,g.locator('#nb .keep canvas').count())
        g.evaluate('__p.length=0');g.locator('#nb .link').first.click();g.wait_for_timeout(500);P=g.evaluate('__p');check(f'{w} {id}{extra}: plays {TABLE[id]}',P and P[0].endswith(f'/a/{TABLE[id]}.mp3') and 'ok' in P,P);pic(g,f'{id}{extra}-{w}');check(f'{w} {id}{extra}: no errors',not g.er,g.er)
    for size in((393,852),(375,667)):
        for id in DO:
            n=int(id);runs=[dict(v=3,l=l,at=f'2026-12-{28+i%2}T10:00:00Z',kind='meet',first=5,of=6,turns=[]) for i,l in enumerate(F(n))]
            g=room(dict(finished=F(n),runs=runs,room=dict(time='Dusk',lamp=True,got=F(n-1))),f'?done={id}',size,24 if n>LIVE else None);w=size[0]
            if id in OB:
                k,h,au=OB[id];check(f'{w} {id}: the {k} comes first',H(g)==h,H(g))
                for i,a in enumerate(au):g.evaluate('__p.length=0');g.locator('#body .go').nth(i).click();g.wait_for_timeout(500);P=g.evaluate('__p');check(f'{w} {id}: the {k} plays {a}',P and P[0].endswith(f'/a/{a}.mp3') and 'ok' in P,P)
                pic(g,f'{id}-{k}-{w}');g.evaluate(f'NOTEBOOK.fresh="{id}";NOTEBOOK.open(3)')
            opened(g,id,w);g.context.close()
    if not sys.argv[2:]:
        R0=dict(time='Dusk',view='Old lanes',lamp=True);names=lambda g:(g.click('#lb'),g.inner_text('#list'))[1]
        # finished before any of this existed, so 'got' stops at 06
        g=room(dict(finished=F(12),days=['2026-12-30'],room=dict(R0,got=F(6))));g.wait_for_timeout(1500);check('already finished chapter 2: shown the lantern, once',H(g)=='Chapter 2: Eating and paying' and '12' in V(g)['room']['got'],H(g));g.evaluate('NOTEBOOK.open(3)');g.wait_for_selector('#nb.on');check('and all twelve papers are there',g.locator('#nb .keep canvas').count()==12);g.reload();g.wait_for_function('window.__room');g.wait_for_timeout(2200);check('not shown twice',H(g)=='',H(g));L=names(g);check('key and lantern are both in the room','Room key' in L and 'Paper lantern' in L,L);check('no errors',not g.er,g.er);g.context.close()
        g=room(dict(finished=F(9),days=['2026-12-30'],room=dict(R0,got=F(6))));L=names(g);check('halfway through chapter 2: no lantern yet','lantern' not in L,L);g.evaluate('NOTEBOOK.open(3)');g.wait_for_selector('#nb.on');check('nine papers',g.locator('#nb .keep canvas').count()==9);g.context.close()
        g=room(dict(finished=F(24),days=['2026-12-30'],room=dict(R0,got=F(24))),'?done=14');check('lessons that aren’t open: nothing shown',H(g)=='' and not g.locator('#nb').count());g.evaluate('NOTEBOOK.open(3)');g.wait_for_selector('#nb.on');check(f'and their papers stay hidden',g.locator('#nb .keep canvas').count()==LIVE,g.locator('#nb .keep canvas').count());check('no errors',not g.er,g.er);g.context.close()
        # a copy saved by an early version: Lesson 1 marked only by 'done', and the room's old time of day
        g=room(dict(done=[0,1,2,3,4,5],finished=F(8),hotel=None,room=dict(time='Dawn',view='Old lanes',lamp=False)));check('an older saved copy opens',not g.er and g.evaluate('__r.S.time')=='Day',g.er);g.evaluate('NOTEBOOK.open(3)');g.wait_for_selector('#nb.on');check('with its eight papers',g.locator('#nb .keep canvas').count()==8);g.context.close()
        L=names(g:=room(dict(finished=F(24),days=['2026-12-30'],room=dict(R0,got=F(24)))));check('chapters that aren’t open: no umbrella, no photo','umbrella' not in L and 'Photo' not in L,L);g.context.close()
        # every chapter finished before its object existed: shown each of them once, in order, one each time you come in
        g=room(dict(finished=F(24),days=['2026-12-30'],room=dict(R0,got=F(6))),live=24)
        for k in('12','18','24'):g.wait_for_timeout(1200);check(f'already finished: shown the {OB[k][0]}',H(g)==OB[k][1],H(g));g.reload();g.wait_for_function('window.__room');g.wait_for_timeout(1000)
        g.wait_for_timeout(1200);check('then nothing more',H(g)=='',H(g));check('no errors',not g.er,g.er);g.context.close()
        # papers that show what's saved: every ticket Lesson 15 can leave, and families of every size, with nothing assumed
        for t in(None,'ok','city','day','half','back','oneway','nonsense'):
            k=t if t in('city','day','half','back','oneway') else 'ok';g=room(dict(finished=F(15),ticket=t,room=dict(R0,got=F(14))),'?done=15',live=24);g.wait_for_selector('#nb.on');g.wait_for_timeout(500);g.evaluate('__p.length=0');g.locator('#nb .link').first.click();g.wait_for_timeout(400);P=g.evaluate('__p');check(f'ticket {t}: plays tk-r-{k}',P and P[0].endswith(f'tk-r-{k}.mp3') and 'ok' in P,P);pic(g,f'ticket-{t}');g.context.close()
        g=room(dict(finished=F(3),room=dict(R0,got=F(3))));draw=lambda fam:g.evaluate("f=>{const t=[],o=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(a){t.push(a);return o.apply(this,arguments)};PAPER['20']({fam:f});CanvasRenderingContext2D.prototype.fillText=o;return t}",fam);Z=dict(gege='哥哥',jiejie='姐姐',didi='弟弟',meimei='妹妹',haizi='孩子',baba='爸爸',mama='妈妈')
        check('nobody named: you and a cup of tea',all(sorted(draw(x))==sorted(['我','茶']) for x in(None,[],['aunt'],'mama')));check('only the people named, and you',all(sorted(draw(x))==sorted([Z[k] for k in x]+['我']) for x in([k] for k in Z)) and sorted(draw(list(Z)))==sorted([*Z.values(),'我']));g.context.close()
        # the lantern by tapping it, at each time of day, and what's near it
        for t in('Dusk','Night','Rain','Day'):
            g=room(dict(finished=F(12),days=['2026-12-30'],room=dict(R0,time=t,got=F(12))));pic(g,f'lantern-{t}-room');d=g.evaluate("(()=>{const m=new DOMMatrix(getComputedStyle(document.querySelector('#dots .lantern')).transform);return[m.e,m.f]})()");g.mouse.click(*d);g.wait_for_timeout(700);check(f'{t}: tapping the lantern opens it',H(g)=='Chapter 2: Eating and paying',H(g));pic(g,f'lantern-{t}-close');g.context.close()
        for size in((393,852),(375,667)):
            g=room(dict(finished=F(24),days=['2026-12-%02d'%i for i in range(1,31)],room=dict(R0,got=F(24)+['cat7','cat14','cat30'],own=['moon','bridge'],hang=dict(pic1='moon',pic2='bridge'),cat='Mochi')),'',size,24);w=size[0]
            for k in('window','card','speaker','notebook','lantern','key','cat','door','pic1','pic2','umbrella','photo'):
                # turn to face each thing, and tap the middle of its light
                d=g.evaluate("""k=>{const e=document.querySelector('#dots .'+k);return 1}""",k);at=dict(window=[.7,1.75,-1],card=[1.09,.88,-.46],speaker=[1.37,.9,-.66],notebook=[.65,.83,-.47],lantern=[1.5,2.2,-.56],key=[1.71,1.2,.015],cat=[.66,1.12,-.95],door=[-1.74,1.15,-.12],pic1=[-1.2,1.62,-1],pic2=[-1.8,1.6,1.62],umbrella=[-1.64,.72,.88],photo=[1.66,1.82,-.3])[k];g.evaluate(f'__cam([.58,1.5,1.72,{at[0]},{at[1]},{at[2]}])');g.wait_for_timeout(700);e=g.evaluate("(k=>{const m=new DOMMatrix(getComputedStyle(document.querySelector('#dots .'+k)).transform);return[m.e,m.f]})('%s')"%k);g.mouse.click(*e);g.wait_for_timeout(900);got=H(g);ok={'window':'What’s outside?','card':'Who are you?','speaker':'How fast should people speak?','lantern':'Chapter 2: Eating and paying','key':'Chapter 1: First evening','cat':'Mochi','door':'Where to?','pic1':'What hangs here?','pic2':'What hangs here?','umbrella':'Chapter 3: Getting around','photo':'Chapter 4: People'}
                if k=='notebook':check(f'{w}: the notebook still opens',g.locator('#nb.on').count()==1);g.click('#nb .shut');g.wait_for_timeout(600)
                else:check(f'{w}: {k} still opens',got==ok[k],got);g.click('#back');g.wait_for_timeout(300)
            check('no errors',not g.er,g.er);g.context.close()
        # offline: the whole app saved, then the network gone
        c=b.new_context(viewport=dict(width=393,height=852));c.add_init_script(HEAR);g=c.new_page();g.set_default_timeout(90000);g.goto(f'http://127.0.0.1:{play.PORT}/index.html');g.evaluate("navigator.serviceWorker.ready.then(()=>1)");g.evaluate("s=>localStorage.scene=s",json.dumps(dict(name='Jake',country='au',finished=F(12),hotel='r245',room=dict(R0,got=F(6)))));c.set_offline(True);g.reload();g.wait_for_function('window.__room');g.wait_for_timeout(2500);check('offline: the lantern turns up',H(g)=='Chapter 2: Eating and paying',H(g));g.click('#body .go');g.wait_for_timeout(600);check('offline: and plays','ok' in g.evaluate('__p'),g.evaluate('__p'));g.evaluate('NOTEBOOK.open(3)');g.wait_for_selector('#nb.on');check('offline: twelve papers',g.locator('#nb .keep canvas').count()==12);L=g.locator('#nb .link');n=0
        for i in range(L.count()):
            g.evaluate('__p.length=0');L.nth(i).click();g.wait_for_timeout(350);n+='ok' in g.evaluate('__p')
        check('offline: all twelve recordings play',n==12,n);c.close()
    b.close()
print('FAILED' if bad else 'all good')
