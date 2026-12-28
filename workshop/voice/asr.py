import json,re
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
m=WhisperModel('small',device='cpu',compute_type='int8');inf=json.load(open('inf.json'))
import subprocess,numpy as np
rd=lambda k:np.concatenate([np.zeros(4800,np.float32),np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'out/{k}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32),np.zeros(8000,np.float32)])
p=lambda t:' '.join(lazy_pinyin(re.sub(r'[^\u4e00-\u9fffA-Za-z]','',t)))
for k,v in inf.items():
    s,_=m.transcribe(rd(k),language='zh',beam_size=5,condition_on_previous_text=False);h=''.join(x.text for x in s)
    print('ok ' if p(h)==p(v['t']) else '?? ',k,v['d'],v['pk'],v['t'],'->',h)
