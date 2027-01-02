"""Wang Lan's own voice model (Kokoro, zf_083) made to sing from inside: it's given the length of every sound and the tune itself, and makes the sound
once, the same way it makes her speech. Nothing is stretched or rebuilt afterwards. psola() is the other gentle way: her real speech, moved by PSOLA."""
import re,os,numpy as np,torch
_ns={};exec(open('probe.py').read().split("if __name__")[0],_ns)
M,g,env,SR=_ns['M'],_ns['g'],_ns['env'],24000;V=_ns['V']
def curve(notes,N,rate,seed=0,glide=.07,vib=18,jit=9,scoop=60):
    """notes: (start s, length s, midi or [(midi,share)], cents off, cents it slides, vibrato cents or None). Returns Hz, one each 1/rate s"""
    rng=np.random.default_rng(seed);c=np.full(N,np.nan);prev=None
    for a,L,m,off,slide,vb in notes:
        i,j=int(round(a*rate)),min(N,int(round((a+L)*rate)));n=j-i;t=np.arange(n)/rate;y=np.zeros(n)
        seg=m if isinstance(m,list) else [(m,1)];q=0
        for k,(mm,sh) in enumerate(seg):
            z=q+sh*L;s=np.clip((t-q)/glide,0,1);s=s*s*(3-2*s);y=np.where(t>=q,(y if k else mm*100)*(1-s)+mm*100*s if k else mm*100,y);q=z
        y=y+off+slide*np.clip(t/L,0,1)
        if prev is None:y-=scoop*np.exp(-t/.05)
        else:
            s=np.clip(t/glide,0,1);s=s*s*(3-2*s);y=prev*(1-s)+y*s
        v=vib if vb is None else vb
        if L>.55 or vb:y+=v*np.clip((t-.25)/.25,0,1)*np.sin(2*np.pi*(5.2+.3*rng.normal())*t)
        w=rng.normal(size=n+40);w=np.convolve(w,np.hanning(21)/np.sqrt((np.hanning(21)**2).sum()),'same')[20:20+n];y+=jit*w
        c[i:j]=y;prev=y[-1]
    return np.where(np.isnan(c),0,440*2**((np.nan_to_num(c)/100-69)/12))
def _enc(ps,rs):
    ids=torch.LongTensor([[0,*[M.vocab[p] for p in ps],0]]);n=ids.shape[1];ln=torch.LongTensor([n]);mask=torch.zeros(1,n,dtype=torch.bool);s=rs[:,128:]
    d=M.predictor.text_encoder(M.bert_encoder(M.bert(ids,attention_mask=(~mask).int())).transpose(-1,-2),s,ln,mask);x,_=M.predictor.lstm(d)
    return d[0],M.text_encoder(ids,ln,mask)[0].T,torch.sigmoid(M.predictor.duration_proj(x)).sum(-1)[0].numpy()
