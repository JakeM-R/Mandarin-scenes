src=open('rec.py').read().split('\ninf={}')[0].replace('out2/','out6/');import os;os.makedirs('out6',exist_ok=True);src=src.replace("max(e.max()*.006,6e-5)","e.max()*.03");exec(src)
import probe
from huggingface_hub import hf_hub_download
J=json.load(open('/home/claude/mandarin-scenes/workshop/lessons-4-6-lines.json'));V={'Driver':'zm_053','Desk woman':'zf_099','Wang Lan':'zf_083'}
inf={};raw={}
for who,v in V.items():
    probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True)
    for r in[r for r in J['record'] if r['who']==who]:
        k,t,sp=r['name'],r['text'],J['speeds'][r['speed']]
        x,p=third(t,sp) if len(t)<=3 else line(t,sp)
        save(k,x,t,'','',p);x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'out6/{k}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
        n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
        raw[k]=dict(t=t,m=''.join('0' if q<m*.12 else '2' if q<m*.55 else '3' for q in e));print('##',k,t,p,inf[k]['d'],flush=True)
json.dump(raw,open('out6/clips.json','w'),ensure_ascii=False);json.dump(inf,open('out6/inf.json','w'),ensure_ascii=False)
