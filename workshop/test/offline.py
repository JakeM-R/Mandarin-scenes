import sys;sys.argv=['x','8155']
s=open('/tmp/v3.py').read().replace("directory='/home/claude/app'","directory='/home/claude/mandarin-scenes'")
i=s.find('\nif __name__');
import re
s=s[:s.index('    b.close()\n',s.index('def go('))+len('    b.close()\n')]
exec(s)
with sync_playwright() as p:
    go(p,3,.2,(430,932))
    # offline, with an iPhone notch
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');c=b.new_context(viewport=dict(width=390,height=844),device_scale_factor=1.5);g=c.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)))
    d=c.new_cdp_session(g)
    d.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':59,'bottom':34}})
    g.goto(f'http://127.0.0.1:{PORT}/');g.wait_for_selector('#off:not([hidden])',timeout=20000);print('saved',g.evaluate("(async()=>{const k=await caches.keys();return [k,(await (await caches.open(k[0])).keys()).length]})()"))
    c.set_offline(True);g.reload();g.wait_for_timeout(1500)
    print('offline',g.title(),'images broken',g.evaluate("[...document.images].filter(i=>!i.naturalWidth).length"),'fonts',g.evaluate("[...document.fonts].filter(f=>f.status=='loaded').length"))
    print('range',g.evaluate("(async()=>{const r=await fetch('a/hi1.mp3',{headers:{Range:'bytes=0-1'}});return [r.status,r.headers.get('content-range'),(await r.arrayBuffer()).byteLength]})()"))
    g.screenshot(path='/tmp/s1.png');g.fill('#name','Jake');g.locator('#go button').first.click();g.wait_for_timeout(9000);g.screenshot(path='/tmp/s2.png');print(er)
