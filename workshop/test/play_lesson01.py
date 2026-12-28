import random,threading,http.server,sys
from playwright.sync_api import sync_playwright
PORT=int(sys.argv[1]) if len(sys.argv)>1 else 8150
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/home/claude/app',**k)
    def log_message(s,*a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),Q).serve_forever,daemon=True).start()
J='''()=>{const q=s=>[...document.querySelectorAll('#me '+s)].filter(e=>!e.disabled&&getComputedStyle(e).pointerEvents!='none');const T=e=>(e.querySelector('b')||e).textContent;return{end:!!document.querySelector('#rows'),note:document.querySelector('#me .note')?.textContent||'',flip:q('.flip').length,now:q('.now').length,tiles:q('.tile').map(T),pair:q('.pair button').map(T),go:q('.go').map(T),gaps:q('.gap').length,mine:[...document.querySelectorAll('#me .mine .wd')].map(T),h:me.offsetHeight/innerHeight,over:document.querySelector('#bub').getBoundingClientRect().top,seg:[...document.querySelectorAll('#segs b')].map(b=>parseInt(b.style.width)).reduce((a,b)=>a+b,0)}}'''
def solve(r,T):
    if not r:return []
    for i,x in enumerate(T):
        if r.startswith(x):
            q=solve(r[len(x):],T[:i]+T[i+1:])
            if q is not None:return [x]+q
CUTS=0
def go(p,seed,err=0,size=(390,844),fast=8,shots=None,start=None,words=None,limit=120):
    import time
    random.seed(seed);b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport=dict(width=size[0],height=size[1]),device_scale_factor=1.5);er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'ERR_' not in m.text else None)
    g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    g.add_init_script(f"window.__fast={fast}");g.goto(f'http://127.0.0.1:{PORT}/index.html');g.fill('#name','Jake');g.locator('#call button').first.click()
    if words:g.click(f'text="{words}"')
    A=g.evaluate("({p:LESSON.parts,t:LESSON.turns,c:Object.fromEntries(Object.entries(LESSON.clips).map(([k,v])=>[k,v.t]))})")
    if start is None:g.click('#go .go')
    else:g.locator('#list button').nth(start).click()
    t0=time.time();n=0;prev='';taps=0;tall=0;notes=[];hi=99
    N=lambda x:''.join(c for c in x if c not in '，。！？').replace('Jake','{N}')
    while time.time()-t0<limit:
        g.wait_for_timeout(30);d=g.evaluate(J)
        if d['end']:break
        if CUTS and not d['note'] and not d['tiles'] and not d['pair']:
            n+=1;g.wait_for_timeout(170);g.screenshot(path=f'/tmp/K-{n:03d}.png',scale='css')
        key=d['note']+str(d['tiles'])+str(d['mine'])+str(d['go'])
        if d['note'] and key!=prev:
            prev=key;tall=max(tall,d['h']);notes.append(d['note'])
            if shots:g.wait_for_timeout(900 if fast==1 else 160);n+=1;g.screenshot(path=f'/tmp/{shots}-{n:03d}.png')
        try:
            if d['pair']:
                src=g.evaluate("document.querySelector('#bub').className=='gone'?'':1")
                B=next(q for P in A['p'] for q in P.get('beats',[]) if q['k']=='ear' and q['o']==d['pair']);want=random.randrange(2);g.locator('#me .pair button').nth(want if random.random()>=err else 1-want).click(timeout=300);taps+=1;g.wait_for_timeout(500)
            elif d['flip']:g.locator('#me .flip').first.click(timeout=300);taps+=1
            elif d['now']:g.locator('#me .now').first.click(timeout=300);taps+=1
            elif d['tiles']:
                T=d['tiles'];ok=None
                for P in A['p']:
                    for q in P.get('beats',[]):
                        if q['k']=='fill' and d['gaps'] and sorted(map(N,T))and set(map(N,T))<=set(q['tiles']) and 'That’s what I said' not in d['go']:ok=ok or q
                if 'That’s what I said' in d['go'] or d['mine']==[] and d['gaps']==1 and len(T)>1 and g.locator('#me button.go').count():
                    want=None
                    for P in A['p']:
                        for q in P.get('beats',[]):
                            if q['k']=='free' and set(q['tiles'])==set(map(N,T)):want=q['ok'][0]
                    if not want or random.random()<err:
                        c=['你好'] if '好' in T else (['你是李明吗'] if '李明' in T and len(T)>7 else ['我叫{N}','不是我叫{N}'])
                        want=random.choice(c)
                        if random.random()<err:want=None
                    seq=solve(want,list(map(N,T))) if want else random.sample(list(map(N,T)),random.randint(1,4))
                    for x in seq or [N(T[0])]:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x.replace("{N}","Jake")}")')).first.click(timeout=400);taps+=1
                    if shots:g.wait_for_timeout(60);n+=1;g.screenshot(path=f'/tmp/{shots}-{n:03d}.png')
                    g.locator('#me button.go').click(timeout=400);taps+=1
                else:
                    F=[q for P in A['p'] for q in P.get('beats',[]) if q['k']=='fill' and len(q['ok'])==len(d['mine'])+d['gaps'] and set(map(N,T))<=set(q['tiles'])];x=random.choice(T) if random.random()<err or not F else F[0]['ok'][len(d['mine'])].replace('{N}','Jake');g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x}")')).first.click(timeout=300);taps+=1
            elif d['go']:g.locator('#me .go').first.click(timeout=300);taps+=1
        except Exception as e:pass
    print(seed,size,'FINISHED' if d['end'] else 'STUCK '+str(d),'%.0fs'%(time.time()-t0),'taps',taps,'tallest %.0f%%'%(tall*100),sorted(set(er)),flush=True)
    if shots:g.screenshot(path=f'/tmp/{shots}-end.png');open(f'/tmp/{shots}.txt','w').write('\n'.join(notes))
    b.close()
