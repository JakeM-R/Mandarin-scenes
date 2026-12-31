"""python3 restaurant.py: a/restaurant.mp3, a full dining room. Two dozen of our own model's voices talking over each other in a room, too many and too dull to follow, with bowls, chopsticks and a chair.
Everything wraps round the end, so it loops without a join. No recordings from anywhere else."""
src=open('r.py').read().split("os.makedirs('out'")[0];exec(src)
from scipy.signal import butter,sosfilt
R=np.random.default_rng(12);D=12;N=D*SR;dry=np.zeros(N);near=np.zeros(N)
T=['这个菜非常好吃，你想吃一点儿吗？','我不想喝茶，我想喝水。','你的饭店在哪儿？好不好？','今天有点儿热，我们都很高兴。','他买了一件衣服，太贵了！','我们明天去北京，后天去上海。','你会说英文吗？我会说一点儿。','不客气，不客气，都吃吧！','没有米饭了，有面条儿和饺子。','我也喜欢这个，便宜，也很好吃。','你几点来的？我七点来的。','再来一杯，谢谢，谢谢！']
put=lambda b,x,i,v:np.add.at(b,(int(i)+np.arange(len(x)))%N,x*v)
V_=sorted(glob.glob(b+'voices/z[fm]_*.pt'));cast=R.choice(len(V_),24,replace=False)
for n,c in enumerate(cast):
    V=torch.load(V_[c],weights_only=True);t=R.integers(0,N)
    for q in range(2):
        x=trim(say(T[(n*5+q*7)%len(T)],R.uniform(.92,1.2))[0]);x=x/np.sqrt((x**2).mean());put(dry,x,t,R.uniform(.35,1));t+=len(x)+R.integers(SR//2,2*SR)
def ping(f,d,a):t=np.arange(int(.5*SR))/SR;return a*sum(w*np.sin(2*np.pi*f*k*t+R.uniform(0,6))*np.exp(-t/(d/k)) for k,w in((1,1),(2.76,.5),(5.4,.25)) if f*k<11000)
for _ in range(11):put(near,ping(R.uniform(1500,3200),R.uniform(.03,.09),1),R.integers(0,N),R.uniform(.25,1))          # bowls and cups
for _ in range(5):
    i=R.integers(0,N)
    for k in range(R.integers(2,5)):put(near,R.normal(0,1,240)*np.exp(-np.arange(240)/45),i+k*SR*.14,R.uniform(.2,.45))  # chopsticks
F=np.fft.rfft;fr=np.fft.rfftfreq(N,1/SR);ir=R.normal(0,1,N)*np.exp(-np.arange(N)/SR/.16);ir[0]=0;ir/=np.sqrt((ir**2).sum())
wrap=lambda x,ir_:np.fft.irfft(F(x)*F(ir_),N)
lp=lambda x,c,k=2:np.fft.irfft(F(x)/np.sqrt(1+(fr/c)**(2*k)),N);hp=lambda x,c:np.fft.irfft(F(x)*np.sqrt((fr/c)**4/(1+(fr/c)**4)),N);rms=lambda x:np.sqrt((x**2).mean())
talk=hp(lp(.35*dry+1.2*wrap(dry,ir),1700),130);talk/=rms(talk);cl=.5*near+.9*wrap(near,ir);cl=lp(cl/np.abs(cl).max(),5000);air=lp(R.normal(0,1,N),350);air/=rms(air)
x=talk+cl*2.2+air*.18;x=x/rms(x)*10**(-26/20);print('peak',np.abs(x).max(),'join',abs(x[0]-x[-1]),'typical step',np.abs(np.diff(x)).mean())
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','64k','-ar','44100','out10/restaurant.mp3'],input=x.astype(np.float32).tobytes(),check=True)
