"""The clerk's six read-backs have to sound alike, or the pace gives the mistake away. Finds one way of saying them that works for all six."""
exec(open('redo13.py').read())
K=['tk-r-'+x for x in('ok','city','day','half','back','oneway')];voice('zf_022')
for a in('，','！'):
    for s in(1,.95,.9):
        q=[]
        for k in K:
            t=R[k]['text'];u=t.replace('，',a);x,p=line(u,s);save(f'{k}_g{a}{s}',x,t,'','',p);f=f'{OUT}/try/{k}_g{a}{s}.mp3';h=(h0(f),hw(f,0));q.append(sum(py(y)==py(t) for y in h));print(a,s,k,q[-1],inf[f'{k}_g{a}{s}']['d'],[y for y in h if py(y)!=py(t)],flush=True)
        print('==',a,s,q,flush=True)
