"""python3 workshop/test/faces.py FOLDER: everyone in Lessons 7 to 12 close up in the real player, eight faces each, at two sizes."""
import sys,json,re,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent));import play
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import io
F={'calm':(0,0),'blink':(1,0),'talk':(0,2),'wide':(0,3),'delighted':(4,4),'del-talk':(4,2),'puzzled':(5,5),'puz-talk':(5,3)}
S=dict(name='Jake',country='au',call=False,finished=['%02d'%i for i in range(1,12)],hotel='r245')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    for w,h in((393,852),(375,667)):
        for les in('07','08','09','10','11','12'):
            c=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=3,reduced_motion='reduce');c.add_init_script("window.__fast=9;localStorage.scene="+json.dumps(json.dumps(S)));g=c.new_page()
            g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');g.locator('#list button').last.click()
            for _ in range(200):
                g.wait_for_timeout(50)
                if g.locator('#me .tile').count():break
                try:g.locator('#me .go').first.click(timeout=200)
                except Exception:pass
            g.wait_for_timeout(900);bx=g.evaluate("(()=>{const r=q=>{const b=document.querySelector(q).getBoundingClientRect();return[b.left,b.top,b.right,b.bottom]};return[r('#e1'),r('#m2')]})()")
            full=[];crop=[];(x0,y0,x1,y1),(a0,b0,a1,b1)=bx;cx=(x0+x1)/2;cy=(y0+b1)/2;R=78
            for f,(e,m) in F.items():
                g.evaluate("([e,m])=>{let s=document.getElementById('zz')||document.head.appendChild(Object.assign(document.createElement('style'),{id:'zz'}));s.textContent='#li .e,#li .m{opacity:0!important}#bub{visibility:hidden}'+(e?`#li #e${e}{opacity:1!important}`:'')+(m?`#li #m${m}{opacity:1!important}`:'')}",[e,m]);g.wait_for_timeout(80)
                I=Image.open(io.BytesIO(g.screenshot())).convert('RGB');crop.append(I.crop([int(3*v) for v in(cx-R,cy-R,cx+R,cy+R)]))
                if f=='calm':full=I
            n=len(crop);O=Image.new('RGB',(4*468,2*468))
            for i,I in enumerate(crop):O.paste(I,((i%4)*468,(i//4)*468));ImageDraw.Draw(O).text(((i%4)*468+6,(i//4)*468+6),list(F)[i],fill='red')
            O.save(f'{sys.argv[1]}/face-{les}-{w}.png');full.save(f'{sys.argv[1]}/full-{les}-{w}.png');c.close()
    b.close()
