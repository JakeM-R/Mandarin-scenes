"""python3 fix13b.py: for lines still rushed or unclear. Says the line three times running, or at the end of a longer sentence, keeps one, and opens its pauses back up."""
exec(open('redo13.py').read())
def opened(full,first,sp):                                                             # keep the copy that starts after the first'th pause of `full`, for as many pauses as the line has
    x,ps,c=dur(full,sp);i=[j for j,ch in enumerate(ps) if ch in GAP];a,n=first;e=i[a:a+n];st=cutpt(x,c[i[a-1]+1],c[i[a-1]+2]);out=[]
    for j in e:
        z=cutpt(x,c[j+1],c[j+2]) if j<len(ps)-1 else len(x);out.append(fade(x[st:z]));st=z
        if j!=e[-1]:out.append(np.zeros(int(GAP[ps[j]]*SR*(1.15 if sp<.95 else 1)),np.float32))
    return np.concatenate(out),ps
def again(k,speeds,least=0,carry=()):
    r=R[k];t=r['text'];voice(VOICE[r['who']]);np_=len(re.findall('[，。！？]',t));best=None;n=200;log=[]
    src=[(t*3,(np_,np_)),(t*3,(2*np_,np_))]+[(c,(len(re.findall('[，。！？]',c))-np_,np_)) for c in carry]
    for s in speeds:
        for full,first in src:
            x,p=opened(full,first,s);save(f'{k}_{n}',x,t,'','',p);f=f'{OUT}/try/{k}_{n}.mp3';d=inf[f'{k}_{n}']['d'];n+=1
            if d<least:continue
            h=[h0(f)];log.append(h[0])
            if py(h[0])==py(t):h.append(hw(f,1));h.append(hw(f,0))
            q=sum(py(y)==py(t) for y in h)
            if best is None or q>best[0]:best=(q,f,full,s,h,g(t)[0],d,first)
            if q==3:break
        if best and best[0]==3:break
    if not best:print('nothing long enough',k,flush=True);return
    q,f,full,s,h,p,d,first=best;print('new' if q>=max(2,0) else 'old kept',q,k,t,full,first,s,d,h,'' if q==3 else log,flush=True)
    if q>=2:shutil.copy(f,f'{OUT}/{k}.mp3');C[k]=dict(t=t,m=mouth(f),ps=p,how='opened',said=full,s=s,d=d,b=0,heard=h,ok=q);json.dump(C,open(P,'w'),ensure_ascii=False,indent=0)
if __name__=='__main__':
    again('tk-what',(1,.94,.88),carry=['您说什么？什么？','你要什么？什么？','什么什么？什么？'])
    again('tk-good',(1,.94,.88),carry=['好，好，好，好。','您好，好，好。','很好，好，好。'])
    again('tk-yes',(1,.94,.88),carry=['不是，是，是。','是，是，是，是。','是吗？是，是。'])
    for k in('tk-okam','tk-okpm','tk-okthx','x-13-isyou'):again(k,(1,.94,1.05,.88))
    again('tk-hi-s',(.86,.8,.75),least=2.1,carry=['您好！您好！去哪儿？'])
    for k in('x-13-where-s','o-14-where-s','tk-todayq-s'):again(k,(.82,.78,.74,.7),least=1.1*C[k[:-2]]['d'])
