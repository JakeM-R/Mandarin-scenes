"""python3 fix19.py name ...: several takes of a line at several speeds, each with the pauses inside it what both recognisers heard, and in how many the tones were heard right too, so the smoothest can be chosen by hand. Takes stay in out19/try/fix_*.mp3."""
import sys;names=sys.argv[1:];sys.argv=['rec19.py','nobody','zm_010'];exec(open('rec19.py').read())
from pypinyin import Style
T=lambda t:lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',re.sub(r'\d+',num,half(t))),style=Style.TONE)
VO={'l':'zm_010','t':'zm_053','w':'zf_083'}
def gaps(f):
    x=pcm(f);e=np.sqrt(np.array([(x[i:i+320]**2).mean() for i in range(0,len(x)-320,160)]));m=e.max();on=np.where(e>m*.05)[0];o=[];s=None
    for i in range(on[0],on[-1]+1):
        if e[i]<m*.03:s=i if s is None else s
        elif s is not None:
            if i-s>7:o.append((s*10,(i-s)*10))
            s=None
    return o
for r in J['record']:
    k,t=r['name'],r['text']
    if k not in names:continue
    probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{VO[k[0]]}.pt'),weights_only=True);sp=J['speeds'][r['speed']]
    print('##',k,t,'now',rep[k]['d'],gaps(f'out19/{k}.mp3'),flush=True)
    for s in(1,1.06,1.12,.94):
        for n,(f,u) in enumerate([(line,t),(line,t.replace('！','。')),(line,t.replace('，','！')),(last,t),(mid,t)]):
            q=f'fix_{k}_{n}_{s}';x,p=f(u,sp*s);save(q,x,t,'','',p);F=f'out19/try/{q}.mp3';h=[hear(F,0),hear(F,1)];print('  ',n,s,sum(py(y)==py(t) for y in h),'tones',sum(T(y)==T(t) for y in h),inf[q]['d'],gaps(F),h,flush=True)
