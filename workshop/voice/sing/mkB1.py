"""method B, first half: her own speech moved onto the notes by PSOLA. The exact tune goes along for the second half"""
from ksing import *;from wl import wr;from songs import S;from notes import cents;import sys
O='/home/claude/work/out/'
for k in sys.argv[1:] or S:
    o=S[k];n=[list(a) for a in o['n']];kw=dict(jit=o.get('jit',8),vib=22)
    y,nn,ps,r=psola(o['t'],n,o['bpm'],sp=.7,**kw);N_=len(y)//480;f=curve(nn,N_,50,1,**kw)
    for i,(u,c) in o.get('bend',{}).items():a,L=nn[i][:2];i0,i1=int(a*50),min(N_,int((a+L)*50));f[i0:i1]*=2**(np.interp(np.linspace(0,1,i1-i0),u,c)/1200)
    wr(f'{O}B0_{k}.wav',y);np.save(f'{O}B0_{k}.npy',f);print(k,r,cents(y,nn))
