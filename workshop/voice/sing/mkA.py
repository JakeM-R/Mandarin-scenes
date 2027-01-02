"""method A: SoulX-Singer sings as her. python3 mkA.py prompt steps name:mode:seed ..."""
from b3 import *;from songs import S;from notes import cents
def when(o):
    q=.15;r=[];b=60/o['bpm']
    for m,bt,rest,*_ in o['n']:r.append((q,bt*b,m));q+=(bt+rest)*b
    return r
pr=prompt(tag=sys.argv[1]);st=int(sys.argv[2])
for q in sys.argv[3:]:
    k,mode,sd=q.split(':');o=S[k];sd=int(sd)
    if mode=='score':y=sing(score(o['py'],[(a[0],a[1],a[2]) for a in o.get('score',o['n'])],o['bpm'],.15,.3),pr,seed=sd,steps=st);nn=None
    else:y,nn=mel(o['py'],o['n'],o['bpm'],seed=sd,steps=st,pr=pr,bend=o.get('bend'),jit=o.get('jit',8),vib=22)
    f=f'{O}A_{sys.argv[1]}_{k}_{mode}{sd}.wav';wr(f,y);print('made',os.path.basename(f),cents(y,nn) if nn else cents(y,when(o)),flush=True)
