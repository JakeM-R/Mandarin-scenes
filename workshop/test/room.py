"""Checks the room on a simulated phone. Run: python3 workshop/test/room.py [folder for pictures]
Works on a copy, laid out two ways: as the files are now (room.html + index.html), and as they will be
once the room is the first page (room as index.html, the lesson as lesson.html, a made-up lesson02.js)."""
import functools, http.server, json, pathlib, shutil, subprocess, sys, tempfile, threading
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parents[2]
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()); out.mkdir(exist_ok=True, parents=True)
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']
bad = []
def check(what, ok, info=''):
    print('ok  ' if ok else 'FAIL', what, '' if ok else info)
    if not ok: bad.append(what)
def serve(final):
    d = pathlib.Path(tempfile.mkdtemp())
    shutil.copytree(root, d, dirs_exist_ok=True, ignore=shutil.ignore_patterns('.git', 'workshop'))
    if final:
        if not (d / 'lesson.html').exists(): (d / 'index.html').rename(d / 'lesson.html')
        (d / 'room.html').rename(d / 'index.html')
        if not (d / 'lesson02.js').exists(): (d / 'lesson02.js').write_text('// stand-in\n')
    subprocess.run([sys.executable, d / 'tools/build.py'], check=True)
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s, *a): pass
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=d))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, f'http://127.0.0.1:{s.server_port}/'
def phone(b, size=(390, 844), notch=(59, 34), data=None):
    c = b.new_context(viewport=dict(width=size[0], height=size[1]), device_scale_factor=1, has_touch=True, is_mobile=True)
    if data is not None: c.add_init_script(f"if(!localStorage.scene)localStorage.scene={json.dumps(json.dumps(data))}")
    g = c.new_page(); g.er = []; g.set_default_timeout(60000)
    g.on('pageerror', lambda e: g.er.append(str(e)))
    c.on('request', lambda r: g.er.append('from the web: ' + r.url) if '127.0.0.1' not in r.url and r.url.startswith('http') else None)
    c.new_cdp_session(g).send('Emulation.setSafeAreaInsetsOverride', {'insets': dict(top=notch[0], bottom=notch[1])})
    return c, g
def go(g, name): g.click('#lb'); g.click(f'#list button:text-is("{name}")')
data = lambda g: g.evaluate("JSON.parse(localStorage.scene||'{}')")
def settle(g, ms=3500): g.wait_for_timeout(ms)
def shot(g, n): g.screenshot(path=out / f'{n}.png')
lit = "[...document.querySelectorAll('#out button')].map(b=>b.className.includes('lit'))"

