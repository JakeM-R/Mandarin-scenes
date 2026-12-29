"""python3 workshop/test/ways.py: asks only for what's missing, finishing a lesson lands in the room with its keepsake, and new versions announce themselves."""
import functools,http.server,json,pathlib,shutil,subprocess,sys,tempfile,threading
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[2];bad=0
def check(n,ok,x=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',n,'' if ok else x,flush=True)
d=pathlib.Path(tempfile.mkdtemp());shutil.copytree(root,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git','workshop'));build=lambda:subprocess.run([sys.executable,d/'tools/build.py'],check=True,stdout=subprocess.DEVNULL);build()
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{s.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    def phone(S):
        c=b.new_context(viewport=dict(width=390,height=844),has_touch=True);c.add_init_script("window.__fast=8;if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.set_default_timeout(60000);return c,g
    room=lambda g:(g.wait_for_function('window.__room'),g.wait_for_timeout(900));V=lambda g:json.loads(g.evaluate('localStorage.scene'))
    c,g=phone(dict(name='Jake',finished=['01']));g.goto(U+'lesson.html?l=02');check('asks only for the country',g.locator('#land').count()==1 and g.locator('#name').count()==0);check('can’t start without it',g.is_disabled('#go .go'));check('offers to say the name aloud',g.locator('#call button').count()==2);g.click('#call button >> nth=0');g.select_option('#land','au');check('then it can start',g.is_enabled('#go .go'));check('both are saved',V(g)['country']=='au' and V(g)['call']=='n-jake',V(g))
    g.goto(U+'lesson.html?l=02');check('and never asks again',g.locator('#card').count()==0 and g.locator('#call button').count()==0);g.click('text=Not now');room(g);check('Not now goes to the room','lesson' not in g.url)
    g.click('#lb');g.click('#list >> text=Arrival card');check('the desk card holds the country',g.input_value('#land')=='au');g.fill('#name','Tom');check('a new name asks again',g.locator('#aloud button[aria-pressed=true]').count()==0);g.click('#aloud >> text=Yes');check('and saves the answer',V(g)['call']=='n-tom');check('other data is safe',V(g)['finished']==['01'])
    # finish a lesson
    g.goto(U+'lesson.html?l=01');g.evaluate("0");g.click('text=I know these words');import random,time,re
    sys.path.insert(0,str(root/'workshop/test'));import play
    g.wait_for_function('window.__L');goods=[re.sub('[，。！？]','',x) for x in g.evaluate("__L.turns.flatMap(t=>t.v?Object.values(t.v).flatMap(v=>v.good):t.good)")];t0=time.time()
    while time.time()-t0<200:
        q=g.evaluate(play.J)
        if q['end']:break
        try:
            if q['tiles']:
                T=[x.replace('Tom','{N}') for x in q['tiles']];w=[x for x in goods if play.solve(x,T)]
                for x in play.solve(random.choice(w),T):g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x.replace("{N}","Tom")}")')).first.click(timeout=400)
                g.locator('#me button.go').click(timeout=400)
            elif q['go']:g.locator('#me .go').first.click(timeout=300)
        except Exception:pass
        g.wait_for_timeout(40)
    g.click('text=Back to your room');room(g);check('finishing lands in the room','lesson' not in g.url,g.url);check('looking at the tag','luggage tag' in g.inner_text('#h'),g.inner_text('#panel'))
    g.click('#back');g.goto(U+'?done=01');room(g);check('only the first time',not g.evaluate("document.querySelector('#panel').classList.contains('on')"));check('room settings and lessons kept',V(g)['room']['got']==['01'] and '01' in V(g)['L']);check('no errors',not g.er,g.er)
    # a new version
    g.evaluate('navigator.serviceWorker.ready.then(()=>1)');g.wait_for_timeout(1500);g.reload();room(g);check('no notice without a new version',g.locator('#fresh').count()==0)
    (d/'README2.txt').write_text('x');(d/'course.js').write_text((d/'course.js').read_text()+'\nwindow.NEWER=1;\n');build();g.evaluate('navigator.serviceWorker.getRegistration().then(r=>r.update())');g.wait_for_selector('#fresh');g.click('#fresh');g.wait_for_timeout(500);room(g);check('the button loads the new version',g.evaluate('window.NEWER')==1);check('and the notice goes',g.locator('#fresh').count()==0)
    c.close();c,g=phone({});g.goto(U);room(g);g.evaluate('navigator.serviceWorker.ready.then(()=>1)');g.wait_for_timeout(2500);check('no notice on a first visit',g.locator('#fresh').count()==0);g.goto(U+'lesson.html?l=01');check('a new person is asked for a name',g.locator('#name').count()==1);c.close();b.close()
print('FAILED' if bad else 'all good')
