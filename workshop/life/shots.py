"""python3 workshop/life/shots.py PAGE OUT: photographs every moving thing partway, in the page build.py made, at 393 x 852 and 375 x 667.
Also checks: nothing moves with reduced motion, no errors, how long a frame takes on a processor slowed 4 times, and that the page's buttons work."""
import sys,json,threading,http.server,pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
P=pathlib.Path(sys.argv[1]);O=pathlib.Path(sys.argv[2]);O.mkdir(parents=True,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=str(P),**k)
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
T={'04':[('rain',3,'rank'),('rain',3,'right'),('bridge',4,'rank'),('cat',.75,'right'),('cat',1.05,'right'),('cat',1.1,'right',1),('cat',2.6,'right',1)],'05':[('guest',2.3,''),('curtain',2.2,''),('clock',5,'')],'06':[('flicker',0,'shut'),('flicker',.42,'shut'),('flicker',.42,'open'),('peep',.8,'shut'),('peep',2,'shut')],
'07':[('shoppers',2.3,''),('shoppers',6.8,''),('sparrow',1.3,''),('sparrow',3,''),('sparrow',6.9,'')],'08':[('vine',3,''),('steam',8,''),('cat',2,''),('cat',4.5,''),('cat',9,'')],'09':[('lamps',1.2,''),('steam',8,''),('flare',.4,'')],'10':[('bicycle',1,''),('bicycle',3.2,''),('birds',4,'')],'11':[('bulb',1,''),('clothes',1.4,''),('moths',2,'')],'12':[('lanterns',1.2,''),('waiter',2,''),('waiter',2.6,'',1),('waiter',2.6,'',2),('waiter',2.6,'',6)]}
er=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((393,852),(375,667)) if len(sys.argv)<4 else ():
        for l,js in T.items():
            c=b.new_context(viewport=dict(width=w,height=h),screen=dict(width=w,height=h),device_scale_factor=2);c.add_init_script('window.__hold=1');g=c.new_page();g.on('pageerror',lambda e:er.append((l,str(e))))
            g.goto(f'{U}lesson.html?l={l}&tall={int(h>740)}');g.wait_for_function('window.__life',timeout=30000);g.wait_for_timeout(1500);S=[]
            for i,(k,t,pl,*n) in enumerate(js):
                g.evaluate("async([k,t,p,n])=>{if(p)await __take(p);LIFE.frame(k,t,2.4,n)}",[k,t,pl,n[0] if n else 0]);g.wait_for_timeout(300);g.screenshot(path=str(O/'x.png'));S.append(Image.open(O/'x.png').convert('RGB'))
            m=Image.new('RGB',(sum(s.width+8 for s in S),S[0].height));X=0
            for s in S:m.paste(s,(X,0));X+=s.width+8
            m.resize((m.width*5//8,m.height*5//8)).save(O/f'{l}-{w}.png');c.close()
    # reduced motion: the picture never changes
    c=b.new_context(viewport=dict(width=393,height=852),reduced_motion='reduce');g=c.new_page();g.goto(U+'lesson.html?l=12');g.wait_for_function('window.__life');g.wait_for_timeout(1500)
    f=lambda:g.evaluate("(()=>{const c=document.getElementById('life'),d=c.getContext('2d').getImageData(0,0,780,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)n+=d[i]>0;return n})()");print('reduced motion, pixels drawn:',f());c.close()
    # how long each frame's drawing takes
    for l in T:
        c=b.new_context(viewport=dict(width=393,height=852),device_scale_factor=3);c.add_init_script('window.__hold=1');g=c.new_page();s=c.new_cdp_session(g);g.goto(f'{U}lesson.html?l={l}');g.wait_for_function('window.__life');s.send('Emulation.setCPUThrottlingRate',{'rate':4})
        print(l,'ms a frame, slowed 4x:',g.evaluate("""l=>{const o={};for(const i of LIFE.V[l].all){const n=60,a=performance.now();for(let f=0;f<n;f++)LIFE.frame(i.k,(i.d||6)*f/n,f/30);o[i.k]=+((performance.now()-a)/n).toFixed(1)}return JSON.stringify(o)}""",l));c.close()
    # the page itself
    c=b.new_context(viewport=dict(width=393,height=760),screen=dict(width=393,height=852),device_scale_factor=2,has_touch=True);g=c.new_page();g.on('pageerror',lambda e:er.append(('page',str(e))));g.add_init_script("const D={};window.claude={use:async()=>({doc:n=>({get:async()=>({data:()=>({a08cat:'keep',a08steam:'keep',a05guest:'keep'})}),set:async o=>{Object.assign(D,o);window.__D=D},update:async o=>{Object.assign(D,o);window.__D=D},onSnapshot:f=>setTimeout(()=>f({exists:false,data:()=>({}),metadata:{}}),50)})})}");g.goto(U);R=lambda:(g.wait_for_selector('#w.no',state='attached',timeout=30000),g.wait_for_timeout(1500));R();g.screenshot(path=str(O/'page0.png'))
    g.click('[data-k=cat]');g.wait_for_timeout(3000);g.screenshot(path=str(O/'page1.png'));g.click('#nx');R();g.click('[data-k=guest]');g.click('[data-a=less]');g.fill('#note','a note');g.wait_for_timeout(2300);g.screenshot(path=str(O/'page2.png'));g.click('#o');g.wait_for_timeout(200);g.click('#pv');R();print('saved:',g.evaluate('JSON.stringify(window.__D)'));c.close()
    # the loop reaches everything by itself
    for l in('04','06'):
        c=b.new_context(viewport=dict(width=393,height=852));g=c.new_page();g.add_init_script("window.__n=[];addEventListener('message',e=>{if(e.data&&e.data.now)__n.push(e.data.now)})");g.goto(f'{U}lesson.html?l={l}');g.wait_for_timeout(27000 if l=='04' else 20000);print(l,'played:',g.evaluate('__n'));c.close()
    print('errors',er);b.close()
