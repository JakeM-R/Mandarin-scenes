"""python3 workshop/test/roomfixes.py: the way to the door, keepsakes up close, sharpness, rain, Day, and the full iPhone screen."""
import functools,http.server,json,math,pathlib,sys,threading
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[2];bad=0
def check(n,ok,x=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',n,'' if ok else x,flush=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=root));threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{s.server_port}/';html=(root/'index.html').read_text()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    def phone(S,page=None,js='',size=(390,844),screen=(390,844),still='reduce',dpr=1):
        c=b.new_context(viewport=dict(width=size[0],height=size[1]),screen=dict(width=screen[0],height=screen[1]),device_scale_factor=dpr,is_mobile=True,has_touch=True,reduced_motion=still,service_workers='block');c.add_init_script("if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S))+";"+js);g=c.new_page();g.er=[];g.heard=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.on('request',lambda q:g.heard.append(q.url) if q.url.endswith('.mp3') else 0);g.set_default_timeout(120000)
        if page:c.route(lambda x:x.split('?')[0].endswith('/'),lambda q:q.fulfill(body=page,content_type='text/html; charset=utf-8'))
        g.goto(U);g.wait_for_function('window.__room');g.wait_for_timeout(700);return c,g
    look=lambda g,y,q=-.13:(g.evaluate('([y,q])=>{__r.y=y;__r.p=q}',[y,q]),g.wait_for_timeout(500));way=lambda g:g.get_attribute('#way','class')
    three=dict(name='Jake',country='au',finished=['01','02','03'],room=dict(time='Dawn'))
    c,g=phone({});check('no way to the lessons before there is a name','off' in way(g));check('no keepsakes in the list yet',(g.click('#lb'),'Luggage tag' not in g.inner_text('#list'))[1]);c.close()
    c,g=phone(three);check('Dawn, saved before, is Day now',g.evaluate('__r.S.time')=='Day');check('points left to the door','off' not in way(g) and 'right' not in way(g),way(g));look(g,1.);check('stops when the door is in sight','off' in way(g));look(g,2.6);check('points right from behind','off' not in way(g) and 'right' in way(g),way(g));look(g,-.13)
    g.click('#way');g.wait_for_timeout(900);check('and opens the lessons',g.is_visible('#out'));g.click('#back');g.wait_for_timeout(500)
    look(g,-.13-math.radians(23));g.mouse.click(200,431);g.wait_for_timeout(700);check('tapping the tag opens it','Lesson 1' in g.inner_text('#h'),g.inner_text('#h'));g.click('#body .go');g.wait_for_timeout(300);check('and it says hello',any('hi1.mp3' in x for x in g.heard),g.heard);g.click('#back');g.wait_for_timeout(400)
    for n,f in(('Postcard','c-au.mp3'),('Folded map','d-again.mp3')):g.click('#lb');g.click(f'#list >> text={n}');g.wait_for_timeout(500);g.click('#body .go');g.wait_for_timeout(300);check(f'{n} opens and speaks',any(f in x for x in g.heard),g.heard);g.click('#back');g.wait_for_timeout(400)
    g.click('#lb');g.click('#list >> text=Luggage tag');g.wait_for_timeout(400);g.click('#body >> text=Do Lesson 1 again');g.wait_for_url('**/lesson.html?l=01');check('goes back to its lesson',1);check('no errors',not g.er,g.er);c.close()
    swing="()=>{let k=0;window.ws=[];const f=()=>{__r.y=-.13+Math.sin(k/20)*.5;const w=document.getElementById('c').width;if(ws.at(-1)!=w)ws.push(w);if(k++<200)requestAnimationFrame(f);else setTimeout(()=>window.fin=1,3000)};f()}"
    for n,js,want in(('Low Power Mode ends sharp','33.3',lambda w:w[-1]==1170),('a weak phone gets fewer pixels while moving',"(16+30*Math.pow(document.getElementById('c').width/1170,2))",lambda w:w[-1]<900),('a fast phone never softens','16.7',lambda w:w==[1170])):
        c,g=phone(three,html.replace('const frame=n=>{','const frame=n=>{n=frame.k=(frame.k||0)+%s;'%js),dpr=3);g.evaluate(swing);g.wait_for_function('window.fin',timeout=300000);w=g.evaluate('ws');check(n,want(w),w);check('  sharp once still',g.evaluate("document.getElementById('c').width")==1170);c.close()
    # rain: count how often the room itself is drawn once nothing moves
    c,g=phone(dict(name='Jake',room=dict(time='Rain')),html.replace('const shoot=()=>{','const shoot=()=>{window.full=(window.full||0)+1;').replace('const drip=()=>{','const drip=()=>{window.drops=(window.drops||0)+1;'),still='no-preference');g.wait_for_timeout(3000);x=g.evaluate('[full,drops]');g.wait_for_timeout(1500);y=g.evaluate('[full,drops]');check('rain falls without redrawing the room',y[0]==x[0] and y[1]>x[1],(x,y));c.close()
    c,g=phone(three,js="Object.defineProperty(navigator,'standalone',{value:true});",size=(393,793),screen=(393,852));check('fills a Home Screen iPhone',g.evaluate("document.getElementById('c').clientHeight")==852);g.click('#lb');g.click('#list >> text=Speaker');g.wait_for_timeout(500);check('and the panel reaches the bottom',abs(g.evaluate("document.getElementById('panel').getBoundingClientRect().bottom")-852)<1);c.close();b.close()
print('FAILED' if bad else 'all good');sys.exit(bool(bad))
