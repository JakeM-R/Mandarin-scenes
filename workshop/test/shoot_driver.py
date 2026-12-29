"""Photographs every expression at phone size: python3 shoot_driver.py OUTFOLDER"""
import sys,pathlib,threading,http.server
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[2];out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=str(root),**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{srv.server_port}/workshop/test/driver.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    def page(w,h):
        g=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=2);g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(r.url) if r.status>399 and 'favicon' not in r.url else None);return g
    g=page(390,844)
    for s in('calm','blink','talk2','talk3','happy','puzzled'):
        g.goto(U+'?show='+s,wait_until='load');g.wait_for_timeout(900);g.screenshot(path=str(out/f'{s}.png'))
    g.goto(U+'?show=calm&place=hotel');g.wait_for_timeout(900);g.screenshot(path=str(out/'hotel-calm.png'));g.goto(U+'?show=happy&place=hotel');g.wait_for_timeout(900);g.screenshot(path=str(out/'hotel-happy.png'))
    g.click('#arrive');g.wait_for_timeout(900);g.screenshot(path=str(out/'arrive.png'));g.wait_for_timeout(5500);g.screenshot(path=str(out/'arrived.png'))
    for w,h in((375,667),(430,932)):
        q=page(w,h);q.goto(U+'?show=calm');q.wait_for_timeout(900);q.screenshot(path=str(out/f'size-{w}.png'))
    g.goto(U);g.wait_for_timeout(300)
    vis=lambda:g.evaluate("[...document.querySelectorAll('.e,.m')].filter(e=>e.style.opacity=='1').map(e=>e.id).join()")
    for n in('Delighted','Puzzled','Lean in','Calm'):g.click(f'text="{n}"');print(n,'->',vis())
    g.click('#blink');print('Blink ->',vis());g.wait_for_timeout(300)
    g.click('#talk');seen={(g.wait_for_timeout(45),vis())[1] for _ in range(40)};print('Talk ->',sorted(seen));g.click('#talk');print('Talk off ->',vis() or 'calm')
    print('errors',er);b.close()
