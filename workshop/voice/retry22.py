"""python3 retry22.py: re-makes two short lines from Lessons 22 to 24 that rec22.py left weak. Run after rec22.py.
w-22-listen: 爱 was heard as 'hey', so it's said inside a longer run and given a pause after it. l23-wrong-s: said slowly the model changes 了, so a clear take is stretched."""
import sys;sys.argv=['rec22.py','nobody','zf_083'];exec(open('rec22.py').read())
def keep(q,k,t,p):
    F=f'out22/try/{q}.mp3';h=[hear(F,m) for m in(0,1)];shutil.copy(F,f'out22/{k}.mp3');x=pcm(F);n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max();C,R=L('out22/clips.json'),L('out22/report.json')
    C[k]=dict(t=t,m=''.join('0' if a<m*.12 else '2' if a<m*.55 else '3' for a in e));R[k]=dict(ok=any(py(a)==py(t) for a in h),take=q,heard=h,ps=p,d=round(len(x)/16000,2))
    json.dump(C,open('out22/clips.json','w'),ensure_ascii=False);json.dump(R,open('out22/report.json','w'),ensure_ascii=False);print('##',k,R[k]['d'],h,R[k]['ok'],flush=True)
t='爱！你听！';x,ps,c=dur(t*3,.92);i=[j for j,ch in enumerate(ps) if ch in GAP];cut=lambda j:cutpt(x,c[j+1],c[j+2])
y=np.concatenate([fade(x[cut(i[3]):cut(i[4])]),np.zeros(int(.22*SR),np.float32),fade(x[cut(i[4]):],.008,.001)]);save('listen',y,t,'','',g(t)[0]);keep('listen','w-22-listen',t,g(t)[0])
probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh','voices/zm_010.pt'),weights_only=True)
t='你怎么了？';x,p=last(t,.9);save('wrong',x,t,'','',p);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','out22/try/wrong.mp3','-af','atempo=.86','-b:a','80k','-ar','44100','out22/try/wrong2.mp3'],check=True);keep('wrong2','l23-wrong-s',t,p)
