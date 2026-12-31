"""python3 workshop/test/play.py: plays the lessons on simulated phones, right and wrong, and checks they finish."""
import random,threading,http.server,time,pathlib,sys,re
from playwright.sync_api import sync_playwright
ROOT=str(pathlib.Path(__file__).resolve().parents[2]);PORT=8170
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT,**k)
    def log_message(s,*a): pass
    def copyfile(s,a,b):
        try:super().copyfile(a,b)
        except (BrokenPipeError,ConnectionResetError):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),Q).serve_forever,daemon=True).start()
J='''()=>{const q=s=>[...document.querySelectorAll('#me '+s)].filter(e=>!e.disabled&&getComputedStyle(e).pointerEvents!='none');const T=e=>(e.querySelector('b')||e).textContent;const b=document.querySelector('#bub').getBoundingClientRect();return{end:!!document.querySelector('#rows'),note:document.querySelector('#me .note')?.textContent||'',flip:q('.flip').length,now:q('.now').length,tiles:q('.tile').map(T),pair:q('.pair button').map(T),go:q('.go').map(T),gaps:q('.gap').length,mine:[...document.querySelectorAll('#me .mine .wd')].map(T),h:me.offsetHeight/innerHeight,bub:document.querySelector('#bub').className=='gone'?null:[b.left,b.top,b.right],wide:document.documentElement.scrollWidth}}'''
def solve(r,T):
    if not r:return []
    for i,x in enumerate(T):
        if r.startswith(x):
            q=solve(r[len(x):],T[:i]+T[i+1:])
            if q is not None:return [x]+q
def go(p,les,seed,err=0,size=(390,844),fast=8,country='au',shots=None,limit=200,start=None,name='Jake',each=None,still=False):
    # each(page) runs over and over while it plays, to measure or photograph. still turns motion off, so everything is where it ends up
    random.seed(seed);b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport=dict(width=size[0],height=size[1]),device_scale_factor=1.5,reduced_motion='reduce' if still else None);er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else None);g.on('response',lambda r:er.append(r.url) if r.status>=400 else None)
    g.add_init_script(f"window.__fast={fast};window.__heard=[]");g.goto(f'http://127.0.0.1:{PORT}/lesson.html?l={les}');g.fill('#name',name)
    if g.locator('#call button').count():g.locator('#call button').first.click()
    if g.locator('#land').count():g.select_option('#land',country)
    if shots:g.screenshot(path=f'/tmp/{shots}-000.png')
    if start is None:g.click('#go .go')
    else:g.locator('#list button').nth(start).click()
    g.wait_for_timeout(200);A=g.evaluate("({p:__L.parts,t:__L.turns,c:Object.fromEntries(Object.entries(__L.clips).map(([k,v])=>[k,v.t]))})")
    t0=time.time();n=0;prev='';taps=0;tall=0;low=999;N=lambda x:re.sub('[，。！？]','',x).replace(name,'{N}');goods=[re.sub('[，。！？]','',x) for t in A['t'] for v in (t['v'].values() if t.get('v') else [t]) for x in v['good']]
    pick=lambda x:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x.replace("{N}",name)}")')).first.click(timeout=400)
    while time.time()-t0<limit:
        g.wait_for_timeout(30);d=g.evaluate(J)
        if d['end']:break
        if each:each(g)
        if d['bub'] and (d['bub'][0]<-1 or d['bub'][2]>size[0]+1 or d['bub'][1]<30):er.append(f"bubble off screen {d['bub']}")
        if d['wide']>size[0]:er.append('too wide')
        tall=max(tall,d['h']);key=d['note']+str(d['go'])+str(d['pair'])
        if shots and key!=prev and (d['note'] or d['go']):prev=key;g.wait_for_timeout(1100 if fast==1 else 170);n+=1;g.screenshot(path=f'/tmp/{shots}-{n:03d}.png')
        try:
            if g.locator('#me .cash button').count():
                # money: put down what was asked for, or, on a wrong turn, one note; now and then, ask to hear it again
                say=g.locator('#me .sm');G=g.evaluate('window.__G||[]');c=g.evaluate('__heard.filter(x=>/-(t|b|u)\\d/.test(x)).pop()')or'0';n=int(re.sub(r'\D','',c))
                if say.count() and random.random()<max(err,.15):say.first.click(timeout=300);continue
                if random.random()<err:n=5
                g.evaluate('''n=>{const q=s=>[...document.querySelectorAll('#me '+s)];q('.pile button').forEach(()=>q('.pile button')[0].click());for(const v of[20,10,5,1])while(n>=v){q('.cash .n'+v)[0].click();n-=v}q('.go')[0].click()}''',n)
            elif d['pair']:
                beat=next(q for P in A['p'] for q in P.get('beats',[]) if q['k']=='ear' and q['o']==d['pair'])
                g.locator('#me .pair button').nth(random.randrange(2)).click(timeout=300);g.wait_for_timeout(350)
            elif d['flip']:g.locator('#me .flip').first.click(timeout=300)
            elif d['now']:g.locator('#me .now').first.click(timeout=300)
            elif d['tiles']:
                T=list(map(N,d['tiles']))
                if 'That’s what I said' in d['go'] or g.locator('#me button.go').count():
                    c=[w for P in A['p'] for q in P.get('beats',[]) if q['k']=='free' and sorted(q['tiles'])==sorted(T) for w in q['ok']] or [x for x in map(lambda x:N(re.sub('[，。！？]','',x)),g.evaluate('window.__G||[]')) if solve(x,T)] or [x for x in goods if solve(x,T)]
                    want=random.choice(c) if c and random.random()>=err else None
                    for x in (solve(want,T) if want else random.sample(T,random.randint(1,min(4,len(T))))):pick(x)
                    g.locator('#me button.go').click(timeout=400)
                else:
                    F=[q for P in A['p'] for q in P.get('beats',[]) if q['k']=='fill' and len(q['ok'])==len(d['mine'])+d['gaps'] and set(T)<=set(q['tiles']) and list(map(N,d['mine']))==q['ok'][:len(d['mine'])]]
                    pick(random.choice(T) if random.random()<err or not F else F[0]['ok'][len(d['mine'])])
            elif d['go']:g.locator('#me .go').first.click(timeout=300)
            taps+=1
        except Exception as e:pass
    print(les,seed,country,size,'FINISHED' if d['end'] else 'STUCK '+str(d),'%.0fs'%(time.time()-t0),'tallest %.0f%%'%(tall*100),sorted(set(er))[:6],flush=True)
    if shots:g.screenshot(path=f'/tmp/{shots}-end.png',full_page=False)
    st=g.evaluate("localStorage.getItem('scene')");b.close();return st
if __name__=='__main__':
    with sync_playwright() as p:
        for a in [('01',1),('01',2,.35,(375,667)),('02',3),('02',4,.35,(375,620),8,'id'),('03',5),('03',6,.35,(375,667),8,'nz'),('03',7,.5,(430,932),8,'us'),('03',8,.1),('04',9),('04',10,.35,(375,667)),('04',11,.5),('05',12),('05',13,.35,(375,620)),('06',14),('06',15,.4,(375,667),8,'nz'),('07',16),('07',17,.35,(375,667)),('08',18),('08',19,.35,(375,620)),('08',20,.5),('09',21),('09',22,.35,(375,667))]:
            if len(sys.argv)<2 or a[0] in sys.argv[1:]:
                import json;w=json.loads(go(p,*a))['w'];print('   words tracked',len(w),'with a stroke',sum(x['n']>0 for x in w.values()))
