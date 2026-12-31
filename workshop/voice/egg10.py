"""python3 egg10.py: 你的鸡蛋！ slowly. Said slowly alone, speech recognition kept hearing an extra syllable, so this tries more speeds and ways."""
import sys;sys.argv=['rec10.py','nobody','zm_010'];exec(open('rec10.py').read())
t='你的鸡蛋！'
for s in(.9,.86,.82,.78,.72):
    for n,(f,u) in enumerate([(line,t),(line,'你的鸡蛋。'),(last,t),(mid,t),(last,'你的鸡蛋。')]):
        x,p=f(u,s);q=f'egg_{n}_{s}';save(q,x,t,'','',p);h=[hear(f'out10/try/{q}.mp3',m) for m in(0,1)];print('##',q,inf[q]['d'],h,[py(a)==py(t) for a in h],flush=True)
a=pcm('out10/restaurant.mp3');print('## restaurant:',[z.text for z in W[1].transcribe(a,language='zh')[0]])
