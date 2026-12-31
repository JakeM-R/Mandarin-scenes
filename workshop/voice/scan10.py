"""python3 scan10.py: the waitress's line in every female voice nobody has yet, at the speed she'll be recorded. Then speech recognition on each. scan10/ and scan10.json."""
src=open('scan.py').read().split("os.makedirs('scan'")[0].split('\nS={')[0];exec(src)
exec('def f0'+open('scan.py').read().split('def f0')[1].split("\nos.makedirs('scan'")[0])
T="您好！想吃什么？饺子不辣。面条儿有点儿辣。两个大包子，是吗？好，热茶！对不起，对不起！九十八块。"
used={'zf_099','zf_083','zf_019','zf_040'}
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
import difflib
W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);nm=str.maketrans('0123456789','零一二三四五六七八九')
py=lambda t:lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t.replace('98','九十八').translate(nm)))
os.makedirs('scan10',exist_ok=True);R=[];ps=[g(q)[0] for q in re.findall(r'.*?[！？。]',T)]
for f in sorted(glob.glob(b+'voices/zf_*.pt')):
    n=os.path.basename(f)[:-3]
    if n in used:continue
    V=torch.load(f,weights_only=True);out=[]
    for p in ps:
        with torch.no_grad():x=M(p,V[len(p)-1],1).numpy().astype(np.float32)
        out+=[trim(x),np.zeros(int(.24*SR),np.float32)]
    x=np.concatenate(out);m,q=f0(x);e=env(x);x=x*(.1/np.sqrt((x[e>e.max()*.1]**2).mean()));x=np.clip(x,-.97,.97)
    X=np.abs(np.fft.rfft(x))**2;fr=np.fft.rfftfreq(len(x),1/SR);br=X[fr>2500].sum()/X.sum()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','80k','-ar','44100',f'scan10/{n}.mp3'],input=(x*32767).astype(np.int16).tobytes(),check=True)
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'scan10/{n}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    h=''.join(z.text for z in W.transcribe(a,language='zh',beam_size=3)[0]);r=difflib.SequenceMatcher(None,py(h),py(T)).ratio()
    R.append([n,round(float(m)),round(float(q),2),round(len(x)/SR,1),round(float(br),3),round(r,2)]);print(*R[-1],h,flush=True)
json.dump(R,open('scan10.json','w'))
