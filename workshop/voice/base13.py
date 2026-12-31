"""Shared by rec13.py and shanghai13.py: the voice model, three speech recognisers and tone corrections."""
import os,sys,re,json,shutil,warnings;warnings.filterwarnings('ignore')
OUT='out13';os.makedirs(OUT+'/try',exist_ok=True)
src=open('rec.py').read().split('\ninf={}')[0].replace('out2/',OUT+'/try/').replace("max(e.max()*.006,6e-5)","e.max()*.03");exec(src)
import probe,cn2an,sherpa_onnx
from huggingface_hub import hf_hub_download
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
inf={}
A='csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17'
SV=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=hf_hub_download(A,'model.int8.onnx'),tokens=hf_hub_download(A,'tokens.txt'),num_threads=2,language='zh',use_itn=False)
W=[WhisperModel(s,device='cpu',compute_type='int8',cpu_threads=2) for s in('small','medium')]
def voice(v):probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True)
def py(t):t=re.sub('(?<=[条点])儿','',t);t=re.sub(r'\d+',lambda m:cn2an.an2cn(m[0]),t).replace('元','块');return ' '.join(lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t)))
def read(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
def pad(f):return np.concatenate([np.zeros(4800,np.float32),read(f),np.zeros(8000,np.float32)])
def h0(f):c=SV.create_stream();c.accept_waveform(16000,pad(f));SV.decode_stream(c);return c.result.text
def hw(f,m):return ''.join(z.text for z in W[m].transcribe(pad(f),language='zh',beam_size=5,condition_on_previous_text=False)[0])
def hear(f):return h0(f),hw(f,0),hw(f,1)
def mouth(f):x=read(f);n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max();return ''.join('0' if q<m*.12 else '2' if q<m*.55 else '3' for q in e)
