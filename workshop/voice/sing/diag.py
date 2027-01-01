from wl import *
import torch
exec(open('probe.py').read().split("if __name__")[0])
from huggingface_hub import hf_hub_download
V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh','voices/zf_083.pt'),weights_only=True)
import pyworld as pw
x,ps,c=dur('我爱唱歌，我爱唱歌！',.65);_g=g
g=lambda q:(re.sub('[2345]','1',_g(q)[0]),)
flat,_,_=dur('我爱唱歌，我爱唱歌！',.65);g=_g
def world(x,f=1.0):
    x=x.astype(np.float64);f0,t=pw.harvest(x,SR,f0_floor=90,f0_ceil=600,frame_period=5);f0=pw.stonemask(x,f0,t,SR);return pw.synthesize(f0*f,pw.cheaptrick(x,f0,t,SR),pw.d4c(x,f0,t,SR),SR,5).astype(np.float32)
os.makedirs('/home/claude/work/out',exist_ok=True)
song=rd(A+'w-22-song.mp3');e=int(5.6*SR)
T={'her lines (a/)':np.concatenate([rd(A+f'{k}.mp3') for k in('w-22-filmgood','w-22-class','w-22-nah2','w-22-encore')]),'fresh speech':x,'fresh, flat tones':flat,'flat through WORLD, unchanged':world(flat),'WORLD, pitch x1.5':world(flat,1.5),'now: w-22-song (sung part)':song[:e],'now: w-22-songbad':rd(A+'w-22-songbad.mp3')[:e]}
ref=np.mean([emb(rd(A+f'{k}.mp3')) for k in('w-22-filmgood','w-22-class','w-22-nah2','w-22-encore','w-22-seeL','w-22-again')],0);ref/=np.linalg.norm(ref);np.save('/home/claude/work/out/ref.npy',ref)
rows={}
for k,y in T.items():
    r=dict(measure(y),**buzz(y),**mos(y),same=float(emb(y)@ref));rows[k]=r;print(f'{k:32}',' '.join(f'{a}={b:.2f}' for a,b in r.items()),flush=True)
for w,f in(('Li Ming','l23-scold'),('newcomer','nc-speak'),('waitress','x-13-hi'),('owner','h-hello')):
    import glob;q=glob.glob(A+f+'.mp3') 
    if q:print('other person',w,round(float(emb(rd(q[0]))@ref),2))
import glob
for p in('x-1','h-','s-','d-'):
    q=sorted(glob.glob(A+p+'*.mp3'))[:25];print('other woman',p,round(float(np.mean([emb(rd(z))@ref for z in q if len(rd(z))>24000])),2))
q=sorted(glob.glob(A+'w-2*.mp3'));print('her own lines, one by one',np.round(np.percentile([emb(rd(z))@ref for z in q if 'song' not in z],[5,25,50,95]),2))
json.dump(rows,open('/home/claude/work/out/diag.json','w'),indent=1)
