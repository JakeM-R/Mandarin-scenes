"""puts Wang Lan's five sung lines into a/, and only their mouth movements into lesson22.js and lesson24.js"""
import re,shutil,subprocess,os,pathlib,numpy as np
from wl import rd,A
from finish import finish;from songs import S
O='/home/claude/work/out/';R=pathlib.Path('/home/claude/mandarin-scenes');os.makedirs(O+'five',exist_ok=True)
T={'w-22-songbad2':'A_p3_w-22-songbad2_melody2','w-24-song':'A_p3_w-24-song_score3','w-24-songbad':'A_p3_w-24-songbad_melody2'}
for k in('w-22-song','w-22-songbad'):shutil.copy(f'{O}pick/A_{k}.mp3',f'{O}five/{k}.mp3')   # exactly the ones Jake chose
for k,f in T.items():print(k,finish(rd(O+f+'.wav'),f'{O}five/{k}.mp3',S[k]['t'],loud=S[k].get('loud',1)))
def mouth(f):x=rd(f,16000);n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max();return ''.join('0' if q<m*.12 else '2' if q<m*.55 else '3' for q in e)
for les in('22','24'):
    p=R/f'lesson{les}.js';s=p.read_text()
    for k in S:
        if k[2:4]!=les:continue
        m=mouth(f'{O}five/{k}.mp3');s,c=re.subn(r'("%s": ")[023]*(")'%k,lambda z:z[1]+m+z[2],s);assert c==1,(k,c);shutil.copy(f'{O}five/{k}.mp3',R/f'a/{k}.mp3');print(k,len(m))
    p.write_text(s)
