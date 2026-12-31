"""python3 check19.py: looks at every finished clip for Lessons 19 to 21 in a/: loudness, length per syllable, clipped starts and ends, silence inside, pitch against the person's others, and a stray sound left over from a repeat."""
import json,re,subprocess,numpy as np
R='/home/claude/mandarin-scenes/';J=json.load(open(R+'workshop/lessons-19-21-lines.json'));C=json.load(open('out19/clips.json'));P=json.load(open('out19/report.json'));S=16000;rows=[]
for r in J['record']:
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f"{R}a/{r['name']}.mp3",'-f','f32le','-ac','1','-ar',str(S),'-'],capture_output=True,check=True).stdout,np.float32)
    n=160;e=np.sqrt(np.array([(x[i:i+n*2]**2).mean() for i in range(0,len(x)-n*2,n)]));m=e.max();on=np.where(e>m*.05)[0];a,b=on[0],on[-1]
    runs=[];s=None
    for i in range(a,b+1):
        if e[i]<m*.03:s=i if s is None else s
        elif s is not None:runs.append((i-s)*10);s=None
    f=[]
    for i in range(0,len(x)-1024,320):
        w=x[i:i+1024];
        if np.sqrt((w**2).mean())<m*.25:continue
        w=w-w.mean();c=np.correlate(w,w,'full')[1023:];lo,hi=S//400,S//70;k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]:f.append(S/k)
    syl=len(re.sub(r'[^\u4e00-\u9fff]','',r['text']).replace('儿',''));act=e>m*.1
    rows.append(dict(k=r['name'],w=r['who'],t=r['text'],sp=r['speed'],loud=round(20*np.log10(np.sqrt((e[act]**2).mean())),1),ps=round(((b-a)*10-sum(q for q in runs if q>120))/syl),lead=a*10,tail=(len(e)-b)*10,gaps=[q for q in runs if q>120],exp=len(re.findall('[，。！？]+(?=[\u4e00-\u9fff])',r['text'])),f=round(float(np.median(f))) if f else 0,end=round(float(e[-3]/m),3)))
for w in dict.fromkeys(r['w'] for r in rows):
    q=[r for r in rows if r['w']==w];md=np.median([r['f'] for r in q]);mp=np.median([r['ps'] for r in q if r['sp']=='natural']);print(w,len(q),'pitch',md,'ms a syllable',mp,'loudness',min(r['loud'] for r in q),max(r['loud'] for r in q))
    for r in q:
        why=[]
        if len(r['gaps'])!=r['exp']:why.append(f"pauses {r['gaps']} not {r['exp']}")
        if abs(np.log(r['f']/md))>.22:why.append(f"pitch {r['f']}")
        if r['ps']>mp*1.45 or r['ps']<mp*.75:why.append(f"{r['ps']} ms a syllable")
        if r['lead']<20 or r['tail']<40 or r['end']>.02:why.append(f"edges {r['lead']} {r['tail']} {r['end']}")
        if why:print('  ',r['k'],r['t'],r['sp'],'; '.join(why),P[r['k']]['take'][len(r['k']):])
