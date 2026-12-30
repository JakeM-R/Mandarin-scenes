src=open('rec4.py').read().split('\ninf={}')[0].replace('out6/','alt7/').replace("'out6'","'alt7'").replace("'alt7'","'alt7'");import os;os.makedirs('alt7',exist_ok=True);exec(src)
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
W=WhisperModel('small',device='cpu',compute_type='int8');import re
py=lambda t:' '.join(lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t)))
T={'Driver':['t-hellogo','t-okhere','t-okok','t-okcn','t-okthat','t-yeshere','t-okhello'],'Desk woman':['d-1q','d-3q','d-4q','d-days-s','d-ok3','d-okthat'],'Wang Lan':['w-someone','w-no','w-hi2']}
R={r['name']:r for r in J['record']};inf={}
for who,ks in T.items():
    probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{V[who]}.pt'),weights_only=True)
    for k in ks:
        t=R[k]['text'];sp=J['speeds'][R[k]['speed']];alts=[(t,'line'),(t.replace('，','！'),'line'),(t.replace('！','。'),'line'),(t.replace('，','。').replace('！','。'),'line'),(t,'whole')]
        for n,(u,how) in enumerate(alts):
            for s in(1,1.08,.94):
                try:x,p=line(u,sp*s) if how=='line' else third(u,sp*s) if how=='third' and len(t)<6 else (dur(u,sp*s)[0],'')
                except Exception as e:continue
                f=f'{k}_{n}_{s}';save(f,x,t,'','',p);a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'alt7/{f}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
                a=np.concatenate([np.zeros(4800,np.float32),a,np.zeros(8000,np.float32)]);sg,_=W.transcribe(a,language='zh',beam_size=5,condition_on_previous_text=False);sg=list(sg);h=''.join(z.text for z in sg);lp=np.mean([z.avg_logprob for z in sg]) if sg else -9
                if py(h)==py(t):print('GOOD',f,inf[f]['d'],round(float(lp),2),h,flush=True)
