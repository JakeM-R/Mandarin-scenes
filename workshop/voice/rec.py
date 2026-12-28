from probe import *

def cutpt(x,a,b):
    e=env(x,160);i=int((a-.04)*SR);j=int((b+.07)*SR);return i+int(np.argmin(e[i:j]))
def fade(p,a=.008,b=.02):
    p=p.copy();k=int(a*SR);n=int(b*SR);p[:k]*=np.linspace(0,1,k);p[-n:]*=np.linspace(1,0,n);return p
GAP={',':.17,'.':.32,'!':.32,'?':.32}
def line(t,sp):
    x,ps,c=dur(t,sp);cuts=[(cutpt(x,c[i+1],c[i+2]),ch) for i,ch in enumerate(ps) if ch in GAP and i<len(ps)-1]
    out=[];s=0
    for k,ch in cuts: out+=[fade(x[s:k]),np.zeros(int(GAP[ch]*SR*(1.15 if sp<1 else 1)),np.float32)];s=k
    out.append(x[s:]);out[-1]=fade(out[-1],.008 if cuts else .001,.001);return np.concatenate(out),ps
def third(t,sp):
    x,ps,c=dur(t*3,sp);i=[k for k,ch in enumerate(ps) if ch in GAP];return x[cutpt(x,c[i[1]+1],c[i[1]+2]):],g(t)[0]
def save(id,x,t,en,gr,ps):
    e=env(x);i=np.where(e>max(e.max()*.006,6e-5))[0];a=max(0,i[0]-int(.10*SR));z=min(len(x),i[-1]+int(.14*SR));x=x[a:z].copy();n=int(.05*SR);x[-n:]*=np.linspace(1,0,n);x[:120]*=np.linspace(0,1,120)
    e=env(x);act=e>e.max()*.1;x=x*(.1/np.sqrt((x[act]**2).mean()));pk=np.abs(x).max()
    if pk>.95:x=x/pk*.95
    pad=np.zeros(int(.03*SR),np.float32);x=np.concatenate([pad,x,pad])
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','80k','-ar','44100',f'out2/{id}.mp3'],input=(x*32767).astype(np.int16).tobytes(),check=True)
    inf[id]=dict(t=t,en=en,g=gr,d=round(len(x)/SR,2),ps=ps,pk=round(float(pk),2))

inf={}
for k,z in(('jake','杰克'),('mark','马克'),('anna','安娜'),('tom','汤姆'),('emma','艾玛'),('lisa','丽莎')):
    t=f'你叫{z}，是吗？';v=line(t,1);save('q-'+k,v[0],t,'',"",v[1])
import re
raw={}
for k,o in inf.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'out2/{k}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
    raw[k]=dict(t=o['t'],m=''.join('0' if v<m*.12 else '2' if v<m*.55 else '3' for v in e));print(k,o['d'],raw[k]['m'])
json.dump(raw,open('out2/clips.json','w'),ensure_ascii=False)

