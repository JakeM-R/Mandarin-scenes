"""python3 rec22.py "Li Ming" zm_010: records one person's lines for Lessons 22 to 24 into out22/. Add line names to redo only those.
Every line is made several ways. Speech recognition hears each one, and the first that's understood is kept, plainest way first.
out22/clips.json has each line and its mouth movements; out22/report.json has what was heard. Lines nobody understood say BAD: listen to them."""
import os,sys,re
os.makedirs('out22/try',exist_ok=True)
src=open('rec.py').read().split('\ninf={}')[0].replace('out2/','out22/try/').replace("max(e.max()*.006,6e-5)","e.max()*.03");exec(src)
import probe,shutil
from huggingface_hub import hf_hub_download
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
# what the model's dictionary gets wrong in these lines: ye rises before hen in wo ye hen mang; da belongs with baozi, not with chi
FIX=[('我2ㄝ3/ㄏㄣ3','我3/ㄝ2ㄏㄣ3'),('ㄔ十1ㄉㄚ4/ㄅㄠ1','ㄔ十1/ㄉㄚ4ㄅㄠ1')];g0=probe.g
def g(t):
    r=g0(t);p=r[0]
    for a,b in FIX:p=p.replace(a,b)
    return (p,*r[1:])
probe.g=g
who,v,*only=sys.argv[1:];J=json.load(open('/home/claude/mandarin-scenes/workshop/lessons-22-24-lines.json'))
probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True)
W=[WhisperModel(s,device='cpu',compute_type='int8',cpu_threads=2) for s in('small','medium')]
D='零一二三四五六七八九';num=lambda m:(lambda n:('一百' if n>99 else '')+((D[n//10%10] if n>19 else '')+'十' if n//10%10 else '')+(D[n%10] if n%10 else ''))(int(m[0]))
py=lambda t:' '.join(lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',re.sub(r'\d+',num,t)).replace('儿','')))
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
def hear(f,m):return ''.join(z.text for z in W[m].transcribe(np.concatenate([np.zeros(4800,np.float32),pcm(f),np.zeros(8000,np.float32)]),language='zh',beam_size=5,condition_on_previous_text=False)[0])
def mid(t,sp):   # said three times, the middle one kept
    x,ps,c=dur(t*3,sp);i=[k for k,ch in enumerate(ps) if ch in GAP];n=len(i)//3;return x[cutpt(x,c[i[n-1]+1],c[i[n-1]+2]):cutpt(x,c[i[2*n-1]+1],c[i[2*n-1]+2])],g(t)[0]
def last(t,sp):
    x,ps,c=dur(t*3,sp);i=[k for k,ch in enumerate(ps) if ch in GAP];n=len(i)//3;return x[cutpt(x,c[i[2*n-1]+1],c[i[2*n-1]+2]):],g(t)[0]
L=lambda f:json.load(open(f)) if os.path.exists(f) else {}
clips,rep,inf=L('out22/clips.json'),L('out22/report.json'),{}
for r in J['record']:
    k,t=r['name'],r['text']
    if r['who']!=who or only and k not in only or 'sung' in r:continue   # sung lines need their own script
    sp=float(os.environ.get('SP') or J['speeds'][r['speed']]);short=len(re.sub(r'[^\u4e00-\u9fff]','',t))<=3;two=bool(re.search('[，！？。].',t));ways=[(line,t)] if two or not short else [(last,t),(mid,t)]
    ways+=[(mid if short else line,t.replace('！','。')),(line,t.replace('，','！')),(last,t)];best=None
    for s in(1,.94,1.06):
        for n,(f,u) in enumerate(ways):
            try:x,p=f(u,sp*s)
            except Exception:continue
            q=f'{k}_{n}_{s}';save(q,x,t,'','',p);F=f'out22/try/{q}.mp3';h=[hear(F,0)];ok=py(h[0])==py(t)
            if not ok:h.append(hear(F,1));ok=py(h[1])==py(t)
            c=(ok,q,h,p,inf[q]['d']);best=c if best is None or ok else best
            if ok:break
        if best[0]:break
    ok,q,h,p,d=best;shutil.copy(f'out22/try/{q}.mp3',f'out22/{k}.mp3');x=pcm(f'out22/{k}.mp3');n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
    clips[k]=dict(t=t,m=''.join('0' if a<m*.12 else '2' if a<m*.55 else '3' for a in e));rep[k]=dict(ok=ok,take=q,heard=h,ps=p,d=d);print('##','ok ' if ok else 'BAD',k,t,p,d,q[len(k):],h if not ok or len(h)>1 else '',flush=True)
    json.dump(clips,open('out22/clips.json','w'),ensure_ascii=False);json.dump(rep,open('out22/report.json','w'),ensure_ascii=False)
