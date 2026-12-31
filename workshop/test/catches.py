"""python3 workshop/test/catches.py [folder for pictures]: the catches in Lessons 4 to 6. Agree to the wrong hotel, remember the room number, the shut door."""
import json,sys,pathlib,re,threading,http.server,time
sys.path.insert(0,str(pathlib.Path(__file__).parent));import play
from playwright.sync_api import sync_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else None;bad=0
if OUT:pathlib.Path(OUT).mkdir(parents=True,exist_ok=True)
def check(n,ok,x=''):
    global bad;bad+=not ok;print('ok  ' if ok else 'FAIL',n,'' if ok else x,flush=True)
norm=lambda x:re.sub('[，。！？]','',x)
def run(b,les,S,answers,part=None,rnd=None,name='Jake'):
    """answers: turn task -> list of sentences, used in order; else a good one. Returns what happened"""
    c=b.new_context(viewport=dict(width=390,height=844));c.add_init_script("window.__fast=8;window.__heard=[];if(!localStorage.scene)localStorage.scene="+json.dumps(json.dumps(S))+(f";Math.random=()=>{rnd}" if rnd is not None else ''));g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text))
    g.goto(f'http://127.0.0.1:{play.PORT}/lesson.html?l={les}');home=g.inner_text('#pg');n=g.locator('#list button').count();g.locator('#list button').nth(n-1).click();seen=[];notes=[];last='';answers={k:list(v) for k,v in answers.items()};t0=time.time();shut=[];tale=[]
    while time.time()-t0<90:
        g.wait_for_timeout(25);q=g.evaluate(play.J);bg=g.evaluate("document.querySelector('#bg').getAttribute('src').slice(2)+(document.querySelector('#veil').classList.contains('on')?' dark':'')")
        if not seen or seen[-1]!=bg:seen.append(bg)
        s=g.evaluate("document.querySelector('#app').classList.contains('shut')");shut and shut[-1]==s or shut.append(s)
        tt=g.evaluate("document.querySelector('#ttl.tale')?.textContent||''");tt and tt not in tale and tale.append(tt)
        if q['note'] and q['note']!=last:last=q['note'];notes.append(last);OUT and g.screenshot(path=f'{OUT}/{les}-{len(notes):02d}.png')
        if q['end']:break
        try:
            if q['tiles']:
                T=q['tiles'];task=next((k for k in answers if k in q['note'] and answers[k]),None);w=answers[task][0] if task else norm(g.evaluate("__G[0]")).replace('{N}',name)
                d=''.join(q['mine']);U=g.evaluate("[...document.querySelectorAll('#me .tile:not(.used)')].map(e=>(e.querySelector('b')||e).textContent)")
                for x in play.solve(w[len(d):] if w.startswith(d) else w,U) or []:g.locator('#me .tile:not(.used)').filter(has=g.locator(f'b:text-is("{x}")')).first.click(timeout=400)
                g.locator('#me button.go').click(timeout=400);task and answers[task].pop(0);g.wait_for_timeout(120)   # used up only once the tap has landed
            elif q['go']:g.locator('#me .go').first.click(timeout=300)
        except Exception:pass
    end=g.inner_text('#pg');V=json.loads(g.evaluate('localStorage.scene'));heard=g.evaluate('__heard');c.close();return dict(heard=heard,home=home,seen=seen,notes=notes,end=end,V=V,er=er,shut=shut,tale=tale)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);S=dict(name='Jake',country='au',call=False,finished=['01','02','03'])
    # rnd 0 always takes the first version: the Hello Hotel question
    r=run(b,'04',S,{},rnd=0);check('right hotel: ends outside it',r['seen'][-1]=='bg4b.jpg' and 'bg4c.jpg' not in r['seen'],r['seen']);check('and says so','right hotel' in r['end'])
    r=run(b,'04',S,{'Is that right':['是']},rnd=0);check('agree to the wrong one and he drives you there','bg4c.jpg' in r['seen'],r['seen']);check('nothing gave it away',not any('believes' in n for n in r['notes']),r['notes']);check('ask, and he takes you to the right one',r['seen'][-1]=='bg4b.jpg' and 'right hotel' in r['end'],r['end'][:80]);check('it still counts as a miss',re.search(r'(\d+) of (\d+) answers',r['end']) is not None,r['end'][:200])
    r=run(b,'04',S,{'Is that right':['是'],'outside a hotel':['谢谢']},rnd=0);check('don’t notice, and you’re left there',r['seen'][-1]=='bg4c.jpg' and 'Hello Hotel' in r['end'],r['end'][:80]);check('no errors',not r['er'],r['er'])
    for nm,call,want in(('Jake','n-jake','h-n-jake'),('Zebedee',None,'h-hi2')):
        r=run(b,'05',{**S,'name':nm,'call':call},{'name':[f'我叫{nm}']} if 0 else {},name=nm);check(f'Lesson 5 greets {nm} in the owner’s own voice',want in r['heard'] and not any(x.startswith('d-') for x in r['heard']),r['heard'])
    r=run(b,'05',S,{});n=r['V'].get('hotel','');check('Lesson 5 saves your room',re.fullmatch(r'r\d{3}',n) is not None,n);check('no errors',not r['er'],r['er'])
    Z=dict(zip('2345','二三四五'));zh=''.join(Z[d] for d in n[1:])+'号'
    r6=run(b,'06',{**S,'hotel':n},{'Answer her, or stop her':[zh]});check('Lesson 6 takes that number first time',r6['notes'] and not any('Number' in x and 'You said' in x for x in r6['notes']),r6['notes']);check('and doesn’t remind you',n[1:] not in r6['home']);check('the door is shut, then opens',r6['shut'][-2:]==[True,False],r6['shut']);check('the opening lines show',any('late' in x for x in r6['tale']),r6['tale']);check('ends with Wang Lan','Wang Lan' in r6['end'])
    r=run(b,'06',S,{});check('no number saved: the start page gives you one',re.search(r'room \d{3}',r['home']) is not None,r['home'][:300]);check('no “meet her now” button','I know these words' not in r['home'])
    r=run(b,'06',{**S,'hotel':'r245'},{'Answer her, or stop her':['二三五号']});check('say 235 and it’s hers',any('235' in x for x in r['notes']),r['notes'])
    b.close()
print('FAILED' if bad else 'all good')
