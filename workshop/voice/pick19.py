"""python3 pick19.py name=way_speed ...: puts chosen takes from fix19.py into out19/, with their mouth movements. Then run put19.py."""
import sys,json,shutil,subprocess,numpy as np
C=json.load(open('out19/clips.json'));P=json.load(open('out19/report.json'))
for a in sys.argv[1:]:
    k,q=a.split('=');shutil.copy(f'out19/try/fix_{k}_{q}.mp3',f'out19/{k}.mp3')
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'out19/{k}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
    e=np.array([np.sqrt((x[i:i+1280]**2).mean()) for i in range(0,len(x),1280)]);m=e.max();C[k]['m']=''.join('0' if v<m*.12 else '2' if v<m*.55 else '3' for v in e);P[k].update(take='fix_'+k+'_'+q,d=round(len(x)/16000,2),heard=['chosen from fix19.py, both right']);print(k,P[k]['d'],C[k]['m'])
json.dump(C,open('out19/clips.json','w'),ensure_ascii=False);json.dump(P,open('out19/report.json','w'),ensure_ascii=False)
