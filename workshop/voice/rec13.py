"""python3 rec13.py [name ...]: records Lessons 13 to 15 into out13/, or only the lines named. Needs base13.py beside it. Then put13.py.
Every line is made several ways, plainest first, and three speech recognisers listen. The first take all three understand is kept; otherwise the best one.
out13/clips.json has each line, its mouth movements, the sounds the model was given, and what was heard."""
exec(open('base13.py').read())
J=json.load(open('/home/claude/mandarin-scenes/workshop/lessons-13-15-lines.json'));VOICE={'Waitress':'zf_086','Teahouse owner':'zm_025','Ticket clerk':'zf_022'}
# What the model's own dictionary gets wrong, or says differently from the pinyin the app shows
FIX=[('ㄗㄠ3ㄕㄤ4','ㄗㄠ3ㄕㄤ5'),('ㄅㄨ2ㄅ言4ㄧ5','ㄅㄨ4/ㄆ言2ㄧ5'),('ㄕㄤ4ㄅ言1','ㄕㄤ4ㄅ言5'),('ㄓ十1ㄉㄠ4','ㄓ十1ㄉㄠ5'),   # zaoshang, bu pianyi, shangbian, zhidao
('ㄅㄨ4ㄎㄜ2ㄧ3/ㄇㄞ3','ㄅㄨ4ㄎㄜ2ㄧ2/ㄇㄞ3'),('ㄎㄜ2ㄧ2ㄇㄞ3/ㄐ又3','ㄎㄜ2ㄧ3/ㄇㄞ2ㄐ又3'),('我3ㄝ2ㄏㄣ3/ㄒㄧ3','我2ㄝ3/ㄏㄣ2ㄒㄧ3')]  # a third tone before another third tone rises
g0=probe.g
def g(t):
    r=g0(t);p=r[0]
    for a,b in FIX:p=p.replace(a,b)
    return (p,*r[1:])
probe.g=g;py0=py;py=lambda t:py0(t.replace('儿','').replace('兒','').replace('面','边'))   # recognisers often write 前面 for a clear 前边, so dip() checks the b itself
exec(open('dip13.py').read().split('def dip')[1].split('if __name__')[0].join(['def dip','']))
def bdip(w,u,sp):x,p,c=dur(u if w=='line' else u*3,sp);return max(dip(x,c,p),default=0)
def piece(t,sp,k):                                                                     # said three times: k=1 keeps the middle one, k=2 the last
    x,ps,c=dur(t*3,sp);i=[j for j,ch in enumerate(ps) if ch in GAP];n=len(i)//3;a=cutpt(x,c[i[k*n-1]+1],c[i[k*n-1]+2]);b=cutpt(x,c[i[2*n-1]+1],c[i[2*n-1]+2]) if k==1 else len(x);return x[a:b],g(t)[0]
def ways(t):
    short=len(re.sub(r'[^\u4e00-\u9fff]','',t))<=3 and not re.search('[，！？。].',t);a=[('last',t),('mid',t)] if short else [('line',t)]
    a+=[('line',t.replace('，','！'))] if '，' in t else [];a+=[('mid',t),('line',t.replace('！','。')),('last',t)];return list(dict.fromkeys(a))
def make(w,u,sp):return line(u,sp) if w=='line' else piece(u,sp,1 if w=='mid' else 2)
if __name__=='__main__' and not globals().get('NORUN'):
    P=OUT+'/clips.json';C=json.load(open(P)) if os.path.exists(P) else {};only=sys.argv[1:]
    for who,v in VOICE.items():
        voice(v)
        for r in J['record']:
            k,t=r['name'],r['text']
            if r['who']!=who or (k not in only if only else C.get(k,{}).get('ok')==3):continue
            best=None;n=0
            for s in(1,.94,1.06):
                for w,u in ways(t):
                    try:x,p=make(w,u,J['speeds'][r['speed']]*s);save(f'{k}_{n}',x,t,'','',p)
                    except Exception as e:print('skip',k,w,s,e);continue
                    f=f'{OUT}/try/{k}_{n}.mp3';h=[h0(f)];ok=py(h[0])==py(t)
                    for m in(0,1):
                        if best is None or ok and py(h[-1])==py(t):h.append(hw(f,m))
                    q=sum(py(y)==py(t) for y in h);n+=1;b=bdip(w,u,J['speeds'][r['speed']]*s);q-=b>(.15 if who=='Waitress' else .06)
                    if best is None or q>best[0]:best=(q,f,w,u,s,h,p,inf[f'{k}_{n-1}']['d'],b)
                    if q==3:break
                if best and best[0]==3:break
            q,f,w,u,s,h,p,d,b=best;shutil.copy(f,f'{OUT}/{k}.mp3');C[k]=dict(t=t,m=mouth(f),ps=p,how=w,said=u,s=s,d=d,b=b,heard=h,ok=q);json.dump(C,open(P,'w'),ensure_ascii=False,indent=0)
            print(q,k,t,p,w,s,d,f'takes {n}',h if q<3 else '',b or '',flush=True)
