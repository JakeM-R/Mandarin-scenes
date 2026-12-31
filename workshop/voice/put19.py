"""python3 put19.py: copies out19/ into a/ and fills in the mouth movements in lesson19.js to lesson21.js. Changes nothing else. Run again after re-making a line."""
import json,re,shutil,pathlib
R=pathlib.Path('/home/claude/mandarin-scenes');C=json.load(open('out19/clips.json'));J=json.load(open(R/'workshop/lessons-19-21-lines.json'))
for i in("19","20","21"):
    ks=[r['name'] for r in J['record'] if r['lesson']==i and r['name'] in C]
    if not ks:continue
    for k in ks:shutil.copy(f'out19/{k}.mp3',R/f'a/{k}.mp3')
    p=R/f'lesson{i}.js';s=p.read_text();n=len(ks);new="m: ("+json.dumps({k:C[k]['m'] for k in ks})+")[k] || '' }]))"
    s,c=re.subn(r"m: (?:''|\(\{[^}]*\}\)\[k\] \|\| '') \}\]\)\)",lambda m:new,s);assert c==1,i;p.write_text(s);print(i,n)
for n in('dinner','dinner-bed'):shutil.copy(f'out19/{n}.mp3',R/f'a/{n}.mp3')
