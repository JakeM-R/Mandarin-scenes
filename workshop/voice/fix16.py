"""python3 fix16.py who voice name...: more takes of lines rec16.py got wrong or unsure. Asks for the same words, not just the same sounds, so 不晚 heard as 不玩 doesn't pass,
and a slow line has to be at least a tenth longer than the same line at natural speed. Prints every take; keeps the best, nearest its proper speed."""
import sys;names=sys.argv[3:];sys.argv=sys.argv[:3];exec(open('rec16.py').read().split("if __name__")[0])
han=lambda t:re.sub(r'[^\u4e00-\u9fff]','',t).replace('兒','儿').replace('嗎','吗')
def cut(u,z,w):
    x,ps,c=dur(w+u,z);n=len(g(w)[0]);n+=ps[n]=='/';return fade(x[cutpt(x,c[n+1]-.03,c[n+1]+.03):],.006),g(u)[0]
for r in J['record']:
    k,t=r['name'],r['text'].replace('？！','？')
    if k not in names:continue
    fast=r['speed']=='fast';af='atempo=0.68' if fast else None;GAP.update({a:b*(.45 if fast else 1) for a,b in PAUSE.items()});slow=r['speed']=='slow';sp=J['speeds'][r['speed']];best=None;nat=rep.get(k[:-2],{}).get('d',0) if slow else 0
    ends=[t]+[t[:-1]+e for e in'。！？，' if t[-1]!=e]
    ways=[(line,u) for u in ends]+[(f,u) for u in ends[:3] for f in(mid,last)]+[(line,t.replace('，','！'))]
    if '忙吗' in t:ways+=[(lambda u,z,f=f:held(u,z,f),u) for u in ends[:2] for f in((1.4,1.1,1.4,1.2),(1.8,1.1,1.8,1.3),(1.6,.9,2.2,1.4),(2.2,1.2,2.4,1.5),(1,1,1.6,1.8),(1.2,.7,1.6,1.8),(1.5,.8,2.5,2))]
    if k=='l17-noonq':ways=[(lambda u,z,w=w:cut(u,z,w),u) for w in('今天','明天','星期六') for u in ends[:2]]+ways   # said after a word that's cut off again
    for s in(1,.96,1.04,.92,1.08,.88):
        for n,(f,u) in enumerate(ways):
            try:x,p=f(u,sp*s)
            except Exception:continue
            if r.get('phone'):x=telephone(x,k)
            q=f'{k}_f{n}_{s}';save(q,x,t,'','',p);h=[hear(f'out16/try/{q}.mp3',m,af) for m in(0,1)];d=inf[q]['d']
            a=sum((han(z)==han(t))+(py(z)==py(t)) for z in h)-(4 if slow and d<nat*1.1 else 0)
            if best is None or a>best[0]:best=(a,q,h,p,d);print('  ',a,q,d,h,flush=True)
        if best[0]==4:break
    a,q,h,p,d=best;store(k,q,r['text'],2 if a==4 else a>1,h,p,d);print('##',a,k,t,p,d,'natural',nat,q[len(k):],h,flush=True)