V_=set('ㄚㄛㄜㄝㄞㄟㄠㄡㄢㄣㄤㄥㄦㄧㄨㄩ我月言应要又中云')
# what a held vowel is made of: (how it opens, what it's held on, how it closes)
HOLD={'ㄞ':('','ㄚ','ㄞ'),'ㄤ':('','ㄚ','ㄤ'),'我':('我','ㄛ',''),'ㄥ':('','ㄜ','ㄥ'),'ㄜ':('','ㄜ',''),'言':('言','ㄝ','ㄢ'),'又':('又','ㄡ','')}
@torch.no_grad()
def ksing(text,notes,bpm,seed=0,sp=.8,cons=1.15,ref=None,lead=.15,tone='1',unit=.16,nrg=0,drop=1.5,rel=.1,tail=.25,carry=('ㄌㄚ1','ㄌㄚ1'),even=.8,**kw):
    """notes: (midi.., beats, rest beats after, cents off, slide, vibrato). One a syllable. A long vowel is written as a run of short ones, as if she
    were saying laaaa, because one sound held too long falls silent. Each phrase is made inside other sounds and cut out, for the same reason"""
    ps=g(text)[0];W=[w for w in re.findall(r'[^,.!?/ 1-5]+[1-5]',ps)];fr=SR/600;beat=60/bpm;assert len(W)==len(notes),(W,len(notes));rs=V[(ref or len(ps))-1]
    runs=[];cur=[]
    for i,n in enumerate(notes):
        cur.append(i)
        if n[2] or i==len(notes)-1:runs.append(cur);cur=[]
    Y=[np.zeros(int(lead*SR),np.float32)];nn=[];T=lead;dbg=[]
    for R in runs:
        seq=list(carry[0]);own=[-1]*len(seq);kind=['x']*len(seq)
        for i in R:
            w,(m,beats,rest,*_)=W[i][:-1],notes[i];v=w[-1];o,h,c=HOLD.get(v,(v,v,''));L=beats*beat;k=max(1,int(round((L-.18)/unit)))
            for ch in w[:-1]:seq.append(ch);own.append(i);kind.append('c')
            for ch in o+h*k+c:seq.append(ch);own.append(i);kind.append('v')
            seq.append(tone);own.append(i);kind.append('t')
        for ch in carry[1]:seq.append(ch);own.append(-2);kind.append('x')
        d,te,dur=_enc(''.join(seq),rs);dur=dur[1:-1]/sp;D=np.round(dur).clip(2).astype(int);D=np.where(np.array(kind)=='x',np.maximum(D,3),D);t0=int(D[[j for j,o in enumerate(own) if o==-1]].sum());pos=t0;when=0;loc=[]
        for i in R:
            m,beats,rest,offc,slide,vb=notes[i];J=[j for j,o in enumerate(own) if o==i];end=t0+int(round((when+beats*beat)*fr));L=end-pos;C=[j for j in J if kind[j]=='c'];VV=[j for j in J if kind[j]!='c']
            for j in C:D[j]=max(2,int(round(dur[j]*cons)))
            c=int(D[C].sum());w=dur[VV].copy();w[-1]=min(w[-1],2);w=w/w.sum()*(1-even)+even/len(w);q=np.maximum(1,np.round(w*(L-c)).astype(int));q[len(q)//2]+=L-c-q.sum();D[VV]=q
            loc.append((pos/fr+c/fr*.6,L/fr-c/fr*.6,m,offc,slide,vb));vow=(pos+c,end);pos=end;when+=beats*beat;dbg.append(vow)
        DD=torch.LongTensor(np.concatenate([[3],D,[3]]));en=torch.repeat_interleave(d,DD,0).T[None];asr=torch.repeat_interleave(te,DD,0).T[None];F0,E=M.predictor.F0Ntrain(en,rs[:,128:]);f0=F0[0].numpy()
        sh=3/fr;loc=[(a+sh,*z) for a,*z in loc];f=curve(loc,len(f0),2*fr,seed+R[0],**kw);new=np.where(f>0,np.where(f0>60,f,0),f0);E=E.clone()
        for a,b in dbg[-len(R):]:
            i,j=2*(a+3),2*(b+3);new[i:j]=f[i:j];z=E[0,i:j].numpy().copy();u=np.linspace(0,1,j-i);top=np.percentile(z,80);E[0,i:j]=torch.tensor(np.maximum(z,top-.6-drop*u**2))
        y=M.decoder(asr,torch.tensor(new[None]).float(),E+nrg,rs[:,:128]).squeeze().numpy();i,j=int((t0+3)*600),int((pos+3)*600);y=y[i-600:j].copy();y[:600]*=np.linspace(0,1,600)**2;r=int(rel*SR);y[-r:]*=np.cos(np.linspace(0,np.pi/2,r))**1.3
        nn+=[(a-sh-t0/fr+T+.025,*z) for a,*z in loc];rest=notes[R[-1]][2]*beat;Y+=[y,np.zeros(int(rest*SR),np.float32)];T+=len(y)/SR+int(rest*SR)/SR
    return np.concatenate(Y+[np.zeros(int(tail*SR),np.float32)]).astype(np.float32),nn,''.join(W),(f0,new,E[0].numpy())
def psola(text,notes,bpm,seed=0,sp=.7,keep=0.,level1=False,lead=.15,**kw):
    """her speech, each syllable lengthened and moved to its note by PSOLA (Praat). keep: how much of her own pitch movement stays"""
    import parselmouth;from parselmouth.praat import call
    old=_ns['g']
    if level1:_ns['g']=lambda q:(re.sub('[2345]','1',old(q)[0]),)
    try:x,ps,c=_ns['dur'](text,sp)
    finally:_ns['g']=old
    syl=[];st=None
    for i,ch in enumerate(ps):
        if ch in ',.!?/ ':continue
        if st is None:st=i
        if ch in '12345':syl.append((float(c[st+1])-.065,float(c[i+2])-.065));st=None   # the sound comes 65 ms before the model's own timing
    e=env(x);syl=[(a,min(b,a+np.where(e[int(a*SR):int(b*SR)]>e.max()*.06)[0][-1]/SR)) for a,b in syl];beat=60/bpm
    syl=[(a,syl[i+1][0] if i+1<len(syl) and not notes[i][2] else b) for i,(a,b) in enumerate(syl)]
    snd=parselmouth.Sound(x.astype(np.float64),SR);man=call(snd,'To Manipulation',.005,110,600);P0=snd.to_pitch_ac(time_step=.005,pitch_floor=110,pitch_ceiling=600);F=P0.selected_array['frequency'];T=P0.xs()
    dt=call('Create DurationTier','d',0,len(x)/SR);pt=call('Create PitchTier','p',0,len(x)/SR);out=[];V9=[];when=0;rat=[]
    for (a,b),(m,beats,rest,off,slide,vb) in zip(syl,notes):
        L=beats*beat;o=F[(T>=a)&(T<b)];tt=T[(T>=a)&(T<b)];v=tt[o>0];V1=[i for i in range(len(o)-8) if (o[i:i+8]>0).all() and np.ptp(1200*np.log2(o[i:i+8]/440))<250];v0=min(tt[V1[0]]+.015,a+.3) if V1 else a+.02;h=min(1,.12/(v0-a));v1=max(v0+.05,tt[max([i+7 for i in V1])]) if V1 else b;gp=b-v1;gr=min(1,.05/gp) if gp>.004 else 1;r=(L-(v0-a)*h-gp*gr)/(v1-v0);rat.append((round(v0-a,2),round(r,2)))
        for t,q in((a+.0005,h),(v0,h),(v0+.0005,r),(v1-.0005,r),(v1,gr),(b-.0005,gr)):call(dt,'Add point',t,q)
        out.append((a,b,v0,r,when,h));V9.append((v1,gr));when+=L+rest*beat
    nn=[(w,bt*beat,m,off,sl,vb) for (a,b,v0,r,w,h),(m,bt,_,off,sl,vb) in zip(out,notes)];N=int((when+1)*200);f=curve(nn,N,200,seed,**kw)
    for (a,b,v0,r,w,hh),(v1,gr) in zip(out,V9):
        o=F[(T>=a)&(T<b)];med=np.median(o[o>0]) if (o>0).any() else 250
        for t in np.arange(a+.002,b-.002,.005):
            u=w+(min(t,v0)-a)*hh+max(0,min(t,v1)-v0)*r+max(0,t-v1)*gr;h=f[min(int(u*200),N-1)];k=F[np.argmin(abs(T-t))]
            if h>0:call(pt,'Add point',float(t),float(h*((k/med)**keep if k>0 else 1)))
    call([pt,man],'Replace pitch tier');call([dt,man],'Replace duration tier');y=call(man,'Get resynthesis (overlap-add)').values[0]
    # cut each syllable out at its new length and lay it on the beat
    def warp(t):
        u=np.linspace(0,t,max(2,int(t*1000)));z=np.array([call(dt,'Get value at time',float(k)) for k in u]);return np.trapezoid(z,u)
    Y=np.zeros(int((when+3)*SR));
    runs=[];cur=[0]
    for i in range(1,len(out)):
        if notes[i-1][2]:runs.append(cur);cur=[i]
        else:cur.append(i)
    runs.append(cur)
    for R in runs:
        a=warp(out[R[0]][0]);b=warp(out[R[-1]][1]);i,j=int(a*SR),int((b+.05)*SR);z=y[max(0,i-240):j].copy();z[:240]*=np.linspace(0,1,240);n=int(.06*SR);z[-n:]*=np.linspace(1,0,n);p=int((lead+out[R[0]][4])*SR)-240;Y[p:p+len(z)]+=z
    nn=[(a+lead,*q) for a,*q in nn];e=env(Y);Y=Y[:np.where(e>e.max()*.003)[0][-1]+int(.1*SR)];return Y.astype(np.float32),nn,ps,rat
