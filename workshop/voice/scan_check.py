import json,re,subprocess,numpy as np,difflib
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
T={'s':"您好您好七块一个要几个不是二个是两个你会说中文这个不要钱",'o':"您好您想喝什么有茶有水也有牛奶好热的您的茶",'c':"您好您想吃什么对不起没有饺子好非常辣我的菜非常好吃"}
nm=str.maketrans('0123456789','零一二三四五六七八九')
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);R=json.load(open('scan.json'))
A={w:[r for r in R if r[0]==w] for w in 'soc'}
for w in A:
    v=sorted(r[2] for r in A[w]);print(w,len(v),'pitch',v[0],v[len(v)//4],v[len(v)//2],v[3*len(v)//4],v[-1])
C={'s':sorted([r for r in A['s'] if 170<=r[2]<=235],key=lambda r:-(r[3]+4*r[5]))[:13],'o':sorted(A['o'],key=lambda r:r[2]*(.6+.4*r[3]/1.6))[:13],'c':sorted([r for r in A['c'] if 105<=r[2]<=165],key=lambda r:-(r[3]+3*r[5]))[:13]}
for w in C:
  for r in C[w]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'scan/{w}-{r[1]}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(x,language='zh',beam_size=3);h=re.sub(r'[^\u4e00-\u9fff]','',''.join(q.text for q in s).translate(nm));print(*r,round(difflib.SequenceMatcher(None,lazy_pinyin(h),lazy_pinyin(T[w])).ratio(),2),h,flush=True)
