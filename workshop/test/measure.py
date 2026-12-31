"""python3 workshop/test/measure.py FOLDER 07,08 393x852,375x667 [SEED] [59,34]: plays lessons with motion off, so everything is where it ends up, and measures every state:
bubbles on the screen and off their eyes, things on the counter, nothing under your words. Photographs each new one; problems are BAD-*.png.
The last number pair adds an iPhone's clock and home bar. 'Tray over face' by a few pixels in Lesson 9 is the bowl touching his chin."""
import sys,json,re,random,time,pathlib;sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent));import play
from playwright.sync_api import sync_playwright
M='''()=>{const R=e=>{const b=e.getBoundingClientRect();return[b.left,b.top,b.right,b.bottom].map(v=>Math.round(v*10)/10)},q=s=>document.querySelector(s),b=q('#bub');if(!q('#pg').hidden)return null;const li=q('#li');return{bub:b.className=='gone'?null:R(b),bt:b.querySelector('.ws')?.textContent||(b.querySelector('#dots')?'...':''),eye:R(q('#e1')),mouth:R(q('#m2')),off:li.classList.contains('off')||li.classList.contains('walk'),me:q('#me').childElementCount?R(q('#me')):null,note:q('#me .note')?R(q('#me .note')):null,nt:q('#me .note')?.textContent||'',tray:[...document.querySelectorAll('#tray img')].map(e=>[e.dataset.p,...R(e),e.naturalWidth/e.naturalHeight,e.complete]),slip:q('#slip').hidden?null:R(q('#slip')),desk:R(q('#desk')),edge:parseFloat(q('#app').style.getPropertyValue('--edge')),wide:document.documentElement.scrollWidth,tall:q('#tray').classList.contains('tall'),cash:document.querySelectorAll('#me .cash').length,lean:li.classList.contains('lean')}}'''
TOP=47
def run(p,les,seed,err,size,out):
    probs={};states={};pathlib.Path(out).mkdir(parents=True,exist_ok=True)
    W,H=size
    def each(g):
        d=g.evaluate(M)
        if not d or d['off']:return
        key=(d['bt'],tuple(t[0] for t in d['tray']),bool(d['slip']),d['nt'] if not d['bt'] else '',d['cash'])
        def bad(k,x):
            if k not in probs:probs[k]=(x,d['bt'],d['nt'][:60]);g.screenshot(path=f'{out}/BAD-{les}-{W}-{len(probs)}.png')
        b=d['bub']
        if b:
            if b[0]<0 or b[2]>W:bad('bubble sideways',b)
            if b[1]<TOP:bad('bubble under the top bar',b)
            if b[3]>d['eye'][1]+4:bad('bubble over eyes',[b,d['eye']]) if b[3]<d['mouth'][1] else bad('bubble over mouth',[b,d['mouth']])
            if d['slip'] and not(b[2]<d['slip'][0] or b[0]>d['slip'][2] or b[3]<d['slip'][1] or b[1]>d['slip'][3]):bad('bubble over bill',[b,d['slip']])
        if d['slip'] and not(d['eye'][2]<d['slip'][0] or d['slip'][3]<d['eye'][1]):bad('bill over eyes',[d['slip'],d['eye']])
        if d['wide']>W:bad('too wide',d['wide'])
        if d['me'] and d['me'][1]<d['mouth'][3]+0:bad('text over mouth',[d['me'],d['mouth']])
        dk=d['desk'];ey=dk[1]+(dk[3]-dk[1])*d['edge']/100
        for t in d['tray']:
            if not d['tall'] and (t[1]<0 or t[3]>W):bad('tray sideways '+t[0],t)
            if not d['tall'] and not(-12<t[4]-ey<36):bad('tray off the counter '+t[0],[t,ey])
            if d['me'] and not d['tall'] and t[4]-24>d['me'][1]+8:bad('tray under your words '+t[0]+('+cash' if d['cash'] else ''),[t[2],t[4],d['me'][1],d['nt']])
            if t[2]<d['mouth'][3] and not(t[3]<d['eye'][0] or t[1]>d['eye'][2]):bad('tray over face '+t[0],[t,d['mouth']])
        if key not in states and (d['bub'] or d['tray']):
            states[key]=1
            if d['tray'] or d['slip'] or len(d['bt'])>45:g.screenshot(path=f'{out}/{les}-{W}-{seed}-{len(states):03d}.png')
    st=play.go(p,les,seed,err,size,fast=4,each=each,still=True)
    for k,v in probs.items():print('   ',k,v,flush=True)
if __name__=='__main__':
    if len(sys.argv)>5:
        import shutil,os;st,sb=sys.argv[5].split(',');T='/tmp/scenes-inset';shutil.rmtree(T,ignore_errors=True);os.makedirs(T)
        for f in os.listdir(play.ROOT):
            if f not in('.git','workshop','lesson.html'):os.symlink(f'{play.ROOT}/{f}',f'{T}/{f}')
        open(T+'/lesson.html','w').write(open(play.ROOT+'/lesson.html').read().replace('--st:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px)',f'--st:{st}px;--sb:{sb}px'));play.ROOT=T;TOP=int(st)+47

    L=sys.argv[2].split(',');SZ=[tuple(map(int,s.split('x'))) for s in sys.argv[3].split(',')]
    with sync_playwright() as p:
        for l in L:
            for s in SZ:
                for seed,err in((31,0),(32,.35)) if len(sys.argv)<5 else ((int(sys.argv[4]),.2),):run(p,l,seed+s[0],err,s,sys.argv[1])
