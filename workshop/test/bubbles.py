"""python3 workshop/test/bubbles.py 07,08,...: every line in a lesson as dots, with English and word by word, over tall, short and no buttons, at four screen sizes. Nothing may leave the screen or cover their eyes."""
import sys,json,io,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent));import play
from playwright.sync_api import sync_playwright
src=open(pathlib.Path(__file__).resolve().parents[2]/'lesson.html').read()
src=src.replace("const speak=async","window.__b=(c,o)=>bubble(c,o);window.__fit=()=>fit(1);window.__tray=l=>tray(l);window.__slip=l=>slip(l);const speak=async",1)
S=dict(name='Bartholomew-Alexandra'[:20],country='au',call=False,finished=['%02d'%i for i in range(1,12)],hotel='r245',words='Both')
SZ=[(393,852,59,34),(393,852,0,0),(375,667,0,0),(375,667,20,0)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    for w,h,st,sb in SZ:
        for les in sys.argv[1].split(','):
            c=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=1.5,reduced_motion='reduce');c.add_init_script("window.__fast=9;localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page()
            g.route('**/lesson.html*',lambda r:r.fulfill(body=src.replace('--st:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px)',f'--st:{st}px;--sb:{sb}px'),content_type='text/html'))
            g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');g.locator('#list button').last.click()
            for _ in range(200):
                g.wait_for_timeout(50)
                if g.locator('#me .tile').count():break
                try:g.locator('#me .go').first.click(timeout=200)
                except Exception:pass
            g.wait_for_timeout(500)
            r=g.evaluate('''([st])=>{const q=s=>document.querySelector(s),R=e=>{const b=e.getBoundingClientRect();return[b.left,b.top,b.right,b.bottom]},L=window.__L,W=innerWidth,own0=[...Object.keys(LESSONS[new URLSearchParams(location.search).get('l')].clips),...(LESSONS[new URLSearchParams(location.search).get('l')].uses||[])],out=[],me=q('#me'),full=me.innerHTML;let worst=null;
             const own=Object.keys(L.clips).filter(c=>own0.includes(c));let n=0;
             for(const [nm,html] of [['tiles',full],['short','<button class="go">x</button>'],['none','']]){me.innerHTML=html;__fit();
               for(const c of own)for(const o of [{},{g:[...'一二三四五六七八九十'].map(()=>'something')},{hide:1}]){if(o.g&&(L.clips[c].t.length>14))continue;__b(c,o);n++;const b=R(q('#bub')),e=R(q('#e1'));
                 const p=[];if(b[0]<0||b[2]>W)p.push('side');if(b[1]<st+47)p.push('top');if(b[3]>e[1]+2)p.push('eyes');if(p.length)out.push([nm,c,L.clips[c].t,o.hide?'dots':o.g?'gloss':'en',p.join(),b.map(Math.round),e.map(Math.round)])}}
             return[n,out]}''',[st]);
            g.evaluate("c=>{document.querySelector('#me').innerHTML='';__b(c,{g:['how about','something','a bit of','there is','one of','x','x','x','x']})}",{'07':'s-want0','08':'o-have','09':'z-drink','10':'l10-notwang2','11':'s-11-big','12':'x-have'}.get(les) or g.evaluate('Object.keys(__L.clips)[0]') if les!='11' else 's-thx');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/tall-{les}-{w}-{h}-{st}.png');print((w,h,st,sb),les,'lines shown',r[0],'bad',len(r[1]),r[1][:5],flush=True);c.close()
    b.close()
