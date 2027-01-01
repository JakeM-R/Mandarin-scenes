"""python3 workshop/test/compare_main.py 01,02,...: plays each lesson on main and here, making the same choices, and compares the pictures.
First: git worktree add --detach /tmp/scenes-main origin/main. Eyes, mouths and the moving background are hidden. Differences of 12 or less out of 255 are rounding.
If 'compared' is far below 'states', it proved nothing: the two versions are being told apart by something in K."""
import sys,json,io,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent));import play
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
import numpy as np
NEW=play.ROOT;OLD='/tmp/scenes-main'
K="""()=>{if(!document.querySelector('#pg').hidden)return 'PAGE '+document.querySelector('#pg').innerText;const b=document.querySelector('#bub'),li=document.querySelector('#li');if(li.classList.contains('walk'))return null;return JSON.stringify([b.className=='gone'?'':'#'+b.querySelectorAll('#dots').length+b.innerText,li.style.filter,document.querySelector('#taxi').hidden+(document.querySelector('#taxi').getAttribute('src')||''),document.querySelectorAll('.away').length,['--k','--t','--by','--bb','--bx'].map(v=>document.querySelector('#app').style.getPropertyValue(v)).join(),document.querySelector('#me').innerText,document.querySelector('#bg').getAttribute('src'),document.querySelector('#segs').innerHTML,li.className.replace(/\\bli\\b/,'').trim(),document.querySelector('#ph').className,document.querySelector('#app').className.replace(/\\b(v|sm|late)\\b/g,'').trim(),document.querySelector('#ttl').className+document.querySelector('#ttl').textContent,document.querySelector('#veil').className,document.querySelectorAll('#me .used,#me .said,#me .done,#me .turn,#me .bad').length])}"""
CSS="*,*::before,*::after{animation:none!important;transition:none!important}#li .e,#li .m,.li .e,.li .m{opacity:0!important}#bub.talk .wd:not(.lit){opacity:1!important}#hall,#sky,#veil canvas{visibility:hidden!important}"
def shots(p,root,les,size,rnd,err):
    play.ROOT=root;got={}
    def each(g):
        if not g.evaluate("!!document.getElementById('zz')"):g.add_style_tag(content=CSS);g.evaluate("document.head.lastElementChild.id='zz'")
        k=g.evaluate(K)
        if not k or k in got:return
        im=g.screenshot()
        if g.evaluate(K)==k:got[k]=im
    O=p.chromium.launch
    class C:  # constant Math.random, so both pick the same things in the same order
        def __getattr__(s,n):return getattr(p,n)
    import types
    def launch(*a,**kw):
        b=O(*a,**kw);np_=b.new_page
        def new_page(**k):
            g=np_(**k);g.add_init_script(f"Math.random=()=>{rnd}");return g
        b.new_page=new_page;return b
    p.chromium.launch=launch
    try:play.go(p,les,1,err,size,fast=4,each=each,still=True)
    finally:p.chromium.launch=O
    return got
with sync_playwright() as p:
    for les in sys.argv[1].split(','):
        for size,rnd,err in(((393,852),.5,0),((375,667),.3,.3)):
            a=shots(p,OLD,les,size,rnd,err);b=shots(p,NEW,les,size,rnd,err);c=[k for k in a if k in b];d=[];w=0
            for k in c:
                x,y=(Image.open(io.BytesIO(q[k])).convert('RGB') for q in(a,b))
                D=np.asarray(ImageChops.difference(x,y)).max(2);m=int(D.max());w=max(w,m)
                if m>3:
                    d.append((m,int((D>3).sum()),k[:90]));n=sum(q[0]>12 for q in d)
                    if m>12 and n<4:x.save(f'/tmp/cmp-{les}-{size[0]}-{n}-old.png');y.save(f'/tmp/cmp-{les}-{size[0]}-{n}-new.png')
            print(les,size,'states',len(a),len(b),'compared',len(c),'different',len(d),'largest',w,'over 12:',sum(q[0]>12 for q in d),[q for q in d if q[0]>12][:3],flush=True)
