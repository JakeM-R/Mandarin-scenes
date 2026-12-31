"""python3 put10.py: copies out10/ into a/ and fills in the mouth movements in lesson10.js to lesson12.js. Changes nothing else. Run again after re-making a line."""
import json,re,shutil,pathlib
R=pathlib.Path('/home/claude/mandarin-scenes');C=json.load(open('out10/clips.json'));J=json.load(open(R/'workshop/lessons-10-12-lines.json'))
for i in('10','11','12'):
    ks=[r['name'] for r in J['record'] if r['lesson']==i and r['name'] in C]
    if not ks:continue
    for k in ks:shutil.copy(f'out10/{k}.mp3',R/f'a/{k}.mp3')
    p=R/f'lesson{i}.js';s=p.read_text();n=len(ks);new="m: ("+json.dumps({k:C[k]['m'] for k in ks})+")[k] || '' }]))"
    s,c=re.subn(r"m: (?:''|\(\{[^}]*\}\)\[k\] \|\| '') \}\]\)\)",lambda m:new,s);assert c==1,i;p.write_text(s);print(i,n)
shutil.copy('out10/restaurant.mp3',R/'a/restaurant.mp3')
