"""python3 redo13.py: second goes at lines that were understood but came out rushed: said in one breath with no pause, or a slow one no slower than the natural one.
Only whole lines, keeping their pauses, and a wider range of speeds. A new take replaces the old one only if all three recognisers understand it."""
NORUN=1;exec(open('rec13.py').read());P=OUT+'/clips.json'
R={r['name']:r for r in J['record']};C=json.load(open(P))
def redo(k,speeds,spell=(),least=0):
    r=R[k];t=r['text'];voice(VOICE[r['who']]);n=100
    for s in speeds:
        for u in dict.fromkeys([t,t.replace('，','！'),t.replace('！','。'),t.replace('。','！'),*spell]):
            x,p=line(u,s);save(f'{k}_{n}',x,t,'','',p);f=f'{OUT}/try/{k}_{n}.mp3';d=inf[f'{k}_{n}']['d'];n+=1
            if d<least:continue
            h=[h0(f)]
            for m in(0,1):
                if py(h[-1])==py(t):h.append(hw(f,m))
            if len(h)==3 and py(h[2])==py(t):
                shutil.copy(f,f'{OUT}/{k}.mp3');C[k]=dict(t=t,m=mouth(f),ps=p,how='line',said=u,s=s,d=d,b=bdip('line',u,s),heard=h,ok=3);json.dump(C,open(P,'w'),ensure_ascii=False,indent=0);print('new',k,t,u,s,d,p,flush=True);return
    print('kept the old one',k,t,n-100,'takes',h,flush=True)
