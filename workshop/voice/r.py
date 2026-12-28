import sys,types
for m in('misaki.en','misaki.espeak'): sys.modules[m]=types.ModuleType(m)
import misaki; misaki.en=sys.modules['misaki.en'];misaki.espeak=sys.modules['misaki.espeak']
misaki.en.MToken=object;misaki.en.G2P=object
import torch,numpy as np,glob,subprocess,os,json
from misaki import zh
from kokoro.model import KModel
from lines import L
b=glob.glob('/root/.cache/huggingface/hub/models--hexgrad--Kokoro-82M-v1.1-zh/snapshots/*/')[0]
M=KModel(repo_id='hexgrad/Kokoro-82M-v1.1-zh',config=b+'config.json',model=b+'kokoro-v1_1-zh.pth').eval();V=torch.load(b+'voices/zm_010.pt',weights_only=True);g=zh.ZHG2P(version='1.1');SR=24000
def say(t,sp):
    ps=g(t)[0]
    with torch.no_grad(): return M(ps,V[len(ps)-1],sp).numpy().astype(np.float32),ps
def env(x,w=240): return np.sqrt(np.convolve(x*x,np.ones(w)/w,'same'))
def trim(x):
    e=env(x);i=np.where(e>max(e.max()*.012,1e-4))[0];a=max(0,i[0]-int(.06*SR));z=min(len(x),i[-1]+int(.09*SR));x=x[a:z].copy();n=int(.04*SR);x[-n:]*=np.linspace(1,0,n);k=int(.006*SR);x[:k]*=np.linspace(0,1,k);return x
def parts(x,gap=.13):
    e=env(x);on=e>e.max()*.03;r=[];s=None;q=0
    for i in range(0,len(x),120):
        if on[i]:
            if s is None:s=i
            q=i
        elif s is not None and i-q>gap*SR: r.append((s,q));s=None
    if s is not None:r.append((s,q))
    return r
os.makedirs('out',exist_ok=True);inf={}
for id,t,en,sp,gr in L:
    if len(t)<=3:   # short lines: say it three times and keep the middle one, so it isn't broken
        x,ps=say(t*3,sp);p=parts(x);print(id,'parts',len(p),[round((b-a)/SR,2) for a,b in p])
        if len(p)==3: a,z=p[1];x=x[max(0,a-int(.08*SR)):z+int(.12*SR)]
        else: x,ps=say(t,sp)
    else: x,ps=say(t,sp)
    x=trim(x);e=env(x);act=e>e.max()*.1;x=x*(.095/np.sqrt((x[act]**2).mean()));pk=np.abs(x).max();x=np.tanh(x*1.0) if pk>.95 else x
    wav=(np.clip(x,-1,1)*32767).astype(np.int16).tobytes();subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','80k','-ar','44100',f'out/{id}.mp3'],input=wav,check=True)
    np.save(f'out/{id}.npy',x);inf[id]=dict(t=t,en=en,g=gr,d=round(len(x)/SR,2),ps=ps);print(id,t,inf[id]['d'],ps)
json.dump(inf,open('inf.json','w'),ensure_ascii=False)
