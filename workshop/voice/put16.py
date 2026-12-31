"""python3 put16.py: copies the voices and sounds in out16/ into a/, and fills in the mouth movements in lesson16.js to lesson18.js. Also sets the quiet rain under the talking in Lesson 18. Changes nothing else. Run again after re-making a line."""
import json,re,shutil,pathlib,os
R=pathlib.Path(os.environ.get('REPO','/home/claude/mandarin-scenes'));C=json.load(open('out16/clips.json'));J=json.load(open(R/'workshop/lessons-16-18-lines.json'))
for i in('16','17','18'):
    ks=[r['name'] for r in J['record'] if r['lesson']==i and r['name'] in C]
    for k in ks:shutil.copy(f'out16/{k}.mp3',R/f'a/{k}.mp3')
    p=R/f'lesson{i}.js';s=p.read_text();new="m: ("+json.dumps({k:C[k]['m'] for k in ks})+")[k] || '' }]))"
    s,c=re.subn(r"m: (?:''|\(\{[^}]*\}\)\[k\] \|\| '') \}\]\)\)",lambda m:new,s);assert c==1,i
    if i=='18' and 'rain-bed' not in s:assert s.count("noise: 'rain',")==1;s=s.replace("noise: 'rain',","noise: 'rain', bed: 'rain-bed',")
    p.write_text(s);print(i,len(ks))
for n in('platform','hotelroom','ring','ringout','rain','rain-bed'):shutil.copy(f'out16/{n}.mp3',R/f'a/{n}.mp3')
