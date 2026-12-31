import http.server,threading,functools,json
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):0
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8203),functools.partial(H,directory='/home/claude/ms')).serve_forever,daemon=True).start()
G={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    for l in['07','08','09','10','11','12']:
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);g=c.new_page()
        g.add_init_script("localStorage.setItem('scene',JSON.stringify(%s));window.__fast=6"%json.dumps(dict(name='Jake',country='au',call=False,finished=['%02d'%i for i in range(1,int(l))],hotel='r245')))
        g.goto(f'http://127.0.0.1:8203/lesson.html?l={l}');g.locator('#list button').last.click();g.wait_for_selector('#me .go',timeout=60000);g.wait_for_timeout(600);g.click('#me .go');g.wait_for_timeout(1500)
        g.wait_for_function("(()=>{const r=document.querySelector('#li').getBoundingClientRect();return r.left<200&&!document.querySelector('#li').classList.contains('walk')&&document.querySelector('#me button')})()",timeout=60000);g.wait_for_timeout(1800);G[l]={}
        for k in'ab':
            if k=='b':
                g.evaluate("document.getElementById('zz').textContent=''");g.locator('#me button').first.click();g.wait_for_selector('#me .tile',timeout=9000);g.wait_for_timeout(1500)
            G[l][k]=g.evaluate("+(document.getElementById('me').getBoundingClientRect().top).toFixed(1)")
            g.evaluate("c=>{(document.getElementById('zz')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'zz'}))).textContent=c}","#pan,#pan *,#li,#li *,#desk,#desk *,#map,#map *,#bub,#bub *,#top,#top *{visibility:hidden!important}html,body,#app,#cam{background:none!important}*{animation:none!important}")
            g.wait_for_timeout(200);g.screenshot(path=f'w/{l}-{k}.png',omit_background=True)
        c.close()
json.dump(G,open('ui.json','w'));print(G)
