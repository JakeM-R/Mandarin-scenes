"""python3 workshop/room/ideas/shoot.py OUT [idea ...]: photographs the ideas for chapters 3 and 4 in the real room, from where you stand and up close."""
import sys,json,pathlib
H=pathlib.Path(__file__).resolve();sys.path.insert(0,str(H.parents[2]/'test'));import play
from playwright.sync_api import sync_playwright
HOME=[.58,1.5,1.72]
V={'clock':([1.5,1.55,.5],[.92,1.66,.44],[1.76,1.68,.44]),'umbrella':([-1.5,1.0,.75],[-.72,.72,1.02],[-1.72,.42,.9]),'phone':([-1.5,.9,1.4],[-.98,1.0,1.56],[-1.6,.55,1.5]),
'photo':([1.5,1.55,-.35],[1.06,1.78,-.2],[1.69,1.75,-.3]),'poster':([1.5,1.45,.9],[.55,1.55,.97],[1.79,1.45,.97]),'tea':([-1.5,.9,1.4],[-1.0,1.02,1.56],[-1.6,.55,1.5])}
OUT=pathlib.Path(sys.argv[1]);OUT.mkdir(parents=True,exist_ok=True)
S=dict(name='Jake',country='au',call=False,hotel='r245',finished=['%02d'%i for i in range(1,25)],days=['2026-12-01'],room=dict(time='Dusk',view='Old lanes',lamp=True,got=['%02d'%i for i in range(1,25)]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for k in sys.argv[2:] or V:
        g=b.new_page(viewport=dict(width=393,height=620),device_scale_factor=2);g.on('pageerror',lambda e:print(k,e));g.on('console',lambda m:m.type=='error' and print(k,m.text[:500]))
        g.route('**/papers.js',lambda r:r.fulfill(content_type='text/javascript; charset=utf-8',body=(H.parents[3]/'papers.js').read_text()+'\n'+(H.parent/'ideas.js').read_text()))
        g.add_init_script(f"window.IDEA='{k}';window.IDEA_TIME='2026-12-18T09:41:12';localStorage.scene="+json.dumps(json.dumps(S)));g.goto(f'http://127.0.0.1:{play.PORT}/index.html');g.wait_for_function('window.__room',timeout=60000);g.add_style_tag(content='#dots,#hint,#top,#way{display:none!important}');g.evaluate('window.IDEA_WAIT')
        t,c,l=V[k]
        for n,s in(('room',[*HOME,*t]),('close',[*c,*l])):g.evaluate(f'__cam({json.dumps(s)})');g.wait_for_timeout(1300);g.screenshot(path=str(OUT/f'{k}-{n}.jpg'),type='jpeg',quality=88)
        g.close()
    b.close()
