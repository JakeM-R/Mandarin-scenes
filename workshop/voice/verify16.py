"""python3 verify16.py: hears every finished file once more, straight from out16/, and measures its loudness. Also the pitch of 喂, which must rise (wéi)."""
import sys;sys.argv=['rec16.py','nobody','zm_010'];exec(open('rec16.py').read().split("if __name__")[0])
han=lambda t:re.sub(r'[^\u4e00-\u9fff]','',t).replace('兒','儿').replace('嗎','吗');n=both=0
def f0(x,sr=16000):
    o=[]
    for i in range(0,len(x)-800,160):
        w=x[i:i+800]-x[i:i+800].mean()
        if np.sqrt((w**2).mean())<.03:continue
        a=np.correlate(w,w,'full')[799:];l=np.argmax(a[60:230])+60
        if a[l]>.45*a[0]:o.append(round(sr/l))
    return o
for r in J['record']:
    k,t=r['name'],r['text'];F=f'out16/{k}.mp3';h=[han(hear(F,m,'atempo=0.68' if r['speed']=='fast' else None)) for m in(0,1)];x=pcm(F);e=env(x,160);l=20*np.log10(np.sqrt((x[e>e.max()*.1]**2).mean()));n+=1;ex=sum(z==han(t) for z in h);both+=ex==2
    if ex<2 or abs(l+20)>1.5 or np.abs(x).max()>.97 or len(clips[k]['m'])<3 or clips[k]['t']!=t:print('##',ex,sum(py(z)==py(t) for z in h),k,t,h,round(l,1),round(float(np.abs(x).max()),2))
print('##',n,'lines, both recognisers word for word:',both)
for k in('l17-wei-s','l17-me','l18-where','l18-at-super','l18-at-shop'):print('## 喂',k,f0(pcm(f'out16/{k}.mp3')[:int(.75*16000)]))
for k in('sb-r','sb-b','sb-both','sb-t45'):print('##',k,'fast',rep[k+'-f']['d'],'slow',rep[k+'-s']['d'],'full speed:',[hear(f'out16/{k}-f.mp3',m) for m in(0,1)])
