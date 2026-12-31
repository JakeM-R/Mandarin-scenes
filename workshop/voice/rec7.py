"""python3 rec7.py [name ...]: records Lessons 7 to 9 into out12/. Several takes of each line; speech recognition picks.
Run it in this folder, with HF_HUB_DISABLE_XET=1. Then `python3 put7.py` puts the clips and mouth movements into the app."""
import os,sys,re,json,pathlib
OUT='out12';os.makedirs(OUT,exist_ok=True)
src=open('rec.py').read().split('\ninf={}')[0].replace('out2/',OUT+'/').replace("max(e.max()*.006,6e-5)","e.max()*.03");exec(src)
import probe,cn2an
from huggingface_hub import hf_hub_download
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
R=pathlib.Path(__file__).resolve().parents[2] if (pathlib.Path(__file__).resolve().parents[2]/'lesson07.js').exists() else pathlib.Path(os.environ['REPO'])
J=json.load(open(R/'workshop/lessons-7-9-lines.json'));V={'Stallholder':'zf_040','Teahouse owner':'zm_025','Cook':'zm_096'}
# Tones the model's own rules get wrong: a third tone before another third tone rises, and 一 at the end of a number stays first tone.
FIX=[('ㄇㄟ2又3/ㄐ要3','ㄇㄟ2又2/ㄐ要3'),('ㄝ2又3/ㄇㄧ3','ㄝ3又2/ㄇㄧ3'),('ㄦ4ㄕ十2/ㄧ2ㄎ外4','ㄦ4ㄕ十2ㄧ1/ㄎ外4')]
g0=probe.g
def g(t):
    r=g0(t);p=r[0]
    for a,b in FIX:p=p.replace(a,b)
    return (p,*r[1:])
probe.g=g
import sherpa_onnx
A='csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17'                      # pip install sherpa-onnx faster-whisper
SV=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=hf_hub_download(A,'model.int8.onnx'),tokens=hf_hub_download(A,'tokens.txt'),num_threads=2,language='zh',use_itn=False)
W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
def py(t):                                                                           # 儿 on 面条儿 and 有点儿 is often heard but not written down
    t=re.sub('(?<=[条点])儿','',t);t=re.sub(r'\d+',lambda m:cn2an.an2cn(m[0]),t).replace('元','块');return ' '.join(lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t)))
def read(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
def hear(f):                                                                        # two listeners: what each heard
    a=np.concatenate([np.zeros(4800,np.float32),read(f),np.zeros(8000,np.float32)]);c=SV.create_stream();c.accept_waveform(16000,a);SV.decode_stream(c)
    return c.result.text,''.join(x.text for x in W.transcribe(a,language='zh',beam_size=5,condition_on_previous_text=False)[0])
def mouth(f):
    x=read(f);n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max();return ''.join('0' if q<m*.12 else '2' if q<m*.55 else '3' for q in e)
def takes(t,sp):
    han=len(re.sub(r'[^\u4e00-\u9fff]','',t));short=len(re.findall(r'[，。！？]',t))==1 and han<=3
    for s in(1,1.06,.94):
        if short:yield 'third',s,lambda s=s:third(t,sp*s)
        if not(short and han<3):yield 'line',s,lambda s=s:line(t,sp*s)
    for n,u in enumerate((t.replace('，','！'),re.sub('[，！]','。',t))):
        if u!=t:
            for s in(1,.94):yield f'alt{n}',s,lambda s=s,u=u:line(u,sp*s)
if __name__=='__main__':
    P=OUT+'/clips.json';raw=json.load(open(P)) if os.path.exists(P) else {};inf={};only=sys.argv[1:]
    for who,v in V.items():
        probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True)
        for r in J['record']:
            k,t=r['name'],r['text']
            if r['who']!=who or only and k not in only:continue
            best=None;said=[]
            for how,s,f in takes(t,J['speeds'][r['speed']]):
                x,p=f();save('_try',x,t,'','',p);h=hear(OUT+'/_try.mp3');q=sum(py(y)==py(t) for y in h);said.append(h)
                if best is None or q>best[0]:best=(q,how,s,h,p,inf['_try']['d']);os.replace(OUT+'/_try.mp3',f'{OUT}/{k}.mp3')
                if q==2:break
            q,how,s,h,p,d=best;raw[k]=dict(t=t,m=mouth(f'{OUT}/{k}.mp3'),ps=p,how=how,s=s,d=d,heard=h,ok=q);json.dump(raw,open(P,'w'),ensure_ascii=False,indent=0)
            print(['??','1 ','ok'][q],k,t,p,how,s,d,h,'' if q==2 else said,flush=True)
