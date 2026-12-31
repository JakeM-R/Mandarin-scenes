"""python3 rec16.py "Li Ming" zm_010: records one person's lines for Lessons 16 to 18 into out16/. Add line names to redo only those.
As rec10.py: every line is made several ways, speech recognition hears each one, and the first that both recognisers understand is kept, plainest way first. 'one' means only one of them did.
New here: lines marked "phone" go through a phone line (telephone()), and are checked after that. Fast lines are checked slowed down, with the pitch kept, as every word must still be there.
out16/clips.json has each line and its mouth movements; out16/report.json has what was heard. Lines nobody understood say BAD: listen to them."""
import os,sys,re
os.makedirs('out16/try',exist_ok=True)
src=open('rec.py').read().split('\ninf={}')[0].replace('out2/','out16/try/').replace("max(e.max()*.006,6e-5)","e.max()*.03");exec(src)
import probe,shutil,zlib
from huggingface_hub import hf_hub_download
import sherpa_onnx as so
from pypinyin import lazy_pinyin
from scipy.signal import butter,sosfiltfilt
# what the model's dictionary gets wrong. On the phone 喂 is wéi, not wèi. The rest are third tones side by side, where the first one rises
FIX=[('为4!','为2!'),('为4?','为2?'),('为4.','为2.'),
 ('我2ㄝ3/ㄒㄧ3','我3/ㄝ2ㄒㄧ3'),('我2ㄝ3/ㄏㄣ3','我3/ㄝ2ㄏㄣ3'),   # 我也喜欢, 我也很忙
 ('ㄓ中1ㄨ3/ㄏㄣ3','ㄓ中1ㄨ2/ㄏㄣ3'),                             # 中午很忙
 ('ㄍㄟ2我3/ㄉㄚ3','ㄍㄟ2我2/ㄉㄚ3'),('我3ㄍㄟ2ㄋㄧ3/ㄉㄚ3','我3/ㄍㄟ2ㄋㄧ2/ㄉㄚ3'),('ㄍㄟ2ㄋㄧ3/ㄉㄚ3','ㄍㄟ2ㄋㄧ2/ㄉㄚ3'),   # 给我打, 给你打
 ('ㄌ又4ㄉ言3ㄨ3','ㄌ又4ㄉ言2ㄨ3')]                                # 六点五十, as in 九点五十
g0=probe.g
def g(t):
    r=g0(t);p=r[0]
    for a,b in FIX:p=p.replace(a,b)
    return (p,*r[1:])
probe.g=g
REPO=os.environ.get('REPO','/home/claude/mandarin-scenes')
who,v,*only=sys.argv[1:];J=json.load(open(REPO+'/workshop/lessons-16-18-lines.json'))
probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True)
def model(n):
    from huggingface_hub import snapshot_download
    return snapshot_download('csukuangfj/sherpa-onnx-'+n,allow_patterns=['model.int8.onnx','tokens.txt'])+'/'
