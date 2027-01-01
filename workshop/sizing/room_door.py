"""python3 workshop/sizing/room_door.py: photographs the door of the menu's own room, shut and open, on a rainy morning, for Lesson 23. Saves workshop/art/l23-room-shut.png and l23-room-open.png.
The camera is where the menu puts you when you tap the door."""
import json,functools,http.server,threading,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parents[2]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,name in(('open','Jake'),('shut','')):                      # the door stays shut until there's a name on the card
        c=b.new_context(viewport=dict(width=393,height=852),device_scale_factor=3,has_touch=True,is_mobile=True);D=dict(name=name,country='au',finished=[],room=dict(time='Rain',view='lanes'));c.add_init_script(f"localStorage.scene={json.dumps(json.dumps(D))}")
        g=c.new_page();g.set_default_timeout(120000);g.goto(f'http://127.0.0.1:{s.server_port}/index.html');g.wait_for_function('window.__room');g.wait_for_timeout(5000)
        g.evaluate("(document.getElementById('way')).click()");g.wait_for_timeout(9000);g.add_style_tag(content='body>*:not(canvas):not(:has(canvas)){visibility:hidden!important}');g.wait_for_timeout(1500)
        g.screenshot(path=str(R/f'workshop/art/l23-room-{n}.png'));c.close()
    b.close()
