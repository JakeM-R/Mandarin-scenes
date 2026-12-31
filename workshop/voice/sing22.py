"""python3 sing22.py [name ...]: Wang Lan's five sung lines in Lessons 22 and 24, into out22/.
The voice model can't sing. It says the words, with even tones where that helps, and WORLD (pyworld) then rebuilds the sound with each syllable
stretched to its note's length and moved to its note's pitch, with a glide into each note and a little vibrato on long ones.
Tunes are numbers: 1 is do. (degree, beats, cents off, cents it slides while held). Prints the pitch each syllable really ended up at."""
import sys,os,re,json
ONLY=sys.argv[1:];sys.argv=['rec22.py','nobody','zf_083'];exec(open('rec22.py').read())
import pyworld as pw
from scipy.interpolate import interp1d
SEMI={1:0,2:2,3:4,4:5,5:7,6:9,7:11,8:12}
def sing(t,notes,do,bpm,gaps,seed=1,wob=0,crack=False,gain=1.0,vib=22,flat=True,srcsp=.8,HD=4):
    """t: the words, one syllable a note. gaps: beats of rest after a syllable number"""
    old=probe.g
    if flat:probe.g=lambda q:(re.sub('[2345]','1',old(q)[0]),)   # say it on the high level tone, so no syllable is creaky or swallowed
    try:x,ps,c=dur(t,srcsp)
    finally:probe.g=old
    # syllables: every run of sounds that ends in a tone number
    syl=[];st=None
    for i,ch in enumerate(ps):
        if ch in ',.!?/ ':continue
        if st is None:st=i
        if ch in '12345':syl.append((c[st+1],c[i+2]));st=None
    e=env(x);floor=e.max()*.12
    syl=[(a,a+(np.where(e[int(a*SR):int(b*SR)]>floor)[0][-1])/SR) for a,b in syl]
    assert len(syl)==len(notes),(len(syl),len(notes),ps)
    x64=x.astype(np.float64);f0,tt=pw.harvest(x64,SR,f0_floor=90,f0_ceil=600,frame_period=5);f0=pw.stonemask(x64,f0,tt,SR);sp=pw.cheaptrick(x64,f0,tt,SR);ap=pw.d4c(x64,f0,tt,SR)
    rng=np.random.default_rng(seed);beat=60/bpm;S=[];F=[];prev=None
    for n,((a,b),(deg,beats,off,slide,*pre)) in enumerate(zip(syl,notes)):
        N=int(beats*beat/.005);i0,i1=int(a/.005),min(int(b/.005),len(f0)-1);vv=np.where(f0[i0:i1]>0)[0];i1=i0+int(vv[-1]) if len(vv)>8 else i1;vo=np.where(f0[i0:i1]>0)[0];v0=vo[0] if len(vo) else 0
        # the consonant keeps its own length; only the vowel is stretched
        head=min(v0+HD,N//3);tail=i1-i0-(v0+HD)
        src=np.concatenate([np.linspace(i0,i0+v0+HD,head,endpoint=False),i0+v0+HD+np.linspace(0,1,N-head)**1.0*(tail-3)])
        base=do*2**((SEMI[deg]+off/100)/12);k=np.arange(N);u=k/N
        cents=slide*u+(vib*np.clip((u-.35)/.3,0,1)*np.sin(2*np.pi*5.3*k*.005) if beats>=1.5 else 0)
        if wob:cents=cents+wob*np.interp(k,np.linspace(0,N,6),rng.normal(0,1,6))
        f=base*2**(cents/1200)
        if pre:   # one syllable over two notes: (first note, beats on it)
            p,h=pre[0];q=int(h*beat/.005);z=np.clip((k-q)/12,0,1);f=f*2**((SEMI[p]-SEMI[deg])/12*(1-z*z*(3-2*z)))
        if prev is not None:g=min(14,N//4);r=np.linspace(0,1,g);f[:g]=np.exp(np.log(prev)*(1-r)**2+np.log(f[:g])*(1-(1-r)**2))
        if crack and n==len(notes)-1:   # the voice jumps up, falls back and wavers
            a1,a2=int(N*.38),int(N*.55);f[a1:a2]*=2**(8/12);f[a2:]*=2**(-1.6/12)
        prev=f[-1];S.append((src,f));
        if n in gaps:S.append((None,int(gaps[n]*beat/.005)));prev=None
    sr,ff,amp,marks=[],[],[],[]
    for src,f in S:
        if src is None:sr.append(np.full(f,0.));ff.append(np.zeros(f));amp.append(np.zeros(f));continue
        marks.append((sum(map(len,sr)),len(src)));sr.append(src);ff.append(f);m=np.ones(len(src));e=min(10,len(src)//6);m[-e:]=np.linspace(1,.55,e);amp.append(m)
    sr,ff,amp=map(np.concatenate,(sr,ff,amp));i=np.clip(sr,0,len(f0)-1);lo=np.floor(i).astype(int);hi=np.minimum(lo+1,len(f0)-1);w=(i-lo)[:,None]
    sp2=np.exp(np.log(sp[lo]+1e-16)*(1-w)+np.log(sp[hi]+1e-16)*w);ap2=ap[lo]*(1-w)+ap[hi]*w;uv=f0[np.round(i).astype(int)]<=0
    for s,L in marks:   # inside the held part a note never drops out
        on=np.where(~uv[s:s+L])[0]
        if len(on):uv[s+on[0]:s+L]=False
    ff=np.where(uv,0,ff);ap2=np.clip(ap2,0,1);y=pw.synthesize(ff,sp2.copy(order='C'),ap2.copy(order='C'),SR,5)
    am=np.convolve(amp,np.ones(5)/5,'same');y=y*np.interp(np.arange(len(y)),np.arange(len(am))*120,am)*gain
    return y.astype(np.float32),[(s*.005,L*.005) for s,L in marks],ps
def level(y,v=.1):
    e=env(y);a=e>e.max()*.1;return y*(v/np.sqrt((y[a]**2).mean()))
def measured(y,marks,notes,do):
    import parselmouth;P0=parselmouth.Sound(y.astype(np.float64),SR).to_pitch_ac(time_step=.005,pitch_floor=140,pitch_ceiling=900);f,tt=P0.selected_array['frequency'],P0.xs();r=[]
    for (s,L),(d,*_) in zip(marks,notes):
        q=f[(tt>s+L*.35)&(tt<s+L*.95)];q=q[q>0];r.append(round(1200*np.log2(np.median(q)/(do*2**(SEMI[d]/12)))) if len(q) else None)
    return r   # cents away from the true note
DO=233.  # B flat below middle C: 3 5 6 1' sit at 293 to 466 Hz, just above her speaking voice
A='我爱唱歌，我爱唱歌！';T=[3,5,6,5,3,5,6,8];BE=[1,1,1,2,1,1,1,2.6]
P={
 'w-22-song':dict(src=dict(srcsp=.65),t=A,notes=[(d,b,0,0) for d,b in zip(T,BE)],do=DO,bpm=112,gaps={3:.35},say='好听吗？'),
 # starts right, slides flat from the third note, and the last note cracks
 'w-22-songbad':dict(src=dict(srcsp=.65),t=A,notes=[(d,b,o,s) for d,b,o,s in zip(T,BE,(0,0,-90,-150,-130,-190,-240,-290),(0,0,-60,-130,-40,-60,-90,-120))],do=DO,bpm=112,gaps={3:.35},wob=28,crack=True,vib=60,say='好听吗？'),
 # flat by uneven amounts: evenly flat would only sound like a lower key
 # louder, faster, sharp and held too long
 'w-22-songbad2':dict(loud=1.4,src=dict(srcsp=.65),t='我爱，我爱，我爱唱歌！',notes=[(3,.8,-60,0),(5,1,-150,60),(3,.8,70,0),(5,1,-190,80),(3,.8,-110,0),(5,.8,110,0),(6,.9,-170,120),(7,4.6,130,150)],do=DO*2**(2/12),bpm=150,gaps={1:.25,3:.25},wob=35,vib=95),
 'w-24-song':dict(t='再见，再见，我的朋友！',notes=[(d,b,0,0) for d,b in zip((5,3,5,3,6,5,3),(1,1.8,1,1.8,1,1,1))]+[(1,3.6,0,0,(2,1))],do=DO,bpm=84,gaps={1:.3,3:.3}),
 'w-24-songbad':dict(t='再见，再见，我的朋友！',notes=[(d,b,o,sl) for d,b,o,sl in zip((5,3,5,3,6,5,3),(1,1.9,1,2.1,1.2,1,1),(-60,-240,-130,-330,-70,-270,-140),(-50,-130,-60,-150,-90,-60,-50))]+[(1,4.6,-370,-150,(2,1.1))],do=DO,bpm=78,gaps={1:.35,3:.4},wob=26,vib=90),
}

if __name__=='__main__':
    for k,o in P.items():
        if ONLY and k not in ONLY:continue
        y,marks,ps=sing(o['t'],o['notes'],o['do'],o['bpm'],o['gaps'],wob=o.get('wob',0),crack=o.get('crack',False),vib=o.get('vib',22),**o.get('src',{}))
        off=measured(y,marks,o['notes'],o['do']);y=level(y)
        if 'say' in o:
            z=line('我爱唱歌！'+o['say'],1)[0];e=dur('我爱唱歌！'+o['say'],1);i=[j for j,ch in enumerate(e[1]) if ch=='!'][0]
            q=e[0][cutpt(e[0],e[2][i+1],e[2][i+2]):];q=trim(q);y=np.concatenate([y,np.zeros(int(.3*SR),np.float32),level(q)]);ps+=' '+e[1][i+1:]
        full=o['t']+o.get('say','')
        save(k,y,full,'','',ps);F=f'out22/try/{k}.mp3'
        if 'loud' in o:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',F,'-af',f"volume={o['loud']},alimiter=limit=.95:level=0",'-b:a','80k','-ar','44100','-ac','1',F+'.l.mp3'],check=True);shutil.move(F+'.l.mp3',F)
        shutil.copy(F,f'out22/{k}.mp3');h=[hear(F,m) for m in(0,1)];x=pcm(F);n=1280;e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x),n)]);m=e.max()
        clips,rep=L('out22/clips.json'),L('out22/report.json')
        clips[k]=dict(t=full,m=''.join('0' if a<m*.12 else '2' if a<m*.55 else '3' for a in e));rep[k]=dict(ok=any(py(a)==py(full) for a in h),take='sung',heard=h,ps=ps,d=inf[k]['d'],cents_off=off)
        json.dump(clips,open('out22/clips.json','w'),ensure_ascii=False);json.dump(rep,open('out22/report.json','w'),ensure_ascii=False);print('##',k,inf[k]['d'],'cents off:',off,h,rep[k]['ok'],flush=True)
