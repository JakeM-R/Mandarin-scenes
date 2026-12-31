"""Photographs the teahouse owner, the cook and the waitress in the real player, at phone size, with every expression, and every set of things on their counters.
python3 shoot_8_9_12.py OUTFOLDER. WHO holds the positions; they're put over whatever the lesson files say."""
import sys,json,pathlib,threading,http.server,re
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[2];out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
WHO={'08':dict(head=85,e=[138,137,113,51],m=[158,175,73,50]),'09':dict(head=85,e=[144,131,102,57],m=[161,175,68,50]),'12':dict(head=50,e=[138,134,114,52],m=[158,176,75,56])}
TRAY={'08':[['i8-teacold'],['i8-tea','i8-tea'],['i8-tea','i8-hotwater'],['i8-tea','i8-water'],['i8-pot'],['i8-tea','i8-tea','i8-hotwater','i8-hotwater'],['i8-milk']],
      '09':[['i9-steamer'],['i9-noodles'],['i9-empty','i8-water'],['i9-rice']],
      '12':[['i12-menu'],['i12-dumplings','i12-buns','i12-pot','i12-cup','i12-water','i9-noodles'],['i9-noodles','i12-buns','i8-teacold','i12-water','i12-eggs'],['i12-dumplings','i12-buns','i12-pot','i12-cup','i9-rice'],['i12-plate','i12-eggs'],['i12-plate']]}
FACE={'calm':(0,0),'blink':(1,0),'talk2':(0,2),'talk3':(0,3),'delighted':(4,4),'puzzled':(5,5)}
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=str(root),**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/lesson.html?l='
SET='''([e,m,t])=>{let s=document.getElementById('force');if(!s){s=document.createElement('style');s.id='force';document.head.append(s)}
 s.textContent='.e,.m{opacity:0!important}#li #e'+e+',#li #m'+m+'{opacity:1!important}#br{animation:none!important}';   // over the player's own blinking
 document.getElementById('li').classList.remove('lean');if(t)document.getElementById('tray').innerHTML=t.map(p=>`<img data-p="${p}" src="a/${p}.png">`).join('')}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);bad=set()
    for l,w in WHO.items():
        for W,HH in((390,844),(375,667),(430,932)):
            g=b.new_page(viewport=dict(width=W,height=HH),device_scale_factor=2);g.on('pageerror',lambda e:bad.add(str(e)));g.on('response',lambda r:bad.add(r.url.split('/')[-1]) if r.status>399 else None)
            def js(route):
                s=(root/f'lesson{l}.js').read_text();a=s.index('who: {')+4;z=s.index('}',a)
                line=re.sub(r"(\be|\bm|head): (\[[^\]]*\]|\d+),? ?",'',s[a:z]);route.fulfill(body=s[:a]+line+', '+json.dumps(w)[1:-1]+s[z:],content_type='text/javascript')
            g.route(f'**/lesson{l}.js*',js);g.add_init_script('window.__fast=8');g.goto(U+l);g.fill('#name','Jake');g.screenshot(path=str(out/f'{l}-start-{W}.png'))
            g.locator('#list button').last.click();g.wait_for_selector('#me .go',timeout=60000);g.click('#me .go');g.wait_for_function("!document.getElementById('li').classList.contains('off')&&document.querySelector('#me .go')",timeout=60000);g.wait_for_timeout(2500)
            if W==390:
                for n,(e,m) in FACE.items():g.evaluate(SET,[e,m,[]]);g.wait_for_timeout(250);g.screenshot(path=str(out/f'{l}-{n}.png'))
            for i,t in enumerate(TRAY[l]):
                g.evaluate(SET,[0,0,t]);g.wait_for_timeout(400);g.screenshot(path=str(out/f'{l}-tray{i}-{W}.png'))
                q=g.evaluate("[...document.querySelectorAll('#tray img')].map(e=>{const r=e.getBoundingClientRect();return[Math.round(r.left),Math.round(r.right),Math.round(r.height),e.naturalWidth]})")
                if q[0][0]<0 or q[-1][1]>W or any(not x[3] for x in q):print(l,W,t,'OFF THE SCREEN OR MISSING',q)
            g.close()
    print('missing or broken:',sorted(bad) or 'nothing');b.close()
