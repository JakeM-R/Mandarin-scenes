"""python3 workshop/test/notebook.py [folder]: saved practice shows in the notebook, a practice round changes it, copies come back."""
import json,sys,time,datetime,re,random,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import play
from playwright.sync_api import sync_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/nb';pathlib.Path(OUT).mkdir(exist_ok=True);bad=0
def check(n,ok,x=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',n,'' if ok else x)
D=lambda n:(datetime.date.today()-datetime.timedelta(days=n)).isoformat()
W=lambda n,last=0,**k:dict(n=n,seen=n+2,miss=0,last=D(last),up=D(max(last,1)),tested=1,ms=3500,**k)
run=lambda l,d,f,of,ms:dict(v=3,l=l,at=D(d)+'T09:00:00.000Z',kind='meet',first=f,of=of,turns=[dict(ms=ms,ok=1)]*of)
S=dict(name='Jake',call='n-jake',country='au',words='Both',speed='Natural',finished=['01','02','03'],L={},room=dict(time='Night'),days=[D(9),D(8),D(5),D(3),D(1)],
 w={'你好':W(5,1),'你':W(4,1),'我':W(5,1),'叫':W(3,1),'是':W(4,1),'什么':W(2,3),'也':dict(n=0,seen=4,miss=2,last=D(1),down=D(1),bad=1,tested=1),'呢':dict(n=1,seen=4,miss=1,last=D(1),bad=1,tested=1),'人':W(2,1),'对不起':W(1,4),'慢':{**W(1,1),'ms':9000}},
 runs=[run('01',9,3,5,6400),run('01',3,5,5,3700),run('02',5,4,5,5200),run('03',1,3,4,7100)])
def ctx(b,size=(390,844),S=S,d=2):
    c=b.new_context(viewport=dict(width=size[0],height=size[1]),device_scale_factor=d,has_touch=True,service_workers='block',accept_downloads=True);c.add_init_script("if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)));c.add_init_script("window.__fast=8;navigator.canShare=undefined");g=c.new_page();g.er=[] if False else None;er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(60000);return c,g,er
U=f'http://127.0.0.1:{play.PORT}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    c,g,er=ctx(b);g.goto(U);g.wait_for_function('window.__room');g.wait_for_timeout(800)
    g.click('#lb');g.click('#list >> text=Notebook');g.wait_for_selector('#nb.on');g.wait_for_timeout(1200)
    tab=lambda i:(g.click(f'#nb [role=tab] >> nth={i}'),g.wait_for_timeout(900))
    check('progress names you',g.inner_text('#nb h2').startswith('Jake'));t=g.inner_text('#nb .in');check('faster is shown','6.4 seconds to answer at first, 3.7 now' in t,t);g.screenshot(path=OUT+'/1-progress.png')
    tab(1);t=g.inner_text('#nb .in');first=g.inner_text('#nb .w >> nth=0');check('a missed word comes first','missed last time' in first,first);check('eight words at most',g.locator('#nb .w').count()==8);g.screenshot(path=OUT+'/2-practise.png')
    tab(2);check('every word is there',g.locator('#nb .w').count()==30,g.locator('#nb .w').count());g.screenshot(path=OUT+'/3-words.png')
    tab(4);g.screenshot(path=OUT+'/4-setup.png');g.click('#nb >> text=Characters');g.wait_for_timeout(300);check('writing setting saved',g.evaluate("JSON.parse(localStorage.scene).words")=='Characters');check('nothing else lost',g.evaluate("JSON.parse(localStorage.scene).room.time")=='Night')
    with g.expect_download() as dl:g.click('#nb [data-do=copy]')
    f=OUT+'/copy.json';dl.value.save_as(f);check('the copy holds everything',json.load(open(f))['data']['w']['你好']['n']==5)
    g.evaluate("localStorage.scene='{\"name\":\"Someone\"}'");ch=[];g.on('filechooser',lambda c:ch.append(c));g.click('#nb [data-do=load]');g.wait_for_timeout(500);ch[0].set_files(f);g.click('#nb >> text=Yes, replace it');g.wait_for_timeout(1500);check('and comes back',g.evaluate("JSON.parse(localStorage.scene).name")=='Jake')
    check('no errors',not er,er);c.close()
    # sideways scroll and small phones
    for s in((360,640),(844,390),(1280,800)):
        c,g,er=ctx(b,s,d=1);g.goto(U+'?notebook=1');g.wait_for_selector('#nb.on');g.wait_for_timeout(900);w=[]
        for i in range(4):g.click(f'#nb [role=tab] >> nth={i}');g.wait_for_timeout(700);w.append(g.evaluate("(e=>e.scrollWidth-e.clientWidth)(document.querySelector('#nb .page:not(.out) .in'))"))
        g.click('#nb [role=tab] >> nth=1');g.wait_for_timeout(700);g.screenshot(path=f'{OUT}/size-{s[0]}.png');check(f'{s} fits',max(w)<=0,w);check(f'{s} tabs 44 px',g.evaluate("Math.min(...[...document.querySelectorAll('#nb [role=tab]')].map(b=>b.offsetHeight))")>=44);c.close()
    # a new person
    c,g,er=ctx(b,S=dict(name='Ann'),d=1);g.goto(U+'?notebook=1');g.wait_for_selector('#nb.on');g.wait_for_timeout(600);check('back from practice it opens on Practise, and says it’s empty','Finish Lesson 1 first' in g.inner_text('#nb .in'));c.close()
    # practice rounds, played right and with mistakes
    for err in(0,.35):
        random.seed(3);c,g,er=ctx(b,d=1.5);g.goto(U+'?notebook=1');g.wait_for_selector('#nb.on');g.click('#nb [role=tab] >> nth=1');g.wait_for_timeout(800);g.click('#nb >> text=Practise these');g.wait_for_selector('#go .go');g.wait_for_timeout(500)
        if not err:g.screenshot(path=OUT+'/5-start.png')
        g.click('#go .go');g.wait_for_timeout(300);B=g.evaluate('__L.parts[0].beats');check('eight sentences',len(B)==8,len(B))
        if not err:print('    ',[x['ok'][0] for x in B])
        t0=time.time();shot=0
        while time.time()-t0<240 and not g.evaluate("!document.querySelector('#pg').hidden"):
            d=g.evaluate(play.J);T=[x.replace('Jake','{N}') for x in d['tiles']]
            try:
                if T:
                    if not shot and not err:shot=1;g.screenshot(path=OUT+'/6-practice.png')
                    w=[o for q in B if sorted(q['tiles'])==sorted(T) and q['n'].replace('{N}','Jake')[:12] in d['note'] for o in q['ok'] if play.solve(o,T)] or [o for q in B if sorted(q['tiles'])==sorted(T) for o in q['ok'] if play.solve(o,T)]
                    want=play.solve(random.choice(w[:1] if not err else w),T) if random.random()>=err else random.sample(T,2)
                    for x in want:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x.replace("{N}","Jake")}")')).first.click(timeout=500)
                    g.locator('#me button.go').click(timeout=500)
                elif d['go']:g.locator('#me .go').first.click(timeout=300)
            except Exception:pass
            g.wait_for_timeout(40)
        g.wait_for_timeout(500);t=g.inner_text('#pg');check(f'practice finishes ({err})','first time' in t,t[:200]);s=json.loads(g.evaluate('localStorage.scene'));g.screenshot(path=f'{OUT}/7-done{"-mixed" if err else ""}.png')
        check('today is marked',D(0) in s['days']);check('words gained strokes',any(s['w'][z]['n']>S['w'].get(z,{'n':0})['n'] for z in s['w']));check('a stroke a day at most',all(s['w'][z]['n']-S['w'].get(z,{'n':0})['n']<=1 for z in s['w']));check('lesson progress untouched',s['finished']==S['finished'] and '01' in s['L'],s['L'])
        g.click('text=Back to the notebook');g.wait_for_selector('#nb.on');check('back in the notebook',True);check('no errors',not er,er);c.close()
    b.close()
print('FAILED' if bad else 'all good')
