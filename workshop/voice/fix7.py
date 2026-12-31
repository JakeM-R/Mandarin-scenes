"""python3 fix7.py [name ...]: more takes of the lines rec7.py's listeners misheard. The line is said whole, or two or three times running with the last kept,
at several speeds and with the word breaks spelled differently. The best take replaces the one in out12/; the runners-up stay in try12/."""
import os,sys,shutil;_a=sys.argv[1:]
exec(open("rec7.py").read().split("\nif __name__")[0].replace("__file__",repr(os.path.abspath("rec7.py"))))
P=OUT+'/clips.json';raw=json.load(open(P));inf={};os.makedirs('try12',exist_ok=True)
def wav(f):return np.concatenate([np.zeros(4800,np.float32),read(f),np.zeros(8000,np.float32)])
def quick(f):c=SV.create_stream();c.accept_waveform(16000,wav(f));SV.decode_stream(c);return c.result.text
def slow(f):
    s=list(W.transcribe(wav(f),language='zh',beam_size=5,condition_on_previous_text=False)[0]);return ''.join(x.text for x in s),float(np.mean([x.avg_logprob for x in s])) if s else -9
def said(p,sp,n):                                                                      # n times running, keep the last
    q=p*n
    with torch.no_grad():o=M(q,probe.V[len(q)-1],sp,return_output=True)
    x=o.audio.numpy();c=np.concatenate([[0],np.cumsum(o.pred_dur.numpy())])*600/SR
    if n>1:i=len(p)*(n-1)-1;x=x[cutpt(x,c[i+1],c[i+2]):]
    return x
def spell(p):
    v=[p]
    for a,b in(('要4ㄌㄚ4','要4/ㄌㄚ4'),('ㄅㄨ2ㄌㄚ4','ㄅㄨ2/ㄌㄚ4'),('ㄊㄞ4ㄌㄚ4','ㄊㄞ4/ㄌㄚ4'),('ㄌㄚ4/ㄉㄜ5','ㄌㄚ4ㄉㄜ5'),(', ','! '),(', ','. '),(', ','/'),('!','.')):
        for x in list(v):
            if a in x and x.replace(a,b) not in v:v.append(x.replace(a,b))
    return v[:10]
who={'s':'zf_040','o':'zm_025','z':'zm_096'};J2={r['name']:r for r in J['record']}
for k in _a or [k for k in raw if sum(py(h)==py(raw[k]['t']) for h in raw[k]['heard'])<2]:
    probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{who[k[0]]}.pt'),weights_only=True)
    t=raw[k]['t'];sp=J['speeds'][J2[k]['speed']];C=[];tried=0;seen={}
    for s in(1,.94,1.06,.88):
        for v in spell(probe.g(t)[0]):
            for n in(1,2,3):
                f=f'{k}_{tried}';tried+=1;save('../try12/'+f,said(v,sp*s,n),t,'','','');h=quick(f'try12/{f}.mp3');seen[h]=seen.get(h,0)+1
                if py(h)==py(t):h2,lp=slow(f'try12/{f}.mp3');C.append(((py(h2)==py(t)),round(lp-abs(1-s)*2,2),f,v,n,s,(h,h2)))
                else:os.remove(f'try12/{f}.mp3')
            if sum(c[0] for c in C)>=3 or len(C)>=14:break
        else:continue
        break
    C.sort(reverse=True);old=sum(py(y)==py(t) for y in raw[k]['heard'])
    if C:
        ok,lp,f,v,n,s,h=C[0]
        if 1+ok>old:shutil.copy(f'try12/{f}.mp3',f'{OUT}/{k}.mp3');raw[k].update(m=mouth(f'{OUT}/{k}.mp3'),ps=v,how=f'{n} times, last kept',s=s,heard=h,ok=1+ok,d=round(len(read(f'{OUT}/{k}.mp3'))/16000,2));json.dump(raw,open(P,'w'),ensure_ascii=False,indent=0)
        print('ok ' if ok else '1  ',k,t,'takes',tried,'passed',len(C),'both',sum(c[0] for c in C),C[0][1:],'' if ok else [c[6][1] for c in C[:8]],flush=True)
    else:print('?? ',k,t,'takes',tried,seen,flush=True)
