"""python3 dinner.py: out19/dinner.mp3 and dinner-bed.mp3, the room behind Lessons 19 to 21. Warmer and calmer than Lesson 12's restaurant.py, whose method it follows:
fewer tables, further away, now and then a laugh-like murmur of several at once, a glass set down, tea poured. Nobody in it has a voice the app uses, and the words are too dull to follow.
Everything wraps round the end, so it loops without a join. Made from our own model and code; no recordings from anywhere else. dinner is -28 dB, dinner-bed the same loop at -40 dB."""
src=open('r.py').read().split("os.makedirs('out'")[0];exec(src)
R=np.random.default_rng(19);D=16;N=D*SR;dry=np.zeros(N);near=np.zeros(N)
T=['这个菜非常好吃，你想吃一点儿吗？','我们都很高兴，来，喝茶！','今天有点儿晚了，我们明天见。','他买了一件衣服，太贵了！','我们明天去北京，后天去上海。','真的吗？我也想去！','不客气，不客气，都吃吧！','没有米饭了，有面条儿和饺子。','我也喜欢这个，便宜，也很好吃。','你几点来的？我七点来的。']
USED={'zm_010','zf_099','zm_053','zf_083','zf_019','zf_040','zm_025','zm_096','zf_086','zf_022','zf_004','zm_058','zf_001'}
put=lambda b_,x,i,v:np.add.at(b_,(int(i)+np.arange(len(x)))%N,x*v)
V_=[f for f in sorted(glob.glob(b+'voices/z[fm]_*.pt')) if os.path.basename(f)[:-3] not in USED];cast=R.choice(len(V_),16,replace=False)
for n,c in enumerate(cast):
    V=torch.load(V_[c],weights_only=True);t=R.integers(0,N)
    for q in range(3):
        x=trim(say(T[(n*3+q*7)%len(T)],R.uniform(.88,1.08))[0]);x=x/np.sqrt((x**2).mean());put(dry,x,t,R.uniform(.4,1));t+=len(x)+R.integers(SR//2,2*SR)
def ping(f,d,a):t=np.arange(int(.5*SR))/SR;return a*sum(w*np.sin(2*np.pi*f*k*t+R.uniform(0,6))*np.exp(-t/(d/k)) for k,w in((1,1),(2.76,.5),(5.4,.25)) if f*k<11000)
for _ in range(7):put(near,ping(R.uniform(1300,2600),R.uniform(.03,.08),1),R.integers(0,N),R.uniform(.2,.7))
for _ in range(3):
    i=R.integers(0,N)
    for k in range(R.integers(2,4)):put(near,R.normal(0,1,240)*np.exp(-np.arange(240)/45),i+k*SR*.15,R.uniform(.15,.35))
F=np.fft.rfft;fr=np.fft.rfftfreq(N,1/SR);ir=R.normal(0,1,N)*np.exp(-np.arange(N)/SR/.2);ir[0]=0;ir/=np.sqrt((ir**2).sum())
wrap=lambda x,i_:np.fft.irfft(F(x)*F(i_),N)
lp=lambda x,c,k=2:np.fft.irfft(F(x)/np.sqrt(1+(fr/c)**(2*k)),N);hp=lambda x,c:np.fft.irfft(F(x)*np.sqrt((fr/c)**4/(1+(fr/c)**4)),N);rms=lambda x:np.sqrt((x**2).mean())
talk=hp(lp(.2*dry+1.2*wrap(dry,ir),1150),120);talk/=rms(talk)
e=np.sqrt(np.fft.irfft(F(talk**2)*np.exp(-(fr/.35)**2),N).clip(1e-4));talk=talk/e**.6;talk/=rms(talk)   # no table suddenly louder than the rest
cl=.35*near+.9*wrap(near,ir);cl=lp(cl/np.abs(cl).max(),3800);air=lp(R.normal(0,1,N),300);air/=rms(air)
x=talk+cl*1.6+air*.22;x=x/rms(x)
for n,d in(('dinner',-28),('dinner-bed',-40)):
    y=x*10**(d/20);print(n,'peak',round(float(np.abs(y).max()),3),'join',abs(y[0]-y[-1]),'typical step',np.abs(np.diff(y)).mean())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','64k','-ar','44100',f'out19/{n}.mp3'],input=y.astype(np.float32).tobytes(),check=True)
