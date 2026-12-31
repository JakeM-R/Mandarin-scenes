"""python3 rec19.py "Li Ming" zm_010: records one person's lines for Lessons 19 to 21 into out19/. Add line names to redo only those.
Every line is made several ways. Two speech recognisers hear each one, and the first that both understand is kept, plainest way first.
out19/clips.json has each line and its mouth movements; out19/report.json has what was heard. 'one' means only one of them understood it, BAD means neither: listen to those."""
import os,sys,re
os.makedirs('out19/try',exist_ok=True)
src=open('rec.py').read().split('\ninf={}')[0].replace('out2/','out19/try/').replace("max(e.max()*.006,6e-5)","e.max()*.03");exec(src)
import probe,shutil
from huggingface_hub import hf_hub_download
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
# tones the model's dictionary gets wrong or leaves out: 有 rises before 女, 姐 and 很, 也 rises before 很, 两口 is liang2 kou3, 知道 ends light as the lessons write it
FIX=[('我2又3/ㄋㄩ3','我3/又2ㄋㄩ3'),('/又3/ㄋㄩ3','/又2ㄋㄩ3'),('ㄇㄟ2又3/ㄐㄝ3','ㄇㄟ2又2/ㄐㄝ3'),('ㄋㄧ2又3/ㄐㄝ3','ㄋㄧ3/又2ㄐㄝ3'),('我2又3/ㄏㄣ3','我3/又2ㄏㄣ3'),('ㄝ2又3/ㄏㄣ3','ㄝ3/又2ㄏㄣ3'),('我2ㄝ3/ㄏㄣ3','我3/ㄝ2ㄏㄣ3'),('又2ㄌ阳3ㄎㄡ5','又3/ㄌ阳2ㄎㄡ3'),('ㄓ十1ㄉㄠ4','ㄓ十1ㄉㄠ5'),('? !','?')];g0=probe.g
def g(t):
    r=g0(t);p=r[0]
    for a,b in FIX:p=p.replace(a,b)
    return (p,*r[1:])
probe.g=g
who,v,*only=sys.argv[1:];J=json.load(open('/home/claude/mandarin-scenes/workshop/lessons-19-21-lines.json'))
probe.V=torch.load(hf_hub_download('hexgrad/Kokoro-82M-v1.1-zh',f'voices/{v}.pt'),weights_only=True)
W=[WhisperModel(s,device='cpu',compute_type='int8',cpu_threads=2) for s in('small','medium')]
half=lambda t:re.sub(r'(\d+):30','\\1点半',re.sub(r'(\d+):00','\\1点',t));D='零一二三四五六七八九';num=lambda m:(lambda n:('一百' if n>99 else '')+((D[n//10%10] if n>19 else '')+'十' if n//10%10 else '')+(D[n%10] if n%10 else ''))(int(m[0]))
py=lambda t:' '.join(lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',re.sub(r'\d+',num,half(t))).replace('儿','')))
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
def hear(f,m):return ''.join(z.text for z in W[m].transcribe(np.concatenate([np.zeros(4800,np.float32),pcm(f),np.zeros(8000,np.float32)]),language='zh',beam_size=5,condition_on_previous_text=False)[0])
def mid(t,sp):   # said three times, the middle one kept
    x,ps,c=dur(t*3,sp);i=[k for k,ch in enumerate(ps) if ch in GAP];n=len(i)//3;return x[cutpt(x,c[i[n-1]+1],c[i[n-1]+2]):cutpt(x,c[i[2*n-1]+1],c[i[2*n-1]+2])],g(t)[0]
def last(t,sp):
    x,ps,c=dur(t*3,sp);i=[k for k,ch in enumerate(ps) if ch in GAP];n=len(i)//3;return x[cutpt(x,c[i[2*n-1]+1],c[i[2*n-1]+2]):],g(t)[0]
L=lambda f:json.load(open(f)) if os.path.exists(f) else {}
clips,rep,inf=L('out19/clips.json'),L('out19/report.json'),{}
for r in J['record']:
    k,t=r['name'],r['text']
    if r['who']!=who or only and k not in only or not only and rep.get(k,{}).get('ok')==2:continue
    sp=float(os.environ.get('SP') or J['speeds'][r['speed']]);short=len(re.sub(r'[^\u4e00-\u9fff]','',t))<=3;two=bool(re.search('[，！？。].',t));ways=[(line,t)] if two or not short else [(last,t),(mid,t)]
    ways+=[(mid if short else line,t.replace('！','。')),(line,t.replace('，','！')),(last,t)];best=None
    for s in(1,.94,1.06):
        for n,(f,u) in enumerate(ways):
            try:x,p=f(u,sp*s)
            except Exception:continue
            q=f'{k}_{n}_{s}';save(q,x,t,'','',p);F=f'out19/try/{q}.mp3';h=[hear(F,0),hear(F,1)];ok=sum(py(y)==py(t) for y in h);c=(ok,q,h,p,inf[q]['d']);best=c if best is None or ok>best[0] else best
            if ok==2:break
        if best[0]==2:break
    ok,q,h,p,d=best;shutil.copy(f'out19/try/{q}.mp3',f'out19/{k}.mp3');x=pcm(f'out19/{k}.mp3');n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
    clips[k]=dict(t=t,m=''.join('0' if a<m*.12 else '2' if a<m*.55 else '3' for a in e));rep[k]=dict(ok=ok,take=q,heard=h,ps=p,d=d);print('##',('BAD','one','ok ')[ok],k,t,p,d,q[len(k):],h if ok<2 else '',flush=True)
    json.dump(clips,open('out19/clips.json','w'),ensure_ascii=False);json.dump(rep,open('out19/report.json','w'),ensure_ascii=False)
