"""melody control: the exact pitch line is drawn, so she can slide, wobble and miss"""
from sx import *;from ksing import curve
p=prompt()
def mel(words,notes,bpm,seed=1,steps=32,pr=p,lead=.15,tail=.3,bend=None,**kw):
    """notes: (midi.., beats, rest, cents off, slide, vibrato). bend: {note number: (shares, cents)} a drawn line on top"""
    t=score(words,[(n[0] if isinstance(n[0],list) else n[0],n[1],n[2]) for n in notes],bpm,lead,tail);b=60/bpm;q=lead;nn=[]
    for m,bt,rest,off,sl,vb in notes:nn.append((q,bt*b,[(x,y/bt) for x,y in m] if isinstance(m,list) else m,off,sl,vb));q+=(bt+rest)*b
    N=int(sum(t['duration'])*50)+2;f=curve(nn,N,50,seed,**kw)
    for i,(u,c) in (bend or {}).items():
        a,L=nn[i][:2];i0,i1=int(a*50),int((a+L)*50);z=np.interp(np.linspace(0,1,i1-i0),u,c);f[i0:i1]*=2**(z/1200)
    un={'c':.09,'g':.04,'z':.08,'j':.06,'d':.03,'p':.08,'x':.1,'q':.1,'h':.08}   # consonants have no pitch
    for (a,L,*_),w in zip(nn,words):
        k=.12 if w.startswith('ch') else un.get(w[0],0)
        if k:i0=int(a*50);f[i0:i0+max(1,int(k*50))]=0
    t['f0']=f;return sing(t,pr,control='melody',seed=seed,steps=steps),nn
N=[58,61,63,61,58,61,63,66]
BAD=dict(beats=[1.1,1.4,.7,2.4,.75,1.5,1.1,3.3],off=[0,-20,-140,-210,70,-170,-250,-230],slide=[0,-40,-60,-120,-30,-60,-40,0],bend={7:([0,.12,.35,.5,.56,.64,1],[-260,-60,60,90,0,-90,-170])})
if __name__=='__main__':
    which=sys.argv[1:]
    from notes import cents
    if 'good' in which:y,nn=mel(LOVE,[(n,b,.35 if i==3 else 0,0,0,None) for i,(n,b) in enumerate(zip(N,[1,1,1,2,1,1,1,2.6]))],112,vib=22,jit=7);wr(O+'b3_good.wav',y);print('good',cents(y,nn),flush=True)
    if 'bad' in which:y,nn=mel(LOVE,[(n,b,.35 if i==3 else 0,o,s,45 if i in(3,7) else None) for i,(n,b,o,s) in enumerate(zip(N,BAD['beats'],BAD['off'],BAD['slide']))],112,bend=BAD['bend'],jit=22);wr(O+'b3_bad.wav',y);print('bad',cents(y,nn),flush=True)
