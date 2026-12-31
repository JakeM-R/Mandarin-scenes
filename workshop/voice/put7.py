"""python3 put7.py: copies out12/ into /a/ and writes each clip's mouth movements into lesson07.js to lesson09.js. Touches nothing else in them."""
import json,pathlib,re,shutil
R=pathlib.Path(__file__).resolve().parents[2];C=json.load(open('out12/clips.json'))
for i,p in(('07','s-'),('08','o-'),('09','z-')):
    f=R/f'lesson{i}.js';s=f.read_text();m={k:v['m'] for k,v in C.items() if k.startswith(p)};new='[k, { t, m: ('+json.dumps(m)+')[k] }]'
    s,n=re.subn(r"\[k, \{ t, m: (?:''|\(\{.*?\}\)\[k\]) \}\]",lambda _:new,s);assert n==1,i;f.write_text(s)
    for k in m:shutil.copy(f'out12/{k}.mp3',R/f'a/{k}.mp3')
    print(i,len(m))
