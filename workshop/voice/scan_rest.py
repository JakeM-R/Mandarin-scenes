"""Voices for the people still without one in Lessons 13 to 24. rest/ holds five samples each, checked by speech recognition."""
import re,glob,json,os,subprocess
src=open('r.py').read().split("os.makedirs('out'")[0];exec(src)
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
import difflib
W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);py=lambda t:lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t.replace('6点45','六点四十五').replace('6:45','六点四十五').replace('7点','七点').replace('7:00','七点')))
S={'clerk':(1.08,"您好！去哪儿？什么时候去？明天上午去北京，明天下午回来，是吗？对不起，对不起！上海很好！我也想去！",['zf_006','zf_022','zf_047','zf_007','zf_024','zf_032']),
'lost':(1,"我也不知道！请问，书店在哪儿？没关系！谢谢！再见！",['zf_008','zf_003','zf_005','zf_002','zf_088','zf_004']),
'man':(1.22,"六点四十五分！我的火车七点开！不在这边。在医院右边，在书店后边。是！再见！",['zm_014','zm_055','zm_058','zm_050','zm_061','zm_062']),
'new':(.88,"你好！你是李明吗？对不起，请说慢一点儿。谢谢你！认识你很高兴！",['zf_001','zf_028','zf_093','zf_049','zf_067','zf_042'])}
os.makedirs('rest',exist_ok=True)
for k,(sp,t,vs) in S.items():
    ps=[g(q)[0] for q in re.findall(r'.*?[！？。]',t)]
    for v in vs:
        V=torch.load(b+f'voices/{v}.pt',weights_only=True);out=[]
        for p in ps:
            with torch.no_grad():x=M(p,V[len(p)-1],sp).numpy().astype(np.float32)
            out+=[trim(x),np.zeros(int((.16 if k=='man' else .26)*SR),np.float32)]
        x=np.concatenate(out);e=env(x);x=np.clip(x*(.1/np.sqrt((x[e>e.max()*.1]**2).mean())),-.97,.97)
        f=f'rest/{k}-{v}.mp3';subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','64k','-ar','44100',f],input=(x*32767).astype(np.int16).tobytes(),check=True)
        a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        h=''.join(z.text for z in W.transcribe(a,language='zh',beam_size=3)[0]);print('##',k,v,round(len(x)/SR,1),round(difflib.SequenceMatcher(None,py(h),py(t)).ratio(),2),h,flush=True)
