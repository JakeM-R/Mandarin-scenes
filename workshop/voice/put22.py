"""python3 put22.py: copies out22/ into a/ and fills in the mouth movements in lesson22.js to lesson24.js. Changes nothing else. Run again after re-making a line."""
import json,re,shutil,pathlib
R=pathlib.Path('/home/claude/mandarin-scenes');C=json.load(open('out22/clips.json'));J=json.load(open(R/'workshop/lessons-22-24-lines.json'))
for i in('22','23','24'):
    ks=[r['name'] for r in J['record'] if r['lesson']==i and r['name'] in C]
    if not ks:continue
    for k in ks:shutil.copy(f'out22/{k}.mp3',R/f'a/{k}.mp3')
    p=R/f'lesson{i}.js';s=p.read_text();n=len(ks);new="m: ("+json.dumps({k:C[k]['m'] for k in ks})+")[k] || '' }]))"
    s,c=re.subn(r"m: (?:''|\(\{[^}]*\}\)\[k\] \|\| '') \}\]\)\)",lambda m:new,s);assert c==1,i;p.write_text(s);print(i,n)