a_,b_=model('sense-voice-zh-en-ja-ko-yue-2024-07-17'),model('paraformer-zh-2023-09-14')   # two Mandarin recognisers. Much better than Whisper on short lines, and quicker
W=[so.OfflineRecognizer.from_sense_voice(a_+'model.int8.onnx',a_+'tokens.txt',num_threads=2,language='zh',use_itn=False),so.OfflineRecognizer.from_paraformer(b_+'model.int8.onnx',b_+'tokens.txt',num_threads=2)]
D='零一二三四五六七八九';num=lambda m:(lambda n:('一百' if n>99 else '')+((D[n//10%10] if n>19 else '')+'十' if n//10%10 else '')+(D[n%10] if n%10 or not n else ''))(int(m[0]))
def py(t):
    t=re.sub(r'(\d+)[:：.](\d+)分?',r'\1点\2分',t);t=re.sub(r'(?<!\d)2(?=个|点)','两',t)          # recognition writes 6:45 and 2个
    return ' '.join(lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',re.sub(r'\d+',num,t)).translate({ord('儿'):None,ord('兒'):None})))
def telephone(x,k):
    """narrow, slightly overdriven, with a faint hiss and a few crackles. Every word stays clear"""
    R=np.random.default_rng(zlib.crc32(k.encode()));band=butter(2,(200,3500),'bandpass',fs=SR,output='sos');x=np.concatenate([np.zeros(int(.06*SR)),x,np.zeros(int(.10*SR))])
    e=env(x);x=x/np.sqrt((x[e>e.max()*.1]**2).mean());y=sosfiltfilt(band,x);y=np.tanh(y*.7)/.7
    n=R.normal(0,.022,len(x));
    for i in R.integers(0,len(x)-200,max(2,int(len(x)/SR*3.5))):n[i:i+90]+=R.normal(0,1,90)*np.exp(-np.arange(90)/16)*R.uniform(.12,.34)
    return (y+sosfiltfilt(band,n)).astype(np.float32)
def pcm(f,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
def hear(f,m,af=None):
    z=W[m].create_stream();z.accept_waveform(16000,np.concatenate([np.zeros(4800,np.float32),pcm(f,af),np.zeros(8000,np.float32)]));W[m].decode_stream(z);return z.result.text
def held(t,sp,f):   # 忙吗 runs together, so hold just those sounds a little longer: the model's speed can be set for each one
    ps=g(t)[0];v=torch.full((len(ps)+2,),float(sp));i=ps.index('ㄇㄤ2');j=ps.index('ㄇㄚ5')
    for n,k in zip(f,(i,i+1,j,j+1)):v[k+1]=sp/n
    with torch.no_grad():return probe.M(ps,probe.V[len(ps)-1],v).numpy().astype(np.float32),ps
def mid(t,sp):   # said three times, the middle one kept
    x,ps,c=dur(t*3,sp);i=[k for k,ch in enumerate(ps) if ch in GAP];n=len(i)//3;return x[cutpt(x,c[i[n-1]+1],c[i[n-1]+2]):cutpt(x,c[i[2*n-1]+1],c[i[2*n-1]+2])],g(t)[0]
def last(t,sp):
    x,ps,c=dur(t*3,sp);i=[k for k,ch in enumerate(ps) if ch in GAP];n=len(i)//3;return x[cutpt(x,c[i[2*n-1]+1],c[i[2*n-1]+2]):],g(t)[0]
def store(k,q,t,ok,h,p,d):
    shutil.copy(f'out16/try/{q}.mp3',f'out16/{k}.mp3');x=pcm(f'out16/{k}.mp3');n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
    clips[k]=dict(t=t,m=''.join('0' if a<m*.12 else '2' if a<m*.55 else '3' for a in e));rep[k]=dict(ok=ok,take=q,heard=h,ps=p,d=d)
    json.dump(clips,open('out16/clips.json','w'),ensure_ascii=False);json.dump(rep,open('out16/report.json','w'),ensure_ascii=False)
L=lambda f:json.load(open(f)) if os.path.exists(f) else {}
clips,rep,inf=L('out16/clips.json'),L('out16/report.json'),{};PAUSE=dict(GAP)
if __name__=='__main__':
  for r in J['record']:
    k,t=r['name'],r['text'].replace('？！','？')
    if r['who']!=who or only and k not in only:continue
    if os.environ.get('SKIP') and k in rep and os.path.exists(f'out16/{k}.mp3'):continue
    fast=r['speed']=='fast';af='atempo=0.68' if fast else None;GAP.update({a:b*(.45 if fast else 1) for a,b in PAUSE.items()})   # a man in a hurry doesn't stop between sentences
    sp=float(os.environ.get('SP') or J['speeds'][r['speed']]);short=len(re.sub(r'[^\u4e00-\u9fff]','',t))<=3;two=bool(re.search('[，！？。].',t));ways=[(line,t)] if two or not short else [(last,t),(mid,t)]
    ways+=[(mid if short else line,t.replace('！','。')),(line,t.replace('，','！')),(last,t)];best=None
    if '忙吗' in t:ways=ways[:1]+[(lambda u,z,f=f:held(u,z,f),t) for f in((1.4,1.1,1.4,1.2),(1.8,1.1,1.8,1.3),(1.6,.9,2.2,1.4),(2.2,1.2,2.4,1.5))]+ways[1:]
    for s in(1,.94,1.06,.9):
        for n,(f,u) in enumerate(ways):
            try:x,p=f(u,sp*s)
            except Exception:continue
            if r.get('phone'):x=telephone(x,k)
            q=f'{k}_{n}_{s}';save(q,x,t,'','',p);h=[hear(f'out16/try/{q}.mp3',m,af) for m in(0,1)];ok=sum(py(a)==py(t) for a in h)
            if best is None or ok>best[0]:best=(ok,q,h,p,inf[q]['d'])
            if ok==2:break
        if best[0]==2:break
    ok,q,h,p,d=best;store(k,q,r['text'],ok,h,p,d);print('##',('BAD','one','ok ')[ok],k,t,p,d,q[len(k):],h if ok<2 or q[len(k):]!='_0_1' else '',flush=True)
