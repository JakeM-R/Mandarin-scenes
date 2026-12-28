src=open('rec3.py').read().split('\nLN=')[0].replace('out4/','out5/');exec(src);import os;os.makedirs('out5',exist_ok=True)
inf={};T={}
for sp in(1,1.12,1.25):
    x,p=third('没关系！',sp);save(f'ok3-{sp}',x,'没关系！','','',p);T[f'ok3-{sp}']='没关系！'
    x,p=line('没关系！',sp);save(f'ok1-{sp}',x,'没关系！','','',p);T[f'ok1-{sp}']='没关系！'
    x,p=line('没关系，没关系！',sp);save(f'okk-{sp}',x,'没关系，没关系！','','',p);T[f'okk-{sp}']='没关系，没关系！'
json.dump({k:dict(t=t) for k,t in T.items()},open('out5/clips.json','w'),ensure_ascii=False)
for k in T:
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'out5/{k}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32);n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max();print('M',k,round(len(x)/16000,2),''.join('0' if q<m*.12 else '2' if q<m*.55 else '3' for q in e))
