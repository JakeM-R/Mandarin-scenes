"""python3 workshop/test/life.py: plays Lessons 4 to 12 in the real app and checks what moves in the background: that each thing starts at its moment, only at places it belongs, never in front of anyone, and not at all with reduced motion."""
import json,threading,http.server,pathlib
from playwright.sync_api import sync_playwright
R=str(pathlib.Path(__file__).resolve().parents[2])
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=R,**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
S=dict(name='Jake',country='au',call=False,hotel='r245',rides=['hello','back','china']);bad=[];er=[]
WATCH="""const t=setInterval(()=>{if(!window.LIFE||LIFE.__w)return;LIFE.__w=1;window.__cues=[];window.__plays=[];const c=LIFE.cue,p=LIFE.play;LIFE.cue=m=>{const d=c(m);__cues.push([m,Math.round(d)]);return d};LIFE.play=(k,n)=>{__plays.push([k,n%8]);return p(k,n)}},1);"""
ok=lambda c,m:(None if c else bad.append(m))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    def page(l,done=(),**k):
        c=b.new_context(viewport=dict(width=393,height=852),**k);s=dict(S,finished=['%02d'%i for i in range(1,int(l))],L={l:dict(at=0,done=list(done))});c.add_init_script("window.__fast=6;"+WATCH+"if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(s)));g=c.new_page();g.on('pageerror',lambda e:er.append((l,str(e))));g.goto(f'{U}lesson.html?l={l}');return c,g
    for i in range(4,13):
        l='%02d'%i;c,g=page(l);g.locator('#go .go').click();g.wait_for_timeout(50);g.evaluate('__L.parts.forEach(p=>p.beats&&(p.beats.length=0))');g.wait_for_timeout(9000 if l!='04' else 14000)
        o=g.evaluate("(()=>{const e=document.getElementById('life'),p=document.getElementById('pan'),L=document.getElementById('li');return[!e.hidden,e.parentElement==p,!!(p.compareDocumentPosition(L)&4),Math.abs(e.getBoundingClientRect().width/p.getBoundingClientRect().width-(parseFloat(getComputedStyle(document.getElementById('app')).getPropertyValue('--ow'))||100)/100)<.01]})()");ok(all(o),f'{l} canvas {o}')
        cues=g.evaluate('__cues');want=g.evaluate("(l=>Object.keys(LIFE.V[l].cue).filter(k=>/^\\d|arrive|meet/.test(k)))",l);seen=[str(x[0]) for x in cues];ok(all(w in seen for w in want),f'{l} wanted {want}, saw {seen}');print(l,cues,g.evaluate('__plays'))
        g.locator('#leave').click();g.wait_for_timeout(200);k=g.evaluate('__plays.length');g.wait_for_timeout(2500);ok(g.evaluate('__plays.length')==k,f'{l} still playing after leaving')
        # the last conversation
        g.evaluate('__cues.length=__plays.length=0');g.locator('#list button').last.click();g.wait_for_timeout(1500);cues=g.evaluate('__cues');ok(any(x[0]=='meet' for x in cues) or l=='06',f'{l} no meet cue {cues}')
        c.close()
        c,g=page(l,reduced_motion='reduce');g.locator('#go .go').click();g.wait_for_timeout(2500);ok(g.evaluate("(()=>{const c=document.getElementById('life'),d=c.getContext('2d').getImageData(0,0,780,c.height).data;return d.every(v=>!v)})()"),f'{l} moves with reduced motion');c.close()
    # other lessons don't have it
    for l in('01','03','13'):
        c,g=page(l);g.locator('#go .go').click();g.wait_for_timeout(1200);ok(g.evaluate("document.getElementById('life').hidden"),f'{l} has a canvas');c.close()
    b.close()
print('errors',er,'bad',bad)