with sync_playwright() as p:
    b = p.chromium.launch(args=ARGS)
    # ---- as the files are now
    s, url = serve(False)
    c, g = phone(b); g.goto(url + 'room.html'); settle(g); shot(g, '1-room')
    go(g, 'Door'); settle(g); shot(g, '2-door-shut')
    check('door stays shut with no name', not g.is_visible('#out'))
    g.click('text=Go to the card'); g.fill('#name', 'Bartholomew-Alexander-James'); check('name stops at 20 letters', len(data(g)['name']) == 20, data(g))
    g.fill('#name', '   '); check('a name of spaces is no name', data(g)['name'] == '')
    g.fill('#name', 'Jake'); settle(g); shot(g, '3-card')
    g.click('#back'); go(g, 'Radio'); check('radio offers Slow and Natural only', g.locator('#opts button').all_inner_texts() == ['Slow', 'Natural'])
    g.click('text=Slow'); g.click('#back'); go(g, 'Window'); g.click('text=Night'); g.click('#back'); go(g, 'Lamp')
    d = data(g); check('saved in the shared data', d == dict(name='Jake', call=None, speed='Slow', room=dict(time='Night', lamp=False)), d)
    check('nothing saved under the old key', g.evaluate("localStorage.getItem('room')") is None)
    go(g, 'Door'); settle(g); shot(g, '4-door-night')
    check('only Lesson 1 is lit', g.evaluate(lit) == [True] + [False] * 23)
    g.click('#out button >> nth=5'); check('a locked lesson says why', 'Finish Lesson 5 first' in g.inner_text('#say')); check('and goes nowhere', 'room.html' in g.url)
    check('no mention of Li Ming', 'Li Ming' not in g.content().split('<script')[0] and 'Li Ming' not in g.inner_text('body'))
    g.click('#out button >> nth=0'); g.wait_for_selector('#card'); check('the plane opens Lesson 1', 'index.html?l=01' in g.url, g.url)
    check('the lesson has the name and speed', g.input_value('#name') == 'Jake' and g.get_attribute('[data-k=speed] button >> nth=0', 'aria-pressed') == 'true')
    check('no errors, nothing from the web', not g.er, g.er); c.close(); s.shutdown()

    # ---- as they will be, offline
    s, url = serve(True)
    keep = dict(name='Jake', call='n-jake', words='Both', speed='Natural', runs=[{'v': 3}], at=0, done=[0, 1, 2, 3, 4], country='au', extra=1)
    c, g = phone(b, data=keep); g.goto(url); g.evaluate('navigator.serviceWorker.ready.then(()=>1)'); settle(g)
    s.shutdown(); s.server_close(); c.set_offline(True)     # the server is really gone
    g.reload(); settle(g); shot(g, '5-offline')
    check('offline: room opens', g.evaluate('!!window.THREE') and not g.is_visible('#wait'))
    check('offline: fonts load', g.evaluate("['Outfit','Libre Baskerville','Noto Serif SC'].every(f=>[...document.fonts].some(x=>x.family.replace(/\"/g,'')==f&&x.status=='loaded'))"))
    go(g, 'Notebook'); settle(g); shot(g, '6-notebook'); g.click('text=Pinyin')
    want = {**keep, 'words': 'Pinyin'}; check('leaves other saved data alone', data(g) == want, data(g))
    g.click('#back'); go(g, 'Door'); settle(g); shot(g, '7-door-dusk')
    check('Lesson 2 locked until Lesson 1 is finished', g.evaluate(lit)[:3] == [True, False, False])
    # the same finish the lesson writes today: done contains 5
    g.evaluate("{const d=JSON.parse(localStorage.scene);d.done.push(5);localStorage.scene=JSON.stringify(d)}"); g.reload(); settle(g); go(g, 'Door'); settle(g); shot(g, '8-lesson-2-open')
    check('finishing Lesson 1 opens Lesson 2 only', g.evaluate(lit)[:4] == [True, True, False, False])
    g.evaluate("{const d=JSON.parse(localStorage.scene);d.finished=['01','02'];localStorage.scene=JSON.stringify(d)}"); g.reload(); settle(g); go(g, 'Door'); settle(g, 1500)
    g.click('#out button >> nth=2'); check('an unlocked lesson that isn’t made says so', 'isn’t made yet' in g.inner_text('#say'))
    g.click('#out button >> nth=0'); g.wait_for_selector('#card'); check('offline: plane opens the lesson page', 'lesson.html?l=01' in g.url and 'Lesson 01' in g.inner_text('h1'), g.url)
    g.go_back(); settle(g); check('offline: back to the room', g.is_visible('#c') and g.evaluate("getComputedStyle(document.getElementById('fade')).opacity") == '0')
    check('no errors', not g.er, g.er); c.close()

    # ---- other sizes: every icon inside the doorway area, above the words, big enough to tap
    s, url = serve(False)
    for size, notch in [((375, 667), (20, 0)), ((360, 640), (0, 0)), ((430, 932), (59, 34)), ((844, 390), (0, 21)), ((1280, 800), (0, 0))]:
        c, g = phone(b, size, notch, dict(name='Jake')); g.goto(url + 'room.html'); settle(g, 1500); go(g, 'Door'); settle(g); shot(g, f'size-{size[0]}x{size[1]}')
        r = g.evaluate("(()=>{const p=document.getElementById('panel').getBoundingClientRect().top,l=document.getElementById('lb').getBoundingClientRect();return[...document.querySelectorAll('#out button')].map(b=>{const r=b.getBoundingClientRect();return[r.width,r.height,r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=p,!(r.right>l.left&&r.top<l.bottom)]})})()")
        check(f'{size}: icons fit', all(x[2] and x[3] for x in r), r[:3]); check(f'{size}: at least 44 px', min(min(x[:2]) for x in r) >= 44, min(min(x[:2]) for x in r)); c.close()
    b.close()
    # ---- no 3D at all
    b = p.chromium.launch(args=['--disable-gpu', '--disable-3d-apis']); c, g = phone(b); g.goto(url + 'room.html'); g.wait_for_timeout(800)
    check('no 3D: a way into Lesson 1', g.is_visible('text=Go to Lesson 1')); b.close()
print('pictures in', out); sys.exit(bool(bad))
