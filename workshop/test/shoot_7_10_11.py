"""python3 workshop/test/shoot_7_10_11.py FOLDER: photographs Lessons 7, 10 and 11 in the real player, every expression and everything that stands on the table.
Uses a scratch copy with lessons-7-10-11-player.patch applied if it isn't in yet. Nothing in the repo is changed."""
import shutil,subprocess,tempfile
import sys,json,threading,http.server,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parents[2];O=pathlib.Path(sys.argv[1]);O.mkdir(parents=True,exist_ok=True)
T=pathlib.Path(tempfile.mkdtemp())/'app';shutil.copytree(R,T,ignore=shutil.ignore_patterns('.git','art'))
if 'WHO.tall' not in (T/'lesson.html').read_text():subprocess.run(['patch','-p1','-i','workshop/lessons-7-10-11-player.patch'],cwd=T,check=True,capture_output=True)
R=str(T)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=R,**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
S=dict(name='Jake',country='au',call=False,finished=['%02d'%i for i in range(1,12)],hotel='r245');er=[]
F={'calm':(0,0),'blink':(1,0),'talk':(0,2),'wide':(0,3),'delighted':(4,4),'puzzled':(5,5)}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    def go(les,w,h,name,trays,faces=F):
        c=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=2);c.add_init_script("window.__fast=9;if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page();g.on('pageerror',lambda e:er.append((les,str(e))));g.on('response',lambda r:er.append((les,r.url)) if r.status>399 and 'favicon' not in r.url else None)
        g.goto(f'http://127.0.0.1:{srv.server_port}/lesson.html?l={les}');n=g.locator('#list button').count();g.locator('#list button').nth(n-1).click()
        for _ in range(200):
            g.wait_for_timeout(50)
            if g.locator('#me .tile').count():break
            if g.locator('#me .go').count():
                try:g.locator('#me .go').first.click(timeout=300)
                except Exception:pass
        g.wait_for_timeout(1500)
        g.add_style_tag(content='#br{animation:none!important}')
        for f,(e,m) in faces.items():
            g.evaluate("([e,m])=>{let s=document.getElementById('zz')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'zz'}));s.textContent='#li .e,#li .m{opacity:0!important;transition:none!important}'+(e?`#li #e${e}{opacity:1!important}`:'')+(m?`#li #m${m}{opacity:1!important}`:'')}",[e,m]);g.wait_for_timeout(120);g.screenshot(path=str(O/f'{name}-{f}.png'))
        for i,t in enumerate(trays):
            g.evaluate("t=>{document.getElementById('tray').innerHTML=t.map(p=>`<img src='a/${p}.png'>`).join('')}",t);g.wait_for_timeout(700);g.screenshot(path=str(O/f'{name}-t{i}.png'))
        c.close()
    calm={'calm':(0,0)}
    T10=[['i10-steamer','i10-eggs','i10-fruit'],['i10-bun','i10-bigbun'],['i10-bigbun','i10-bigbun'],['i10-plate']];T11=[['i11-small'],['i11-big'],['i11-big','i11-jumper'],['i11-small','i11-jumper']]
    go('07',390,844,'7',[]);go('10',390,844,'10',T10);go('11',390,844,'11',T11)
    for w,h in((375,667),(430,932)):go('07',w,h,f'7-{w}',[],calm);go('10',w,h,f'10-{w}',T10[:2],calm);go('11',w,h,f'11-{w}',T11[1:3],calm)
    print('errors',er);b.close()
